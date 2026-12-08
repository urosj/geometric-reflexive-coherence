#!/usr/bin/env python3
"""Check how scalar, local and directional energy differ on finite graphs.

Start with check_path(). It uses a test field on three vertices and assigns
each bond's quadratic cost to its two ends. check_ordinary_path() then
changes this *same* graph's incoming geometry by one physical beat.
Use --output FILE to keep the exact fractions behind the displayed values.

Read these sections alongside the calculations:
  Energy §§1–3, scalar and local energy:
    ../2026-12-GRC-V4-Geometric-Energy.md#1-a-contrast-on-two-bonds
    ../2026-12-GRC-V4-Geometric-Energy.md#2-what-the-full-distance-table-determines
    ../2026-12-GRC-V4-Geometric-Energy.md#3-where-the-energy-is-assigned
  Energy §§4–6, cycle, ordinary beat and port-row measurements:
    ../2026-12-GRC-V4-Geometric-Energy.md#4-a-cycle-that-changes-local-distance
    ../2026-12-GRC-V4-Geometric-Energy.md#5-one-beat-on-a-three-site-path
    ../2026-12-GRC-V4-Geometric-Energy.md#6-which-row-readings-a-scalar-field-can-realize
"""

import argparse
import json
from fractions import Fraction as F
from math import factorial
from pathlib import Path

from energy_algebra import (
    add,
    demand,
    dot,
    eye,
    first_pc_beat,
    graph,
    inverse,
    laplacian,
    mm,
    mv,
    positive_pivots,
    published,
    quotient_solve,
    scaled,
    small_graph,
    transpose,
    validate_subject,
)

# §1 uses 1/1024 to compare two small signed couplings. It is an example
# parameter. validate_subject() checks the carrier bound for each actual H.
DELTA = F(1, 1024)


def zeros(n, m):
    return [[F(0) for _ in range(m)] for _ in range(n)]


def outer(x, y):
    return [[a * b for b in y] for a in x]


def psd(a):
    """Exact symmetric elimination, including singular/empty forms."""
    assert a == transpose(a)
    a = [row[:] for row in a]
    for k in range(len(a)):
        d = a[k][k]
        assert d >= 0
        if not d:
            assert all(a[i][k] == 0 for i in range(k + 1, len(a)))
            continue
        for i in range(k + 1, len(a)):
            for j in range(k + 1, len(a)):
                a[i][j] -= a[i][k] * a[k][j] / d


def range_solve(a, b):
    """Return a solution, or None for an infeasible output; never project b."""
    rows, cols = len(a), len(a[0]) if a else 0
    aug = [[F(x) for x in row] + [F(y)] for row, y in zip(a, b)]
    pivots = []
    for col in range(cols):
        r = len(pivots)
        pivot = next((i for i in range(r, rows) if aug[i][col]), None)
        if pivot is None:
            continue
        aug[r], aug[pivot] = aug[pivot], aug[r]
        d = aug[r][col]
        aug[r] = [x / d for x in aug[r]]
        for i in range(rows):
            if i != r:
                d = aug[i][col]
                aug[i] = [x - d * y for x, y in zip(aug[i], aug[r])]
        pivots.append(col)
    if any(not any(row[:cols]) and row[-1] for row in aug):
        return None
    x = [F(0)] * cols
    for r, col in enumerate(pivots):
        x[col] = aug[r][-1]
    assert mv(a, x) == b
    return x


def scalar_inverse(g, h):
    """Construct K = L⁺ and check the identities LK = KL = P (§2).

    P removes component means. Column j of K solves L u = P e_j.
    Grounding one vertex makes each solve unique; then subtracting the
    component mean puts all the columns in the same zero-mean convention.
    """
    n = len(g['names'])
    l = laplacian(g['B'], h)
    p = eye(n)
    for component in g['components']:
        for i in component:
            for j in component:
                p[i][j] -= F(1, len(component))
    columns = []
    for rhs in transpose(p):
        u = quotient_solve(g, l, rhs)
        for component in g['components']:
            mean = sum(u[i] for i in component) / len(component)
            for i in component:
                u[i] -= mean
        columns.append(u)
    k = transpose(columns)
    assert k == transpose(k) and mm(l, k) == p and mm(k, l) == p
    psd(k)
    return l, k, p


