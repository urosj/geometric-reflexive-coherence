#!/usr/bin/env python3
"""Follow the two outer free ports of a four-site path across one ordinary beat.

The proposed contact rule is derived in the appendix to
../2026-12-GRC-V4-Interface-Contact.md. The ordinary map is the published
Candidate C read and persistent carrier write in
../../../substrates/2026-11-GRC-V4/appendix-h-spark-certificates.md#h41-candidate-c-read-at-fixed-h
and §H.5 of the same appendix.

Run python3 -B verify_distant_beat.py in this directory.
"""
import argparse
from fractions import Fraction as F
import json
from math import factorial
from pathlib import Path

from contact_read import (
    Interval, add, encode, eye, graph, mm, mv, positive_pivots, scaled, transpose,
)
from verify_distant_contact import anchor_squared_distances, center_from_distances


def solve_enclosed(matrix, vector):
    """Eliminate on the three bonds, enclosing the next read's uncertain H.

    All three pivots have positive lower bounds on these particular inputs.
    Interval arithmetic checks that condition before each division. When
    the entries are rational points, every operation here remains exact.
    """
    rows = [list(row) + [entry] for row, entry in zip(matrix, vector)]
    for j in range(len(rows)):
        pivot = rows[j][j]
        assert Interval.cast(pivot).lo > 0
        rows[j] = [value / pivot for value in rows[j]]
        for k, row in enumerate(rows):
            if k != j:
                factor = row[j]
                rows[k] = [value - factor * other for value, other in zip(row, rows[j])]
    return [row[-1] for row in rows]


def path_read(resource, hodge, incidence):
    """Use the full three-edge Hodge for the potential, current and edge flat."""
    bt = transpose(incidence)
    laplacian = mm(mm(incidence, hodge), bt)
    slopes = [(c-2)*(c-2)*(c-2) - (c-2) for c in resource]
    potential = [v/64 - s for v, s in zip(mv(laplacian, resource), slopes)]
    baseline = [-v/1024 for v in mv(bt, potential)]
    # BᵀB uses signed incidence; its neighboring off-diagonal entries are −1.
    system = add(scaled(eye(3), F(3, 4)), mm(hodge, mm(bt, incidence)))
    filtered = solve_enclosed(system, baseline)
    current = [j + y/4 for j, y in zip(baseline, filtered)]
    flat = solve_enclosed(hodge, [y/2 for y in filtered])
    post = [c - 32*outflow for c, outflow in zip(resource, mv(incidence, current))]
    assert all(Interval.cast(f).abs_upper() < F(1, 32) for f in flat)
    assert all(0 < Interval.cast(c).lo <= Interval.cast(c).hi < 4 for c in post)
    return current, flat, post


