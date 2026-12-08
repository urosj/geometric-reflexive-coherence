#!/usr/bin/env python3
"""Check the full-Hodge identities and the first-beat contraction exactly.

The Hodge H assigns structural cost to edge differences. A unit demand between
two vertices lets us read their squared distance from a linear solve. First we
vary H by hand on small graphs. Then we let one beat of the published dynamics
supply the change in H and measure its effect on the pair (r, n2).

Read alongside these sections (paths relative to this file):

* Geometric distance and its dual: ../2026-12-GRC-V4-Distances.md#2-geometric-distance-from-the-structural-hodge
* Finite changes and cycle directions: ../2026-12-GRC-V4-Distances.md#what-the-path-lengths-leave-out
* Nine-port experiment: ../2026-12-GRC-V4-Distances.md#5-worked-example-on-one-nine-port-graph
* Next-beat distance bound: ../2026-12-GRC-V4-Distances.md#6-what-these-distances-can-tell-us
* Substrate equations and inputs: ../../../substrates/2026-11-GRC-V4/appendix-h-spark-certificates.md
  See §§H.4.1 (Candidate C read), H.5 (carrier write), H.7 (bonds and reset
  transfer), and H.13.1 (exact resource table).
"""
from fractions import Fraction as F

from example_cli import run_check


def transpose(a):
    return [list(row) for row in zip(*a)]


def mm(a, b):
    """Multiply two matrices stored as lists of rows."""
    return [[sum(x * y for x, y in zip(row, col)) for col in zip(*b)] for row in a]


def mv(a, b):
    """Multiply a matrix by a column vector."""
    return [dot(row, b) for row in a]


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def eye(n):
    return [[F(i == j) for j in range(n)] for i in range(n)]


def solve(a, b):
    """Solve a nonsingular system by Gauss–Jordan elimination over fractions."""
    n = len(a)
    augmented = [[F(x) for x in row] + [F(y)] for row, y in zip(a, b)]
    for k in range(n):
        pivot = next(i for i in range(k, n) if augmented[i][k])
        augmented[k], augmented[pivot] = augmented[pivot], augmented[k]
        scale = augmented[k][k]
        augmented[k] = [x / scale for x in augmented[k]]
        for i in range(n):
            if i != k:
                factor = augmented[i][k]
                augmented[i] = [x - factor * y for x, y in zip(augmented[i], augmented[k])]
    result = [row[-1] for row in augmented]
    assert mv(a, result) == b
    return result


def incidence(n, edges):
    """Build the vertex-by-edge B of §2. An edge i → j contributes +1 at i and −1 at j."""
    b = [[F(0) for _ in edges] for _ in range(n)]
    for edge, (i, j) in enumerate(edges):
        b[i][edge] += 1
        b[j][edge] -= 1
    return b


def laplacian(b, h):
    """Compress the edge form H to the vertex operator L = B H Bᵀ (§2)."""
    if not b or not b[0]:
        return [[F(0) for _ in b] for _ in b]
    return mm(mm(b, h), transpose(b))


def demand(n, i, j):
    """Construct the component-balanced endpoint probe e_i − e_j for a connected graph."""
    b = [F(0)] * n
    b[i] += 1
    b[j] -= 1
    return b


def grounded_solve(l, b):
    """Solve L u = b on a connected graph by fixing the last site's potential to zero.

    L annihilates constants. Grounding picks one solution; all choices give
    the same Bᵀu and bᵀu because b sums to zero.
    """
    assert sum(b) == 0
    u = solve([row[:-1] for row in l[:-1]], b[:-1]) + [F(0)]
    assert mv(l, u) == b
    return u


def resistance(l, i, j):
    """Return d_H(i,j)² = bᵀu from §2. Taking the square root gives the metric."""
    b = demand(len(l), i, j)
    return dot(b, grounded_solve(l, b))


def positive_pivots(a):
    """Certify a symmetric matrix is positive definite by exact Schur complements."""
    a = [[F(x) for x in row] for row in a]
    pivots = []
    for k in range(len(a)):
        d = a[k][k]
        assert d > 0
        pivots.append(d)
        for i in range(k + 1, len(a)):
            for j in range(k + 1, len(a)):
                a[i][j] -= a[i][k] * a[k][j] / d
    return pivots