def equal_star(g, h):
    """Share each H[e,f] equally across vertices incident to both bonds (§3).

    On a simple path a diagonal has two owners, while the coupling between
    neighboring bonds belongs wholly to their common vertex. A loop belongs
    once to its vertex even though it occupies two ports there.
    """
    m = len(h)
    stars = [[e for e, uv in enumerate(g['edges']) if v in uv] for v in range(len(g['names']))]
    counts = [[sum(e in s and f in s for s in stars) for f in range(m)] for e in range(m)]
    local = []
    assembled = zeros(m, m)
    for s in stars:
        block = [[h[e][f] / counts[e][f] for f in s] for e in s]
        positive_pivots(block)
        # Unit-reference C_PC lower bound, including loops and parallel edges.
        psd(add(block, scaled(eye(len(s)), -F(63, 128))))
        for i, e in enumerate(s):
            for j, f in enumerate(s):
                assembled[e][f] += block[i][j]
        local.append(block)
    assert assembled == h
    return stars, local


def local_operators(g, stars, local):
    """Turn each star block into a site-field operator so fᵀ A_v f is its cost."""
    n = len(g['names'])
    bt = transpose(g['B'])
    out = []
    for s, block in zip(stars, local):
        a = [bt[e] for e in s]
        out.append(mm(mm(transpose(a), block), a) if s else zeros(n, n))
    return out


def row_map(g, vertex, star):
    """Average incoming signed bond values over the three native port rows (§6).

    Ports 1–3, 4–6 and 7–9 form the rows. A tail contributes minus its
    outward-oriented bond value, a head contributes plus. Count occupied
    slots, so a loop contributes at both ends and an empty row stays zero.
    """
    q = zeros(3, len(star))
    count = [0] * 3
    for e, record in enumerate(g['ports']):
        for endpoint, sign in [('tail', -1), ('head', 1)]:
            name, port = record[endpoint]
            if name == g['names'][vertex]:
                row = (port - 1) // 3
                q[row][star.index(e)] += sign
                count[row] += 1
    for row in range(3):
        if count[row]:
            q[row] = [x / count[row] for x in q[row]]
    return q


def quotient_value(covariance, y):
    """Compute yᵀ G⁺ y on the attainable outputs of a measurement (§§2, 6).

    First solve G x = y, possibly singular. Any two solutions differ by a
    kernel vector orthogonal to y, hence both give the same cost yᵀx.
    An inconsistent equation has no feasible measurement with this output.
    """
    solution = range_solve(covariance, y)
    return None if solution is None else dot(y, solution)


def local_certificate(g, stars, local, pair, f, weights, mu=None):
    """Prove that f minimizes the largest local charge for a unit contrast (§3).

    A concrete f bounds the minimum from above. Each vertex gets weight
    w_v ≥ 0, with sum one. The weighted average is a lower bound for the
    largest charge of *any* field. A certificate makes these bounds meet.
    """
    n = len(g['names'])
    mu = mu or [F(1)] * n
    assert len(mu) == n and all(v > 0 for v in mu)
    assert len(weights) == n and min(weights) >= 0 and sum(weights) == 1
    b = demand(n, *pair)
    assert dot(b, f) == 1
    ops = local_operators(g, stars, local)
    m = zeros(n, n)
    for a, w, mass in zip(ops, weights, mu):
        psd(a)
        m = add(m, scaled(a, w / mass))
    values = [dot(f, mv(a, f)) / mass for a, mass in zip(ops, mu)]
    kappa = max(values)
    assert kappa > 0 and mv(m, f) == [kappa * x for x in b]
    # Every other unit-contrast field is f + u with bᵀu = 0. Because
    # M f = kappa b, its weighted cost is kappa + uᵀ M u ≥ kappa.
    assert dot(f, mv(m, f)) == kappa
    _, k, _ = scalar_inverse(g, assemble(g, stars, local))
    r = dot(b, mv(k, b))
    assert min(mu) * r <= 1 / kappa <= sum(mu) * r
    return {
        'pair': list(pair),
        'field': f,
        'multipliers': weights,
        'measures': mu,
        'normalized_local_energies': values,
        'kappa': kappa,
        'local_distance_squared': 1 / kappa,
        'hodge_distance_squared': r,
    }


def assemble(g, stars, local):
    h = zeros(len(g['edges']), len(g['edges']))
    for s, block in zip(stars, local):
        for i, e in enumerate(s):
            for j, f in enumerate(s):
                h[e][f] += block[i][j]
    return h


