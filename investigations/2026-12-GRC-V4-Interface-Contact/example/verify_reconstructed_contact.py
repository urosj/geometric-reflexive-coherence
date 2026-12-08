#!/usr/bin/env python3
"""Measure contact across one beat when Candidate C reconstructs its geometry.

Start with check_case(). Its two calls to read_stage() measure the same
stage one beat apart. On the path, the sign of the Gram entry c decides
whether the two faces are separated, touch at the boundary, or meet inside.

The contact calculation is in §5 of ../2026-12-GRC-V4-Interface-Contact.md.
The path read is derived in the energy paper. Its resource interval near 2
is replaced below by bounds for this paper's states near 3.
../../2026-12-GRC-V4-Geometric-Energy/2026-12-GRC-V4-Geometric-Energy.md#appendix-bounds-for-the-reconstructed-read
../../../substrates/2026-11-GRC-V4/appendix-h-spark-certificates.md#h5-the-five-complete-ordinary-maps
"""
import argparse
import json
from fractions import Fraction as F
from pathlib import Path

from contact_read import Interval, encode, eye, fixed_read, geometry, graph, mv, path_gram, transpose


def resource_domain(resources, incidence):
    """Check all sites and both neighbor differences against the proved domain."""
    assert all(F(47, 16) <= x.lo <= x.hi <= F(49, 16) for x in resources)
    differences = mv(transpose(incidence), resources)
    assert max(x.abs_upper() for x in differences) <= F(1, 16)


def reconstruction_bounds():
    """Bound the reconstructed read over *both* independent flat coordinates.

    A bound on the derivative smaller than one makes the CI equation a
    contraction on the full flat ball. We also check that the image stays
    inside it. These are uniform bounds over the resource domain, so they
    still apply when our knowledge of the post-beat resource is an interval.
    """
    radius, max_difference, mobility = F(1, 32), F(1, 16), F(1, 1024)
    # s(c)=(c−2)³−(c−2). Its slope is positive and largest at the upper
    # endpoint of this resource interval; this bounds any neighbor difference
    # of s by slope * max_difference.
    slope = 3*(F(49, 16) - 2)**2 - 1
    assert slope == F(611, 256)
    # The explicit generator in contact_read.geometry() bounds ‖H−I‖∞
    # by u. On this path the norm of BᵀB is 3. Perturbing the two inverses
    # in the physical read gives the row-sum bounds alpha and beta.
    u = 3*radius**2 / 8
    alpha = 1 / (1 - u)
    beta = 4 / (7 - 12*u)
    baseline = mobility * max_difference * (slope + 3*(1 + u)/64)
    y = beta * baseline
    image = alpha*y / 2
    # The derivative includes the variation of the filtered output y and
    # the inverse H that lowers it to the flat. The last factor bounds the
    # derivative of the geometry generator on the full ball.
    derivative = alpha/2 * (beta*(3*mobility*max_difference/64 + 3*y) + alpha*y) * (3*radius/4)
    assert image < F(1, 20000) < radius and derivative < F(1, 250000)
    # In OS both actual flats fall in the smaller image ball, where the
    # generator derivative is at most 3/(4*20000). Their difference is at
    # most the read's Lipschitz bound times the predictor magnitude.
    split = F(3, 4) * F(1, 20000)**2 * F(1, 250000)
    assert split == F(3, 4*10**14) < F(1, 10**11)
    return dict(radius=radius, resource_edge_difference=max_difference,
                source_derivative=slope, H_perturbation=u, H_inverse=alpha,
                read_inverse=beta, baseline=baseline, y=y, image=image,
                lipschitz=derivative, OS_split_bound=split)


def ci_root(resources, incidence, bounds):
    """Enclose the unique flat ξ = F_C(ξ) for each C in the resource box."""
    middle = [Interval(x.mid()) for x in resources]
    proposal = [F(0), F(0)]
    grid = 2**96
    # Iteration supplies only a proposed center for the enclosure. The
    # residual over the entire input box proves the error bound below.
    for _ in range(7):
        trial = fixed_read(middle, geometry(proposal), incidence)['flat']
        assert all(x.lo == x.hi for x in trial)
        proposal = [F(round(x.lo*grid), grid) for x in trial]
    assert max(map(abs, proposal)) < bounds['radius']
    returned = fixed_read(resources, geometry(proposal), incidence)['flat']
    residual = max((x - p).abs_upper() for x, p in zip(returned, proposal))
    error = residual / (1 - bounds['lipschitz'])
    flat = [Interval(p - error, p + error) for p in proposal]
    assert max(x.abs_upper() for x in flat) < F(1, 20000)
    return flat, dict(proposal=proposal, residual=residual, error=error)


