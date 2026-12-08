#!/usr/bin/env python3
"""Compare structural distance, inverse throughput and response on the 15-vertex graph."""
import json
from fractions import Fraction as F
from math import isqrt
from pathlib import Path

from example_cli import run_check
from verify_exact_examples import (
    incidence, eye, transpose, mm, mv, solve, laplacian, resistance,
    positive_pivots,
)

BASE = Path(__file__).resolve().parent


def sqrt_bounds(x):
    scale = 10**24
    k = isqrt(x.numerator*scale**2//x.denominator)
    lo = F(k, scale)
    hi = lo if lo*lo == x else F(k+1, scale)
    assert lo*lo <= x <= hi*hi
    return lo, hi


def shortest_paths(n, edges, weights):
    d = [[None]*n for _ in range(n)]
    paths = [[None]*n for _ in range(n)]
    for i in range(n):
        d[i][i], paths[i][i] = F(0), [i]
    for (i, j), w in zip(edges, weights):
        if w is not None and (d[i][j] is None or w < d[i][j]):
            d[i][j] = d[j][i] = w
            paths[i][j], paths[j][i] = [i, j], [j, i]
    for k in range(n):
        for i in range(n):
            for j in range(n):
                if d[i][k] is not None and d[k][j] is not None:
                    v = d[i][k]+d[k][j]
                    if d[i][j] is None or v < d[i][j]:
                        d[i][j] = v
                        paths[i][j] = paths[i][k]+paths[k][j][1:]
    for i in range(n):
        for j in range(n):
            assert d[i][j] == d[j][i]
            assert d[i][j] is None or (d[i][j] == 0 if i == j else d[i][j] > 0)
            for k in range(n):
                if d[i][k] is not None and d[k][j] is not None:
                    assert d[i][j] is not None and d[i][j] <= d[i][k]+d[k][j]
    return d, paths


def first_beat(c, b, duration):
    """Both exact read factorizations, full continuity, and sufficient bounds."""
    n, m = len(c), len(b[0])
    bt = transpose(b)
    l = laplacian(b, eye(m))
    assert sum(c) == 21 and all(0 <= v <= 4 for v in c)
    phi = [x/64-((v-2)**3-(v-2)) for x, v in zip(mv(l, c), c)]
    j0 = [-v/1024 for v in mv(bt, phi)]
    le = mm(bt, b)
    y = solve([[le[i][j]+F(3,4)*(i == j) for j in range(m)] for i in range(m)], j0)
    psi = solve([[l[i][j]+F(3,4)*(i == j) for j in range(n)] for i in range(n)], phi)
    assert y == [-v/1024 for v in mv(bt, psi)]
    flat = [v/2 for v in y]
    current = [v+w/4 for v, w in zip(j0, y)]
    post = [v-duration*w for v, w in zip(c, mv(b, current))]
    assert sum(post) == 21 and all(0 < v < 4 for v in post)
    # S = Diag(flat) |B|^T |B| Diag(flat)/4 is PSD and star supported.
    source_trace = sum(v*v/2 for v in flat)
    assert source_trace < F(1,64) and max(map(abs, flat)) < F(1,32)
    # Z+ = (1-exp(-1))*S: its Frobenius norm is below trace(S).
    # Thus H+ >= I. Together with the graph gap this preserves selector separation.
    # Degree <=4 means no saturated-expansion dispatcher query can select a parent.
    assert max(sum(v != 0 for v in row) for row in b) <= 4
    return dict(current=current, flat=flat, post=post, source_trace=source_trace,
                post_min=min(post), post_max=max(post))


def response_table(c, b, protocol):
    op = protocol['operational']
    names = protocol['graph']
    n = len(c)
    epsilon, threshold, duration = F(op['epsilon']), F(op['threshold']), F(op['step_duration'])
    reservoir = names.index(op['reservoir'])
    baseline = first_beat(c, b, duration)
    rows = []
    runs = []
    for i in range(n):
        if i == reservoir:
            continue
        perturbed = c.copy()
        perturbed[i] += epsilon
        perturbed[reservoir] -= epsilon
        run = first_beat(perturbed, b, duration)
        runs.append(dict(source=names[i],post_min=str(run['post_min']),
            post_max=str(run['post_max']),source_trace=str(run['source_trace']),
            charge='21',flat_max=str(max(map(abs,run['flat'])))))
        for j in range(n):
            if j in (i, reservoir):
                continue
            delta = (run['post'][j]-baseline['post'][j])/epsilon
            rows.append(dict(source=names[i],target=names[j],signed_response=str(delta),
                absolute_response=str(abs(delta)),inspection_response=float(abs(delta)),
                threshold=str(threshold),hit=abs(delta) >= threshold,
                sampled_first_arrival=str(duration) if abs(delta) >= threshold else None,
                status='detected-at-first-beat' if abs(delta) >= threshold else 'right-censored',
                censored_lower_bound=None if abs(delta) >= threshold else str(duration)))
    return baseline, rows, runs


def main():
    protocol_path = BASE/'three-distance-protocol.json'
    protocol = json.loads(protocol_path.read_text(encoding='utf-8'))
    assert protocol['operational']['horizon_beats'] == 1
    assert protocol['functional']['window_beats'] == 1
    assert F(protocol['functional']['regularizer']) == 0
    assert F(protocol['functional']['Q_ref']) > 0
    assert F(protocol['functional']['beat_duration']) == F(protocol['operational']['step_duration'])
    names = protocol['graph']
    assert names == [f'n{i}' for i in range(1, 10)]+['p','r','o','s1','s2','s3']
    n = len(names)
    edges = [(12+i % 3, i) for i in range(9)]
    edges += [(9, 0), (9, 4), (9, 8), (9, 10), (11, 12), (11, 13), (11, 14)]
    b = incidence(n, edges)
    l = laplacian(b, eye(len(edges)))
    shifted = [[l[i][j]-(F(i == j)-F(1,n))/28 for j in range(n)] for i in range(n)]
    positive_pivots([row[:-1] for row in shifted[:-1]])
    c = [F(709,320), F(1051,640), F(6663,3200), F(77,50), F(3,2),
         F(77,50), F(77,50), F(77,50), F(3,2), F(14,5), F(1), F(0),
         F(21,640), F(651,320), F(21,640)]
    baseline, responses, runs = response_table(c, b, protocol)
    hodge_sq = [[F(0) if i == j else resistance(l, i, j) for j in range(n)] for i in range(n)]
    costs = [sqrt_bounds(hodge_sq[i][j]) for i, j in edges]
    dg_lo, _ = shortest_paths(n, edges, [x[0] for x in costs])
    dg_hi, _ = shortest_paths(n, edges, [x[1] for x in costs])
    window, q_ref = F(protocol['functional']['beat_duration']), F(protocol['functional']['Q_ref'])
    af = [window*abs(j)/q_ref for j in baseline['current']]
    df, paths_f = shortest_paths(n, edges, [1/v if v else None for v in af])
    # Independently enumerate simple paths from the displayed source and compare
    # minima to Floyd-Warshall. This small graph has two independent cycles.
    source = names.index(protocol['operational']['default_report_source'])
    adjacency = [[] for _ in range(n)]
    for e,(i,j) in enumerate(edges):
        adjacency[i].append((j,e)); adjacency[j].append((i,e))
    enum_lo, enum_hi, enum_f = [None]*n, [None]*n, [None]*n
    def visit(v, seen, lo, hi, fcost):
        for arr,val in [(enum_lo,lo),(enum_hi,hi),(enum_f,fcost)]:
            if val is not None and (arr[v] is None or val < arr[v]): arr[v] = val
        for w,e in adjacency[v]:
            if w not in seen:
                visit(w,seen|{w},lo+costs[e][0],hi+costs[e][1],
                      None if fcost is None or not af[e] else fcost+1/af[e])
    visit(source,{source},F(0),F(0),F(0))
    assert enum_lo == dg_lo[source] and enum_hi == dg_hi[source] and enum_f == df[source]
    table = []
    for target in protocol['operational']['default_report_targets']:
        j = names.index(target)
        r = next(r for r in responses if r['source']==names[source] and r['target']==target)
        h_lo,h_hi = sqrt_bounds(hodge_sq[source][j])
        table.append(dict(target=target,hodge_squared=str(hodge_sq[source][j]),
            hodge_bounds=list(map(str,[h_lo,h_hi])),hodge_inspection=float((h_lo+h_hi)/2),
            geometric_path_bounds=list(map(str,[dg_lo[source][j],dg_hi[source][j]])),
            geometric_path_inspection=float((dg_lo[source][j]+dg_hi[source][j])/2),
            functional_exact=str(df[source][j]) if df[source][j] is not None else None,
            functional_inspection=float(df[source][j]) if df[source][j] is not None else None,
            functional_path=[names[k] for k in paths_f[source][j]] if paths_f[source][j] else None,
            response=r))
    reversals = []
    for a in table:
        for other in table:
            ia, ib = names.index(a['target']), names.index(other['target'])
            if dg_hi[source][ia] < dg_lo[source][ib] and df[source][ia] > df[source][ib]:
                reversals.append(dict(geometrically_nearer=a['target'],functionally_nearer=other['target']))
    left,right=protocol['operational']['reciprocal_check']
    reciprocal=[next(r for r in responses if r['source']==i and r['target']==j) for i,j in [(left,right),(right,left)]]
    # Exact checks of the two comparisons promoted into the paper.
    assert dg_hi[source][names.index('n1')] < dg_lo[source][names.index('n3')]
    assert df[source][names.index('n1')] > df[source][names.index('n3')]
    assert not reciprocal[0]['hit'] and reciprocal[1]['hit']

    uniform=[F(21,15)]*n
    neutral, neutral_responses, neutral_runs = response_table(uniform,b,protocol)
    assert all(j == 0 for j in neutral['current']) and neutral['post'] == uniform
    assert neutral['source_trace'] == 0
    uniform_df,_=shortest_paths(n,edges,[None]*len(edges))
    assert all(uniform_df[i][j] is None for i in range(n) for j in range(n) if i != j)
    neutral_detected=[r for r in neutral_responses if r['hit']]
    neutral_nonzero=[r for r in neutral_responses if F(r['absolute_response']) > 0]
    assert len(neutral_nonzero) == 182 and not neutral_detected
    baseline_n1=next(r for r in responses if r['source']=='r' and r['target']=='n1')
    neutral_n1=next(r for r in neutral_responses if r['source']=='r' and r['target']=='n1')
    assert baseline_n1['hit'] and not neutral_n1['hit']

    result=dict(schema='grc-three-distance-comparison-v1',status='PASS',
        arithmetic='Exact rational operations and certified integer square-root bounds; decimals are inspection only.',
        background=dict(resources=list(map(str,c)),charge='21',H='I_16',Z='0',step='32',
            current=list(map(str,baseline['current'])),post_resources=list(map(str,baseline['post'])),
            source_trace=str(baseline['source_trace']),positive_graph_gap='greater than 1/28',
            graph_edges=[[names[i],names[j]] for i,j in edges]),
        comparison_source=names[source],comparison_table=table,
        geometric_functional_reversals=reversals,reciprocal_response=reciprocal,
        all_responses=responses,perturbed_run_bounds=runs,
        functional_normalized_couplings=list(map(str,af)),
        independent_simple_path_enumeration='PASS',
        uniform_control=dict(resources='21/15 at all vertices',same_graph_and_H=True,
            all_background_currents_zero=True,ordinary_fixed_point=True,
            functional_off_diagonal_distances='infinite for the zero-floor convention',
            detected_response_count=len(neutral_detected),
            nonzero_response_count=len(neutral_nonzero),
            largest_response=max(neutral_responses,key=lambda r:F(r['absolute_response'])),
            reciprocal_response=[r for r in neutral_responses if (r['source'],r['target']) in [(left,right),(right,left)]],
            all_responses=neutral_responses,perturbed_run_bounds=neutral_runs),
        limits='One committed beat only; nondetections are right-censored, not infinite. Charge-preserving interventions include the declared reservoir p. Full ordinary read and continuity and sufficient source/target resource/carrier/selector bounds are checked; no native runtime or full spark lifecycle replay. The PC carrier writer is bounded symbolically, never rounded and fed back.')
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
