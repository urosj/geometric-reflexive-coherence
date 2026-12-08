"""Rational graph arithmetic and the Candidate C path read used by both examples.

The incidence matrix B gives +1 to the tail and −1 to the head of each bond.
Resources live on vertices, while currents and the two flat components live
on bonds. The path read takes a resource and a geometry H, returning both
the current that transfers resource and the flat used to generate geometry.

The fraction arithmetic, port graph and fixed read are adapted from the
geometric energy paper's companion, so this example can be run on its own.
../../2026-12-GRC-V4-Geometric-Energy/example/energy_algebra.py
../../2026-12-GRC-V4-Geometric-Energy/example/verify_c_reconstructions.py
See the physical read and the profile-specific geometry in GRC-v4, §H.4–5.
../../../substrates/2026-11-GRC-V4/appendix-h-spark-certificates.md#h41-candidate-c-read-at-fixed-h
../../../substrates/2026-11-GRC-V4/appendix-h-spark-certificates.md#h5-the-five-complete-ordinary-maps
"""
from fractions import Fraction as F
from math import ceil, floor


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


def scaled(a, s):
    return [[s * x for x in row] for row in a]


def add(a, b):
    return [[x + y for x, y in zip(ar, br)] for ar, br in zip(a, b)]


def graph(name, names, endpoint_pairs):
    """Keep ordered edge identities and check that each occupied slot is unique.

    The GRC-v4 nine-port convention is defined in §A.2.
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


def dyadic_endpoints(lo, hi):
    """Round outward to multiples of 2⁻¹²⁸, keeping the true range enclosed."""
    scale = 2**128
    return F(floor(lo * scale), scale), F(ceil(hi * scale), scale)


class Interval:
    """An exact rational point or a closed rational interval."""

    def __init__(self, lo, hi=None):
        self.lo = F(lo)
        self.hi = self.lo if hi is None else F(hi)
        assert self.lo <= self.hi
        if self.lo != self.hi:
            self.lo, self.hi = dyadic_endpoints(self.lo, self.hi)

    @staticmethod
    def cast(x):
        return x if isinstance(x, Interval) else Interval(x)

    def __add__(self, x):
        x = self.cast(x)
        return Interval(self.lo + x.lo, self.hi + x.hi)

    __radd__ = __add__

    def __neg__(self):
        return Interval(-self.hi, -self.lo)

    def __sub__(self, x):
        return self + -self.cast(x)

    def __rsub__(self, x):
        return self.cast(x) + -self

    def __mul__(self, x):
        x = self.cast(x)
        products = [a*b for a in (self.lo, self.hi) for b in (x.lo, x.hi)]
        return Interval(min(products), max(products))

    __rmul__ = __mul__

    def reciprocal(self):
        assert self.lo > 0 or self.hi < 0
        return Interval(1 / self.hi, 1 / self.lo)

    def __truediv__(self, x):
        return self * self.cast(x).reciprocal()

    def __rtruediv__(self, x):
        return self.cast(x) * self.reciprocal()

    def square(self):
        # If the interval crosses zero, its square has zero as the lower end.
        ends = (self.lo**2, self.hi**2)
        return Interval(0 if self.contains(0) else min(ends), max(ends))

    def abs_upper(self):
        return max(abs(self.lo), abs(self.hi))

    def mid(self):
        return (self.lo + self.hi) / 2

    def contains(self, x):
        return self.lo <= x <= self.hi


def inverse_2x2(a):
    """Use the two-edge inverse formula and certify a positive determinant."""
    det = a[0][0]*a[1][1] - a[0][1]*a[1][0]
    assert Interval.cast(det).lo > 0
    return [[a[1][1] / det, -a[0][1] / det], [-a[1][0] / det, a[0][0] / det]]


def geometry(flat):
    """Generate the edge Hodge H from a proposed pair of edge flats.

    Appendix H.4 defines H = I + diag(flat) |B|ᵀ|B| diag(flat)/8.
    An edge has two endpoints; the two edges share only the middle site.
    This gives |B|ᵀ|B| with diagonal 2 and off-diagonal 1.
    """
    f, g = map(Interval.cast, flat)
    return [[1 + f.square()/4, f*g/8], [f*g/8, 1 + g.square()/4]]


def fixed_read(c, h, b):
    """Given H, compute the flat, the total edge current and the resource after h=32.

    The selected quartic site potential contributes its slope s(c)=(c−2)³−(c−2).
    Section H.4.1 fixes the neighbor stiffness 1/64 and mobility 1/1024.
    The two read-back gains are both 1/2, giving their product 1/4 in J.
    H enters both the potential/edge solve and the lowering f = H⁻¹y/2.
    """
    c = list(map(Interval.cast, c))
    bt = transpose(b)
    edge_laplacian = mm(bt, b)
    vertex_laplacian = mm(mm(b, h), bt)
    slopes = [(x-2).square()*(x-2) - (x-2) for x in c]
    phi = [v/64 - slope for v, slope in zip(mv(vertex_laplacian, c), slopes)]
    baseline = [-x/1024 for x in mv(bt, phi)]
    system = [
        [value + F(3, 4)*(i == j) for j, value in enumerate(row)]
        for i, row in enumerate(mm(h, edge_laplacian))
    ]
    y = mv(inverse_2x2(system), baseline)
    current = [j + z/4 for j, z in zip(baseline, y)]
    flat = [x/2 for x in mv(inverse_2x2(h), y)]
    post = [x - 32*outflow for x, outflow in zip(c, mv(b, current))]
    return dict(flat=flat, current=current, post=post)


def encode(value):
    """Keep long rationals compact in the report by recording certified bounds."""
    if isinstance(value, Interval):
        if value.lo == value.hi:
            return encode(value.lo)
        return dict(lower=str(value.lo), upper=str(value.hi))
    if isinstance(value, F):
        if max(abs(value.numerator).bit_length(), value.denominator.bit_length()) > 512:
            lo, hi = dyadic_endpoints(value, value)
            assert lo <= value <= hi
            return dict(lower=str(lo), upper=str(hi))
        return str(value)
    if isinstance(value, dict):
        return {key: encode(item) for key, item in value.items()}
    if isinstance(value, (tuple, list)):
        return [encode(item) for item in value]
    return value


def path_gram(h):
    """Classify the two donor faces on the oriented three-site path (§§2, 4–5).

    The unit chains from the center to the outer sites have opposite signs
    on the first and second bonds. Their squared lengths are the diagonal
    entries of H⁻¹, and their inner product c is minus its off-diagonal entry.
    For the dynamic examples both A−c and B−c stay strictly positive. Only
    the lower contact boundary c=0 can be crossed. The static examples in
    verify_contact.py handle point and missing faces at the upper boundary.
    """
    inverse = inverse_2x2(h)
    a = Interval.cast(inverse[0][0])
    b = Interval.cast(inverse[1][1])
    c = -Interval.cast(inverse[0][1])
    assert (a - c).lo > 0 and (b - c).lo > 0
    if c.hi < 0:
        status = "separated"
    elif c.lo > 0:
        status = "interior"
    else:
        assert c.lo == c.hi == 0, "the computed enclosure does not decide the sign"
        status = "boundary"
    return dict(A=a, B=b, c=c, R_uv=a + b - 2*c, status=status)
