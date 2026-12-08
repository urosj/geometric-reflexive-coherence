"""Exact arithmetic and port-labeled inputs shared by the two energy examples.

A graph carries an ordered list of bonds. In its incidence matrix B, a bond
u → v has +1 at u and −1 at v, so B J is net outward current at each site.
Matrices use lists of rows. Most operands are fractions; the reconstructed
profile checker also uses these operations on rational intervals.

The underlying distance construction is in the companion paper's §2:
../../2026-12-GRC-V4-Distances/2026-12-GRC-V4-Distances.md#2-geometric-distance-from-the-structural-hodge
For the physical equations and source of each coefficient, see its worked §5:
../../2026-12-GRC-V4-Distances/2026-12-GRC-V4-Distances.md#how-one-beat-moves-resource
"""

from fractions import Fraction as F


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


def inverse(a):
    return transpose([solve(a, col) for col in eye(len(a))])


def scaled(a, s):
    return [[s * x for x in row] for row in a]


def add(a, b):
    return [[x + y for x, y in zip(ar, br)] for ar, br in zip(a, b)]


def graph(name, names, endpoint_pairs):
    """Keep ordered edge identities and check that each occupied slot is unique.

    See GRC-v4 Appendix A, §A.2:
    ../../../substrates/2026-11-GRC-V4/appendix-a-nine-port-specialization.md#a2-port-labeled-graph
    A self-loop consumes two slots at the same vertex; its incidence column
    cancels. Connectivity therefore comes directly from the endpoints.
    """
    assert len(names) == len(set(names))
    occupied = set()
    edges = []
    records = []
    for k, ((u, p), (v, q)) in enumerate(endpoint_pairs):
        assert u in names and v in names and 1 <= p <= 9 and 1 <= q <= 9
        assert (u, p) not in occupied
        occupied.add((u, p))
        assert (v, q) not in occupied
        occupied.add((v, q))
        edges.append((names.index(u), names.index(v)))
        records.append(
            {'edge_id': f'{name}-e{k}', 'tail': [u, p], 'head': [v, q], 'kind': 'boundary'}
        )
    b = incidence(len(names), edges)
    assert all(sum(col) == 0 for col in transpose(b))
    # Components use actual endpoints, including isolated vertices.
    neighbors = [set() for _ in names]
    for u, v in edges:
        neighbors[u].add(v)
        neighbors[v].add(u)
    remaining = set(range(len(names)))
    components = []
    while remaining:
        component = {min(remaining)}
        frontier = list(component)
        while frontier:
            vertex = frontier.pop()
            discovered = neighbors[vertex] - component
            component.update(discovered)
            frontier.extend(discovered)
        components.append(sorted(component))
        remaining -= component
    return {
        'name': name,
        'names': names,
        'edges': edges,
        'B': b,
        'components': components,
        'ports': records,
        'max_active_ports': max([sum(u == v for u, p in occupied) for v in names], default=0),
    }


def small_graph(name, n, edges):
    """Assign the next free slot at each end of every edge, including loops."""
    ports = [0] * n
    endpoints = []
    for u, v in edges:
        ports[u] += 1
        up = ports[u]
        ports[v] += 1
        vp = ports[v]
        endpoints.append(((str(u), up), (str(v), vp)))
    return graph(name, list(map(str, range(n))), endpoints)


def published(chirality):
    """Build the two slot assignments of Appendix H.7 for the same target graph.

    ../../../substrates/2026-11-GRC-V4/appendix-h-spark-certificates.md#h7-exact-source-expansion-and-state-transfer
    """
    names = [f'n{i}' for i in range(1, 10)] + ['p', 'r', 'o', 's1', 's2', 's3']
    endpoints = [((f's{1 + (i - 1) % 3}', i), (f'n{i}', 1)) for i in range(1, 10)]
    endpoints += [
        (('p', 1), ('n1', 4)),
        (('p', 4), ('n5', 4)),
        (('p', 7), ('n9', 4)),
        (('p', 2), ('r', 1)),
    ]
    internal = [2, 6, 7] if chirality == 'positive' else [3, 4, 8]
    endpoints += [(('o', k), (f's{j}', k)) for j, k in enumerate(internal, 1)]
    g = graph('published-' + chirality, names, endpoints)
    for e in g['ports'][-3:]:
        e['kind'] = 'spine'
    return g


def quotient_solve(g, l, rhs):
    """Solve L u = rhs with one grounded vertex per component (Distance §2).

    Component constants lie in the kernel. A balanced demand admits many
    potentials; fixing one zero per component gives the same endpoint contrasts.
    """
    for c in g['components']:
        assert sum(rhs[i] for i in c) == 0
    retained = [i for c in g['components'] for i in c[:-1]]
    reduced = [[l[i][j] for j in retained] for i in retained]
    u = [F(0)] * len(l)
    if retained:
        positive_pivots(reduced)
        sol = solve(reduced, [rhs[i] for i in retained])
        for i, x in zip(retained, sol):
            u[i] = x
    assert mv(l, u) == rhs
    return u


