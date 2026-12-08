[GRC-v4 · Contents](../2026-11-GRC-V4.md#contents)

## 8. Constitutive Family A: Retained Edge Mobility

Candidate A is the admitted revision-specific family in which positive edge mobility is an authoritative nonresource state, is read relative to a current instantaneous reference, modifies the authoritative physical current, and is written across beats by a positive multiplicative law. The family supplies a complete candidate-local recurrence. Geometry-temporal realizations determine when and how the accepted structural geometry is consumed.

A is not inherited core, is not the unique GRC-v4 completion, and is not selected over Candidate C. The accepted current profile is normalized and nondimensional. Its physical dimensionalization, explicit-channel nonabsorbability, runtime formation and release, and committed endpoint effects remain outside the present claim.

### 8.1 Authoritative state and derived surfaces

For an A profile without a realization-specific persistent carrier, the independent candidate coordinates are

```math
X_{A,k}
=
\bigl(C_k,W_{A,k}\bigr),
```

together with graph, context, complete-profile identity, reset state, charge target, and declared lifecycle parameters. The edge field satisfies

```math
W_{A,k,e}>0.
```

Here $`C_k`$ is the sole resource coordinate and $`W_{A,k}`$ is authoritative retained mobility. The following are derived or same-beat surfaces rather than additional candidate state:

- graph differential summaries;
- the A potential $`\Phi_A`$;
- baseline current $`J_{0,A}`$;
- instantaneous reference $`\widehat W_A`$;
- directional contrast $`q_A`$;
- explicit read current $`j_A`$;
- authoritative total current $`J_{C,A}`$;
- structural one-form $`j_A^\flat`$;
- structural source $`\Delta K_{4,A}`$;
- post-continuity writer target $`W_{\mathrm{drv},A}`$.

A realization with persistent carrier state adds its own $`Z_{4,A}`$ coordinate through the complete-profile contract; it does not change the authority of $`W_A`$.

A cached potential, reference mobility, current, contrast, geometry, or writer target may be serialized for exact restoration only under the declared lifecycle format. Serialization does not give it independent causal authority. Rebuilding the accepted surface from authoritative state and context must reproduce the same transition.

### 8.2 Baseline transport with A mobility authority

At the accepted reference geometry, Candidate A reuses the inherited graph potential and potential-flow forms with $`W_A`$ as the positive scalar mobility authority:

```math
\Phi_{A,i}^{D7}
=
\kappa_c
\sum_{e\sim i}
W_{A,e}
\bigl(C_i-C_{\operatorname{nbr}(e,i)}\bigr)
-
V_{\mathrm{site}}'(C_i),
```

and, for the chosen edge orientation $`e=(u,v)`$,

```math
J_{0,A,e}^{D7}
=
-\eta W_{A,e}
\bigl(\Phi_{A,u}^{D7}-\Phi_{A,v}^{D7}\bigr).
```

Equivalently, on the accepted typed spaces,

```math
M_{4,A}(W_A)
=
\eta\,\operatorname{Diag}(W_A),
```

```math
J_{0,A}^{D7}
=
-M_{4,A}(W_A)\,d_0\Phi_A^{D7}.
```

This baseline already depends on retained $`W_A`$. Disabling the explicit Read-Back gate therefore does not remove every historical effect. It removes the explicit relation-conditioned read channel while preserving the direct retained-mobility path. That separation is required for every A control and attribution claim.

When a realization supplies an admitted nonreference geometry $`h`$, the accepted geometry consumer is reference-relative:

```math
\Delta_0(h)
=
H_{0,\mathrm{ref}}^{-1}
B
H_{1,\mathrm{form}}(h)
B^\top,
```

```math
\Phi_A(C,W_A,h)
=
\Phi_A^{D7}(C,W_A)
+
\kappa_{Ah}
\bigl[
\Delta_0(h)-\Delta_0(h_{\mathrm{ref}})
\bigr]C,
```

```math
J_{0,A}(C,W_A,h)
=
-M_{4,A}(W_A)\,d_0\Phi_A(C,W_A,h).
```

At $`h=h_{\mathrm{ref}}`$, the additional term vanishes exactly and the accepted D7 baseline is recovered. The coefficient $`\kappa_{Ah}`$ is profile-local, typed, and revision-specific. Its accepted enabled value and sign are profile choices, not theory-fixed constants or optimized stability parameters.

This geometry consumer does not define a generic $`h\mapsto W_A`$ writer. $`W_A`$ remains the mobility owner; geometry changes the potential used by the current solve. Any direct geometry-to-mobility authority transfer would be a materially distinct successor profile.

### 8.3 Accepted conductance functional

The accepted current A profile uses the curvature-disabled conductance functional

```math
G_{W,e}(C,J)
=
\max\!\left(
W_{\mathrm{floor}},
\exp\!\left[
-\alpha\frac{C_u+C_v}{2}
-\frac{\beta}{2}
\lVert D_u(C)-D_v(C)\rVert^2
-\frac{\gamma}{2}J_e^2
\right]
\right).
```

$`D_i(C)`$ denotes the admitted deterministic graph differential summary. The GRC-v3 induced-frame backend is the present graph-generic reference; the GRC9 fixed row-basis backend remains specialization content. The functional itself contains no ordered-port or $`3\times3`$-chart premise.

The current promoted profile is exactly the accepted curvature-disabled D7 law. A future curvature-conditioned law is not an editorial elaboration of this equation. It requires a new complete-profile identity, new provenance, and reopening of the earliest affected constitutive and staging contracts.

$`W_{\mathrm{floor}}>0`$ is load-bearing. It preserves the declared positive domain and introduces a nonsmooth floor boundary. Classical derivatives used by local CI, OS, or analysis results apply only on the stated floor-inactive chart unless the accepted source gives a one-sided or tangent-cone treatment.

### 8.4 Pre-read instantaneous reference

The accepted pre-read reference is

```math
\widehat W_{A,k}
=
G_W\!\left(C_k,J_{0,A,k}\right).
```

Its stage is load-bearing. $`\widehat W_{A,k}`$ is constructed after the current profile has produced the fresh baseline $`J_{0,A,k}`$ and before $`q_{A,k}`$ is evaluated. It is not:

- an independently retained state;
- the incoming value of $`W_A`$;
- the post-continuity write target;
- a next-beat prediction;
- a stale prior-current cache.

For fixed-reference or PC profiles, this equation is evaluated at the geometry supplied by the complete profile. In CI, $`\widehat W_A(h)`$ is recomputed inside every joint-root residual evaluation after $`J_{0,A}(h)`$. In OS, it is recomputed from the corrected geometry and corrected baseline rather than reused from the predictor. These realization-specific stages are stated in §10.

### 8.5 Directional contrast

The retained relation is

```math
q_{A,e}
=
\frac{
W_{A,e}-\widehat W_{A,e}
}{
W_{A,e}+\widehat W_{A,e}
}.
```

Positivity of $`W_A`$ and $`\widehat W_A`$ gives a nonzero denominator on the accepted domain. $`q_A`$ is a signed relation between an authoritative retained mobility and a derived instantaneous reference. It is not itself a retained coordinate, a current, or a writer.

A change in $`q_A`$ has two possible causes:

```text
authoritative-state motion:
  W_A changes under its accepted writer while the comparison is controlled

reference-surface motion:
  W_hat_A changes because C, geometry, or baseline current changes
```

Only the first route directly supports an A carrier-write or release attribution. Relation neutralization by a moving reference is not automatically a retained-state write.

### 8.6 Read-Back and total-current closure

In physical flux coordinates, the accepted A read is elementwise:

```math
j_{A,\mathrm{flux}}
=
\chi_A\operatorname{Diag}(q_A)J_{C,A},
```

or, edge by edge,

```math
j_{A,e}
=
\chi_A q_{A,e}J_{C,A,e}.
```

The authoritative current satisfies

```math
J_{C,A}
=
J_{0,A}
+
\zeta_A j_{A,\mathrm{flux}}.
```

On the fixed-geometry algebraic A profile this gives

```math
J_{C,A,e}
=
\frac{
J_{0,A,e}
}{
1-\zeta_A\chi_A q_{A,e}
}.
```

The accepted sufficient uniform region is

```math
0\leq \zeta_A\leq \overline\zeta_A<1,
```

which yields the corresponding diagonal inverse margin on the admitted positive A domain. Exact realization-local regularity may impose additional geometry, floor, and joint-root conditions.

The binary-gate on/off difference at a matched admissible state is

```math
J_{C,A}(\chi_A=1)
-
J_{C,A}(\chi_A=0)
=
\frac{
\zeta_A q_A J_{0,A}
}{
1-\zeta_A q_A
},
```

understood edgewise on the fixed-geometry profile. This proves constitutive sensitivity of the explicit read arrow when the baseline, contrast, gate, gain, and downstream sensitivity are nonzero. It does not prove empirical physical nonabsorbability or a nonzero committed endpoint effect on every fixture.

The decomposition gauge is fixed. $`J_{0,A}`$ includes the direct $`W_A`$ mobility and admitted geometry-conditioned baseline; $`j_A`$ is the explicit relation-conditioned read. Terms may not be reassigned between them after observing the result.

### 8.7 Structural source from the A read

The structural branch first lowers the physical read current with the accepted flux flat map:

```math
j_A^\flat
=
G_J(h)\,j_{A,\mathrm{flux}}.
```

The accepted A structural source is

```math
S_A(J,h)
\equiv
\Delta K_{4,A}(J,h)
=
\zeta_A\,
\iota_A\!\left(
\mathcal A_\star(j_A^\flat)
\right).
```

$`\mathcal A_\star`$ and $`\iota_A`$ are the accepted typed structural-source and embedding interfaces. $`\zeta_A`$ is external to $`\iota_A`$; the equation therefore assumes no unstated homogeneity of the adapter. The source is $`K_4`$-valued. It is not itself $`H_{1,\mathrm{form}}`$, $`h_4`$, transport mobility, or a committed persistent carrier.

The realization decides how this source is consumed:

- CI places it inside the simultaneous current/geometry root;
- OS builds one predictor geometry from it and performs one fixed-geometry corrector;
- RG2b evaluates the accepted reconstructed section;
- PC writes it into the persistent carrier for future geometry;
- CI+PC consumes it immediately and writes the same root source into the persistent carrier.

A same-beat source record without an admitted geometry consumer is not structural cultivation. Conversely, a geometry consumer does not make the source a second current or resource transfer.

### 8.8 Continuity and post-continuity writer target

After the complete profile has produced one authoritative $`J_{C,A,k}`$, continuity writes the resource state exactly once:

```math
C_{k+1}
=
C_k
-
\Delta t_k\,B J_{C,A,k}
+
B_{\mathrm{ext},k}
+
S_{\mathrm{ext},k}.
```

The ordinary resource domain and charge budget are validated before a final-$`C`$-dependent writer consumes the post-continuity state. Every graph differential summary required by $`G_W`$ is then refreshed from $`C_{k+1}`$. The write target is

```math
W_{\mathrm{drv},A,k}
=
G_W\!\left(
C_{k+1},
J_{C,A,k}
\right).
```

The accepted downstream mediator is therefore the staged pair

```math
\mathcal D_{A,k}
=
\bigl(
C_{k+1},
J_{C,A,k}
\bigr),
```

together with the freshly reconstructed differential backend context. The writer may not use:

- pre-continuity $`C_k`$ differential caches;
- diagnostic $`j_A`$ in place of $`J_{C,A}`$;
- a stale or incoming current;
- a future next-beat current;
- an uncommitted geometry from a different realization;
- a direct second write to $`C`$.

### 8.9 Retained mobility writer

Let

```math
a_{A,k}
=
\exp\!\left(
-\frac{\Delta t_k}{\tau_A}
\right),
\qquad
0<a_{A,k}<1.
```

The accepted retained write is

```math
\log W_{A,k+1}
=
a_{A,k}\log W_{A,k}
+
\bigl(1-a_{A,k}\bigr)
\log W_{\mathrm{drv},A,k},
```

or equivalently,

```math
W_{A,k+1}
=
W_{A,k}^{\,a_{A,k}}
W_{\mathrm{drv},A,k}^{\,1-a_{A,k}},
```

with powers understood componentwise on the positive edge field.

This is one writer, not three ordered update operators. Its logarithmic increment is

```math
\Delta\log W_A
=
\bigl(1-a_A\bigr)
\bigl(
\log W_{\mathrm{drv},A}
-
\log W_A
\bigr).
```

The geometric interpolation preserves the accepted positive multiplicative domain when both inputs lie in that domain. It introduces no hidden optimizer, queue, prior target, clipping history, or post-update global normalization.

New $`W_{A,k+1}`$ cannot re-enter the beat-$`k`$ current solve. A profile that allows same-beat new-$`W`$ feedback would change the Markov state, derivative, root, and branch contract and therefore requires a new identity.

### 8.10 Formation, retention, and release in A

The accepted writer gives formation, retention, and release precise candidate-local meanings.

**Formation** is an attributable writer difference under a matched zero-forming-current control. The current-sensitive term in $`G_W(C_{k+1},J_{C,A,k})`$ changes $`W_{\mathrm{drv},A,k}`$ and therefore changes the authoritative $`W_{A,k+1}`$. Initialization of a nonneutral $`W_A`$ is not native formation.

**Retention** is the future causal availability of the nonneutral $`W_A`$ after the forming driver is absent. For a stationary no-forming target, the logarithmic residual is carried by $`a_A`$ per beat and continues to affect mobility, baseline current, relation, total current, and later writes while nonzero.

**Release** is the accepted convergence of that residual toward the stationary no-forming target under repeated no-forming-current beats. It is not administrative reset, clipping, silent overwrite, or an external cleanup producer.

A large $`\tau_A`$ or $`a_A`$ close to one is not evidence of formation or causal retention by itself. The design equation establishes a lawful retained transition. Runtime-reached formation, persistence, release, replay, and channel attribution remain verification obligations.

The complete direct retained-mobility recurrence is

```text
W_A,k
  -> Phi_A,k and J0_A,k
  -> J_C,A,k
  -> C_k+1 and W_drv,A,k
  -> W_A,k+1.
```

The explicit Read-Back-participating subloop is

```text
W_A,k and W_hat_A,k
  -> q_A,k
  -> j_A,k
  -> J_C,A,k
  -> C_k+1 and W_drv,A,k
  -> W_A,k+1.
```

Setting $`\chi_A=0`$ opens the explicit subloop while leaving the direct retained-mobility recurrence potentially active. This is why “read off” and “history off” are not interchangeable controls.

### 8.11 Initialization, migration, and lifecycle binding

The graph-generic history-free A initializer is a typed target-profile operation:

```text
target graph and context
  -> rebuild the declared deterministic target differential surfaces
  -> evaluate the accepted curvature-disabled G_W reference stage
  -> construct target W_A without source-profile A history
  -> perform target-profile readmission
  -> emit the direction-specific history-loss receipt
```

This initializer role is GRC-derived. The exact GRC9V3 base-conductance reconstruction used by the GRC9V4 specialization is a separate specialization binding and belongs in Appendix A.

The role above did not select the reference-current producer. The separately
accepted P9 policy in [§12.6](11-12-step-and-lifecycle.md#126-graph-generic-candidate-a-history-free-initializer)
supplies one target-only reference pass. This construction preserves the full
conductance law and the final admission rules of the target profile. Section
12.6.4 identifies the separate implementation evidence for C→A migration.

An A profile migration must transform or reconstruct:

- current $`C`$;
- reset $`C`$;
- current and reset $`W_A`$ where the target retains A history;
- realization-specific $`Z_{4,A}`$ where applicable;
- graph, context, profile identity, and $`Q_{\mathrm{target}}`$;
- information-loss and charge receipts.

Generic migration grammar does not select an initializer, preserve history automatically, or permit in-place reinterpretation of bytes under a new profile identity.

### 8.12 Candidate A controls and claim ceiling

The A family requires separate controls for:

- passive zero current;
- no forming input;
- read off, $`\chi_A=0`$;
- causal gain off, $`\zeta_A=0`$;
- writer off after an otherwise valid beat;
- retained-state frozen;
- carrier-neutral matched prepared state;
- direct retained-mobility path versus explicit read path;
- graph reorientation versus physical current-history reversal;
- post-continuity writer refresh;
- floor-active versus floor-inactive charts;
- initialization versus native formation;
- administrative reset versus native release;
- explicit-channel absorbability;
- realization-specific geometry consumption;
- topology, boundary, and cache rivals.

The accepted A content establishes:

- positive authoritative $`W_A`$;
- an accepted graph-generic curvature-disabled $`G_W`$;
- a staged instantaneous reference;
- a signed retained relation;
- regular total-current closure on its declared domain;
- one continuity write;
- one positive retained writer;
- a typed structural source;
- compatibility with each admitted realization under that realization’s own contract.

It does not establish:

- that A is inherited core;
- that A is preferred or unique;
- a universal physical unit interpretation;
- physical nonabsorbability of the explicit read channel;
- formed-branch reachability;
- runtime formation, post-input retention, or release;
- nonzero committed endpoint hysteresis;
- structural or temporal stability;
- validity through the floor boundary or a current singularity;
- a direct $`h_4\mapsto W_A`$ constitutive map.

---

## 9. Constitutive Family C: Derived $`C`$-Sector Hodge Response

Candidate C is the admitted revision-specific family in which an accepted sector selected from authoritative $`C`$ conditions a typed graph-Hodge response and hence the present physical current. The sector, selector, Hodge objects, identifications, resolvent, and read surfaces are derived. Candidate C does not add an independent retained coordinate merely to duplicate the information already carried by $`C`$.

This distinction is central:

```text
formal recurrence of a selected sector
  is not automatically
independent dynamical retention in a new state coordinate.
```

C nevertheless supplies a complete candidate-local transition because continuity writes $`C`$, the selected sector and Hodge package are rederived from the new $`C`$, and the resulting response can alter later current. The paper may describe this accepted resource-mediated write/read closure. It must not turn $`T_C`$ into hidden state or claim that the selected sector has demonstrated runtime post-input memory.

### 9.1 Authoritative state and derived chain

For a C profile without a realization-specific persistent carrier, the independent candidate state is

```math
X_{C,k}
=
C_k,
```

together with graph, context, complete-profile identity, reset state, charge target, and lifecycle metadata. A PC or CI+PC realization adds its declared $`Z_{4,C}`$ state through the realization axis. Candidate C itself writes no independent $`T_C`$, selector, Hodge, response, geometry, or current coordinate.

The accepted derived chain is

```text
complete-profile W_C,tr
  -> sibling H1_form,ref and M4,C constructors
authoritative C
  -> selector P_M
  -> selected sector T_C
  -> retained Hodge package H_M
H_M
  -> retained-stiffness potential Phi_0,C
  -> direct baseline current J_0,C
H_M and realization geometry h
  -> pre/reference-to-selected one-form identification I_4M
  -> Hodge Laplacian Delta_1,M
  -> ungated intrinsic resolvent Rhat_C,M
realization geometry h
  -> physical-current flat map G_J
J_0,C, I_4M, Rhat_C,M, and G_J
  -> once-gated physical Read-Back
  -> authoritative current
  -> continuity writes C
  -> all C-derived surfaces are rederived.
```

The selector, Hodge package, direct potential, and baseline current may be same-step functions of the realization geometry $`h`$. In CI they are evaluated inside the joint residual. In OS they are recomputed from scratch at the corrected geometry. In RG2b they are evaluated on the reconstructed section. In PC they are evaluated on the geometry generated by the committed carrier. These timing differences do not alter the C authority rule. $`W_{C,\mathrm{tr}}`$ is profile/reference context with no ordinary-beat writer; it is not Candidate C state.

### 9.2 Basis-independent selector and selected sector

At the current pre-read or trial geometry, define

```math
H_{1,\mathrm{form,pre}}
:=
H_{1,\mathrm{form}}(h).
```

On the current fixed-graph stratum, bind the remaining stage-labelled selector inputs by

```math
\boxed{
H_{0,\mathrm{pre}}
:=
H_0(h),
\qquad
B_{\mathrm{pre}}
:=
B.
}
```

The subscript `pre` identifies the current stage and the source coordinates of $`I_{4M}`$; it does not mean a fixed historical reference and does not authorize reuse of a stale Hodge cache in CI or OS. On this admitted stage package, form the symmetric vertex operator

```math
L_{0,\mathrm{sym,pre}}
=
H_{0,\mathrm{pre}}^{-1/2}
B_{\mathrm{pre}}
H_{1,\mathrm{form,pre}}
B_{\mathrm{pre}}^\top
H_{0,\mathrm{pre}}^{-1/2}.
```

For the declared threshold $`\Lambda_C`$, define the basis-independent spectral selector

```math
Q_M
=
\mathbf 1_{[0,\Lambda_C]}
\!\left(
L_{0,\mathrm{sym,pre}}
\right),
```

and transfer it to the physical vertex coordinates as

```math
P_M^\Delta
=
H_{0,\mathrm{pre}}^{-1/2}
Q_M
H_{0,\mathrm{pre}}^{1/2}.
```

The selected content is

```math
T_{C,k}
=
P_M^\Delta C_k.
```

The current accepted smooth stratum requires fixed topology and boundary semantics together with either:

- a fixed-rank selector under a strict spectral gap, or
- an explicitly declared boundary rule that determines what happens at the cutoff.

For a rank-$`m`$ fixed selector, the smooth chart requires

```math
\lambda_m
<
\Lambda_C
<
\lambda_{m+1}.
```

The normalized cutoff may be written in the accepted profile form

```math
\Lambda_C
=
\overline\Lambda_C\,
\sigma_{L,\mathrm{pre}},
```

where the scale and cutoff are profile-local and serialized. The selection is not chosen from an eigenvector basis after the fact; it is the functional-calculus projector of the declared symmetric operator.

When the complete profile makes the selector geometry-dependent, the notation $`P_M(h)`$ and

```math
T_C(h)
=
P_M(h)C_k
```

must retain the full causal path

```text
h -> P_M(h) -> T_C(h).
```

Omitting that path from a derivative or residual would remove a load-bearing dependence.

Selector-rank change, loss of gap, topology change, boundary change, or an undeclared cutoff tie is not an ordinary smooth C beat. It activates fail-closed or typed event/successor semantics.

### 9.3 Selected content to retained Hodge package

The `C-HM-STIFFNESS-BASELINE-v1` profile binds the exact positive stable-edge map $`W_{C,\mathrm{tr}}`$ introduced in §6.4. At reference geometry it supplies

```math
H_{1,\mathrm{form,ref}}=\operatorname{Diag}(W_{C,\mathrm{tr}}),
\qquad
M_{4,C}=\eta_C\operatorname{Diag}(W_{C,\mathrm{tr}}),
```

through separate typed constructors. Geometry may update the structural Hodge surface under the accepted geometry profile, but it does not update or inherit authority over $`M_{4,C}`$.

The accepted C construction first normalizes the selected vertex content:

```math
\rho_{C,v}
=
\tanh\!\left(
\frac{T_{C,v}}{C_{\mathrm{ref}}}
\right).
```

For an oriented edge $`e=(u,v)`$, define the sign-even edge content

```math
r_{C,e}
=
\frac{
\rho_{C,u}+\rho_{C,v}
}{2}.
```

The positive diagonal modulation is

```math
\mathsf D_C
=
\operatorname{Diag}\!\left(
\exp\!\left[
\frac{\kappa_{M,C}}{2}r_C
\right]
\right).
```

The retained Hodge package is then

```math
H_{0,M}
=
H_{0,\mathrm{pre}},
```

```math
H_{1,\mathrm{form},M}
=
\mathsf D_C
H_{1,\mathrm{form,pre}}
\mathsf D_C.
```

Equivalently, its logarithmic edge modulation satisfies

```math
\log(\mathsf D_C^2)
=
\kappa_{M,C}\operatorname{Diag}(r_C).
```

The map is positive on the accepted finite selected-content domain. It assigns the selected C content constitutive authority over the one-form Hodge package without making $`T_C`$ or $`H_{1,\mathrm{form},M}`$ an independently written coordinate.

$`\kappa_{M,C}=0`$ removes the selected-content modulation and returns $`H_{1,\mathrm{form},M}`$ to the supplied pre/generated Hodge package $`H_{1,\mathrm{form,pre}}`$. At $`h=h_{\mathrm{ref}}`$, this is the reference Hodge package. This is a geometry-condition ablation. It is not automatically the same as $`\chi_C=0`$, which removes explicit causal Read-Back while leaving the conditioned baseline geometry available where the profile declares it.

The C modulation is sign-even with respect to arbitrary stored-edge coordinate reversal. That coordinate covariance does not imply invariance under a physical reversal of the activity history, because such a reversal may change $`C`$ and hence the selected content.

### 9.4 Pre/reference-to-selected one-form identification and Hodge Laplacian

The accepted pre/reference-form-to-selected/retained-form identification is

```math
I_{4M}
=
H_{1,\mathrm{form},M}
H_{1,\mathrm{form,pre}}^{-1},
```

with inverse

```math
I_{4M}^{-1}
=
H_{1,\mathrm{form,pre}}
H_{1,\mathrm{form},M}^{-1}.
```

When geometry is active, the full notation is

```math
I_{4M}
=
I_{4M}(T_C,h),
```

because both the selected content and the current geometry can affect the Hodge package. This explicit dependence is load-bearing in CI and OS.

The accepted one-form Hodge Laplacian on the admitted selected one-form space is

```math
\Delta_{1,M}
=
B^\top
H_{0,M}^{-1}
B
H_{1,\mathrm{form},M}.
```

Its domain, codomain, and metric are part of the profile. Equal matrix dimensions do not permit the selected, physical-flux, and structural-flat spaces to be identified without the accepted maps.

### 9.5 Ungated resolvent and once-gated Read-Back

The final accepted intrinsic C response is the **ungated** resolvent

```math
\widehat R_{C,M}
=
\left(
I+\tau_C\Delta_{1,M}
\right)^{-1}.
```

The hat is used here to keep the final convention visible. Historical D5-v2 notation placed $`\chi_C`$ inside a symbol called $`R_{C,M}`$. D6-v2, D7-v2, the accepted realization records, and D10.2 use an ungated intrinsic response and apply $`\chi_C`$ exactly once to the causal read. The paper follows the final accepted convention and does not combine the two notations.

For physical flux current $`J`$, first lower it with the accepted structural flat map and transfer it to the selected retained coordinates. The intrinsic response is

```math
r_C^\flat(J,h)
=
I_{4M}(T_C,h)^{-1}
\widehat R_{C,M}(T_C,h)
I_{4M}(T_C,h)
G_J(h)J.
```

The causal read is

```math
j_C^\flat(J,h)
=
\chi_C\,r_C^\flat(J,h),
```

and its physical-flux representation is

```math
j_{C,\mathrm{flux}}(J,h)
=
G_J(h)^{-1}
j_C^\flat(J,h).
```

This chain preserves four distinct operations:

```text
physical flux J
  -> structural flat current G_J(h)J
  -> selected-coordinate identification I_4M
  -> intrinsic resolvent Rhat_C,M
  -> inverse identification
  -> one causal gate chi_C
  -> physical-flux sharp map.
```

$`\widehat R_{C,M}`$ may remain a diagnostic intrinsic response when $`\chi_C=0`$, but it has no explicit causal read consumer. A second multiplication by $`\chi_C`$ anywhere in the resolvent, structural source, or total-current equation would change the accepted profile.

### 9.6 Baseline and fixed-geometry total-current closure

The retained Hodge package is load-bearing in the direct Candidate C baseline. Define the unnormalized retained vertex stiffness

```math
\mathcal L_{0,M}(T_C,h)
=B H_{1,\mathrm{form},M}(T_C,h)d_0.
```

The exact direct potential is

```math
\boxed{
\Phi_{0,C}(C,T_C,h,U)
=\kappa_{\Phi,C}
B H_{1,\mathrm{form},M}(T_C,h)d_0C
-V'_{C,U}(C).
}
```

Equivalently,

```math
\Phi_{0,C}=\Phi_{G,C}+\Delta\Phi_{M,C},
```

with

```math
\Phi_{G,C}
=\kappa_{\Phi,C}B H_{1,\mathrm{form}}(h)d_0C
-V'_{C,U}(C),
```

```math
\Delta\Phi_{M,C}
=\kappa_{\Phi,C}
B\left(H_{1,\mathrm{form},M}-H_{1,\mathrm{form}}(h)\right)d_0C.
```

The baseline physical edge flux is

```math
\boxed{
J_{0,C}(C,T_C,h,U)
=-M_{4,C}d_0\Phi_{0,C}(C,T_C,h,U).
}
```

The exact inherited reference reduction sets

```math
\kappa_{M,C}=0,
\qquad
h=h_{\mathrm{ref}},
\qquad
H_{1,\mathrm{form},M}
=
\operatorname{Diag}(W_{C,\mathrm{tr}}).
```

It gives

```math
\boxed{
\Phi_{0,C,i}
=
\kappa_{\Phi,C}
\sum_j
W_{C,\mathrm{tr},ij}(C_i-C_j)
-V'_{C,U,i}(C_i),
}
```

and

```math
\boxed{
J_{0,C,e}
=
-\eta_CW_{C,\mathrm{tr},e}
(B^\top\Phi_{0,C})_e.
}
```

This is the exact inherited scalar-mobility potential-flow form. The reduction does not identify $`M_{4,C}`$, $`H_{1,\mathrm{form},M}`$, or $`G_J`$ as one typed object.

It is prepared before the fixed-geometry total-current solve, so

```math
D_JJ_{0,C}=0
```

inside that solve. This closes the former $`J_{0,C}`$ authority gap without deriving mobility from the retained Hodge geometry.

The selected component uses the exact internal unit contract:

| Quantity | Unit |
|---|---|
| $`C`$, $`C_{\mathrm{ref}}`$ | $`[C]`$ |
| clock | $`[t]`$ |
| $`J_{0,C}`$, $`J_{C,C}`$ | $`[J]=[C]/[t]`$ |
| $`H_{1,\mathrm{form}}`$, $`W_{C,\mathrm{tr}}`$ | $`[H_1]`$ |
| $`\Phi_{0,C}`$, $`V'_{C,U}`$ | $`[\Phi]`$ |
| $`\kappa_{\Phi,C}`$ | $`[\Phi]/([H_1]\,[C])`$ |
| $`M_{4,C}`$ | $`[J]/[\Phi]`$ |
| $`\eta_C`$ | $`[J]/([\Phi]\,[H_1])`$ |
| $`r_C`$, $`\mathsf D_C`$, $`\kappa_{M,C}`$ | dimensionless |

Only $`d_0\Phi_{0,C}`$ enters current, so the potential is defined modulo one vertex constant per connected component. The selected profile uses the unnormalized stiffness $`BH_{1,\mathrm{form},M}d_0`$ on a finite live graph with closed/no-flux boundary, positive bounded Hodge data and $`W_{C,\mathrm{tr}}`$, a fixed-rank strict-gap selector stratum, and the existing regular total-current block. Replacing this stiffness with a normalized operator defines a different profile.

`C-HM-STIFFNESS-BASELINE-v1` is an enabled GRC-v4 Candidate C law. It is not evaluated, substituted, or used as an approximation on the disabled GRC9V3 branch. Disabled behavior remains owned by the GRC9V4 specialization's exact legacy dispatch on the domain where the legacy target is defined.

#### 9.6.1 Total-current closure and regularity

At fixed admitted geometry, the C physical current satisfies

```math
J_{C,C}
=
J_{0,C}
+
\zeta_C
j_{C,\mathrm{flux}}(J_{C,C},h).
```

In the selected one-form coordinates, let

```math
R_{C,M}
\equiv
\widehat R_{C,M}
=
\left(
I+\tau_C\Delta_{1,M}
\right)^{-1}.
```

The accepted post-v2 Hodge correction requires the full physical-flux to selected-form identification

```math
Q_C(T_C,h)
=
I_{4M}(T_C,h)
G_J(h).
```

The corresponding ungated physical-flux response is

```math
\widehat R_{C,\mathrm{flux}}(T_C,h)
=
Q_C(T_C,h)^{-1}
\widehat R_{C,M}(T_C,h)
Q_C(T_C,h).
```

Thus the physical algebraic closure is

```math
J_{C,C}
=
J_{0,C}
+
\zeta_C\chi_C
\widehat R_{C,\mathrm{flux}}J_{C,C},
```

hence

```math
L_{C,\mathrm{flux}}
=
I-\zeta_C\chi_C\widehat R_{C,\mathrm{flux}},
```

```math
J_{C,C}
=
L_{C,\mathrm{flux}}^{-1}J_{0,C},
```

on the exact regular domain.

If $`\nu_i`$ are the nonnegative eigenvalues of the accepted retained-coordinate Hodge Laplacian, then the intrinsic response eigenvalues are

```math
r_i
=
\frac{1}{1+\tau_C\nu_i}.
```

The exact retained-coordinate regularity condition is

```math
1-\zeta_C\chi_C r_i
\neq 0
\qquad
\text{for every admitted mode }i.
```

For the accepted nonnegative-gain profile,

```math
\tau_C>0,
\qquad
0\leq\zeta_C\leq\overline\zeta_C<1,
```

provides the retained-coordinate inverse margin. Harmonic modes have $`r_i=1`$, so $`\zeta_C\chi_C=1`$ is singular and remains outside the admitted profile.

Exact physical-flux invertibility transfers by similarity, not by equality of singular values:

```math
L_{C,\mathrm{flux}}
=
Q_C^{-1}
\left(
I-\zeta_C\chi_C\widehat R_{C,M}
\right)
Q_C.
```

At the reference geometry, define

```math
Q_{C,\mathrm{ref}}
=
I_{4M}(T_{C,\mathrm{ref}},h_{\mathrm{ref}})
G_J(h_{\mathrm{ref}}),
```

```math
\widehat R_{C,\mathrm{flux,ref}}
=
Q_{C,\mathrm{ref}}^{-1}
\widehat R_{C,M,\mathrm{ref}}
Q_{C,\mathrm{ref}},
```

and

```math
L_{C,\mathrm{flux,ref}}
=
I-\zeta_C\chi_C
\widehat R_{C,\mathrm{flux,ref}}.
```

Then

```math
L_{C,\mathrm{flux,ref}}
=
Q_{C,\mathrm{ref}}^{-1}
\left(
I-\zeta_C\chi_C
\widehat R_{C,M,\mathrm{ref}}
\right)
Q_{C,\mathrm{ref}}.
```

Exact invertibility therefore transfers. The retained singular-value margin does not transfer unchanged. A physical inverse estimate additionally depends on the identification condition number:

```math
\left\|
L_{C,\mathrm{flux,ref}}^{-1}
\right\|
\leq
\frac{
\operatorname{cond}(Q_{C,\mathrm{ref}})
}{
1-\overline\zeta_C
},
```

under the accepted retained contraction bound and finite identification condition number.

This distinction prevents a retained-space positivity or contraction result from being mislabeled as a physical Euclidean norm theorem.

#### 9.6.2 Baseline derivative and covariance surface

On the admitted smooth fixed-graph stratum,

```math
\begin{aligned}
\delta H_{1,\mathrm{form},M}
={}&(\delta\mathsf D_C)H_{1,\mathrm{form}}\mathsf D_C\\
&+\mathsf D_C(\delta H_{1,\mathrm{form}})\mathsf D_C\\
&+\mathsf D_CH_{1,\mathrm{form}}(\delta\mathsf D_C),
\end{aligned}
```

```math
\begin{aligned}
\delta\Phi_{0,C}
={}&\kappa_{\Phi,C}B(\delta H_{1,\mathrm{form},M})d_0C
+\kappa_{\Phi,C}BH_{1,\mathrm{form},M}d_0\delta C\\
&-D_CV'_{C,U}(C)[\delta C]
+D_U\Phi_{0,C}[\delta U],
\end{aligned}
```

```math
\delta J_{0,C}
=-(\delta M_{4,C})d_0\Phi_{0,C}
-M_{4,C}(\delta d_0)\Phi_{0,C}
-M_{4,C}d_0\delta\Phi_{0,C}.
```

For an ordinary same-profile fixed-graph variation, $`\delta M_{4,C}=\delta d_0=0`$. Under a vertex permutation and signed edge permutation, $`\Phi_{0,C}`$ and $`J_{0,C}`$ transform in their declared vertex and physical-flux spaces. This design-level covariance result does not discharge executable covariance or solver conformance. These equations are governed by `D11-C-EC-C-J0-DERIVATIVE` and `D11-C-EC-C-J0-COVARIANCE`.

### 9.7 Structural source from the C read

The accepted C structural source is

```math
S_C(J,h)
\equiv
\Delta K_{4,C}(J,h)
=
\zeta_C\,
\iota_C\!\left(
\mathcal A_\star(j_C^\flat(J,h))
\right).
```

As in A, $`\zeta_C`$ is external to $`\iota_C`$ and is applied once. $`\chi_C`$ has already been applied once in $`j_C^\flat`$ and is not repeated inside the source.

The exact switch contracts are:

```text
chi_C = 0
  -> j_C^flat = 0
  -> j_C,flux = 0
  -> no read-derived structural source

zeta_C = 0
  -> authoritative current reduces to J0_C
  -> no read-derived structural source
```

An ungated intrinsic response $`r_C^\flat`$ may remain diagnostically defined under $`\zeta_C=0`$, but it has no causal consumer. The $`K_4`$ source is consumed according to the realization in §10 and is not itself a committed C state coordinate.

### 9.8 Write-back through authoritative $`C`$

After the complete profile has produced one authoritative $`J_{C,C,k}`$, continuity writes

```math
C_{k+1}
=
C_k
-
\Delta t_k\,B J_{C,C,k}
+
B_{\mathrm{ext},k}
+
S_{\mathrm{ext},k}.
```

Candidate C has no second independent writer. Its future selected content is rederived:

```math
T_{C,k+1}
=
P_{M,k+1}^\Delta C_{k+1}.
```

The exact bookkeeping identity is

```math
T_{C,k+1}-T_{C,k}
=
P_{M,k}^\Delta
\bigl(
C_{k+1}-C_k
\bigr)
+
\bigl(
P_{M,k+1}^\Delta-P_{M,k}^\Delta
\bigr)
C_{k+1}.
```

The first term is selected content change under the old selector. The second is selector or basis motion. These two mechanisms must be reported separately. On a fixed-selector stratum the second term vanishes, giving

```math
T_{C,k+1}-T_{C,k}
=
P_M^\Delta
\bigl(
C_{k+1}-C_k
\bigr).
```

All future C surfaces are then rederived in the accepted order:

```text
C_k+1
  -> P_M,k+1
  -> T_C,k+1
  -> H_M,k+1
  -> I_4M,k+1 and Delta_1,M,k+1
  -> Rhat_C,M,k+1
  -> future Read-Back.
```

This is a complete resource-mediated write/read recurrence. It does not authorize a hidden $`T_C`$ writer, holding $`T_C`$ fixed while $`C`$ and its selector evolve off-manifold, or calling generic projector motion “retained formation.”

### 9.9 Candidate C controls

Candidate C requires controls that respect its derived-state ontology:

- $`\kappa_{M,C}=0`$ makes $`\mathsf D_C=I`$, removes selected-content Hodge modulation, and returns the direct baseline to the supplied generated geometry;
- $`\chi_C=0`$ removes the explicit causal read while the retained-Hodge-conditioned direct baseline remains active;
- $`\zeta_C=0`$ gives $`J_{C,C}=J_{0,C}`$ and removes the read contribution from authoritative current and structural source;
- $`\tau_C=0`$ removes only resolvent filtering from the explicit response and does not remove the direct retained-Hodge-conditioned baseline;
- matched selected-content versus matched-complement interventions test whether selected content is load-bearing;
- fixed-rank and strict-gap controls isolate smooth selector strata;
- selector-motion and selected-content-change terms are reported separately;
- physical current-history reversal is distinct from edge-coordinate reversal;
- a derived response cache cannot be altered independently;
- a frozen $`T_C`$ counterfactual is admissible only if it corresponds to a lawful matched authoritative $`C`$ state;
- topology, boundary, graph measure, and context rivals remain explicit;
- retained-coordinate conditioning and physical-flux conditioning remain separately reported.

Statements inherited from earlier tranches that $`\tau_C=0`$ removes retained selectivity apply only to the explicit resolvent response channel. They do not switch off the D11-C direct baseline.

There is no generic C `write_off` switch analogous to disabling A’s independent mobility writer. Turning off continuity would alter the resource dynamics, not isolate a separate C writer. A lawful write attribution must therefore use matched current or matched authoritative-$`C`$ interventions within the declared profile.

### 9.10 Candidate C claim ceiling

The accepted C content establishes:

- $`C`$-only candidate authority;
- a basis-independent selected-sector contract;
- a positive retained Hodge package on the admitted domain;
- typed pre/reference-to-selected and inverse one-form identifications;
- one exact positive $`W_{C,\mathrm{tr}}`$ profile/reference map with separately typed Hodge and mobility constructors;
- the retained-Hodge stiffness potential $`\Phi_{0,C}`$ and exact direct baseline current $`J_{0,C}=-M_{4,C}d_0\Phi_{0,C}`$;
- internal units, gauge, domain, covariance, derivative, control, and lifecycle contracts for `C-HM-STIFFNESS-BASELINE-v1`;
- an ungated regular resolvent;
- a once-gated physical Read-Back;
- exact fixed-geometry current regularity under the accepted bounds;
- a typed $`K_4`$ structural source;
- resource-mediated future rederivation;
- compatibility with each admitted realization under its own domain and stage contract.

It does not establish:

- an independent $`T_C`$ or Hodge history state;
- smooth passage through selector-rank or topology boundaries;
- physical nonabsorbability of the C read;
- an unchanged physical singular-value margin under non-isometric identification;
- runtime selected-sector formation, retention, release, or mediation;
- a general nonidentity committed endpoint effect;
- global coupled-root uniqueness;
- runtime serialization or target-event conformance for $`W_{C,\mathrm{tr}}`$;
- physical nonabsorbability, uniqueness, or preference of the selected direct baseline;
- structural or temporal stability;
- that C is preferred, unique, or inherited core.

The phrase “retained sector” in this paper refers to the accepted constitutive role and cross-beat resource-mediated recurrence, not to an additional serialized carrier or an already demonstrated post-input memory regime. `D11-C-CL-O-001` closes the design-level baseline law boundedly; it does not discharge the associated implementation, serialization/event, or specification-propagation obligations.

---

## 10. Geometry-Temporal Realization Families

The constitutive family and the geometry-temporal realization answer different questions.

A constitutive family specifies:

```text
what representation conditions the present beat;
how it is read into current;
what candidate state is authoritative;
what transition makes the representation available later.
```

A realization specifies:

```text
when generated geometry is consumed;
whether current and geometry are solved simultaneously or in stages;
whether geometry is reconstructed from candidate state;
whether an independent K_4 history carrier persists;
how realization-local failure, reset, and migration behave.
```

The accepted initial population contains five realizations:

```math
\mathrm{CI},\qquad
\mathrm{OS},\qquad
\mathrm{RG2b},\qquad
\mathrm{PC},\qquad
\mathrm{CI+PC}.
```

Each is crossed with A and C. The resulting ten complete profiles are distinct because their state, stage order, root or reconstruction law, history authority, and lifecycle consequences differ. They are not ranked, and they are not a theorem that every possible GRC-v4 realization belongs to this list.

### 10.1 Common realization interfaces

For candidate $`a\in\{A,C\}`$, let:

- $`X_{a,k}`$ be the authoritative candidate state at beat $`k`$;
- $`U_k`$ be the declared same-step input and fixed profile context;
- $`J_{0,a}`$ be the candidate-specific baseline current;
- $`j_{a,\mathrm{flux}}`$ be the accepted explicit Read-Back current in physical flux coordinates;
- $`S_a(J,h)=\Delta K_{4,a}(J,h)`$ be the accepted $`K_4`$-valued structural source;
- $`H_{\mathrm{profile}}`$ be the accepted geometry profile;
- $`\Phi_a`$ be the complete candidate transition and commit map.

For RG2b, the notation

```math
C_a(h;X,U)
:=
\text{the accepted candidate-}a\text{ physical-current solution at fixed }h
```

denotes a current-solution operator, not the authoritative resource $`C`$. For the bounded PC and CI+PC domains, $`K_{X,a}`$ denotes the compact admitted base-state chart for candidate $`a`$, and $`\mathcal H_{\mathrm{adm}}`$ denotes the admitted geometry class on which the selected profile and current solve remain lawful.

Throughout the candidate and realization equations, $`H_{\mathrm{profile}}(K)`$ is shorthand for the same complete-profile map $`H_{\mathrm{profile}}(K,h_{4,\mathrm{ref}},U_k;\Theta_p)`$ with the reference geometry, same-step context, and complete-profile metadata already bound. Likewise, omitted $`U_k`$ or complete-profile arguments of $`J_{0,a}`$, selectors, and response operators remain bound to the current admitted beat; omission does not define another map or permit a stale context.

These symbols name accepted interfaces. They do not erase the different A and C equations. In particular:

- A retains authoritative $`W_A`$ and writes it after continuity;
- C writes only $`C`$ and rederives its selected sector and Hodge package;
- the selected realization may add $`Z_{4,a}`$ to the state;
- only final authoritative physical current enters continuity;
- current, geometry, selectors, and response objects are same-step derived unless a complete profile explicitly makes a structural carrier authoritative.

Every realization is fail-closed. A domain loss, singular or underconditioned required block, missing or multiple inadmissible root, nonfinite result, failed residual or reconstruction condition, failed charge or state validation, or departure from the declared chart commits nothing.

### 10.2 Coupled Implicit — CI

CI closes current and generated geometry simultaneously. Its joint same-step unknown is

```math
Y_a
=
(J_a,h_a),
```

or the equivalent typed tuple used by the profile. The root contract is

```math
F_a(Y_a;X_{a,k},U_k)
=
0.
```

$`J_a`$ and $`h_a`$ are algebraic variables of the current beat. They are not persistent state. Only the unique regular local branch connected to the accepted $`\kappa_H=0`$ reference branch is admitted.

#### 10.2.1 Candidate A CI root

Candidate A uses the reference-relative geometry consumer from §8.2:

```math
\Delta_0(h)
=
H_{0,\mathrm{ref}}^{-1}
B
H_{1,\mathrm{form}}(h)
B^\top,
```

```math
\Phi_A^{CI}(C,W_A,h)
=
\Phi_A^{D7}(C,W_A)
+
\kappa_{Ah}
\bigl[
\Delta_0(h)-\Delta_0(h_{\mathrm{ref}})
\bigr]C,
```

```math
J_{0,A}^{CI}(C,W_A,h)
=
-M_{4,A}(W_A)d_0\Phi_A^{CI}(C,W_A,h).
```

Inside every residual evaluation, in this order, it reconstructs

```math
\widehat W_A(h)
=
G_W\!\left(
C_k,
J_{0,A}^{CI}(C_k,W_{A,k},h)
\right),
```

```math
q_A(h)
=
\frac{
W_{A,k}-\widehat W_A(h)
}{
W_{A,k}+\widehat W_A(h)
},
```

```math
j_{A,\mathrm{flux}}(J,h)
=
\chi_A
\operatorname{Diag}\!\bigl(q_A(h)\bigr)J,
```

```math
j_A^\flat(J,h)
=
G_J(h)j_{A,\mathrm{flux}}(J,h),
```

```math
S_A(J,h)
=
\Delta K_{4,A}(J,h)
=
\zeta_A
\iota_A\!\left(
\mathcal A_\star(j_A^\flat(J,h))
\right).
```

The joint root is

```math
F_{J,A}
=
J
-
J_{0,A}^{CI}(C_k,W_{A,k},h)
-
\zeta_A j_{A,\mathrm{flux}}(J,h)
=
0,
```

```math
F_{h,A}
=
h
-
H_{\mathrm{profile}}\!\left(
K_{4,\mathrm{base}}
+
S_A(J,h),
h_{4,\mathrm{ref}},
U_k
\right)
=
0.
```

$`\widehat W_A(h)`$ is not frozen outside the root. Reusing a value from a prior residual evaluation would alter the derivative and root map. After a regular root, only $`J_A^\star`$ enters continuity; the unchanged post-continuity A writer then produces $`W_{A,k+1}`$.

The admitted A-CI branch is the unique local branch selected by the preregistered bounded self-map and contraction conditions and connected to the $`\kappa_H=0`$ reference solution. The contraction result is local and profile-specific. It does not imply global uniqueness, global convergence from arbitrary solver seeds, or stability of the complete transition.

#### 10.2.2 Candidate C CI root

For Candidate C, every trial geometry carries the full accepted chain

```text
h
  -> P_M(h)
  -> T_C(h)=P_M(h)C_k
  -> H_M(T_C,h)
H_M(T_C,h)
  -> Phi_0,C(C_k,T_C,h,U_k)
  -> J_0,C(C_k,T_C,h,U_k)
H_M(T_C,h) and h
  -> I_4M(T_C,h)
  -> Delta_1,M(T_C,h)
  -> Rhat_C,M(T_C,h)
h
  -> G_J(h)
J_0,C, I_4M, Rhat_C,M, and G_J
  -> the fixed-h Candidate C current contribution inside the joint root.
```

The read and source are

```math
r_C^\flat(J,h)
=
I_{4M}(T_C,h)^{-1}
\widehat R_{C,M}(T_C,h)
I_{4M}(T_C,h)
G_J(h)J,
```

```math
j_C^\flat(J,h)
=
\chi_C r_C^\flat(J,h),
```

```math
j_{C,\mathrm{flux}}(J,h)
=
G_J(h)^{-1}j_C^\flat(J,h),
```

```math
S_C(J,h)
=
\Delta K_{4,C}(J,h)
=
\zeta_C
\iota_C\!\left(
\mathcal A_\star(j_C^\flat(J,h))
\right).
```

The C joint root is

```math
F_{J,C}
=
J
-
J_{0,C}(C_k,T_C(h),h,U_k)
-
\zeta_Cj_{C,\mathrm{flux}}(J,h)
=
0,
```

```math
F_{h,C}
=
h
-
H_{\mathrm{profile}}\!\left(
K_{4,\mathrm{base}}
+
S_C(J,h),
h_{4,\mathrm{ref}},
U_k
\right)
=
0.
```

The accepted local theorem applies on a fixed-topology, smooth SPD, fixed-selector-rank stratum with strict gap and regular current block. At $`\kappa_H=0`$ the reference joint Jacobian is block triangular with the regular physical-flux current block and identity geometry block. The implicit-function argument then supplies an existential neighborhood and a unique smooth local branch connected to that reference.

Exactly one self-consistent regular root on the preregistered branch is admitted. Zero roots, multiple regular roots without the accepted branch identity, disconnected roots, singular roots, and nonfinite roots fail closed. After a valid root, physical $`J_C^\star`$ enters continuity and only $`C_{k+1}`$ commits as candidate state. All C selector and Hodge surfaces are rederived.

#### 10.2.3 CI claim ceiling

CI establishes a bounded simultaneous realization for A and C. It does not establish:

- a global current/geometry branch;
- numeric branch radius;
- global root uniqueness;
- arbitrary-seed solver convergence;
- complete-step stability;
- continuation-spectrum identity;
- persistence of geometry beyond the current beat;
- an independent geometry state.

### 10.3 Operator Split — OS

OS replaces the simultaneous root with one frozen ordered pass:

```text
X_k
  -> J^(0)
  -> j_flat^(0)
  -> Delta K4^(0)
  -> h^(1)
  -> J^(1)
  -> X_(k+1).
```

There is exactly one predictor, one geometry update, one fixed-geometry corrector, and one atomic commit. $`J^{(1)}`$ cannot retroactively alter $`h^{(1)}`$. A second predictor–geometry–corrector cycle or a different order is a new complete-profile identity, not a numerical improvement to the accepted OS row.

#### 10.3.1 Candidate A OS

At $`h_{\mathrm{ref}}`$, solve the accepted fixed-geometry A current to obtain $`J_A^{(0)}`$. Use the accepted once-gated read to form

```math
j_A^{\flat,(0)}
=
G_J(h_{\mathrm{ref}})
\chi_A\operatorname{Diag}(q_A^{(0)})J_A^{(0)},
```

```math
S_A^{(0)}
=
\zeta_A
\iota_A\!\left(
\mathcal A_\star(j_A^{\flat,(0)})
\right),
```

and

```math
h_A^{(1)}
=
H_{\mathrm{profile}}\!\left(
K_{4,\mathrm{base}}+S_A^{(0)}
\right).
```

At fixed $`h_A^{(1)}`$, use

```math
\Phi_A^{OS}
=
\Phi_A^{D7}
+
\kappa_{Ah}
\bigl[
\Delta_0(h_A^{(1)})
-
\Delta_0(h_{\mathrm{ref}})
\bigr]C_k.
```

Recompute, without predictor-cache authority,

```text
Phi_A^OS
  -> J0_A^OS
  -> W_hat_A
  -> q_A
  -> full fixed-h A current solve J_A^(1).
```

Only $`J_A^{(1)}`$ enters continuity. All writer differential summaries are refreshed from $`C_{k+1}`$, and the unchanged A writer produces $`W_{A,k+1}`$. $`W_A`$ remains the sole mobility authority; $`h_A^{(1)}`$ has no direct writer authority.

#### 10.3.2 Candidate C OS

At $`h_{\mathrm{ref}}`$, solve

```math
J_C^{(0)}
=
J_{0,C}\!\left(
C_k,T_C(h_{\mathrm{ref}}),h_{\mathrm{ref}},U_k
\right)
+
\zeta_C
j_{C,\mathrm{flux}}\!\left(
J_C^{(0)},h_{\mathrm{ref}}
\right).
```

Form

```math
j_C^{\flat,(0)}
=
\chi_C
I_{4M}^{-1}
\widehat R_{C,M}
I_{4M}
G_J
J_C^{(0)},
```

with every operator evaluated at the accepted predictor stage, then

```math
S_C^{(0)}
=
\zeta_C
\iota_C\!\left(
\mathcal A_\star(j_C^{\flat,(0)})
\right),
```

```math
h_C^{(1)}
=
H_{\mathrm{profile}}\!\left(
K_{4,\mathrm{base}}+S_C^{(0)}
\right).
```

At fixed $`h_C^{(1)}`$, recompute the complete chain

```text
P_M
  -> T_C
  -> H_M
H_M
  -> Phi_0,C
  -> J0_C
H_M and h_C^(1)
  -> I_4M
  -> Delta_1,M
  -> Rhat_C,M
h_C^(1)
  -> G_J
J0_C, I_4M, Rhat_C,M, and G_J
  -> full fixed-h Candidate C current solve J_C^(1)
```

and solve

```math
J_C^{(1)}
=
J_{0,C}\!\left(
C_k,T_C(h_C^{(1)}),h_C^{(1)},U_k
\right)
+
\zeta_C
j_{C,\mathrm{flux}}\!\left(
J_C^{(1)},h_C^{(1)}
\right).
```

Only $`J_C^{(1)}`$ enters continuity. Only $`C_{k+1}`$ commits as Candidate C state. Predictor selectors, Hodge objects, resolvents, currents, and geometry have no corrector or next-beat authority.

#### 10.3.3 Split-consistency residual

The final current generally generates a different geometry from the predictor current. Define

```math
\widehat h^{(1)}
=
H_{\mathrm{profile}}\!\left(
K_{4,\mathrm{base}}
+
S_a(J^{(1)},h^{(1)})
\right),
```

```math
r_{h,a}^{OS}
=
h_a^{(1)}
-
\widehat h_a^{(1)}.
```

Let $`F_a^{CI}=(F_{J,a},F_{h,a})`$ be the accepted coupled root. Because the corrector solves the current equation exactly at fixed $`h_a^{(1)}`$,

```math
F_a^{CI}
\bigl(
J_a^{(1)},h_a^{(1)}
\bigr)
=
\bigl(
0,r_{h,a}^{OS}
\bigr).
```

The split is therefore exactly current-consistent with the coupled constitutive equations. Its deliberate defect is the unreclosed geometry fixed point. A nonzero $`r_h^{OS}`$ is not automatically a failed OS step; it is reported as part of the profile’s evidence and domain contract.

On the named floor-inactive A and fixed-rank strict-gap C smooth charts, the accepted local bounds make the geometry defect quadratic in the structural coupling under the declared Lipschitz and bounded-source hypotheses. Those are conditional local bounds, not an assumption that $`r_h^{OS}=O(\Delta t)`$ or a uniform numerical guarantee.

#### 10.3.4 OS claim ceiling

OS establishes a bounded one-pass same-beat geometry feedback realization. It does not establish:

- equality with CI;
- an iterative convergence theorem;
- zero split residual;
- an automatic $`\Delta t`$ truncation order;
- global regularity;
- persistent geometry history;
- nonzero committed endpoint effect merely because $`h^{(1)}`$ is consumed by the corrector.

### 10.4 Reconstructed Geometry — RG2b

The reconstructed-geometry investigation separated three questions.

1. An exact same-beat evaluator of the CI fixed point is CI-equivalent, not a new temporal family.
2. Local reconstruction of geometry from the poststate of an already complete CI or OS step is a property of that family, not a new realization.
3. A lagged invariant-section architecture with no persistent geometry is a genuinely distinct bounded realization. This accepted family is RG2b.

The RG2b order is

```text
X_a,k
  -> h_a,k = Gamma_a(X_a,k)
  -> accepted fixed-h current and candidate transition
  -> generated h_a,k+
  -> X_a,k+1,
```

with the invariance requirement

```math
h_{a,k+}
=
\Gamma_a(X_{a,k+1}).
```

Let

```math
\Psi_{a,\Gamma}(X)
=
\Phi_{a,\mathrm{lag}}\!\left(
X,\Gamma(X)
\right),
```

and

```math
G_{a,\kappa}(X,h)
=
H_{\mathrm{profile}}\!\left(
K_{4,\mathrm{base}}
+
S_a(C_a(h;X,U),h)
\right).
```

The exact invariant-section equation is

```math
\Gamma_a\!\left(
\Psi_{a,\Gamma_a}(X)
\right)
=
G_{a,\kappa}\!\left(
X,\Gamma_a(X)
\right).
```

Equivalently, the accepted graph transform fixes $`\Gamma_a`$:

```math
\Gamma_a
=
\mathcal T_a\Gamma_a.
```

At $`\kappa_H=0`$,

```math
G_{a,0}(X,h)
=
h_{\mathrm{ref}},
```

so

```math
\Gamma_{a,0}(X)
=
h_{\mathrm{ref}}
```

is the exact neutral invariant section.

The positive result is relative to a frozen family-local extension profile in finite-dimensional coordinates. Choose nested compact charts

```math
K_-\Subset K\Subset U
```

inside the admitted smooth domain. The extension agrees exactly with the candidate maps on $`K`$, returns to the identity state map and $`h_{\mathrm{ref}}`$ outside a compact neighborhood, preserves the required bounds, and is graph-relabeling and orientation equivariant. It is profile configuration, not runtime state or tuning.

On the admitted section class, the graph transform is a value-radius and Lipschitz self-map with $`C^0`$ contraction factor

```math
q_0<1,
```

and the base maps satisfy the fixed-domain containment

```math
\Psi_{a,\Gamma}(K_-)
\subseteq
K.
```

The result supplies one deterministic family-local Lipschitz section $`\Gamma_a`$. It serializes no $`h`$, previous root, branch token, solver history, or hidden continuation label. For A, $`\Gamma_A`$ is a deterministic function of $`(C,W_A)`$ and context. For C, $`\Gamma_C`$ is a deterministic function of $`C`$ and context.

The uniqueness is relative to the frozen extension and admitted section class. The accepted result is $`C^0`$/Lipschitz. A classical derivative of $`\Gamma_a`$, a $`C^1`$ invariant graph, or a continuation-spectrum claim requires a separately named successor.

For C-RG2b, the exact Candidate C selector, Hodge, $`\Phi_{0,C}`$, and $`J_{0,C}`$ chain is rebuilt inside the fixed-$`h`$ current evaluator after the target section has been admitted.

### 10.5 Persistent Carrier — PC

PC adds one authoritative nonresource structural carrier to the selected candidate state. For candidate $`a\in\{A,C\}`$,

```math
Z_{4,a,k}
\in
\mathcal B_{R,a}
\subset
\mathcal K_{4,a}.
```

$`Z_{4,a}`$ has the same candidate-specific structural type as the accepted source $`S_a=\Delta K_{4,a}`$. It is not full geometry, resource $`C`$, A mobility $`W_A`$, C sector $`T_C`$, current, solver state, or cache.

The PC read path is

```math
K_{4,a,k}
=
K_{4,\mathrm{base}}
+
Z_{4,a,k},
```

```math
h_{a,k}
=
H_{\mathrm{profile}}\!\left(
K_{4,a,k}
\right).
```

At fixed $`h_{a,k}`$, execute the accepted candidate-local current construction and form

```math
S_{a,k}
=
\Delta K_{4,a}\!\left(
J_{C,a,k},h_{a,k}
\right).
```

For C-PC, that candidate-local construction derives $`h`$ from old committed $`Z_{4,C,k}`$ and then rebuilds the exact selector/Hodge/$`\Phi_{0,C}`$/$`J_{0,C}`$ chain before the current solve and continuity.

Define

```math
a_{\mathrm{PC},a,k}
=
\exp\!\left(
-\frac{\Delta t_k}{\tau_{\mathrm{PC},a}}
\right),
\qquad
\tau_{\mathrm{PC},a}>0.
```

The scalar-ZOH writer is

```math
Z_{4,a,k+1}
=
a_{\mathrm{PC},a,k}Z_{4,a,k}
+
\bigl(
1-a_{\mathrm{PC},a,k}
\bigr)S_{a,k},
```

with $`S_{a,k}`$ held over the beat. It is the exact zero-order-hold step of

```math
\tau_{\mathrm{PC},a}
\frac{dZ_{4,a}}{dt}
=
-Z_{4,a}+S_a
```

for that held source. This is the accepted family-local completion, not a unique RC temporalization.

#### 10.5.1 Bounded carrier domain

Declare

```math
\mathcal B_{R,a}
=
\left\{
Z:
\lVert Z\rVert_K\leq R_a
\right\},
```

and

```math
m_a(R_a)
=
\sup_{
X\in K_{X,a},
\,Z\in\mathcal B_{R,a}
}
\left\|
S_a(X,Z)
\right\|_K.
```

The exact carrier-domain admission criterion is

```math
m_a(R_a)
\leq
R_a,
```

together with

```math
H_{\mathrm{profile}}
\left(
K_{4,\mathrm{base}}
+
\mathcal B_{R,a}
\right)
\subseteq
\mathcal H_{\mathrm{adm}},
```

and regularity of the candidate current solve throughout the declared state/carrier chart.

For nonnegative step duration,

```math
0\leq a_{\mathrm{PC}}\leq 1.
```

On the primary positive-duration profile,

```math
0<a_{\mathrm{PC}}<1.
```

When the source and carrier remain in the convex carrier ball, the writer stays in the ball without clipping, projection, post-hoc normalization, or append-only history. The accepted theorem is local and parametric; it does not instantiate universal numerical radii or margins.

#### 10.5.2 Formation, persistence, release, and matched forcing

From neutral state,

```math
Z_{4,a,k}=0,
\qquad
S_{a,k}\neq 0
\quad\Longrightarrow\quad
Z_{4,a,k+1}
=
\bigl(
1-a_{\mathrm{PC},a,k}
\bigr)S_{a,k}
\neq 0.
```

With zero source,

```math
S_{a,k}=0
\quad\Longrightarrow\quad
Z_{4,a,k+1}
=
a_{\mathrm{PC},a,k}Z_{4,a,k}.
```

For variable positive step durations and zero source,

```math
Z_{4,a,n}
=
\exp\!\left(
-\sum_{k<n}
\frac{\Delta t_k}{\tau_{\mathrm{PC},a}}
\right)
Z_{4,a,0}.
```

This gives finite-time persistence and asymptotic native release. It is not a finite threshold event or administrative reset.

Under matched future forcing, the accepted carrier-difference bound contracts by the declared coefficient plus source Lipschitz contribution when the preregistered total is strictly below one. This is a carrier-state contraction result. It does not by itself establish nonzero endpoint hysteresis in $`C`$, current, geometry, or any downstream observable.

#### 10.5.3 Candidate states and lifecycle

The PC complete candidate states are:

```math
X_{A,\mathrm{PC},k}
=
\bigl(
C_k,W_{A,k},Z_{4,A,k}
\bigr),
```

```math
X_{C,\mathrm{PC},k}
=
\bigl(
C_k,Z_{4,C,k}
\bigr),
```

with $`T_C`$ still derived in the C profile.

Snapshot, reset, migration, topology-event, and loss semantics must bind $`Z_4`$ explicitly. A same-carrier-space context change may transport the carrier only through its declared map. A carrier-space or topology event must use a typed structural map, reinitialize or archive with an information-loss receipt, or fail closed. Generic array resizing is not a history map.

PC is not Candidate B. It is one admitted realization-local independent structural state, crossed with A or C. Its existence does not prove that coherence-only Markov closure universally fails or that every GRC-v4 profile requires explicit history state.

### 10.6 Coupled Implicit plus Persistent Carrier — CI+PC

CI+PC combines:

```text
same-beat coupled current/geometry closure
+
prior committed K_4 history.
```

It does not reopen a general combinatorial search over all realization pairs. The accepted hybrid pressures only CI+PC for A and C.

The complete states are

```math
X_{A,\mathrm{CI+PC},k}
=
\bigl(
C_k,W_{A,k},Z_{4,A,k}
\bigr),
```

```math
X_{C,\mathrm{CI+PC},k}
=
\bigl(
C_k,Z_{4,C,k}
\bigr),
```

with $`T_C`$ derived. The joint unknown remains

```math
Y_a
=
(J_a,h_a).
```

The current primary profile freezes

```math
\rho_{\mathrm{inst},a}=1,
```

while

```math
\rho_{\mathrm{inst},a}=0
```

is the PC ablation. $`\rho_{\mathrm{inst}}`$ is profile metadata, not runtime tuning state.

#### 10.6.1 Composition law

For A,

```math
K_{\mathrm{eff},A}
=
K_{4,\mathrm{base}}
+
Z_{4,A,k}
+
\rho_{\mathrm{inst},A}
S_A(J_A,h_A).
```

For C,

```math
K_{\mathrm{eff},C}
=
K_{4,\mathrm{base}}
+
Z_{4,C,k}
+
\rho_{\mathrm{inst},C}
S_C(J_C,h_C).
```

The geometry equation is

```math
F_{h,a}
=
h_a
-
H_{\mathrm{profile}}\!\left(
K_{\mathrm{eff},a},
h_{4,\mathrm{ref}},
U_k
\right)
=
0.
```

$`F_{J,a}=0`$ is the accepted candidate-specific CI current equation evaluated at the same trial geometry. $`Z_{4,a,k}`$ is a committed input to the root, not a root unknown.

#### 10.6.2 A and C joint roots

For A, the root contains the full A-CI residual from §10.2.1 together with

```math
F_{h,A}
=
h_A
-
H_{\mathrm{profile}}\!\left(
K_{4,\mathrm{base}}
+
Z_{4,A,k}
+
\rho_{\mathrm{inst},A}
S_A(J_A,h_A),
h_{4,\mathrm{ref}},
U_k
\right)
=
0.
```

It uses the accepted bounded composite self-map and contraction conditions. $`\widehat W_A(h)`$ is recomputed within each root evaluation.

For C, the root contains the full once-gated C-CI residual from §10.2.2 together with

```math
F_{h,C}
=
h_C
-
H_{\mathrm{profile}}\!\left(
K_{4,\mathrm{base}}
+
Z_{4,C,k}
+
\rho_{\mathrm{inst},C}
S_C(J_C,h_C),
h_{4,\mathrm{ref}},
U_k
\right)
=
0.
```

The accepted result is a contraction on the declared fixed-selector stratum and closed carrier ball. Exactly one self-consistent regular root on the preregistered local branch is admitted; multiple, disconnected, singular, or nonfinite roots fail closed.

Every C-CI+PC root evaluation recomputes `C-HM-STIFFNESS-BASELINE-v1` at the trial geometry while reading old $`Z_{4,C,k}`$ and the same-root $`S_C`$; no baseline or selector cache has authority across root evaluations.

#### 10.6.3 One source, two temporal consequences

After a valid root $`(J_a^\star,h_a^\star)`$, the carrier writer is

```math
Z_{4,a,k+1}
=
a_{\mathrm{PC},a,k}Z_{4,a,k}
+
\bigl(
1-a_{\mathrm{PC},a,k}
\bigr)
S_a(J_a^\star,h_a^\star).
```

The same root source $`S_a(J_a^\star,h_a^\star)`$ must be used:

1. immediately in $`K_{\mathrm{eff},a}`$ through $`\rho_{\mathrm{inst},a}`$; and
2. prospectively in the carrier writer.

Using one source to close the root and another to write history would create an unregistered split profile.

The exact gain audit is:

```text
chi_a:
  once in the accepted causal read path

zeta_a:
  once in S_a = Delta K4_a

rho_inst,a:
  once on the immediate source in K_eff

kappa_H:
  once when H_profile consumes K_eff

a_PC,a:
  once in the post-root carrier writer
```

The writer does not reapply $`\rho_{\mathrm{inst}}`$, $`\zeta`$, or $`\chi`$. New $`Z_{4,a,k+1}`$ is never read in the same beat.

For a constant source $`S`$ with $`0<a_{\mathrm{PC}}<1`$, the carrier tends to $`S`$, so

```math
K_{\mathrm{eff}}
\longrightarrow
K_{4,\mathrm{base}}
+
\bigl(
1+\rho_{\mathrm{inst}}
\bigr)S.
```

For the accepted primary $`\rho_{\mathrm{inst}}=1`$ profile,

```math
K_{\mathrm{eff}}
\longrightarrow
K_{4,\mathrm{base}}+2S.
```

This gain-two result is a declared profile property, not an error and not amplitude equivalence with CI or PC. A normalized or differently weighted hybrid would be a new complete profile.

#### 10.6.4 Exact ablations

The accepted ablations are:

```text
rho_inst = 0 with PC enabled
  -> PC

Z_4,k = 0 with PC disabled and rho_inst = 1
  -> CI

rho_inst = 0 with PC disabled and Z_4,k = 0
  -> fixed-reference transition
```

These are profile reductions, not evidence that the enabled hybrid is equivalent in amplitude, timing, or state authority to its ablations.

#### 10.6.5 CI+PC claim ceiling

CI+PC establishes a bounded local hybrid for A and C with one immediate and one retained structural path. It does not establish:

- that all realization pairs compose;
- OS+PC or RG+PC profiles;
- a unique or preferred immediate/history weighting;
- amplitude-neutral comparison with CI or PC;
- global root uniqueness;
- structural or temporal stability;
- nonzero endpoint hysteresis;
- a universal persistent-carrier ontology.

### 10.7 Comparative disposition

The accepted realization synthesis does not rank the five families. It identifies distinct causal and state commitments.

| Realization | Accepted defining feature | Authoritative realization history | Accepted local defect or boundary | What is not claimed |
|---|---|---|---|---|
| CI | simultaneous current/geometry root | none merely by CI | local regular branch only | global uniqueness or stability |
| OS | one predictor, one geometry update, one corrector | none | explicit geometry fixed-point residual | equivalence to CI or iterative convergence |
| RG2b | lagged deterministic invariant section | no serialized geometry | uniqueness relative to frozen Lipschitz extension | universal reconstruction, $`C^1`$ section, spectrum |
| PC | scalar-ZOH persistent $`K_4`$ carrier | $`Z_{4,a}`$ | local bounded carrier domain | universal memory law or endpoint hysteresis |
| CI+PC | simultaneous root plus prior committed $`K_4`$ history | $`Z_{4,a}`$ | local hybrid branch and gain-two profile | preferred weighting or exhaustive composition |

The families answer different questions. A result about current/geometry timing cannot be used as evidence for independent history authority; a persistent carrier cannot be used as evidence that a simultaneous root is necessary; local reconstructibility cannot be used as a distinct temporal family unless it changes the accepted state or timing semantics.

No “best realization” follows from the accepted equations. A preference claim requires a named comparison objective, matched units and capacities, matched steady amplitudes where relevant, and evidence suited to that objective.

### 10.8 Sections 8–10 claim ceiling

Sections 8–10 establish, for the current initial population:

- the complete accepted A candidate-local recurrence;
- the complete accepted C candidate-local selected-sector/Hodge recurrence;
- the exact Candidate C direct baseline rebuilt at the declared stage in all five C realizations;
- exact candidate authority and derived-state boundaries;
- exact once-gated A and C Read-Back placement;
- typed A and C structural sources;
- the CI joint-root profiles for A and C;
- the one-pass OS profiles for A and C;
- the bounded RG2b invariant-section profiles for A and C;
- the scalar-ZOH PC profiles for A and C;
- the gain-two CI+PC profiles for A and C;
- profile-local regularity, failure, state, and history boundaries;
- the no-ranking comparative disposition.

They do not establish:

- runtime implementation or conformance;
- runtime-reached formation, retention, release, replay, or migration;
- physical nonabsorbability of A or C;
- nonzero committed endpoint effects;
- structural or temporal stability;
- numeric continuation spectra;
- universal physical units or cross-profile magnitude equivalence;
- global roots or branches;
- a preferred candidate or realization;
- future-exhaustive constitutive or realization taxonomies.

---

[Continue to §§11–12. Complete step, lifecycle, migration, and events](11-12-step-and-lifecycle.md).
