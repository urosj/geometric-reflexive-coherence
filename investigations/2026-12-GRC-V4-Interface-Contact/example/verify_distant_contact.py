#!/usr/bin/env python3
"""Check the two-arm contact policy for sites at arbitrary graph distance.

Each port borrows an occupied bond in its own row. The bonds may have different
far ends. The selected arms identify all owners of one triangle or tetrahedron.
The appendix derives contact as a test of that simplex's circumcenter.
../2026-12-GRC-V4-Interface-Contact.md
"""
import argparse
from fractions import Fraction as F
import json
from pathlib import Path

import contact_read as algebra
from verify_contact import anchor_gram, carrier_hodge, compatible_assemblies, contact_faces


def anchor_squared_distances(graph, hodge, anchors):
    """Measure all anchor pairs using the Laplacian of the full component."""
    if len(set(anchors)) != len(anchors):
        raise ValueError("the distance table expects distinct anchor indices")
    if not any(set(anchors).issubset(c) for c in graph["components"]):
        raise ValueError("these anchors have no common component geometry")
    n = len(graph["names"])
    laplacian = algebra.laplacian(graph["B"], hodge)
    squared = [[F(0) for _ in anchors] for _ in anchors]
    for i, u in enumerate(anchors):
        for j in range(i):
            demand = algebra.demand(n, u, anchors[j])
            field = algebra.quotient_solve(graph, laplacian, demand)
            squared[i][j] = squared[j][i] = algebra.dot(demand, field)
    return squared


def center_from_distances(squared):
    """Return all barycentric weights of the equidistant point in the affine hull.

    Use the first anchor as origin. G contains the inner products of all arms
    from that origin. Requiring p to be as close to each corner as to the origin
    gives 2 G z = diag(G). The first barycentric weight makes the weights sum
    to one. A negative weight puts p outside the closed simplex.
    """
    squared = [list(map(F, row)) for row in squared]
    others = range(1, len(squared))
    gram = [[(squared[0][i] + squared[0][j] - squared[i][j]) / 2
             for j in others] for i in others]
    algebra.positive_pivots(gram)
    coordinates = algebra.solve(gram, [row[i] / 2 for i, row in enumerate(gram)])
    weights = [1 - sum(coordinates), *coordinates]

    # Sum_i λ_i R_ij differs from the squared distance to j by a constant
    # independent of j. Check equidistance even when the center lies outside.
    assert len(set(algebra.mv(squared, weights))) == 1
    return weights


def support_arms(graph, site, slot):
    """Identify occupied nonloop bonds in this free slot's row and their far ends."""
    row = (slot - 1) // 3
    arms = []
    for edge, ports in zip(graph["edges"], graph["ports"]):
        if site not in edge or edge[0] == edge[1]:
            continue
        end = edge.index(site)
        port = ports["tail" if end == 0 else "head"][1]
        if (port - 1) // 3 == row:
            arms.append((ports["edge_id"], edge[1 - end]))
    return arms


def query_slot_pair(graph, hodge, u, v, slot):
    """Test one common free label for any two sites under the appendix policy.

    A record identifies both supporting arms. Multiple records may describe
    the same two free slots. The pair has a contact opportunity if at least
    one record has a point shared by its two interfaces.
    """
    names = graph["names"]
    if not (0 <= u < len(names) and 0 <= v < len(names) and 1 <= slot <= 9):
        raise ValueError("supply two site indices and a nine-port label")
    if u == v:
        return dict(status="same-site", records=[])
    if not any(u in c and v in c for c in graph["components"]):
        return dict(status="different-components", records=[])
    if any({u, v} == set(edge) for edge in graph["edges"]):
        return dict(status="already-adjacent", records=[])
    port_pair = [(names[u], slot), (names[v], slot)]
    occupied = {tuple(edge[end]) for edge in graph["ports"] for end in ("tail", "head")}
    if any(port in occupied for port in port_pair):
        return dict(status="occupied-slot", records=[])

    left_arms = support_arms(graph, u, slot)
    right_arms = support_arms(graph, v, slot)
    records = []
    for left_id, a in left_arms:
        for right_id, b in right_arms:
            # One shared donor gives just three distinct owners, ordered u,a,v.
            # Two different donors give four distinct owners, ordered u,a,b,v.
            anchors = [u, a, v] if a == b else [u, a, b, v]
            squared = anchor_squared_distances(graph, hodge, anchors)
            weights = center_from_distances(squared)
            if min(weights) < 0:
                position = "no-intersection"
            elif min(weights) == 0:
                position = "boundary"
            else:
                position = "interior"
            records.append(dict(ports=port_pair, arms=[left_id, right_id], anchors=[names[i] for i in anchors],
                                squared_distances=squared, weights=weights, position=position))
    if not records:
        return dict(status="no-support-arm", records=[])
    contact = any(record["position"] != "no-intersection" for record in records)
    return dict(status="contact" if contact else "no-contact", records=records)


