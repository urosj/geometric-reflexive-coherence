[GRC-v4 · Contents](../2026-11-GRC-V4.md#contents)

## Appendix A. GRC9V4: Nine-Port Specialization of GRC-v4

### A.1 Specialization statement and ownership

GRC9V4 is the substantive nine-port specialization of the graph-generic GRC-v4 substrate and inherits its ordered-port mechanics from [G-RC-9](../2026-04-GRC-9.md):

```text
GRC9V4
    = GRCV4 common contract
    + nine-port graph mechanics
    + fixed-chart GRC9 differential specialization
    + GRC9 mechanical refinement and coarse-graining
    + exact profile-scoped GRC9V3 disabled compatibility.
```

Equivalently, the accepted bounded factorization is

```math
\mathrm{GRCV4}
\longrightarrow
\mathrm{GRC9V4}
\longrightarrow
\mathrm{GRC9V3}.
```

The first arrow adds substrate mechanics. The second selects an exact compatibility branch. Neither arrow says that GRC9V4 is merely a wrapper, that nine ports are universally necessary, or that every future V4 profile has already passed the same promotion audit.

The accepted provenance audit partitions the specialization into eight GRC9-intrinsic objects and five GRC9V3-target-specific compatibility objects:

| Parent object | Provenance disposition | Specialization role |
|---|---|---|
| `BASE-GRC9-ROW-BASIS-DIFFERENTIAL` | `GRC9_intrinsic` | Fixed-port-chart row gradient, signed Hessian, net-flux summary, and baseline row-basis backend. |
| `GRC9-ORDERED-PORTS` | `GRC9_intrinsic` | Nine ordered interface slots on every GRC9 node. |
| `GRC9-ROW-COLUMN-CHART` | `GRC9_intrinsic` | Fixed $`3\times3`$ row/column factorization of the nine ports. |
| `GRC9-SATURATION` | `GRC9_intrinsic` | Local representational-capacity gate at nine active ports. |
| `GRC9-MECHANICAL-EXPANSION` | `GRC9_intrinsic` | Column-preserving local module replacement and boundary reassignment. |
| `GRC9-HYBRID-SPARK` | `GRC9_intrinsic` | Hybrid candidate combining GRC9 saturation with GRC-v3 basin-interior signed-Hessian degeneracy. |
| `GRC9-CHILD-BASIN-STABILIZATION` | `GRC9_intrinsic` | Completion only after post-expansion gain of a stable child basin or attractor. |
| `GRC9-COLUMN-COARSE-GRAINING` | `GRC9_intrinsic` | Chart-specific $`\mathcal G`$/Split operator, including exact signed-flux mode. |
| `BASE-DISABLED-TRANSITION` | `GRC9_specialization_specific` | Exact profile-scoped transition reduction to GRC9V3. |
| `BASE-DISABLED-STATE` | `GRC9_specialization_specific` | Exact profile-scoped authoritative-state projection to GRC9V3. |
| `BASE-DISABLED-OBSERVABLE` | `GRC9_specialization_specific` | Exact equality on the GRC9V3 observable set with V4-only surfaces projected out. |
| `BASE-DISABLED-LIFECYCLE` | `GRC9_specialization_specific` | Exact use of GRC9V3 lifecycle/event semantics only on the disabled branch. |
| `L-A-INITIALIZER-GRC9V3` | `GRC9_specialization_specific` | Exact GRC9V3 base-conductance reconstruction bound to Candidate-A target initialization. |

The remaining fifty-four parent objects in the immutable D10.2 population belong to graph-generic GRC-v4, core-theory basis, or substrate-independent profile/claim grammar. D11-C adds three graph-generic Candidate C objects, while D11-G9 adds ten GRC9V4-only expansion objects stated in A.6. Appendix A consumes the generic objects through the main paper rather than restating them as GRC9 discoveries.

### A.2 Port-labeled graph

A GRC9V4 state lives on a port graph

```math
\Gamma=(V,E,\sigma),
```

where every undirected edge is attached to one ordered port at each endpoint:

```math
\sigma(e)=\bigl((i,r),(j,s)\bigr),
\qquad
r,s\in\{1,\ldots,9\}.
```

An inactive port is an unused interface slot. The active degree is

```math
\deg_{\mathrm{act}}(i)
=
\#\left\{
 r\in\{1,\ldots,9\}:
 \exists e\text{ incident to }(i,r)
\right\}
\leq 9.
```

The underlying adjacency remains undirected. Flux is oriented by a declared coordinate convention on each undirected edge. For a unique occupied endpoint pair,

```math
w_{ij}=w_{ji},
\qquad
J_{ji}=-J_{ij}.
```

An implementation may store edge-attached quantities either once per undirected edge or at the two occupied endpoint ports, provided that the endpoint pairing is unique and the symmetry/antisymmetry relations are exact. With port coordinates $`(a,b)`$ at node $`i`$,

```math
w_{ij}\equiv w_{i,a,b},
\qquad
J_{ij}\equiv J_{i,a,b}.
```

Multiple edges, when admitted, require explicit edge identity and aggregation; they cannot be hidden behind a single port lookup.

The nine ports are mechanical interface data. They do not add a second resource coordinate, do not replace complete-profile identity, and do not make port-attached caches independent state. Candidate and realization authority remains exactly as defined in the graph-generic main paper.

### A.3 Fixed $`3\times3`$ chart

Each ordered port index is identified with one mode row and one polarity column:

```math
a,b\in\{1,2,3\},
\qquad
r=b+3(a-1).
```

The row and column partitions are

```math
\mathcal R_1=\{1,2,3\},
\quad
\mathcal R_2=\{4,5,6\},
\quad
\mathcal R_3=\{7,8,9\},
```

and

```math
\mathcal C_1=\{1,4,7\},
\quad
\mathcal C_2=\{2,5,8\},
\quad
\mathcal C_3=\{3,6,9\}.
```

For an active port $`(a,b)`$ at node $`i`$, let $`n(i,a,b)`$ be the neighbor reached through that port.

The two chart axes have different roles:

- **Mode rows** supply the three fixed local directional classes used by the GRC9 row-basis differential and node-tensor backend.
- **Polarity columns** supply stable interface families used for deterministic boundary reassignment, column-preserving refinement, and the $`\mathcal G`$/Split coarse-graining operator.

The chart is a fixed discrete convention. It is not an additional dynamical field, not a host-space embedding frame, and not evidence that continuum RC contains nine primitive directions. A different local chart would be a different specialization contract.

### A.4 Fixed row-basis differential backend

Let $`\mathcal T_i^{(a)}`$ be the occupied edges incident to node $`i`$ through mode row $`a`$. Define

```math
Z_i^{(a)}
=
\sum_{j:\,(i,j)\in\mathcal T_i^{(a)}}w_{ij},
```

with zero row contribution when $`Z_i^{(a)}=0`$. The accepted row-basis gradient summary is

```math
\mathbf g_i
=
\sum_{a=1}^{3}
\left(
\frac{1}{Z_i^{(a)}}
\sum_{j:\,(i,j)\in\mathcal T_i^{(a)}}
 w_{ij}(C_j-C_i)
\right)\mathbf e_a.
```

The baseline diagonal row-basis Hessian summary is

```math
H_i
=
\sum_{a=1}^{3}
\left(
\frac{1}{Z_i^{(a)}}
\sum_{j:\,(i,j)\in\mathcal T_i^{(a)}}
 w_{ij}(C_j-C_i)
\right)
\mathbf e_a\otimes\mathbf e_a,
```

and the accepted sign convention is

```math
\widetilde H_i=s_HH_i,
\qquad
s_H\in\{+1,-1\},
```

with $`s_H`$ chosen so that stable basin interiors are positive-definite under the declared convention.

The row net-flux summary is

```math
\mathbf J_i^{\mathrm{net}}
=
\sum_{a=1}^{3}
\left(
\sum_{e\in\mathcal T_i^{(a)}}J_{i,e}
\right)\mathbf e_a.
```

The accepted GRC9V3 hybrid node tensor remains diagonal in this row basis. In its historical notation,

```math
K_i[a,a]
=
\lambda_c C_i
+
\xi_c
\sum_{j\in\text{row }a}
 w_{ij}(C_j-C_i)^2
+
\zeta_c
\left(\sum_jJ_{ij}\right)^2.
```

The $`\xi_c`$ contribution is row-local and diagonal; it is not an outer product of $`\mathbf g_i`$. The $`\zeta_c`$ contribution is an isotropic scalar added to each diagonal entry; it is not $`\mathbf J_i^{\mathrm{net}}(\mathbf J_i^{\mathrm{net}})^\top`$.

This historical row tensor must not be relabeled as graph $`K_4`$. It is a GRC9/GRC9V3 chart-based analytic surface, whereas V4 $`K_4`$ is the typed graph-local bilinear structural object developed in the main paper.

The specialization fixes

```text
frame_mode = fixed_port_chart
hessian_backend = row_basis_diagonal
```

for its baseline. A weighted-least-squares Hessian may be exposed as a named comparison backend, but it cannot silently become the default. Backend identity, sign convention, regularization, stage, and comparison status are part of the complete specialization profile.

### A.5 Saturation and the hybrid spark candidate

The mechanical saturation gate is exact full occupancy:

```math
\deg_{\mathrm{act}}(s)=9.
```

Near-saturation rules, virtual stubs, or an eight-port trigger are successor/extension choices and are not the baseline GRC9V4 specialization.

A geometric basin seed in the GRC-v3 reading satisfies

```math
\lVert\mathbf g_i\rVert<\varepsilon_\nabla,
\qquad
\lambda_{\min}(\widetilde H_i)>\varepsilon_H>0.
```

The baseline GRC9V3/GRC9V4 hybrid candidate condition is

```math
\deg_{\mathrm{act}}(s)=9
\quad\wedge\quad
\lVert\mathbf g_s\rVert<\varepsilon_\nabla
\quad\wedge\quad
\lambda_{\min}(\widetilde H_s)<\varepsilon_{\mathrm{spark}}.
```

This is the `current_hybrid_signed_hessian` lane. It combines a GRC9 capacity condition with GRC-v3 basin-interior and signed-Hessian degeneracy evidence.

The per-column mechanical diagnostic

```math
H_s^{(b)}
=
\sum_{a=1}^{3}
 w_{s,a,b}
 \bigl(C_{n(s,a,b)}-C_s\bigr),
\qquad b=1,2,3,
```

is retained as a distinct GRC9 diagnostic. It enters direct spark gating only under the named opt-in `grc9v3_column_h_assisted` lane, with explicit configuration and evidence. A column-cancellation proxy may not be reported as direct column-$`H`$ evidence, and changing the default lane is a semantic profile change.

Three states remain distinct:

1. **candidate source condition:** saturation plus basin-interior signed-Hessian degeneracy;
2. **mechanical expansion:** the local graph replacement and column-preserving boundary reassignment occurred;
3. **completed hybrid spark:** the post-expansion dynamics established an additional stable child basin or attractor.

### A.5.1 Baseline represented-flow regions and geometric seeds

The [accepted P9-10.1a successor](https://github.com/urosj/graph-reflexive-coherence/blob/89055aec9357b3263c60047f0bf2fa54c7255039/implementation/investigations/grc9v4-constitutive-design/decisions/p9-basin-interface/Authority.json)
(`P9-10.1a-CL-N-BASIN-001`) supplies the missing enabled-GRC9V4 baseline
membership/identity contract. It selects `grc9v4-terminal-flow-regions-v1` as a
present-flow diagnostic. The local seed inequality in A.5 alone does not select
a partition. The successor does not redefine D10/D11, the generic constitutive
law, or the disabled GRC9V3 classifier.

Capture one admitted state's fresh realization read, independently for current
and reset roles when needed. Current, row gradient, signed row Hessian and net
flux must come from that one capture and its associated C/W/Z. A read-only query
binds the captured publication; a successful operation binds its fully
reconstructed prospective target before publication. A consumed pre-continuity
current, an OS predictor, an old CI root or stale history cannot substitute for
that fresh read.

Let D be the finite directed support of the represented edge current. Positive J
adds tail-to-head incidence, negative J reverses it, and both signed zeros add
no arc. Preserve opposite flows on distinct parallel edges. There is no epsilon,
clipping, net-flux aggregation or largest-edge selection. Nonfinite inputs fail.
This definition concerns represented signs, not certified exact-real signs.

Contract strongly connected components (SCCs) to the condensation DAG. Write

```math
R(v)=\{T:T\text{ is a terminal SCC reachable from }v\}.
```

Every node reaches a terminal. A terminal is **recirculating** if it has multiple
members or a nonzero self-loop; otherwise it is a singleton **sink** if it has
an external incoming arc, or a **quiescent** singleton with no nonzero incident
arc. For each sink s define the partial region

```math
B_s=\{v:R(v)=\{\{s\}\}\}.
```

A node reaching multiple terminals is ambiguous and unassigned; a node reaching
only a recirculating or quiescent terminal reports that status and is unassigned.
These are valid observations. Retain all SCCs, including nonterminals, with
cyclic/terminal flags, each node's own component and reachable-terminal set.
Terminal assignments or net-flux summaries alone can hide an upstream cycle.

The regions are disjoint and forward-closed in D: along v→w, nonempty R(w) is a
subset of R(v), so assignment to s is preserved along each outgoing arc. Every
assigned node has a path to s within its region. A quiescent node cannot have a
distinct upstream predecessor. These frozen-graph facts do not establish
attraction, convergence, or temporal invariance. An upstream cycle may have an
exit to s while an unconstrained infinite walk stays on the cycle.

Zero current yields no assigned regions. More generally, on a closed graph an
exactly divergence-free represented current yields no assigned regions: a
singleton sink would have strictly negative outward divergence, the negative
sum of its incoming magnitudes. Meaningful geometry or stable dynamics can
exist despite empty diagnostic assignment.

Keep the geometric seed layer separate:

```math
\sum_a g_i[a]^2<\varepsilon_\nabla^2,
\qquad \min_a\widetilde H_i[a,a]>\varepsilon_H>0.
```

Square both the represented coordinates and threshold exactly, without first
rounding an underflowing or overflowing square. Equality fails the strict tests.
Resolve sign and thresholds through the declared fixed-row binding. Report seed
flags for every node, including unassigned nodes; seeds neither override flow
membership nor require saturation. Flow labels do not enter spark gating.

The public `basin_attributes` bundle contains complete component evidence,
typed per-node status/assignment and separate seed attributes. Its derived,
partial `basin_identity` projection assigns graph-scoped labels

```text
"grc9v4-flow-basin-sha256:" + SHA256(JCS({policy_id, graph_digest, sink_node_id}))
```

where the sink ID retains integer/string type, including the valid empty string.
Canonical representation order is not a tie-break. A label may stay equal while
membership changes or reappear after disappearance; neither proves physical
persistence. Relabeling transports members/references and recomputes identities.
Orientation reversal with current-sign reversal preserves D. This covariance is
conditional on transporting represented operands; a fresh finite-precision solve
after reordering requires separate numerical conformance.

An observation binds the role's existing immutable scientific/reset-state
projection, graph/orientation, complete profile/model, context, exact numerical
policy/backend, evaluator/release, stage and applicable root/certificate identity.
The predecessor state projection excludes the new bundle, avoiding recursive
hashes. Bind lossless represented operands, or an existing read identity that
already binds them, with a retrievable witness. State content is not a temporal
occurrence ID. Tolerance accuracy alone cannot guarantee repeated labels near
zero: positive, negative and zero represented reads may all satisfy one error
bound and have different sign graphs. Exact-observation replay must verify the
same binding/operands or fail explicitly. A declared state-only restore creates
a new observation and cannot silently replace failed exact replay.

These labels are derived diagnostic references, not transported physical basin
identities. Their recomputation supplies no interspace identification. Using
regions to define causal state, normalization, hierarchy, events, or basin-indexed
cross-state comparisons must satisfy the applicable D4/D9 transport/accounting
contract even without feedback into current. Equal hashes with changed members
do not authorize such comparison; unrelated graph edits can change every label
without constituting physical basin birth. No event is emitted merely for a
diagnostic relabel, and no hidden basin-history owner is introduced.

An explicit specialization/schema successor binds this policy; old models and
snapshots retain their meanings and support limits. Construction, steps,
assignment, expansion, migration, rebase, reset and load must preserve freshness
and both-role semantics. Invalid classification/serialization aborts before sole
publication with complete rollback, whereas ambiguity/recirculation/quiescence
remain successful observations. Disabled delegation remains unchanged.

The six successor contracts are `P9-EC-GRC9-BASIN-INPUTS`,
`P9-EC-GRC9-BASIN-MEMBERSHIP`, `P9-EC-GRC9-BASIN-SEEDS`,
`P9-EC-GRC9-BASIN-IDENTITY`, `P9-EC-GRC9-BASIN-LIFECYCLE` and
`P9-EC-GRC9-BASIN-CEILING`. They close the design debt. The [bounded implementation disposition](https://github.com/urosj/graph-reflexive-coherence/blob/89055aec9357b3263c60047f0bf2fa54c7255039/implementation/phase-9-grcv4/tranche-10/P9-10.6-ReleaseDisposition.md)
records the subsequent basin-interface and lifecycle evidence for the first four
families (C_OS, C_CI, A_CI and A_PC) and the six later family-specific
acceptances. Each applies to its declared targets, reads and histories. Spark
completion has separate evidence in §15. Numeric abundance, general hierarchy
evolution and full conformance remain outside this basin classifier’s scope.

### A.6 Mechanical expansion as a typed V4 topology event

The selected enabled expansion profile is `grc9v4_axis_preserving_chiral_same_port_expansion_v1`. It applies to an exactly saturated source $`s`$:

```math
\deg_{\mathrm{act}}(s)=9,
```

with one old edge occupying each source port $`1,\ldots,9`$. For desired external capacity $`D_{\mathrm{eff}}\geq9`$, define

```math
n_{\mathrm{cap}}
=\left\lceil\frac{D_{\mathrm{eff}}-2}{7}\right\rceil,
\qquad
n_{\mathrm{canonical}}=\max(4,n_{\mathrm{cap}}).
```

The legacy all-center spine is not admissible at saturation: the inherited boundary map sends old source port $`5`$ to $`(s_2,5)`$, while its second spine edge also consumes $`(s_2,5)`$. Operation order or parallel-edge support does not repair two edges claiming the same local endpoint.

#### A.6.1 Boundary reservation and primary chiral spine

All nine inherited boundary endpoints are reserved before any internal endpoint is allocated. For an old edge with source endpoint $`(s,r)`$ and external endpoint $`(j,t)`$, let $`b(r)`$ be the column of port $`r`$. The exact map is

```math
\boxed{
((s,r),(j,t))
\longmapsto
((s_{b(r)},r),(j,t)).
}
```

It preserves old edge identity, the external endpoint, the local port, row, column, and declared coordinate orientation.

Define three-cycle addition by

```math
x\oplus_3k=1+((x-1+k)\bmod3).
```

The event binds explicit module chirality $`\epsilon\in\{-1,+1\}`$ and

```math
\beta_\epsilon(b)=b\oplus_3\epsilon,
\qquad
r_b^\epsilon=\beta_\epsilon(b)+3(b-1).
```

The selected primary edges are

```math
\boxed{
(c,r_b^\epsilon)\leftrightarrow(s_b,r_b^\epsilon),
\qquad b=1,2,3.
}
```

Thus

```math
\epsilon=+1:
\quad
(c,2)\leftrightarrow(s_1,2),\quad
(c,6)\leftrightarrow(s_2,6),\quad
(c,7)\leftrightarrow(s_3,7),
```

and

```math
\epsilon=-1:
\quad
(c,3)\leftrightarrow(s_1,3),\quad
(c,4)\leftrightarrow(s_2,4),\quad
(c,8)\leftrightarrow(s_3,8).
```

Every internal edge uses the same port type at both endpoints. Each row and column appears exactly once in the primary spine, and every satellite internal port lies outside that satellite's inherited boundary column.

#### A.6.2 Arbitrary-size deterministic tree

Let

```math
m=n_{\mathrm{canonical}}-4=3q+\rho,
\qquad \rho\in\{0,1,2\}.
```

When $`\rho=0`$, `growth_phase` is exactly `none`. When $`\rho>0`$, the event binds an explicit $`\phi\in\{1,2,3\}`$ selecting the first remainder branch; a second remainder follows in chirality order. Supplying a phase with no remainder, or omitting it when a remainder exists, fails closed.

The exact precommit failure dispositions are:

```text
missing chirality
  -> module_chirality_required

rho > 0 and growth_phase is absent
  -> module_growth_phase_required

rho = 0 and growth_phase is not none
  -> reject_noncanonical_inactive_growth_phase
```

Every internal edge in branch $`b`$ uses row $`b`$. At a branch node whose incoming edge uses column $`c`$, the ordered outward rotor is

```math
\mathcal O_\epsilon(c)
=\left(c\oplus_3\epsilon,c\oplus_3(-\epsilon)\right).
```

The first creation-order node in the branch with an unused rotor port is the parent. The next local-ordinal child uses that identical port at its own endpoint. This creation-order breadth-first rule is deterministic, gives each primary branch one initial free recursive valence, and changes available valence by $`+1`$ per added child. It therefore cannot stall for any finite admitted module size.

The resulting $`n`$-node module is connected and acyclic with $`n-1`$ internal edges. Its maximum external capacity is exactly

```math
\boxed{
D_{\mathrm{ext,max}}(n)=9n-2(n-1)=7n+2.
}
```

Internal row counts and internal column counts each differ by at most one. Simultaneous cyclic row, column, and branch rotation rotates an active phase and preserves chirality; reflection flips chirality and reflects the active phase. No port number, node-ID parity, iteration order, thread schedule, global counter, or hidden random state may select chirality or phase.

#### A.6.3 Stable event identity and initialization

The stable event ID has grammar `grc-event-sha256:<64-lowercase-hex-digits>`. Its digest payload binds the source graph and sink, $`D_{\mathrm{eff}}`$, module size, chirality, canonical growth phase, port policies, bond seed, resource map, and candidate/history policies.

Base role IDs are:

```text
<event-id>/core
<event-id>/satellite/1
<event-id>/satellite/2
<event-id>/satellite/3
<event-id>/internal/1
<event-id>/internal/2
<event-id>/internal/3
```

For $`w=\max(1,\operatorname{len}(\operatorname{decimal}(m)))`$, extra roles are:

```text
<event-id>/extra/<b>/<local-ordinal-zero-padded-to-w>
<event-id>/internal/extra/<b>/<local-ordinal-zero-padded-to-w>
```

Old edge IDs are preserved. Missing, duplicate, or colliding role IDs reject the event before commit.

Every new internal reference edge receives the same resolved $`w_{\mathrm{bond}}>0`$ and zero incoming/reference current. This is a chart-neutral reference seed, not Candidate A history, Candidate C state, persistent $`Z_4`$, or a completed current solve.

For the unit-measure profile, current and reset resource state use the same map:

```math
C_c^+=0,
\qquad
C_{s_b}^+=p_bC_s^-,
\qquad
C_{x_{b,\ell}}^+=0,
```

where $`p_b\geq0`$, $`\sum_bp_b=1`$, and the canonical baseline is $`p_1=p_2=p_3=1/3`$. Hence $`\Delta Q_{\mathrm{event}}=0`$ for this unit-measure profile. For non-unit future measures, the graph-generic $`\varpi`$-charge law controls conservation.

#### A.6.4 Whole-lifecycle completion and legacy boundary

The expansion is one typed atomic lifecycle event:

- Candidate A uses exact old-edge lineage together with an admitted positive target initializer, another admitted full-target edge-history policy, or explicit full-target history loss. The selected policy is identity-bearing and is fixed before target construction; the event may not switch policies after observing target admission;
- Candidate C's target complete profile supplies the entire exact $`W_{C,\mathrm{tr}}`$ map before selector, Hodge, $`\Phi_{0,C}`$, $`J_{0,C}`$, response, geometry, and analysis surfaces are rederived;
- persistent $`K_4`$ history uses one typed whole-carrier $`L_{K4,\mathrm{evt}}`$, or the whole source carrier is archived and the whole target carrier is reset to zero with a loss receipt;
- RG2b and every other realization rebuild target surfaces; and
- current state, reset state, resource, history, profile, event receipt, and target readmission commit atomically or not at all.

Partial $`K_4`$ preservation with zero-filled new components is forbidden. A failed target check preserves the complete source lifecycle state.

GRC9 and GRC9V3 remain unchanged. Exact disabled compatibility applies only on

```math
\mathcal D_{\mathrm{V3,defined}}
:=
\left\{
\text{source states for which unchanged legacy authority determines one unique target}
\right\}.
```

The saturated port-$`5`$ conflict is outside that domain and returns `legacy_expansion_target_undefined`, identifies the conflicting clauses, and commits no graph, resource, state, history, reset, or receipt mutation. The enabled chiral V4 rule is not executed and relabeled exact V3 behavior.

This construction is governed by the ten D11-G9 normative objects and `D11-G9-CL-N-001`. Its claim is design-level GRC9V4 mechanical and lifecycle closure, not GRC9/GRC9V3 repair, runtime conformance, completed child formation, stability, endpoint effect, physical chirality selection, or uniqueness.

### A.7 Child-basin stabilization and spark completion

Mechanical expansion supplies representational room. Section 15 completes one
specific scientific meaning of the post-event child requirement. Its classifier
uses all strict descents of $`-C`$, complete terminal domains, the fixed-row seed
test and an every-neighbor barrier. The actual fresh source must contain the
expanded vertex in a qualified parent. Whole target child domains must belong
to that parent's lineage footprint, with at least one new module anchor.

The resulting sequence is

```text
fresh qualified parent + saturation + signed-Hessian degeneracy
    -> admitted chiral expansion and actual resource/history transfer
    -> positive ordinary post-event dynamics
    -> full-state invariant attracting domain with two spatial descendants
    -> positive completion window and one local child gain.
```

Appendix H supplies explicit source graphs, charge-21 prestates, allocations,
complete physical maps and direct certificates for all ten realizations. The
uniform basin criterion holds throughout each full-dimensional domain, so the
completion window records an indefinitely stable organization rather than a
transient observation. Several spatial children coexist in one attracting
full-field state; separate full-state attractors are not required.

If no domain is certified or no new module anchor qualifies, mechanical
refinement alone remains insufficient. The exact-equation result does not
execute a native hierarchy transaction. Native completion publication must
preserve source/event identity, invalidate stale candidates and register the
event's local gain atomically at most once; reset and replay earn no new gain.

### A.8 Invertible column coarse-graining and Split

Let $`X_{i,a,b}\geq0`$ be a nonnegative port-attached scalar field. Define the column total

```math
\bar{X}_{i,b}
=
\sum_{a=1}^{3}X_{i,a,b},
```

and the intra-column profile

```math
\pi^X_{i,a\mid b}
=
\begin{cases}
\dfrac{X_{i,a,b}}{\bar{X}_{i,b}},
& \bar{X}_{i,b}>0,\\[6pt]
\dfrac13,
& \bar{X}_{i,b}=0,
\end{cases}
\qquad
\sum_{a=1}^{3}\pi^X_{i,a\mid b}=1.
```

The lossless column representation is

```math
\mathcal G(X)
=
(\bar{X},\pi^X),
```

with exact refinement

```math
\operatorname{Split}(\bar{X},\pi^X)_{i,a,b}
=
\pi^X_{i,a\mid b}\,\bar{X}_{i,b}.
```

An admissible coarse pair requires $`\pi^X_{i,\cdot\mid b}\in\Delta^2`$ and, when $`\bar{X}_{i,b}=0`$, the same canonical uniform profile $`\pi^X_{i,a\mid b}=1/3`$ used by $`\mathcal G`$. On those admitted nonnegative domains,

```math
\operatorname{Split}\circ\mathcal G
=
\operatorname{Id},
\qquad
\mathcal G\circ\operatorname{Split}
=
\operatorname{Id}.
```

Signed flux requires a separate exact mode. Decompose

```math
J=J^+-J^-,
\qquad
J^+=\max(J,0),
\qquad
J^-=\max(-J,0),
```

and apply $`\mathcal G`$/Split independently to $`J^+`$ and $`J^-`$. A signed column total plus an absolute profile is a compressed diagnostic and is not lossless.

The public capability means the actual $`\mathcal G`$/Split operator surface. Coarse-cache invalidation, refresh, or storage alone does not satisfy it. Cached coarse states must be invalidated after relevant value or topology changes, but cache hygiene is not the mathematical operator.

This coarse-graining is chart-specific. It must not be promoted into generic graph coarsening, and its column families retain their GRC9 interface meaning.

### A.9 Exact GRC9V3 Candidate A initializer binding

The graph-generic main paper defines the role of a history-free Candidate A target initializer. GRC9V4 binds that role to the exact [GRC9V3 Specification](https://github.com/urosj/graph-reflexive-coherence/blob/89055aec9357b3263c60047f0bf2fa54c7255039/specs/grc-9-v3-spec.md) base-conductance reconstruction.

On the target GRC9 port graph, rebuild the fixed-row gradient summaries $`\mathbf g_u(C)`$ and $`\mathbf g_v(C)`$ from the target resource state and target profile context. With the incoming/reference edge flux supplied by the declared target GRC9V3 stage, define

```math
I_A^{\mathrm{GRC9V3}}(C,U,G)_e
=
\max\!\left(
10^{-12},
\exp\!\left[
-\alpha\frac{C_u+C_v}{2}
-\frac{\beta}{2}
\lVert\mathbf g_u(C)-\mathbf g_v(C)\rVert^2
-\frac{\gamma}{2}J_{e,\mathrm{in}}^2
\right]
\right).
```

The baseline target profile binds

```text
frame_mode = fixed_port_chart
hessian_backend = row_basis_diagonal
curvature_backend = none
```

as specialization identity. The initializer directly consumes the fixed-row gradient surface and the curvature-disabled conductance law; the Hessian backend remains load-bearing for target-profile readmission, basin, and spark semantics rather than entering the conductance exponent. The reconstructed scalar conductance is then used by the exact GRC9V3 potential and potential-flow stages.

This initializer is history-free:

- it consumes target $`C`$, target graph/chart identity, target context, and the declared incoming/reference current stage;
- it does not preserve source Candidate A temporal history;
- it emits the direction-specific temporal-$`W`$ history-loss receipt when used as a fallback event or migration initializer;
- it must pass target-profile readmission before commit.

The exact formula and fixed-row backend are specialization content. They are not promoted with the graph-generic migration grammar and do not redefine the generic Candidate A functional.

### A.10 Exact disabled-profile compatibility matrix

Exact reduction to GRC9V3 is not one undifferentiated “backward compatibility” claim. Every current profile has four independent obligations:

1. **transition:** the disabled V4 step executes the exact declared GRC9V3 transition;
2. **state:** the authoritative state projects to the GRC9V3 state surface, with V4-only history set to canonical zero or explicitly archived;
3. **observable:** equality is required only on the GRC9V3 observable set, with V4-only diagnostics, profile metadata, and receipts projected out;
4. **lifecycle:** only the disabled branch uses GRC9V3 lifecycle and event semantics; enabled V4 typed events are not relabeled as GRC9V3 events.

The four parent contracts are `BASE-DISABLED-TRANSITION`, `BASE-DISABLED-STATE`, `BASE-DISABLED-OBSERVABLE`, and `BASE-DISABLED-LIFECYCLE`.

#### A.10.1 Forty independent contract rows

| Complete profile | Transition contract | State contract | Observable contract | Lifecycle contract |
|---|---|---|---|---|
| `A_CI` | `D10.2-EC-DISABLED-A_CI-TRANSITION` | `D10.2-EC-DISABLED-A_CI-STATE` | `D10.2-EC-DISABLED-A_CI-OBSERVABLE` | `D10.2-EC-DISABLED-A_CI-LIFECYCLE` |
| `C_CI` | `D10.2-EC-DISABLED-C_CI-TRANSITION` | `D10.2-EC-DISABLED-C_CI-STATE` | `D10.2-EC-DISABLED-C_CI-OBSERVABLE` | `D10.2-EC-DISABLED-C_CI-LIFECYCLE` |
| `A_OS` | `D10.2-EC-DISABLED-A_OS-TRANSITION` | `D10.2-EC-DISABLED-A_OS-STATE` | `D10.2-EC-DISABLED-A_OS-OBSERVABLE` | `D10.2-EC-DISABLED-A_OS-LIFECYCLE` |
| `C_OS` | `D10.2-EC-DISABLED-C_OS-TRANSITION` | `D10.2-EC-DISABLED-C_OS-STATE` | `D10.2-EC-DISABLED-C_OS-OBSERVABLE` | `D10.2-EC-DISABLED-C_OS-LIFECYCLE` |
| `A_RG2b` | `D10.2-EC-DISABLED-A_RG2b-TRANSITION` | `D10.2-EC-DISABLED-A_RG2b-STATE` | `D10.2-EC-DISABLED-A_RG2b-OBSERVABLE` | `D10.2-EC-DISABLED-A_RG2b-LIFECYCLE` |
| `C_RG2b` | `D10.2-EC-DISABLED-C_RG2b-TRANSITION` | `D10.2-EC-DISABLED-C_RG2b-STATE` | `D10.2-EC-DISABLED-C_RG2b-OBSERVABLE` | `D10.2-EC-DISABLED-C_RG2b-LIFECYCLE` |
| `A_PC` | `D10.2-EC-DISABLED-A_PC-TRANSITION` | `D10.2-EC-DISABLED-A_PC-STATE` | `D10.2-EC-DISABLED-A_PC-OBSERVABLE` | `D10.2-EC-DISABLED-A_PC-LIFECYCLE` |
| `C_PC` | `D10.2-EC-DISABLED-C_PC-TRANSITION` | `D10.2-EC-DISABLED-C_PC-STATE` | `D10.2-EC-DISABLED-C_PC-OBSERVABLE` | `D10.2-EC-DISABLED-C_PC-LIFECYCLE` |
| `A_CI_PC` | `D10.2-EC-DISABLED-A_CI_PC-TRANSITION` | `D10.2-EC-DISABLED-A_CI_PC-STATE` | `D10.2-EC-DISABLED-A_CI_PC-OBSERVABLE` | `D10.2-EC-DISABLED-A_CI_PC-LIFECYCLE` |
| `C_CI_PC` | `D10.2-EC-DISABLED-C_CI_PC-TRANSITION` | `D10.2-EC-DISABLED-C_CI_PC-STATE` | `D10.2-EC-DISABLED-C_CI_PC-OBSERVABLE` | `D10.2-EC-DISABLED-C_CI_PC-LIFECYCLE` |

No row is implied by another. In particular, transition equality does not establish state, observable, or lifecycle equality.

#### A.10.2 Profile-specific transition reduction

| Profile | Exact disabled transition disposition | V4-only authority removed or neutralized |
|---|---|---|
| `A_CI` | Disable temporal $`W_A`$ and CI; reconstruct exact legacy GRC9V3 base conductance; execute the exact GRC9V3 step. | `W_A` temporal authority; exact GRC9V3 surfaces are reconstructed under the target branch. |
| `C_CI` | Disable constitutive sector Read-Back and CI; execute the exact GRC9V3 step; any $`T_C`$ surface is diagnostic only. | constitutive `T_C`/Hodge Read-Back; exact GRC9V3 surfaces are reconstructed under the target branch. |
| `A_OS` | Disable temporal $`W_A`$ and the OS geometry channel; execute the exact GRC9V3 step. | `W_A` temporal authority; exact GRC9V3 surfaces are reconstructed under the target branch. |
| `C_OS` | Disable sector Read-Back and the OS geometry channel; execute the exact GRC9V3 step. | constitutive `T_C`/Hodge Read-Back; exact GRC9V3 surfaces are reconstructed under the target branch. |
| `A_RG2b` | Disable temporal $`W_A`$ and RG2b; execute the exact GRC9V3 step. | `W_A` temporal authority; exact GRC9V3 surfaces are reconstructed under the target branch. |
| `C_RG2b` | Disable sector Read-Back and RG2b; execute the exact GRC9V3 step. | constitutive `T_C`/Hodge Read-Back; exact GRC9V3 surfaces are reconstructed under the target branch. |
| `A_PC` | Disable PC with canonical $`Z_{4,A}=0`$, disable temporal $`W_A`$, and execute the exact GRC9V3 step. | `W_A` temporal authority and canonical `Z_4=0`; exact GRC9V3 surfaces are reconstructed under the target branch. |
| `C_PC` | Disable PC with canonical $`Z_{4,C}=0`$, disable sector Read-Back, and execute the exact GRC9V3 step. | constitutive `T_C`/Hodge Read-Back and canonical `Z_4=0`; exact GRC9V3 surfaces are reconstructed under the target branch. |
| `A_CI_PC` | Disable CI and PC, set canonical $`Z_{4,A}=0`$, disable temporal $`W_A`$, and execute the exact GRC9V3 step. | `W_A` temporal authority and canonical `Z_4=0`; exact GRC9V3 surfaces are reconstructed under the target branch. |
| `C_CI_PC` | Disable CI and PC, set canonical $`Z_{4,C}=0`$, disable sector Read-Back, and execute the exact GRC9V3 step. | constitutive `T_C`/Hodge Read-Back and canonical `Z_4=0`; exact GRC9V3 surfaces are reconstructed under the target branch. |

The state projection is candidate-specific. For A profiles, temporal $`W_A`$ authority is removed and the exact GRC9V3 base conductance is reconstructed at its native stage. For C profiles, $`T_C`$, $`P_M`$, $`H_M`$, the resolvent, and related V4 causal surfaces are projected out or left diagnostic-only. Persistent profiles additionally set $`Z_{4,a}`$ to canonical zero or archive it through an explicit loss receipt.

Observable equivalence is intentionally narrower than byte equality. V4-only solver receipts, profile metadata, split residuals, carrier diagnostics, selector diagnostics, and event receipts are not part of the GRC9V3 observable set merely because an implementation stores them.

Lifecycle equivalence is branch-scoped. The enabled V4 lifecycle retains typed profile migration, history transport/loss, and whole-tuple event semantics. Only after explicit migration into the disabled target branch may GRC9V3 snapshot, reset, event, and step semantics govern the state. Exact event reduction is further restricted to the domain where unchanged legacy authority defines a unique target. The saturated port-$`5`$ conflict returns `legacy_expansion_target_undefined` without mutation and cannot be replaced by the enabled D11-G9 construction.

### A.11 GRC9V4 claim boundary

GRC9V4 is substantive because the nine-port graph, fixed chart, row backend, capacity gate, mechanical expansion, child-basin completion, and column coarse-graining continue to constrain the dynamics and lifecycle. Exact GRC9V3 reduction does not erase those mechanics; it selects their accepted V3 transition and state interpretation when V4 additions are disabled.

The appendix establishes only the current bounded specialization:

- nine ordered ports are not promoted into graph-generic GRC-v4;
- the paper does not prove that nine is the unique or necessary port count;
- the fixed $`3\times3`$ chart is a discrete convention, not a continuum primitive;
- the row-basis backend is not the generic GRC-v4 differential backend;
- the historical GRC9 row tensor is not graph $`K_4`$;
- the baseline hybrid spark lane remains signed-Hessian-based, while column-$`H`$ assistance is explicit opt-in;
- enabled mechanical expansion is the accepted explicit-chirality, conditional-phase, collision-free same-port tree and remains one typed GRC9V4 topology event rather than generic graph topology change;
- the selected expansion is not claimed unique, physically chirality-selecting, runtime-conformant, or sufficient for child-basin completion;
- $`\mathcal G`$/Split is a chart-specific operator, not cache hygiene and not generic graph coarsening;
- exact GRC9V3 compatibility is limited to the ten current profiles, four named surfaces, and the domain on which unchanged legacy authority defines one unique target;
- the saturated legacy port-$`5`$ conflict fails closed and is not repaired in GRC9 or GRC9V3;
- future GRC9 constitutive, realization, chart, geometry, event, or compatibility profiles reopen both generic and specialization provenance at the earliest affected contract;
- runtime implementation and conformance remain unauthorized by this appendix.

The bounded specialization claim is `D11-G9-CL-N-001`. Its twenty subordinate contracts are enumerated in Appendix G alongside the unchanged D10.2 registry.

---

[Continue to Appendices B–C. Notation and complete profile registry](appendices-b-c-notation-and-profiles.md).
