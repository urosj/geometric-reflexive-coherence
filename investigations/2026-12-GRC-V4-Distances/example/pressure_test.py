#!/usr/bin/env python3
"""Test which distance comparisons survive a change of graph, state or probe.

Read main() in two parts. Its small graphs let you vary the structural Hodge
one entry at a time. Then dynamic_pressure() holds the fifteen-site graph fixed
and varies the source, compensating reservoir, amplitude and detection threshold.
Use pressure-protocol.json to see the choices made before running these checks.

Paper sections (paths relative to this script):
  Distance §2, dual metric and occupied-edge lengths:
    ../2026-12-GRC-V4-Distances.md#2-geometric-distance-from-the-structural-hodge
  Distance §3, per-edge throughput:
    ../2026-12-GRC-V4-Distances.md#3-functional-distance-from-observed-current
  Distance §§4–5, response, censoring and the one-beat comparison:
    ../2026-12-GRC-V4-Distances.md#4-operational-separation-from-a-sampled-response
    ../2026-12-GRC-V4-Distances.md#5-worked-example-on-one-nine-port-graph
  GRC-v4 Appendix H, the Candidate C read, PC writer, admission domain,
  graph and reset resources:
    ../../../substrates/2026-11-GRC-V4/appendix-h-spark-certificates.md
    See §§H.4.1, H.5, H.5.1, H.7 and H.13.1 respectively.

The general metric argument is in Distance §2. These finite controls check its
consequences and the measurement conventions on specified states.
"""
import json
from fractions import Fraction as F
from pathlib import Path

from example_cli import run_check
from verify_exact_examples import (
    incidence, eye, transpose, mm, mv, dot, solve, laplacian, positive_pivots,
    demand,
)
from compare_three_distances import shortest_paths, sqrt_bounds, first_beat

BASE = Path(__file__).resolve().parent


def inverse(a):
    return transpose([solve(a, col) for col in eye(len(a))])


def scaled(a, s):
    return [[s*x for x in row] for row in a]


def add(a, b):
    return [[x+y for x,y in zip(ar,br)] for ar,br in zip(a,b)]


def single_source_functional(g, current, source, q_ref=F(21)):
    """Compute §3's D_F independently with a single-source Dijkstra search.

    Here one beat lasts 32 units, so normalized throughput is 32*abs(J)/Q_ref.
    A zero current removes that bond from the search. None denotes an
    unreachable target. Parallel bonds remain separate candidates.
    """
    adjacency = [[] for _ in g['names']]
    for (u, v), edge_current in zip(g['edges'], current):
        if edge_current:
            cost = q_ref / (32 * abs(edge_current))
            adjacency[u].append((v, cost))
            adjacency[v].append((u, cost))
    distance = [None] * len(adjacency)
    distance[source] = F(0)
    unvisited = set(range(len(adjacency)))
    while unvisited:
        reachable = [i for i in unvisited if distance[i] is not None]
        if not reachable:
            break
        u = min(reachable, key=lambda i: distance[i])
        unvisited.remove(u)
        for v, cost in adjacency[u]:
            candidate = distance[u] + cost
            if v in unvisited and (distance[v] is None or candidate < distance[v]):
                distance[v] = candidate
    return distance


def graph(name, names, endpoint_pairs):
    """Keep ordered edge identities and check that each occupied slot is unique.

    See GRC-v4 Appendix A, §A.2:
    ../../../substrates/2026-11-GRC-V4/appendix-a-nine-port-specialization.md#a2-port-labeled-graph
    A self-loop consumes two slots at the same vertex; its incidence column
    cancels. Connectivity therefore comes directly from the endpoints.
    """
    assert len(names)==len(set(names))
    occupied = set()
    edges = []
    records = []
    for k, ((u,p),(v,q)) in enumerate(endpoint_pairs):
        assert u in names and v in names and 1 <= p <= 9 and 1 <= q <= 9
        assert (u,p) not in occupied
        occupied.add((u,p))
        assert (v,q) not in occupied
        occupied.add((v,q))
        edges.append((names.index(u),names.index(v)))
        records.append(dict(edge_id=f'{name}-e{k}',tail=[u,p],head=[v,q],
                            kind='boundary'))
    b = incidence(len(names),edges)
    assert all(sum(col) == 0 for col in transpose(b))
    # Components use actual endpoints, including isolated vertices.
    remaining = set(range(len(names)))
    components=[]
    while remaining:
        component={min(remaining)}
        while True:
            grown=component|{v for u,v in edges if u in component}|{u for u,v in edges if v in component}
            if grown == component: break
            component=grown
        components.append(sorted(component)); remaining-=component
    return dict(name=name,names=names,edges=edges,B=b,components=components,
                ports=records,max_active_ports=max([sum(u==v for u,p in occupied) for v in names],default=0))