def rational_json(value):
    if isinstance(value, F):
        return str(value)
    if isinstance(value, dict):
        return {k: rational_json(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [rational_json(v) for v in value]
    return value


def register(graphs, states, g, h, state):
    """Check the graph and energy identities, then record this Hodge state once."""
    if g['name'] not in graphs:
        graphs[g['name']] = {
            'vertices': g['names'],
            'ports': g['ports'],
            'components': g['components'],
        }
    key = g['name'] + '/' + state
    assert key not in states
    admission = validate_subject(g, h)
    stars, local = equal_star(g, h)
    # Squared distances form R. Centering both axes discards the diagonal
    # offsets, leaving −2K. Recover K using only the table entries (§2).
    l, k, _ = scalar_inverse(g, h)
    for component in g['components']:
        r = [[k[i][i] + k[j][j] - 2 * k[i][j] for j in component] for i in component]
        center = [
            [F(i == j) - F(1, len(component)) for j in range(len(component))]
            for i in range(len(component))
        ]
        assert scaled(mm(mm(center, r), center), -F(1, 2)) == [
            [k[i][j] for j in component] for i in component
        ]
        if len(component) > 1:
            t = transpose([demand(len(l), i, component[-1]) for i in component[:-1]])
            gram = mm(mm(transpose(t), k), t)
            positive_pivots(gram)
            target = [F((-1) ** i, i + 1) for i in range(len(component) - 1)]
            dual = mv(inverse(gram), target)
            minimizer = mv(mm(k, t), dual)
            assert mv(transpose(t), minimizer) == target
            assert mv(l, minimizer) == mv(t, dual)
            assert dot(minimizer, mv(l, minimizer)) == dot(target, dual)
    # Local scalar operators sum to the full scalar operator.
    ops = local_operators(g, stars, local)
    total = zeros(len(l), len(l))
    for a in ops:
        total = add(total, a)
    assert total == l
    # Turn every second arrow around. Its B column, row-map column, and
    # H coordinate all change sign together; actual measurements are invariant.
    signs = [F(-1 if e % 2 == 0 else 1) for e in range(len(h))]
    flipped = graph(
        g['name'] + '-orientation-check',
        g['names'],
        [
            (tuple(e['head']), tuple(e['tail']))
            if signs[i] == -1
            else (tuple(e['tail']), tuple(e['head']))
            for i, e in enumerate(g['ports'])
        ],
    )
    flipped_hodge = [[h[i][j] * signs[i] * signs[j] for j in range(len(h))] for i in range(len(h))]
    assert laplacian(flipped['B'], flipped_hodge) == l
    for v, (s, block) in enumerate(zip(stars, local)):
        q = row_map(g, v, s)
        flipped_rows = row_map(flipped, v, s)
        assert flipped_rows == [[x * signs[e] for x, e in zip(row, s)] for row in q]
        a = mm(q, [transpose(g['B'])[e] for e in s]) if s else zeros(3, len(l))
        psd(mm(mm(a, k), transpose(a)))
        if s:
            covariance = mm(mm(q, inverse(block)), transpose(q))
            flipped_block = [
                [block[i][j] * signs[e] * signs[f] for j, f in enumerate(s)]
                for i, e in enumerate(s)
            ]
            assert covariance == mm(
                mm(flipped_rows, inverse(flipped_block)), transpose(flipped_rows)
            )
            psd(covariance)
    states[key] = {
        'graph_ref': g['name'],
        'hodge': {
            'reference': 'identity',
            'upper_triangle_delta': [
                [i, j, h[i][j] - F(i == j)]
                for i in range(len(h))
                for j in range(i, len(h))
                if h[i][j] != F(i == j)
            ],
        },
        'admission': admission,
        'allocation_reconstruction_and_lower_bound': 'PASS',
        'scalar_distance_reconstruction': 'PASS',
        'row_orientation_covariance': 'PASS',
    }
    return stars, local, k


def check_single_edge(register, certificates):
    """Compare allocations on one identical physical bond (§3)."""
    single = small_graph('single-edge', 2, [(0, 1)])
    stars, local, _ = register(single, eye(1), 'reference')
    certificates['single-equal'] = local_certificate(
        single, stars, local, (0, 1), [F(1), F(0)], [F(1), F(0)]
    )
    uneven = [[[F(1, 4)]], [[F(3, 4)]]]
    assert assemble(single, stars, uneven) == eye(1)
    certificates['single-unequal'] = local_certificate(
        single, stars, uneven, (0, 1), [F(1), F(0)], [F(0), F(1)]
    )
    register(single, [[1 + DELTA]], 'positive-increment')
    uneven_plus = [[[F(1, 4) + DELTA]], [[F(3, 4)]]]
    certificates['single-unequal-growth'] = local_certificate(
        single, stars, uneven_plus, (0, 1), [F(1), F(0)], [F(0), F(1)]
    )
    assert certificates['single-equal']['local_distance_squared'] == 2
    assert certificates['single-unequal']['local_distance_squared'] == F(4, 3)
    assert certificates['single-unequal-growth']['local_distance_squared'] == F(4, 3)
    assert certificates['single-unequal-growth']['hodge_distance_squared'] < 1
    certificates['single-weighted-measure'] = local_certificate(
        single, stars, local, (0, 1), [F(1), F(0)], [F(1), F(0)], [F(1, 2), F(2)]
    )
    semidefinite = [[[F(0)]], [[F(1)]]]
    assert assemble(single, stars, semidefinite) == eye(1)
    certificates['single-semidefinite'] = local_certificate(
        single, stars, semidefinite, (0, 1), [F(1), F(0)], [F(0), F(1)]
    )
    assert certificates['single-semidefinite']['local_distance_squared'] == 1
    return {'unequal': uneven, 'unequal_growth': uneven_plus, 'semidefinite': semidefinite}


def check_path(register, certificates, findings):
    """Prescribe one or two contrasts on the three-vertex path (§§1–3)."""
    path = small_graph('three-path', 3, [(0, 1), (1, 2)])
    stars, local, k = register(path, eye(2), 'reference')
    # Each drop is 1/2, so the two bond charges sum to 1/4 + 1/4 = 1/2.
    # Splitting each equally between its ends leaves the center with 1/4.
    field = [F(1, 2), F(0), F(-1, 2)]
    drops = mv(transpose(path['B']), field)
    assert drops == [F(1, 2), F(1, 2)] and dot(drops, drops) == F(1, 2)
    certificates['path-end'] = local_certificate(
        path, stars, local, (0, 2), field, [F(0), F(1), F(0)]
    )
    assert certificates['path-end']['normalized_local_energies'] == [F(1, 8), F(1, 4), F(1, 8)]
    certificates['path-adjacent'] = local_certificate(
        path, stars, local, (0, 1), [F(1), F(0), F(0)], [F(1), F(0), F(0)]
    )
    assert certificates['path-end']['local_distance_squared'] == 4
    assert certificates['path-adjacent']['local_distance_squared'] == 2
    # Same-row averaging loses a positive-energy local contrast.
    rows = row_map(path, 1, stars[1])
    hidden = [F(1), F(1)]
    assert mv(rows, hidden) == [0, 0, 0] and dot(hidden, mv(local[1], hidden)) == 1
    findings['same_row_kernel'] = {
        'graph_ref': path['name'],
        'vertex': 1,
        'Q': rows,
        'hidden_one_form': hidden,
        'local_energy': F(1),
    }
    # Prescribe the two endpoint values relative to the center (§2). Then
    # ask twice for the same contrast. The first request can equal the
    # second; contradictory values [1, −1] have no realizing field.
    l = laplacian(path['B'], eye(2))
    t = transpose([demand(3, 0, 1), demand(3, 2, 1)])
    gram = mm(mm(transpose(t), k), t)
    assert gram == eye(2)
    y = [F(2, 3), F(-1, 4)]
    dual = mv(inverse(gram), y)
    optimizer = mv(mm(k, t), dual)
    assert mv(transpose(t), optimizer) == y
    assert dot(optimizer, mv(l, optimizer)) == dot(y, dual)
    repeated_probe = transpose([demand(3, 0, 1), demand(3, 0, 1)])
    repeated_gram = mm(mm(transpose(repeated_probe), k), repeated_probe)
    assert quotient_value(repeated_gram, [F(1), F(-1)]) is None
    assert quotient_value(repeated_gram, [F(1), F(1)]) == 1
    findings['trace_quotient'] = {
        'graph_ref': path['name'],
        'Gram': gram,
        'prescribed_trace': y,
        'optimizer': optimizer,
        'minimum_energy': dot(y, dual),
        'dependent_output_rejected': [1, -1],
    }
    return path


def check_signed_bonds(path):
    """Repeat the opening path experiment with opposite couplings (§1)."""
    results = {}
    for sign, t in [('positive', DELTA), ('negative', -DELTA)]:
        h = [[F(1), t], [t, F(1)]]
        validate_subject(path, h)
        _, k, _ = scalar_inverse(path, h)
        bond_pairs = [(0, 1), (1, 2), (0, 2)]
        squared = []
        for u, v in bond_pairs:
            b = demand(3, u, v)
            squared.append(dot(b, mv(k, b)))
        # Changing the sign of t leaves both bond lengths the same. The
        # cross term 2 t g₁ g₂ changes the cost of the endpoint contrast.
        drops = [F(1, 2), F(1, 2)]
        minimum = dot(drops, mv(h, drops))
        assert squared[:2] == [1 / (1 - t * t)] * 2
        assert minimum == (1 + t) / 2 == 1 / squared[2]
        results[sign] = {
            't': t,
            'adjacent_distances_squared': squared[:2],
            'direct_distance_squared': squared[2],
            'minimum_unit_cost': minimum,
        }
    return results


def check_cycle(register, certificates, findings):
    """Increase the Hodge in a cycle direction and check both metrics (§4)."""
    triangle = small_graph('oriented-triangle', 3, [(0, 1), (1, 2), (2, 0)])
    for sign in [0, 1, -1]:
        t = sign * DELTA
        # A unit circulation has zero divergence at every vertex, so its
        # outer product is invisible in B H Bᵀ. Each local star sees two
        # cycle bonds and can still charge for their coupling.
        cycle = [F(1)] * 3
        assert mv(triangle['B'], cycle) == [0, 0, 0]
        h = add(eye(3), scaled(outer(cycle, cycle), t))
        stars, local, _ = register(triangle, h, 'cycle-' + str(sign))
        assert laplacian(triangle['B'], h) == laplacian(triangle['B'], eye(3))
        certificates['triangle-' + str(sign)] = local_certificate(
            triangle, stars, local, (0, 1), [F(1, 2), F(-1, 2), F(0)], [F(1, 2), F(1, 2), F(0)]
        )
        assert certificates['triangle-' + str(sign)]['local_distance_squared'] == 8 / (5 - 3 * t)
        assert certificates['triangle-' + str(sign)]['hodge_distance_squared'] == F(2, 3)
    assert (
        certificates['triangle-1']['local_distance_squared']
        > certificates['triangle-0']['local_distance_squared']
    )
    findings['cycle_allocation_counterexample'] = {
        'graph_ref': triangle['name'],
        't': DELTA,
        'H_increment': 't * ones(3,3), positive semidefinite',
        'scalar_operator_unchanged': True,
        'local_distance_increases': True,
        'certificate_refs': ['triangle-0', 'triangle-1', 'triangle--1'],
    }


def check_row_probes(register, findings):
    """Compare free edge probes with scalar gradients on loops and parallel bonds (§6)."""
    parallel = graph('parallel-rows', ['0', '1'], [(('0', 1), ('1', 1)), (('0', 4), ('1', 4))])
    stars, local, k = register(parallel, eye(2), 'reference')
    rows = row_map(parallel, 0, stars[0])
    scalar_rows = mm(rows, transpose(parallel['B']))
    # Two parallel arrows may carry independent edge values. A scalar field
    # induces the same drop on both, which ties the first two row outputs.
    edge_gram = mm(mm(rows, inverse(local[0])), transpose(rows))
    scalar_gram = mm(mm(scalar_rows, k), transpose(scalar_rows))
    assert quotient_value(edge_gram, [1, -1, 0]) == 1
    assert quotient_value(scalar_gram, [1, -1, 0]) is None
    assert quotient_value(edge_gram, [1, 1, 0]) == 1
    assert quotient_value(scalar_gram, [1, 1, 0]) == 2
    assert quotient_value(edge_gram, [0, 0, 1]) is None
    findings['parallel_rows'] = {
        'graph_ref': parallel['name'],
        'vertex': 0,
        'Q': rows,
        'edge_Gram': edge_gram,
        'scalar_Gram': scalar_gram,
        'incompatible_output': [1, -1, 0],
        'compatible_output': [1, 1, 0],
        'costs_for_compatible_output': {'local_edge': 1, 'global_scalar': 2},
        'empty_row_output_rejected': [0, 0, 1],
    }
    # Signed off-diagonal local geometry remains visible to separate rows.
    for sign in [-1, 1]:
        h = [[F(1), sign * DELTA], [sign * DELTA, F(1)]]
        _, local, _ = register(parallel, h, 'offdiagonal-' + str(sign))
        perturbed_gram = mm(mm(rows, inverse(local[0])), transpose(rows))
        assert quotient_value(perturbed_gram, [1, 1, 0]) == 1 + sign * DELTA

    loop = graph('loop-two-rows', ['0'], [(('0', 1), ('0', 4))])
    stars, local, k = register(loop, eye(1), 'reference')
    rows = row_map(loop, 0, stars[0])
    scalar_rows = mm(rows, transpose(loop['B']))
    assert scalar_rows == zeros(3, 1)
    assert quotient_value(mm(mm(rows, inverse(local[0])), transpose(rows)), [-1, 1, 0]) == 1
    assert quotient_value(mm(mm(scalar_rows, k), transpose(scalar_rows)), [-1, 1, 0]) is None
    findings['loop_rows'] = {
        'graph_ref': loop['name'],
        'Q': rows,
        'scalar_map': scalar_rows,
        'locally_feasible_but_scalar_infeasible': [-1, 1, 0],
        'local_edge_cost': 1,
    }


def check_component_boundary(register, findings):
    """A unit contrast across components can have zero energy (§2)."""
    isolated = small_graph('isolated', 1, [])
    register(isolated, [], 'reference')
    disconnected = small_graph('edge-and-isolate', 3, [(0, 1)])
    register(disconnected, eye(1), 'reference')
    cross = demand(3, 0, 2)
    constants = [F(0), F(0), F(1)]
    assert dot(constants, mv(laplacian(disconnected['B'], eye(1)), constants)) == 0
    assert dot(cross, constants) != 0
    findings['component_obstruction'] = {
        'graph_ref': disconnected['name'],
        'zero_energy_field': constants,
        'cross_component_dual_distance': 'infinite',
        'pseudoinverse_substitution_is_invalid': True,
    }


def check_remote_edge(register, findings):
    """A middle bond can change the endpoint cost while both endpoint stars stay fixed (§2)."""
    ambient = small_graph('remote-cycle', 6, [(0, 1), (1, 2), (2, 3), (1, 4), (4, 3), (3, 5)])
    _, local_before, k_before = register(ambient, eye(6), 'reference')
    hplus = eye(6)
    hplus[1][1] += DELTA
    _, local_after, k_after = register(ambient, hplus, 'remote-increment')
    b = demand(6, 0, 5)
    r0, r1 = dot(b, mv(k_before, b)), dot(b, mv(k_after, b))
    changed_bond = transpose(ambient['B'])[1]
    assert r0 == 3 and r1 == 3 - DELTA / (4 + 3 * DELTA) == F(12296, 4099)
    assert r1 - r0 == -DELTA * dot(changed_bond, mv(k_before, b)) ** 2 / (
        1 + DELTA * dot(changed_bond, mv(k_before, changed_bond))
    )
    assert local_before[0] == local_after[0] and local_before[5] == local_after[5]
    findings['remote_energy_change'] = {
        'graph_ref': ambient['name'],
        'changed_edge': 1,
        'diagonal_increment': DELTA,
        'R_before': r0,
        'R_after': r1,
        'endpoint_star_forms_unchanged': True,
    }


def check_ordinary_path(path, register, certificates, findings):
    """Let one h=32 beat generate a change in the geometry of the same path (§5)."""
    # The physical resource C now varies. Evolve it first, then measure the
    # hypothetical test-field costs again on the resulting geometry.
    initial = [F(9, 4), F(2), F(7, 4)]
    beat = first_pc_beat(path, initial)
    flat = beat['flat'][0]
    assert beat['flat'] == [flat, flat] and flat != 0
    # Each bond shares two endpoint stars with itself, and only the center
    # with its neighbor. The PC source is the corresponding overlap matrix
    # times ξ²/4, where ξ is the common flat signal. Read-back H = I + Z/2
    # supplies a further 1/2 after the writer mixes in (1−exp(−1)) source.
    source = scaled([[F(2), F(1)], [F(1), F(2)]], flat * flat / 4)
    assert sum(source[i][i] for i in range(2)) == beat['trace'] < F(1, 64)
    psd(source)
    # Alternating series for exp(-1): odd partial sums below, even above.
    exp_lower = sum((F(-1) ** i) / factorial(i) for i in range(16))
    exp_upper = sum((F(-1) ** i) / factorial(i) for i in range(17))
    gamma_lower, gamma_upper = 1 - exp_upper, 1 - exp_lower
    assert F(31, 50) < gamma_lower < gamma_upper < F(16, 25)
    k_lower, k_upper = gamma_lower * flat * flat / 8, gamma_upper * flat * flat / 8
    for label, k in [('lower', k_lower), ('upper', k_upper)]:
        h = add(eye(2), scaled([[F(2), F(1)], [F(1), F(2)]], k))
        stars, local, _ = register(path, h, 'ordinary-envelope-' + label)
        cert = local_certificate(
            path, stars, local, (0, 2), [F(1, 2), F(0), F(-1, 2)], [F(0), F(1), F(0)]
        )
        assert cert['local_distance_squared'] == 4 / (1 + 4 * k) < 4
        assert cert['hodge_distance_squared'] == 2 / (1 + 3 * k) < 2
        certificates['ordinary-envelope-' + label] = cert
    findings['ordinary_path_beat'] = {
        'graph_ref': path['name'],
        'initial_resources': initial,
        'post_resources': beat['post'],
        'current': beat['current'],
        'flat': flat,
        'source_trace': beat['trace'],
        'gamma_interval': [gamma_lower, gamma_upper],
        'k_interval': [k_lower, k_upper],
        'H_after': 'I+k*[[2,1],[1,2]]; k=(1-exp(-1))*flat^2/8',
        'R_after': '2/(1+3*k)',
        'local_distance_squared_after': '4/(1+4*k)',
        'actual_state_admission': 'PSD source, trace <1/64; 0<gamma<1; resources in [0,4]; selector gap grows',
        'certificate_refs': ['ordinary-envelope-lower', 'ordinary-envelope-upper'],
    }
    return gamma_lower, gamma_upper


def check_published_graph(register, findings, gamma_lower, gamma_upper):
    """Check local-block growth on each published fifteen-site port chart (§5).

    The parent's reset state is tabulated before expansion in GRC-v4:
    ../../../substrates/2026-11-GRC-V4/appendix-h-spark-certificates.md#h131-first-eight-realizations
    """
    # Appendix H.13.1 (reset column) and H.7 (parent resource distribution).
    # In the order n1..n9, p, r, o, s1, s2, s3, the old parent held 21/10.
    parent = F(21, 10)
    resources = [
        F(709, 320),
        F(1051, 640),
        F(6663, 3200),
        F(77, 50),
        F(3, 2),
        F(77, 50),
        F(77, 50),
        F(77, 50),
        F(3, 2),
        F(14, 5),
        F(1),
        F(0),
        parent / 64,
        31 * parent / 32,
        parent / 64,
    ]
    fifteen = {}
    for chirality in ['positive', 'negative']:
        target = published(chirality)
        stars, local, _ = register(target, eye(16), 'reference')
        beat = first_pc_beat(target, resources)
        # The private site's only bond is p→r, making post_r = 1 + 32*J_pr.
        assert beat['post'][10] == 1 + 32 * beat['current'][12]
        flat = beat['flat']
        # For simple graphs the source has this positive local decomposition.
        parts = []
        for star in stars:
            local_flat = [flat[e] for e in star]
            part = scaled(outer(local_flat, local_flat), F(1, 4))
            psd(part)
            parts.append(part)
        source = assemble(target, stars, parts)
        unsigned_incidence = [[abs(x) for x in row] for row in target['B']]
        overlap = mm(transpose(unsigned_incidence), unsigned_incidence)
        assert source == [
            [flat[i] * overlap[i][j] * flat[j] / 4 for j in range(16)] for i in range(16)
        ]
        assert sum(source[i][i] for i in range(16)) == beat['trace'] < F(1, 64)
        # Endpoints of gamma interval check the allocation; affine identity and
        # PSD source prove every intervening value, including the actual writer.
        for label, gamma in [('lower', gamma_lower), ('upper', gamma_upper)]:
            h_after = add(eye(16), scaled(source, gamma / 2))
            stars_after, local_after, _ = register(target, h_after, 'ordinary-envelope-' + label)
            assert stars_after == stars
            for before, after, part in zip(local, local_after, parts):
                increment = add(after, scaled(before, -1))
                assert increment == scaled(part, gamma / 2)
                psd(increment)
        fifteen[chirality] = {
            'graph_ref': target['name'],
            'source_trace': beat['trace'],
            'baseline_ref': '../../2026-12-GRC-V4-Distances/2026-12-GRC-V4-Distances.md#5-worked-example-on-one-nine-port-graph',
            'local_block_growth': 'PSD at every star; d_loc is nonincreasing; strictness not asserted',
        }
    findings['published_first_beat'] = fifteen


def check_all():
    graphs, states, certificates, findings = {}, {}, {}, {}

    def record(g, h, name):
        return register(graphs, states, g, h, name)

    path = check_path(record, certificates, findings)
    signed_bonds = check_signed_bonds(path)
    custom_allocations = check_single_edge(record, certificates)
    check_cycle(record, certificates, findings)
    check_row_probes(record, findings)
    check_component_boundary(record, findings)
    check_remote_edge(record, findings)
    gamma_lower, gamma_upper = check_ordinary_path(path, record, certificates, findings)
    check_published_graph(record, findings, gamma_lower, gamma_upper)

    bindings = {
        'single-equal': ('single-edge/reference', 'equal-star'),
        'single-unequal': ('single-edge/reference', 'unequal'),
        'single-unequal-growth': ('single-edge/positive-increment', 'unequal_growth'),
        'single-weighted-measure': ('single-edge/reference', 'equal-star'),
        'single-semidefinite': ('single-edge/reference', 'semidefinite'),
        'path-end': ('three-path/reference', 'equal-star'),
        'path-adjacent': ('three-path/reference', 'equal-star'),
    }
    for sign in [0, 1, -1]:
        bindings['triangle-' + str(sign)] = ('oriented-triangle/cycle-' + str(sign), 'equal-star')
    for label in ['lower', 'upper']:
        bindings['ordinary-envelope-' + label] = (
            'three-path/ordinary-envelope-' + label,
            'equal-star',
        )
    assert bindings.keys() == certificates.keys()
    for name, (state, allocation) in bindings.items():
        assert state in states and (allocation == 'equal-star' or allocation in custom_allocations)
        certificates[name].update(state_ref=state, allocation_ref=allocation)

    return {
        'schema': 'grc-v4-geometric-energy-example-v1',
        'status': 'PASS',
        'arithmetic': 'exact rational; exp(-1) enclosed by alternating Taylor sums',
        'opening_two_bond_example': signed_bonds,
        'graphs': graphs,
        'states': states,
        'custom_allocations': custom_allocations,
        'local_optimum_certificates': certificates,
        'findings': findings,
        'counts': {
            'graphs': len(graphs),
            'states': len(states),
            'exact_local_optima': len(certificates),
        },
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0] if __doc__ else '')
    parser.add_argument('--output', type=Path, help='save the complete checks as JSON')
    args = parser.parse_args()
    if not __debug__:
        parser.error('run Python with assertions enabled to verify the calculation')
    result = check_all()
    opening = result['opening_two_bond_example']
    print('Changing the coupling from +1/1024 to -1/1024 preserves both bond lengths.')
    print(
        'The minimum cost of a unit endpoint contrast changes from',
        opening['positive']['minimum_unit_cost'],
        'to',
        opening['negative']['minimum_unit_cost'],
    )
    certs = result['local_optimum_certificates']
    print('Unit endpoint contrast              Whole-graph cost    Largest local cost')
    for label, key in [
        ('Three-site path, ends', 'path-end'),
        ('Single bond, equal shares', 'single-equal'),
        ('Single bond, 1/4 and 3/4 shares', 'single-unequal'),
        ('Triangle, identity Hodge', 'triangle-0'),
        ('Triangle, positive cycle change', 'triangle-1'),
    ]:
        cert = certs[key]
        cost = 1 / cert['hodge_distance_squared']
        print(f"{label:34} {cost!s:>14} {cert['kappa']!s:>21}")
    beat = result['findings']['ordinary_path_beat']
    print('Path after one beat: current on each bond =', beat['current'][0])
    print(
        'Squared endpoint distances shrink from 2 and 4 to',
        beat['R_after'],
        'and',
        beat['local_distance_squared_after'],
        'with k > 0.',
    )
    counts = result['counts']
    print(
        f"Beyond the two opening couplings, checked {counts['graphs']} graphs, "
        f"{counts['states']} structural states, "
        f"and {counts['exact_local_optima']} exact local optima."
    )
    if args.output:
        with args.output.open('w', encoding='utf-8') as stream:
            json.dump(rational_json(result), stream, indent=2, allow_nan=False)
            stream.write('\n')


if __name__ == '__main__':
    main()