def four_site_examples():
    """Measure the same two end ports on a unit chain and two nearby fixed states."""
    chain = algebra.small_graph("four-chain", 4, [(0, 1), (1, 2), (2, 3)])
    states = {}
    for sign, label, expected in [(0, "unit", "boundary"), (-1, "negative", "no-intersection"),
                                  (1, "positive", "interior")]:
        # In the perturbed cases Z has diagonal 2⁻⁹ and neighboring off-diagonals
        # ±2⁻¹¹. Its strict diagonal dominance keeps both signed choices positive.
        diagonal = F(0) if sign == 0 else F(1, 2**9)
        coupling = F(sign, 2**11)
        carrier = [[diagonal, coupling, F(0)], [coupling, diagonal, coupling],
                   [F(0), coupling, diagonal]]
        if sign:
            algebra.positive_pivots(carrier)
        hodge = carrier_hodge(chain, [1]*3, carrier)
        answer = query_slot_pair(chain, hodge, 0, 3, 2)
        assert len(answer["records"]) == 1
        record = answer["records"][0]
        assert record["position"] == expected
        # For this symmetric tridiagonal H the inner barycentric weights coincide.
        t = hodge[0][1] / hodge[0][0]
        inner = t*(1-t) / (2*(1-2*t*t))
        outer = F(1, 2) - inner
        assert record["weights"] == [outer, inner, inner, outer]

        # Each support really exists. At its arm midpoint, both arm owners
        # are nearest. Distances to any other corner exceed that to an arm
        # owner by (R_ik + R_jk − R_ij)/2. Thus in the negative case there
        # are two disjoint nonempty compact faces and a strictly positive gap.
        r = record["squared_distances"]
        for i, j in [(0, 1), (2, 3)]:
            assert all(r[i][k] + r[j][k] > r[i][j] for k in range(4) if k not in (i, j))
        states[label] = record

        # On this same connected graph, sites 0 and 2 have the common donor 1.
        # Site 2 has two occupied ports, so use free label 3 for this query.
        common = query_slot_pair(chain, hodge, 0, 2, 3)
        same_donor = next(r for r in common["records"] if r["anchors"] == ["0", "1", "2"])
        triangle = contact_faces(*anchor_gram(chain, hodge, (0, 1, 2)))
        assert (same_donor["position"] != "no-intersection") == (triangle["contact_point"] is not None)

    assert states["unit"]["squared_distances"][0][3] == 3
    assert query_slot_pair(chain, algebra.eye(3), 0, 3, 1)["status"] == "occupied-slot"
    assert query_slot_pair(chain, algebra.eye(3), 0, 3, 4)["status"] == "no-support-arm"
    assert query_slot_pair(chain, algebra.eye(3), 0, 1, 3)["status"] == "already-adjacent"
    return states


