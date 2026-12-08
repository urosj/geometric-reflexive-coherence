#!/usr/bin/env python3
"""Check signed Hodge examples, port assignments and one-beat protocol sweeps."""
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


def single_source_functional(g,current,source,q_ref=F(21)):
    """Dijkstra on edge identities; independent of the older Floyd-Warshall."""
    n=len(g['names']); adjacency=[[] for _ in range(n)]
    for (u,v),j in zip(g['edges'],current):
        if j:
            cost=q_ref/(32*abs(j))
            adjacency[u].append((v,cost)); adjacency[v].append((u,cost))
    d=[None]*n; d[source]=F(0); todo=set(range(n))
    while todo:
        finite=[i for i in todo if d[i] is not None]
        if not finite: break
        u=min(finite,key=lambda i:d[i]); todo.remove(u)
        for v,cost in adjacency[u]:
            if v in todo and (d[v] is None or d[u]+cost<d[v]): d[v]=d[u]+cost
    return d


def graph(name, names, endpoint_pairs):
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
    ports=[0]*n
    endpoints=[]
    for u,v in edges:
        ports[u]+=1; up=ports[u]
        ports[v]+=1; vp=ports[v]
        endpoints.append(((str(u),up),(str(v),vp)))
    return graph(name,list(map(str,range(n))),endpoints)


def published(chirality):
    names=[f'n{i}' for i in range(1,10)]+['p','r','o','s1','s2','s3']
    endpoints=[((f's{1+(i-1)%3}',i),(f'n{i}',1)) for i in range(1,10)]
    endpoints += [(('p',1),('n1',4)),(('p',4),('n5',4)),(('p',7),('n9',4)),(('p',2),('r',1))]
    internal=[2,6,7] if chirality=='positive' else [3,4,8]
    endpoints += [(('o',k),(f's{j}',k)) for j,k in enumerate(internal,1)]
    g=graph('published-'+chirality,names,endpoints)
    for e in g['ports'][-3:]: e['kind']='spine'
    return g


def quotient_solve(g,l,rhs):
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
    n=len(g['names']); l=laplacian(g['B'],h)
    r=[[None]*n for _ in range(n)]
    for c in g['components']:
        for i in c:
            for j in c:
                b=demand(n,i,j)
                r[i][j]=dot(b,quotient_solve(g,l,b))
    return r


def validate_subject(g,h):
    """Port graph plus the exact selected C_PC fixed-geometry domain."""
    n,m=len(g['names']),len(g['edges'])
    assert g['max_active_ports'] < 9  # This suite invokes no expansion dispatcher.
    assert len(h)==m and all(len(row)==m for row in h)
    assert h==transpose(h)
    positive_pivots(h)
    z=scaled(add(h,scaled(eye(m),-1)),2)
    norm_sq=sum(v*v for row in z for v in row)
    assert norm_sq <= F(1,64)**2
    for e,(u,v) in enumerate(g['edges']):
        for f,(x,y) in enumerate(g['edges']):
            if not {u,v}&{x,y}: assert z[e][f]==0
    # The selector includes exactly the component constants; isolates are
    # components, not numerical singularities to be regularized away.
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
                    excess=r[i][k]-r[i][j]-r[j][k]
                    assert excess<=0 or excess**2 <= 4*r[i][j]*r[j][k]
                if i==j: continue
                rhs=demand(n,i,j); u=quotient_solve(g,l,rhs)
                flow=mv(h,mv(bt,u))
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
    # Signed reorientation transforms the full matrix, not just incidence.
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
    """Precomputed independent exact vertex response and edge residuals, H=I."""
    def __init__(self,g):
        self.g=g; self.b=g['B']; self.bt=transpose(self.b)
        self.n=len(self.b); self.m=len(self.b[0]); self.h=F(32)
        self.l=laplacian(self.b,eye(self.m))
        self.a=add(mm(self.bt,self.b),scaled(eye(self.m),F(3,4)))
        ai=inverse(self.a)
        self.y_map=scaled(mm(ai,self.bt),-F(1,1024))
        self.j_map=add(scaled(self.bt,-F(1,1024)),scaled(self.y_map,F(1,4)))
        self.k=scaled(mm(self.b,self.j_map),-self.h)
        av=add(self.l,scaled(eye(self.n),F(3,4)))
        independent=scaled(mm(self.l,add(eye(self.n),scaled(inverse(av),F(1,4)))),self.h/1024)
        assert self.k==independent

    def run(self,c):
        assert all(0 <= x <= 4 for x in c)
        phi=[x/64-((v-2)**3-(v-2)) for x,v in zip(mv(self.l,c),c)]
        y=mv(self.y_map,phi)
        j0=[-v/1024 for v in mv(self.bt,phi)]
        assert mv(self.a,y)==j0
        current=mv(self.j_map,phi); flat=[v/2 for v in y]
        post=[v+x for v,x in zip(c,mv(self.k,phi))]
        assert post==[v-self.h*x for v,x in zip(c,mv(self.b,current))]
        assert sum(post)==sum(c) and all(0 <= v <= 4 for v in post)
        trace=sum(v*v/2 for v in flat)
        assert trace < F(1,64) and max(map(abs,flat)) < F(1,32)
        return dict(post=post,current=current,flat=flat,trace=trace)

    def polynomial(self,c,i,p):
        v=demand(self.n,i,p)
        # Only the Laplacian term has the 1/64 coefficient.
        linear=[x/64-(3*(z-2)**2-1)*w for x,z,w in zip(mv(self.l,v),c,v)]
        c0=[w+x for w,x in zip(v,mv(self.k,linear))]
        c1=mv(self.k,[-3*(z-2)*w*w for z,w in zip(c,v)])
        c2=mv(self.k,[-w**3 for w in v])
        return c0,c1,c2


