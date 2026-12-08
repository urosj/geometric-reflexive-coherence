[GRC-v4 · Contents](../2026-11-GRC-V4.md#contents)

## Appendix B. Normative Notation and Type Table

Appendix B consolidates notation already used in the main paper and Appendix A. It does not create a new universal state tuple. “Serialized” means included directly or by an identity/digest sufficient for deterministic reconstruction under the accepted lifecycle contract; it does not confer causal authority by itself.

| Symbol | Space or type | Authority class | Writer | Reader | Serialization status | Profile scope | Source object |
|---|---|---|---|---|---|---|---|
| $`\mathcal G=(V,E)`$ | Finite oriented graph | Substrate/lifecycle identity | Typed graph event or construction | All profiles | Serialized graph identity | GRC-v4 common | `CORE-INCIDENCE-CONTINUITY`, `L-TOPOLOGY-EVENT` |
| $`\Gamma=(V,E,\sigma)`$ | Nine-port graph | GRC9 substrate/lifecycle identity | GRC9 construction or mechanical event | All GRC9V4 profiles | Serialized with endpoint ports | GRC9V4 only | `GRC9-ORDERED-PORTS` |
| $`\sigma(e)=((i,r),(j,s))`$ | Endpoint-port incidence label | Derived from/part of port-graph identity | Port-graph construction/event | GRC9 adjacency, row/column backend | Serialized | GRC9V4 only | `GRC9-ORDERED-PORTS` |
| $`r\leftrightarrow(a,b)`$ | Port-to-row/column chart coordinate | Fixed specialization convention | None during ordinary beat | Differential, expansion, coarse-graining | Serialized by chart identity | GRC9V4 only | `GRC9-ROW-COLUMN-CHART` |
| $`\epsilon`$ | Module chirality in $`\{-1,+1\}`$ | GRC9V4 event identity | Event declaration | Primary spine, rotor, covariance, digest | Serialized/digest-bound | Enabled GRC9V4 expansion | `GRC9-EXPANSION-CHIRAL-SAME-PORT-SPINE` |
| $`\phi`$ / `growth_phase` | `none` for zero remainder; otherwise one of three branch phases | Conditional GRC9V4 event identity | Event declaration | Remainder allocation, covariance, digest | Serialized/digest-bound | Enabled GRC9V4 expansion | `GRC9-EXPANSION-GROWTH-PHASE` |
| $`w_{\mathrm{bond}}>0`$ | Fixed positive chart-neutral reference seed for every new internal edge | GRC9V4 event/profile identity; not candidate history | Event declaration | Target reference-edge construction | Serialized/digest-bound | Enabled GRC9V4 expansion | `GRC9-EXPANSION-BOND-SEED` |
| `grc-event-sha256:<64-lowercase-hex-digits>` | Canonical event ID type | GRC9V4 event identity | Digest of the accepted event payload | Node/edge role IDs, receipts, replay | Serialized/digest-bound | Enabled GRC9V4 expansion | `GRC9-EXPANSION-SOURCE-ADMISSION` |
| `<event-id>/core`, `<event-id>/satellite/<b>`, `<event-id>/extra/<b>/<ordinal>` | Canonical node-role ID grammar | Derived stable event identity | Canonical allocator | Target node construction and replay | Serialized/reconstructible from event | Enabled GRC9V4 expansion | `GRC9-EXPANSION-SOURCE-ADMISSION` |
| `<event-id>/internal/<b>`, `<event-id>/internal/extra/<b>/<ordinal>` | Canonical internal-edge-role ID grammar | Derived stable event identity | Canonical allocator | Target edge construction and replay | Serialized/reconstructible from event | Enabled GRC9V4 expansion | `GRC9-EXPANSION-SOURCE-ADMISSION` |
| `module_chirality_required`, `module_growth_phase_required`, `reject_noncanonical_inactive_growth_phase` | Named precommit event-failure dispositions | GRC9V4 specialization contract | Chirality/phase admission gate | Failure receipt and atomicity | Serialized in failed-event receipt | Enabled GRC9V4 expansion | `GRC9-EXPANSION-CHIRAL-SAME-PORT-SPINE`, `GRC9-EXPANSION-GROWTH-PHASE` |
| $`\mathcal D_{\mathrm{V3,defined}}`$ | Domain of source states for which unchanged legacy authority determines one unique target | Disabled-compatibility domain | Unchanged legacy dispatch | Disabled event admission | Bound by compatibility profile | Disabled GRC9V3 branch | `GRC9-LEGACY-EXPANSION-DEFICIENCY` |
| `legacy_expansion_target_undefined` | Mutation-free disabled-event failure disposition outside $`\mathcal D_{\mathrm{V3,defined}}`$ | GRC9V4 compatibility boundary | Exact legacy-domain check | Failure receipt and atomicity | Serialized in failed-event receipt | Disabled GRC9V3 branch | `GRC9-LEGACY-EXPANSION-DEFICIENCY` |
| $`B`$ | Oriented incidence $`\mathbb R^E\to\mathbb R^V`$ | Derived from graph identity; load-bearing | Graph construction/event | Potential differences, continuity, Hodge operators | Reconstructible from graph/orientation | GRC-v4 common | `CORE-INCIDENCE-CONTINUITY` |
| $`d_0:=B^\top`$ | Scalar-to-edge differential $`\mathbb R^V\to\mathbb R^E_{\mathrm{form}}`$ | Derived from graph identity; load-bearing | Graph construction/event | Candidate potentials and Hodge stiffness | Reconstructible from graph/orientation | GRC-v4 common | `CORE-INCIDENCE-CONTINUITY` |
| $`C`$ | Vertex scalar resource | Authoritative resource state | One continuity write or typed event map | Potential, selectors, writers, charge | Serialized in current/reset state | All profiles | `CORE-C-AUTHORITY` |
| $`\mu`$ | Positive graph measure | Profile/context identity | Construction or typed event | Reference $`H_0`$, quadrature/charge | Serialized or reproducibly bound | All profiles | `CORE-UNIT-MEASURE`, `GEOM-H1-FORM` |
| $`\varpi`$ | Charge covector in $`(\mathbb R^V)^*`$ | Profile/lifecycle identity | Construction or target event | Charge, tangent, event accounting | Serialized/bound by charge profile | All profiles | `CORE-GENERAL-CHARGE` |
| $`Q_\varpi(C)`$ | Scalar charge functional | Derived invariant value | None; changed only through actual resource path | Admission and budget validation | May be stored as receipt; reconstructible | All profiles | `CORE-GENERAL-CHARGE` |
| $`Q_{\mathrm{target}}`$ | Serialized lifecycle charge target | Authoritative lifecycle state | Initialization, admitted external/event update, typed migration | Admission, reset, commit validation | Serialized | All profiles | `L-SNAPSHOT-RESET`, `CORE-EXTERNAL-EVENT-CHARGE` |
| $`V_{Q,\varpi}`$ | Complete-state charge tangent | Analysis/structural domain | None | Structural and continuation analysis | Reconstructed | All profiles | `CORE-CHARGE-TANGENT` |
| $`\Pi_{Q,C,H_0}`$ | Structural $`C`$-sector charge projector | Analysis-only operator | None | Constrained structural variation | Reconstructed | All profiles | `CORE-STRUCTURAL-CHARGE-PROJECTOR` |
| $`p=(a,r,\Theta_p)`$ | Complete profile identity | Authoritative specification/lifecycle identity | Typed profile migration | State decoding, step selection, receipts | Serialized | All profiles | `L-PROFILE-GRAMMAR`, `SPEC-PROFILE-GRAMMAR` |
| $`\Theta_p`$ | Full identity-bearing profile contract | Specification/lifecycle identity | Typed successor or migration | All profile-local equations/domains | Serialized or digest-bound | All profiles | `SPEC-NORMALIZATION-UNITS-GAUGE-DOMAIN-SOLVER` |
| $`\mathfrak X=(X_{\mathrm{current}},X_{\mathrm{reset}},Q_{\mathrm{target}})`$ | Lifecycle tuple plus graph/context/profile identity | Authoritative lifecycle state | Ordinary atomic commit, reset, migration, event | Snapshot, restore, reset, event/migration | Serialized | All profiles | `L-SNAPSHOT-RESET`, D9 lifecycle registry |
| $`W`$ | Positive scalar edge mobility | Stage/profile dependent | Inherited reconstruction or candidate writer | Baseline potential-flow channel | May be stored; authority profile-dependent | GRC-v4 common interface | `BASE-SCALAR-MOBILITY` |
| $`W_A`$ | Positive edge mobility | Authoritative nonresource state | Candidate A logarithmic writer/event map | A baseline mobility, relation, current, writer | Serialized in A current/reset state | Candidate A | `A-STATE-REDUCTION`, `A-RETAINED-WRITER` |
| $`E_{\mathrm{stable}}`$ | Stable unoriented live-edge identities bound by the complete profile | Profile/reference index domain | Graph/profile construction or typed event | $`W_{C,\mathrm{tr}}`$ domain and exact target validation | Serialized/bound by graph and profile identity | Candidate C | `C-BASELINE-TRANSPORT-REFERENCE` |
| $`W_{C,\mathrm{tr}}`$ | Positive scalar map on live stable unoriented edge IDs | Profile/reference context; not Candidate C state | Construction or typed target complete-profile event | Separate $`E_H`$ and $`E_M`$ constructors | Exact map and profile digest serialized | Candidate C | `C-BASELINE-TRANSPORT-REFERENCE` |
| $`\widehat W_A`$ | Instantaneous A reference mobility | Derived pre-read surface | Reconstructed from current $`C,J_{0,A}`$ | A contrast $`q_A`$ | Not independent; reconstructible | Candidate A | `A-WHAT` |
| $`q_A`$ | A retained/reference contrast | Derived Read-Back surface | Reconstructed | A read-current closure | Not independent; reconstructible | Candidate A | `A-DIRECTIONAL-CONTRAST` |
| $`W_{\mathrm{drv},A}`$ | Post-continuity A writer target | Derived write target | Reconstructed after resource validation | A retained writer | Not independent; reconstructible | Candidate A | `A-WRITER-TARGET` |
| $`\Phi`$ | Vertex potential | Derived stage surface | Reconstructed from $`C`$ and mobility | Potential-flow current | May be stored for exact restoration; no independent authority | All profiles | `BASE-POTENTIAL` |
| $`\Phi_{0,C}`$ | Candidate C retained-Hodge stiffness potential | Derived pre-read stage surface | Reconstructed from $`C,T_C,h,U`$ | $`J_{0,C}`$ | Not independent; stage-reconstructible | Candidate C | `C-BASELINE-POTENTIAL` |
| $`J_0`$ | Profile baseline physical current with explicit read gate off | Derived stage surface | Profile-local current construction | Total-current closure | Not independent; stage-reconstructible | All profiles | `BASE-POTENTIAL-FLOW`, candidate/realization contracts |
| $`J_{0,C}`$ | Candidate C direct baseline physical edge flux | Derived pre-read stage surface | $`-M_{4,C}d_0\Phi_{0,C}`$ | Candidate C total-current closure | Not independent; rebuilt at every declared geometry stage | Candidate C | `C-BASELINE-CURRENT` |
| $`j_{a,\mathrm{flux}}`$ | Explicit Read-Back contribution in physical flux coordinates | Derived same-beat surface | Candidate Read-Back operator | Total-current closure; structural lowering | Not independent | A/C profiles | `A-READ-CLOSURE`, `C-READ-BACK` |
| $`j_a^\flat`$ | Structural one-form read current | Derived same-beat structural surface | Lowering through $`G_J`$ and candidate identification | Structural source $`S_a`$ | Not independent | A/C profiles | `GEOM-GJ`, `C-HODGE-MAPS` |
| $`J_C`$ | Authoritative same-beat physical current | Same-beat current authority, not persistent state | Candidate/realization solve | Single continuity write and declared consequences | May be stored as output/receipt; no cross-beat authority | All profiles | `L-AUTHORITATIVE-CURRENT` |
| $`M_4`$ | Transport mobility on physical current space | Candidate-specific derived/authority map | Candidate profile | Current solve | Reconstructible from candidate state/profile | All profiles, candidate-specific | `GEOM-M4` |
| $`K`$ | Substrate-independent structural role | Core-theory role | Not a graph writer | Abstract $`K\mapsto g[K]`$ relation | Not a graph state | Core theory | `CORE-K-STRUCTURAL-ROLE` |
| $`K_4`$ | Graph-local symmetric bilinear structural object | Derived same-beat structural surface | Candidate structural source/realization composition | Geometry profile | Not authoritative in any current profile; PC serializes $`Z_{4,a}`$ separately | GRC-v4 common type | `GEOM-K4` |
| $`\Delta K_{4,a}=S_a`$ | Candidate-specific structural increment/source | Derived same-beat source | Candidate Read-Back and star assembly | CI/OS/RG/PC/CI+PC geometry/history | Not independent; reconstructible from declared state, stage, and profile | A/C profiles | `GEOM-ASSEMBLY` |
| $`H_0`$ | Positive vertex Hodge/Gram operator | Derived geometry/profile surface | Reference/profile geometry map | Charge projector, graph Hodge operators | Reconstructible from graph/profile | All profiles | `GEOM-H1-FORM` |
| $`H_{1,\mathrm{form}}`$ | Positive structural one-form Hodge/Gram operator | Derived geometry surface | Geometry profile | Flat/sharp and Hodge operators | Reconstructible; not transport state | All profiles | `GEOM-H1-FORM` |
| $`H_{0,\mathrm{pre}}:=H_0(h)`$ | Zero-form Hodge/Gram object at the current pre-read or trial geometry | Derived stage-labelled surface | Current realization geometry stage | Candidate C selector and retained Hodge package | Reconstructed at every declared stage; no stale cache authority | Candidate C | `C-SELECTOR`, `C-HODGE-MAPS`, `GEOM-H1-FORM` |
| $`B_{\mathrm{pre}}:=B`$ | Oriented incidence on the current fixed-graph stratum | Graph/profile identity; no independent writer | Current graph identity and orientation | Candidate C selector | Reconstructible from the current graph/orientation | Candidate C | `CORE-INCIDENCE-CONTINUITY`, `C-SELECTOR` |
| $`H_{1,\mathrm{form,pre}}:=H_{1,\mathrm{form}}(h)`$ | Current pre-read or trial-geometry Hodge surface; never a fixed historical reference | Derived stage surface | Current realization geometry stage | Candidate C selector and identification | Reconstructed at every declared stage; no stale cache authority | Candidate C | `C-HODGE-MAPS`, `GEOM-H1-FORM` |
| $`G_J`$ | Flux-to-form resistance/flat map | Derived geometry surface | Paired geometry profile | Lower/raise physical and structural currents | Reconstructible | All profiles | `GEOM-GJ` |
| $`\mathrm{boundary}_{\mathrm{ref}}`$ | Reference boundary component of the geometry package | Profile/context identity | Construction or typed graph event | Differential, geometry, and analysis domains | Serialized or reproducibly bound | All profiles | `GEOM-K4-TO-H4-TO-h4` |
| $`h_4`$ | Typed graph-Hodge geometry package | Derived same-beat or reconstructed surface | Geometry profile/realization | Current and selector/Hodge consumers | Not independent in current ten profiles | All profiles | `GEOM-K4-TO-H4-TO-h4` |
| $`P_M`$ | Basis-independent Candidate C selector | Derived operator | Functional calculus from authoritative $`C`$/geometry context | Selected sector and C chain | Not independently serialized | Candidate C | `C-SELECTOR` |
| $`T_C=P_M^\Delta C`$ | Selected Candidate C sector | Derived causal surface | Reconstructed after $`C`$ or geometry/context change | C Hodge modulation | Not independent | Candidate C | `C-SECTOR`, `C-AUTHORITY` |
| $`\mathsf D_C`$ | Positive diagonal C Hodge modulation | Derived operator | Reconstructed from $`T_C`$ | Candidate C $`H_{1,\mathrm{form},M}`$ | Not independent | Candidate C | `C-HODGE-MAPS` |
| $`I_{4M}`$ | Pre/reference-form-to-selected/retained-form identification | Derived typed operator | Reconstructed from Hodge package | C resolvent transport | Not independent | Candidate C | `C-HODGE-MAPS` |
| $`\Delta_{1,M}`$ | Candidate C one-form Hodge Laplacian | Derived operator | Reconstructed from $`B,H_{0,M},H_{1,\mathrm{form},M}`$ | Intrinsic C resolvent | Not independent | Candidate C | `C-HODGE-MAPS` |
| $`\widehat R_{C,M}`$ | Ungated intrinsic C resolvent | Derived operator | Reconstructed | Once-gated C Read-Back | Not independent | Candidate C | `C-READ-BACK` |
| $`Q_C=I_{4M}G_J`$ | Physical-flux to selected-form identification | Derived typed operator | Reconstructed | Physical C closure and conditioning | Not independent | Candidate C | `C-HODGE-MAPS`, post-v2 correction |
| $`C_a(h;X,U)`$ | Candidate-$`a`$ physical-current solution at fixed $`h`$ | Derived solver surface | Candidate-local fixed-$`h`$ solve | RG2b graph transform | Not independent | RG2b | `REAL-RG2B` |
| $`K_{X,a}`$ | Compact admitted base-state chart for candidate $`a`$ | Profile/domain contract | Profile declaration | PC/CI+PC boundedness checks | Serialized or digest-bound by profile | PC and CI+PC | `REAL-PC`, `REAL-CI-PC` |
| $`\mathcal H_{\mathrm{adm}}`$ | Admitted geometry class/domain | Profile/domain contract | Geometry-profile declaration | Geometry and current-solve admission | Serialized or digest-bound by profile | All geometry realizations | `GEOM-K4-TO-H4-TO-h4`, realization contracts |
| $`P_J`$ | Current-block tangent projection, $`P_J(\delta J,\delta h)=\delta J`$ | Analysis-only operator | None | Candidate C complete-step tangent | Reconstructed from root product coordinates | C analysis profiles | accepted D8-B analysis surface |
| $`Z_{4,a}`$ | Persistent $`K_4`$ history carrier | Authoritative nonresource realization state | PC or CI+PC scalar-ZOH writer/event map | Current/future geometry profile | Serialized in current/reset state | PC and CI+PC only | `REAL-PC`, `REAL-CI-PC` |
| $`\Gamma_a`$ | RG2b invariant section | Derived deterministic completion map | Frozen profile construction, not runtime writer | Reconstructed geometry | Identity/digest serialized; values not causal state | RG2b only | `REAL-RG2B` |
| $`T_{C,\mathrm{evt}}`$ | Source-to-target resource transport map | Typed event contract | Event declaration | Current/reset resource map | Receipt/identity bound | Topology events | `L-TOPOLOGY-EVENT` |
| $`\Delta C_{\mathrm{event}}`$ | Event resource increment in target vertex space | Typed event input | Event declaration | Actual resource-state event map and charge receipt | Serialized in event receipt | Topology events | `CORE-EXTERNAL-EVENT-CHARGE` |
| $`\Delta Q_{\mathrm{event}}`$ | Scalar event charge consequence | Derived/receipted lifecycle value | Computed from actual pre/post resource state | $`Q_{\mathrm{target}}`$ update | Serialized in event receipt | Topology events | `CORE-EXTERNAL-EVENT-CHARGE` |
| $`L_{K4,\mathrm{evt}}`$ | Typed source-to-target structural-history map | Event capability contract | Event declaration | Persistent carrier transport | Serialized/digest-bound when used | PC/CI+PC topology events | D9 topology-event contract |
| $`\mathbf g_i`$ | Three-row GRC9 gradient summary | Derived specialization surface | Fixed row-basis backend | GRC9V3 conductance, basin, spark diagnostics | May be stored; reconstructible | GRC9V4 only | `BASE-GRC9-ROW-BASIS-DIFFERENTIAL` |
| $`\widetilde H_i`$ | Signed diagonal row-basis Hessian summary | Derived specialization surface | Fixed row-basis backend and sign convention | Basin seed and baseline spark lane | May be stored; reconstructible | GRC9V4 only | `BASE-GRC9-ROW-BASIS-DIFFERENTIAL` |
| $`\mathbf J_i^{\mathrm{net}}`$ | Three-row net-flux summary | Derived specialization surface | Row aggregation of oriented edge flux | GRC9V3 diagnostics/tensor | May be stored; reconstructible | GRC9V4 only | `BASE-GRC9-ROW-BASIS-DIFFERENTIAL` |
| $`H_s^{(b)}`$ | Per-column GRC9 mechanical diagnostic | Derived specialization diagnostic | Column aggregation | Named column-H-assisted lane only | May be stored as diagnostic | GRC9V4 optional lane | `GRC9-ROW-COLUMN-CHART` |
| $`\mathcal G(X),\operatorname{Split}`$ | Column coarse/fine operator pair | Derived chart-specific representation map | On-demand operator | Multiscale view and exact reconstruction | Coarse state may be cached; cache is not operator | GRC9V4 only | `GRC9-COLUMN-COARSE-GRAINING` |
| $`\mathscr H_*,D\Phi^{\mathrm{step}},\alpha_n,\mu_n,\gamma_n,\beta_n,\lambda_n`$ | Structural, temporal, Read-Back, and spatial analysis objects | Analysis-only | Analysis pipeline | Continuation/stability diagnostics | Never runtime authority merely by derivability | Analysis interfaces | `SPEC-VERIFICATION-REGISTRY`, accepted D3/D8 analysis surfaces |

### B.1 Type and authority rules carried by the table

1. **Resource uniqueness.** $`C`$ is the only resource coordinate. $`W_A`$ and $`Z_{4,a}`$ are authoritative nonresource states only in the profiles that declare them.
2. **Derived is not irrelevant.** Potentials, currents, selectors, Hodge surfaces, geometry, and structural sources can be load-bearing in a transition while remaining derived or same-beat surfaces.
3. **Serialization is not authority.** A stored $`W`$, $`J`$, potential, row summary, or cache remains reconstructed/stage-dependent under the target profile unless its complete profile grants independent authority.
4. **Flux and form spaces are distinct.** $`G_J`$ and, for Candidate C, $`Q_C=I_{4M}G_J`$ mediate between physical flux and structural/selected one-form coordinates.
5. **Geometry and mobility are distinct.** $`K_4`$, $`H_{1,\mathrm{form}}`$, $`G_J`$, $`h_4`$, and $`M_4`$ cannot exchange authority through numerical coincidence.
6. **Candidate C has no hidden state.** $`W_{C,\mathrm{tr}}`$ is identity-bearing profile/reference context; $`P_M`$, $`T_C`$, $`H_M`$, $`\Phi_{0,C}`$, $`J_{0,C}`$, $`I_{4M}`$, $`\Delta_{1,M}`$, and $`\widehat R_{C,M}`$ are rederived from authoritative inputs.
7. **Persistent history is explicit.** Only PC and CI+PC add authoritative $`Z_{4,a}`$ in the current population.
8. **Analysis never writes runtime state.** Structural Hessians, complete-step Jacobians, response derivatives, spatial modes, and their spectra remain analysis-only.
9. **GRC9 chart objects stay specialized.** Port labels, row/column coordinates, row summaries, and $`\mathcal G`$/Split do not appear in the generic GRC-v4 state contract.
10. **GRC9V4 expansion identity is explicit.** Chirality and conditional growth phase are event identity; hidden ordering, counters, or randomness cannot select them.

---

## Appendix C. Complete Profile Registry

This registry preserves the original architecture/baseline subjects. Its
claim ceilings do not deny the separately admitted quartic spark certificates
in §15 and Appendix H. Those constructions have their own parameter, event,
domain and scientific authority bindings.

### C.1 Registry rules

The current initial population is

```math
\{\mathrm A,\mathrm C\}
\times
\{\mathrm{CI},\mathrm{OS},\mathrm{RG2b},\mathrm{PC},\mathrm{CI+PC}\}.
```

Every executable state binds exactly one candidate and one realization. The registry below is an exposition of the accepted D9 profile/state/lifecycle registry and realization records. It is not a menu from which fields may be mixed independently.

For every profile:

- $`C`$ remains the sole resource coordinate;
- exactly one physical current is authoritative for continuity;
- continuity writes $`C`$ exactly once;
- all authoritative coordinates commit atomically or none do;
- profile, graph, context, reset state, and $`Q_{\mathrm{target}}`$ remain part of lifecycle identity;
- topology events and migrations map the whole lifecycle tuple;
- every Candidate C profile binds the same `C-HM-STIFFNESS-BASELINE-v1` payload and exact $`W_{C,\mathrm{tr}}`$ map while rebuilding its baseline at the realization's declared geometry stage;
- disabled compatibility has four independent contract rows;
- runtime, stability, endpoint, physical nonabsorbability, ranking, and future-exhaustiveness claims remain outside the registry.

### C.2 Population overview

| Profile | Candidate | Realization | Authoritative dynamic state | Independent realization history | Realization claim |
|---|---|---|---|---|---|
| `A_CI` | A | CI | $`C`$, $`W_A`$ | None | `D10-CL-O-003` |
| `C_CI` | C | CI | $`C`$ only | None | `D10-CL-O-003` |
| `A_OS` | A | OS | $`C`$, $`W_A`$ | None | `D10-CL-O-004` |
| `C_OS` | C | OS | $`C`$ only | None | `D10-CL-O-004` |
| `A_RG2b` | A | RG2b | $`C`$, $`W_A`$ | None | `D10-CL-O-005` |
| `C_RG2b` | C | RG2b | $`C`$ only | None | `D10-CL-O-005` |
| `A_PC` | A | PC | $`C`$, $`W_A`$, $`Z_{4,A}`$ | $`Z_{4,A}`$ | `D10-CL-O-006` |
| `C_PC` | C | PC | $`C`$, $`Z_{4,C}`$ | $`Z_{4,C}`$ | `D10-CL-O-006` |
| `A_CI_PC` | A | CI+PC | $`C`$, $`W_A`$, $`Z_{4,A}`$ | $`Z_{4,A}`$ | `D10-CL-O-007` |
| `C_CI_PC` | C | CI+PC | $`C`$, $`Z_{4,C}`$ | $`Z_{4,C}`$ | `D10-CL-O-007` |

### C.3 `A_CI` — A-CI

| Registry field | Accepted profile content |
|---|---|
| Candidate / realization | A / CI (`D10-CL-O-001`, `D10-CL-O-003`) |
| Authoritative state | $`C`$, $`W_A`$ |
| Constitutive Read-Back | $`j_{A,\mathrm{flux}}=\chi_A\operatorname{Diag}(q_A)J_{C,A}`$, with $`q_A=(W_A-\widehat W_A)/(W_A+\widehat W_A)`$. |
| Current closure | The simultaneous root solves $`F_{J,A}=0`$ and $`F_{h,A}=0`$, with $`J_{C,A}=J_{0,A}(h)+\zeta_Aj_{A,\mathrm{flux}}`$. |
| $`K_4`$/geometry source | $`S_A(J,h)=\zeta_A\,\iota_A(\mathcal A_\star(G_J(h)j_{A,\mathrm{flux}}))`$ enters the same-beat geometry root. |
| Realization order | Joint current/geometry root; one continuity write; resource/charge validation; refreshed final-$`C`$ A target; one $`W_A`$ writer; atomic commit. |
| History state | No realization history beyond authoritative candidate state $`W_A`$. Current, geometry, root work, and $`K_4`$ are derived or transient. |
| Writer | $`\log W_A^+=a_A\log W_A+(1-a_A)\log W_{\mathrm{drv},A}`$ after continuity and refreshed differentials. |
| Release | Native A relaxation toward the no-forming target under the accepted writer; administrative reset is separate. |
| Admitted domain | Positive $`W_A`$; admitted floor chart; declared closed convex geometry domain satisfying the A-CI self-map and contraction conditions. |
| Solver/root rule | Unique root on the declared contraction domain; local implicit-function branch is a narrower fallback. No prior root or hidden continuation token has authority. |
| Failure rule | No admitted root, multiple unselected roots, singularity, nonfinite result, domain loss, charge failure, or postcondition failure commits nothing. |
| Snapshot boundary | Includes $`C`$, $`W_A`$, lifecycle identity, and receipts; excludes $`J`$, $`h`$, previous root, and solver cache as causal state. |
| Topology continuation | Typed resource event; use exact old-edge lineage plus an admitted positive target initializer, another admitted full-target edge-history policy, or explicit full-target history loss. The selected policy is identity-bearing and fixed before target construction; then perform target CI readmission. |
| Disabled GRC9V3 transition | Disable temporal $`W_A`$ and CI; reconstruct exact legacy GRC9V3 base conductance; execute the exact GRC9V3 step. |
| Disabled surfaces | `D10.2-EC-DISABLED-A_CI-TRANSITION`, `D10.2-EC-DISABLED-A_CI-STATE`, `D10.2-EC-DISABLED-A_CI-OBSERVABLE`, `D10.2-EC-DISABLED-A_CI-LIFECYCLE` |
| Claim ceiling | Admitted local CI profile; no global root, stability, formed-branch, endpoint, nonabsorbability, or preference claim. `D10-CL-C-012` continues to block future-exhaustive interpretation. |

### C.4 `C_CI` — C-CI

| Registry field | Accepted profile content |
|---|---|
| Candidate / realization | C / CI (`D10-CL-O-002`, `D10-CL-O-003`, `D11-C-CL-O-001`) |
| Authoritative state | $`C`$ only |
| Baseline transport | Exact $`W_{C,\mathrm{tr}}`$ profile map; recompute $`T_C`$, $`H_{1,\mathrm{form},M}`$, $`\Phi_{0,C}`$, and $`J_{0,C}=-M_{4,C}d_0\Phi_{0,C}`$ at every trial $`h`$. |
| Constitutive Read-Back | $`j_C^\flat=\chi_C I_{4M}^{-1}\widehat R_{C,M}I_{4M}G_JJ`$, with physical current obtained through $`G_J^{-1}`$; $`\chi_C`$ appears exactly once. |
| Current closure | Each trial $`h`$ rebuilds the selector/Hodge/$`\Phi_{0,C}`$/$`J_{0,C}`$ chain, then the simultaneous root solves $`F_{J,C}=0`$, $`F_{h,C}=0`$ on an admitted selector stratum. |
| $`K_4`$/geometry source | $`S_C(J,h)=\zeta_C\,\iota_C(\mathcal A_\star(j_C^\flat(J,h)))`$ enters the same-beat geometry root. |
| Realization order | Joint current/geometry root; one continuity write; rederive selector, $`T_C`$, Hodge, and response surfaces from $`C^+`$; atomic $`C`$ commit. |
| History state | No independent candidate or realization history. $`T_C`$, $`P_M`$, $`H_M`$, $`J`$, $`h`$, and $`K_4`$ are derived or transient. |
| Writer | No independent C writer. Continuity writes $`C`$ once; future C-sector mediation is rederived from the committed $`C^+`$. |
| Release | No independent C carrier to release. Sector change or loss follows authoritative $`C`$, selector/lifecycle change, or explicit reset/migration. |
| Admitted domain | Fixed topology and boundary semantics; positive Hodge package; strict-gap/fixed-rank selector stratum; regular current block; declared local contraction domain. |
| Solver/root rule | At most one root per regular selector stratum under its own contraction, then exactly one regular self-consistent root across the admitted stratum union. |
| Failure rule | Zero roots, multiple self-consistent roots, selector inconsistency, singularity, nonfinite result, domain loss, charge failure, or postcondition failure commits nothing. |
| Snapshot boundary | Includes $`C`$ and lifecycle identity; excludes $`T_C`$, $`J`$, $`h`$, previous root, and solver cache as independent state. |
| Topology continuation | Typed resource event; require the complete target $`W_{C,\mathrm{tr}}`$ map; recompute target baseline, selector, Hodge, and pre/reference-to-selected identification; require exactly one target regular stratified CI root; re-admit before commit. |
| Disabled GRC9V3 transition | Disable constitutive sector Read-Back and CI; execute the exact GRC9V3 step; any $`T_C`$ surface is diagnostic only. |
| Disabled surfaces | `D10.2-EC-DISABLED-C_CI-TRANSITION`, `D10.2-EC-DISABLED-C_CI-STATE`, `D10.2-EC-DISABLED-C_CI-OBSERVABLE`, `D10.2-EC-DISABLED-C_CI-LIFECYCLE` |
| Claim ceiling | Admitted local stratified CI profile; no independent sector state, global branch, physical norm margin, stability, endpoint, or preference claim. `D10-CL-C-012` continues to block future-exhaustive interpretation. |

### C.5 `A_OS` — A-OS

| Registry field | Accepted profile content |
|---|---|
| Candidate / realization | A / OS (`D10-CL-O-001`, `D10-CL-O-004`) |
| Authoritative state | $`C`$, $`W_A`$ |
| Constitutive Read-Back | The A relation-conditioned read is evaluated in both the predictor and the corrected fixed-geometry current solve with fresh stage-local $`\widehat W_A`$ and $`q_A`$. |
| Current closure | Exactly one predictor current, one geometry construction, and one fixed-$`h`$ A corrector current. Only the corrector current is authoritative. |
| $`K_4`$/geometry source | The predictor read forms $`S_A^{(0)}`$, which produces $`h_A^{(1)}`$; $`h_A^{(1)}`$ is held fixed during the corrector. |
| Realization order | Predictor current; geometry update; full fixed-$`h`$ corrector; record split residual; continuity; refreshed A writer; atomic commit. No second OS iteration. |
| History state | No realization history beyond $`W_A`$. Predictor geometry, corrector current, split residual cache, and substage caches are not authoritative state. |
| Writer | The ordinary post-continuity logarithmic $`W_A`$ writer uses the authoritative corrected current and refreshed final-$`C`$ surfaces. |
| Release | Native A relaxation under the accepted writer; OS geometry has no independent release state. |
| Admitted domain | Positive A state; every predictor, geometry, corrector, resource, and postcondition domain check must pass; split residual remains part of evidence. |
| Solver/root rule | Deterministic fixed-stage subsolves. The corrector solves the current equation at fixed $`h_A^{(1)}`$; OS does not iterate toward CI. |
| Failure rule | Any failed subsolve, singularity, nonfinite result, domain loss, charge failure, or postcondition failure commits nothing. |
| Snapshot boundary | Includes $`C`$, $`W_A`$, profile/lifecycle identity; excludes predictor geometry, corrector current, split-residual cache, and substage caches. |
| Topology continuation | Typed resource event; use exact old-edge lineage plus an admitted positive target initializer, another admitted full-target edge-history policy, or explicit full-target history loss; then rebuild and re-admit every target OS substage. |
| Disabled GRC9V3 transition | Disable temporal $`W_A`$ and the OS geometry channel; execute the exact GRC9V3 step. |
| Disabled surfaces | `D10.2-EC-DISABLED-A_OS-TRANSITION`, `D10.2-EC-DISABLED-A_OS-STATE`, `D10.2-EC-DISABLED-A_OS-OBSERVABLE`, `D10.2-EC-DISABLED-A_OS-LIFECYCLE` |
| Claim ceiling | Admitted one-pass OS profile; no CI equivalence, iteration theorem, universal $`\Delta t`$ order, endpoint, stability, or preference claim. `D10-CL-C-012` continues to block future-exhaustive interpretation. |

### C.6 `C_OS` — C-OS

| Registry field | Accepted profile content |
|---|---|
| Candidate / realization | C / OS (`D10-CL-O-002`, `D10-CL-O-004`, `D11-C-CL-O-001`) |
| Authoritative state | $`C`$ only |
| Baseline transport | Build the exact $`W_{C,\mathrm{tr}}`$/$`\Phi_{0,C}`$/$`J_{0,C}`$ chain at predictor geometry, then rebuild it from scratch at corrector geometry. |
| Constitutive Read-Back | The full once-gated C read chain is rebuilt at the predictor and corrected geometry stages; no predictor selector or response cache has corrector authority. |
| Current closure | Exactly one C predictor, one generated geometry, and one full fixed-$`h`$ C corrector; the exact $`\Phi_{0,C}`$/$`J_{0,C}`$ baseline is rebuilt at both geometry stages. Only the corrector physical current is authoritative. |
| $`K_4`$/geometry source | The predictor C read forms $`S_C^{(0)}`$, which produces $`h_C^{(1)}`$; the entire selector/Hodge/current chain is recomputed at fixed $`h_C^{(1)}`$. |
| Realization order | Predictor; geometry update; full corrected C chain; split residual; continuity; rederive final C surfaces; atomic $`C`$ commit. No second iteration. |
| History state | No independent history. $`T_C`$, predictor/corrector surfaces, $`h`$, and split caches are derived or transient. |
| Writer | No independent C writer. Continuity writes $`C`$ once; final selector and Hodge surfaces are reconstructed from $`C^+`$. |
| Release | No independent C carrier. Any change in selected mediation is resource-mediated or lifecycle-mediated. |
| Admitted domain | Basis-independent selector recomputation and every predictor, geometry, corrector, current, charge, and target-domain check must pass. |
| Solver/root rule | Deterministic one-pass subsolves, with corrected current regularity on the selected stratum and the split residual preserved as an explicit defect. |
| Failure rule | Any selector inconsistency, failed subsolve, singularity, nonfinite result, domain loss, charge failure, or postcondition failure commits nothing. |
| Snapshot boundary | Includes $`C`$ and lifecycle identity; excludes $`T_C`$, predictor geometry, corrector current, split-residual cache, and substage caches. |
| Topology continuation | Typed resource event with the complete target $`W_{C,\mathrm{tr}}`$ map, then target baseline, selector, Hodge, and pre/reference-to-selected identification reconstruction and readmission of every OS substage. |
| Disabled GRC9V3 transition | Disable sector Read-Back and the OS geometry channel; execute the exact GRC9V3 step. |
| Disabled surfaces | `D10.2-EC-DISABLED-C_OS-TRANSITION`, `D10.2-EC-DISABLED-C_OS-STATE`, `D10.2-EC-DISABLED-C_OS-OBSERVABLE`, `D10.2-EC-DISABLED-C_OS-LIFECYCLE` |
| Claim ceiling | Admitted one-pass C-OS profile; no independent sector state, CI equivalence, smooth cross-rank passage, endpoint, stability, or preference claim. `D10-CL-C-012` continues to block future-exhaustive interpretation. |

### C.7 `A_RG2b` — A-RG2b

| Registry field | Accepted profile content |
|---|---|
| Candidate / realization | A / RG2b (`D10-CL-O-001`, `D10-CL-O-005`) |
| Authoritative state | $`C`$, $`W_A`$ |
| Constitutive Read-Back | The ordinary A read/current closure is evaluated at geometry reconstructed by the accepted invariant section. |
| Current closure | $`h=\Gamma_A(C,W_A;U)`$ is derived from the frozen extension-relative section, then the accepted fixed-$`h`$ A current is solved. |
| $`K_4`$/geometry source | Geometry is reconstructed by the unique bounded Lipschitz invariant section relative to the frozen family-local completion; no $`h`$ is serialized as state. |
| Realization order | Derive $`h`$ from $`\Gamma_A`$; solve fixed-$`h`$ A current; continuity; refreshed A writer; atomic commit. |
| History state | No realization history beyond $`W_A`$. $`\Gamma_A`$ values, $`h`$, $`J`$, prior sections, and extension work are not authoritative state. |
| Writer | The ordinary post-continuity A writer updates $`W_A`$; RG2b has no independent geometry writer. |
| Release | Native A relaxation under its writer; reconstructed geometry changes with authoritative state and has no separate release coordinate. |
| Admitted domain | Bounded local fixed-context Lipschitz section on the frozen extension completion and admitted target graph/domain. |
| Solver/root rule | Deterministic evaluation of the accepted section and fixed-$`h`$ current solve. Classical section derivatives are not part of the accepted result. |
| Failure rule | Missing/invalid section, target-domain failure, current singularity, nonfinite result, charge failure, or postcondition failure commits nothing. |
| Snapshot boundary | Includes $`C`$, $`W_A`$, profile/lifecycle and frozen-completion identity; excludes $`\Gamma_A`$ values, $`h`$, $`J`$, previous section, and extension work. |
| Topology continuation | Typed resource event; use exact old-edge lineage plus an admitted positive target initializer, another admitted full-target edge-history policy, or explicit full-target history loss; then rebuild the target completion/section and re-admit the target current. |
| Disabled GRC9V3 transition | Disable temporal $`W_A`$ and RG2b; execute the exact GRC9V3 step. |
| Disabled surfaces | `D10.2-EC-DISABLED-A_RG2b-TRANSITION`, `D10.2-EC-DISABLED-A_RG2b-STATE`, `D10.2-EC-DISABLED-A_RG2b-OBSERVABLE`, `D10.2-EC-DISABLED-A_RG2b-LIFECYCLE` |
| Claim ceiling | Admitted bounded Lipschitz RG2b profile; no universal reconstruction, $`C^1`$ section, classical derivative graph, spectrum, stability, endpoint, or preference claim. `D10-CL-C-012` continues to block future-exhaustive interpretation. |

### C.8 `C_RG2b` — C-RG2b

| Registry field | Accepted profile content |
|---|---|
| Candidate / realization | C / RG2b (`D10-CL-O-002`, `D10-CL-O-005`, `D11-C-CL-O-001`) |
| Authoritative state | $`C`$ only |
| Baseline transport | After target-section admission, rebuild the exact $`W_{C,\mathrm{tr}}`$/$`\Phi_{0,C}`$/$`J_{0,C}`$ chain inside the fixed-$`h`$ current evaluator. |
| Constitutive Read-Back | The full C read/current chain is evaluated at the geometry reconstructed by the accepted C invariant section. |
| Current closure | $`h=\Gamma_C(C;U)`$ is derived from the frozen extension-relative section, the exact selector/Hodge/$`\Phi_{0,C}`$/$`J_{0,C}`$ chain is rebuilt, and the full fixed-$`h`$ C current is solved. |
| $`K_4`$/geometry source | Geometry is reconstructed by the unique bounded target-graph Lipschitz section with the basis-independent selector and declared target bounds. |
| Realization order | Derive $`h`$ from $`\Gamma_C`$; rebuild selector/Hodge surfaces; solve fixed-$`h`$ C current; continuity; rederive final C surfaces; atomic $`C`$ commit. |
| History state | No independent history. $`T_C`$, $`\Gamma_C`$ values, $`h`$, $`J`$, previous sections, and extension work are derived or transient. |
| Writer | No independent C or geometry writer. Continuity writes $`C`$; C and RG surfaces are rederived. |
| Release | No independent C/RG carrier. Selected mediation changes through $`C`$, selector/lifecycle change, or reset/migration. |
| Admitted domain | Bounded target-graph Lipschitz section, frozen completion, basis-independent selector, and target current/domain bounds. |
| Solver/root rule | Deterministic section evaluation plus fixed-$`h`$ C current solve. Classical $`D\Gamma_C`$ is unclaimed. |
| Failure rule | Invalid completion/section, selector failure, current singularity, nonfinite result, charge failure, or postcondition failure commits nothing. |
| Snapshot boundary | Includes $`C`$, lifecycle identity, and frozen-completion identity; excludes $`T_C`$, $`\Gamma_C`$ values, $`h`$, $`J`$, previous section, and extension work. |
| Topology continuation | Typed resource event with the complete target $`W_{C,\mathrm{tr}}`$ map; rebuild target graph completion, invariant section, baseline, selector, and pre/reference-to-selected identification; then perform target-current readmission. |
| Disabled GRC9V3 transition | Disable sector Read-Back and RG2b; execute the exact GRC9V3 step. |
| Disabled surfaces | `D10.2-EC-DISABLED-C_RG2b-TRANSITION`, `D10.2-EC-DISABLED-C_RG2b-STATE`, `D10.2-EC-DISABLED-C_RG2b-OBSERVABLE`, `D10.2-EC-DISABLED-C_RG2b-LIFECYCLE` |
| Claim ceiling | Admitted bounded C-RG2b profile; no independent sector state, $`C^1`$ section, classical derivative graph, spectrum, stability, endpoint, or preference claim. `D10-CL-C-012` continues to block future-exhaustive interpretation. |

### C.9 `A_PC` — A-PC

| Registry field | Accepted profile content |
|---|---|
| Candidate / realization | A / PC (`D10-CL-O-001`, `D10-CL-O-006`) |
| Authoritative state | $`C`$, $`W_A`$, $`Z_{4,A}`$ |
| Constitutive Read-Back | The accepted A read/current closure is evaluated at geometry derived from the prior committed carrier. |
| Current closure | $`h_k=H_{\mathrm{profile}}(K_{4,\mathrm{base}}+Z_{4,A,k})`$ is fixed for the beat; solve the accepted fixed-$`h`$ A current. |
| $`K_4`$/geometry source | The old carrier determines current geometry; the accepted same-beat source $`S_A`$ is written only into $`Z_{4,A,k+1}`$. |
| Realization order | Derive $`h`$ from old $`Z`$; solve current; continuity; refreshed $`W_A`$ writer; carrier writer; validate and atomically commit $`C`$, $`W_A`$, and $`Z`$. |
| History state | Authoritative persistent $`K_4`$ carrier $`Z_{4,A}`$ in addition to $`W_A`$. |
| Writer | A writer updates $`W_A`$; PC writer updates $`Z_{4,A}^+=a_{\mathrm{PC}}Z_{4,A}+(1-a_{\mathrm{PC}})S_A`$. |
| Release | A has its native mobility relaxation; $`Z_{4,A}`$ has finite-time persistence and asymptotic zero-source release under the scalar-ZOH law. |
| Admitted domain | Fixed-$`h`$ A current domain and the declared bounded carrier/source ball $`\mathcal B_{R,A}`$. |
| Solver/root rule | Deterministic fixed-$`h`$ current solve plus bounded ZOH writer; new $`Z^+`$ never re-enters the same beat. |
| Failure rule | Current/domain failure, carrier-ball failure, nonfinite result, charge failure, or postcondition failure commits neither candidate nor carrier state. |
| Snapshot boundary | Includes current/reset $`Z_{4,A}`$, $`\tau_{\mathrm{PC}}`$, writer and $`K_4`$ profile identity, as well as $`C`$, $`W_A`$, and lifecycle identity. |
| Topology continuation | Typed resource event; use exact old-edge lineage plus an admitted positive target initializer, another admitted full-target edge-history policy, or explicit full-target history loss. Use typed $`L_{K4,\mathrm{evt}}`$ transport or explicit whole-carrier reset/loss, then perform target PC readmission. |
| Disabled GRC9V3 transition | Disable PC with canonical $`Z_{4,A}=0`$, disable temporal $`W_A`$, and execute the exact GRC9V3 step. |
| Disabled surfaces | `D10.2-EC-DISABLED-A_PC-TRANSITION`, `D10.2-EC-DISABLED-A_PC-STATE`, `D10.2-EC-DISABLED-A_PC-OBSERVABLE`, `D10.2-EC-DISABLED-A_PC-LIFECYCLE` |
| Claim ceiling | Admitted bounded PC profile; no universal memory law, Candidate-B identity, endpoint hysteresis, stability, or preference claim. `D10-CL-C-012` continues to block future-exhaustive interpretation. |

### C.10 `C_PC` — C-PC

| Registry field | Accepted profile content |
|---|---|
| Candidate / realization | C / PC (`D10-CL-O-002`, `D10-CL-O-006`, `D11-C-CL-O-001`) |
| Authoritative state | $`C`$, $`Z_{4,C}`$ |
| Baseline transport | Derive $`h`$ from old committed $`Z_{4,C}`$, then rebuild the exact $`W_{C,\mathrm{tr}}`$/$`\Phi_{0,C}`$/$`J_{0,C}`$ chain before current and continuity. |
| Constitutive Read-Back | The full C read/current chain is evaluated at geometry derived from the prior committed carrier. |
| Current closure | $`h_k=H_{\mathrm{profile}}(K_{4,\mathrm{base}}+Z_{4,C,k})`$ is fixed for the beat; rebuild selector/Hodge/$`\Phi_{0,C}`$/$`J_{0,C}`$ surfaces and solve the fixed-$`h`$ C current. |
| $`K_4`$/geometry source | The old carrier determines current geometry; same-beat $`S_C`$ is written only into $`Z_{4,C,k+1}`$. |
| Realization order | Derive $`h`$ from old $`Z`$; rebuild full C chain; solve current; continuity; carrier writer; rederive final C surfaces; atomic $`C,Z`$ commit. |
| History state | Authoritative persistent $`K_4`$ carrier $`Z_{4,C}`$; no independent Candidate C sector state. |
| Writer | Continuity writes $`C`$; PC writer updates $`Z_{4,C}^+=a_{\mathrm{PC}}Z_{4,C}+(1-a_{\mathrm{PC}})S_C`$. |
| Release | No independent C-sector release; $`Z_{4,C}`$ has finite-time persistence and asymptotic zero-source release. |
| Admitted domain | Fixed-$`h`$ current domain, basis-independent selector contract, and declared bounded carrier/source ball $`\mathcal B_{R,C}`$. |
| Solver/root rule | Deterministic selector/Hodge reconstruction, fixed-$`h`$ C current solve, and bounded ZOH writer. |
| Failure rule | Selector/current/domain/carrier failure, nonfinite result, charge failure, or postcondition failure commits neither $`C`$ nor $`Z`$. |
| Snapshot boundary | Includes current/reset $`Z_{4,C}`$, $`\tau_{\mathrm{PC}}`$, writer/$`K_4`$ identity, $`C`$, and lifecycle identity; $`T_C`$ remains derived. |
| Topology continuation | Typed resource event with the complete target $`W_{C,\mathrm{tr}}`$ map; typed $`L_{K4,\mathrm{evt}}`$ or explicit whole-carrier reset/loss; rebuild target baseline, selector, pre/reference-to-selected identification, and fixed-$`h`$ current; target PC readmission. |
| Disabled GRC9V3 transition | Disable PC with canonical $`Z_{4,C}=0`$, disable sector Read-Back, and execute the exact GRC9V3 step. |
| Disabled surfaces | `D10.2-EC-DISABLED-C_PC-TRANSITION`, `D10.2-EC-DISABLED-C_PC-STATE`, `D10.2-EC-DISABLED-C_PC-OBSERVABLE`, `D10.2-EC-DISABLED-C_PC-LIFECYCLE` |
| Claim ceiling | Admitted bounded C-PC profile; no independent sector state, universal memory law, Candidate-B identity, endpoint hysteresis, stability, or preference claim. `D10-CL-C-012` continues to block future-exhaustive interpretation. |

### C.11 `A_CI_PC` — A-CI+PC

| Registry field | Accepted profile content |
|---|---|
| Candidate / realization | A / CI+PC (`D10-CL-O-001`, `D10-CL-O-007`) |
| Authoritative state | $`C`$, $`W_A`$, $`Z_{4,A}`$ |
| Constitutive Read-Back | The ordinary once-gated A read participates in the joint root; the old carrier contributes separately to effective structure. |
| Current closure | The joint root uses $`K_{\mathrm{eff},A}=K_{4,\mathrm{base}}+Z_{4,A,k}+\rho_{\mathrm{inst},A}S_A(J,h)`$ and solves the A current and geometry equations simultaneously. |
| $`K_4`$/geometry source | Immediate same-root source and prior committed carrier are combined by the identity-bearing unit-plus-unit profile; the same root source is later written to the carrier. |
| Realization order | Joint root reads old $`Z`$ and same-root $`S_A`$; continuity; refreshed $`W_A`$ writer; carrier writer from the same root source; atomic $`C,W_A,Z`$ commit. |
| History state | Authoritative $`W_A`$ and persistent $`Z_{4,A}`$; $`J`$, $`h`$, and same-root $`S_A`$ are derived/transient. |
| Writer | Ordinary A writer plus $`Z_{4,A}^+=a_{\mathrm{PC}}Z_{4,A}+(1-a_{\mathrm{PC}})S_A(J^\star,h^\star)`$. |
| Release | A mobility relaxation plus asymptotic zero-source carrier release; the gain-two steady profile is not amplitude-neutral. |
| Admitted domain | Declared closed convex A composite geometry domain satisfying CI+PC self-map/contraction inequalities and the closed carrier/source ball. |
| Solver/root rule | Unique root on the admitted bounded composite domain; old $`Z`$ is an input, not a root unknown; the same source closes the root and writes history. |
| Failure rule | Root, current, geometry, carrier, charge, or postcondition failure commits no candidate or history coordinate. |
| Snapshot boundary | Includes current/reset $`Z_{4,A}`$, $`\tau_{\mathrm{PC}}`$, $`\rho_{\mathrm{inst}}`$, CI+PC writer/$`K_4`$ identity, $`C`$, $`W_A`$, and lifecycle identity. |
| Topology continuation | Typed resource event; use exact old-edge lineage plus an admitted positive target initializer, another admitted full-target edge-history policy, or explicit full-target history loss. Use typed $`L_{K4,\mathrm{evt}}`$ or explicit whole-carrier reset/loss, then perform target composite readmission. |
| Disabled GRC9V3 transition | Disable CI and PC, set canonical $`Z_{4,A}=0`$, disable temporal $`W_A`$, and execute the exact GRC9V3 step. |
| Disabled surfaces | `D10.2-EC-DISABLED-A_CI_PC-TRANSITION`, `D10.2-EC-DISABLED-A_CI_PC-STATE`, `D10.2-EC-DISABLED-A_CI_PC-OBSERVABLE`, `D10.2-EC-DISABLED-A_CI_PC-LIFECYCLE` |
| Claim ceiling | Admitted bounded gain-two CI+PC profile; no global root, amplitude equivalence, preferred weighting, endpoint, stability, or exhaustive-composition claim. `D10-CL-C-012` continues to block future-exhaustive interpretation. |

### C.12 `C_CI_PC` — C-CI+PC

| Registry field | Accepted profile content |
|---|---|
| Candidate / realization | C / CI+PC (`D10-CL-O-002`, `D10-CL-O-007`, `D11-C-CL-O-001`) |
| Authoritative state | $`C`$, $`Z_{4,C}`$ |
| Baseline transport | Recompute the exact $`W_{C,\mathrm{tr}}`$/$`\Phi_{0,C}`$/$`J_{0,C}`$ chain for every trial $`h`$ in the joint root reading old $`Z_{4,C}`$ and same-root $`S_C`$. |
| Constitutive Read-Back | The full once-gated C read participates in the joint root; the old carrier contributes separately to effective structure. |
| Current closure | The joint root uses $`K_{\mathrm{eff},C}=K_{4,\mathrm{base}}+Z_{4,C,k}+\rho_{\mathrm{inst},C}S_C(J,h)`$, rebuilds `C-HM-STIFFNESS-BASELINE-v1` at every trial geometry, and solves the stratified C current/geometry equations. |
| $`K_4`$/geometry source | Immediate same-root C source and prior committed carrier are combined by the identity-bearing unit-plus-unit profile; the same root source is written to the carrier. |
| Realization order | Joint root reads old $`Z`$ and same-root $`S_C`$; continuity; carrier writer; rederive final C surfaces; atomic $`C,Z`$ commit. |
| History state | Persistent authoritative $`Z_{4,C}`$; Candidate C sector and Hodge surfaces remain derived. |
| Writer | Continuity writes $`C`$; $`Z_{4,C}^+=a_{\mathrm{PC}}Z_{4,C}+(1-a_{\mathrm{PC}})S_C(J^\star,h^\star)`$. |
| Release | No independent C-sector release; asymptotic zero-source carrier release. The gain-two steady profile is not amplitude-neutral. |
| Admitted domain | Fixed-selector composite stratum, regular current/root block, declared contraction domain, and closed carrier/source ball. |
| Solver/root rule | At most one root per admitted regular selector stratum under its composite contraction, then exactly one self-consistent root across the stratum union. |
| Failure rule | Missing/multiple self-consistent roots, selector inconsistency, singularity, carrier/domain failure, nonfinite result, charge failure, or postcondition failure commits nothing. |
| Snapshot boundary | Includes current/reset $`Z_{4,C}`$, $`\tau_{\mathrm{PC}}`$, $`\rho_{\mathrm{inst}}`$, CI+PC writer/$`K_4`$ identity, $`C`$, and lifecycle identity. |
| Topology continuation | Typed resource event with the complete target $`W_{C,\mathrm{tr}}`$ map; typed $`L_{K4,\mathrm{evt}}`$ or explicit whole-carrier reset/loss; rebuild the target baseline, selector, and pre/reference-to-selected identification; then perform unique stratified CI+PC root and carrier readmission. |
| Disabled GRC9V3 transition | Disable CI and PC, set canonical $`Z_{4,C}=0`$, disable sector Read-Back, and execute the exact GRC9V3 step. |
| Disabled surfaces | `D10.2-EC-DISABLED-C_CI_PC-TRANSITION`, `D10.2-EC-DISABLED-C_CI_PC-STATE`, `D10.2-EC-DISABLED-C_CI_PC-OBSERVABLE`, `D10.2-EC-DISABLED-C_CI_PC-LIFECYCLE` |
| Claim ceiling | Admitted bounded stratified gain-two CI+PC profile; no independent sector state, global root, amplitude equivalence, preference, endpoint, stability, or exhaustive-composition claim. `D10-CL-C-012` continues to block future-exhaustive interpretation. |

### C.13 Cross-profile controls and boundaries

#### C.13.1 Authority comparison

| Profile class | Candidate authority | Realization history authority | Geometry authority |
|---|---|---|---|
| A-CI / A-OS / A-RG2b | $`C,W_A`$ | none | derived same-beat or reconstructed |
| C-CI / C-OS / C-RG2b | $`C`$ | none | derived same-beat or reconstructed |
| A-PC / A-CI+PC | $`C,W_A`$ | $`Z_{4,A}`$ | derived from old carrier and/or same-root source |
| C-PC / C-CI+PC | $`C`$ | $`Z_{4,C}`$ | derived from old carrier and/or same-root source |

A complete implementation may support a nonempty subset of these profiles, but its conformance claim must name exactly which complete identities it supports. There is no lawful generic `GRCV4` transition with candidate or realization left unspecified.

#### C.13.2 Realization comparison

| Realization | Defining timing/history contract | Explicit defect or boundary |
|---|---|---|
| CI | simultaneous current/geometry root | bounded local regular branch; no global stability theorem |
| OS | one predictor, one geometry update, one fixed-$`h`$ corrector | nonzero split residual is preserved; no silent second iteration |
| RG2b | geometry reconstructed from frozen extension-relative invariant section | bounded Lipschitz result only; no $`C^1`$ section or spectrum |
| PC | geometry read from prior committed $`Z_4`$ and source written by scalar ZOH | local carrier ball; no universal memory or endpoint theorem |
| CI+PC | prior carrier plus same-root immediate source | identity-bearing gain-two profile; no amplitude equivalence or preferred weighting |

#### C.13.3 Candidate comparison

| Candidate | Independent candidate history | Write-back route | Prohibited relabel |
|---|---|---|---|
| A | authoritative $`W_A`$ | post-continuity logarithmic $`W_A`$ writer | not inherited core, not graph $`K_4`$, not Candidate B |
| C | none beyond $`C`$; $`W_{C,\mathrm{tr}}`$ is profile/reference context | continuity changes $`C`$; sector/Hodge, $`\Phi_{0,C}`$, and $`J_{0,C}`$ are rederived | $`T_C`$ is not hidden state; $`M_{4,C}`$ is not inherited from the retained Hodge matrix |

Candidate neutrality means equal completeness and evidentiary burden, not equal equations or equal state dimension. No candidate or realization is ranked by this registry.

#### C.13.4 Lifecycle and reduction controls

- Migration receipts bind the ordered source/target profile pair.
- Endpoint support does not prove a lawful crossing; each migration/event map requires target readmission.
- Candidate A target initialization is graph-generic in role, while the exact GRC9V3 base-conductance binding is Appendix A specialization content.
- Candidate C target surfaces are rederived; they are not transported as hidden independent state.
- Candidate C target reconstruction requires the exact target-profile $`W_{C,\mathrm{tr}}`$ map before its direct baseline is rebuilt.
- Persistent history is transported only through an admitted $`L_{K4,\mathrm{evt}}`$; otherwise it is archived/dropped and target $`Z_4`$ is canonically zeroed with a receipt.
- RG2b topology continuation rebuilds the frozen completion and solves/re-admits the target invariant section.
- The exact GRC9V3 disabled branch independently reduces transition, state, observable, and lifecycle surfaces on the legacy-defined domain; the undefined saturated collision fails closed.

#### C.13.5 Claim ceiling

The registry establishes ten complete current profile identities and their design-level state, timing, writer, domain, failure, lifecycle, and reduction contracts. It does not establish:

- implementation completion or interoperability;
- numerical tolerance, iteration, or codec choices;
- runtime-reached formation, retention, release, or replay;
- nonzero committed endpoint effect or hysteresis;
- physical nonabsorbability or channel attribution;
- structural or temporal stability;
- instantiated continuation spectra;
- matched physical dimensionalization or profile ranking;
- singular continuation;
- generic lossless history transport without typed lineage;
- Candidate B as executable;
- future-exhaustive candidate, realization, or composition taxonomies.

---

[Continue to Appendices D–E. Exact equations, lifecycle, migration, and event contracts](appendices-d-e-equations-and-lifecycle.md).
