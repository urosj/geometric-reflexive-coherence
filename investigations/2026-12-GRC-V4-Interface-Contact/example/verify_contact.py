#!/usr/bin/env python3
"""Measure the contact of two free ports on an occupied two-bond path.

Start with check_persistent_beat() for §4 of the paper. It evaluates one
ordinary read, writes the geometry, and measures the same pair of interfaces
again. contact_faces() does the exact triangle construction of §2 on rational
inputs. The exponential in the physical beat is enclosed between rationals.

../2026-12-GRC-V4-Interface-Contact.md
../../2026-12-GRC-V4-Geometric-Energy/2026-12-GRC-V4-Geometric-Energy.md#2-what-the-full-distance-table-determines
../../../substrates/2026-11-GRC-V4/appendix-h-spark-certificates.md#h41-candidate-c-read-at-fixed-h
"""
import argparse
from fractions import Fraction as F
from itertools import combinations
import json
from math import factorial
from pathlib import Path

import contact_read as algebra
from contact_read import Interval, encode, fixed_read, path_gram


def anchor_gram(graph, hodge, triple):
    """Find the squared arm lengths A, B and their cross term using the whole graph.

    Give u a unit source and w a unit sink, so r = e_u − e_w. Solve for
    the potential at every site in the component. Its value at v minus
    its value at w gives the cross term with the other arm s.
    The grounded solve and the mean-zero solve give identical differences.
    """
    u, w, v = triple
    if len(set(triple)) != 3:
        raise ValueError("the carrier needs three distinct anchors")
    if not any(set(triple).issubset(component) for component in graph["components"]):
        raise ValueError("all three anchors must lie in one component")
    lap = algebra.laplacian(graph["B"], hodge)
    n = len(graph["names"])
    r, s = algebra.demand(n, u, w), algebra.demand(n, v, w)
    p = algebra.quotient_solve(graph, lap, r)
    q = algebra.quotient_solve(graph, lap, s)
    A, B, cross = algebra.dot(r, p), algebra.dot(s, q), algebra.dot(s, p)
    assert cross == algebra.dot(r, q) and A > 0 and A * B > cross**2
    return A, B, cross


def clipped_segment(line, limits):
    """Intersect the bisector a*x + b*y = d with each boundary of its cell."""
    a, b, d = line
    vertices = set()
    for f, g, h in limits:
        det = a * g - b * f
        if det == 0:
            continue
        x, y = (d*g - b*h)/det, (a*h - d*f)/det
        if all(p*x + q*y <= t for p, q, t in limits):
            vertices.add((x, y))
    return sorted(vertices)


def contact_faces(A, B, cross):
    """Draw both closed faces and test their intersection (§2), with exact fractions.

    Use w as the origin and u − w, v − w as the axes. Their squared lengths
    are A and B. The point (x,y) is inside the triangle if x,y ≥ 0 and
    x+y ≤ 1. Its equality of distance from u and w gives the first
    bisector. Keeping only points at least as close to w as to v clips it.
    """
    A, B, c = map(F, (A, B, cross))
    det = A*B - c*c
    if A <= 0 or B <= 0 or det <= 0:
        raise ValueError("the anchor triangle must have positive Gram determinant")
    triangle = [(-1, 0, 0), (0, -1, 0), (1, 1, 1)]
    uw, vw = (A, c, A/2), (c, B, B/2)
    left = clipped_segment(uw, triangle + [vw])
    right = clipped_segment(vw, triangle + [uw])
    meeting = (B*(A-c)/(2*det), A*(B-c)/(2*det))
    hit = min(meeting) >= 0 and sum(meeting) <= 1
    assert hit == (0 <= c <= min(A, B))
    assert bool(left) == (c <= B) and bool(right) == (c <= A)

    if not left or not right:
        status, gap_squared = "missing-face", None
    elif hit:
        gap_squared = F(0)
        if len(left) == 1 or len(right) == 1:
            status = "degenerate"  # One closed interface is a single point.
        elif c == 0:
            status = "boundary"
        else:
            status = "interior"
        assert meeting in left and meeting in right
    else:
        status = "separated"
        # Both nearest points lie on the u-v side. Check that the gap vector
        # makes a nonnegative first-order cost for any motion along either
        # segment. Endpoint checks suffice because this derivative is linear.
        start = ((A-2*c)/(2*(A-c)), A/(2*(A-c)))
        end = (B/(2*(B-c)), (B-2*c)/(2*(B-c)))
        assert start in left and end in right
        delta = [x-y for x, y in zip(start, end)]
        normal = algebra.mv([[A, c], [c, B]], delta)
        for point in left:
            assert algebra.dot(normal, [x-y for x, y in zip(point, start)]) >= 0
        for point in right:
            assert algebra.dot(normal, [x-y for x, y in zip(point, end)]) <= 0
        gap_squared = algebra.dot(delta, normal)
        assert gap_squared == c**2 * (A+B-2*c)**3 / (4*(A-c)**2*(B-c)**2) > 0
    return dict(Gram=[A, B, c], faces=[left, right], status=status,
                contact_point=meeting if hit else None, gap_squared=gap_squared)