def dynamic_pressure(protocol,g):
    model=ExactFirstBeat(g); names=g['names']; p=names.index('p')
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
    theta=F(1,64); results={}; total_runs=0
    for label,base in backgrounds.items():
        baseline=model.run(base)
        previous=first_beat(base,g['B'],F(32))
        assert baseline['post']==previous['post'] and baseline['current']==previous['current']
        baseline_f=single_source_functional(g,baseline['current'],names.index('r'))
        prior_f,_=shortest_paths(15,g['edges'],[F(21)/(32*abs(j)) if j else None for j in baseline['current']])
        assert baseline_f==prior_f[names.index('r')]
        rows=[]; rejected=[]; census=[]; initial_states=set()
        for mode in ('amplitude','reservoir'):
            amplitudes=[F(x)*s for x in protocol['amplitudes'] for s in protocol['amplitude_signs']] if mode=='amplitude' else [F(protocol['reservoir_sweep_epsilon'])]
            for reservoir in ([p] if mode=='amplitude' else range(15)):
                for i in range(15):
                    if i==reservoir: continue
                    c0,c1,c2=model.polynomial(base,i,reservoir)
                    for eps in amplitudes:
                        pert=base.copy(); pert[i]+=eps; pert[reservoir]-=eps
                        identity=dict(mode=mode,source=names[i],reservoir=names[reservoir],epsilon=str(eps))
                        if not all(0<=x<=4 for x in pert):
                            rejected.append(dict(**identity,reason='initial resource outside [0,4]'))
                            continue
                        run=model.run(pert); total_runs+=1
                        initial_states.add(tuple(pert))
                        minimum=min(run['post']); maximum=max(run['post'])
                        functional=single_source_functional(g,run['current'],names.index('r'))
                        f1,f3=functional[names.index('n1')],functional[names.index('n3')]
                        ordering='n1-farther' if f1 is not None and f3 is not None and f1>f3 else 'other-or-disconnected'
                        census.append(dict(**identity,post_min=str(minimum),post_max=str(maximum),source_trace=str(run['trace']),
                            functional_r_n1=None if f1 is None else str(f1),functional_r_n3=None if f3 is None else str(f3),functional_ordering=ordering))
                        for j in range(15):
                            if j in (i,reservoir): continue
                            response=(run['post'][j]-baseline['post'][j])/eps
                            polynomial=c0[j]+eps*c1[j]+eps**2*c2[j]
                            assert response==polynomial
                            rows.append(dict(**identity,target=names[j],signed_response=str(response),
                                absolute_response=str(abs(response)),hit=abs(response)>=theta,
                                infinitesimal_response=str(c0[j]),linear_error_bound=str(abs(eps*c1[j])+abs(eps**2*c2[j]))))
        main=[r for r in rows if r['mode']=='amplitude' and r['epsilon']=='1/1024']
        threshold_scan=[dict(threshold=x,detections=sum(F(r['absolute_response'])>=F(x) for r in main)) for x in protocol['thresholds']]
        reciprocal=[r for r in rows if (r['source'],r['target']) in [('r','n2'),('n2','r')]]
        signatures={}
        for row in reciprocal:
            if row['mode']=='reservoir':
                signatures.setdefault(row['reservoir'],{})[row['source']+'->'+row['target']]=row['hit']
        original={r['source']+'->'+r['target']:r['hit'] for r in reciprocal if r['mode']=='amplitude' and r['epsilon']=='1/1024'}
        changed=[q for q,sig in signatures.items() if sig!=original]
        # A continuous epsilon bound, not only a five-point sample, for the
        # two promoted directions with original reservoir p.
        uniform_amplitude_bounds=[]
        for i,j in [(10,1),(1,10),(10,0)]:
            a,b,d=model.polynomial(base,i,p)
            emax=F(1,64)
            radius=emax*abs(b[j])+emax**2*abs(d[j])
            lower=max(F(0),abs(a[j])-radius); upper=abs(a[j])+radius
            v=demand(15,i,p)
            assert all(0 <= base[k]+emax*v[k] <= 4 for k in range(15))
            post_radii=[emax*abs(x)+emax**2*abs(y)+emax**3*abs(z) for x,y,z in zip(a,b,d)]
            post_lower=min(x-r for x,r in zip(baseline['post'],post_radii))
            post_upper=max(x+r for x,r in zip(baseline['post'],post_radii))
            assert 0 < post_lower and post_upper < 4
            phi_terms=[
                [x/64-(3*(z-2)**2-1)*w for x,z,w in zip(mv(model.l,v),base,v)],
                [-3*(z-2)*w*w for z,w in zip(base,v)],
                [-w**3 for w in v],
            ]
            flat_terms=[[x/2 for x in mv(model.y_map,term)] for term in phi_terms]
            flat_bounds=[abs(f)+sum(emax**(k+1)*abs(flat_terms[k][e]) for k in range(3)) for e,f in enumerate(baseline['flat'])]
            trace_bound=sum(x*x/2 for x in flat_bounds)
            assert max(flat_bounds) < F(1,32) and trace_bound < F(1,64)
            uniform_amplitude_bounds.append(dict(source=names[i],target=names[j],
                epsilon_interval='0 < epsilon <= 1/64',lower=str(lower),upper=str(upper),
                certified_hit=lower>=theta,certified_nonhit=upper<theta,
                interval_admission=dict(post_lower=str(post_lower),post_upper=str(post_upper),
                    flat_upper=str(max(flat_bounds)),source_trace_upper=str(trace_bound))))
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
            assert all(not r['hit'] and F(r['absolute_response'])>0 for r in main)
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
                unique_admitted_interventions=sum(len({(x['source'],x['reservoir'],x['epsilon']) for x in r['run_bounds']}) for r in results.values()),
                distinct_perturbed_initial_states=sum(r['distinct_perturbed_initial_states'] for r in results.values()),
                response_polynomial='Delta C/epsilon = v + K[(L/64-Ds(C))v - 3 epsilon (C-2)v^2 - epsilon^2 v^3]',
                operator='K=(32/1024)L[I+(1/4)(3I/4+L)^(-1)]',
                complete_first_beat_coordinate_covariance='PASS for signed edge orientation and vertex ordering, including authoritative current and continuity',
                resource_and_carrier_bounds='PASS on every recorded admitted run; invalid inputs explicitly rejected')