def small_graph(name, n, edges):
    """Assign the next free slot at each end of every edge, including loops."""
    ports=[0]*n
    endpoints=[]
    for u,v in edges:
        ports[u]+=1; up=ports[u]
        ports[v]+=1; vp=ports[v]
        endpoints.append(((str(u),up),(str(v),vp)))
    return graph(name,list(map(str,range(n))),endpoints)


def published(chirality):
    """Build the two slot assignments of Appendix H.7 for the same target graph."""
    names=[f'n{i}' for i in range(1,10)]+['p','r','o','s1','s2','s3']
    endpoints=[((f's{1+(i-1)%3}',i),(f'n{i}',1)) for i in range(1,10)]
    endpoints += [(('p',1),('n1',4)),(('p',4),('n5',4)),(('p',7),('n9',4)),(('p',2),('r',1))]
    internal=[2,6,7] if chirality=='positive' else [3,4,8]
    endpoints += [(('o',k),(f's{j}',k)) for j,k in enumerate(internal,1)]
    g=graph('published-'+chirality,names,endpoints)
    for e in g['ports'][-3:]: e['kind']='spine'
    return g


def quotient_solve(g,l,rhs):
    """Solve L u = rhs with one grounded vertex per component (Distance §2).

    Component constants lie in the kernel. A balanced demand admits many
    potentials; fixing one zero per component gives the same endpoint contrasts.
    """
    for c in g['components']: assert sum(rhs[i] for i in c)==0
    retained=[i for c in g['components'] for i in c[:-1]]
    reduced=[[l[i][j] for j in retained] for i in retained]
    u=[F(0)]*len(l)
    if retained:
        positive_pivots(reduced)
        sol=solve(reduced,[rhs[i] for i in retained])
        for i,x in zip(retained,sol): u[i]=x
    assert mv(l,u)==rhs
    return u


def distances(g,h):
    """Return squared Hodge distances bᵀu, with None across components (§2)."""
    n=len(g['names']); l=laplacian(g['B'],h)
    r=[[None]*n for _ in range(n)]
    for c in g['components']:
        for i in c:
            for j in c:
                b=demand(n,i,j)
                r[i][j]=dot(b,quotient_solve(g,l,b))
    return r


def validate_subject(g,h):
    """Check that the chosen geometry fits the signed C_PC domain of §H.5.1."""
    n,m=len(g['names']),len(g['edges'])
    assert g['max_active_ports'] < 9  # This suite invokes no expansion dispatcher.
    assert len(h)==m and all(len(row)==m for row in h)
    assert h==transpose(h)
    positive_pivots(h)
    # Appendix H.5 reads H = I + Z/2. Recover the carrier, check its norm and
    # allow couplings only between edges sharing a site (Appendix H.4).
    z=scaled(add(h,scaled(eye(m),-1)),2)
    norm_sq=sum(v*v for row in z for v in row)
    assert norm_sq <= F(1,64)**2
    for e,(u,v) in enumerate(g['edges']):
        for f,(x,y) in enumerate(g['edges']):
            if not {u,v}&{x,y}: assert z[e][f]==0
    # P projects onto component constants. Positive grounded pivots of
    # L - (I-P)/64 certify that every other eigenvalue exceeds the §H.4.1
    # cutoff. An isolated vertex contributes its own constant mode.
    l=laplacian(g['B'],h)
    projector=[[F(0)]*n for _ in range(n)]
    for c in g['components']:
        for i in c:
            for j in c: projector[i][j]=F(1,len(c))
    shifted=add(l,scaled(add(eye(n),scaled(projector,-1)),-F(1,64)))
    retained=[i for c in g['components'] for i in c[:-1]]
    positive_pivots([[shifted[i][j] for j in retained] for i in retained])
    # Uniform C=7/5: constant potential, zero baseline/read/current/flat,
    # unchanged resource. Z+ = exp(-1) Z remains in the signed carrier ball.
    c=[F(7,5)]*n
    assert mv(transpose(g['B']),c)==[0]*m
    return dict(graph=g['name'],port_capacity='PASS',star_support='PASS',
                carrier_frobenius_squared=str(norm_sq),selector_gap='>1/64 on nonconstant modes',
                uniform_ordinary_continuation='C unchanged, J=f=0, Z+=exp(-1) Z',
                expansion='not invoked; every fixture has fewer than nine occupied ports per vertex')