def catalogue_examples():
    """Compare two routes for one port pair and test a candidate eight bonds apart."""
    chain = algebra.small_graph("four-chain", 4, [(0, 1), (1, 2), (2, 3)])
    d, t = F(1, 2**9), F(1, 2**11)
    # Correlate only the first two bonds. Port 3 at site 2 can use either
    # occupied arm. The two possible assemblies give different answers.
    hodge = carrier_hodge(chain, [1]*3, [[d, t, 0], [t, d, 0], [0, 0, d]])
    mixed = query_slot_pair(chain, hodge, 0, 2, 3)
    assert mixed["status"] == "contact"
    assert {tuple(r["anchors"]): r["position"] for r in mixed["records"]} == {
        ("0", "1", "2"): "interior",
        ("0", "1", "3", "2"): "no-intersection",
    }

    # On a unit path, R_xy counts the bonds between x and y. Moving the
    # endpoints farther apart preserves R_0x + R_x8 = R_08 for either
    # donor x. Thus the endpoints' midpoint is equidistant from all four
    # selected owners. Other path sites enter the Laplacian, not the owner list.
    length = 8
    long_chain = algebra.small_graph("long-chain", length + 1, [(i, i+1) for i in range(length)])
    distant = query_slot_pair(long_chain, algebra.eye(length), 0, length, 2)
    record, = distant["records"]
    assert record["anchors"] == ["0", "1", "7", "8"]
    assert record["squared_distances"][0][-1] == length
    assert record["weights"] == [F(1, 2), 0, 0, F(1, 2)]
    assert record["position"] == "boundary"
    # For the relative-distance comparison, use label 3: it stays free even
    # at an internal site, whose incident bonds occupy 1 and 2. A missing
    # qualifying local pair would leave us without this benchmark.
    unit_hodge = algebra.eye(length)
    distant_three = query_slot_pair(long_chain, unit_hodge, 0, length, 3)
    far, = distant_three["records"]
    assert far["position"] == "boundary" and far["squared_distances"][0][-1] == length
    for endpoint, direction in [(0, 1), (length, -1)]:
        donor, peer = endpoint + direction, endpoint + 2*direction
        comparison = query_slot_pair(long_chain, unit_hodge, endpoint, peer, 3)
        route = next(r for r in comparison["records"]
                     if r["anchors"] == list(map(str, (endpoint, donor, peer))))
        assert route["position"] == "boundary" and route["squared_distances"][0][-1] == 2
    return dict(mixed_routes=mixed, eight_bond_path=distant,
                eight_bond_slot_three=dict(remote=length, shared_neighbor_at_each_end=2))


