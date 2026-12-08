#!/usr/bin/env python3
"""Compare CI and OS energy geometry across one beat on a three-site path.

Start with check_case(). Both profiles read the same initial resource. In CI
the generated geometry must agree with the flat produced by that same read.
In OS the first read generates the geometry and the second supplies the
current. After the resource update each profile reconstructs its geometry
again. The two distances are evaluated at those matching stages one beat apart.

Reading alongside the code (paths from this directory):

* Endpoint energies: ../2026-12-GRC-V4-Geometric-Energy.md#5-one-beat-on-a-three-site-path
* Profile comparison: ../2026-12-GRC-V4-Geometric-Energy.md#7-checking-the-path-with-reconstructed-geometry
* Contraction proof: ../2026-12-GRC-V4-Geometric-Energy.md#appendix-bounds-for-the-reconstructed-read
* Read and coefficients: ../../../substrates/2026-11-GRC-V4/appendix-h-spark-certificates.md#h41-candidate-c-read-at-fixed-h
* CI and OS stages: ../../../substrates/2026-11-GRC-V4/appendix-h-spark-certificates.md#h5-the-five-complete-ordinary-maps
"""
import argparse
import json
from fractions import Fraction as F
from math import ceil, floor
from pathlib import Path

from energy_algebra import dot, eye, graph, mm, mv, transpose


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


def check_resource_domain(c, b):
    """Check all resources and neighbor differences against the appendix's domain."""
    assert all(F(3, 2) <= x.lo <= x.hi <= F(5, 2) for x in c)
    assert max(x.abs_upper() for x in mv(transpose(b), c)) <= F(1, 2)


def uniform_bounds():
    """Evaluate the analytical bounds for every flat in the two-coordinate ball.

    The appendix proves these induced infinity-norm bounds by differentiating
    the fixed read. In particular |s'| ≤ 1 on [3/2,5/2], and ‖BᵀB‖∞ = 3.
    With r = 1/32, u bounds ‖H−I‖∞, alpha bounds ‖H⁻¹‖∞ and beta bounds the
    inverse of 3I/4 + H BᵀB. The derivative includes the variation of both
    this edge solve and H⁻¹y. A bound below one then gives a unique CI root.
    """
    radius, max_difference, mobility = F(1, 32), F(1, 2), F(1, 1024)
    u = 3*radius**2 / 8
    alpha = 1 / (1 - u)
    beta = 4 / (7 - 12*u)
    baseline = mobility * max_difference * (1 + 3*(1 + u)/64)
    ybound = beta * baseline
    image = alpha * ybound / 2
    read_derivative = beta * (3*mobility*max_difference/64 + 3*ybound)
    derivative = alpha/2 * (read_derivative + alpha*ybound) * (3*radius/4)
    assert image < F(1, 5000) < radius and derivative < F(1, 50000) < 1

    # Starting at delta=1/4, one symmetric beat stays in the admitted resource
    # domain. On the smaller image ball the change in H across the OS split
    # is bounded by the generator derivative times the predictor/flat change.
    next_delta_upper = F(1, 4) + 32*(baseline + ybound/4)
    split_bound = F(3, 4) * F(1, 5000)**2 * F(1, 50000)
    assert next_delta_upper < F(1, 2)
    assert split_bound == F(3, 5*10**12) < F(1, 10**11)
    return dict(
        flat_ball_radius=radius, H_perturbation_infinity_bound=u,
        H_inverse_infinity_bound=alpha, read_inverse_infinity_bound=beta,
        baseline_infinity_bound=baseline, y_infinity_bound=ybound,
        map_image_infinity_bound=image, full_ball_lipschitz_bound=derivative,
        symmetric_next_delta_upper=next_delta_upper,
        clean_image_bound=F(1, 5000), clean_lipschitz_bound=F(1, 50000),
        OS_spectral_split_bound=split_bound,
    )