def check_geometry(g,h):
    """Exercise the proof in Distance §2 on every pair in each small graph."""
    domain=validate_subject(g,h)
    n,m=len(g['names']),len(g['edges'])
    bmat=g['B']; bt=transpose(bmat); l=laplacian(bmat,h); hi=inverse(h)
    r=distances(g,h)
    pairs=0
    for component in g['components']:
        for i in component:
            for j in component:
                assert r[i][j]==r[j][i]
                assert r[i][j]==0 if i==j else r[i][j]>0
                for k in component:
                    # The rational entries r are squared distances. To check
                    # sqrt(r_ik) <= sqrt(r_ij) + sqrt(r_jk), square first,
                    # then compare the positive excess to 2*sqrt(r_ij*r_jk).
                    excess=r[i][k]-r[i][j]-r[j][k]
                    assert excess<=0 or excess**2 <= 4*r[i][j]*r[j][k]
                if i==j: continue
                rhs=demand(n,i,j); u=quotient_solve(g,l,rhs)
                flow=mv(h,mv(bt,u))
                # The dual minimizer z = H Bᵀu has energy r. Rescaling u to
                # unit endpoint contrast gives the reciprocal energy 1/r.
                assert mv(bmat,flow)==rhs
                assert dot(flow,mv(hi,flow))==r[i][j]
                f=[v/r[i][j] for v in u]
                assert dot(rhs,f)==1 and dot(f,mv(l,f))==1/r[i][j]
                # Every projected edge basis gives a feasible cycle variation.
                for e in range(m):
                    unit=eye(m)[e]
                    ue=quotient_solve(g,l,mv(bmat,unit))
                    cyc=[x-y for x,y in zip(unit,mv(h,mv(bt,ue)))]
                    assert mv(bmat,cyc)==[0]*n
                    trial=[x+y for x,y in zip(flow,cyc)]
                    assert dot(trial,mv(hi,trial))==r[i][j]+dot(cyc,mv(hi,cyc))
                pairs+=1
    weights=[sqrt_bounds(r[u][v]) for u,v in g['edges']]
    lo,_=shortest_paths(n,g['edges'],[a for a,b in weights])
    hi_path,_=shortest_paths(n,g['edges'],[b for a,b in weights])
    for i in range(n):
        for j in range(n):
            assert (r[i][j] is None)==(lo[i][j] is None)
            if r[i][j] is not None:
                # Certified upper path cost must dominate the Hodge distance.
                assert hi_path[i][j]**2 >= r[i][j]
    # Reorienting edges changes coordinates by a diagonal sign matrix S.
    # B becomes BS and H becomes SHS; their product BHBᵀ must stay fixed.
    signs=[F(-1 if i%2 else 1) for i in range(m)]
    br=[[x*signs[e] for e,x in enumerate(row)] for row in bmat]
    hr=[[h[i][j]*signs[i]*signs[j] for j in range(m)] for i in range(m)]
    assert laplacian(br,hr)==l
    # Vertex permutation includes endpoints and ports; it preserves distances.
    perm=list(reversed(range(n)))
    gp=graph(g['name']+'-relabelled',list(reversed(g['names'])),
             [(tuple(e['tail']),tuple(e['head'])) for e in g['ports']])
    rp=distances(gp,h)
    assert rp==[[r[i][j] for j in perm] for i in perm]
    return dict(domain=domain,ordered_nontrivial_pairs=pairs,
                metric_dual_flow_and_unit_contrast='PASS',orientation_and_vertex_covariance='PASS',
                squared_distances=[[str(x) if x is not None else None for x in row] for row in r])