def check_structural_identities():
    """Work through the path and cycle examples that accompany distance paper §2."""
    # §2, "What the path lengths leave out". These large rational coefficients
    # illustrate the linear algebra on a path. pressure_test.py checks the
    # paper's separate small signed example inside the admitted carrier bounds.
    b = incidence(3, [(0, 1), (1, 2)])
    h = [[F(2), F(-1, 2)], [F(-1, 2), F(2)]]
    positive_pivots(h)
    l = laplacian(b, h)
    r01, r12, r02 = resistance(l, 0, 1), resistance(l, 1, 2), resistance(l, 0, 2)
    assert (r01, r12, r02) == (F(8, 15), F(8, 15), F(4, 3))
    # The off-diagonal coupling in H reaches nonadjacent sites 0 and 2 in L.
    # Their squared distance exceeds the sum of the two adjacent squares.
    assert l[0][2] == F(1, 2) and r02 > r01 + r12

    # For the same endpoint demand, §2 predicts the exact change in R = d_H²
    # from the edge differences q before and q_after after the Hodge update.
    increment = [[F(1), F(1, 3)], [F(1, 3), F(1)]]
    positive_pivots(increment)
    h_after = [[h[i][j] + increment[i][j] for j in range(2)] for i in range(2)]
    l_after = laplacian(b, h_after)
    pair = demand(3, 0, 2)
    q = mv(transpose(b), grounded_solve(l, pair))
    q_after = mv(transpose(b), grounded_solve(l_after, pair))
    delta = resistance(l_after, 0, 2) - r02
    assert delta == -dot(q_after, mv(increment, q)) < 0

    # On a triangle oriented around the cycle, c = (1, 1, 1) has Bc = 0.
    # The all-ones matrix ccᵀ therefore vanishes in B(I + ccᵀ)Bᵀ (§2).
    cycle_incidence = incidence(3, [(0, 1), (1, 2), (2, 0)])
    cycle_hodge = [[F(i == j) + 1 for j in range(3)] for i in range(3)]
    assert laplacian(cycle_incidence, cycle_hodge) == laplacian(cycle_incidence, eye(3))

    return dict(
        full_hodge_example=dict(
            squared_distances=list(map(str, [r01, r12, r02])),
            positive_nonedge_entry='1/2',
            square_triangle_fails=True,
        ),
        finite_change_identity=dict(exact_difference=str(delta), verified=True),
        cycle_invisibility_verified=True,
    )