def compatible_assemblies(graph):
    """Enumerate the chosen same-label, same-endpoint-row rule (§3).

    Each pair of edges meeting at w gives outer vertices u and v. Check
    their endpoint ports, where a new bond would land. Ports 1–3, 4–6,
    and 7–9 form the rows. The two ports already occupied at w may lie
    in different rows. This example allows a first adjacency only.
    """
    arms = {name: [] for name in graph["names"]}
    occupied, adjacent = set(), set()
    for edge, record in enumerate(graph["ports"]):
        (u, p), (v, q) = record["tail"], record["head"]
        occupied.update(((u, p), (v, q)))
        adjacent.add(frozenset((u, v)))
        arms[u].append((v, q, edge))
        arms[v].append((u, p, edge))

    pairs = []
    for w, incident in arms.items():
        for (u, p, e), (v, q, f) in combinations(incident, 2):
            if u == v or frozenset((u, v)) in adjacent:
                continue
            for slot in range(1, 10):
                if (slot-1)//3 != (p-1)//3 or (slot-1)//3 != (q-1)//3:
                    continue
                if (u, slot) not in occupied and (v, slot) not in occupied:
                    pairs.append(dict(triple=[u, w, v], donors=[e, f], slot=slot))
    assert len(pairs) <= 72*len(graph["names"])
    return pairs


def carrier_hodge(graph, reference, carrier):
    """Check the small positive-carrier examples before measuring their geometry.

    The structural form is H = diag(reference) + Z/2. Every perturbation
    here is constructed as a positive outer product, a positive diagonal,
    or the positive-definite initial Z of §4. The carrier may couple only
    bonds that share a site. Its absolute row sums bound its spectral norm.
    """
    edges = graph["edges"]
    assert len(reference) == len(edges) and all(0 < d <= 1 for d in reference)
    assert len({tuple(sorted(edge)) for edge in edges}) == len(edges)
    assert all(u != v for u, v in edges) and graph["max_active_ports"] < 9
    assert carrier == algebra.transpose(carrier)
    for i, row in enumerate(carrier):
        assert sum(map(abs, row)) < F(1, 64)
        for j, value in enumerate(row):
            assert not value or set(edges[i]).intersection(edges[j])

    diagonal = [[F(d) * (i == j) for j in range(len(edges))]
                for i, d in enumerate(reference)]
    hodge = algebra.add(diagonal, algebra.scaled(carrier, F(1, 2)))
    algebra.positive_pivots(hodge)

    # Check the cutoff 1/64 on fields orthogonal to the component constants.
    # Adding their projector lifts only the otherwise-zero constant modes.
    n = len(graph["names"])
    projector = [[F(0) for _ in range(n)] for _ in range(n)]
    for component in graph["components"]:
        for i in component:
            for j in component:
                projector[i][j] = F(1, len(component))
    gap_test = algebra.add(projector, algebra.scaled(algebra.eye(n), -F(1, 64)))
    algebra.positive_pivots(algebra.add(algebra.laplacian(graph["B"], diagonal), gap_test))
    algebra.positive_pivots(algebra.add(algebra.laplacian(graph["B"], hodge), gap_test))
    return hodge


def outer_history(direction, weight):
    """A positive carrier of the form weight * a*aᵀ, including rank-one cases."""
    assert weight >= 0
    return [[weight*x*y for y in direction] for x in direction]