class ExactFirstBeat:
    """Keep the geometry fixed at its initial H=I for the first read (Distance §5).

    Every intervention shares the same graph operators. K below sends a
    potential to the change in vertex resources, so C_next = C + K Phi(C).
    Only Phi(C) is nonlinear in the incoming resources.
    """

    def __init__(self, g):
        self.g = g
        self.b = g['B']
        self.bt = transpose(self.b)
        self.n = len(self.b)
        self.m = len(self.b[0])
        self.h = F(32)
        self.l = laplacian(self.b, eye(self.m))

        # Build K through the edge-space read of Appendix H.4.1.
        self.a = add(mm(self.bt, self.b), scaled(eye(self.m), F(3, 4)))
        self.y_map = scaled(mm(inverse(self.a), self.bt), -F(1, 1024))
        self.j_map = add(scaled(self.bt, -F(1, 1024)), scaled(self.y_map, F(1, 4)))
        self.k = scaled(mm(self.b, self.j_map), -self.h)

        # Cross-check in vertex coordinates using B(BᵀB + 3I/4)⁻¹
        # = (BBᵀ + 3I/4)⁻¹B. The two constructions have different dimensions.
        vertex_operator = add(self.l, scaled(eye(self.n), F(3, 4)))
        correction = add(eye(self.n), scaled(inverse(vertex_operator), F(1, 4)))
        assert self.k == scaled(mm(self.l, correction), self.h / 1024)

    def run(self, c):
        """Return the one-beat observables and verify sufficient resource/carrier bounds."""
        assert all(0 <= x <= 4 for x in c)
        phi = [x/64 - ((v-2)**3 - (v-2)) for x, v in zip(mv(self.l, c), c)]
        y = mv(self.y_map, phi)
        j0 = [-v/1024 for v in mv(self.bt, phi)]
        assert mv(self.a, y) == j0
        current = mv(self.j_map, phi)
        flat = [v/2 for v in y]
        post = [v+x for v, x in zip(c, mv(self.k, phi))]
        assert post == [v - self.h*x for v, x in zip(c, mv(self.b, current))]
        assert sum(post) == sum(c) and all(0 <= v <= 4 for v in post)

        # Each edge in the dynamic tests has two distinct endpoints, hence
        # tr S(f) = sum(f_e²)/2 (§H.4). The positive semidefinite source is
        # bounded in Frobenius norm by its trace. With Z=0, §H.5's writer
        # scales S by 1-exp(-1), keeping the next carrier inside its ball.
        trace = sum(v*v/2 for v in flat)
        assert trace < F(1, 64) and max(map(abs, flat)) < F(1, 32)
        return dict(post=post, current=current, flat=flat, trace=trace)

    def potential_coefficients(self, c, v):
        """Coefficients of epsilon, epsilon² and epsilon³ in Phi(c+epsilon*v)."""
        linear = [x/64 - (3*(z-2)**2 - 1)*w for x, z, w in zip(mv(self.l, v), c, v)]
        quadratic = [-3*(z-2)*w*w for z, w in zip(c, v)]
        cubic = [-w**3 for w in v]
        return linear, quadratic, cubic

    def polynomial(self, c, i, p):
        """Derive the exact signed response per unit transferred (Distance §§4–5).

        v = e_i - e_p conserves charge. Expand Phi(c+epsilon*v) using the
        cubic site law s(c)=(c-2)^3-(c-2). After applying K and dividing the
        change in C_next by epsilon, the response is a+b*epsilon+d*epsilon².
        The constant a is the infinitesimal response. There is no remainder.
        """
        v = demand(self.n, i, p)
        linear, quadratic, cubic = self.potential_coefficients(c, v)
        constant = [w+x for w, x in zip(v, mv(self.k, linear))]
        return constant, mv(self.k, quadratic), mv(self.k, cubic)