def read_stage(profile, resources, incidence, bounds):
    """Return the flat that sets H, the physical read at H, and its certificate."""
    resource_domain(resources, incidence)
    if profile == 'C_CI':
        flat, cert = ci_root(resources, incidence, bounds)
        return flat, fixed_read(resources, geometry(flat), incidence), cert

    assert profile == 'C_OS'
    # Both reads use the original C. The first flat sets the geometry;
    # the second *current* moves the resource. Using the second flat for
    # the contact measurement would compare different scientific stages.
    predictor = fixed_read(resources, eye(2), incidence)['flat']
    consumed = geometry(predictor)
    corrected = fixed_read(resources, consumed, incidence)
    corrected_geometry = geometry(corrected['flat'])
    errors = [a-b for row, other in zip(consumed, corrected_geometry) for a, b in zip(row, other)]
    # The Frobenius norm bounds the required spectral split norm.
    squared = sum(error.abs_upper()**2 for error in errors)
    assert squared < F(1, 10**11)**2
    cert = dict(corrector_flat=corrected['flat'], split_frobenius_squared_upper=squared,
                consumed_stage='predictor-generated H on the incoming resource; corrector current only')
    return predictor, corrected, cert


def check_case(label, source, profile, incidence, bounds):
    """Classify both actual geometry stages on one input and its next resource."""
    flat, read, proof = read_stage(profile, list(map(Interval, source)), incidence, bounds)
    post = read['post']
    next_flat, next_read, next_proof = read_stage(profile, post, incidence, bounds)
    before = path_gram(geometry(flat))
    after = path_gram(geometry(next_flat))
    expected = {
        'onset': ('separated', 'interior'),
        'reflected_onset': ('separated', 'interior'),
        'separated_control': ('separated', 'separated'),
        'quiet': ('boundary', 'boundary'),
    }
    assert (before['status'], after['status']) == expected[label]
    if label == 'onset':
        # In units of 10⁻¹⁰ the first component stays positive and the
        # second changes sign. Because c = ξ₁ξ₂/(8 det H) on this path,
        # this simple sign change accounts for the two contact readings.
        margins = [(11000, 11010), (-167, -166), (9520, 9540), (535, 537)]
        for x, (lo, hi) in zip(flat + next_flat, margins):
            assert F(lo, 10**10) < x.lo <= x.hi < F(hi, 10**10)
    if label == 'quiet':
        assert all(x.lo == x.hi == 0 for x in read['current'] + flat + next_flat)

    # Each column of B sums to zero, so C − 32BJ conserves total charge
    # exactly. Independent interval bounds on the three sites can be wider.
    assert sum(post, Interval(0)).contains(sum(source))
    assert all(0 < x.lo <= x.hi < 4 for x in next_read['post'])
    for x in flat + next_flat + read['flat'] + next_read['flat']:
        assert x.abs_upper() < bounds['radius']
    key = 'root' if profile == 'C_CI' else 'split'
    return dict(profile=profile, graph_ref='three-path', source_resource_ref=label,
                post_resource=post, current=read['current'], incoming_geometry=before,
                next_same_stage_geometry=after, incoming_flat_for_geometry=flat,
                next_flat_for_geometry=next_flat, certificates={key: proof, 'next_'+key: next_proof},
                charge=sum(source), next_read_post_resource=next_read['post'])


def main():
    parser = argparse.ArgumentParser(description="Measure CI and OS contact across one path beat.")
    parser.add_argument('--output', type=Path, help='save the verified rational enclosures as JSON')
    args = parser.parse_args()
    if not __debug__:
        parser.error('run Python with assertions enabled to verify the calculation')

    path = graph('three-path', ['u', 'w', 'v'],
                 [(('u', 1), ('w', 1)), (('w', 2), ('v', 1))])
    assert path['edges'] == [(0, 1), (1, 2)] and path['max_active_ports'] == 2
    bounds = reconstruction_bounds()
    onset = [3 + F(x, 4096) for x in (7, -6, -1)]
    sources = {
        'onset': onset,
        'reflected_onset': list(reversed(onset)),
        'separated_control': [3 + F(x, 1024) for x in (-1, 2, -1)],
        'quiet': [F(3)]*3,
    }
    cases = {}
    print('Input               Profile     c before        c after        Faces before → after')
    for label, source in sources.items():
        for profile in ('C_CI', 'C_OS'):
            case = check_case(label, source, profile, path['B'], bounds)
            cases[f'{profile}/{label}'] = case
            before, after = case['incoming_geometry'], case['next_same_stage_geometry']
            print(f"{label:<19} {profile:<6} {float(before['c'].mid()): 14.6e}"
                  f" {float(after['c'].mid()): 14.6e}   {before['status']} → {after['status']}")
    print('The displayed Gram entries are rounded. The sign tests use certified rational enclosures.')
    if args.output:
        result = dict(status='PASS', reconstruction_bounds=bounds, reconstructed_inputs=sources,
                      reconstructed_cases=cases, counts=dict(one_beat_cases=len(cases), geometry_stages=2*len(cases)))
        args.output.write_text(json.dumps(encode(result), indent=2, allow_nan=False) + '\n',
                               encoding='utf-8')


if __name__ == '__main__':
    main()