def certified_root(c, b, bounds):
    """Enclose the unique flat consistent with every particular C in this box."""
    check_resource_domain(c, b)
    middle = [Interval(x.mid()) for x in c]
    proposal = [F(0), F(0)]
    grid = 2**96
    # These trial iterates only find a useful center for the proof enclosure.
    # An interval residual over the entire input box supplies the error bound.
    for _ in range(7):
        image = fixed_read(middle, geometry(proposal), b)['flat']
        assert all(x.lo == x.hi for x in image)
        proposal = [F(round(x.lo*grid), grid) for x in image]
    assert max(map(abs, proposal)) <= bounds['flat_ball_radius']
    image = fixed_read(c, geometry(proposal), b)['flat']
    residual = max((x-p).abs_upper() for x, p in zip(image, proposal))
    error = residual / (1 - bounds['full_ball_lipschitz_bound'])
    box = [Interval(p-error, p+error) for p in proposal]
    assert max(x.abs_upper() for x in box) < bounds['clean_image_bound']
    return box, dict(proposal=proposal, residual_infinity_upper=residual,
                     root_error_infinity_upper=error)


def os_stage(c, b):
    """Build predictor geometry, then read the current with it at the same C."""
    predicted = fixed_read(c, eye(2), b)
    consumed = geometry(predicted['flat'])
    corrected = fixed_read(c, consumed, b)
    corrected_geometry = geometry(corrected['flat'])
    difference = [
        [a-z for a, z in zip(row, other)] for row, other in zip(consumed, corrected_geometry)
    ]
    # The Frobenius norm is an upper bound on the spectral norm used by H.5.
    frobenius_squared = sum(x.abs_upper()**2 for row in difference for x in row)
    assert frobenius_squared < F(1, 10**11)**2
    return predicted['flat'], corrected, dict(
        corrector_flat=corrected['flat'], split_frobenius_squared_upper=frobenius_squared,
        consumed_stage='predictor-generated H on the incoming resource; corrector current only',
    )


def path_energy(flat):
    """Evaluate endpoint costs using the middle site's optimal unit-contrast field.

    On the path the unique unit chain has components (1,1), hence the squared
    Hodge distance is 1ᵀH⁻¹1. The equal-star allocation splits each diagonal
    equally between its two ends; the off-diagonal belongs to the middle
    site. Its block M gives the gradient M⁻¹1/(1ᵀM⁻¹1). This has endpoint
    contrast one and minimum middle-site energy 1/(1ᵀM⁻¹1). Checking both
    outer-site energies are lower certifies this is also the minimax cost.
    """
    f, g = flat
    ones = [F(1), F(1)]
    resistance = dot(ones, mv(inverse_2x2(geometry(flat)), ones))
    center = [[F(1, 2) + f.square()/8, f*g/8], [f*g/8, F(1, 2) + g.square()/8]]
    raw = mv(inverse_2x2(center), ones)
    local_squared = sum(raw, Interval(0))
    kappa = 1 / local_squared
    gradient = [x/local_squared for x in raw]
    left = center[0][0] * gradient[0].square()
    right = center[1][1] * gradient[1].square()
    assert left.hi < kappa.lo and right.hi < kappa.lo
    return dict(
        hodge_distance_squared=resistance, local_distance_squared=local_squared,
        middle_constraint_cost=kappa, endpoint_cost_bounds=[left, right],
        active_constraint='middle star; endpoints strictly inactive',
    )


def check_case(label, source, profile, b, bounds):
    """Compare the consumed geometry at C with the same profile's stage at C⁺."""
    c = list(map(Interval, source))
    check_resource_domain(c, b)
    if profile == 'C_CI':
        flat, cert = certified_root(c, b, bounds)
        read = fixed_read(c, geometry(flat), b)
        next_flat, next_cert = certified_root(read['post'], b, bounds)
        detail = dict(root_certificate=cert, next_root_certificate=next_cert)
        if label == 'equilibrium':
            assert all(x.lo == x.hi == 0 for x in flat + next_flat)
        if label in ('positive', 'negative'):
            assert all(max(x.lo, y.lo) <= min(x.hi, y.hi) for x, y in zip(read['flat'], flat))
    else:
        flat, read, detail = os_stage(c, b)
        check_resource_domain(read['post'], b)
        next_flat, _, detail['next_stage'] = os_stage(read['post'], b)
        assert all(x.lo == x.hi for x in read['post'])

    before, after = path_energy(flat), path_energy(next_flat)
    if label == 'equilibrium':
        for stage in (before, after):
            assert stage['hodge_distance_squared'].lo == stage['hodge_distance_squared'].hi == 2
            assert stage['local_distance_squared'].lo == stage['local_distance_squared'].hi == 4
        change = 'stationary exact control'
    else:
        for key in ('hodge_distance_squared', 'local_distance_squared'):
            assert after[key].hi < before[key].lo
        change = 'both squared distances strictly decrease'
    # C⁺ = C − 32BJ conserves total charge exactly because each column of B
    # sums to zero. CI's independent endpoint bounds can enclose extra points.
    assert all(0 <= x.lo <= x.hi <= 4 for x in read['post'])
    return dict(
        source_ref=label, profile=profile, geometry_flat=flat, selected_current=read['current'],
        post_resources=read['post'], next_geometry_flat=next_flat, before=before, after=after,
        change=change, **detail,
    )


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