def main():
    protocol = json.loads((BASE / 'pressure-protocol.json').read_text(encoding='utf-8'))
    fixtures=[small_graph('path',3,[(0,1),(1,2)]),
              small_graph('cycle',3,[(0,1),(1,2),(2,0)]),
              small_graph('parallel',2,[(0,1),(0,1)]),
              small_graph('components-and-isolate',5,[(0,1),(2,3)]),
              small_graph('loop-and-edge',2,[(0,0),(0,1)]),
              small_graph('singleton-with-loop',1,[(0,0)]),
              small_graph('singleton-no-edges',1,[]),
              published('positive'),published('negative')]
    assert fixtures[-2]['B']==fixtures[-1]['B']
    assert [[(e['tail'][1]-1)//3,(e['head'][1]-1)//3] for e in fixtures[-2]['ports']]==[[(e['tail'][1]-1)//3,(e['head'][1]-1)//3] for e in fixtures[-1]['ports']]
    geometry=[]
    # The large graph's exact pair metric was already checked exhaustively;
    # its domain and both actual port charts are verified here.
    for g in fixtures:
        h=eye(len(g['edges']))
        geometry.append(check_geometry(g,h) if len(g['names'])<=5 else dict(domain=validate_subject(g,h)))
    path=fixtures[0]; a=F(1,1024)
    hp=[[F(1),a],[a,F(1)]]; hm=[[F(1),-a],[-a,F(1)]]
    geometry += [check_geometry(path,hp),check_geometry(path,hm)]
    rp,rm=distances(path,hp),distances(path,hm)
    assert rp[0][1]==rm[0][1] and rp[1][2]==rm[1][2] and rp[0][2]!=rm[0][2]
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
    cyc=fixtures[1]; hc=add(eye(3),[[F(1,1024)]*3 for _ in range(3)])
    geometry.append(check_geometry(cyc,hc))
    assert laplacian(cyc['B'],hc)==laplacian(cyc['B'],eye(3))
    # Correct vertex-measure covariance, with exact square-root coordinates.
    l=laplacian(path['B'],hp); root_measure=[F(1),F(2),F(3)]
    symmetric=[[l[i][j]/root_measure[i]/root_measure[j] for j in range(3)] for i in range(3)]
    rhs=demand(3,0,2); transformed=[x/s for x,s in zip(rhs,root_measure)]
    u=solve([row[:-1] for row in symmetric[:-1]],transformed[:-1])+[F(0)]
    assert mv(symmetric,u)==transformed and dot(transformed,u)==rp[0][2]
    assert dot(rhs,root_measure)!=0  # Untransformed covector violates the kernel condition.
    # Actual equal parallel currents on a capacity-valid C_PC graph.
    parallel=fixtures[2]; model=ExactFirstBeat(parallel)
    run=model.run([F(1),F(2)]); currents=run['current']
    assert currents[0]==currents[1] and currents[0]!=0
    costs=[F(3)/(32*abs(j)) for j in currents]
    df,_=shortest_paths(2,parallel['edges'],costs)
    aggregated=F(3)/(32*sum(map(abs,currents)))
    assert df[0][1]==2*aggregated
    dynamic=dynamic_pressure(protocol,fixtures[-2])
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
