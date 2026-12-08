#!/usr/bin/env python3
"""Check the full-Hodge identities and the first-beat contraction exactly."""
from fractions import Fraction as F

from example_cli import run_check


def transpose(a):
    return [list(row) for row in zip(*a)]


def mm(a, b):
    return [[sum(x*y for x, y in zip(row, col)) for col in zip(*b)] for row in a]


def mv(a, b):
    return [sum(x*y for x, y in zip(row, b)) for row in a]


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def eye(n):
    return [[F(i == j) for j in range(n)] for i in range(n)]


def solve(a, b):
    n = len(a)
    aug = [[F(x) for x in row] + [F(y)] for row, y in zip(a, b)]
    for k in range(n):
        pivot = next(i for i in range(k, n) if aug[i][k])
        aug[k], aug[pivot] = aug[pivot], aug[k]
        s = aug[k][k]
        aug[k] = [x/s for x in aug[k]]
        for i in range(n):
            if i != k:
                s = aug[i][k]
                aug[i] = [x-s*y for x, y in zip(aug[i], aug[k])]
    result = [row[-1] for row in aug]
    assert mv(a, result) == b
    return result


def incidence(n, edges):
    b = [[F(0) for _ in edges] for _ in range(n)]
    for e, (i, j) in enumerate(edges):
        b[i][e] += 1
        b[j][e] -= 1
    return b


def laplacian(b, h):
    if not b or not b[0]:
        return [[F(0) for _ in b] for _ in b]
    return mm(mm(b, h), transpose(b))


def demand(n, i, j):
    b = [F(0)]*n
    b[i] += 1
    b[j] -= 1
    return b


def grounded_solve(l, b):
    assert sum(b) == 0
    u = solve([row[:-1] for row in l[:-1]], b[:-1]) + [F(0)]
    assert mv(l, u) == b
    return u


def resistance(l, i, j):
    b = demand(len(l), i, j)
    return dot(b, grounded_solve(l, b))


def positive_pivots(a):
    a = [[F(x) for x in row] for row in a]
    pivots = []
    for k in range(len(a)):
        d = a[k][k]
        assert d > 0
        pivots.append(d)
        for i in range(k+1, len(a)):
            for j in range(k+1, len(a)):
                a[i][j] -= a[i][k]*a[k][j]/d
    return pivots


