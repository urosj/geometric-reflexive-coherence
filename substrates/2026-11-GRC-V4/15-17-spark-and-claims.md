[GRC-v4 · Contents](../2026-11-GRC-V4.md#contents)

## 15. Constructive Spark Completion in GRC9V4

### 15.1 From mechanical expansion to earned organization

The specialization in Appendix A supplies an admitted graph expansion, a
resource transfer and a lineage map. These create room for new organization;
they do not establish it. A completed spark requires ordinary dynamics on the
expanded graph to produce additional stable children of the actual source
parent. This section gives one sufficient mathematical meaning of that claim
and ten explicit constructions satisfying it. Appendix H supplies the full
equations, exact graph and inputs, certificate proofs and computational data.

The logic has three stages. A fresh source state supplies a qualified parent
and an admitted expansion. Positive ordinary dynamics then enters a full-state
invariant attracting domain. Throughout that domain, the parent's lineage
footprint contains at least two qualified spatial descendants, one with an
anchor in the new module. Their existence is established by the physical
return map, rather than stipulated by the event allocation.

This is a GRC9V4 application of the graph-generic substrate. The contraction
theorem does not require nine ports, but the selected spatial classifier and
the demonstrated event do. The result adds bounded stability evidence for
separately admitted quartic constructions; it does not turn the earlier
baseline profile registry into a universal stability theorem.

### 15.2 Spatial children, parent lineage and local gain

At each vertex $`i`$, let $`g_a(i)`$ be the mean neighbor difference $`C_j-C_i`$
in fixed port row $`a`$, with unit weights for C and incoming conductance
weights for A. Empty rows have mean zero. Set $`\Psi_i=-C_i`$ globally and
direct an arc along every strict neighboring descent of $`\Psi`$. Ties create
no arc. Let $`\mathcal T(i)`$ contain every reachable terminal, whether or not
it qualifies as an anchor. Qualification requires

```math
\sum_{a=1}^{3}g_a(i)^2<16,\qquad
\min_a[-g_a(i)]>\tfrac14,\qquad C_i>\tfrac12,
\qquad \Psi_j-\Psi_i>\tfrac12\quad\text{for every neighbor }j,
```

at least one distinct neighbor, and a complete domain

```math
\mathcal B_i=\{x:\mathcal T(x)=\{i\}\},\qquad |\mathcal B_i|\ge2.
\tag{SC-1}
```

Strict descent on a finite graph is acyclic. Every maximal descent route
from an assigned vertex therefore ends at its unique terminal and remains in that terminal's
complete domain. Distinct domains are disjoint, and every path between
qualified anchors crosses the larger endpoint landscape value by more than
$`1/2`$, using the every-neighbor barrier at that endpoint. Ambiguous vertices
remain unassigned. These are geometric domains, not asserted current
streamlines or independent physical subsystems.

Apply the same test to the actual source. Require a unique qualified complete
parent $`P`$ containing the expanded vertex $`v`$. With lineage $`\pi(x)=v`$ on
the new module and old vertex identity elsewhere, a descendant's **whole**
domain must lie in $`\pi^{-1}(P)`$. Its anchor must be in the new module or be
the surviving parent anchor. At least two descendants, including one new
module anchor, give

```math
\Delta N=N_{\rm desc}-1\ge1. \tag{SC-2}
```

An absent parent makes the test inapplicable. This is a local lineage gain,
not a global basin-count comparison or counterfactual attribution theorem.

### 15.3 Full-state stability and the completion window

Fix the target graph, context, references, complete profile and positive
ordinary duration $`h`$. Let $`T_h`$ include every physical coordinate and writer:
resource, A conductance when present, and persistent carrier when present.
Genuine conserved charge may define the relative physical space.

**Theorem (sufficient spark completion).** Suppose a nonempty closed complete
domain $`K`$, with nonempty interior relative to the full physical space,
satisfies

```math
T_h(K)\subset\operatorname{relint}K,\qquad
\|T_hx-T_hy\|\le q\|x-y\|\quad(x,y\in K),\qquad q<1. \tag{SC-3}
```

Suppose throughout $`K`$ the complete spatial domains, anchor identities,
strict edge directions or exact identity ties, and strict qualification and
barrier margins are uniform. If actual positive post-event evolution enters
$`K`$ and satisfies (SC-2), its selected children persist indefinitely. A
declared positive observation window after entry records completion.

**Proof.** Banach's theorem on $`K`$ gives a unique fixed point $`x_*`$ and
$`\|T_h^nx-x_*\|\le q^n\|x-x_*\|`$. The self-map keeps all future states in
$`K`$. Uniform strict edge order fixes every terminal set; the uniform
predicates preserve qualified anchors and barriers. Thus (SC-1) and (SC-2)
hold at every future beat and at the limit. The finite window records a
positive occurrence; it is not the argument for indefinite stability.
$`\square`$

Several spatial children coexist in one attracting full-field state. There
is no claim of multiple full-state attractors, global attraction or a
continuation spectrum. Contraction of an inner CI root or RG2b graph transform
alone is insufficient: (SC-3) concerns the complete physical map.

For a represented map with uniform error $`\epsilon`$ smaller than the strict
image margin measured relative to the same physical/charge space, exact
preservation of that space gives invariance and the bound
$`\|\widehat x_n-x_*\|\le q^n\|\widehat x_0-x_*\|+ \epsilon(1-q^n)/(1-q)`$. Certified row-predicate agreement and occurrence
accounting are additional native obligations. Exact-equation mathematics
therefore does not silently discharge runtime conformance.

### 15.4 Constitutive and event construction

The admitted witnesses select the same homogeneous site law at every vertex,

```math
V(C)=\tfrac14((C-2)^2-1)^2,
\qquad V'(C)=(C-2)^3-(C-2), \tag{SC-4}
```

consumed as $`-V'`$ in the potential. It changes transport while continuity
$`C^+=C-hBJ`$ still conserves charge exactly. This law addresses a specific
obstruction of earlier zero-site closed-tree subjects: stationary zero
divergence there forces zero current and constant resource, incompatible with
strict qualified anchors. The bounded exclusion does not apply to all graphs
or profiles. The quartic constructions themselves have cyclic source and
target graphs, and their nonconstant equilibria are certified rather than
inferred from the existence of two site wells.

For C, the selected fixed-Hodge read is

```math
\Phi=\tfrac1{64}BHB^TC-V'(C),\quad j_0=-B^T\Phi/1024,\quad
y=(3I/4+HB^TB)^{-1}j_0,\quad J=j_0+y/4,\quad f=H^{-1}y/2.
```

For A the potential combines $`B\operatorname{diag}(W)B^TC/64`$, the same
site term and $`B(H-I)B^TC/64`$. Its conductance law depends on endpoint resource,
weighted row-descriptor differences and selected-current magnitude. The
ordinary step writes resource once, then exponentially relaxes $`\log W`$
toward that law evaluated with final resource, incoming conductance and the
same selected current. Appendix H.4 gives the exact closure and writer;
every conductance direction remains in the certificate.

With $`O=|B|^T|B|`$, the common star source is
$`S(f)=\operatorname{diag}(f)O\operatorname{diag}(f)/4`$.
OS uses a reference read followed by one geometry-corrected read and the
unchanged $`10^{-11}`$ spectral-norm split admission, certified here by a
stronger Frobenius bound. CI selects a unique same-step root at
$`H=I+S(f)/2`$. PC reads $`H=I+Z/2`$ and writes
$`Z^+=e^{-h/32}Z+(1-e^{-h/32})S(f)`$. CI+PC uses $`H=I+(Z+S(f))/2`$ and the
same flat source for its immediate and persistent channels. RG2b derives
$`H=\Gamma(X)`$ from a bounded Lipschitz invariant section, with $`X=C`$ or
$`(C,64\log W)`$, using the entire A writer in the section equation. These
five constructions preserve their distinct timing and authority.

The source has twelve vertices and thirteen edges, with all nine ports of
$`v`$ occupied. One fresh ordinary source beat in the current role supplies
the actual parent and event trigger. The independent reset source is not
advanced. The expansion replaces $`v`$ by a zero-resource core and three
satellites, preserves exterior resources and gives the satellites exact
shares of $`C_v`$: $`(1/64,31/32,1/64)`$ for the first four C realizations,
$`(1/128,63/64,1/128)`$ for their A counterparts, and
$`(5/2048,1021/1024,1/2048)`$ for RG2b. The resulting graph has fifteen vertices,
sixteen edges and charge 21. Both chiral port charts are checked.

Old A edge conductances follow literal edge lineage; three new internal
edges start at one. Persistent source histories are archived and the whole
target carrier is explicitly reset to zero. RG2b reconstructs its target
section. These transfers and the exact resource prestates are part of the
construction, not unspecified event choices.

### 15.5 Why a shorter certificate suffices

The first eight realizations use rational anisotropic parallelotopes, with
a full signed carrier ball when applicable. If $`K=x_0+S[-1,1]^d`$ and $`US=I`$,
let $`d_0=\|U(T_hx_0-x_0)\|_\infty`$ and
$`q=\sup_K\|U(DT_h)S\|_\infty`$. Then $`d_0+q<1`$ proves a strict self-map,
and integration along segments proves pairwise contraction. Product norms
bound every derivative block, including both history cross-couplings. For
CI the root derivative is included by implicit differentiation. All seed,
edge-order and barrier predicates hold over the entire domain.

Anisotropic support bounds retain correlated directions that enclosing balls
lose. The edge contrast radius is $`\sum_k|S_{ik}-S_{jk}|`$, not the sum of
independent endpoint radii. C_OS likewise subtracts the exact predictor and
corrector resolvent equations before bounding their difference. This improves
its split enclosure while preserving the original admission tolerance.
These are stronger certificates of the same dynamics, not changes to its
equations or physical rate of evolution.

The RG2b domains instead follow an exact rational degree-40 curve:

```math
K=\{p(s)+v:0\le s\le1,\ \mathbf1^Tv_C=0,\ \|v\|\le R\},
\qquad R=1/4096.
```

They contain all fourteen C directions or all thirty C/W directions. With
$`\rho=999/1000`$, a common pairwise contraction and a continuous functional
defect bound give

```math
\|T_h(p(s)+v)-p(\rho s)\|\le qR+\delta<R. \tag{SC-5}
```

Because $`\rho s\in[0,1]`$, this proves invariance directly. C uses exact
Chebyshev polynomial residuals; A uses interval Taylor residuals over an
exact Bernstein partition. Both include the physical section correction
through Lipschitz difference bounds, without assuming a section derivative.
Their strict image margins exceed $`6.21038\cdot10^{-7}`$ and
$`2.6939\cdot10^{-7}`$ respectively. The domain checker needs no future
executed states. This eliminates the earlier long supporting-tail dependency.

### 15.6 Accepted witnesses

| Realization | Physical dimension | Current entry → completion | Reset entry → window end | Beat duration | Current target time |
| --- | ---: | ---: | ---: | ---: | ---: |
| C_OS | 14 | **374 → 376** | 375 → 377 | 32 | 12032 |
| C_CI | 14 | **374 → 376** | 375 → 377 | 32 | 12032 |
| C_PC | 60 | **374 → 376** | 375 → 377 | 32 | 12032 |
| C_CI_PC | 60 | **374 → 376** | 375 → 377 | 32 | 12032 |
| A_OS | 30 | **375 → 377** | 372 → 374 | 32 | 12064 |
| A_CI | 30 | **375 → 377** | 372 → 374 | 32 | 12064 |
| A_PC | 76 | **375 → 377** | 372 → 374 | 32 | 12064 |
| A_CI_PC | 76 | **375 → 377** | 372 → 374 | 32 | 12064 |
| C_RG2b | 14 | **390 → 392** | 390 → 392 | 8 | 3136 |
| A_RG2b | 30 | **300 → 302** | 300 → 302 | 16 | 4832 |

Each window contains two positive beats. Target time excludes the source
beat. Every row has zero required supporting physical steps after its window.
Charge leaves fourteen resource directions; A adds sixteen conductance
directions, and PC adds 46 signed symmetric-star carrier directions.

All ten domains have exactly the qualified roster
$`\mathcal B_p=\{p,r\}`$ and $`\mathcal B_{s_2}=\{s_2,n_2,n_8\}`$ in both
charts. Both lie in the original parent's footprint, so the current event
earns one child. Reset and replay earn zero live gain, and sharing one
physical evolution between equivalent port charts does not create two births.

These are sufficient completion witnesses. The duration-32 results of the
first eight rows and the duration-8/16 RG2b results concern different discrete
maps; the allocations and source histories also differ. The table cannot
establish a matched speed ranking. Uniform duration 32 remains uncertified
for the selected RG2b constructions, without an impossibility claim.

### 15.7 Evidence and claim boundary

Outward FLINT/Arb calculations authenticate the exact rational domains,
continuous inequalities and physical approach. Floating solvers propose
centers, roots and curves; their proposals become evidence only after full
interval or exact-rational checking. Cached graph algebra, correlated
enclosures and certified section reuse improve cost without changing the
represented equations. Appendix H gives precision and recurrence details.

The shorter witnesses are the primary presentation. Initial longer proofs
remain historical records for particular derivations, failures and provenance.
A_OS still authenticates its original full archives at the adopted shorter
endpoints; it is not described as a newly executed short campaign. No later
physical tail is mathematically required by any selected certificate.

This closes the bounded scientific gap between expansion and stable local
child organization. It does not establish universal attraction, independent
child dynamics, a global topology-selection law, matched physical comparison,
native hierarchy execution or release-wide conformance. In particular native
numerics must preserve the charge space and fit inside the image margins,
while lifecycle execution must invalidate stale candidates and publish each
event's gain atomically at most once. These obligations remain distinct from
the conditional mathematical result.

---

## 16. Claims Established by the Substrate Definition

Sections 16.1–16.7 retain the historical D10/D11 design claim topology and its
original subjects. Their no-stability ceilings concern that architecture and
baseline evidence alone. Section 16.8 separately records the admitted quartic
spark constructions of §15; it does not rewrite the earlier claim census.

The GRC-v4 paper inherits the accepted D10 claim topology rather than replacing it with prose confidence. The topology contains normative common contracts, optional admitted profiles, conditional stronger claims, open research questions, and negative boundaries. The [accepted provenance audit](https://github.com/urosj/graph-reflexive-coherence/blob/89055aec9357b3263c60047f0bf2fa54c7255039/implementation/investigations/grc9v4-constitutive-design/decisions/D10_2FullSubstrateProvenanceAndPromotionAudit.md) adds the bounded substrate factorization. D11 then adds one optional-profile normative claim and one GRC9V4-specialization normative claim without rewriting or reclassifying any D10 node. Neither step converts remaining conditional and open claims into a mandatory successor schedule.

The governing rule remains:

> Debt is not a checklist item; it is a stressed edge in an evolving claim topology.

The paper may state the positive bounded claims below. It must state the conditional, open, and negative boundaries wherever ordinary exposition could otherwise imply the stronger result.

### 16.1 Normative architecture claims

The following common claims are accepted for the current initial population; §16.1.10 records the additional D11-G9 specialization claim separately.

#### 16.1.1 Profile-explicit common architecture — `D10-CL-N-001`

GRC-v4 has one common resource, state-authority, current/geometry, lifecycle, and invariant interface. Constitutive current and geometry laws are supplied by the selected complete profile rather than flattened into one universal A/C equation.

The lineage-specific architecture states this first, and the accepted provenance audit independently promotes the graph-generic content for the current population.

#### 16.1.2 Resource and nonresource authority — `D10-CL-N-002`

$`C`$ is the only resource coordinate. Every enabled profile declares any authoritative nonresource state. Candidate/realization surfaces such as $`T_C`$, $`h`$, $`J`$, selectors, solver roots, and analysis operators remain derived or transient unless the complete profile explicitly assigns authority.

#### 16.1.3 Complete-step transaction — `D10-CL-N-003`

Every profile has one declared complete step with one authoritative current, one continuity write, post-continuity refresh, atomic failure, and no hidden same-beat authority.

#### 16.1.4 Charge and tangent — `D10-CL-N-004`

The complete-step charge budget and tangent come from the actual resource path. Typed external and event terms are receipted. The structural $`C`$-sector projector and complete-tangent retraction preserve the accepted metric boundary.

#### 16.1.5 Lifecycle identity and typed crossings — `D10-CL-N-005`

Lifecycle identity contains current state, reset baseline, and $`Q_{\mathrm{target}}`$. Typed migration and event receipts bind ordered source and target complete-profile identities and transform the whole lifecycle tuple before atomic commit.

#### 16.1.6 Corrected structural/Hodge typing — `D10-CL-N-006`

$`K_4`$ and graph-Hodge objects use the corrected one-form typing, reference pairing, covariance, and typed event-transport contract. $`H_{1,\mathrm{form}}`$, $`G_J`$, $`M_4`$, $`h_4`$, and $`K_4`$ assembly retain distinct authority.

#### 16.1.7 Scoped GRC9V3 reductions — `D10-CL-N-007`

Every current complete profile has separately scoped disabled transition, state, observable, and lifecycle reduction surfaces to GRC9V3 inside the GRC9V4 specialization. D11-G9 clarifies that exact event compatibility applies only where unchanged legacy authority defines a unique target; an undefined saturated legacy expansion fails closed rather than borrowing the enabled V4 rule.

#### 16.1.8 Complete-profile numeric and semantic identity — `D10-CL-N-008`

Parameters, units, gauge, normalization, domain, solver, and composition choices are declared profile identity. They are not hidden universal constants or mutable implementation details.

#### 16.1.9 One candidate and one realization — `D10-CL-N-009`

Every executable instance binds exactly one admitted constitutive family and exactly one admitted realization as one unambiguous complete profile identity.

#### 16.1.10 GRC9V4 chiral same-port expansion — `D11-G9-CL-N-001`

The enabled GRC9V4 saturated expansion uses explicit module chirality and, exactly when the extra-node remainder is nonzero, an explicit growth phase. It reserves all nine old boundary endpoints, constructs the accepted collision-free same-port axis-balanced tree, applies the exact resource and history policies, rebuilds target surfaces, and commits only after one complete target readmission. This is GRC9V4 specialization authority, not graph-generic GRC-v4 mathematics or a repair of GRC9/GRC9V3.

The claim is design-level and bounded. It does not establish runtime conformance, a completed child basin, stability, endpoint effect, physical chirality selection, or uniqueness among all possible GRC9 expansions.

### 16.2 Optional admitted profile claims

“Optional” means admitted without implying preference, universality, or mandatory implementation support.

| Claim | Accepted bounded content | Explicit ceiling |
|---|---|---|
| `D10-CL-O-001` | Candidate A is an admitted normalized, nondimensional, revision-specific temporalized-mobility and Read-Back family | not inherited core, unique, physically dimensionalized, nonabsorbable, or runtime demonstrated |
| `D10-CL-O-002` | Candidate C is an admitted revision-specific derived-$`C`$-sector Hodge-response family | no independent $`T_C`$ state, universal nonabsorbability, or demonstrated retained branch |
| `D10-CL-O-003` | CI admits A under its bounded self-map/contraction contract and C under stratum-local uniqueness with exactly one self-consistent regular root | no global root, formed branch, spectrum, or stability |
| `D10-CL-O-004` | OS is an admitted one-pass predictor–geometry–corrector realization with explicit split residual | no equivalence to CI, second pass, or convergence theorem |
| `D10-CL-O-005` | RG2b is an admitted bounded reconstructed-geometry realization relative to a frozen equivariant extension | no universal reconstruction, classical derivative, or spectrum |
| `D10-CL-O-006` | PC is the admitted scalar-ZOH, one-$`\tau_{\mathrm{PC}}`$, independently authoritative persistent-$`K_4`$ history realization | not Candidate B, not a universal memory law, no endpoint hysteresis claim |
| `D10-CL-O-007` | CI+PC is the admitted unit-immediate plus unit-retained composition, with the accepted A/C local root contracts and steady source gain two | not unique, amplitude-neutral, preferred, or a general closure over all realization pairs |
| `D11-C-CL-O-001` | `C-HM-STIFFNESS-BASELINE-v1` supplies positive profile/reference mobility, retained-Hodge stiffness potential, and the exact $`J_{0,C}`$ baseline to all five admitted C realizations | revision-specific design closure only; not implementation, runtime formation, numeric envelope, nonabsorbability, stability, preference, or uniqueness |
| `P9-7.2a-CL-O-INIT-001` | `grcv4-a-target-reference-pass-v1` selects one target-only reference-current producer followed by the unchanged full $`G_W`$ and final realization readmission | optional bounded design, not inherited D10 producer authority, implicit neutrality, unconditional admission, implemented C→A, aggregate 7.2a, formation, G2/G3 or exact GRC9V3 binding |

An implementation may support any nonempty subset of the optional profiles.
The initializer claim adds a construction policy, not an eleventh candidate/
realization family. Conformance is limited to complete identities actually
implemented and verified; accepting the producer design alone does not add support.

### 16.3 Conditional claims

Conditional claims name stronger propositions and the evidence or successor contract required to activate them. They are not defects in the accepted design and not an automatic linear work plan.

| Claim | Stronger proposition | Required activation | Current paper treatment |
|---|---|---|---|
| `D10-CL-C-001` | classical structural Hessian and $`\alpha`$ classification | declared $`C^2`$ subchart, formed branch, coefficients, normalization, complete operator | §13 defines the formula/domain and states no numeric $`\alpha`$ |
| `D10-CL-C-002` | lossless history-preserving topology continuation | sufficient typed event lineage and target-profile readmission | §12 permits typed transport or explicit loss; no generic lossless claim |
| `D10-CL-C-003` | passage through a current singularity | separately admitted named singular successor profile | current A/C profiles fail closed; Candidate B reopening does not supply it |
| `D10-CL-C-004` | nonzero committed endpoint effect | complete-chain witness | equation-level consumption, root nonannihilation, and distinct history remain insufficient |
| `D10-CL-C-005` | temporal/structural stability, continuation spectrum, or slow modes | formed branch, numeric operators, and declared analysis metrics | §13 exposes interfaces and preserves the no-spectrum boundary |
| `D10-CL-C-006` | general SPD conditioning, executable covariance, and runtime solver guarantees | implementation-level verification | structural type/covariance contracts are stated without claiming executable conformance |
| `D10-CL-C-007` | A or C physical nonabsorbability | declared baseline model class and exact or causal nonredundancy result | A/C remain admitted mechanisms without universal channel attribution |
| `D10-CL-C-008` | exclusive profile preference or numeric ranking | matched formed branch, charge/analysis metric, and runtime discrimination matrix | profiles remain unranked |
| `D10-CL-C-009` | classical RG2b derivative analysis | $`C^1`$ section or equivalent bunching regularization | RG2b remains bounded Lipschitz only |
| `D10-CL-C-010` | physical A dimensionalization or cross-candidate capacity/gain comparison | explicit units, gauge, normalization, and profile bridge | current A remains normalized/nondimensional; cross-profile magnitudes are not compared |
| `D10-CL-C-011` | graph-generic substrate promotion | equation-by-equation provenance audit and independent graph derivation | accepted D10.2 closes this bounded obligation for its historical population; D11-C and D11-G9 separately reopen and satisfy provenance for their append-only successor objects/contracts; the D10 node remains historically conditional |
| `D10-CL-C-012` | future-exhaustive profile taxonomy | a separate completeness theorem over future candidates, realizations, hybrids, and geometry profiles | the ten current profiles are only the complete initial admitted population |

The paper must not silently use a conditional claim’s desired conclusion as explanatory shorthand. For example, “slow mode” cannot be used as a synonym for persistent carrier, and “causally distinct” cannot be used as a synonym for physical nonabsorbability.

### 16.4 Open claims

The open claims name legitimate research directions whose resolution is not required merely to state the current substrate.

#### 16.4.1 Candidate B — `D10-CL-U-001`

Candidate B requires a source-backed $`U_B`$ formation, retention, release, capacity, Read-Back, and lifecycle writer before readmission. PC does not fill this slot.

#### 16.4.2 Runtime formation and endpoint behavior — `D10-CL-U-002`

The original D10 record left formed-branch reachability, native formation, post-input retention, release, replay and a nonzero endpoint effect open. The later GRC9V4 campaigns verify native spark completion and cold replay for their exact subjects. The broader formed-branch and committed endpoint questions retain their original scope.

#### 16.4.3 Physical attribution — `D10-CL-U-003`

Physical channel attribution and A/C nonabsorbability remain questions about a declared baseline model class and evidence design.

#### 16.4.4 Numeric structural, temporal, and comparative evidence — `D10-CL-U-004`

The original architecture-wide formed-branch, Hessian, spectrum, nonnormal-growth
and matched-profile program remains open. The ten local contraction certificates
in §15 instantiate a narrower exact-equation stability result, including their
full physical return, without claiming that broader analysis package.

#### 16.4.5 Alternative Hodge/DEC profiles — `D10-CL-U-005`

Alternative star-pair normalizations and richer DEC edge-volume profiles remain available only as named successors with renewed identity and provenance.

These claims become new investigation items only when the intended substrate account or a chosen successor proposition must cross them.

### 16.5 Negative claims and blocked relabels

Negative claims are current scientific boundaries. They remain active unless new evidence explicitly transforms them.

#### 16.5.1 No generic lossless event history — `D10-CL-X-001`

Generic lossless history preservation without sufficient typed event lineage is not canonically definable. Lawful loss, archive, reset, reconstruction, or rejection are not failures of the lifecycle contract.

#### 16.5.2 No unique or stability-based preference — `D10-CL-X-002`

The accepted design evidence does not support a unique candidate, realization, composition, or stability-based architecture preference.

#### 16.5.3 Constructibility is not stability — `D10-CL-X-003`

Bounded constructibility, regularity, lifecycle validity, and persistence do not establish temporal or structural stability.

#### 16.5.4 Candidate A is not inherited core — `D10-CL-X-004`

The present A completion is an explicit revision-specific constitutive profile, not inherited core by provenance. This does not prove that no future A-like law could ever be derived from core.

#### 16.5.5 PC is not Candidate B — `D10-CL-X-005`

The persistent-carrier realization does not supply or substitute for Candidate B’s missing source-backed writer.

#### 16.5.6 Candidate A is not the unique completion — `D10-CL-X-006`

Candidate A is not a unique constitutive completion because Candidate C also survives bounded admission.

The paper must preserve these boundaries in the conclusion and any abstract summary. They are not optional caveats.

### 16.6 Routed verification obligations

The accepted verification registry keeps implementation, runtime, numerical, analysis, and provenance obligations separate from design mathematics. The main obligations relevant to the paper boundary are:

| Obligation | Kind | What it gates |
|---|---|---|
| `D9-VERIFY-QUANTITATIVE-PARAMETER-ENVELOPES` | numeric conformance | instantiated OS/RG/CI/PC/CI+PC bounds, conditioning, release, and source constants |
| `D9-VERIFY-LIFECYCLE-RUNTIME-CONFORMANCE` | runtime conformance | snapshot, reset, duplicate, replay, failure atomicity, and whole-lifecycle behavior |
| `D9-VERIFY-MIGRATION-AND-EVENT-CONFORMANCE` | runtime conformance | profile/topology migrations of current, reset, charge, and history with receipts |
| `D9-VERIFY-CHARGE-AND-EVENT-RECEIPTS` | runtime conformance | general charge, positivity, target updates, sources, impulses, and event receipts |
| `D10-VERIFY-COMPLETE-CHAIN-WITNESSES` | runtime and numeric evidence | A/C CI/OS/PC/CI+PC nonannihilation and committed endpoint witnesses |
| `D10-VERIFY-FORMED-BRANCH-STRUCTURAL-TEMPORAL` | numeric evidence | formed branches, Hessians, complete-step Jacobians, $`\alpha`$, $`\mu`$, $`\gamma`$, nonnormal growth, and stability |
| `D10-VERIFY-A-ANALYSIS-METRIC` | analysis conformance | dimensionally consistent A complete-state metric before absolute nonnormality or cross-architecture comparison |
| `D10-VERIFY-EXECUTABLE-COVARIANCE-HODGE` | implementation conformance | general SPD flat/sharp, inverse solver, graph relabeling, orientation, boundary, and adapter covariance |
| `D10-VERIFY-MATCHED-PROFILE-DISCRIMINATION` | numeric evidence | preregistered matched comparisons before preference or ranking |
| `D10-VERIFY-RUNTIME-FORMATION-RETENTION-RELEASE` | runtime evidence | reachable formation, retention, release, replay, and failure atomicity |
| `D10-PRECLOSE-SUBSTRATE-PROVENANCE-AUDIT` | preclosure scientific provenance | completed by accepted D10.2 for its historical population and reopened/satisfied by the D11 provenance supplements for their append-only populations |
| `D11-C-VERIFY-IMPLEMENTATION-COVARIANCE-AND-SOLVER-CONFORMANCE` | implementation conformance | executable Candidate C baseline covariance, conditioning, and solver behavior |
| `D11-C-VERIFY-REFERENCE-FIELD-SERIALIZATION-AND-EVENT-READMISSION` | runtime/lifecycle conformance | exact $`W_{C,\mathrm{tr}}`$ snapshot, transport, target-map validation, and atomic event readmission |
| `D11-C-VERIFY-PAPER-AND-SPECIFICATION-PROPAGATION` | editorial/specification conformance | accepted D11-C authority appears in the derived paper before affected V4 specification extraction |
| `D11-G9-VERIFY-PORT-PLAN-ID-PHASE-AND-REPLAY-CONFORMANCE` | implementation conformance | exact chirality/phase plan, stable identities, determinism, and replay |
| `D11-G9-VERIFY-RESOURCE-HISTORY-TARGET-READMISSION-AND-ATOMICITY` | runtime/lifecycle conformance | resource, Candidate A/C, persistent carrier, target reconstruction, receipt, and atomic commit behavior |
| `D11-G9-VERIFY-DISABLED-LEGACY-DEFINED-DOMAIN-FAIL-CLOSED` | compatibility conformance | legacy-defined-domain detection and mutation-free `legacy_expansion_target_undefined` disposition |
| `D11-G9-VERIFY-PAPER-THEN-SPECIFICATION-PROPAGATION` | editorial/specification conformance | accepted D11-G9 authority appears in the derived paper before affected V4 specification extraction |

The preclosure substrate-provenance obligation was completed for the D10/D11
80-object/183-contract population by D10.2 plus the two D11 provenance supplements.
Those source records left ten inherited and seven D11 forward obligations pending;
their historical dispositions remain attached to those source records. Section
12.6.4 and Appendix G.5 identify the subsequent implementation evidence for the
initializer. The dated implementation disposition records the support verified
for the specialization.

The two additive D11 debts now have bounded successor dispositions:

| Debt | Disposition | What remains open |
|---|---|---|
| `D11-C-DEBT-BASELINE-TRANSPORT-AUTHORITY` | resolved boundedly by `D11-C-CL-O-001` and `C-HM-STIFFNESS-BASELINE-v1` | the three D11-C forward verification obligations |
| `D11-G9-DEBT-CANONICAL-PORT-ALLOCATION` | resolved boundedly by `D11-G9-CL-N-001` and `grc9v4_axis_preserving_chiral_same_port_expansion_v1` | the four D11-G9 forward verification obligations |

The 29 inherited D10 debt transformations retain their accepted dispositions.

### 16.7 Positive bounded substrate statement

Taken together, the accepted investigation permits the paper to state:

> GRC-v4 is a graph-generic, profile-explicit Reflexive Coherence substrate for the current initial A/C by CI/OS/RG2b/PC/CI+PC population. It preserves one scalar resource ledger and one authoritative current, separates retention, Read-Back, write-back, structural geometry, and transport mobility, provides typed profile-local state and realization contracts, and closes complete-step and lifecycle semantics at design level. Candidate C has the accepted `C-HM-STIFFNESS-BASELINE-v1` direct transport closure. GRC9V4 is its substantive nine-port specialization, with the enabled `grc9v4_axis_preserving_chiral_same_port_expansion_v1` event; each current GRC9V4 profile has independently scoped disabled transition, state, observable, and lifecycle reduction to GRC9V3 on the domain where unchanged legacy authority defines a unique target.

This statement is bounded by all conditional, open, and negative claims above.

The historical substrate-definition evidence, by itself, does **not** establish:

- runtime implementation or conformance;
- a runtime-reached formed branch;
- native formation, retention, release, or replay evidence;
- nonzero committed endpoint effect or endpoint hysteresis;
- numerical structural or temporal operators;
- structural or temporal stability;
- continuation-spectrum identity or slow modes;
- universal physical nonabsorbability or channel attribution;
- physical dimensionalization of A;
- cross-profile capacity, magnitude, or gain comparability;
- candidate, realization, composition, or architecture preference;
- unique Hodge normalization;
- a physically privileged chirality or uniqueness of the selected GRC9V4 expansion;
- lossless generic topology-history continuation;
- singular-current continuation;
- future-exhaustive V4 taxonomy.

The accepted D10-plus-D11 claim topology is sufficient to state the design-level
substrate and its ceiling. Section 15 is a separately admitted bounded successor
for a concrete stronger proposition: stable local child organization after a
declared expansion. Its optional site law, domains and event identities remain
explicit. Further claims beyond those subjects require their own evidence and
reopening of the earliest affected contract.

### 16.8 Separately admitted constructive spark claims

The exact model and source construction in Appendix H establish a nonempty
admitted domain for every A/C by OS/CI/PC/CI+PC/RG2b combination. The full-state
certificates establish local contraction, a strict self-map and uniform complete
child domains. Actual source/event lineage and positive target windows establish
one local child for the current event; reset and replay establish no new live
gain. The revised C_OS–A_OS endpoints replace their initial longer sufficient
witnesses under the accepted successor contracts.

These claims are conditional on their declared graphs, profiles, histories,
numeric enclosures and domains. They do not resolve the original registry's
arbitrary-profile stability, continuation-spectrum, physical attribution or
matched-comparison obligations. P9-10.5 discharges the thirty bounded native
portions of the spark verification obligations, including four lifecycle
obligations whose broader hierarchy components remain deferred. The original
D10/D11 counts and historical dispositions are preserved in Appendix G. See
the [bounded implementation disposition](https://github.com/urosj/graph-reflexive-coherence/blob/89055aec9357b3263c60047f0bf2fa54c7255039/implementation/phase-9-grcv4/tranche-10/P9-10.6-ReleaseDisposition.md).


---
## 17. Conclusion

GRC-v4 preserves the graph Reflexive Coherence lineage in which a finite oriented graph carries an authoritative scalar resource, graph-local structure conditions transport, an oriented current updates the resource through continuity, and identity and topology remain part of the substrate rather than external bookkeeping. The V4 revision does not replace that backbone. It makes explicit the causal and type structure required when graph dynamics retain consequences of earlier activity and allow those consequences to participate in later activity.

The central result is the separation and design-level closure of five roles that cannot safely be treated as one historical effect:

```text
retention
    -> Read-Back
    -> authoritative total current
    -> resource and structural consequence
    -> write-back into later retained structure.
```

Retention is attached to declared state or a declared resource-mediated recurrence. Read-Back is a typed present-current-conditioned map. One solved physical current is authoritative for the single resource write. Structural geometry is generated through a separately typed $`K_4\to(H_0,H_{1,\mathrm{form}},G_J)\to h_4`$ crossing and consumed only through an admitted realization. Write-back is candidate- and realization-specific, stage-ordered, and part of an atomic complete step. Snapshot, reset, profile migration, topology change, charge-target transformation, history transport or loss, and target readmission extend that closure across the full lifecycle.

This closure is profile-explicit. The common substrate does not pretend that every lawful constitutive family must retain the same object or that every generated geometry must be consumed at the same time. Candidate A and Candidate C therefore remain distinct admitted families. A gives positive edge mobility $`W_A`$ independent nonresource authority and one retained writer. C keeps $`C`$ as its only candidate authority, while its complete profile binds the positive reference field $`W_{C,\mathrm{tr}}`$ through separate Hodge and mobility constructors. C rederives its selected sector and Hodge response from the committed resource state, forms the retained-stiffness potential $`\Phi_{0,C}`$, and supplies the exact direct baseline $`J_{0,C}=-M_{4,C}d_0\Phi_{0,C}`$ before explicit Read-Back closure. Neither candidate is promoted to inherited core, declared unique, or preferred by the accepted evidence.

The realization axis remains equally plural. CI closes current and geometry simultaneously on a bounded regular branch. OS freezes one predictor–geometry–corrector pass and retains its geometry fixed-point residual. RG2b reconstructs geometry through one deterministic bounded Lipschitz invariant section relative to its frozen completion. PC introduces one authoritative scalar-ZOH $`K_4`$ carrier. CI+PC combines the immediate and retained structural paths under its declared unit-plus-unit composition. These are five different temporal and history contracts, not numerical variants of one hidden universal update. Their current product with A and C gives ten complete profiles, complete for the present initial population but not exhaustive over all future GRC-v4 possibilities.

The investigation also closes the substrate ownership question for that population. The accepted relation is

```math
\boxed{
\mathrm{GRCV4}
\xrightarrow{\text{nine-port specialization}}
\mathrm{GRC9V4}
\xrightarrow{\text{disabled V4 profile}}
\mathrm{GRC9V3}
}.
```

Graph-generic resource, transport, differential, candidate, geometry, realization, complete-step, lifecycle, and profile-governance contracts belong to GRC-v4. GRC9V4 remains a substantive specialization through its ordered ports, fixed chart, row-basis differential backend, capacity and mechanical refinement rules, spark completion, child-basin stabilization, coarse-graining, and exact GRC9V3 target bindings. Its enabled saturated expansion reserves inherited boundary endpoints and uses explicit chirality and conditional phase to build a collision-free same-port axis-balanced tree before whole-lifecycle target readmission. The disabled target is not summarized by transition equivalence alone: transition, authoritative state, observables, and lifecycle are separately scoped for each current profile, and exact event compatibility stops where unchanged legacy authority does not define a unique target.

The constructive application gives this architecture a bounded dynamical
consequence. On the declared GRC9V4 events, all ten quartic realizations develop
two qualified spatial descendants inside the original parent's lineage footprint.
Full-state contraction and strict invariance preserve those children indefinitely
after certified entry. Rational anisotropy brings the first eight current windows
to 376–377 beats at duration 32; continuous curved domains give 392 and 302 beats
at durations 8 and 16 for the RG2b cases, without later supporting trajectories.
This establishes one sufficient form of spark completion while retaining the
distinct conductance, carrier and reconstruction obligations of each realization.

The exact-equation witnesses establish local stability. Separately, bounded native campaigns demonstrate event capture, admission to the certified domain, a two-positive-beat window, local gain and cold replay on the selected source and target declarations. Full runtime conformance, general native formation, post-input retention and release, and committed endpoint hysteresis remain open. The paper does not instantiate the broader structural-Hessian, complete-step-spectrum,
nonnormal-growth or continuation-spectrum program, or generalize the local spark
stability certificates to arbitrary states and profiles. It does not prove that the A and C read channels are physically nonabsorbable from every declared baseline class, provide physical dimensionalization for matched cross-profile comparison, identify a preferred candidate or realization, establish a unique Hodge normalization, select a physically privileged chirality, prove uniqueness of the D11-G9 expansion, or supply generic lossless history transport through arbitrary topology change. Constructibility, regularity, persistence, and lifecycle completeness are not relabeled as those stronger results.

These limits do not prescribe a sequence of automatic extensions. The current substrate remains the accepted bounded object until a concrete scientific proposition requires more. A materially distinct constitutive law, realization, composition, geometry map, mobility relation, event-history map, solver domain, or lifecycle semantics must receive a new complete-profile identity, renewed provenance, and reopening of the earliest affected authority, staging, state, geometry, accounting, or lifecycle contract. An unexecuted evidence obligation remains attached to the claim it gates; it does not become missing constitutive mathematics merely because the substrate account has reached its conclusion.

GRC-v4 can therefore be stated without collapsing plurality into ambiguity. It provides one graph-generic resource and lifecycle discipline, one explicit authority structure, and one controlled grammar through which different retained and temporal organizations can be admitted. Within that grammar, the current A/C and CI/OS/RG2b/PC/CI+PC population forms a coherent, typed, and provenance-bounded substrate family, while GRC9V4 preserves the substantive mechanical specialization from which the investigation began.

---

[Continue to Appendix A. Nine-port specialization](appendix-a-nine-port-specialization.md).