def check_static_examples(path):
    """Check five strata, two chambers with different owners, and invalid triples."""
    cases = {}
    tau = F(1, 4096)
    for sign, expected in [(-1, "separated"), (0, "boundary"), (1, "interior")]:
        z = [[tau, sign*tau], [sign*tau, tau]]  # Eigenvalues tau*(1 ± sign).
        h = carrier_hodge(path, [1, 1], z)
        geometry = contact_faces(*anchor_gram(path, h, (0, 1, 2)))
        assert geometry["status"] == expected
        cases[f"path/{sign}"] = geometry

    # A weak reference on one edge lets a closed face shrink to a point,
    # then disappear. The outside sites here are already neighbors. The
    # triangles test the geometry, whereas the first-adjacency rule excludes them.
    triangle = algebra.small_graph("weak-triangle", 3, [(0, 1), (1, 2), (2, 0)])
    z = outer_history([0, 1, -1], tau)
    assert not compatible_assemblies(triangle)
    for case, weak, expected in [("degenerate", tau/2, "degenerate"),
                                 ("missing", F(1, 2**20), "missing-face")]:
        h = carrier_hodge(triangle, [weak, 1, 1], z)
        geometry = contact_faces(*anchor_gram(triangle, h, (0, 1, 2)))
        reflected = contact_faces(*anchor_gram(triangle, h, (2, 1, 0)))
        assert reflected["status"] == geometry["status"] == expected
        assert reflected["faces"] == [
            sorted((y, x) for x, y in face) for face in reversed(geometry["faces"])]
        cases[f"triangle/{case}"] = geometry

    # Both assemblies measure the same side 1–3 in this four-cycle (§3).
    # At its midpoint the squared distance to the donor minus the squared
    # distance to an endpoint equals c. The two donors give opposite signs.
    cycle = algebra.small_graph("weak-cycle", 4, [(0, 1), (1, 2), (2, 3), (3, 0)])
    h = carrier_hodge(cycle, [F(1, 2**20), 1, 1, 1], outer_history([0, 1, -1, 0], tau))
    records = compatible_assemblies(cycle)
    candidates = [r for r in records if r["slot"] == 3 and set(r["triple"][::2]) == {"1", "3"}]
    assert len(candidates) == 2
    chambers = [contact_faces(*anchor_gram(cycle, h, triple)) for triple in [(1, 0, 3), (1, 2, 3)]]
    assert chambers[0]["Gram"][2] > 0 > chambers[1]["Gram"][2]
    endpoint_distances = [a+b-2*c for a, b, c in (g["Gram"] for g in chambers)]
    assert endpoint_distances[0] == endpoint_distances[1]
    cases["cycle/ownership-mismatch"] = dict(geometries=chambers, catalogue=records,
        selected_assemblies=candidates, shared_midpoint_owners=[["1", "3"], ["2"]])

    # Reorient a bond and transport H by the corresponding signs on its row
    # and column. The signed coordinates change and the metric stays fixed.
    for e in range(len(h)):
        ends = [(tuple(row["tail"]), tuple(row["head"])) for row in cycle["ports"]]
        ends[e] = ends[e][::-1]
        reversed_cycle = algebra.graph("reversed", cycle["names"], ends)
        signed = [[value * (-1 if (i == e) != (j == e) else 1)
                   for j, value in enumerate(row)] for i, row in enumerate(h)]
        assert anchor_gram(reversed_cycle, signed, (1, 0, 3)) == tuple(chambers[0]["Gram"])

    disconnected = algebra.small_graph("path-and-isolate", 4, [(0, 1), (1, 2)])
    h = carrier_hodge(disconnected, [1, 1], [[0, 0], [0, 0]])
    for triple in [(0, 0, 2), (0, 1, 3)]:
        try:
            anchor_gram(disconnected, h, triple)
        except ValueError:
            continue
        raise AssertionError("invalid anchor triple was accepted")
    cases["disconnected/domain"] = contact_faces(*anchor_gram(disconnected, h, (0, 1, 2)))
    return cases