def check_first_beat():
    """Measure how one ordinary beat changes d_H²(r, n2) in distance paper §6."""
    # Distance paper §5; substrate §§H.7, H.13.1. Order the sites as
    # n1…n9, p, r, o, s1, s2, s3. The nine exterior sites attach cyclically
    # to the satellites. The last three bonds run from the new core o to
    # its satellites. Both published port assignments have this incidence.
    p, r, o = 9, 10, 11
    n2 = 1
    edges = [(12 + i % 3, i) for i in range(9)]
    edges += [(p, 0), (p, 4), (p, 8), (p, r), (o, 12), (o, 13), (o, 14)]
    private_edge = edges.index((p, r))
    b = incidence(15, edges)
    bt = transpose(b)
    l = laplacian(b, eye(16))  # The incoming reset carrier is zero, so H = I.

    # The last three entries split the old central resource 21/10 into
    # shares (1/64, 31/32, 1/64). The new central site starts empty.
    c = [
        F(709, 320), F(1051, 640), F(6663, 3200), F(77, 50), F(3, 2),
        F(77, 50), F(77, 50), F(77, 50), F(3, 2), F(14, 5), F(1), F(0),
        F(21, 640), F(651, 320), F(21, 640),
    ]
    assert sum(c) == 21 and min(c) == 0

    # Distance paper §5, Candidate C (§H.4.1). Solve for y on edges and
    # independently for ψ on vertices. Bᵀ(3I/4 + BBᵀ) = (3I/4 + BᵀB)Bᵀ
    # makes y/2 and −Bᵀψ/2048 two evaluations of the same incoming flat f.
    phi = [lc / 64 - ((v - 2)**3 - (v - 2)) for lc, v in zip(mv(l, c), c)]
    psi = solve([[l[i][j] + F(3, 4) * (i == j) for j in range(15)] for i in range(15)], phi)
    flat = [-x / 2048 for x in mv(bt, psi)]
    j0 = [-x / 1024 for x in mv(bt, phi)]
    edge_laplacian = mm(bt, b)
    y = solve([
        [edge_laplacian[i][j] + F(3, 4) * (i == j) for j in range(16)] for i in range(16)
    ], j0)
    assert flat == [x / 2 for x in y]
    assert psi[p] - psi[r] == F(31808809519, 87672320000)
    assert flat[private_edge] == -F(31808809519, 179552911360000)

    # §5 uses J for the resource write C⁺ = C − 32BJ. §6 uses the flat f
    # from that same read for the geometry write. The two have different roles.
    current = [a + x / 4 for a, x in zip(j0, y)]
    c1 = [v - 32 * outflow for v, outflow in zip(c, mv(b, current))]
    assert sum(c1) == 21
    assert min(c1) == c1[o] == F(211864336897457, 897764556800000) > 0
    assert max(c1) == c1[p] == F(513840554585603, 179552911360000) < 4

    # Distance paper §6. Probe the original geometry from r to n2. The unit
    # demand at the leaf r forces q = Bᵀu to equal −1 on its only bond, p → r.
    pair = demand(15, r, n2)
    u = grounded_solve(l, pair)
    q = mv(bt, u)
    r0 = dot(pair, u)
    assert r0 == F(28, 9) and q[private_edge] == -1

    # §§H.4–H.5 give H_next = I + γ S, where γ = (1 − exp(−1))/2 and
    # S = diag(f) NᵀN diag(f)/4, N = abs(B). S is a Gram matrix. Its
    # quadratic form on q is a sum of squares; the leaf row alone supplies
    # the positive lower bound. Thus this pair feels the written geometry.
    unsigned_incidence = [[abs(x) for x in row] for row in b]
    overlap = mm(transpose(unsigned_incidence), unsigned_incidence)
    source = [[flat[i] * overlap[i][j] * flat[j] / 4 for j in range(16)] for i in range(16)]
    visibility = dot(q, mv(source, q))
    assert visibility == F(22801029232699739017721213788944066539,
                           96864171069608156314114537291776000000000000)
    assert visibility >= flat[private_edge]**2 / 4 > 0
    trace = sum(source[i][i] for i in range(16))
    assert trace < F(23, 10**7) < F(1, 64)

    # Bound the change in R = d_H² without solving at an irrational H_next.
    # On the nonconstant subspace, L = BBᵀ and L + γ B S Bᵀ are the two
    # vertex operators. Since 0 ≤ S ≤ tr(S) I, the inverse-form difference
    # lies between γ qᵀSq / (1 + γ tr(S)) and γ qᵀSq. Alternating Taylor
    # bounds 11/30 < exp(−1) < 3/8 justify the looser rational bounds on γ.
    gamma_lo, gamma_hi = F(31, 100), F(32, 100)
    lower = gamma_lo * visibility / (1 + gamma_hi * trace)
    upper = gamma_hi * visibility
    assert lower > F(729, 10**10) and upper < F(754, 10**10)

    # §H.4.1 assumes the constant eigenmode is separated from all others.
    # The projector I − 11ᵀ/15 removes the constant direction. Grounding the
    # shifted matrix and checking positive pivots proves λ₂(BBᵀ) > 1/28.
    # §H.5.1 gives H ≥ (127/128)I in the admitted signed-carrier neighborhood.
    shifted = [[l[i][j] - (F(i == j) - F(1, 15)) / 28 for j in range(15)] for i in range(15)]
    pivots = positive_pivots([row[:-1] for row in shifted[:-1]])
    assert F(127, 128) / 28 > F(1, 64)

    return dict(
        vertices=15, edges=16, initial_charge='21', initial_zero_core=True,
        reference_squared_distance=str(r0), private_edge_flat=str(flat[private_edge]),
        visibility=str(visibility), source_trace=str(trace), source_trace_upper='23/10000000',
        post_resource_min=str(min(c1)), post_resource_max=str(max(c1)), post_charge=str(sum(c1)),
        edge_and_vertex_reads_identical=True, all_linear_residuals_exact_zero=True,
        graph_gap_greater_than='1/28', positive_quotient_pivots=len(pivots),
        gamma_assumption='31/100 < (1-exp(-1))/2 < 32/100',
        squared_distance_decrease_enclosure=['729/10000000000', '754/10000000000'],
    )


def main():
    result = dict(
        status='PASS',
        arithmetic='Python fractions.Fraction; exact rational operations',
        **check_structural_identities(),
        nine_port_witness=check_first_beat(),
        scope=(
            'Exact algebraic examples and rational first-read/continuity/visibility/gap checks. '
            'General theorems are proved in the paper. This is not native runtime conformance '
            'or an independent replay of complete spark/lifecycle admission.'
        ),
    )
    print('PASS: full-H example, finite-change identity, cycle invisibility, and exact nine-port witness algebra.')
    return result


if __name__ == '__main__':
    run_check(main, __doc__)
