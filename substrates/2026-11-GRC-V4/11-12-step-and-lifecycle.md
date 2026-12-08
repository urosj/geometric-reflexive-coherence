[GRC-v4 · Contents](../2026-11-GRC-V4.md#contents)

## 11. Full Closed GRC-v4 Step

The candidate and realization sections define the equations used within a beat. This section defines the accepted transaction around them. Its purpose is to ensure that current authority, continuity, charge, post-continuity reconstruction, candidate state, realization history, failure, and commit all refer to one complete profile and one coherent state transition.

The common outer step is therefore not a new constitutive law. It is an invariant execution contract:

```text
one admitted prestate and complete profile
  -> profile-local provisional solve or reconstruction
  -> one authoritative current
  -> one resource write
  -> resource and charge validation
  -> declared post-continuity and history writers
  -> complete postcondition validation
  -> one atomic commit, or no commit.
```

### 11.1 Admitted inputs and prestate identity

A normal GRC-v4 beat begins only from an already admitted scientific prestate. The input record binds:

```text
complete profile identity p
current authoritative state X_p,k
lifecycle reset baseline X_p,reset
serialized Q_target
graph, node/edge identity, orientation, and boundary contract
context-contract identity and current context value
differential-backend and geometry-profile identity
Candidate C W_C,tr reference-field map and C-HM-STIFFNESS-BASELINE-v1 identity, where applicable
current time and Delta_t
ordinary transition input or explicit event declaration
solver, domain, capability, and failure contract
```

The complete profile identity determines which authoritative coordinates exist. For the current initial population:

| Profile class | Authoritative current state before the beat |
|---|---|
| A-CI, A-OS, A-RG2b | $`(C_k,W_{A,k})`$ |
| C-CI, C-OS, C-RG2b | $`(C_k)`$ |
| A-PC, A-CI+PC | $`(C_k,W_{A,k},Z_{4,A,k})`$ |
| C-PC, C-CI+PC | $`(C_k,Z_{4,C,k})`$ |

This table does not serialize derived current, geometry, selector, Hodge, or solver surfaces. It also does not make $`Z_4`$ part of a nonpersistent profile merely because the same realization family exists elsewhere.

Pre-admission checks include, as applicable:

- complete-profile and capability identity;
- graph and context-contract compatibility;
- finite and correctly typed authoritative coordinates;
- resource nonnegativity and agreement with serialized $`Q_{\mathrm{target}}`$;
- positive $`W_A`$ and its declared floor/domain;
- for Candidate C, an exact positive finite $`W_{C,\mathrm{tr}}`$ entry for every live stable unoriented edge identity;
- carrier membership in the declared $`K_4`$ ball;
- selector, Hodge, geometry, and solver-domain prerequisites;
- exact parameter, unit, gauge, normalization, stage-order, writer, and root-selection identity;
- absence of an untyped event or semantic profile edit.

A missing or invalid precondition is not repaired by entering the profile-local solver. The beat has no admitted starting state and fails before any authoritative mutation.

The context contract and current context value remain distinct. Schema, units, representation, semantics, and admissibility rules belong to profile identity. A same-contract value is ordinary transition input. A change of the contract is a lifecycle migration and cannot be hidden in the normal beat.

### 11.2 Time and ordinary-beat boundary

The accepted temporal boundary has three cases.

For positive duration,

```math
\Delta t_k>0,
```

the beat is admitted only inside the selected profile’s state, solver, geometry, and carrier domain.

For zero duration,

```math
\Delta t_k=0,
```

the transition is an identity on authoritative state only when:

- the state, profile, graph, and context are already admitted;
- every ordinary precondition remains valid;
- no external or topology impulse is present;
- no temporal writer advances;
- the result remains on the same lifecycle target.

The zero-duration rule is not a fallback around an invalid root, domain exit, profile mismatch, or context mismatch. In the primary persistent profile,

```math
a_{\mathrm{PC},a,k}
=
\exp\!\left(
-\frac{\Delta t_k}{\tau_{\mathrm{PC},a}}
\right)
=
1
```

at zero duration, so the carrier writer is an identity. The same identity requirement applies to every other authoritative temporal writer.

For negative duration,

```math
\Delta t_k<0,
```

the ordinary transition is invalid and fails closed.

An instantaneous external exchange is not represented by an ordinary zero-duration beat. It is a typed event jump with an event resource map, resource increment, charge receipt, lifecycle morphism, target reconstruction, and readmission.

Absence of external input also does not imply an identity step. Internal direct, Read-Back, geometry, candidate, or carrier dynamics may continue under the admitted profile.

If a beat fails and an external controller later retries with a smaller positive duration, that retry is a new attempt from the unchanged authoritative prestate. Internal retry history, rejected roots, and attempted durations have no authority over the new transition.

### 11.3 Profile-local provisional realization

After pre-admission, the selected complete profile executes its candidate and realization equations without committing authoritative state. The common outer transaction does not prescribe one internal solver order. It dispatches to the exact accepted profile-local construction.

The ten current normal-step orders are:

| Complete profile | Accepted provisional and write order |
|---|---|
| `A_CI` | solve the admitted joint $`(J,h)`$ root; apply continuity; rebuild final-$`C`$ differential surfaces; write $`W_A`$; commit atomically |
| `C_CI` | solve the admitted stratum-local joint $`(J,h)`$ root and accept exactly one self-consistent regular root; apply continuity; rederive Candidate C surfaces; commit $`C`$ atomically |
| `A_OS` | predictor current; one geometry update; one full fixed-$`h`$ corrector; preserve split residual; apply continuity; rebuild final-$`C`$ surfaces; write $`W_A`$; commit atomically |
| `C_OS` | predictor current; one geometry update; one full Candidate C fixed-$`h`$ corrector with selector/Hodge reconstruction; preserve split residual; apply continuity; rederive Candidate C surfaces; commit $`C`$ atomically |
| `A_RG2b` | reconstruct $`h`$ from the frozen extension-relative section; solve the fixed-$`h`$ A current; apply continuity; rebuild final-$`C`$ surfaces; write $`W_A`$; commit atomically |
| `C_RG2b` | reconstruct $`h`$ from the frozen extension-relative section; solve the full fixed-$`h`$ C current; apply continuity; rederive Candidate C surfaces; commit $`C`$ atomically |
| `A_PC` | derive $`h`$ from old $`Z_{4,A,k}`$; solve the fixed-$`h`$ A current; apply continuity; rebuild final-$`C`$ surfaces; write $`W_A`$; write $`Z_{4,A,k+1}`$; commit atomically |
| `C_PC` | derive $`h`$ from old $`Z_{4,C,k}`$; solve the full fixed-$`h`$ C current; apply continuity; rederive Candidate C surfaces; write $`Z_{4,C,k+1}`$; commit atomically |
| `A_CI_PC` | solve the admitted joint root using old $`Z_{4,A,k}`$ and the same root source for the immediate path; apply continuity; rebuild final-$`C`$ surfaces; write $`W_A`$; write $`Z_{4,A,k+1}`$ from that same source; commit atomically |
| `C_CI_PC` | solve the stratum-local joint root using old $`Z_{4,C,k}`$ and the same root source for the immediate path; accept exactly one self-consistent regular root; apply continuity; rederive Candidate C surfaces; write $`Z_{4,C,k+1}`$; commit atomically |

The table names the accepted causal order. It does not replace the exact equations in Sections 8–10 or create a common realization map.

Every provisional stage remains read-only with respect to authoritative state. In particular:

- CI and CI+PC roots may evaluate many trial currents and geometries, but none is committed;
- OS predictor and corrector arrays remain transient, and the split residual is preserved rather than repaired by an unregistered second pass;
- RG2b reconstructs the section value from the frozen profile completion and current authoritative candidate state; previous section values have no authority;
- PC and CI+PC read only the old committed carrier $`Z_{4,a,k}`$ during current and geometry construction;
- Candidate C’s selector, sector, Hodge, resolvent, and current surfaces are rederived rather than read as hidden state;
- Candidate A’s pre-read reference and post-continuity writer target are evaluated at their accepted distinct stages.

A profile-local solver return is only provisional evidence. It must be classified by the accepted disposition vocabulary.

### 11.4 Solver dispositions and deterministic root authority

The authoritative solver dispositions are:

```text
valid_root
domain_failure
singular
conditioning_failure
nonfinite
no_admitted_root
multiple_admitted_roots
```

Only `valid_root` permits the transaction to continue. A valid root is not merely a numerical return. It must be:

- finite;
- residual-checked;
- inside the declared local or bounded profile domain;
- compatible with the current selector, Hodge, geometry, mobility, and carrier chart;
- conditioned according to the accepted profile contract;
- selected deterministically from authoritative state, complete-profile identity, and current input;
- self-consistent with every profile-local branch or stratum rule.

For Candidate A CI and CI+PC, the accepted bounded-domain result requires the declared geometry self-map to map its closed convex domain into itself and satisfy its contraction inequality. A local implicit-function branch remains a narrower admitted fallback where the accepted source permits it.

For Candidate C CI and CI+PC, the solver proceeds stratum by stratum. Each regular selector stratum owns its own domain and contraction contract. The admissible result set is the union of regular roots that satisfy their own selector-consistency condition. The disposition is:

```text
exactly one self-consistent regular root
    -> valid_root

no self-consistent regular root
    -> no_admitted_root

more than one self-consistent regular root
    -> multiple_admitted_roots
```

A root lying exactly on a selector threshold or another nonregular boundary is not selected by continuity from a previous root. It fails closed until a separately admitted boundary-root contract exists.

The following objects have no root-selection authority:

- a previous root;
- a previous selector rank;
- eigenbasis ordering;
- a solver cache or workspace;
- a continuation token;
- retry history;
- hidden random state;
- an implementation-dependent iteration order.

For OS, predictor failure, geometry failure, corrector failure, and failure of a required domain or residual check are independent fail-closed substages. The accepted one-pass residual is reported; it is not silently iterated away.

For RG2b, failure of the frozen extension identity, section-domain contract, target containment, or fixed-$`h`$ current solve commits nothing.

For PC, failure of the fixed-$`h`$ current, carrier source, carrier-domain, or carrier writer contract is atomic with the candidate state.

For CI+PC, the joint root and the later carrier write are one transaction. A valid root followed by an invalid carrier write is not a partially valid beat.

### 11.5 One authoritative current and one resource write

After the profile-local realization has produced a valid result, exactly one physical current is authoritative:

```math
J_{C,p,k}.
```

That current is the one consumed by continuity and any other consequence explicitly assigned to current authority. Trial roots, baseline currents, explicit read currents, OS predictor currents, structural one-forms, and diagnostic currents do not create parallel resource ledgers.

The resource transition is

```math
C_{k+1}^{\mathrm{cont}}
=
C_k
-
\Delta t_k\,B J_{C,p,k}
+
B_{\mathrm{ext},k}
+
S_{\mathrm{ext},k}.
```

For the current ordinary profile population,

```math
B_{\mathrm{ext},k}
=
S_{\mathrm{ext},k}
=
0.
```

An admitted external exchange is either an explicitly integrated ordinary source with its declared receipt or a typed event jump. It is not hidden inside the Read-Back current.

Continuity executes exactly once. Candidate A’s mobility writer, Candidate C’s rederivation, and the PC/CI+PC carrier writer may consume the resulting state or the solved current according to their accepted stage contract, but none may write $`C`$ again.

### 11.6 Resource and charge gate before poststate writers

The provisional continuity result is not yet an admitted poststate. Before any writer consumes final $`C`$, the transaction requires:

- finite resource values;
- nonnegative resource values;
- agreement with the serialized charge target;
- satisfaction of the current resource-profile domain;
- an identity/no-op result from the current unit-measure budget projection.

For the current bounded population,

```math
Q(C_{k+1}^{\mathrm{cont}})
=
Q_{\mathrm{target},k+1},
```

and the budget projection must leave $`C_{k+1}^{\mathrm{cont}}`$ unchanged.

A nontrivial correction is a failed precommit disposition. The implementation may not:

1. allow a candidate or carrier writer to consume the uncorrected value;
2. project $`C`$ afterward;
3. commit the projected resource beside a writer produced from another state.

A future profile may admit a nontrivial projection only by making it an explicit, receipted part of the complete transition before every final-$`C`$ consumer and including it in the complete derivative. That possibility is not part of the current population.

This gate is what makes the resource and charge claim derive from the actual write path rather than from a model label or a post-hoc repair.

### 11.7 Post-continuity reconstruction and writers

Once the resource gate passes, the transaction executes only the writers declared by the complete profile.

#### 11.7.1 Candidate A post-continuity writer

For every A profile, every differential, gradient, and other final-$`C`$ surface consumed by

```math
G_W(C_{k+1},J_{C,A,k})
```

is rebuilt from the validated $`C_{k+1}`$. A pre-continuity cache from $`C_k`$ is not an admissible writer input.

The accepted target and writer are those given in Section 8:

```math
W_{\mathrm{drv},A,k}
=
G_W(C_{k+1},J_{C,A,k}),
```

followed by the single positive logarithmic write to $`W_{A,k+1}`$.

The writer remains provisional until the complete postcondition check. Failure of the target, positivity, floor/domain, or writer equation invalidates the whole beat.

#### 11.7.2 Candidate C poststate rederivation

Candidate C has no independent candidate writer beyond continuity. From validated $`C_{k+1}`$, the profile rederives:

```text
selector
-> selected sector T_C
-> Hodge package
-> direct Phi_0,C and J_0,C baseline
-> pre/reference-to-selected one-form identification
-> resolvent and Read-Back surfaces
-> any final derived geometry or diagnostics required by the profile.
```

The rederived objects remain nonauthoritative. Failure to construct or re-admit any required target surface invalidates the complete beat.

#### 11.7.3 Persistent carrier writer

For PC and CI+PC profiles, the same-beat structural source accepted by the realization produces the next carrier:

```math
Z_{4,a,k+1}
=
a_{\mathrm{PC},a,k}Z_{4,a,k}
+
\bigl(1-a_{\mathrm{PC},a,k}\bigr)
S_{a,k}.
```

The writer executes once after a valid realization result and after the resource gate. It reads the old carrier $`Z_{4,a,k}`$ and the already accepted same-beat source $`S_{a,k}`$. It never reads $`Z_{4,a,k+1}`$ in the same beat.

For CI+PC, the source written into history is the same root source used by the immediate geometry path. Recomputing another source after continuity would create an unregistered split profile.

For an A persistent profile, the $`W_A`$ writer and $`Z_4`$ writer are both provisional parts of one transaction. For a C persistent profile, the new $`C`$ and new $`Z_4`$ are one transaction. No writer receives independent commit authority.

### 11.8 Final postconditions and atomic commit

After all declared writers have produced provisional outputs, the complete profile reconstructs any final derived surfaces needed to validate the poststate. The final checks include, as applicable:

- finite authoritative coordinates;
- nonnegative $`C`$ on the serialized charge target;
- positive $`W_A`$ in its admitted domain;
- $`Z_4`$ inside the accepted carrier domain;
- candidate and realization profile identity;
- geometry, selector, Hodge, current, and root postconditions;
- preservation of the exact OS split-residual semantics;
- reconstruction of the RG2b section under the frozen profile completion;
- correct writer count and absence of same-beat new-history read;
- valid lifecycle, serializer, receipt, and capability identity.

Only after every check passes are the authoritative coordinates committed. The common rule is:

```text
all authoritative coordinates commit together,
or no authoritative coordinate changes.
```

For a normal beat, the lifecycle reset baseline and $`Q_{\mathrm{target}}`$ normally remain unchanged, but their continuing identity is part of the committed scientific state. A normal beat may not silently rebase reset or rewrite the target.

A partial valid substage is not a state. In particular:

- a valid root without valid continuity is not committed;
- valid continuity without a valid charge gate is not committed;
- a valid A writer with an invalid carrier writer is not committed;
- a valid current state with an invalid reset or receipt update in a lifecycle operation is not committed;
- a valid array update with a serializer identity mismatch is not committed.

### 11.9 Failure, replay, and hidden-authority boundary

Any failure before final commit leaves the complete authoritative prestate unchanged. This includes:

- invalid or missing profile identity;
- invalid time;
- domain failure;
- singular or underconditioned required block;
- nonfinite state or derived surface;
- no admitted root;
- multiple admitted roots;
- target selector, Hodge, geometry, or section failure;
- resource or charge failure;
- candidate writer failure;
- carrier writer failure;
- failed target readmission;
- untyped event;
- invalid receipt or serializer identity.

Fail-closed behavior is scientific because it prevents hidden partial transitions. It is not evidence that the unsupported operation has been implemented as a lawful transition.

Scientific replay requires that the same authoritative state, complete profile, current input, and deterministic contract reproduce an equivalent disposition and next scientific state. Cross-platform bitwise identity is not claimed as a universal scientific requirement.

The following remain representation or work state rather than scientific authority:

- previous roots and root workspaces;
- OS predictor/corrector caches;
- split-residual work arrays;
- RG2b section values and previous sections;
- eigensolver ordering where the accepted selector is basis-independent;
- continuation tokens;
- retry traces;
- scheduler queues;
- hidden random state;
- representation-only caches.

The solver algorithm, root-selection rule, OS stage order, RG extension completion, carrier writer, and profile identities are semantic configuration and must be reproducible. Their transient work products are not additional state.

### 11.10 Complete-step claim ceiling

Section 11 establishes, for all ten current profiles:

- one already admitted prestate and complete profile per beat;
- explicit time, context, capability, solver, and domain entry conditions;
- a profile-local provisional realization without commit;
- deterministic finite solver dispositions;
- one authoritative current;
- one continuity write;
- resource and charge validation before every final-$`C`$ consumer;
- profile-correct post-continuity rederivation and writers;
- no same-beat read of newly written history;
- complete postcondition validation;
- atomic commit or zero mutation;
- scientific replay without hidden root, cache, retry, or RNG authority.

It does not establish:

- runtime implementation conformance;
- numerical operating envelopes;
- arbitrary-coupling global roots;
- a singular-current continuation;
- a formed branch;
- nonzero committed endpoint effect;
- endpoint hysteresis;
- structural or temporal stability;
- bitwise equality across all backends;
- preference among profiles.

Those are preserved claim boundaries, not omissions in the population-wide transaction. The complete-step content is supportable from the accepted investigation without a new scientific proposition.

---

## 12. Lifecycle, Reset, Migration, and Events

A GRC-v4 state is not scientifically identified by its current dynamic arrays alone. The accepted lifecycle contract binds the current authoritative state to the construction baseline to which reset returns, the current charge target, the graph and context in which those states are meaningful, the complete profile that selects the equations, and the receipts that record typed changes of identity.

Lifecycle operations are therefore state transitions in their own right. Save/load, reset, profile migration, representation change, topology events, target initialization, history transport, and history loss cannot be delegated to an untyped outer driver without changing the scientific substrate.

### 12.1 Lifecycle identity

The accepted dynamic lifecycle tuple is

```math
\mathfrak X
=
\bigl(
X_{\mathrm{current}},
X_{\mathrm{reset}},
Q_{\mathrm{target}}
\bigr).
```

This tuple is interpreted only together with:

```text
graph and stable node/edge identity
orientation and boundary identity
complete-profile identity
context-contract identity
declared scientific parameters and capability set
ordered lifecycle receipts
```

$`X_{\mathrm{current}}`$ is the authoritative state from which the next ordinary beat begins. $`X_{\mathrm{reset}}`$ is the construction baseline after every admitted lifecycle transformation that has occurred so far. $`Q_{\mathrm{target}}`$ is serialized lifecycle identity, not a value recomputed freely by `set_state()`.

The tuple intentionally excludes derived and transient surfaces. Candidate C’s $`T_C`$, selectors, Hodge objects, geometry, current, OS substages, RG section values, roots, workspaces, and analysis projectors do not become lifecycle coordinates merely because restoration must reconstruct them.

For an admitted event or profile migration, current state, reset baseline, and charge target are transformed together. The graph, complete profile, and receipts commit in the same atomic lifecycle transaction. Mapping only $`X_{\mathrm{current}}`$ would permit a later reset to resurrect an obsolete graph, profile, history interpretation, or charge target.

### 12.2 Scientific snapshot and restoration

A scientific snapshot contains the information needed to reconstruct the same transition semantics, not every in-memory object. At minimum it binds:

- current authoritative state;
- reset authoritative state;
- serialized $`Q_{\mathrm{target}}`$;
- graph, orientation, boundary, and stable identity;
- complete candidate-plus-realization profile;
- context-contract identity;
- profile-local units, gauge, normalization, domain, writer, and solver identity;
- every authoritative persistent carrier where present;
- the lifecycle receipts needed to interpret prior migration or event loss.

The current profile classes serialize the following authoritative dynamic coordinates:

| Profile class | Current and reset dynamic coordinates |
|---|---|
| A-CI, A-OS, A-RG2b | $`C`$ and $`W_A`$ |
| C-CI, C-OS, C-RG2b | $`C`$ |
| A-PC, A-CI+PC | $`C`$, $`W_A`$, and $`Z_{4,A}`$ |
| C-PC, C-CI+PC | $`C`$ and $`Z_{4,C}`$ |

Persistent profiles additionally bind the identity-bearing carrier contract. PC snapshots include the current and reset $`Z_{4,a}`$, $`\tau_{\mathrm{PC},a}`$, carrier norm/domain, writer identity, and $`K_4`$ profile identity. CI+PC snapshots also bind $`\rho_{\mathrm{inst},a}`$ and the accepted composite root/domain identity.

Realization-specific semantic configuration remains part of restoration identity even when its current value is derived:

- CI and CI+PC bind their solver algorithm, root-selection rule, and admitted branch/domain, but not previous roots or root workspaces;
- OS binds predictor–geometry–corrector order and residual definition, but not predictor, corrector, geometry, or residual arrays;
- RG2b binds the frozen extension completion and target section contract, but not cached $`\Gamma_a`$ values or a previous section;
- Candidate C binds selector rank/gap and Hodge-identification semantics, but not a cached $`T_C`$, projector, Hodge package, or eigenbasis;
- Candidate C also binds the exact stable-edge-ID to $`W_{C,\mathrm{tr}}`$ map and `C-HM-STIFFNESS-BASELINE-v1` digest as profile/reference context, not as an ordinary-beat state coordinate;
- Candidate A binds $`W_A`$ type, units, floor, writer, and reset semantics, but not cached $`\widehat W_A`$, $`q_A`$, current, or writer target.

Restoration proceeds by:

```text
load authoritative lifecycle identity
-> validate graph, profile, context contract, Q_target, and authoritative domains
-> reconstruct every derived surface deterministically
-> re-admit the complete profile
-> expose the restored state only if every check passes.
```

A restored state whose resource sum disagrees with serialized $`Q_{\mathrm{target}}`$ is not silently corrected or rebased. It fails admission unless an explicit charge-target migration or event is being applied.

Scientific replay equivalence is required: the same restored scientific identity and subsequent input must reproduce an equivalent disposition and next scientific state. Cross-backend or cross-platform byte identity is an optional implementation verification, not the general scientific claim.

A legacy GRC9V3 snapshot does not acquire nonzero V4 history merely because it is loaded by a V4-capable system. Any added V4-only history coordinate is canonical zero, explicitly reconstructed under a target initializer where lawful, or represented as absent under the disabled specialization contract.

### 12.3 Reset, `set_state()`, duplication, and replay

#### 12.3.1 Reset

Reset returns to $`X_{\mathrm{reset}}`$, the construction baseline transformed through every admitted lifecycle event and profile migration. It does not return to:

- the most recent save checkpoint;
- the originally constructed bytes before a topology change;
- a source graph that no longer exists;
- a profile whose semantics have been migrated away;
- an archived or dropped carrier;
- an obsolete charge target.

If an event splits, merges, adds, or removes graph structure, the reset resource and history state undergo the same declared event policy as current state. If a profile migration initializes, preserves, archives, or drops history, the reset baseline undergoes the same policy. Reset therefore preserves lifecycle coherence rather than chronological nostalgia.

#### 12.3.2 `set_state()`

An admitted `set_state()` operation updates only the current authoritative coordinates permitted by the active profile and then reconstructs derived surfaces. It does not silently:

- rebase $`X_{\mathrm{reset}}`$;
- change $`Q_{\mathrm{target}}`$;
- change graph or profile identity;
- reinterpret bytes under another context contract;
- fabricate Candidate A or persistent history;
- preserve a stale current, root, selector, geometry, or section.

For the current unit-measure profiles, a proposed $`C`$ whose sum disagrees with $`Q_{\mathrm{target}}`$ is rejected unless an explicit target migration or rebase operation is invoked. Such an operation is a lifecycle transition and requires its own receipt.

#### 12.3.3 Duplication

Duplication creates an independent scientific state with the same admitted identity. Every authoritative mutable coordinate, reset baseline, and receipt set is deep-copied. No candidate state, persistent carrier, cache, solver workspace, producer queue, or registry may remain shared in a way that allows one duplicate to affect the other.

Derived surfaces may be reconstructed independently. Equal reconstruction does not require shared mutable objects.

#### 12.3.4 Replay

Replay is scientific rather than universally bitwise. It requires equivalent:

- authoritative prestate;
- reset and target identity;
- complete profile;
- graph and context contract;
- input and event sequence;
- deterministic solver, root-selection, and writer contract;
- disposition and next scientific state.

A different floating-point backend may produce different representation bytes while satisfying the same admitted scientific result. Conversely, byte equality does not rescue a replay whose profile, context, receipt, or history semantics differ.

### 12.4 Representation, context, boundary, and nonsmooth regime changes

Not every change in the environment or coordinates is a profile migration, and not every runtime-valid change preserves a classical analysis chart. The lifecycle contract separates four cases.

#### 12.4.1 Covariant representation change

A graph relabeling or edge-coordinate reorientation preserves scientific state when every typed object transforms under the declared permutation, signed-cochain, and $`K_4`$ representations. This includes:

- $`C`$ and graph identity;
- physical and structural current coordinates;
- incidence and boundary operators;
- $`W_A`$ and any edge-indexed state;
- $`Z_4`$ and its bilinear representation;
- Hodge and geometry objects;
- candidate and realization derived surfaces.

The operation is a covariant representation change, not a new physical history, topology event, or profile migration.

#### 12.4.2 Same-contract context value change

The context contract owns schema, units, representation, semantics, and admissibility rules. The current context value is a declared transition input under that contract.

When only the value changes:

- authoritative state may be retained;
- every affected derived surface is refreshed;
- the target state is re-admitted against the new value;
- no profile migration occurs solely because the value changed.

RG2b is stricter operationally: a new context value may require construction of a new extension-relative invariant section under the same frozen completion rule. That is target reconstruction and readmission, not continuation from a cached previous section.

#### 12.4.3 Boundary value and contract change

A boundary value change under an unchanged boundary/context contract may be runtime-valid after the profile rebuilds and re-admits every affected current, selector, Hodge, geometry, and section surface.

A change of boundary schema, units, representation, semantics, $`K_4`$ space, or admissibility rule changes profile identity and requires migration. It cannot be hidden as a value update.

#### 12.4.4 Same-space nonsmooth regime change

Some changes remain on the same graph and profile but leave the current smooth analysis chart.

Candidate A floor activation is runtime-valid under the accepted total floor policy when all target checks pass, but classical derivatives that assumed the floor-inactive chart stop at the boundary.

Candidate C fixed-$`h`$ and OS-stage selector-rank changes are runtime-valid nonsmooth transitions only when the basis-independent projector, selected Hodge package, identification, and current stage are rebuilt and re-admitted.

For C-CI and C-CI+PC, every regular selector stratum is solved under its own domain and contraction contract. The union is accepted only when exactly one regular root satisfies its own selector consistency. Zero roots, multiple roots, or a root exactly on the nonregular threshold fail closed.

Runtime-valid nonsmooth continuation is not a claim of differentiability, structural stability, temporal stability, or continuation-spectrum identity.

### 12.5 Profile migration and ordered receipts

A profile change is an ordered typed map

```math
\mathcal M_{p\rightarrow q}:
X_p
\longrightarrow
X_q
```

with explicit preconditions, target initialization, information-loss semantics, and receipt.

The lifecycle extension applies the same declared state policy to current and reset state:

```math
\widetilde{\mathcal M}_{p\rightarrow q}
\bigl(
X_{\mathrm{current}},
X_{\mathrm{reset}}
\bigr)
=
\left(
\mathcal M_{p\rightarrow q}(X_{\mathrm{current}}),
\mathcal M_{p\rightarrow q}(X_{\mathrm{reset}})
\right),
```

while $`Q_{\mathrm{target}}`$, graph, context, and complete-profile identity are migrated explicitly and committed in the same lifecycle transaction.

Every receipt binds the ordered pair

```math
(p_{\mathrm{source}},p_{\mathrm{target}}).
```

Endpoint support is not crossing evidence. A source and target profile may each be lawful while the requested map between them remains unsupported.

The accepted migration classes are:

| Migration class | Authoritative map | Required readmission and receipt |
|---|---|---|
| Same candidate, nonhistory $`\rightarrow`$ nonhistory | preserve candidate-authoritative state; change realization identity | rebuild target derived surfaces; re-admit target profile; archive source diagnostics or completion identity where relevant |
| Same candidate, nonhistory $`\rightarrow`$ history | preserve candidate state; initialize target $`Z_{4,a}=0`$ for current and reset state | re-admit target carrier, geometry, and root/fixed-$`h`$ contract; record that no prior history was reconstructed |
| Same candidate, history $`\rightarrow`$ nonhistory | preserve candidate state; archive or drop $`Z_{4,a}`$ for current and reset state | re-admit target profile; receipt persistent-history removal and do not call it native release |
| PC $`\rightarrow`$ CI+PC | preserve candidate state and $`Z_{4,a}`$ only under exact shared carrier, $`K_4`$, geometry-profile, writer, $`\tau_{\mathrm{PC}}`$, norm, and domain identity | add immediate timing, re-admit the accepted composite carrier/root domain, and receipt the timing change |
| CI+PC $`\rightarrow`$ PC | preserve candidate state and $`Z_{4,a}`$; remove the immediate path, equivalently entering the $`\rho_{\mathrm{inst}}=0`$ timing identity | re-admit the fixed-$`h`$ PC profile and receipt removal of same-beat immediate timing |
| A $`\rightarrow`$ C | preserve $`C`$; archive or drop $`W_A`$ and A-specific $`Z_{4,A}`$; initialize target $`Z_{4,C}=0`$ if a persistent C target is requested; rederive Candidate C surfaces | explicit direction-specific loss receipt; target selector, Hodge, current, and optional carrier readmission |
| C $`\rightarrow`$ A | preserve $`C`$; initialize $`W_A`$ through the declared graph-generic history-free A initializer; initialize target $`Z_{4,A}=0`$ if a persistent A target is requested | target positive-$`W_A`$, current, geometry, and optional carrier readmission; receipt that no A history was fabricated |

A migration need not be an isomorphism. A-to-C is admitted as explicitly lossy. C-to-A is admitted as history-free. In both directions, current and reset baselines follow the same target initialization and loss policy.

These are design-level migration classes. The reference-pass policy in §12.6
selects the C→A producer. The [initializer runtime review](https://github.com/urosj/graph-reflexive-coherence/blob/89055aec9357b3263c60047f0bf2fa54c7255039/implementation/phase-9-grcv4/tranche-7/P9-7.2a-InitializerRuntimeReview.md)
accepts all seven migration classes on their declared fixtures, including positive
current/reset migration through all five A realizations. Earlier negative C→A
tests retain their original role as rejection controls.

Changing any of the following requires migration rather than in-place edit:

```text
H_profile
K4_base
tau_PC
rho_inst
carrier norm or domain
writer identity
RG extension completion
Candidate C selector policy
Candidate C baseline/reference-field policy
Candidate A W policy
solver or root-selection identity
context-contract schema, units, representation, or semantics
Q_target lifecycle rule
```

The current value of an unchanged context contract is not on this list. It remains declared input followed by refresh and readmission.



#### 12.5.1 Successful-commit receipt parents

The [accepted P9-4.9.2 authority](https://github.com/urosj/graph-reflexive-coherence/blob/89055aec9357b3263c60047f0bf2fa54c7255039/implementation/investigations/grc9v4-constitutive-design/decisions/P9ReceiptParentAuthority.json)
adds `P9-EC-RECEIPT-PARENT-CHAIN`, `P9-EC-RECEIPT-PARENT-ADMISSION` and
`P9-EC-RECEIPT-PARENT-CEILING` under `P9-4.9.2-CL-N-001`. These close an
absent parent-selection contract; they do not retroactively enlarge D10.2 or
D11 authority.

Under `grcv4-previous-successful-primary-v1`, partition the persistent ledger
by the ordered `emitted_receipt_ids` of successful commits. Each nonempty
group has exactly one operation primary, first, and receipt IDs are unique
within that ledger. Every receipt in group $`k`$, including auxiliaries, has:

```math
\operatorname{parents}(r)=
\begin{cases}
(), & k=0,\\
(\operatorname{primary}(k-1)), & k>0.
\end{cases}
```

The order is successful commit order, not clock or step index. Ordinary
steps (including zero-duration successes), reset, rebase, profile migration
and topology events all use this rule. Crossings preserve the ledger prefix.
Failure, observation, snapshot/save/load, duplication and lawful unreceipted
`set_state` do not advance the head. Caller overrides, intra-commit parents,
and multiple parents are forbidden.

Before publication or restoration becomes observable, the lifecycle owner
checks the full partition, primary kinds, content identities, commit
backlinks, and every primary/auxiliary parent. Missing, skipped, foreign,
forward, self, cyclic, duplicate, nonprimary or extra parents reject.
Content-only receipt construction or comparison is not lineage validation.

Parent edges strictly decrease commit rank, proving a finite DAG, **not**
authenticated uninterrupted history. In particular, unreceipted assignment
can make a later source differ from the prior target; no equality or
fabricated assignment receipt is required. A coherently rewritten valid
chain may pass structural admission. Duplicates and shared-prefix forks
retain content IDs; retained run hashes supply external provenance, not
signatures.

Parent-policy changes may change receipt, commit and lifecycle IDs and their
descendants, but not scientific, reset or event preimages for the same
scientific operation. Snapshot admission must declare its versioned parent
policy and specification release; no implicit legacy conversion or rehashing
is permitted. Historical executions keep their original identities.
This generic structural authority does not by itself establish public-facade,
other-profile, GRC9V4, or G2 conformance.

### 12.6 Graph-generic Candidate A history-free initializer

Candidate A requires positive edge mobility on the target graph. When a migration or topology event enters an A profile without an admitted map that preserves source A history, the target may not copy unmatched edge values, reinterpret source arrays under target indexing, or infer missing history from stable identifiers alone.

The inherited graph-generic target-initializer role is denoted

```math
I_A^{\mathrm{GRC}}.
```

It is a **history-free target construction**, not history transport or native
formation. D10.2 supplies the role, differential/functional ingredients and
lifecycle obligations, but does not select a reference-current producer. The
[accepted P9 design](https://github.com/urosj/graph-reflexive-coherence/blob/89055aec9357b3263c60047f0bf2fa54c7255039/implementation/investigations/grc9v4-constitutive-design/decisions/P9CandidateAInitializerReferencePassProposal.md)
and [structured successor](https://github.com/urosj/graph-reflexive-coherence/blob/89055aec9357b3263c60047f0bf2fa54c7255039/implementation/investigations/grc9v4-constitutive-design/decisions/P9CandidateAInitializerReferencePassAuthority.json)
now select `grcv4-a-target-reference-pass-v1`. This is new optional Candidate A
construction authority, not an extraction of an already fixed D10 law.

#### 12.6.1 Target-only inputs and one reference pass

One invocation consumes the declared target graph, orientation, boundary,
complete profile, context, authoritative target $`C`$, and reconstructible
differential and site-potential recipes. Frames, reference weights, units and
regularization are identity-bound before construction. Rebuild $`D(C)`$ from
those inputs, never from cached descriptors, source $`W/Z`$, source current or
source-realization solver outputs. The differential recipe cannot depend on
the auxiliary or final $`W`$ being constructed. Fixed reference weights and
$`H_{0,\mathrm{ref}},H_{1,\mathrm{ref}}`$ remain distinct from Candidate A mobility.

Let $`B`$ have $`+1`$ at the oriented tail and $`-1`$ at the head, with $`d_0=B^\top`$.
All coordinates use the declared target order. For $`e=(u,v)`$, define

```math
E_e(C)=-\frac{\alpha}{2}(C_u+C_v)
-\frac{\beta}{2}\lVert D_u(C)-D_v(C)\rVert^2,
\qquad
W_e^{\mathrm{base}}=G_{W,e}(C,0)
=\max\!\left(W_{\mathrm{floor}},\exp E_e(C)\right).
```

At reference geometry, use this auxiliary conductance as the selected
initializer-stage operand of the existing potential and baseline arithmetic:

```math
s_i=V'_{\mathrm{site}}(C_i;U),\qquad
\Phi^{\mathrm{base}}
=\kappa_c B\operatorname{Diag}(W^{\mathrm{base}})B^\top C-s,
```

```math
J_{\mathrm{ref}}
=-\eta\operatorname{Diag}(W^{\mathrm{base}})B^\top\Phi^{\mathrm{base}}.
```

Then recompute the **full original conductance law**:

```math
W_{A,e}^{\mathrm{init}}=G_{W,e}(C,J_{\mathrm{ref}})
=\max\!\left(W_{\mathrm{floor}},
\exp\!\left[E_e(C)-\frac{\gamma}{2}J_{\mathrm{ref},e}^{2}\right]\right).
```

```text
target C and fixed target recipes
  -> fresh D(C)
  -> auxiliary W_base = G_W(C, 0)
  -> reference potential and baseline J_ref
  -> full G_W(C, J_ref)
  -> provisional W_A_init
  -> final whole-target readmission and atomic lifecycle publication
```

Exactly one pass is selected: no bootstrap iteration, root search, implicit
fixed point or additional ordinary beat. The auxiliary zero is a declared
current operand of $`G_W(C,0)`$; it does not set the computed $`J_{\mathrm{ref}}`$
or final $`\gamma`$ channel to zero. The reference-relative geometry increment
vanishes at $`h_{\mathrm{ref}}`$, not because a geometry gain is disabled. Final
target readmission uses the actual geometry, gains and realization. Initialized
$`W`$ need not be reference-neutral or reproduce itself under a new baseline
evaluation using that final $`W`$.

The auxiliary stage must admit its prescribed arithmetic, **not** a full
total-current/Read-Back solve or a retained-state realization chart. Constructing
`CandidateACurrent` at $`W^{\mathrm{base}}`$ merely to obtain its baseline would
add an unauthorized admission prerequisite. Only the final initialized target
receives whole-target readmission.

The finite-real construction requires finite admitted differential/site outputs
and parameters, with $`\eta,W_{\mathrm{floor}}>0`$; it does not guarantee binary64
representability or complete target admission. Parallel edges contribute
separately; self-loops have zero incidence and reference flux but retain both
endpoint occurrences in $`E_e`$; isolates acquire no artificial transport.
Previously unsupported graphs remain unsupported. Permutation and signed
reorientation preserve the declared coordinate laws. Descriptor-frame covariance
requires the admitted comparable/isometric frame contract; it is not a universal
bitwise floating-point rotation guarantee. Conditional on identical target
inputs, changing discarded source history cannot change numerical $`W`$.

#### 12.6.2 Numerical scope and identity

The accepted numerical recipe is `grcv4-a-reference-pass-binary64-v1` and the
history policy is `candidate_a_target_reference_pass_initialization_log_history_v1`.
These identifiers name the numerical recipe and history policy. Executable
support is bound to the declared fixtures and retains unit-vertex pairing, admitted boundary/normalization, identity-bound
host-frame WLS and the declared zero-derivative site potential. General equations
do not supply arbitrary differential, quadrature or site implementations.

The staging preserves the following rounding boundaries:

1. Validate typed finite inputs and the existing nonnegative-resource domain;
   rebuild target gradients using the existing exact-input WLS/output-rounding
   recipe. Unknown recipes reject.
2. For auxiliary $`G_W`$, accumulate the combined exponent exactly from binary64
   coefficients/resources and rounded descriptors, round once, then use the
   existing `math.exp` and positive floor, including its far-negative floor branch.
3. Round each $`\eta W_e^{\mathrm{base}}`$ once to binary64, nearest/ties-to-even.
   Nonfinite or nonpositive mobility, including underflow to zero, rejects;
   there is no extra mobility floor.
4. Accumulate each full potential component exactly from rounded auxiliary $`W`$
   and declared $`C,\kappa_c,s`$, then round once. No edgewise partial rounding or
   initializer-specific gauge projection is added.
5. From the rounded potential and mobility, accumulate each incidence difference
   and mobility product exactly, then round the flux once. Retain subnormals;
   signed potential/flux underflow may yield canonical positive zero, unlike
   strictly positive mobility.
6. For final $`G_W`$, combine the **original unfloored** $`\alpha/\beta`$ channels
   and computed rounded $`J_{\mathrm{ref}}`$ channel before one exponent rounding.
   Do not add to an already-rounded $`E`$, use $`\log W^{\mathrm{base}}`$, or multiply
   floored $`W^{\mathrm{base}}`$ by a current factor. Validate final positive finite
   $`W`$ and mobility before returning provisional construction.

Intermediate potential/flux/exponential range failures reject at their actual
stage even if a later symbolic combination could be finite. No clipping,
log-domain substitution or fallback flux is permitted. Existing platform
`math.exp` is not a new cross-platform correctly rounded guarantee; reproducible
execution must retain source/environment and exact input/output identities.

Static policy/recipe identity precedes complete target profile identity, then
current/reset invocation records, then migration evidence. Each invocation
binds role, complete target inputs, recipe preimages, policy/numerical identities
and resulting $`W`$; retained derived intermediates must be recomputed on import.
Matching values or a caller-claimed policy ID cannot authenticate production.
The output-bearing record cannot be an input to its own profile identity.
The closed payload/codec and release applicability remain V4 specification work
before implementation. Old explicit-flux records and snapshots keep their
identities and meanings; no new persistent coordinate or global registry is added.

#### 12.6.3 Current/reset construction and final admission

Apply the same producer separately to current and reset target inputs. Preserve
both $`C`$ vectors, charge target and clock for same-graph C→A; never copy current
$`W`$ to reset. Identical operands nevertheless produce identical numerical
outputs despite different record roles. A reset-only failure must arise from
actual reset construction/admission, not fabricated unequal supplied fluxes.

Source C has no A history to preserve or lose. Receipt the history-free A-$`W`$
construction separately from any archived/dropped C persistent carrier. Initialize
the complete target A carrier to canonical zero where required for both states;
never reinterpret C-$`Z`$ as A-$`Z`$. Existing owners readmit the complete target
for OS, CI, PC, CI+PC or RG2b. RG2b state/section admission does not certify another
beat's entry domain. Keep target PC/CI/RG2b charts fixed: reject an out-of-domain
output rather than recentering, enlarging or substituting the requested chart.

Construction performs no continuity, resource repair, clock advance, ordinary
$`W`$ write, carrier write or formation beat. Publish both states, references,
archives, ordered receipts and commit identity atomically after all checks.
Restoration recomputes archived crossing inputs and initialized endpoints, not
a fictitious initializer constraint on subsequently ordinarily evolved $`W`$.
Typed domain/range/readmission failures keep their stage and disposition;
unexpected programmer exceptions propagate. Existing F1/F2 consistency checks
for known/archived and repeated identities, lawful unreceipted assignment and
the external-history trust ceiling remain intact.

#### 12.6.4 Design closure and implementation evidence

The [initializer runtime review](https://github.com/urosj/graph-reflexive-coherence/blob/89055aec9357b3263c60047f0bf2fa54c7255039/implementation/phase-9-grcv4/tranche-7/P9-7.2a-InitializerRuntimeReview.md)
records separate specification and implementation acceptances and the aggregate
P9-7.2a acceptance on 2026-09-11. The bounded migration evidence includes
nontrivial graphs with active descriptor/current channels and both gamma signs,
graph/order controls, source-history independence, floor, cancellation, rounding,
subnormal and overflow pressure, separate/equal current-reset inputs, fixed-chart
rejection, rollback, restoration and admitted continuation. The original
25/17-test migration records are not relabeled as this new producer's execution.

One architectural regression is especially important: with one edge,
$`C=(1,0)`$, $`\eta=1/2`$, $`\kappa_c=1`$, zero site derivative, $`\alpha=\beta=0`$,
$`\gamma=2\log2`$, $`W_{\mathrm{floor}}=1/4`$, $`\chi_A=1`$, $`\zeta_A=3`$, the pass
gives $`W^{\mathrm{base}}=1`$, $`J_{\mathrm{ref}}=-1`$ and $`W_A^{\mathrm{init}}=1/2`$.
A full auxiliary current would have $`q_A=1/3`$ and denominator $`1-3q_A=0`$;
the final reference block instead has $`J_{0,A}=-1/4`$,
$`\widehat W_A=2^{-1/16}>1/2`$, $`q_A<0`$ and $`1-3q_A>1`$.
Auxiliary total-current singularity therefore must not become initializer
failure. The runtime review verifies the producer and final target admission
on this regression and records the separate multigraph, active-channel and
five-realization tests.

The generic initializer preserves three boundaries.

First, a successful construction followed by complete target readmission supplies
a lawful target A state, not native A formation. Provisional positive $`W`$ alone
does not prove successful migration or conformance.

Second, it does not claim to preserve source-profile A history. A target value may be mathematically similar to one that ordinary dynamics could produce, but the receipt continues to identify the crossing as history-free.

Third, it does not import the GRC9 row/column chart, fixed row-basis differential backend, or exact GRC9V3 base-conductance reconstruction into graph-generic GRC-v4. The exact specialization binding

```text
I_A^GRC9V3
  = exact GRC9V3 base-conductance reconstruction
```

belongs to Appendix A. It is used only when the target profile deliberately requires exact GRC9V3-compatible initialization.

### 12.7 Typed topology events and whole-lifecycle continuation

A topology event changes the graph or another load-bearing graph-space contract. It is not an ordinary beat, a profile-local solver retry, or an array resize. It is a typed source-to-target lifecycle morphism followed by target reconstruction and readmission.

Write the event schematically as

```math
\mathcal E_{-\rightarrow +}:
\bigl(
\mathfrak X^-,
\mathcal G^-,
p^-,
U^-
\bigr)
\longrightarrow
\bigl(
\mathfrak X^+,
\mathcal G^+,
p^+,
U^+
\bigr).
```

The event maps the lifecycle tuple as one atomic object:

```math
\mathfrak X^-
=
\bigl(
X_{\mathrm{current}}^-,
X_{\mathrm{reset}}^-,
Q_{\mathrm{target}}^-
\bigr)
\longrightarrow
\mathfrak X^+
=
\bigl(
X_{\mathrm{current}}^+,
X_{\mathrm{reset}}^+,
Q_{\mathrm{target}}^+
\bigr).
```

Mapping only the visible current state is inadmissible because reset could later resurrect an obsolete graph, profile, resource distribution, or history state.

#### 12.7.1 Resource and charge part

The resource part is the accepted typed event equation already established in §4.7:

```math
C^+
=
T_{C,\mathrm{evt}}C^-
+
\Delta C_{\mathrm{event}},
```

with conservative transport condition

```math
\varpi_+^\top T_{C,\mathrm{evt}}
=
\varpi_-^\top,
```

receipt

```math
\Delta Q_{\mathrm{event}}
=
\varpi_+^\top C^+
-
\varpi_-^\top C^-,
```

and target update

```math
Q_{\mathrm{target}}^+
=
Q_{\mathrm{target}}^-
+
\Delta Q_{\mathrm{event}}
=
\varpi_+^\top C^+.
```

The same resource-map and target-update policy is applied to the current and reset resource states. The event receipt records the actual resource increment. A scalar charge receipt cannot replace the target resource-coordinate map.

#### 12.7.2 Candidate A edge history

For an A target, $`W_A^+`$ is supplied only by one of three accepted routes:

1. exact old-edge lineage together with an admitted positive target initializer for the remaining target edges;
2. another admitted full-target edge-history policy; or
3. explicit full-target history loss, archive/drop as declared, and history-free target initialization with a loss receipt.

The selected policy is identity-bearing and is fixed before target construction; the event may not switch policies after observing target admission.

A history map must declare source and target edge identities, units, positivity, floor, covariance, multiplicity or split/merge semantics, bounds, target profile compatibility, and the corresponding reset-state map. Stable names or equal array lengths do not supply these semantics.

When no such policy is admitted, the event does not guess. It fails closed rather than fabricating target history.

#### 12.7.3 Candidate C derived surfaces

Candidate C has no independent selector, sector, Hodge, or Read-Back history payload to transport. After $`C^+`$ is admitted on the target graph, the target profile rederives:

```text
target graph, C_plus, and exact target W_C,tr map
  -> target selector
  -> target selected sector T_C
  -> target Hodge package
  -> target Phi_0,C and J_0,C
  -> target pre/reference-to-selected one-form identification
  -> target resolvent and Read-Back surfaces
  -> target current and geometry admission surfaces.
```

Source eigenvectors, projector arrays, $`T_C`$, Hodge matrices, resolvent caches, and solver roots are not copied as causal history. The exact target $`W_{C,\mathrm{tr}}`$ map must be supplied by the target complete profile before reconstruction; it is not obtained by implicit copying, array resizing, interpolation, or treatment as retained history. A missing, duplicate, unmatched, nonpositive, or nonfinite entry rejects the event before commit. If the target selector, Hodge construction, baseline, or current is not admitted, the event fails closed rather than preserving a source-derived object under an incompatible target graph. This lifecycle closure is governed by `D11-C-EC-C-J0-LIFECYCLE`.

#### 12.7.4 Persistent $`K_4`$ history

For PC and CI+PC profiles, the event must separately map the authoritative persistent carrier:

```math
L_{K4,\mathrm{evt}}:
\mathcal K_4(\mathcal G^-)
\longrightarrow
\mathcal K_4(\mathcal G^+).
```

When an admitted map exists,

```math
Z_{4,a}^+
=
L_{K4,\mathrm{evt}}
\bigl(Z_{4,a}^-\bigr).
```

The map must be deterministic, bounded on the declared carrier domains, covariant under source and target graph representations, compatible with the target symmetry/positivity and $`K_4`$ type, and applied consistently to current and reset carrier state.

A factorization such as

```math
Z_{4,a}^+
=
L_1 Z_{4,a}^- L_1^*,
```

is lawful only when the source/target one-form pairing, the adjoint $`L_1^*`$, dimensions, orientation action, and target carrier domain are explicitly declared. Matrix multiplication that happens to type-check numerically is not sufficient lineage.

When no lawful $`L_{K4,\mathrm{evt}}`$ exists, the source carrier is archived or dropped, the target carrier is initialized to canonical zero,

```math
Z_{4,a}^+=0,
```

and the receipt records `structural_history_lost_at_event`. This is an admitted lossy continuation, not native release and not evidence that source history was irrelevant.

#### 12.7.5 Realization reconstruction and target readmission

After authoritative target coordinates have been mapped or initialized, the target realization reconstructs its required derived surfaces:

- CI and CI+PC reconstruct the target joint-root problem and branch/domain contract;
- OS reconstructs the target predictor, geometry, corrector, and split-residual surfaces;
- RG2b reconstructs the target extension-relative invariant section under the frozen target completion;
- PC reconstructs target geometry from the mapped or reset carrier;
- Candidate A reconstructs target differential and writer surfaces;
- Candidate C rederives its complete selected-sector/Hodge chain.
- Candidate C obtains the exact target $`W_{C,\mathrm{tr}}`$ map from the target complete profile before rebuilding $`\Phi_{0,C}`$ and $`J_{0,C}`$.

The event is then target-readmitted. Readmission precedes atomic commit and verifies target resource, charge, state, carrier, profile, context, geometry, current, solver, and lifecycle conditions.

The ordered event receipt binds at least:

```text
source graph and profile identity
target graph and profile identity
resource map and Delta_C_event
Delta_Q_event and Q_target update
current/reset transformation policy
Candidate A policy: old-edge lineage plus positive target initializer / another admitted full-target policy / explicit full-target history loss
persistent K4 history transport, archive, or reset
Candidate C target rederivation
RG2b or other realization reconstruction
information-loss classification
target readmission result
```

Only an admitted target state and complete receipt commit. A failed or unsupported event commits nothing.

#### 12.7.6 GRC9V4 saturated-expansion specialization

The graph-generic event contract does not choose a nine-port allocation. Appendix A binds the enabled GRC9V4 saturated event to `grc9v4_axis_preserving_chiral_same_port_expansion_v1`. That specialization reserves all old boundary endpoints first, constructs a collision-free same-port chiral tree, applies one typed current/reset resource map, supplies Candidate C's complete target $`W_{C,\mathrm{tr}}`$ map, maps or loss-receipts Candidate A and persistent $`K_4`$ history, reconstructs every target realization, and commits only after target readmission.

The unchanged legacy saturated port-$`5`$ rule does not define a unique target. Exact disabled compatibility is therefore limited to the domain where legacy authority is defined; the conflicting saturated event returns `legacy_expansion_target_undefined` and commits no mutation. It is never repaired by executing the enabled V4 rule under a V3 label. These boundaries are governed by `D11-G9-EC-LIFECYCLE-READMISSION` and `D11-G9-EC-LEGACY-DEFINED-DOMAIN` under `D11-G9-CL-N-001`.

### 12.8 History preservation, history loss, and the continuation boundary

The lifecycle contract permits history to survive a crossing only when the crossing supplies the semantics of that survival. “The target contains some corresponding bytes” is not enough.

A history-preservation claim requires, at minimum:

- a typed source history object and target history object;
- an admitted source-to-target map;
- source/target graph and profile lineage;
- deterministic and covariant transport;
- preservation of the relevant positivity, symmetry, units, normalization, and domain;
- consistent transformation of current and reset history;
- target causal use under the target profile;
- a receipt stating what was preserved, transformed, coarsened, split, merged, or lost;
- successful target readmission.

These requirements apply separately to Candidate A mobility history and persistent $`K_4`$ history. Candidate C’s selector and Hodge surfaces are rederived and therefore are not evidence of transported history merely because a target surface resembles a source surface.

The accepted negative boundary is:

> Generic lossless history preservation across topology change is not canonically definable without sufficient typed lineage.

This is not an unresolved request to invent a universal interpolation. It is a prohibition on claiming losslessness where the substrate does not provide a canonical causal map. The lawful alternatives are:

- exact typed transport;
- bounded partial transport with explicit information-loss receipt;
- archive;
- target reconstruction;
- canonical reset;
- rejection.

Loss may be direction-specific. A coarsening may retain an aggregate while destroying distinctions required for a later split. An A-to-C migration may preserve $`C`$ while discarding $`W_A`$. A C-to-A migration may construct lawful target mobility without recovering A history. PC-to-nonhistory may preserve candidate state while dropping $`Z_4`$. The receipt must describe the actual ordered crossing rather than infer reversibility from endpoint support.

A valid lifecycle continuation also does not establish analytical continuation in the sense of the continuation spectrum. Lifecycle continuation says that the target scientific identity follows from an admitted typed map and readmission. It does not provide:

- a formed smooth branch;
- a classical complete-step derivative across the event;
- a structural Hessian;
- temporal multipliers;
- Read-Back derivative modes;
- a spectral identification across changing graph spaces;
- stability or adiabaticity.

Those stronger analysis claims require the exact operator, metric, regularity, and branch assumptions identified in Section 13. They cannot be inferred from successful serialization, migration, or event transport.

### 12.9 Disablement, history drop, reset, native release, and GRC9V3 reduction

Several operations can remove or suppress a historical effect, but they are not interchangeable.

| Operation | What changes | Scientific interpretation |
|---|---|---|
| Read off | set the accepted explicit read gate to zero while preserving the declared state and direct baseline | ablates explicit Read-Back only |
| Causal gain off | remove the accepted coupling of the read contribution to authoritative current/structure | preserves any diagnostic read surface unless separately disabled |
| Writer off | prevent the declared retained/history writer from advancing after an otherwise matched valid beat | intervention on write-back, not carrier neutralization |
| Carrier neutralization | replace the retained package by its preregistered neutral reference under a lawful matched-state intervention | removes retained relation/history under the declared control |
| History drop in migration/event | archive or discard source history because the target lacks an admitted preserving map | explicit information loss, not native release |
| Canonical target reset | initialize a target history coordinate to its declared zero or history-free state | target construction, not evidence about source decay |
| Administrative reset | restore the transformed lifecycle reset baseline | restoration operation, not native release |
| Native release | ordinary admitted dynamics reduce retained content under the profile’s own release law after the forming driver is absent | dynamical release claim, requiring its own evidence |
| Disabled V4 compatibility profile | apply the exact GRC9V4-to-GRC9V3 transition, state, observable, and lifecycle reduction | specialization-level legacy compatibility |

This separation prevents a successful history drop or reset from being reported as a release mechanism. It also prevents read-off from being treated as state reduction and prevents a writer-off probe from being treated as an exact legacy profile.

The exact disabled reduction is owned by the GRC9V4 specialization. For each of the ten current complete profiles, it has four independent surfaces:

1. transition reduction;
2. authoritative-state reduction;
3. observable reduction;
4. lifecycle reduction.

Thus the specialization contains

```math
10\ \text{profiles}
\times
4\ \text{surfaces}
=
40\ \text{independent contracts}.
```

Passing one surface does not imply another. In particular, exact transition equality does not prove state equality, observable equality, snapshot compatibility, reset compatibility, event compatibility, or serializer compatibility.

The graph-generic main text therefore states only the lifecycle requirement that disablement is profile-scoped and surface-complete. Appendix A supplies the GRC9-specific equations, target identities, exact GRC9V3 Candidate A initializer binding, and the full 40-row matrix.

### 12.10 Lifecycle claim ceiling

Sections 12.1–12.9 establish the accepted graph-generic lifecycle design for the current profile population:

- lifecycle identity as current state, reset state, charge target, graph, context contract, complete profile, and declared authoritative history;
- snapshots that serialize semantic authority rather than transient solver or cache state;
- reset to the construction baseline transformed through all admitted lifecycle morphisms;
- `set_state()` without silent target or reset rebasing;
- deep duplication and scientific replay;
- covariant representation changes distinct from physical changes;
- same-contract context values distinct from context-contract migration;
- runtime-valid nonsmooth regime changes distinct from classical smooth continuation;
- ordered typed profile migrations with direction-specific loss receipts;
- a graph-generic history-free Candidate A initializer;
- whole-tuple topology events with resource and charge accounting;
- typed Candidate A and persistent-$`K_4`$ history transport or explicit loss;
- Candidate C target rederivation rather than hidden history copying;
- exact target-profile supply and lifecycle validation of Candidate C's $`W_{C,\mathrm{tr}}`$ reference map;
- target-profile readmission before one atomic commit;
- exact separation of disablement, history loss, reset, and native release;
- GRC9V3 exact disabled compatibility retained as specialization content on the domain where unchanged legacy authority defines a unique target.

They do not establish:

- runtime implementation or serializer conformance;
- cross-platform bitwise replay;
- runtime-reached native formation, retention, release, or replay;
- generic lossless history transport without typed lineage;
- canonical inversion of lossy migration or coarsening;
- successful support for every topology event merely because unsupported events fail closed;
- smooth differentiability across selector, floor, profile, context-contract, or topology boundaries;
- continuation-spectrum identity across lifecycle events;
- structural or temporal stability;
- endpoint hysteresis or physical-channel attribution;
- exact GRC9V3 compatibility in the graph-generic layer.

After the bounded D11-C lifecycle completion and D11-G9 port-allocation closure, these limits are accepted claim boundaries rather than missing lifecycle equations. Sections 11–12 expose no additional contradiction that requires another successor investigation.

---

[Continue to §§13–14. Continuation analysis, inheritance, and nine-port reduction](13-14-analysis-and-inheritance.md).