def check_persistent_beat(path):
    """Move resource once, write Z, and ask again about the *same* two free ports (§4)."""
    tau, epsilon = F(1, 2**12), F(1, 2**50)
    z = [[tau, -epsilon], [-epsilon, tau]]
    algebra.positive_pivots(z)
    h = carrier_hodge(path, [1, 1], z)
    resource = [3+F(1, 1024), F(3), 3-F(1, 1024)]
    read = fixed_read(resource, h, path["B"])
    assert all(x.lo == x.hi for x in read["flat"] + read["post"])
    flat = [x.lo for x in read["flat"]]
    assert all(F(540, 10**9) < x < F(542, 10**9) < F(1, 32) for x in flat)
    assert all(0 < x.lo < 4 for x in read["post"])
    assert sum(x.lo for x in read["post"]) == sum(resource)

    # Square each flat on its own bond. The diagonal counts two endpoint
    # stars and the cross term counts just their common site. The writer
    # weights this sum by 1/4. The resulting two-by-two source is positive.
    f, g = flat
    source = [[f*f/2, f*g/4], [f*g/4, g*g/2]]
    algebra.positive_pivots(source)
    pivots = algebra.positive_pivots(algebra.add(z, algebra.scaled(source, -1)))

    # The beat and the decay time both equal 32, so rho = exp(-32/32).
    # Odd and even consecutive sums of its alternating series bound it.
    lower = sum(F((-1)**i, factorial(i)) for i in range(36))
    rho = Interval(lower, lower + F(1, factorial(36)))
    assert 0 < rho.lo < rho.hi < 1
    next_z = [[rho * z[i][j] + (1-rho) * source[i][j] for j in range(2)] for i in range(2)]
    next_h = [[F(i == j) + next_z[i][j]/2 for j in range(2)] for i in range(2)]
    # A convex mixture stays positive. Its trace bounds the carrier norm,
    # and adding half of it to I preserves the reference selector gap.
    assert sum(next_z[i][i].hi for i in range(2)) < F(1, 64)

    before, after = path_gram(h), path_gram(next_h)
    assert before["status"] == "separated" and after["status"] == "interior"
    assert -F(445, 10**18) < before["c"].lo <= before["c"].hi < -F(443, 10**18)
    assert F(229, 10**16) < after["c"].lo <= after["c"].hi < F(230, 10**16)
    # Positivity of Z − source already proves the strict ordering for all
    # balanced demands: H_next < H, hence its inverse on the path grows.
    # Check the three actual squared distances independently as well.
    for pair in ("A", "B", "R_uv"):
        assert before[pair].hi < after[pair].lo
    next_read = fixed_read(read["post"], next_h, path["B"])
    assert all(x.abs_upper() < F(1, 32) for x in next_read["flat"])
    assert all(0 < x.lo <= x.hi < 4 for x in next_read["post"])
    return dict(source_resource=resource, Z=z, flat=flat, current=read["current"],
                post_resource=read["post"], source_S=source, Z_minus_S_pivots=pivots,
                rho=rho, next_Z=next_z, incoming_geometry=before,
                next_same_stage_geometry=after, next_read_post_resource=next_read["post"])


def check_controls(path, source_carrier):
    """Keep the incoming carrier and remove the resource contrast, then empty the carrier."""
    uniform = [F(3)]*3
    # At uniform resource both baseline and flat vanish at every H. The
    # writer can only decay the previous carrier. After n beats Z_n = t Z_0
    # with t = exp(-n) > 0. For every such t the path inverse gives
    # c_n = t (Z_0)[0,1] / (2 det H_n) < 0: contact is never attained.
    # As t tends to zero the Gram tends to (1,1,0) and the §2 gap tends to zero.
    samples = {}
    for name, scale in [("incoming", F(1)), ("half_carrier", F(1, 2)), ("empty", F(0))]:
        carrier = algebra.scaled(source_carrier, scale)
        h = carrier_hodge(path, [1, 1], carrier)
        read = fixed_read(uniform, h, path["B"])
        assert all(x.lo == x.hi == 0 for x in read["current"] + read["flat"])
        assert [x.lo for x in read["post"]] == uniform
        A, B, cross = anchor_gram(path, h, (0, 1, 2))
        det = h[0][0]*h[1][1] - h[0][1]**2
        assert cross == scale * source_carrier[0][1] / (2*det)
        samples[name] = contact_faces(A, B, cross)

    assert source_carrier[0][1] < 0
    assert samples["incoming"]["gap_squared"] > samples["half_carrier"]["gap_squared"] > 0
    # With exactly zero carrier, any positive debit a*ddᵀ in a nonzero
    # direction d is infeasible: testing −a*ddᵀ on d gives −a*||d||⁴.
    # The funds in this control are the PC preparation stored in Z.
    assert samples["empty"]["contact_point"] == (F(1, 2), F(1, 2))
    assert samples["empty"]["gap_squared"] == 0
    return samples