def main():
    parser = argparse.ArgumentParser(description="Compare endpoint energies for the CI and OS reads.")
    parser.add_argument('--output', type=Path, help='write the exact results and certified intervals as JSON')
    args = parser.parse_args()
    if not __debug__:
        parser.error('run Python with assertions enabled to verify the calculation')

    # The slots (1 and 2 at the middle site) preserve both edges as distinct
    # occupied ports. Each outer site uses slot 1. No port is shared.
    path = graph('three-path', ['0', '1', '2'], [(('0', 1), ('1', 1)), (('1', 2), ('2', 1))])
    assert path['edges'] == [(0, 1), (1, 2)] and path['max_active_ports'] == 2
    b = path['B']
    assert all(sum(col) == 0 for col in transpose(b))
    bounds = uniform_bounds()
    sources = {
        'positive': [F(9, 4), F(2), F(7, 4)],
        'negative': [F(7, 4), F(2), F(9, 4)],
        'equilibrium': [F(2)]*3,
        'asymmetric': [F(17, 8), F(33, 16), F(29, 16)],
    }
    cases = {
        f'{label}/{profile}': check_case(label, source, profile, b, bounds)
        for label, source in sources.items() for profile in ('C_CI', 'C_OS')
    }
    # Even on the symmetric source the two incoming Hodge distances can be
    # distinguished by disjoint intervals. Reflection reverses both currents.
    ci = cases['positive/C_CI']['before']['hodge_distance_squared']
    os = cases['positive/C_OS']['before']['hodge_distance_squared']
    assert os.hi < ci.lo
    for profile in ('C_CI', 'C_OS'):
        plus = cases['positive/' + profile]['selected_current']
        minus = cases['negative/' + profile]['selected_current']
        assert all((x+y).contains(0) for x, y in zip(plus, minus))

    print('Input        Profile   Change in d_H²    Change in d_loc²')
    for case in cases.values():
        changes = [case['after'][key].mid() - case['before'][key].mid()
                   for key in ('hodge_distance_squared', 'local_distance_squared')]
        print(f"{case['source_ref']:<12} {case['profile']:<7}"
              f" {float(changes[0]): .10e}   {float(changes[1]): .10e}")
    print('Changes are rounded for display. Interval endpoints certify each strict decrease.')
    if args.output:
        result = dict(
            schema='grc-energy-c-reconstructions-v1', status='PASS',
            arithmetic='exact rational point arithmetic; uncertain intervals rounded outward to 128 binary places; full-ball contraction and residual root certification',
            storage_numeric_encoding='Fractions exceeding 512 bits are retained as certified outward 128-binary-place enclosures; the verifier reproduces their exact expressions.',
            graph=dict(vertices=path['names'], ports=path['ports'], components=path['components']),
            bounds=bounds, sources=sources, cases=cases,
            counts=dict(profiles=2, input_resource_states=4, one_beat_cases=len(cases), geometry_stages=2*len(cases)),
            admission=dict(
                ports='same explicit nine-port three-path; maximum occupancy two',
                H_and_local_forms='positive reference plus positive star source at every consumed stage',
                selector='L>=BB^T; nonconstant eigenvalues of reference are 1,3 >1/64',
                CI='unique root on the entire two-coordinate infinity ball, not merely the symmetric subspace',
                OS='exactly predictor and corrector on the same incoming resource; split norm certified',
                charge='1^T B=0 proves exact conservation for each consistent realization',
                resources='every initial and postbeat box lies inside the proved reconstruction domain',
            ),
            scope='Mathematical realizations of the selected Appendix H equations on a valid nine-port graph. No native runtime, lifecycle, formation, or all-time invariant-domain claim.',
        )
        with args.output.open('w', encoding='utf-8') as stream:
            json.dump(encode(result), stream, indent=2, allow_nan=False)
            stream.write('\n')


if __name__ == '__main__':
    main()