def bound_amplitude(model, base, baseline, source, reservoir, target, theta):
    """Certify the §5 detection and admission tests for every 0 < epsilon <= 1/64.

    The sweeps in dynamic_pressure test individual values. Here an exact
    polynomial bounds the response, resource and writer throughout the interval.
    """
    a, b, d = model.polynomial(base, source, reservoir)
    emax = F(1, 64)
    radius = emax * abs(b[target]) + emax**2 * abs(d[target])
    lower = max(F(0), abs(a[target]) - radius)
    upper = abs(a[target]) + radius

    # Input resources vary linearly, so checking the far endpoint suffices
    # together with the admitted baseline. The post-beat change is epsilon
    # times the normalized response, hence each bound has one extra power.
    v = demand(model.n, source, reservoir)
    assert all(0 <= z + emax*w <= 4 for z, w in zip(base, v))
    post_radii = [
        emax*abs(x) + emax**2*abs(y) + emax**3*abs(z) for x, y, z in zip(a, b, d)
    ]
    post_lower = min(x-r for x, r in zip(baseline['post'], post_radii))
    post_upper = max(x+r for x, r in zip(baseline['post'], post_radii))
    assert 0 < post_lower and post_upper < 4

    # Propagate the same potential polynomial to the current flat f = y/2
    # to bound the PC writer (Appendix H.5) on the entire amplitude interval.
    flat_terms = [
        [x/2 for x in mv(model.y_map, term)]
        for term in model.potential_coefficients(base, v)
    ]
    flat_bounds = [
        abs(f) + sum(emax**power * abs(term[e]) for power, term in enumerate(flat_terms, 1))
        for e, f in enumerate(baseline['flat'])
    ]
    trace_bound = sum(x*x/2 for x in flat_bounds)
    assert max(flat_bounds) < F(1, 32) and trace_bound < F(1, 64)
    return dict(
        source=model.g['names'][source], target=model.g['names'][target],
        epsilon_interval='0 < epsilon <= 1/64', lower=str(lower), upper=str(upper),
        certified_hit=lower >= theta, certified_nonhit=upper < theta,
        interval_admission=dict(post_lower=str(post_lower), post_upper=str(post_upper),
                                flat_upper=str(max(flat_bounds)), source_trace_upper=str(trace_bound)),
    )