def compare_unit_bonds():
    """Compare present distance with the change caused by adding one unit bond.

    Follow the parallel paths in Appendix B. Each target below starts from
    the same zero-carrier geometry. Adding a specified bond here computes
    its structural effect; it does not select or fund an ordinary event.
    """
    names = ["u", "v", "a1", "a2", "a3", "b1", "b2", "b3"]
    u, v, a1, a2, b1, b2 = (names.index(site) for site in ("u", "v", "a1", "a2", "b1", "b2"))
    edges = []
    for branch, outer_slot in enumerate((1, 3, 4), start=1):
        a, b = f"a{branch}", f"b{branch}"
        edges.extend([(("u", outer_slot), (a, 1)), ((a, 3), (b, 1)),
                      ((b, 3), ("v", outer_slot))])
    graph = algebra.graph("three-paths", names, edges)
    zeros = [[F(0)]*len(edges) for _ in edges]
    hodge = carrier_hodge(graph, [1]*len(edges), zeros)
    sites = range(len(names))
    squared = anchor_squared_distances(graph, hodge, sites)

    # Enumerate §3 common-neighbor competitors for the *same* free slot 2.
    # The third branch at u and v uses slot 4, in a different row.
    local = [r["triple"] for r in compatible_assemblies(graph) if r["slot"] == 2]
    peers = {}
    for site, expected in [(u, {"b1", "b2"}), (v, {"a1", "a2"})]:
        triples = [t for t in local if names[site] in (t[0], t[2])]
        peers[names[site]] = []
        for triple in triples:
            peer = triple[2] if triple[0] == names[site] else triple[0]
            i, j, k = (names.index(name) for name in triple)
            triangle = contact_faces(*anchor_gram(graph, hodge, (i, j, k)))
            assert triangle["status"] == "interior"
            assert squared[site][names.index(peer)] == F(10, 9)
            peers[names[site]].append(peer)
        assert set(peers[names[site]]) == expected

    remote = query_slot_pair(graph, hodge, u, v, 2)
    assert len(remote["records"]) == 4 and remote["status"] == "contact"
    for record in remote["records"]:
        assert record["position"] == "interior"
    first_branch = next(r for r in remote["records"] if r["anchors"] == ["u", "a1", "b1", "v"])
    assert first_branch["weights"] == [F(5, 18), F(2, 9), F(2, 9), F(5, 18)]
    assert squared[u][v] == 1 < squared[u][b1]
    assert squared[a1][b1] == squared[a2][b2] == F(7, 9)

    comparisons = {}
    for partner in (v, b1):
        # Append to the original graph each time, using free slot 2 at both ends.
        new_edge = (("u", 2), (names[partner], 2))
        target = algebra.graph("with-unit-bond", names, edges + [new_edge])
        after = anchor_squared_distances(target, algebra.eye(len(edges)+1), sites)
        old_cost = squared[u][partner]
        # κ is the transfer between the proposed bond and the measured pair.
        # Polarization gives it from four source distances. Appendix A's rank-one
        # identity then predicts the drop for *every* probe on the graph.
        for i in sites:
            for j in range(i):
                transfer = (squared[i][partner] + squared[j][u]
                            - squared[i][u] - squared[j][partner]) / 2
                assert squared[i][j] - after[i][j] == transfer**2 / (1 + old_cost)
        comparisons[names[partner]] = dict(
            before=old_cost, after=after[u][partner], endpoint_drop=old_cost-after[u][partner],
            first_branch_drop=squared[a1][b1]-after[a1][b1],
            second_branch_drop=squared[a2][b2]-after[a2][b2],
        )
    assert comparisons["v"] == dict(before=1, after=F(1, 2), endpoint_drop=F(1, 2),
                                    first_branch_drop=F(1, 18), second_branch_drop=F(1, 18))
    assert comparisons["b1"] == dict(before=F(10, 9), after=F(10, 19), endpoint_drop=F(100, 171),
                                     first_branch_drop=F(25, 171), second_branch_drop=F(4, 171))
    return dict(graph=graph["ports"], names=names, squared_distances=squared, slot_two_peers=peers,
                remote_assemblies=remote["records"], proposed_unit_bonds=comparisons)


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--output", type=Path, help="write the exact contacts and distance tables as JSON")
    args = parser.parse_args()
    if not __debug__:
        parser.error("run with assertions enabled to verify the calculations")
    states = four_site_examples()
    print("Free slots 2 at the ends of the four-site chain. The inner vertices own the middle two weights.")
    for label, record in states.items():
        weights = ", ".join(map(str, record["weights"]))
        print(f"{label:8} {record['position']:16} ({weights})")
    catalogue = catalogue_examples()
    print("Port 3 at sites 0 and 2: one of two arm pairs touches.")
    print("Eight-bond unit path: the endpoint midpoint lies on both supports. At label 3, local R = 2, distant R = 8.")
    three_paths = compare_unit_bonds()
    print("Three parallel paths. Candidate   Starting R     Own drop    Drop on a1-b1    Drop on a2-b2")
    for partner, effect in three_paths["proposed_unit_bonds"].items():
        print(f"                       u–{partner:<3} {effect['before']!s:>11} {effect['endpoint_drop']!s:>12}"
              f" {effect['first_branch_drop']!s:>16} {effect['second_branch_drop']!s:>16}")
    if args.output:
        result = dict(four_site_states=states, three_parallel_paths=three_paths, **catalogue)
        args.output.write_text(json.dumps(algebra.encode(result), indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
