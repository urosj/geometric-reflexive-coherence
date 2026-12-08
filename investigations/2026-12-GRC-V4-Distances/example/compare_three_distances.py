#!/usr/bin/env python3
"""Compare structural distance, inverse throughput and response on the 15-vertex graph.

Start with main() and the table in the distance paper's §5. It compares distances
from r to the same targets, using one incoming geometry, one beat of current and
one sampled response per intervention. All scientific comparisons use fractions
or rational bounds. Only the columns printed for inspection use floating point.

Reading alongside the code (paths from this directory):

* [Distance §2: direct and occupied-path Hodge distances](../2026-12-GRC-V4-Distances.md#2-geometric-distance-from-the-structural-hodge)
* [Distance §3: functional distance](../2026-12-GRC-V4-Distances.md#3-functional-distance-from-observed-current)
* [Distance §4: sampled response](../2026-12-GRC-V4-Distances.md#4-operational-separation-from-a-sampled-response)
* [Distance §5: protocol, comparison and controls](../2026-12-GRC-V4-Distances.md#5-worked-example-on-one-nine-port-graph)
* [January RC Geometry §§10.3–10.4: choice of weights and their path costs](../../2026-01-RC-Distance-v4.md#103-edge-weights-intrinsic-length-vs-operational-time)
* [V4 Appendix H.4.1: Candidate C equations](../../../substrates/2026-11-GRC-V4/appendix-h-spark-certificates.md#h41-candidate-c-read-at-fixed-h)
* [V4 Appendix H.5: persistent-carrier update](../../../substrates/2026-11-GRC-V4/appendix-h-spark-certificates.md#h5-the-five-complete-ordinary-maps)
* [V4 Appendix H.7: target bonds and resource transfer](../../../substrates/2026-11-GRC-V4/appendix-h-spark-certificates.md#h7-exact-source-expansion-and-state-transfer)
* [V4 Appendix H.13.1: reset resources before transfer](../../../substrates/2026-11-GRC-V4/appendix-h-spark-certificates.md#h131-first-eight-realizations)
"""
import json
from fractions import Fraction as F
from math import isqrt
from pathlib import Path

from example_cli import run_check
from verify_exact_examples import (
    eye, incidence, laplacian, mm, mv, positive_pivots, resistance, solve, transpose,
)

BASE = Path(__file__).resolve().parent