def validate_subject(g, h):
    """Check that the chosen geometry fits the signed C_PC domain of §H.5.1."""
    n, m = len(g['names']), len(g['edges'])
    assert g['max_active_ports'] < 9  # This suite invokes no expansion dispatcher.
    assert len(h) == m and all(len(row) == m for row in h)
    assert h == transpose(h)
    positive_pivots(h)
    # Appendix H.5 reads H = I + Z/2. Recover the carrier, check its norm and
    # allow couplings only between edges sharing a site (Appendix H.4).
    z = scaled(add(h, scaled(eye(m), -1)), 2)
    norm_sq = sum(v * v for row in z for v in row)
    assert norm_sq <= F(1, 64) ** 2
    for e, (u, v) in enumerate(g['edges']):
        for f, (x, y) in enumerate(g['edges']):
            if not {u, v} & {x, y}:
                assert z[e][f] == 0
    # P projects onto component constants. Positive grounded pivots of
    # L - (I-P)/64 certify that every other eigenvalue exceeds the §H.4.1
    # cutoff. An isolated vertex contributes its own constant mode.
    l = laplacian(g['B'], h)
    projector = [[F(0)] * n for _ in range(n)]
    for c in g['components']:
        for i in c:
            for j in c:
                projector[i][j] = F(1, len(c))
    shifted = add(l, scaled(add(eye(n), scaled(projector, -1)), -F(1, 64)))
    retained = [i for c in g['components'] for i in c[:-1]]
    positive_pivots([[shifted[i][j] for j in retained] for i in retained])
    # Uniform C=7/5: constant potential, zero baseline/read/current/flat,
    # unchanged resource. Z+ = exp(-1) Z remains in the signed carrier ball.
    c = [F(7, 5)] * n
    assert mv(transpose(g['B']), c) == [0] * m
    return {
        'graph': g['name'],
        'port_capacity': 'PASS',
        'star_support': 'PASS',
        'carrier_frobenius_squared': str(norm_sq),
        'selector_gap': '>1/64 on nonconstant modes',
        'uniform_ordinary_continuation': 'C unchanged, J=f=0, Z+=exp(-1) Z',
        'expansion': 'not invoked; every fixture has fewer than nine occupied ports per vertex',
    }


def first_pc_beat(g, resources):
    """Evolve one h=32 beat from a zero carrier, so that the incoming H is I.

    This is the Candidate C read of V4 Appendix H.4.1 on the path or the
    fifteen-site target. B has one row per site; the auxiliary y and current
    J have one entry per bond. Section H.5 supplies the PC carrier write.
    ../../../substrates/2026-11-GRC-V4/appendix-h-spark-certificates.md#h41-candidate-c-read-at-fixed-h
    ../../../substrates/2026-11-GRC-V4/appendix-h-spark-certificates.md#h5-the-five-complete-ordinary-maps
    """
    assert len(resources) == len(g['names']) and all(0 <= c <= 4 for c in resources)
    b = g['B']
    bt = transpose(b)
    l_vertex = mm(b, bt)
    # Combine the resource-neighbor term L C / 64 and the derivative of the
    # local potential. The baseline current is minus its edge gradient times
    # the selected mobility, 1/1024. The distance paper's worked §5 gives
    # the V4 source for both choices.
    phi = [k / 64 - ((c - 2) ** 3 - (c - 2)) for k, c in zip(mv(l_vertex, resources), resources)]
    baseline = [-d / 1024 for d in mv(bt, phi)]
    # At zero incoming carrier H = I. Candidate C's read reduces to
    # (BᵀB + 3I/4) y = baseline, and its correction to the current is y/4.
    edge_operator = add(mm(bt, b), scaled(eye(len(bt)), F(3, 4)))
    y = solve(edge_operator, baseline)

    # Move the solve to vertices as an independent check:
    # Bᵀ (3 I/4 + B Bᵀ) = (3 I/4 + Bᵀ B) Bᵀ.
    vertex_operator = add(l_vertex, scaled(eye(len(b)), F(3, 4)))
    psi = solve(vertex_operator, phi)
    assert y == [-d / 1024 for d in mv(bt, psi)]
    current = [j + correction / 4 for j, correction in zip(baseline, y)]
    # B J is net outward current per unit time. The ordinary step lasts 32.
    post = [c - 32 * outflow for c, outflow in zip(resources, mv(b, current))]
    assert sum(post) == sum(resources) and all(0 <= c <= 4 for c in post)

    # For these loop-free subjects each edge has two endpoints. With unit
    # references the diagonal of the carrier source is flat_e²/2. Positivity
    # bounds the whole source norm by its trace.
    flat = [value / 2 for value in y]
    trace = sum(value**2 / 2 for value in flat)
    assert trace < F(1, 64) and max(map(abs, flat)) < F(1, 32)
    return {'post': post, 'current': current, 'flat': flat, 'trace': trace}