def main():
    # Full-H example: the square fails the triangle inequality.
    b = incidence(3, [(0, 1), (1, 2)])
    h = [[F(2), F(-1, 2)], [F(-1, 2), F(2)]]
    positive_pivots(h)
    l = laplacian(b, h)
    r01, r12, r02 = resistance(l, 0, 1), resistance(l, 1, 2), resistance(l, 0, 2)
    assert (r01, r12, r02) == (F(8, 15), F(8, 15), F(4, 3))
    assert l[0][2] == F(1, 2) and r02 > r01+r12

    # Finite-change identity, checked with a full non-diagonal increment.
    increment = [[F(1), F(1, 3)], [F(1, 3), F(1)]]
    positive_pivots(increment)
    hp = [[h[i][j]+increment[i][j] for j in range(2)] for i in range(2)]
    lp = laplacian(b, hp)
    pair = demand(3, 0, 2)
    q = mv(transpose(b), grounded_solve(l, pair))
    qp = mv(transpose(b), grounded_solve(lp, pair))
    delta = resistance(lp, 0, 2)-r02
    assert delta == -dot(qp, mv(increment, q)) < 0

    # A cycle-direction Hodge change is invisible to all vertex distances.
    bc = incidence(3, [(0, 1), (1, 2), (2, 0)])
    hc = [[F(i == j)+1 for j in range(3)] for i in range(3)]
    assert laplacian(bc, hc) == laplacian(bc, eye(3))

    # The 15-vertex C_PC reset-origin target used in the paper.
    edges = [(12+i % 3, i) for i in range(9)]
    edges += [(9, 0), (9, 4), (9, 8), (9, 10), (11, 12), (11, 13), (11, 14)]
    b = incidence(15, edges)
    bt = transpose(b)
    l = laplacian(b, eye(16))
    c = [F(709,320), F(1051,640), F(6663,3200), F(77,50), F(3,2),
         F(77,50), F(77,50), F(77,50), F(3,2), F(14,5), F(1), F(0),
         F(21,640), F(651,320), F(21,640)]
    assert sum(c) == 21 and min(c) == 0
    phi = [x/64-((y-2)**3-(y-2)) for x, y in zip(mv(l, c), c)]
    psi = solve([[l[i][j]+F(3,4)*(i == j) for j in range(15)] for i in range(15)], phi)
    flat = [-x/2048 for x in mv(bt, psi)]
    j0 = [-x/1024 for x in mv(bt, phi)]
    le = mm(bt, b)
    y = solve([[le[i][j]+F(3,4)*(i == j) for j in range(16)] for i in range(16)], j0)
    assert flat == [x/2 for x in y]
    assert psi[9]-psi[10] == F(31808809519,87672320000)
    assert flat[12] == -F(31808809519,179552911360000)
    current = [a+x/4 for a, x in zip(j0, y)]
    c1 = [a-32*x for a, x in zip(c, mv(b, current))]
    assert sum(c1) == 21
    assert min(c1) == c1[11] == F(211864336897457,897764556800000) > 0
    assert max(c1) == c1[9] == F(513840554585603,179552911360000) < 4
    pair = demand(15, 10, 1)
    u = grounded_solve(l, pair)
    q = mv(bt, u)
    r0 = dot(pair, u)
    assert r0 == F(28,9) and q[12] == -1
    n = [[abs(x) for x in row] for row in b]
    overlap = mm(transpose(n), n)
    source = [[flat[i]*overlap[i][j]*flat[j]/4 for j in range(16)] for i in range(16)]
    visibility = dot(q, mv(source, q))
    assert visibility == F(22801029232699739017721213788944066539,
                           96864171069608156314114537291776000000000000)
    assert visibility >= flat[12]**2/4 > 0
    trace = sum(source[i][i] for i in range(16))
    assert trace < F(23,10**7) < F(1,64)
    lower = F(31,100)*visibility/(1+F(32,100)*trace)
    upper = F(32,100)*visibility
    assert lower > F(729,10**10) and upper < F(754,10**10)
    # L - (I-11^T/n)/28 is positive on the constant-free quotient.
    shifted = [[l[i][j]-(F(i == j)-F(1,15))/28 for j in range(15)] for i in range(15)]
    pivots = positive_pivots([row[:-1] for row in shifted[:-1]])
    assert F(127,3584) > F(1,64)

    result = dict(status='PASS', arithmetic='Python fractions.Fraction; exact rational operations',
        full_hodge_example=dict(squared_distances=list(map(str,[r01,r12,r02])),positive_nonedge_entry='1/2',square_triangle_fails=True),
        finite_change_identity=dict(exact_difference=str(delta),verified=True),
        cycle_invisibility_verified=True,
        nine_port_witness=dict(vertices=15,edges=16,initial_charge='21',initial_zero_core=True,
            reference_squared_distance=str(r0),private_edge_flat=str(flat[12]),
            visibility=str(visibility),source_trace=str(trace),source_trace_upper='23/10000000',
            post_resource_min=str(min(c1)),post_resource_max=str(max(c1)),post_charge=str(sum(c1)),
            edge_and_vertex_reads_identical=True,all_linear_residuals_exact_zero=True,
            graph_gap_greater_than='1/28',positive_quotient_pivots=len(pivots),
            gamma_assumption='31/100 < (1-exp(-1))/2 < 32/100',
            squared_distance_decrease_enclosure=['729/10000000000','754/10000000000']),
        scope='Exact algebraic examples and rational first-read/continuity/visibility/gap checks. General theorems are proved in the paper. This is not native runtime conformance or an independent replay of complete spark/lifecycle admission.')
    print('PASS: full-H example, finite-change identity, cycle invisibility, and exact nine-port witness algebra.')
    return result


if __name__ == '__main__':
    run_check(main, __doc__)