def check_target_update(path):
    """Check the §6 own-endpoint update as geometry conditional on a given new edge."""
    A, B, c = anchor_gram(path, algebra.eye(2), (0, 1, 2))
    # A new unit edge u→v adds bbᵀ to the vertex Laplacian, b=e_u−e_v.
    # For an old boundary contact, the formula puts the meeting point in
    # the interior. This comparison specifies neither funding nor occurrence.
    x, y = A-c, B-c
    denominator = 1 + x + y
    next_c = c + x*y/denominator
    predicted = (next_c + x/denominator, next_c + y/denominator, next_c)
    target = algebra.small_graph("closed-path", 3, [(0, 1), (1, 2), (0, 2)])
    measured = anchor_gram(target, algebra.eye(3), (0, 1, 2))
    assert predicted == measured and contact_faces(*measured)["status"] == "interior"
    return dict(before=[A, B, c], predicted=list(predicted), measured=list(measured))


def main():
    parser = argparse.ArgumentParser(description="Measure contact on a two-bond path.")
    parser.add_argument("--output", type=Path, help="write the exact results and bounds as JSON")
    args = parser.parse_args()
    if not __debug__:
        parser.error("run with assertions enabled to verify the calculations")
    # Vertex numbers 0,1,2 correspond to u,w,v. Each end occupies its slot
    # 1. The middle site uses slots 1 and 2, one for each incident bond.
    path = algebra.small_graph("three-path", 3, [(0, 1), (1, 2)])
    assemblies = compatible_assemblies(path)
    assert [r["slot"] for r in assemblies] == [2, 3]
    # Both (u2,v2) and (u2,v3) are mechanically free. The same-label
    # policy admits the first pair and leaves the second outside its catalogue.
    occupied = {tuple(end) for row in path["ports"] for end in (row["tail"], row["head"])}
    label_pairs = [(2, 2), (2, 3)]
    free = [("0", a) not in occupied and ("2", b) not in occupied for a, b in label_pairs]
    same_label = [ok and a == b for (a, b), ok in zip(label_pairs, free)]
    assert free == [True, True] and same_label == [True, False]
    cases = check_static_examples(path)
    beat = check_persistent_beat(path)
    controls = check_controls(path, beat["Z"])
    target = check_target_update(path)
    print("Occupied path u -- w -- v. Under the selected rule, the available pairs are (u2,v2) and (u3,v3).")
    print("Static case              Support geometry")
    for name, case in cases.items():
        if "status" in case:
            print(f"{name:24} {case['status']}")
    print("One beat, same free ports   c (rounded)     Support geometry")
    for label, key in [("Incoming", "incoming_geometry"), ("Next read", "next_same_stage_geometry")]:
        stage = beat[key]
        print(f"{label:26} {float(stage['c'].mid()): .6e}   {stage['status']}")
    print("Squared Hodge distance       Incoming       Next read (rounded)")
    for pair, key in [("u-w", "A"), ("w-v", "B"), ("u-v", "R_uv")]:
        before = beat["incoming_geometry"][key].mid()
        after = beat["next_same_stage_geometry"][key].mid()
        print(f"{pair:26} {float(before):.9f}    {float(after):.9f}")
    print("Uniform stock, same carrier: separated at every finite beat, limiting gap zero.")
    print("Uniform stock, empty carrier: midpoint contact, zero carrier available for a new bond.")
    if args.output:
        result = dict(path_catalogue=assemblies, mechanical_accepts=free, same_label_accepts=same_label,
                      static_cases=cases, PC_onset=beat, quiet_controls=controls,
                      conditional_own_target_update=target)
        args.output.write_text(json.dumps(encode(result), indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
