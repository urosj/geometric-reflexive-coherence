[GRC-v4 · Contents](../2026-11-GRC-V4.md#contents)

## 4. Resource Dynamics, Inherited Baseline Transport, Charge, and Structural Tangent

### 4.1 Inherited scalar-mobility potential-flow channel

The graph-generic V4 common layer preserves the inherited scalar-mobility potential-flow construction. This construction was present in both GRC-v3 and GRC9V3, but its equations contain no ordered-port premise. D10.2 therefore promotes the equations while leaving GRC9 storage and row/column mechanics in the specialization.

#### 4.1.1 Positive scalar edge mobility

Let $`W`$ be a positive scalar field on live graph edges:

```math
W_e>0
\qquad
\text{for every live }e\in E.
```

This is the parent object `BASE-SCALAR-MOBILITY`. It is the scalar mobility input of the inherited baseline transport channel. Its exact authority and source are fixed by the selected complete profile and stage. In one profile it may coincide with authoritative retained mobility; in another it may be a reference or derived transport surface. The common statement does not silently make one $`W`$ field universal state for every profile.

Scalar positivity also does not make $`W`$ a full tensorial or channel-anisotropic mobility. A profile that introduces richer transport must declare that additional structure and its authority explicitly.

#### 4.1.2 Graph potential

The accepted graph potential is

```math
\Phi_i
=
\kappa\sum_j W_{ij}(C_i-C_j)
-
V'(C_i).
```

This is `BASE-POTENTIAL`. The sum is over the graph neighbors represented by the live scalar edge field. The equation depends on the finite graph, scalar mobility, and declared site potential. It does not depend on a nine-port chart.

#### 4.1.3 Oriented potential flow

For the selected coordinate orientation of an edge $`e`$, the inherited flow equation is

```math
J_e
=
-\eta W_e(B^\top\Phi)_e,
```

with the opposite orientation carrying $`-J_e`$. This is `BASE-POTENTIAL-FLOW`.

When a complete profile consumes this output as its immediate pre-Read-Back current, later candidate sections use the accepted stage notation $`J_0`$. The stage name does not create a second equation: it identifies the baseline output inside the profile’s larger current closure.

The potential-flow equation alone does not establish retained current, Read-Back, generated-geometry feedback, or final current authority. Those enter only through the selected candidate and realization. In particular,

```math
J_{\mathrm{potential\ flow}}
\not\equiv
J_C
```

as a universal V4 identity. Equality holds only in a profile/stage whose accepted closure makes it so.

#### 4.1.4 Provenance and blocked overreads

The three promoted baseline objects have the following exact boundaries:

| Parent object | Promoted content | Blocked overread |
|---|---|---|
| `BASE-SCALAR-MOBILITY` | positive scalar edge mobility | scalar mobility is not full tensor anisotropy |
| `BASE-POTENTIAL` | graph potential equation | the shared equation does not promote port storage |
| `BASE-POTENTIAL-FLOW` | antisymmetric oriented flow equation | potential flow does not imply retained current |

### 4.2 Authoritative current and continuity

Every complete profile produces exactly one authoritative current $`J_C`$ for the ordinary resource transition. The profile may obtain it through a direct algebraic closure, a coupled current/geometry root, an operator-split corrector, reconstructed geometry, a persistent carrier, or a hybrid realization. Whatever the internal construction, only the accepted final $`J_C`$ enters the resource write.

The common continuity equation is

```math
C_{\mathrm{next}}
=
C
-
\Delta t\,B J_C
+
B_{\mathrm{ext}}
+
S_{\mathrm{ext}}.
```

Here $`BJ_C`$ is the signed graph divergence under the declared orientation. The external terms are admitted only when typed by the active profile/event contract. The current initial population uses closed-internal ordinary beats,

```math
B_{\mathrm{ext}}=0,
\qquad
S_{\mathrm{ext}}=0,
```

but D10.2 preserves the general typed form rather than hard-coding the closed-internal specialization as the only future GRC-v4 possibility.

Continuity executes exactly once. After it has produced final $`C`$:

- resource and charge conditions are checked;
- every writer that consumes final $`C`$ receives freshly reconstructed post-continuity surfaces;
- Candidate A may update $`W_A`$;
- PC or CI+PC may update its carrier;
- Candidate C rederives its selected sector and Hodge response;
- the transaction commits all authoritative coordinates together or commits nothing.

No later candidate or carrier writer may alter $`C`$ again. A read-current contribution affects resource only through its participation in the one authoritative $`J_C`$; it is not an additional resource transfer.

### 4.3 General charge and the current unit-measure profile

For a declared charge covector $`\varpi`$, define

```math
Q_\varpi(C)
=
\varpi^\top C.
```

This is `CORE-GENERAL-CHARGE`. Because $`C`$ is the only resource coordinate, nonresource state does not contribute an independent term to $`Q_\varpi`$.

The current initial profiles use the unit-measure reference

```math
\varpi=\mathbf 1,
```

so that

```math
Q(C)
=
\sum_i C_i.
```

This is `CORE-UNIT-MEASURE`. It is the current bounded population’s reference profile, not a theorem that every lawful GRC-v4 graph, topology event, or future quadrature convention must use unit weights.

For a closed-internal ordinary beat on a fixed graph, signed-incidence cancellation of antisymmetric internal edge contributions gives

```math
\sum_i (BJ_C)_i=0,
```

and therefore the current unit-measure profile preserves $`Q`$ under the one continuity write. This statement is the accepted current-population specialization. The general charge contract instead requires the declared transport/event map to preserve or explicitly receipt the selected $`\varpi`$-charge.

### 4.4 Complete-state charge tangent

Let the complete profile state be decomposed only for tangent bookkeeping as

```math
X=(C,X_{\mathrm{nr}}),
```

where $`X_{\mathrm{nr}}`$ denotes whatever authoritative nonresource state the selected profile actually possesses. A variation is

```math
\delta X=(\delta C,\delta X_{\mathrm{nr}}).
```

Because charge depends only on the authoritative resource coordinate,

```math
DQ_\varpi[\delta X]
=
\varpi^\top\delta C.
```

The complete-state charge tangent is

```math
V_{Q,\varpi}
=
\ker DQ_\varpi
=
\left\{
\delta X:
\varpi^\top\delta C=0
\right\}.
```

This is `CORE-CHARGE-TANGENT`. Nonresource variations are unrestricted by the charge constraint itself. Candidate, realization, positivity, domain, or analysis-metric contracts may impose additional conditions, but those conditions are not part of $`DQ_\varpi`$.

The unit-measure profile specializes this to

```math
DQ[\delta X]
=
\mathbf 1^\top\delta C,
\qquad
V_Q
=
\left\{
\delta X:
\sum_i\delta C_i=0
\right\}.
```

### 4.5 Structural $`C`$-sector projector and complete-tangent retraction

Let $`H_0`$ be positive on the vertex sector. The accepted $`H_0`$-orthogonal projector of a resource variation onto the charge-preserving structural $`C`$ sector is

```math
\Pi_{Q,C,H_0}(\delta C)
=
\delta C
-
H_0^{-1}\varpi
\frac{\varpi^\top\delta C}
{\varpi^\top H_0^{-1}\varpi}.
```

This is the load-bearing equation of `CORE-STRUCTURAL-CHARGE-PROJECTOR`. It satisfies the resource-sector charge condition

```math
\varpi^\top
\Pi_{Q,C,H_0}(\delta C)
=0.
```

Its canonical extension to the complete tangent leaves nonresource variations unchanged:

```math
R_Q(\delta X)
=
\left(
\Pi_{Q,C,H_0}(\delta C),
\delta X_{\mathrm{nr}}
\right).
```

This extension is a retraction onto $`V_{Q,\varpi}`$. It is not yet a full-state orthogonal projector, because the accepted investigation has not frozen a product metric that assigns the relative weight and geometry of every profile’s nonresource coordinates. In particular, Candidate A’s complete-state analysis metric remains a routed analysis obligation.

Neither $`\Pi_{Q,C,H_0}`$ nor $`R_Q`$ is runtime state or resource authority. They are structural/analysis operations used under a declared tangent and metric contract.

### 4.6 Ordinary-step charge budget and stage order

The charge test is tied to the actual resource write. For an ordinary complete step,

```math
Q_\varpi(C_{\mathrm{next}})
=
Q_{\mathrm{target,next}}
```

is checked after the single authoritative continuity update and before final commit.

If a future admitted ordinary-step external exchange exists, its target update is staged explicitly:

```math
Q_{\mathrm{target,next}}
=
Q_{\mathrm{target,current}}
+
\Delta Q_{\mathrm{step}}.
```

For the current bounded population,

```math
\Delta Q_{\mathrm{step}}=0.
```

The post-continuity resource state must be finite, nonnegative, and on its serialized charge-target surface before any final-$`C`$ writer is allowed to consume it. In the current unit-measure profiles, the budget projection is required to be an identity/no-op. A nontrivial correction fails the beat; it may not repair $`C`$ after a candidate or carrier writer has already consumed another value.

A future profile may admit a nontrivial projection only by making the projection a declared, receipted part of the complete transition before all final-$`C`$ consumers and by including it in the complete derivative. That future possibility is not part of the present current-population step.

The notation $`Q_{\mathrm{target,next}}`$ is intentionally stage-specific. A bare $`Q_{\mathrm{target}}`$ must not conflate pre-update and post-update targets or double-count an event receipt.

### 4.7 Topology-event resource accounting

A topology event is a typed jump between source and target graph/profile spaces. It is not represented by weakening the ordinary continuity law or by treating array resizing as a physical map.

To avoid collision with Candidate C’s derived sector $`T_C`$, write the event resource transport as $`T_{C,\mathrm{evt}}`$. The accepted resource equation is

```math
C^+
=
T_{C,\mathrm{evt}}C^-
+
\Delta C_{\mathrm{event}}.
```

The conservative part obeys

```math
\varpi_+^\top T_{C,\mathrm{evt}}
=
\varpi_-^\top.
```

The event charge receipt is computed from the actual resource state map:

```math
\Delta Q_{\mathrm{event}}
=
\varpi_+^\top C^+
-
\varpi_-^\top C^-.
```

The target lifecycle charge is then

```math
Q_{\mathrm{target}}^+
=
Q_{\mathrm{target}}^-
+
\Delta Q_{\mathrm{event}}
=
\varpi_+^\top C^+.
```

For a positivity-preserving unit-measure event, the accepted specialization requires

```math
T_{C,\mathrm{evt}}\ge 0,
\qquad
\mathbf 1_+^\top T_{C,\mathrm{evt}}
=
\mathbf 1_-^\top.
```

Split weights, merge aggregation, node lineage, birth, death, and external exchange are event data. Birth, death, and exchange enter through $`\Delta C_{\mathrm{event}}`$ and the resulting explicit charge receipt.

The scalar $`\Delta Q_{\mathrm{event}}`$ cannot replace $`\Delta C_{\mathrm{event}}`$. The former records the charge consequence of the actual resource-coordinate map; it does not specify how resource is distributed across target vertices.

The event must later apply compatible typed maps to current state, reset baseline, and any admitted nonresource history, then perform target reconstruction/readmission and atomic commit. Those lifecycle details belong to the later event section; the equations here fix the resource and charge part that every such event must preserve.

### 4.8 Resource and transport claim ceiling

Sections 4.1–4.7 establish the accepted common mathematical body needed before the candidate-specific causal loop is introduced:

- positive scalar baseline edge mobility;
- graph potential and oriented potential flow;
- separation of baseline flow from authoritative total current;
- one continuity write to the sole resource coordinate;
- general charge and unit-measure reference profile;
- complete-state charge tangent;
- structural resource-sector projector and complete-tangent retraction;
- stage-correct ordinary charge validation;
- typed event resource transport, event increment, and charge receipt.

They do not establish:

- full tensor anisotropic baseline transport;
- that every profile’s scalar mobility is an independently retained state;
- that potential flow already includes Read-Back;
- a full-state orthogonal projector;
- executable general-SPD conditioning or covariance;
- runtime conformance of continuity, event, serializer, or failure atomicity;
- a formed branch, endpoint effect, or stability result.

---

## 5. The GRC-v4 Causal Loop

GRC-v4 makes the historical part of the graph dynamics explicit without turning every historical influence into a new resource or one universal memory variable. Following the causal distinction formalized in [Read-Back](../../core/2026-08-ReadBack.md), the common substrate contract identifies causal roles and stage boundaries. A complete profile then supplies the particular retained representation, Read-Back map, current closure, write law, and temporal realization.

The central distinction is:

```math
\text{retention}
\neq
\text{Read-Back}
\neq
\text{write-back}.
```

Retention says what remains causally available across beats. Read-Back says how that retained structure conditions present activity into an oriented current contribution. Write-back says how the consequences of the current beat change what will be available later. None of these terms is established merely by observing persistence, a slow coefficient, a diagnostic dependence, or an update performed outside the declared transition.

### 5.1 Role-level loop

At the architecture level, the accepted loop can be displayed as

```math
T_{M,k}
\longrightarrow
j_k
\longrightarrow
J_{C,k}
\longrightarrow
\text{declared state consequence}
\longrightarrow
T_{M,k+1}.
```

Here $`T_{M,k}`$ names the **retained causal role** at beat $`k`$. It is not a claim that all profiles serialize an independent coordinate with that name. The role is realized differently by the admitted families:

| Profile contribution | Retained causal role | Authority status |
|---|---|---|
| Candidate A | positive retained edge mobility $`W_{A,k}`$ and its relation to the current instantaneous reference | $`W_A`$ is authoritative nonresource state |
| Candidate C | the selected $`C`$-sector and its induced Hodge response | only $`C`$ is authoritative; sector and Hodge surfaces are derived |
| PC and CI+PC | persistent structural carrier $`Z_{4,a,k}`$ in addition to the selected candidate state | $`Z_{4,a}`$ is realization-specific authoritative history |
| CI, OS, and RG2b without PC | no independent persistent $`K_4`$ carrier merely by realization name | geometry is solved, staged, or reconstructed according to the realization contract |

The direct current path and explicit Read-Back path must also remain distinct. Let $`J_{0,a,k}`$ denote the candidate/profile-specific baseline current evaluated with the explicit Read-Back gate disabled but with all direct retained-conditioned mobility or geometry effects preserved. Let $`j_{a,k}`$ denote the explicit Read-Back contribution. The common composition interface is

```math
J_{C,a,k}
=
J_{0,a,k}
+
\zeta_a j_{a,k}.
```

This is a role equation, not a universal solved formula. Candidate A and Candidate C provide different Read-Back operators, different regular domains, and different current closures. CI and CI+PC may place the current inside a joint root; OS uses its frozen predictor–geometry–corrector sequence; RG2b reconstructs geometry; PC consumes persistent structural history. Section 10 supplies those realization-specific equations.

The decomposition has a fixed gauge. $`J_0`$ is defined independently of the explicit binary read gate $`\chi_a`$ and the physical coupling $`\zeta_a`$. Terms may not be moved between $`J_0`$ and $`j`$ after an outcome is observed. Otherwise “Read-Back on/off” would change the baseline class rather than isolate the explicit read channel.

Once solved, one $`J_C`$ is authoritative for continuity and every declared downstream consequence of that beat. A diagnostic read current, an intermediate trial current, a structural one-form, or a prior solver iterate cannot become a second resource current.

### 5.2 Retention

Retention is defined through the complete causal state and its lawful transition, not by elapsed time alone. The accepted D2 terminology distinguishes:

- a **forming or write driver**, meaning a declared source current, input, or downstream state consequence admitted by the candidate writer;
- a **formed representation**, meaning a candidate representation that has left its neutral or instantaneously reconstructed baseline through a qualifying attributable write;
- **post-input retention**, meaning that formed content remains causally available after the forming or write driver is absent;
- **release**, meaning a declared return to neutral or declared removal of retained content with accounting and lifecycle provenance;
- **reconfiguration**, meaning a lawful change of retained content or address without automatically claiming new formation;
- **write**, meaning the declared transition from the beat-$`k`$ representation and admitted inputs to the beat-$`(k+1)`$ representation.

This gives retention an operational boundary. Initialization can construct or load a starting state, but does not establish native formation. Continuing external drive is not post-input retention. Administrative reset is not native release. A relation to a moving instantaneous reference may approach neutrality because the reference moved even when the authoritative retained state did not; that movement alone is not release evidence.

The common permitted mechanism classes include passive persistence, bounded decay, activity-maintained persistence after the external forming driver is absent, regeneration from another declared retained coordinate, transfer between declared retained representations, and metastable persistence. Each is lawful only when its maintaining inputs and state are inside the complete declared causal state.

A slow rate alone is not retention evidence. In particular, the following cannot secretly maintain a retained state:

- a lingering boundary input;
- a parameter schedule not returned to baseline;
- a scheduler flag or producer queue;
- a stale current or geometry cache;
- a mutable registry;
- repeated undeclared driver events;
- undeclared RNG-driven injection.

Every candidate has exactly one authoritative write per beat or an explicit no-write disposition. The write must state its inputs, temporal side, bounds, release semantics, state owner, and serializer/lifecycle consequences. Hidden pre-step or post-step writers are forbidden.

Candidate A realizes this requirement through one positive $`W_A`$ writer. Candidate C does not write an independent sector; its future retained-conditioned response changes because authoritative continuity changes $`C`$ and the sector/Hodge package is rederived. PC and CI+PC add one declared $`Z_{4,a}`$ writer. These are different retention mechanisms and must not be redescribed as one generic cache.

### 5.3 Read-Back

Read-Back is the profile-declared map by which retained causal structure conditions present activity into an oriented current contribution. Its input and output live on the current graph’s oriented edge space, or on explicitly identified one-form spaces with lawful flat/sharp maps. Its output is a derived current-like contribution, not an independently conserved stream and not a second resource reservoir.

The common operator contract requires:

- a declared domain and codomain;
- the current stage at which the operator is evaluated;
- the retained and geometric conditioning inputs;
- any nonretained read context;
- a passive zero-current null;
- covariance under graph relabeling and coordinate reorientation;
- candidate-specific parity under physical current reversal;
- fail-closed behavior outside the admitted domain.

Present activity is load-bearing. At fixed retained package, geometry, and read context, zero trial current produces zero Read-Back output. This operator-level null is not the same as zero baseline current, a full-loop equilibrium, energetic passivity, or absence of retained structure.

D5 evaluates the operator on an unsolved trial current. D6, or a later admitted realization, may substitute the unknown total current and solve the resulting closure. During that solve, all noncurrent read context declared at the pre-read stage remains frozen unless the complete profile explicitly admits a different recurrence. Recomputing the read context from the unknown current inside the same solve would change the realization and therefore the complete profile identity.

The explicit read-off control sets only the binary read gate $`\chi_a`$ to zero. It must preserve:

- the candidate’s retained state or derived retained package;
- the current geometry and topology;
- the baseline $`J_0`$ evaluation;
- the writer unless a separate write-off control is also applied.

This is what allows the explicit $`j`$ channel to be distinguished from direct retained-conditioned mobility or geometry effects already present in $`J_0`$.

Read-Back is directional because its output is an oriented edge quantity. That does not mean every retained representation stores historical chirality. Candidate A’s current retained content is scalar edge magnitude or unoriented-axis information; present current supplies the output orientation. Candidate C’s current selected scalar sector likewise does not by itself store chirality. Physical current reversal and coordinate reorientation therefore remain separate operations:

- **physical reversal** negates present flux at fixed coordinate orientation and fixed retained package;
- **coordinate reorientation** changes the stored edge basis and covariantly transforms incidence, metric, current, and output without changing physical state;
- **reversed forming history** requires rerunning or lawfully transforming the history and may not assume that a scalar carrier retains sign.

### 5.4 Authoritative total current

For every admitted profile, one solved current $`J_C`$ is authoritative. It is the current that enters the single continuity write and any other consequence explicitly assigned to current authority. The common interface is

```math
J_C
=
J_0+
\zeta j,
```

but the solve is candidate- and realization-specific. The equation may reduce to an exact inverse on one regular profile, become a joint current/geometry root in CI, or be staged through predictor and corrector currents in OS. No common global uniqueness theorem is created by writing the same outer composition.

The current solve preserves three accounting rules.

First, $`j`$ is not an additional resource transfer. On a closed graph it enters the same internal current space and therefore the same incidence divergence as the rest of $`J_C`$. On an open graph, net transport must be represented by an explicit boundary ledger rather than attributed to an uncounted read stream.

Second, only the postsolve $`J_C`$ has current authority. A candidate writer may consume $`J_C`$ or a declared downstream consequence, but may not write directly from a diagnostic $`j`$ while bypassing the total-current closure. A structural source may consume the correctly lowered one-form associated with the read current, but that source is not the current used by continuity unless sharpened and admitted by the profile.

Third, branch and domain failure is fail-closed. Singular, multiple, nonfinite, or otherwise unadmitted roots do not authorize a fallback current, hidden regularization, or partial commit. A singular-current successor would be a new profile with its own derivation and failure semantics.

The separation among current surfaces is therefore:

| Surface | Role | Authority |
|---|---|---|
| $`J_0`$ | direct baseline current with explicit read gate off | derived profile surface |
| $`J_{\mathrm{trial}}`$ | input to the Read-Back operator before closure | transient solver surface |
| $`j`$ | explicit retained-conditioned read contribution | derived current-like surface |
| $`j_{\mathrm{struct}}^\flat`$ | lowered one-form used by structural $`K_4`$ construction | derived structural surface |
| $`J_C`$ | solved physical current for continuity and declared consequences | authoritative same-beat current |

### 5.5 Write-back

Write-back is the accepted profile-specific transition by which the present beat changes the causal structure available to a later beat. Its meaning depends on the authority class of the profile.

The common write-input contract distinguishes three temporal classes:

```text
pre-solve:
    retained state at k
    C_k
    declared incoming or preclosure current surfaces
    geometry, topology, lifecycle, and clock at k

post-solve:
    J_C,k only after the total-current closure has been solved

post-state-update:
    C_{k+1}
    another declared downstream consequence at k+1
```

A writer may use only the temporal classes explicitly admitted by its profile. If $`J_C`$ depends on the new candidate state at $`k+1`$, the transition contains an implicit cycle and must be represented by a realization that actually solves that cycle. A nominally explicit writer cannot read its own new output in the same beat.

The admitted write-back classes are distinct:

1. **Direct retained-state write.** Candidate A writes the authoritative positive edge state $`W_A^{k+1}`$ once, after evaluating its accepted post-continuity target from $`C_{k+1}`$, solved $`J_C`$, and refreshed differentials.
2. **Resource-mediated future rederivation.** Candidate C commits only $`C_{k+1}`$. Its selected sector, Hodge package, direct $`\Phi_{0,C}`$/$`J_{0,C}`$ baseline, resolvent, and later Read-Back are rederived from that authoritative state under the exact identity-bearing $`W_{C,\mathrm{tr}}`$ profile context. No independent $`T_C`$ or baseline write exists.
3. **Realization-history write.** PC and CI+PC update the independently authoritative structural carrier $`Z_{4,a,k+1}`$ according to their declared ZOH law.
4. **Lifecycle write.** Reset, migration, release, archive, or topology transport may transform or discard retained content only through the typed lifecycle contract and its receipts.

If several forming contributions arrive in one beat, they enter one declared write batch. Their composition must be a declared commutative bounded sum, a deterministically ordered composition with serialized order, a declared competition/normalization rule, or a deterministic priority rule. Undefined iteration order and external producer sequence memory are forbidden.

Formation, retention, reconfiguration, and release may be causal attributions of one writer rather than separate additive writers. In particular, release need not be the algebraic inverse of formation, but it must be native, bounded, attributable, and lifecycle-recorded. Administrative reset cannot be relabeled as release.

### 5.6 Passive and null surfaces

The investigation deliberately separated controls that are often conflated under “turn memory off.” The following table is part of the substrate content because each intervention preserves a different causal remainder.

| Surface or control | Operation | What remains active | What it does not establish |
|---|---|---|---|
| Initialization | construct or load a declared start state | ordinary profile dynamics | native formation |
| No forming or write input | remove only the external/activity forming driver | ordinary writer and runtime evolution | write-off or frozen state |
| Zero present current | set trial/current input to zero at fixed retained package | retained state and geometry | no retained content or full equilibrium |
| Read off | set only $`\chi_a=0`$ | direct $`J_0`$ path, retained state, writer | carrier neutralization or write-off |
| Gain off | set the physical coupling $`\zeta_a=0`$ | diagnostic read surface may remain | read operator absence |
| Write off | disable the constitutive retained/history write | current read may remain active | frozen complete dynamics |
| Frozen carrier | hold the lawful retained package fixed for a read probe | current and read enactment | a lawful independent runtime intervention for a derived Candidate C sector |
| Carrier neutral | replace the retained relation/package by its preregistered neutral reference | read gate and present current | read-off |
| Administrative reset | restore the declared reset baseline | post-reset profile dynamics | native release |
| Failed solve | reject the beat and commit nothing | prestate only | a passive valid transition |
| Disabled V4 profile | apply the exact profile-scoped transition, state, observable, and lifecycle reduction | GRC9V3 target behavior in the specialization | generic read-off, write-off, or proof of future profile equivalence |

For Candidate C, an independent runtime switch of $`T_C`$ at fixed $`C`$ is unlawful because $`T_C`$ is derived. A fixed-$`T_C`$ comparison may be used only as an explicitly labelled algebraic operator probe, or replaced by a reachable matched-$`C`$ comparison. The distinction between literal runtime interventions, on-manifold matched counterfactuals, and off-manifold algebraic probes must remain visible.

The passive zero-current null is operator-level only. It does not require $`J_0=0`$, does not claim energetic passivity, and does not say that retained structure has no direct effect through mobility or geometry.

### 5.7 Causal-loop claim ceiling

The accepted investigation establishes a closed **design-level causal architecture** for the current admitted profiles:

```text
declared retained role and authority
-> typed Read-Back contribution
-> candidate/realization-specific total-current closure
-> one authoritative continuity write
-> declared candidate and/or history writer
-> later retained role
```

This closure is Markovian on each complete declared state, stage-ordered, resource-accounted, and fail-closed. It is strong enough to define the substrate and its admissible profiles.

It does not establish:

- runtime-reached native formation;
- post-input persistence over a measured horizon;
- native release or replay in an implementation;
- a nonzero committed endpoint effect;
- endpoint hysteresis;
- physical nonabsorbability of A or C;
- physical-channel attribution;
- temporal or structural stability;
- a continuation spectrum;
- one universal retained object or one universal current solver.

---

## 6. Structural Geometry, Hodge Typing, and Mobility

GRC-v4 separates the structural object generated by activity from the geometry that realizes it and from the mobility that transports resource. This separation is essential: the same edge dimension and even the same diagonal reference numbers can represent different mathematical types and different causal authority.

The accepted chain is

```math
K_4
\longrightarrow
\bigl(H_0,H_{1,\mathrm{form}},G_J\bigr)
\longrightarrow
h_4,
```

with an explicit profile map, positive-domain contract, and realization-specific causal consumer. It is not a relabeling of the GRC9V3 cached node tensor, and it does not authorize geometry to take over candidate mobility.

### 6.1 Core structural role and graph $`K_4`$

Core Reflexive Coherence supplies the substrate-independent constitutive role

```math
K
\longrightarrow
g[K].
```

It does not uniquely determine a graph matrix, an overlap normalization, a Hodge star, or a temporal realization. GRC-v4 realizes that role on the finite oriented graph through a graph-local symmetric bilinear object $`K_4`$ acting on the oriented one-form space $`\Omega^1(\mathcal G)`$.

The complete structural input is separated into a declared baseline and an activity-dependent increment:

```math
K_4
=
K_{4,\mathrm{base}}
+
\Delta K_4.
```

A profile must say explicitly whether it consumes the total $`K_4`$ or the increment $`\Delta K_4`$. The current common assembly constructs the increment from stable vertex-star restrictions of the correctly lowered structural current.

For each live vertex $`v`$, let $`R_v`$ restrict a global oriented edge one-form to the edges in the declared vertex star. Let $`m_e`$ be the number of declared stars containing edge $`e`$, and define the local diagonal partition weight by

```math
(D_v)_{ee}
=
m_e^{-1/2}.
```

For a structural one-form $`j^\flat`$, define

```math
j_v
=
D_vR_vj^\flat.
```

The accepted partition identity is

```math
\sum_v
R_v^\top D_v^2R_v
=
I
```

on the live oriented edge space. The common star assembly is

```math
\mathcal A_\star(j^\flat)
=
\sum_v
R_v^\top
\bigl(j_vj_v^\top\bigr)
R_v.
```

The candidate-specific typed adapter and gain then produce

```math
\Delta K_{4,a}
=
\iota_a\!\left(
\mathcal A_\star(j_{a,\mathrm{struct}}^\flat)
\right).
```

The adapter $`\iota_a`$ preserves the already accepted candidate-specific payload type, units, and scaling. The common assembly does not introduce a new universal $`K_4`$ gain or borrow one candidate’s structural source for another candidate.

The assembled increment is symmetric positive semidefinite for the accepted rank-one subprofile, finite-radius graph-local, covariant under graph relabeling and signed edge reorientation, and zero at zero structural current. The partition identity removes unrecorded diagonal edge multiplicity. It does not make every off-diagonal pair weight unique: the factor determined by how often an edge pair co-occurs in the selected cover remains a bounded cover-dependent choice.

Graph-local assembly is also not the same as local causal support. A candidate Read-Back operator may be nonlocal on a connected component, and a sparse Hodge matrix need not have a sparse inverse. Locality of the assembly therefore cannot be used to claim a local total response.

### 6.2 Reference Hodge embedding and typed current spaces

The current accepted reference profile embeds graph measure and positive GRC baseline conductance into distinct Hodge and current-metric objects. On a fixed graph stratum,

```math
H_{0,\mathrm{ref}}
=
\operatorname{diag}(\mu),
```

```math
H_{1,\mathrm{form,ref}}
=
\operatorname{diag}(W_{\mathrm{ref}}),
```

and

```math
G_{J,\mathrm{ref}}
=
\operatorname{diag}(W_{\mathrm{ref}}^{-1}).
```

These expressions do not give the three objects the same type.

- $`H_0`$ is the zero-form measure/Gram operator on vertex fields.
- $`H_{1,\mathrm{form}}`$ is the structural one-form Hodge or Gram operator used for one-form inner products, graph-Hodge operators, and structural geometry.
- $`G_J`$ is the resistance/current metric and the flat map from physical oriented edge flux coordinates to structural one-form coordinates.

The reference relation

```math
G_{J,\mathrm{ref}}
=
H_{1,\mathrm{form,ref}}^{-1}
```

belongs to the selected paired graph-Hodge realization. It is not a license to use the same symbol for both objects.

For a physical flux $`j_{\mathrm{flux}}`$, the structural one-form is

```math
j_{\mathrm{struct}}^\flat
=
G_J(h)
\,j_{\mathrm{flux}}.
```

Conversely, the physical flux associated with an admitted structural one-form is obtained by the corresponding sharp map,

```math
j_{\mathrm{flux}}
=
G_J(h)^{-1}
\,j_{\mathrm{struct}}^\flat.
```

Continuity and current accounting consume physical flux. The rank-one $`K_4`$ structural source consumes $`j_{\mathrm{struct}}^\flat`$. Equal vector lengths do not allow the physical flux array to be used directly as a lowered one-form.

The current reference package may be written as

```math
h_{4,\mathrm{ref}}
=
\bigl(
H_{0,\mathrm{ref}},
H_{1,\mathrm{form,ref}},
B_{\mathrm{ref}},
\mathrm{boundary}_{\mathrm{ref}}
\bigr),
```

where graph incidence, boundary convention, and the live node/edge order are fixed on the current stratum. This is a V4 reference embedding constructed from admitted GRC surfaces. It is not a claim that GRC-v3 already possessed the full V4 generated geometry or anisotropic transport.

### 6.3 Structural crossing and geometry profile

A named geometry profile maps the graph-local structural increment, the reference geometry, and explicit profile context into the admitted positive graph-Hodge class. The profile law is not itself a geometry state, and the geometry state is not itself a transport mobility operator.

For the accepted affine reference-relative profile, define the dimensionless increment

```math
\Theta_4
=
\kappa_H
H_{1,\mathrm{form,ref}}^{-1/2}
\Delta K_4
H_{1,\mathrm{form,ref}}^{-1/2}.
```

The admitted domain requires

```math
I+\Theta_4
\succ
0.
```

On that domain, the one-form Hodge update is

```math
H_{1,\mathrm{form}}^+
=
H_{1,\mathrm{form,ref}}^{1/2}
(I+\Theta_4)
H_{1,\mathrm{form,ref}}^{1/2}
=
H_{1,\mathrm{form,ref}}
+
\kappa_H\Delta K_4,
```

while the current initial profile keeps the zero-form measure fixed:

```math
H_0^+
=
H_{0,\mathrm{ref}}.
```

The resulting geometry package is

```math
h_4^+
=
\bigl(
H_0^+,
H_{1,\mathrm{form}}^+,
B_{\mathrm{ref}},
\mathrm{boundary}_{\mathrm{ref}}
\bigr).
```

For the selected paired realization,

```math
G_J(h_4^+)
=
\bigl(H_{1,\mathrm{form}}^+\bigr)^{-1}.
```

The neutral reduction is exact: $`\Delta K_4=0`$ or $`\kappa_H=0`$ returns the supplied reference package. For nonzero $`\kappa_H`$, a nonzero admitted $`\Delta K_4`$ produces a nonzero one-form Hodge change; the crossing does not erase off-diagonal structure through scalar projection.

The common substrate fixes this typed map and its domain. The selected geometry-temporal realization fixes when the geometry is constructed, whether it participates in a simultaneous root, whether it is consumed in an operator-split correction, whether it is reconstructed, and whether persistent structural history contributes. Thus

```math
K_4
\longrightarrow
\bigl(H_0,H_{1,\mathrm{form}},G_J\bigr)
\longrightarrow
h_4
```

is load-bearing only through a declared current/transition consumer. Producing $`h_4`$ as an unconsumed diagnostic or cache is not structural Read-Back and does not close a causal loop.

### 6.4 Transport mobility remains separate

The transport mobility operator $`M_4`$ acts on the physical current transport space and is owned by the selected candidate factorization. It is distinct from the structural Hodge package even where a legacy reference produces the same diagonal numbers.

The type boundary is

```math
M_4
\neq
H_{1,\mathrm{form}}
\neq
G_J
\neq
h_4
\neq
\mathcal A_\star(j^\flat).
```

These inequalities express different mathematical and causal roles, not merely unequal numerical arrays.

- $`M_4`$ determines transport response in the current solve.
- $`H_{1,\mathrm{form}}`$ supplies the structural one-form geometry.
- $`G_J`$ lowers physical flux to a one-form and measures current/flux resistance.
- $`h_4`$ is the graph-Hodge geometry package.
- $`\mathcal A_\star`$ assembles a structural bilinear increment.

For Candidate A, the accepted transport factorization is

```math
M_{4,A}
=
\eta\,
\operatorname{diag}(W_A).
```

This preserves $`W_A`$ as mobility authority. Candidate C binds a different exact factorization. Define

```math
E_{\mathrm{stable}}
=
\text{the set of stable unoriented live-edge identities bound by the complete profile}.
```

Candidate C's complete profile supplies one positive stable-edge reference field

```math
W_{C,\mathrm{tr}}:
E_{\mathrm{stable}}
\longrightarrow
\mathbb R_{>0},
```

and two separately typed sibling constructors:

```math
E_H(W_{C,\mathrm{tr}})
=H_{1,\mathrm{form,ref}}
=\operatorname{Diag}(W_{C,\mathrm{tr}}),
```

```math
E_M(W_{C,\mathrm{tr}})
=M_{4,C}
=\eta_C\operatorname{Diag}(W_{C,\mathrm{tr}}),
\qquad \eta_C>0.
```

The shared reference field does not merge the constructed objects or transfer authority between them. Inside the same-profile Candidate C law,

```math
D_{T_C}M_{4,C}=0,
\qquad
D_hM_{4,C}=0,
```

and there is no map $`H_{1,\mathrm{form},M}\to M_{4,C}`$. Candidate C transport mobility is copied from the complete-profile authority `C-BASELINE-TRANSPORT-REFERENCE` under `D11-C-EC-C-M4-FACTORIZATION`, not inferred from $`H_{1,\mathrm{form}}`$, $`G_J`$, $`h_4`$, or a coincident matrix shape.

No map

```text
H1_form -> M4
G_J     -> M4
h4      -> M4
```

exists in the current common contract. A future profile may relate geometry and mobility only by introducing an explicit constitutive map, new profile identity, provenance, units, staging, and the required contract reopening.

The positive scalar baseline mobility $`W`$ introduced in §4.1 is likewise not automatically the full V4 transport operator of every profile. It supplies the inherited scalar potential-flow reference. Candidate A promotes a positive retained edge field into its declared mobility authority; other candidates own their transport factorization separately.

### 6.5 Covariance and support

The common geometry construction is covariant under graph relabeling and signed edge-coordinate reorientation. Let $`U`$ be the signed edge permutation induced by a stable graph isomorphism and orientation change. Then the structural and Hodge objects transform by congruence:

```math
\Delta K_4'
=
U\Delta K_4U^\top,
```

```math
H_{1,\mathrm{form}}'
=
UH_{1,\mathrm{form}}U^\top,
```

and physical and structural currents transform in their corresponding edge coordinates:

```math
j_{\mathrm{flux}}'
=
Uj_{\mathrm{flux}},
\qquad
j_{\mathrm{struct}}^{\flat\prime}
=
Uj_{\mathrm{struct}}^\flat.
```

The profile map, flat/sharp identification, and current consumer must commute with the same typed transport. A coordinate sign change therefore does not create a physical history reversal. It changes the representation of the same oriented object.

The fixed-stratum covariance contract does not define topology-event transport. When the node or edge space changes dimension, $`H_0`$, $`H_{1,\mathrm{form}}`$, $`G_J`$, $`K_4`$, candidate state, current, and history require typed interspace maps, reconstruction, or explicit loss. Those event contracts belong to Section 12.

The common construction also separates three support notions:

1. **assembly support:** which graph restrictions enter the local star sum;
2. **operator support:** which entries of a Hodge, response, or inverse operator may be nonzero;
3. **causal support:** which parts of the graph can affect an output after the full candidate and realization chain.

A graph-local $`K_4`$ assembly does not make a nonlocal resolvent local, and a sparse one-form Hodge does not imply a sparse inverse or solver influence.

### 6.6 Geometry claim ceiling

Section 6 establishes the current bounded graph-generic geometry content:

- the distinction between core $`K\mapsto g[K]`$ and graph $`K_4`$;
- a common graph-local symmetric bilinear $`K_4`$ domain;
- overlap-normalized vertex-star assembly;
- correct lowering from physical flux to structural one-form;
- the explicit reference embedding $`H_{0,\mathrm{ref}}`$, $`H_{1,\mathrm{form,ref}}`$, and $`G_{J,\mathrm{ref}}`$;
- the accepted affine positive Hodge update;
- the load-bearing $`K_4\to(H_0,H_{1,\mathrm{form}},G_J)\to h_4`$ profile interface;
- candidate-specific transport-mobility authority;
- graph-relabeling and signed-edge covariance.
- Candidate C's exact positive reference-field mobility factorization, with separate Hodge and mobility constructors and no authority transfer between them.

It does not establish:

- that the accepted star-pair normalization is unique;
- that the simple reference star pair is the only lawful discrete exterior calculus (DEC) realization;
- a continuum-limit uniqueness theorem;
- one universal relation between geometry and transport;
- common physical units or equal structural capacity across A and C;
- executable general-SPD conditioning and inverse-solver guarantees;
- topology transport from fixed-stratum congruence alone;
- structural marginality, temporal stability, or a continuation spectrum;
- a unique geometry-temporal realization.

---

## 7. Complete Profile Grammar

The common GRC-v4 substrate is executable only through a **complete profile identity**. The profile grammar prevents a candidate equation, geometry law, temporal realization, solver, or lifecycle convention from being changed while the state continues to carry the same scientific label.

The selected architecture is therefore:

```math
\boxed{
\text{common GRC-v4 contract}
+
\text{one constitutive family}
+
\text{one geometry-temporal realization}
+
\text{complete profile-local contract}
}.
```

This is a specification-meta structure grounded in the investigation. It does not add causal state and does not rank the admitted profiles.

### 7.1 Two independent profile axes

The current admitted constitutive families are

```math
\mathcal A_{\mathrm{constitutive}}
=
\{\mathrm A,\mathrm C\},
```

and the current admitted geometry-temporal realizations are

```math
\mathcal R_{\mathrm{temporal}}
=
\{\mathrm{CI},\mathrm{OS},\mathrm{RG2b},\mathrm{PC},\mathrm{CI+PC}\}.
```

Their current initial product is

```math
\mathcal P_{\mathrm{initial}}
=
\mathcal A_{\mathrm{constitutive}}
\times
\mathcal R_{\mathrm{temporal}}.
```

It contains ten complete profile identities:

| Constitutive family | CI | OS | RG2b | PC | CI+PC |
|---|---|---|---|---|---|
| A | `A_CI` | `A_OS` | `A_RG2b` | `A_PC` | `A_CI_PC` |
| C | `C_CI` | `C_OS` | `C_RG2b` | `C_PC` | `C_CI_PC` |

Every executable runtime state binds exactly one constitutive family and exactly one realization. Zero candidates, zero realizations, ambiguous unions, and same-state mixtures are not admissible executable identities.

The current state, reset state, and each scientific snapshot bind one complete profile identity. Profile-migration receipts bind the ordered pair

```math
(p_{\mathrm{source}},p_{\mathrm{target}}),
```

and topology-event receipts bind the corresponding ordered source and target profiles, with equality only when the complete profile is unchanged.

An implementation may support any nonempty subset of the ten admitted profiles. It may not claim conformance to a profile whose complete equations, state, solver, lifecycle, and reductions it does not implement.

The current population is complete for the **initial lineage-local specification population**. It is not a theorem that every lawful future GRC-v4 profile belongs to this product.

### 7.2 Profile-local contract

A shorthand such as

```math
p
=
(a,r,\Theta_p)
```

may be used only if $`\Theta_p`$ denotes the entire identity-bearing contract rather than an editable bag of numerical parameters. A complete profile must declare the following surfaces.

| Contract group | Required contents |
|---|---|
| Identity | constitutive family, realization family, profile ID, predecessor/provenance |
| State authority | resource state, authoritative nonresource state, realization history, reset state |
| Derived surfaces | differential backend, selectors, Hodge objects, Read-Back surfaces, geometry |
| Current | $`J_0`$ definition, Read-Back map, coupling gains, authoritative closure, current space |
| Structural geometry | $`K_4`$ source, assembly, adapter, geometry profile, mobility factorization, consumer |
| Timing | exact stage order, pre-read context, solver substages, post-continuity refresh, writer order |
| Numerical/type contract | units, gauge, normalization, parameter domain, positivity/coercivity bounds |
| Solver | equation/root problem, branch rule, tolerances if normative, singular and multiple-root disposition |
| History | formation, retention, release, reconfiguration, capacity, ZOH or other writer where present |
| Lifecycle | snapshot, reset, migration, event transport/reconstruction, receipts, serializer identity |
| Compatibility | disabled transition, state, observable, and lifecycle reductions |
| Evidence ceiling | supported claims, conditional claims, open questions, negative relabels, verification obligations |

Normalization, units, gauge, domain, solver, and composition law are not implementation decoration. They are part of profile identity whenever they change the mathematical map, admitted state, branch, or comparison class.

Likewise, the composition coefficients of CI+PC are identity-bearing. The current accepted gain-two profile cannot be changed to another immediate/retained weighting while retaining the same profile ID. A materially different composition requires a successor.

The profile contract also preserves candidate neutrality. A and C satisfy the same common evidentiary burden, but do not need identical state or equations. CI, OS, RG2b, PC, and CI+PC likewise satisfy common completeness requirements while retaining distinct timing and history semantics.

### 7.3 Successor admission and earliest-contract reopening

A materially distinct successor may not enter by silently modifying an admitted profile. The accepted admission rule requires:

1. explicit provenance or a new derivation;
2. a new complete profile identity;
3. identification of the earliest accepted contract whose semantics change;
4. reopening of every downstream claim or artifact reached through that contract;
5. preservation or explicit transformation of negative and conditional boundaries;
6. renewed substrate-provenance classification where the new profile could alter the GRC-v4/GRC9V4 factorization.

The earliest contract is determined by the substance of the change, not by where it is easiest to patch a document. A successor must reopen the earliest affected axis among:

```text
authority
staging
state
geometry
accounting
lifecycle
```

Examples include:

- a curvature-conditioned Candidate A law reopening the Candidate A constitutive functional and profile identity;
- an independent Candidate C sector state reopening state authority rather than merely the selector formula;
- a new persistent carrier law reopening realization-history authority and lifecycle;
- a different CI+PC gain reopening composition identity;
- an $`h_4\to M_4`$ constitutive map reopening geometry/mobility authority;
- a new topology-history transport reopening lifecycle and event accounting;
- a singular-current continuation reopening domain, solver, branch, and failure semantics.

The claim topology does not prescribe a fixed D11, D12, or later schedule. Conditional and open claims activate only when their stronger proposition or successor direction is attempted. Verification obligations gate only the claims they name; they are not a mandatory linear backlog.

Accepted D11-C and D11-G9 are such append-only successor investigations: they close the Candidate C baseline-transport and GRC9V4 port-allocation gaps for their stated scopes without rewriting the D10.2 population, its source-local promotion label, or any unrelated D10 authority.

### 7.4 Candidate B remains a reserved extension slot

Candidate B is routed, not rejected. It remains a named successor possibility for an independent derived carrier, but no executable B profile is currently admitted.

B lacks a source-backed complete writer that fixes:

- the authoritative carrier type and state;
- formation inputs and attribution;
- post-input retention;
- native release and reconfiguration;
- bounded capacity and normalization;
- Read-Back typing;
- geometry and mobility relations;
- complete-step staging;
- reset, migration, event, and serialization behavior.

Without that package, B cannot be made executable by assigning it a placeholder array or borrowing another profile’s writer.

The persistent carrier realization PC is not Candidate B. PC supplies a particular scalar-ZOH, one-$`\tau_{\mathrm{PC}}`$ structural-history law that composes with Candidate A or Candidate C. Relabeling PC as B would collapse the constitutive axis into the realization axis and erase the exact state and writer question that keeps B open.

Similarly, neither A nor C may be renamed B because one of their derived surfaces resembles a carrier. A has authoritative retained mobility; C has a sector derived from authoritative $`C`$. B would require its own source-backed ontology and transition.

### 7.5 Claim ceilings and verification remain meta-contracts

Every complete profile carries a claim ceiling, but the claim registry is not part of the physical causal state. It records what the investigation supports, what stronger statements remain conditional, what questions remain open, and which relabels are currently false.

The profile-local claim contract prevents several common shifts:

- an optional admitted profile becoming a preferred profile without matched evidence;
- a conditional result becoming normative because the equation is present;
- an unexecuted verification obligation becoming unresolved constitutive mathematics;
- a negative boundary disappearing when a successor is discussed;
- a bounded reference profile becoming a universal theorem;
- a design-level transition becoming an implementation claim;
- a current-population roster becoming a future-exhaustive taxonomy.

`SPEC-VERIFICATION-REGISTRY`, already extracted in §2.5, remains active here. Runtime, numerical, and implementation obligations are separate from the scientific claim topology. Their separation works in both directions:

- lack of runtime verification does not automatically reopen an accepted design equation;
- acceptance of a design equation does not satisfy runtime, stability, attribution, or serializer conformance.

The claim topology is therefore an evolving scientific dependency graph rather than a checklist attached to the runtime. A new claim transforms named edges and debts through evidence; it does not silently alter the substrate state or schedule every open possibility for execution.

### 7.6 Complete-profile grammar claim ceiling

Section 7 establishes:

- exactly one admitted constitutive family and one admitted realization per executable state;
- ten complete current profile identities;
- identity binding for current state, reset state, snapshots, migration receipts, and topology-event receipts;
- profile-local declaration of authority, equations, stages, units, gauge, normalization, domain, solver, history, lifecycle, and compatibility;
- successor admission through new identity, provenance, and earliest-contract reopening;
- Candidate B as routed, unrejected, and nonexecutable;
- claim ceilings and verification registries as specification-meta contracts.

It does not establish:

- that the ten profiles exhaust GRC-v4;
- that every implementation must support all ten profiles;
- that one candidate or realization is preferred;
- that the current constants or normalizations are universal;
- that PC is the universal persistent-carrier law;
- that Candidate B is impossible or already supplied;
- a fixed successor schedule;
- implementation conformance.

---

[Continue to §§8–10. Constitutive families A and C and the five temporal realizations](08-10-constitutive-families.md).