def inner_weight(hodge):
    """Barycentric weight at either *inner* site of the symmetric path.

    The appendix derives this expression for the matrix with diagonals
    g,k,g and adjacent entries t. Positive weights at all four vertices
    put the common equidistant point in the interior of their simplex.
    """
    g, k, t = hodge[0][0], hodge[1][1], hodge[0][1]
    denominator = g*k - 2*t*t
    assert Interval.cast(denominator).lo > 0
    return t*(g-t)/(2*denominator)


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--output", type=Path, help="save the exact inputs and rational enclosures as JSON")
    args = parser.parse_args()
    if not __debug__:
        parser.error("run Python with assertions enabled to check the beat")

    # Number each donor bond's slots. Slot 2 on a and on d is free and in
    # the row of its own occupied arm. The two outer sites share no neighbor.
    path = graph("distant-path", ["a", "b", "c", "d"],
                 [(("a", 1), ("b", 1)), (("b", 2), ("c", 1)), (("c", 2), ("d", 1))])
    incidence = path["B"]
    z = [[F(1, 2**12), -F(1, 2**50), F(0)],
         [-F(1, 2**50), F(1, 2**12), -F(1, 2**50)],
         [F(0), -F(1, 2**50), F(1, 2**12)]]
    positive_pivots(z)
    hodge = add(eye(3), scaled(z, F(1, 2)))
    before = inner_weight(hodge)
    assert before < 0
    # At the midpoint of each outer arm its two sites tie for closest.
    # Check this from all six distances, so "separated" means two existing
    # faces with a positive gap (and not a missing face).
    distances = anchor_squared_distances(path, hodge, [0, 1, 2, 3])
    for i, j in [(0, 1), (2, 3)]:
        for k in set(range(4)) - {i, j}:
            assert distances[i][k] + distances[j][k] > distances[i][j]
    assert list(center_from_distances(distances)) == [F(1, 2)-before, before, before, F(1, 2)-before]

    resource = [F(9, 4), F(17, 8), F(15, 8), F(7, 4)]
    current, flat, post = path_read(resource, hodge, incidence)
    assert flat[0] == flat[2] and current[0] == current[2]
    assert -F(5, 10**5) < flat[0] < -F(4, 10**5)
    assert -F(8, 10**5) < flat[1] < -F(7, 10**5)
    assert sum(post) == sum(resource) == 8

    # In the writer O=|B|ᵀ|B| counts shared endpoints. It is a Gram matrix,
    # hence S=diag(flat) O diag(flat)/4 is positive semidefinite. Only
    # neighboring bonds can acquire a cross term. Reflection of the path
    # ensures that both written cross terms are equal.
    unsigned = [[abs(x) for x in row] for row in incidence]
    overlap = mm(transpose(unsigned), unsigned)
    source = [[flat[i]*n*flat[j]/4 for j, n in enumerate(row)]
              for i, row in enumerate(overlap)]
    assert source[0][1] == source[1][2] > 0 and source[0][2] == 0
    # Both traces bound the corresponding positive carrier norms. Convex
    # mixing preserves the bound and H≥I, so the scalar selector gap is at
    # least the unit path's 2−√2 > 1/64 throughout this writer.
    for matrix in (source, z):
        assert sum(matrix[i][i] for i in range(3)) < F(1, 64)

    # Consecutive odd/even Taylor sums enclose the surviving fraction
    # rho = exp(-32/32). Keep their uncertainty through the next read.
    lower = sum(F((-1)**i, factorial(i)) for i in range(16))
    rho = Interval(lower, lower + F(1, factorial(16)))
    assert 0 < rho.lo < rho.hi < 1
    next_z = add(scaled(z, rho), scaled(source, 1-rho))
    next_hodge = add(eye(3), scaled(next_z, F(1, 2)))
    after = inner_weight(next_hodge)
    assert F(15, 10**11) < after.lo <= after.hi < F(16, 10**11) < F(1, 2)
    _, next_flat, next_post = path_read(post, next_hodge, incidence)

    # On a uniform control the flat and current vanish exactly. At every
    # finite beat t_n = exp(-n) t_0 stays negative, hence the inner weight
    # stays negative. Both faces remain nonempty: at the midpoint of a–b,
    # subtract the squared distance to a from those to c and d. From the
    # inverse of the mirror matrix these excesses are (g−t)/D and
    # (g+k−3t)/D, with D=gk−2t²>0. Both stay positive because g,k>0
    # and t<0. Reflection gives the midpoint of the other outer arm.
    g, k, t = hodge[0][0], hodge[1][1], hodge[0][1]
    den = g*k - 2*t*t
    for i, excess in [(2, (g-t)/den), (3, (g+k-3*t)/den)]:
        assert excess == (distances[0][i] + distances[1][i] - distances[0][1])/2 > 0
    quiet = [F(2)]*4
    quiet_current, quiet_flat, quiet_post = path_read(quiet, hodge, incidence)
    assert quiet_current == quiet_flat == [0]*3 and quiet_post == quiet

    print("Both endpoint ports remain free on the path a—b—c—d.")
    print(f"Incoming inner weight: {float(before):.7e} (separated)")
    print(f"Next inner weight:     {float(after.mid()):.7e} (interior contact)")
    print("Post-beat resources (rounded):", ", ".join(f"{float(c):.7f}" for c in post))
    print("Uniform control: positive separation at every finite beat.")
    if args.output:
        record = dict(graph=path["ports"], initial_resource=resource, initial_carrier=z,
                      incoming_squared_distances=distances, incoming_inner_weight=before,
                      current=current, flat=flat, post_resource=post, carrier_source=source,
                      retained_fraction=rho, next_carrier=next_z, next_inner_weight=after,
                      next_read_flat=next_flat, next_read_post_resource=next_post)
        args.output.write_text(json.dumps(encode(record), indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