def dynamic_pressure(protocol, g):
    """Vary the intervention on §5's reset-origin and uniform-resource backgrounds."""
    model = ExactFirstBeat(g)
    names = g['names']
    p = names.index('p')
    r = names.index('r')
    # These are the H.13.1 reset resources after H.7 allocates the parent's
    # share to o and its three satellites. Each background has total charge 21.
    c=[F(709,320),F(1051,640),F(6663,3200),F(77,50),F(3,2),F(77,50),
       F(77,50),F(77,50),F(3,2),F(14,5),F(1),F(0),F(21,640),F(651,320),F(21,640)]
    backgrounds={'published':c,'uniform':[F(7,5)]*15}
    # The fixed chart moves with its node and edge identities; this does not
    # permute the nine mechanical port labels into a new chart.
    flipped=graph('published-reoriented',names,[
        (tuple(e['head']),tuple(e['tail'])) if k%2 else (tuple(e['tail']),tuple(e['head']))
        for k,e in enumerate(g['ports'])])
    reoriented=ExactFirstBeat(flipped).run(c)
    original=model.run(c)
    assert reoriented['post']==original['post']
    assert reoriented['current']==[j*(-1 if k%2 else 1) for k,j in enumerate(original['current'])]
    relabelled=graph('published-permuted',list(reversed(names)),[
        (tuple(e['tail']),tuple(e['head'])) for e in g['ports']])
    renamed=ExactFirstBeat(relabelled).run(list(reversed(c)))
    assert renamed['post']==list(reversed(original['post'])) and renamed['current']==original['current']
    theta = F(1, 64)
    results = {}
    total_runs = 0
    unique_interventions = 0
    signed_amplitudes = [
        F(size) * sign for size in protocol['amplitudes'] for sign in protocol['amplitude_signs']
    ]
    reservoir_amplitude = F(protocol['reservoir_sweep_epsilon'])
    sweeps = [
        ('amplitude', [p], signed_amplitudes),
        ('reservoir', range(model.n), [reservoir_amplitude]),
    ]
    for label,base in backgrounds.items():
        baseline=model.run(base)
        previous=first_beat(base,g['B'],F(32))
        assert baseline['post']==previous['post'] and baseline['current']==previous['current']
        baseline_f = single_source_functional(g, baseline['current'], r)
        edge_costs = [F(21)/(32*abs(j)) if j else None for j in baseline['current']]
        prior_f, _ = shortest_paths(model.n, g['edges'], edge_costs)
        assert baseline_f == prior_f[r]
        rows = []
        rejected = []
        census = []
        initial_states = set()
        # Hold p fixed to sweep signed amplitudes. Then fix epsilon and vary
        # the compensating site. Retaining their intersection makes each
        # sweep independently inspectable; the final counts separate repeats.
        for mode, reservoirs, amplitudes in sweeps:
            for reservoir in reservoirs:
                for i in range(model.n):
                    if i == reservoir:
                        continue
                    c0, c1, c2 = model.polynomial(base, i, reservoir)
                    for eps in amplitudes:
                        pert = base.copy()
                        pert[i] += eps
                        pert[reservoir] -= eps
                        identity = dict(mode=mode, source=names[i], reservoir=names[reservoir], epsilon=str(eps))
                        # A source/reservoir transfer outside the resource box
                        # is undefined (§4). Keep it out of the measured responses.
                        if not all(0<=x<=4 for x in pert):
                            rejected.append(dict(**identity,reason='initial resource outside [0,4]'))
                            continue
                        run = model.run(pert)
                        total_runs += 1
                        initial_states.add(tuple(pert))
                        # D_F always starts at r here. Each changed initial
                        # state generates its own current and hence its own costs.
                        functional = single_source_functional(g, run['current'], r)
                        f1, f3 = functional[names.index('n1')], functional[names.index('n3')]
                        n1_farther = f1 is not None and f3 is not None and f1 > f3
                        census.append(dict(
                            **identity,
                            post_min=str(min(run['post'])), post_max=str(max(run['post'])),
                            source_trace=str(run['trace']),
                            functional_r_n1=None if f1 is None else str(f1),
                            functional_r_n3=None if f3 is None else str(f3),
                            functional_ordering='n1-farther' if n1_farther else 'other-or-disconnected',
                        ))
                        # A target is eligible only when its initial observable
                        # C_j was untouched by either endpoint of the transfer.
                        for j in range(model.n):
                            if j in (i, reservoir):
                                continue
                            response = (run['post'][j] - baseline['post'][j]) / eps
                            polynomial = c0[j] + eps*c1[j] + eps**2*c2[j]
                            assert response == polynomial
                            rows.append(dict(
                                **identity, target=names[j], signed_response=str(response),
                                absolute_response=str(abs(response)), hit=abs(response) >= theta,
                                infinitesimal_response=str(c0[j]),
                                linear_error_bound=str(abs(eps*c1[j]) + abs(eps**2*c2[j])),
                            ))
        # Rescore the original 182 observations (14 sources × 13 targets) at
        # each threshold. Changing the detector requires no new evolution.
        original_observations = [
            row for row in rows if row['mode'] == 'amplitude' and row['epsilon'] == '1/1024'
        ]
        magnitudes = [F(row['absolute_response']) for row in original_observations]
        threshold_scan = []
        for threshold_text in protocol['thresholds']:
            threshold = F(threshold_text)
            detections = sum(magnitude >= threshold for magnitude in magnitudes)
            threshold_scan.append(dict(threshold=threshold_text, detections=detections))

        # Compare r→n2 with n2→r using the same compensating site.
        original = {}
        signatures = {}
        for row in rows:
            if (row['source'], row['target']) not in [('r', 'n2'), ('n2', 'r')]:
                continue
            direction = row['source'] + '->' + row['target']
            if row['mode'] == 'reservoir':
                signatures.setdefault(row['reservoir'], {})[direction] = row['hit']
            elif row['epsilon'] == '1/1024':
                original[direction] = row['hit']
        changed = [site for site, outcomes in signatures.items() if outcomes != original]
        # For the reciprocal comparison and r→n1, go beyond the sampled grid.
        uniform_amplitude_bounds = [
            bound_amplitude(model, base, baseline, names.index(source), p, names.index(target), theta)
            for source, target in [('r', 'n2'), ('n2', 'r'), ('r', 'n1')]
        ]
        unique_interventions += len({(run['source'], run['reservoir'], run['epsilon']) for run in census})
        results[label]=dict(rows=rows,rejected_interventions=rejected,run_bounds=census,
            distinct_perturbed_initial_states=len(initial_states),
            functional_ordering_counts={key:sum(r['functional_ordering']==key for r in census) for key in ['n1-farther','other-or-disconnected']},
            threshold_scan=threshold_scan,reciprocal_by_reservoir=signatures,
            reservoirs_changing_original_reciprocal_signature=changed,
            continuous_amplitude_bounds=uniform_amplitude_bounds)
        if label=='published':
            assert original=={'r->n2':False,'n2->r':True}
            assert signatures['s2']=={'r->n2':True,'n2->r':False}
            assert all(r['functional_ordering']=='n1-farther' for r in census)
            assert uniform_amplitude_bounds[0]['certified_nonhit']
            assert uniform_amplitude_bounds[1]['certified_hit']
            assert uniform_amplitude_bounds[2]['certified_hit']
        else:
            assert all(not row['hit'] and F(row['absolute_response']) > 0 for row in original_observations)
    # At the two uniform extremes the ordinary state exists, but every
    # nonzero pair transfer either overfills its target or exhausts its donor.
    boundary=[]
    for value in [F(0),F(4)]:
        base=[value]*15; run=model.run(base)
        assert run['post']==base and run['current']==[0]*16
        eps=F(1,1024); valid=0
        for i in range(15):
            for j in range(15):
                if i==j: continue
                pert=base.copy(); pert[i]+=eps; pert[j]-=eps
                valid+=all(0<=v<=4 for v in pert)
        assert valid==0
        boundary.append(dict(resource=str(value),ordinary_fixed_point=True,
            admissible_pair_interventions=valid,operational_status='undefined for this intervention, not infinite',
            geometric_status='unchanged finite metric within the connected graph',
            functional_status='off-diagonal infinite with positive fixed Q_ref and zero floor'))
    return dict(backgrounds=results,boundary_controls=boundary,admitted_perturbed_runs=total_runs,
                unique_admitted_interventions=unique_interventions,
                distinct_perturbed_initial_states=sum(r['distinct_perturbed_initial_states'] for r in results.values()),
                response_polynomial='Delta C/epsilon = v + K[(L/64-Ds(C))v - 3 epsilon (C-2)v^2 - epsilon^2 v^3]',
                operator='K=(32/1024)L[I+(1/4)(3I/4+L)^(-1)]',
                complete_first_beat_coordinate_covariance='PASS for signed edge orientation and vertex ordering, including authoritative current and continuity',
                resource_and_carrier_bounds='PASS on every recorded admitted run; invalid inputs explicitly rejected')