def sqrt_bounds(x):
    """Enclose the square root of an exact squared Hodge distance (Distance §2)."""
    # k is floor(sqrt(x) * scale), obtained with integer arithmetic. These
    # endpoints allow even an irrational length to enter a certified comparison.
    scale = 10**24
    k = isqrt(x.numerator * scale**2 // x.denominator)
    lo = F(k, scale)
    hi = lo if lo * lo == x else F(k + 1, scale)
    assert lo * lo <= x <= hi * hi
    return lo, hi


def shortest_paths(n, edges, weights):
    """Compute minimum costs and vertex paths for either set of undirected weights.

    Each entry in weights belongs to the physical edge at the same index in edges.
    None denotes an infinite cost. Parallel bonds compete by their individual
    costs. The two callers assign geometric lengths (§2) or inverse throughput (§3).
    """
    distance = [[None] * n for _ in range(n)]
    paths = [[None] * n for _ in range(n)]
    for i in range(n):
        distance[i][i], paths[i][i] = F(0), [i]
    for (i, j), weight in zip(edges, weights):
        if weight is not None and (distance[i][j] is None or weight < distance[i][j]):
            distance[i][j] = distance[j][i] = weight
            paths[i][j], paths[j][i] = [i, j], [j, i]

    # Floyd–Warshall: allow each successive vertex k as a stop along the way.
    for k in range(n):
        for i in range(n):
            for j in range(n):
                if distance[i][k] is None or distance[k][j] is None:
                    continue
                via_k = distance[i][k] + distance[k][j]
                if distance[i][j] is None or via_k < distance[i][j]:
                    distance[i][j] = via_k
                    paths[i][j] = paths[i][k] + paths[k][j][1:]

    for i in range(n):
        for j in range(n):
            assert distance[i][j] == distance[j][i]
            if i == j:
                assert distance[i][j] == 0
            elif distance[i][j] is not None:
                assert distance[i][j] > 0
            for k in range(n):
                if distance[i][k] is not None and distance[k][j] is not None:
                    assert distance[i][j] is not None
                    assert distance[i][j] <= distance[i][k] + distance[k][j]
    return distance, paths


def first_beat(c, b, duration):
    """Advance the reset-origin Candidate C state with incoming H=I (Distance §5).

    c is the site resource C, b the oriented incidence B (rows = sites, columns
    = bonds). The linear equations and admission bounds below use the specific
    parameters of V4 Appendix H.4.1 and the persistent carrier of Appendix H.5.
    """
    n, m = len(c), len(b[0])
    bt = transpose(b)
    vertex_laplacian = laplacian(b, eye(m))
    assert sum(c) == 21 and all(0 <= value <= 4 for value in c)

    # Potential Phi = BBᵀC/64 − s(C), with s(C) = (C−2)³ − (C−2).
    # Bᵀ converts the resulting site potentials to signed edge differences.
    phi = [
        laplacian_value / 64 - ((value - 2)**3 - (value - 2))
        for laplacian_value, value in zip(mv(vertex_laplacian, c), c)
    ]
    j0 = [-difference / 1024 for difference in mv(bt, phi)]

    edge_laplacian = mm(bt, b)
    edge_system = [
        [edge_laplacian[i][j] + F(3, 4) * (i == j) for j in range(m)]
        for i in range(m)
    ]
    y = solve(edge_system, j0)

    # The same read can be solved on vertices: Bᵀ intertwines BBᵀ and BᵀB.
    # Agreement of the two exact solutions checks the orientation and factors.
    vertex_system = [
        [vertex_laplacian[i][j] + F(3, 4) * (i == j) for j in range(n)]
        for i in range(n)
    ]
    psi = solve(vertex_system, phi)
    assert y == [-difference / 1024 for difference in mv(bt, psi)]

    flat = [value / 2 for value in y]  # f enters the carrier writer.
    current = [base + value / 4 for base, value in zip(j0, y)]  # J enters continuity.
    post = [value - duration * outflow for value, outflow in zip(c, mv(b, current))]
    assert sum(post) == 21 and all(0 < value < 4 for value in post)

    # Each non-loop edge has two endpoints. The positive-semidefinite carrier
    # source S(f) therefore has trace sum(f_e²/2). Starting from Z=0 gives
    # Z_next=(1−exp(−h/32))S(f), so its Frobenius norm is bounded by that trace.
    # Together with the graph gap checked in main(), this keeps the read within
    # the stated geometry domain. The largest degree is below nine-port saturation.
    source_trace = sum(value * value / 2 for value in flat)
    assert source_trace < F(1, 64) and max(map(abs, flat)) < F(1, 32)
    assert max(sum(value != 0 for value in row) for row in b) <= 4
    return dict(
        current=current, flat=flat, post=post, source_trace=source_trace,
        post_min=min(post), post_max=max(post),
    )


def response_table(c, b, protocol):
    """Compare two copies after one beat for each source and target (Distance §4)."""
    op = protocol['operational']
    names = protocol['graph']
    epsilon = F(op['epsilon'])
    threshold = F(op['threshold'])
    duration = F(op['step_duration'])
    reservoir = names.index(op['reservoir'])
    baseline = first_beat(c, b, duration)
    rows, runs = [], []
    for i, source in enumerate(names):
        if i == reservoir:
            continue
        # The source gains precisely what the reservoir supplies. Every other
        # site starts equal in the two runs and can serve as a response target.
        perturbed = c.copy()
        perturbed[i] += epsilon
        perturbed[reservoir] -= epsilon
        run = first_beat(perturbed, b, duration)
        runs.append(dict(
            source=source, post_min=str(run['post_min']), post_max=str(run['post_max']),
            source_trace=str(run['source_trace']), charge='21',
            flat_max=str(max(map(abs, run['flat']))),
        ))
        for j, target in enumerate(names):
            if j in (i, reservoir):
                continue
            delta = (run['post'][j] - baseline['post'][j]) / epsilon
            hit = abs(delta) >= threshold
            # A miss establishes only that the first sample fell below threshold.
            rows.append(dict(
                source=source, target=target, signed_response=str(delta),
                absolute_response=str(abs(delta)), inspection_response=float(abs(delta)),
                threshold=str(threshold), hit=hit,
                sampled_first_arrival=str(duration) if hit else None,
                status='detected-at-first-beat' if hit else 'right-censored',
                censored_lower_bound=None if hit else str(duration),
            ))
    return baseline, rows, runs


def enumerate_source_costs(n, edges, source, lengths, functional_weights):
    """Check the §5 table independently by visiting every simple path from its source."""
    adjacent = [[] for _ in range(n)]
    for edge, (i, j) in enumerate(edges):
        adjacent[i].append((j, edge))
        adjacent[j].append((i, edge))
    lower, upper, functional = [None] * n, [None] * n, [None] * n

    def visit(vertex, seen, lo, hi, cost):
        for best, value in [(lower, lo), (upper, hi), (functional, cost)]:
            if value is not None and (best[vertex] is None or value < best[vertex]):
                best[vertex] = value
        for neighbor, edge in adjacent[vertex]:
            if neighbor in seen:
                continue
            # A zero-throughput edge still contributes a geometric length.
            # Along this path only the functional cost then becomes infinite.
            next_cost = None
            if cost is not None and functional_weights[edge] is not None:
                next_cost = cost + functional_weights[edge]
            visit(neighbor, seen | {neighbor}, lo + lengths[edge][0],
                  hi + lengths[edge][1], next_cost)

    visit(source, {source}, F(0), F(0), F(0))
    return lower, upper, functional


def main():
    """Reproduce the reported rows, directional comparison and uniform control (§5)."""
    protocol_path = BASE / 'three-distance-protocol.json'
    protocol = json.loads(protocol_path.read_text(encoding='utf-8'))
    op = protocol['operational']
    functional = protocol['functional']
    assert op['horizon_beats'] == 1 and functional['window_beats'] == 1
    assert F(functional['regularizer']) == 0 and F(functional['Q_ref']) > 0
    assert F(functional['beat_duration']) == F(op['step_duration'])

    # Appendix H.7: each numbered exterior site belongs to a satellite in
    # cyclic order. Construct the named bonds first, preserving their source
    # orientation. B and the vectors of currents use this same edge order.
    names = protocol['graph']
    assert names == [f'n{i}' for i in range(1, 10)] + ['p', 'r', 'o', 's1', 's2', 's3']
    named_edges = [(f's{1 + i % 3}', f'n{i + 1}') for i in range(9)]
    named_edges += [('p', 'n1'), ('p', 'n5'), ('p', 'n9'), ('p', 'r'),
                    ('o', 's1'), ('o', 's2'), ('o', 's3')]
    n = len(names)
    edges = [(names.index(u), names.index(v)) for u, v in named_edges]
    b = incidence(n, edges)

    # Appendix H.13.1 supplies the reset column. H.7 copies n1..n9, p and r,
    # leaves o empty, and splits the parent's 21/10 over s1, s2, s3.
    parent = F(21, 10)
    c = [
        F(709, 320), F(1051, 640), F(6663, 3200), F(77, 50), F(3, 2),
        F(77, 50), F(77, 50), F(77, 50), F(3, 2),  # n1..n9
        F(14, 5), F(1), F(0),                       # p, r, o
        parent / 64, 31 * parent / 32, parent / 64,  # s1, s2, s3
    ]
    # The reset target starts with Z=0, so its incoming Hodge is the identity.
    # Appendix H.4.1 needs a gap above the constant mode. P=I−11ᵀ/n projects
    # onto mean-zero fields. L−P/28 annihilates constants. Grounding one vertex
    # tests positivity on the remaining modes and certifies λ₂(L)>1/28.
    vertex_laplacian = laplacian(b, eye(len(edges)))
    shifted = [
        [vertex_laplacian[i][j] - (F(i == j) - F(1, n)) / 28 for j in range(n)]
        for i in range(n)
    ]
    positive_pivots([row[:-1] for row in shifted[:-1]])

    # Geometry (§2). resistance() solves the unit-demand problem and returns
    # d_H². Take square roots before assigning the occupied bonds their lengths.
    # Minimizing the lower and upper length bounds separately encloses D_G.
    hodge_sq = [
        [F(0) if i == j else resistance(vertex_laplacian, i, j) for j in range(n)]
        for i in range(n)
    ]
    lengths = [sqrt_bounds(hodge_sq[i][j]) for i, j in edges]
    dg_lo, _ = shortest_paths(n, edges, [lo for lo, hi in lengths])
    dg_hi, _ = shortest_paths(n, edges, [hi for lo, hi in lengths])

    # The baseline supplies the current J for D_F and the unperturbed resource
    # C⁺ for every intervention. Both quantities come from the same first beat.
    baseline, responses, runs = response_table(c, b, protocol)

    # Functional distance (§3). January §10.3(c) motivates inverse flux.
    # The present protocol defines a_e = h |J_e| / Q_ref on each occupied bond.
    # Zero throughput closes that bond to functional paths within this window.
    window, q_ref = F(functional['beat_duration']), F(functional['Q_ref'])
    throughput = [window * abs(current) / q_ref for current in baseline['current']]
    weights = [1 / activity if activity else None for activity in throughput]
    df, paths_f = shortest_paths(n, edges, weights)

    source = names.index(op['default_report_source'])
    assert enumerate_source_costs(n, edges, source, lengths, weights) == (
        dg_lo[source], dg_hi[source], df[source],
    )
    by_pair = {(row['source'], row['target']): row for row in responses}
    table = []
    for target in op['default_report_targets']:
        j = names.index(target)
        h_lo, h_hi = sqrt_bounds(hodge_sq[source][j])
        lo, hi = dg_lo[source][j], dg_hi[source][j]
        cost, path = df[source][j], paths_f[source][j]
        table.append(dict(
            target=target, hodge_squared=str(hodge_sq[source][j]),
            hodge_bounds=list(map(str, [h_lo, h_hi])), hodge_inspection=float((h_lo + h_hi) / 2),
            geometric_path_bounds=list(map(str, [lo, hi])), geometric_path_inspection=float((lo + hi) / 2),
            functional_exact=str(cost) if cost is not None else None,
            functional_inspection=float(cost) if cost is not None else None,
            functional_path=[names[k] for k in path] if path else None,
            response=by_pair[names[source], target],
        ))

    # Compare rankings within each observable. Nonoverlapping geometric bounds
    # certify a strict ordering even where the square roots are irrational.
    reversals = []
    for a in table:
        for other in table:
            ia, ib = names.index(a['target']), names.index(other['target'])
            if dg_hi[source][ia] < dg_lo[source][ib] and df[source][ia] > df[source][ib]:
                reversals.append(dict(geometrically_nearer=a['target'], functionally_nearer=other['target']))
    n1, n3 = names.index('n1'), names.index('n3')
    assert dg_hi[source][n1] < dg_lo[source][n3] and df[source][n1] > df[source][n3]
    left, right = op['reciprocal_check']
    reciprocal = [by_pair[left, right], by_pair[right, left]]
    assert not reciprocal[0]['hit'] and reciprocal[1]['hit']

    # Control (§5). Spreading the same resource uniformly preserves B and H.
    # J then vanishes, but an intervention can still change a target's resource.
    uniform = [F(21, 15)] * n
    neutral, neutral_responses, neutral_runs = response_table(uniform, b, protocol)
    assert all(j == 0 for j in neutral['current']) and neutral['post'] == uniform
    assert neutral['source_trace'] == 0
    uniform_df, _ = shortest_paths(n, edges, [None] * len(edges))
    assert all(uniform_df[i][j] is None for i in range(n) for j in range(n) if i != j)
    neutral_detected = [row for row in neutral_responses if row['hit']]
    neutral_nonzero = [row for row in neutral_responses if F(row['absolute_response']) > 0]
    assert len(neutral_nonzero) == 182 and not neutral_detected
    neutral_n1 = next(row for row in neutral_responses if row['source'] == 'r' and row['target'] == 'n1')
    assert by_pair['r', 'n1']['hit'] and not neutral_n1['hit']

    result = dict(
        schema='grc-three-distance-comparison-v1', status='PASS',
        arithmetic='Exact rational operations and certified integer square-root bounds; decimals are inspection only.',
        background=dict(
            resources=list(map(str, c)), charge='21', H='I_16', Z='0', step='32',
            current=list(map(str, baseline['current'])), post_resources=list(map(str, baseline['post'])),
            source_trace=str(baseline['source_trace']), positive_graph_gap='greater than 1/28',
            graph_edges=[[u, v] for u, v in named_edges],
        ),
        comparison_source=names[source], comparison_table=table,
        geometric_functional_reversals=reversals, reciprocal_response=reciprocal,
        all_responses=responses, perturbed_run_bounds=runs,
        functional_normalized_couplings=list(map(str, throughput)),
        independent_simple_path_enumeration='PASS',
        uniform_control=dict(
            resources='21/15 at all vertices', same_graph_and_H=True,
            all_background_currents_zero=True, ordinary_fixed_point=True,
            functional_off_diagonal_distances='infinite for the zero-floor convention',
            detected_response_count=len(neutral_detected), nonzero_response_count=len(neutral_nonzero),
            largest_response=max(neutral_responses, key=lambda row: F(row['absolute_response'])),
            reciprocal_response=[
                row for row in neutral_responses
                if (row['source'], row['target']) in [(left, right), (right, left)]
            ],
            all_responses=neutral_responses, perturbed_run_bounds=neutral_runs,
        ),
        limits='One committed beat only; nondetections are right-censored, not infinite. Charge-preserving interventions include the declared reservoir p. Full ordinary read and continuity and sufficient source/target resource/carrier/selector bounds are checked; no native runtime or full spark lifecycle replay. The PC carrier writer is bounded symbolically, never rounded and fed back.',
    )
    print('Target    d_H       D_G        D_F       First response   Sampled time')
    for row in table:
        response = row['response']
        time = response['sampled_first_arrival'] or f">{response['censored_lower_bound']}"
        print(f"{row['target']:<6s} {row['hodge_inspection']:9.6f} {row['geometric_path_inspection']:9.6f}"
              f" {row['functional_inspection']:10.3f} {response['inspection_response']:16.9g} {time:>9s}")
    for response in reciprocal:
        print(f"{response['source']} -> {response['target']}: {response['status']}")
    print(f"Uniform control: {len(neutral_nonzero)} nonzero responses, {len(neutral_detected)} detections.")
    return result


if __name__ == '__main__':
    run_check(main, __doc__)