def main():
    protocol = json.loads((BASE / 'pressure-protocol.json').read_text(encoding='utf-8'))
    # Each small graph isolates one question. Does the path distance lose
    # information? Can a cycle change H invisibly? How are parallel edges,
    # disconnected components, loops and a lone vertex measured (§§2–3)?
    path = small_graph('path', 3, [(0, 1), (1, 2)])
    cycle = small_graph('cycle', 3, [(0, 1), (1, 2), (2, 0)])
    parallel = small_graph('parallel', 2, [(0, 1), (0, 1)])
    positive = published('positive')
    negative = published('negative')
    fixtures = [
        path, cycle, parallel,
        small_graph('components-and-isolate', 5, [(0, 1), (2, 3)]),
        small_graph('loop-and-edge', 2, [(0, 0), (0, 1)]),
        small_graph('singleton-with-loop', 1, [(0, 0)]),
        small_graph('singleton-no-edges', 1, []),
        positive, negative,
    ]
    # Appendix H.7 changes three slot numbers between chiralities. Both the
    # vertex incidence and the three-port row of each endpoint are preserved.
    assert positive['B'] == negative['B']
    for left, right in zip(positive['ports'], negative['ports']):
        for endpoint in ['tail', 'head']:
            left_row = (left[endpoint][1] - 1) // 3
            right_row = (right[endpoint][1] - 1) // 3
            assert left_row == right_row
    geometry=[]
    # The large graph's exact pair metric was already checked exhaustively;
    # its domain and both actual port charts are verified here.
    for g in fixtures:
        h=eye(len(g['edges']))
        geometry.append(check_geometry(g,h) if len(g['names'])<=5 else dict(domain=validate_subject(g,h)))
    # Distance §2, "What the path lengths leave out." Flip only the sign
    # of the off-diagonal coupling. Compare both adjacent pairs and the
    # only pair requiring a path of two occupied edges.
    a = F(1, 1024)
    hp = [[F(1), a], [a, F(1)]]
    hm = [[F(1), -a], [-a, F(1)]]
    geometry += [check_geometry(path,hp),check_geometry(path,hm)]
    rp,rm=distances(path,hp),distances(path,hm)
    assert rp[0][1] == rm[0][1]
    assert rp[1][2] == rm[1][2]
    assert rp[0][2] != rm[0][2]
    assert rm[0][2]>rm[0][1]+rm[1][2]
    # Finite change with an indefinite increment; scalar scaling and a
    # positive increment are checked separately, all within the carrier ball.
    rhs=demand(3,0,2)
    up=quotient_solve(path,laplacian(path['B'],hp),rhs)
    um=quotient_solve(path,laplacian(path['B'],hm),rhs)
    qp=mv(transpose(path['B']),up); qm=mv(transpose(path['B']),um)
    dh=add(hm,scaled(hp,-1))
    assert rm[0][2]-rp[0][2]==-dot(qm,mv(dh,qp))
    hs=scaled(hp,F(2049,2048)); validate_subject(path,hs)
    rs=distances(path,hs)
    hadd=add(hp,scaled(eye(2),F(1,2048))); validate_subject(path,hadd)
    radd=distances(path,hadd)
    for i in range(3):
        for j in range(3):
            assert rs[i][j]==rp[i][j]*F(2048,2049)
            assert radd[i][j]<=rp[i][j]
    # Cycle-direction change is star-supported on the triangle and lies
    # strictly inside the signed PC carrier ball.
    hc = add(eye(3), [[F(1, 1024)]*3 for _ in range(3)])
    geometry.append(check_geometry(cycle, hc))
    assert laplacian(cycle['B'], hc) == laplacian(cycle['B'], eye(3))
    # In measure-normalized coordinates L becomes M⁻¹ᐟ² L M⁻¹ᐟ², so the
    # applied demand must become M⁻¹ᐟ² b. Ground the last vertex and check
    # that the transformed pairing still gives the original squared distance.
    l=laplacian(path['B'],hp); root_measure=[F(1),F(2),F(3)]
    symmetric=[[l[i][j]/root_measure[i]/root_measure[j] for j in range(3)] for i in range(3)]
    rhs=demand(3,0,2); transformed=[x/s for x,s in zip(rhs,root_measure)]
    u=solve([row[:-1] for row in symmetric[:-1]],transformed[:-1])+[F(0)]
    assert mv(symmetric,u)==transformed and dot(transformed,u)==rp[0][2]
    assert dot(rhs,root_measure)!=0  # Untransformed covector violates the kernel condition.
    # Actual equal parallel currents on a capacity-valid C_PC graph.
    # With total resource 3, §3 assigns two separate costs using Q_ref=3.
    # Pooling the currents first would double throughput and halve the cost.
    model=ExactFirstBeat(parallel)
    run=model.run([F(1),F(2)]); currents=run['current']
    assert currents[0]==currents[1] and currents[0]!=0
    costs=[F(3)/(32*abs(j)) for j in currents]
    df,_=shortest_paths(2,parallel['edges'],costs)
    aggregated=F(3)/(32*sum(map(abs,currents)))
    assert df[0][1]==2*aggregated
    dynamic=dynamic_pressure(protocol,positive)
    result=dict(schema='grc-distance-pressure-results-v1',status='PASS',
        arithmetic='Exact fractions; no tolerances for pass/fail; sqrt enclosures only for geometric path costs.',
        graphs=[{k:g[k] for k in ['name','names','ports','components','max_active_ports']} for g in fixtures],
        geometry=geometry,
        geometric_path_information_loss=dict(H_plus=[[str(v) for v in row] for row in hp],
            H_minus=[[str(v) for v in row] for row in hm],same_DG=True,
            end_squared_distances=[str(rp[0][2]),str(rm[0][2])],
            energy_costs=[str(1/rp[0][2]),str(1/rm[0][2])],
            statement='Both H lie in the signed C_PC domain; identical path distances do not determine Hodge compliance.'),
        functional_parallel_aggregation=dict(current=list(map(str,currents)),
            individual_edge_distance=str(df[0][1]),aggregate_interface_distance=str(aggregated),
            statement='Two declared observables on the same valid two-parallel-edge graph differ by a factor of two.'),
        vertex_measure_covariance='PASS with transformed covectors; untransformed endpoint difference fails kernel orthogonality',
        finite_variation_scaling_and_loewner_monotonicity='PASS inside the signed C_PC domain',
        dynamic=dynamic,
        limitations='Constructed static uniform subjects and exact one-beat C_PC sweeps, not a runtime certification, a stochastic sample, or long-horizon evidence. Self-loop subjects use zero loop incidence and perform no expansion. All graph fixtures pass explicit nine-port capacity and stage/domain checks.')
    print('Signed Hodge examples: matching path distances, squared endpoint distances '
          + ' and '.join(result['geometric_path_information_loss']['end_squared_distances']) + '.')
    print(f"Admitted perturbation evaluations: {dynamic['admitted_perturbed_runs']}"
          f" ({dynamic['unique_admitted_interventions']} distinct interventions across both backgrounds).")
    detections = dynamic['backgrounds']['published']['reciprocal_by_reservoir']
    for reservoir in ['p', 's2']:
        hits = [direction for direction, hit in detections[reservoir].items() if hit]
        print(f"Compensating at {reservoir}: {', '.join(hits)} detected.")
    return result


if __name__ == '__main__':
    run_check(main, __doc__)
