[GRC-v4 · Contents](../2026-11-GRC-V4.md#contents)

## 13. Continuation and Analysis Interfaces

GRC-v4 exposes the typed state, current, structural geometry, complete-step, and lifecycle surfaces needed for the analysis program introduced in [The Continuation Spectrum](../../core/2026-08-TheContinuationSpectrum.md). It does not make the analysis part of the runtime state and does not identify every slow, soft, amplifying, or spatially large-scale direction with one universal mode.

The controlling separation is:

```text
structural second variation  -> alpha
complete temporal map        -> mu, and gamma only under a declared clock map
frozen-state Read-Back       -> beta
spatial graph operator       -> lambda
```

These objects can interact within one complete profile. They still have different mathematical meanings, domains, codomains, metrics, clocks, projectors, and evidence conditions.

The current accepted analysis result is also architecture-local. D8-B closes the exact design-level derivative and operator surfaces for the coupled/implicit A and C profiles on their declared regular subcharts. It does not numerically instantiate a formed branch or automatically supply an identical classical analysis package for OS, RG2b, PC, or CI+PC.

### 13.1 Formed state, retained state, and branch identity

The analysis vocabulary begins by separating two meanings of formation.

A representation is **retained-formed** when attributable runtime activity has moved the admitted retained representation away from its neutral or instantaneous baseline under the profile’s formation and writer contract.

A state is **structurally formed** when it is a constrained critical point of the declared structural functional on its valid tangent or tangent-cone domain.

Neither condition implies the other. A retained carrier may be dynamically nonneutral away from any declared structural branch. A constrained structural reference state may exist without a native writer, post-input retention, or a demonstrated Read-Back regime.

The corresponding state terms are:

```text
structural reference state:
  a constrained critical state of the declared structural functional
  on the declared structural domain

retained structural state:
  a structural reference state whose relevant candidate state also satisfies
  the accepted retained-formation or retaining contract
```

A complete structural reference state contains, at minimum:

```text
C_star and the declared conserved charge
candidate parameter, retained representation, or derived sector at star
geometry, measure, support, and boundary state
selected reference-current regime
complete profile and lifecycle identity
topology and selector stratum
constraint, gauge, null, and accounting state
```

Nonneutral initialization is not by itself a formed state. A single snapshot is not a branch. A runtime trajectory that passes near a constrained state is not automatically the structural branch. A future basin label cannot be fitted retrospectively to supply missing stationarity or branch identity.

A formed structural branch is a smooth family

```math
X_\star(\theta)
```

of declared constrained structural reference states. Each point must remain critical for the same transported structural contract, preserve the candidate and identity-basin semantics, and carry an explicit transport of operator domain, tangent, constraints, metric, boundary conditions, and isolated spectral subspaces. The branch parameter $`\theta`$ is not runtime time by default.

The three clocks remain distinct:

```text
theta    = structural branch parameter
k or t   = runtime clock
analysis = temporal linearization clock used for mu or gamma
```

An adiabatic identification among them requires a declared map and a branch-tracking error. Slow runtime motion along a path does not by itself establish low structural stiffness, and finite displacement along a branch is not one continuation eigenmode.

A topology event, selector-rank change, active-set change, current singularity, or unresolved mode crossing is not an ordinary smooth branch point. It is a stratum or lifecycle boundary governed by the event and successor rules from Section 12.

### 13.2 The four operator families

The substrate exposes four operator families. The paper may describe their construction and mutual boundaries. It may not merge their spectra.

| Operator family | Native object | Native space | Spectral label | Immediate interpretation |
|---|---|---|---|---|
| Structural | constrained second variation of $`F_{\mathrm{struct}}`$ | admitted structural tangent or tangent cone | $`\alpha_n`$ | restoring, marginal, or unstable structural direction under declared normalization |
| Temporal | derivative of the complete committed-state map | complete committed-state tangent | $`\mu_n`$; $`\gamma_n`$ only with a clock/log branch | step multiplier or declared temporal rate |
| Read-Back | frozen-state derivative of the explicit read current | physical-current or identified one-form response space | $`\beta_n`$ | enacted direct response gain |
| Spatial | positive graph field operator at the formed geometry | node-field space with declared boundary/constant-mode handling | $`\lambda_n`$ | graph spatial scale |

#### 13.2.1 Coupled/implicit root derivative surface

For the coupled/implicit profiles analyzed by D8-B, write the accepted same-step system as

```math
F_a(Y_a;X_a)=0,
\qquad
Y_a=(J_a,h_a),
```

and define the root Jacobian

```math
B_a=D_YF_a.
```

Here $`B_a`$ is the coupled root block, not the graph incidence operator $`B_{\mathrm{ref}}`$. On the declared regular chart, its invertibility gives the exact first derivative

```math
D_XY_a[u]
=
-B_a^{-1}D_XF_a[u].
```

A classical second derivative requires the accepted $`C^2`$ subchart: fixed topology and boundary, floor-inactive smooth $`G_W`$ for A, and additionally fixed selector rank with strict selector gap for C. On that subchart,

```math
\begin{aligned}
D_X^2Y_a[u,v]
={}&-B_a^{-1}\Bigl(
D_{XX}^2F_a[u,v]
+D_{XY}^2F_a\bigl[u,D_XY_a[v]\bigr]\\
&\qquad
+D_{YX}^2F_a\bigl[D_XY_a[u],v\bigr]
+D_{YY}^2F_a\bigl[D_XY_a[u],D_XY_a[v]\bigr]
\Bigr).
\end{aligned}
```

These derivatives are calculated from the complete current/geometry root, not from a cached or lagged geometry. At a singular root block, selector-rank crossing, topology boundary, or nonsmooth active-set crossing, the classical derivative is blocked rather than reported as zero or merely unconverged.

The following relabels are blocked:

```text
slow temporal mode        != low structural stiffness
large Read-Back gain      != low structural stiffness
low graph spatial scale   != low structural stiffness
runtime Jacobian          != structural Hessian
constitutive selector     != analysis slow projector
persistent carrier mode   != structural mode by persistence alone
```

The same physical profile may have all four operator families. Their coexistence does not create a single operator whose eigenvalues simultaneously carry all four meanings.

### 13.3 Structural continuation and the $`\alpha`$ interface

#### 13.3.1 Reduced constrained structural functional

For the current discrete GRC-v4 population, the conserved quantity in the structural constraint is the declared $`Q_\varpi(C)`$. With fixed profile covector $`\varpi`$, it has no independent geometry variation:

```math
D_hQ_\varpi=0.
```

The notation $`Q(C,h)`$ below denotes the broader inherited analysis envelope for a separately declared geometry-dependent quadrature or measure profile. It is not an additional charge law of the current ten profiles.

On a declared smooth branch and structural chart, the architecture-local reduced structural functional has the accepted form

```math
F_{\mathrm{struct},a}^{\mathrm{red}}(C) = P_{\mathrm{struct}} \bigl(C,h_a(C);\text{fixed candidate context}\bigr) - \eta_a \bigl[ Q\bigl(C,h_a(C)\bigr)-Q_0 \bigr].
```

Here $`h_a(C)`$ is supplied by the admitted regular slaving or root relation. The coefficient $`\eta_a`$ in this section is the structural constraint multiplier, not the transport-mobility coefficient used in the baseline flow law. The unslaved constrained integrand is

```math
L_a(C,h) = P_{\mathrm{struct}}(C,h) - \eta_a\bigl[Q(C,h)-Q_0\bigr].
```

The complete second variation of $`L_a(C,h_a(C))`$ contains the full chain through the first and second derivatives of the slaved geometry:

```math
\begin{aligned} D^2 F_{\mathrm{struct},a}^{\mathrm{red}}[u,v] ={}&D_{CC}^2L_a[u,v] +D_{Ch}^2L_a\bigl[u,Dh_a[v]\bigr] +D_{hC}^2L_a\bigl[Dh_a[u],v\bigr] \\ &+D_{hh}^2L_a\bigl[Dh_a[u],Dh_a[v]\bigr] +D_hL_a\bigl[D^2h_a[u,v]\bigr]. \end{aligned}
```

Constraint curvature is already contained in the $`-\eta_aD^2Q`$ part of this expression. Measure dependence enters through the $`h`$- and $`H_0`$-dependence of both $`P_{\mathrm{struct}}`$ and $`Q`$. Boundary terms remain inside the functional while boundary and support conditions restrict the domain. None of these terms is appended again as a generic correction.

For the graph-field functional used by the accepted design basis,

```math
P_G(C,H) = \frac{\kappa_C}{2} (d_0C)^\top H(d_0C) + \sum_i(H_0)_{ii}W_{\mathrm{pot}}(C_i),
```

Here $`H`$ is the branch-evaluated one-form Hodge/geometry operator used in the graph Dirichlet term. It is neither Candidate A’s retained mobility nor the complete geometry or lifecycle state.

The present profile keeps the vertex measure fixed, with $`H_0=\operatorname{diag}(\mu)`$ as in §6.3. On this fixed graph stratum the graph-field contribution to the second variation is

```math
\begin{aligned} Q_a[u,v] ={}&\kappa_C(d_0u)^\top H_a(d_0v) +u^\top H_0\operatorname{Diag}\bigl(W_{\mathrm{pot}}''(C^\star)\bigr)v \\ &+\kappa_C(d_0u)^\top H_a'[v]e^\star +\kappa_C(d_0v)^\top H_a'[u]e^\star +\frac{\kappa_C}{2}(e^\star)^\top H_a''[u,v]e^\star, \end{aligned}
```

with

```math
e^\star=d_0C^\star.
```

This is one source-backed field contribution. The remaining terms come from differentiating the declared complete $`L_a`$; they are not invented as universal add-ons.

#### 13.3.2 Structural operator and generalized eigenproblem

On the declared admissible tangent $`V_a`$, the complete bilinear form is represented by an operator $`\mathcal C_{\mathrm{struct},a}`$ through

```math
Q_{\mathrm{struct},a}[u,v] = \langle u,\mathcal C_{\mathrm{struct},a}v\rangle_a.
```

Only after the complete functional, tangent, metric, constraints, boundary conditions, gauge, protected nulls, and branch have been instantiated is

```math
\mathcal C_{\mathrm{struct},a}u_n = \alpha_n u_n
```

an $`\alpha`$ statement.

Equivalently, after selecting a tangent basis $`Z_a`$ and removing protected null directions, the accepted generalized eigenproblem has the form

```math
Z_a^\top K_a Z_a\xi_n = \alpha_n Z_a^\top H_0 Z_a\xi_n.
```

Here $`K_a`$ denotes the matrix representation of the complete structural bilinear form on the chosen chart; it is not the runtime structural carrier $`K_4`$. The tangent is derived from the actual complete-step charge and structural contract, not from $`H_0`$ alone. The charge covector, boundary conditions, support, nonnegativity state, profile authority, and current regime all constrain the admissible perturbation.

At active nonnegativity, clipping, saturation, floor, or inequality boundaries, the correct object may be a tangent cone, critical cone, or variational inequality rather than a linear tangent space. “Hessian undefined” at a kink is not $`\alpha=0`$.

#### 13.3.3 Candidate A structural domain

Candidate A remains a conditional $`C`$-structure problem:

```text
structural coordinate = delta_C
fixed parameter       = W_A_star
delta_W_A             = 0 during structural variation
```

$`W_A`$ remains an independent runtime causal coordinate. The accepted sources do not provide a joint structural functional $`F_{\mathrm{struct}}(C,W_A)`$. D8-B therefore does not create an independent $`\alpha(W_A)`$ spectrum.

The full slaved derivative of current and geometry still enters. The chain includes the reference-relative $`\Delta_0(h)`$ correction, $`J_{0,A}`$, in-root reconstruction of $`\widehat W_A`$, $`q_A`$, the explicit read current, $`\Delta K_{4,A}`$, and the geometry profile. Fixing $`\delta W_A=0`$ does not mean that the retained relation

```math
R_W=W_A-\widehat W_A(C,J,h,\ldots)
```

has zero variation; its variation includes every admitted $`C`$, current, and geometry dependence of $`\widehat W_A`$.

A future claim that places $`\delta W_A`$ inside the structural spectrum requires a source-backed joint structural theory and a new profile or theory successor. Persistence or slow $`W_A`$ dynamics cannot substitute for such a functional.

#### 13.3.4 Candidate C structural domain

Candidate C remains $`C`$-only. Its selected-sector perturbation is derived:

```math
\delta T_C = P_M\delta C + \bigl( D_CP_M[\delta C] +D_hP_M[\delta h_C] \bigr)C^\star.
```

The complete second variation also contains all accepted second selector derivatives and the second implicit geometry derivative. The chain remains

```text
h -> P_M -> T_C -> H_M -> Phi_0,C -> J_0,C
  -> I_4M -> Rhat_C,M -> G_J,
```

including the load-bearing $`\delta H_{1,\mathrm{form},M}`$, $`\delta\Phi_{0,C}`$, $`\delta J_{0,C}`$, and $`(\delta G_J)J`$ terms. On an ordinary fixed-graph same-profile chart, $`\delta M_{4,C}=\delta d_0=0`$, but the complete baseline derivative still carries every admitted $`C`$, selector, retained-Hodge, geometry, and context dependence. $`T_C`$ cannot be varied independently and receives no second $`\alpha`$ spectrum. The baseline derivative is governed by `D11-C-EC-C-J0-DERIVATIVE`.

A composite functional written as $`F(C,P_M(C)C)`$ remains $`C`$-only. Its Hessian must include all chain-rule terms through the selector. Treating $`T_C`$ as an independent coordinate would create a different candidate.

#### 13.3.5 Current-regime boundary

The structural object also depends on the current regime. In the table below, $`\Phi_{\mathrm{slave}}`$ denotes the regular current/root slaving map from structural state to current; it is not the graph potential $`\Phi`$ from the baseline transport equation.

| Current regime | Perturbation treatment | Current structural status |
|---|---|---|
| No current | $`J^\star=0`$, $`\delta J=0`$ | A conditional; C supported |
| Frozen current | $`J^\star`$ may be nonzero, $`\delta J=0`$, current-mediated geometry fixed | A conditional; C supported |
| Smoothly slaved current | unique regular current/root solve and $`\delta J=D\Phi_{\mathrm{slave}}[\delta\text{ structural state}]`$ | A and C admitted on declared regular charts |
| Independently active current | $`\delta J`$ independent | joint structural theory remains open |

The currently accepted D8-B operator formulas use the coupled/implicit smoothly slaved branch. A formal Schur complement without a solved regular current equation is blocked. An independently active-current structural theory would require its own functional, metric, domain, and constraints.

#### 13.3.6 Structural interpretation boundary

Under a fully instantiated normalized structural operator:

```text
alpha > 0  = restoring under the declared constraints and metric
alpha = 0  = marginal after protected, gauge, and symmetry nulls are removed or classified
alpha < 0  = structurally unstable direction on that reference branch
```

Structural marginality does not by itself establish a spark, collapse, basin birth, current deslavement, topology event, or a particular nonlinear destination. An infinitesimal mode is not a finite basin, and $`\alpha`$ does not determine memory lifetime.

The accepted investigation closes the architecture-local formula and domain. It does not instantiate numerical $`\alpha_n`$ values because no complete formed constrained branch, coefficient set, functional normalization, and perturbation metric has been frozen and evaluated.

### 13.4 Complete temporal transition: $`\mu`$ and $`\gamma`$

The primary temporal analysis object for the discrete GRC-v4 profiles is the derivative of the complete committed-state map. D8-B denotes that map by $`\Phi_a`$; to avoid collision with the graph potential $`\Phi`$ used in the transport equations, this paper writes it as $`\Phi_a^{\mathrm{step}}`$:

```math
M_a = D_X\Phi_a^{\mathrm{step}}.
```

Its eigenvalues are step multipliers:

```math
M_a v_n = \mu_n v_n.
```

For a nonzero step multiplier $`\mu_n`$, a finite logarithmic rate may be written as

```math
\gamma_n = -\frac{\log\mu_n}{\Delta t}
```

for positive step duration $`\Delta t`$ in a declared clock, with a choice of logarithm branch for complex multipliers. A zero multiplier has no finite logarithmic rate. A continuous-time generator requires its own derivation. In particular, $`(I-M_a)/\Delta t`$ is only a finite-difference expression here.

#### 13.4.1 Candidate A committed-state tangent

For a nonpersistent A-CI profile, the committed state is $`(C,W_A)`$. After the coupled root,

```math
\delta C^+ = \delta C - \Delta t\, B_{\mathrm{ref}}\delta J_A + D\,\mathrm{boundary}_A[\delta X],
```

where $`D\,\mathrm{boundary}_A`$ denotes the declared boundary/external contribution.

The writer derivative is

```math
\begin{aligned} \delta W_A^+ ={}& a_A\operatorname{Diag}\left(\frac{W_A^+}{W_A}\right)\delta W_A \\ &+ (1-a_A) \operatorname{Diag}\left(\frac{W_A^+}{W_{\mathrm{drv},A}}\right) DG_W[\delta C^+,\delta J_A]. \end{aligned}
```

The displayed derivative uses the graph-generic two-input writer of §8.3, evaluated at post-continuity $`C^+`$ and the authoritative current. The nine-port quartic specialization in §H.4.2 also uses incoming $`W`$ in its row means. For that writer the complete variation of the target is $`D\mathcal W(C^+,W,J)[\delta C^+,\delta W,\delta J]`$. At fixed $`C^+`$ and $`J`$, the middle argument contributes $`\partial_W\mathcal W[\delta W]`$ through the row weights.

To avoid collision with the authoritative-current symbol $`J_C`$, write the D8-B current-derivative blocks as

```math
\mathsf J_{A,C}:=D_CJ_A,
\qquad
\mathsf J_{A,W}:=D_{W_A}J_A.
```

The current-to-resource blocks are

```math
P_C = I-\Delta t\,B_{\mathrm{ref}}\mathsf J_{A,C} +D_C\,\mathrm{boundary}_A,
```

```math
P_W = -\Delta t\,B_{\mathrm{ref}}\mathsf J_{A,W} +D_{W_A}\,\mathrm{boundary}_A.
```

Using the D8-B shorthand $`G_{C,W}=D_CG_W`$ and $`G_{J,W}=D_JG_W`$ at the accepted post-continuity writer stage,

```math
D_CW_{\mathrm{drv},A}
=
G_{C,W}P_C+G_{J,W}\mathsf J_{A,C},
```

```math
D_{W_A}W_{\mathrm{drv},A}
=
G_{C,W}P_W+G_{J,W}\mathsf J_{A,W}.
```

Combining these blocks with the writer derivative above gives

```math
M_A =
\begin{bmatrix}
P_C & P_W\\
D_CW_A^+ & D_{W_A}W_A^+
\end{bmatrix}.
```

The positive-coordinate chart

```math
\omega_A = \log(W_A/W_{\mathrm{ref}})
```

is useful and similarity-equivalent at a fixed point. On a moving branch, pre- and post-step coordinate transports remain distinct. The relative metric weight between $`C`$ and $`\omega_A`$ is not fixed by the accepted sources; absolute A nonnormality and cross-architecture temporal comparison therefore remain open.

Persistent A profiles enlarge the committed-state tangent by the admitted $`\delta Z_{4,A}`$ block. Their classical complete-step operator must include the exact carrier writer and profile-specific current/geometry dependencies. The current paper does not infer those additional blocks from the CI matrix above.

#### 13.4.2 Candidate C committed-state tangent

Candidate C commits only $`C^+`$ unless the selected realization adds $`Z_{4,C}`$. For the coupled root $`Y_C=(J_C,h_C)`$, let $`\mathcal J_C`$ and $`\mathcal H_C`$ denote the declared current and geometry spaces and define the current-block projection

```math
P_J:
T_{(J_C,h_C)}(\mathcal J_C\times\mathcal H_C)
\longrightarrow
T_{J_C}\mathcal J_C,
\qquad
P_J(\delta J,\delta h)=\delta J.
```

In product coordinates, $`P_J=[I\;0]`$. For the nonpersistent coupled/implicit profile, the accepted formal map is

```math
M_C = I - \Delta t\,B_{\mathrm{ref}}P_J \bigl(-B_C^{-1}D_CF_C\bigr) + D\,\mathrm{boundary}_C.
```

$`T_C`$, $`\Phi_{0,C}`$, $`J_{0,C}`$, $`J_C`$, $`h_C`$, selectors, Hodge objects, and resolvents remain derived same-step variables. The complete derivative of the committed map includes the accepted D11-C baseline derivative before the total-current/root derivative is assembled. Giving any of these surfaces an independent temporal coordinate would change Candidate C’s ontology.

Persistent C profiles add only the declared $`\delta Z_{4,C}`$ history coordinate. A classical derivative of RG2b remains blocked until the accepted Lipschitz section is strengthened by the condition in `D10-CL-C-009`.

#### 13.4.3 Stability and moving-branch boundary

For an instantiated fixed branch, asymptotic linear step stability requires

```math
\rho(M_a)<1
```

on the unprotected admissible modes. This condition alone does not control transient growth when $`M_a`$ is nonnormal.

The local implicit-function theorem used to admit a same-step root proves local algebraic well-posedness. It does not prove temporal stability of the committed-state map.

On a moving branch, the tangent spaces differ from beat to beat. If

```math
M_k:T_{X_k}\mathcal X\longrightarrow T_{X_{k+1}}\mathcal X,
```

and $`U_{k\to 0}`$ transports the beat-$`k`$ tangent to a fixed reference space, then the correctly transported one-step representative is

```math
\widetilde M_k = U_{k+1\to 0} M_k U_{0\to k}.
```

The fixed-reference cocycle is

```math
\widetilde M_{n:0} = \widetilde M_{n-1}\cdots\widetilde M_1\widetilde M_0.
```

Using $`U_{k\to 0}`$ on the output is type-incorrect because the output belongs to the tangent at $`X_{k+1}`$. A single fixed-point multiplier spectrum cannot substitute for the transported cocycle along a moving branch.

### 13.5 Direct Read-Back: $`\beta`$

The direct frozen-state Read-Back operator is

```math
B_{\mathrm{rb},a} = \zeta_a D_J j_a.
```

It is useful to separate the intrinsic direct response

```math
R_{\mathrm{dir},a} = D_J j_a, \qquad R_{\mathrm{dir},a} w_n=r_n w_n,
```

from the enacted gain

```math
B_{\mathrm{rb},a} = \zeta_a R_{\mathrm{dir},a}, \qquad \beta_n=\zeta_a r_n.
```

The ungained eigenvalues are $`r_n`$, not $`\beta_n`$. $`B_{\mathrm{rb},a}`$ is one current subloop inside the complete root and transition. It is not the complete-step Jacobian and not structural stiffness.

If the direct operator is nonnormal or defective, $`\beta_n`$ remains an eigenvalue of its spectrum, but isolated clusters and Riesz projectors replace fragile individual eigenvectors. Singular values

```math
\sigma_{\mathrm{rb},n} = \sigma_n(B_{\mathrm{rb},a})
```

measure direct-response amplification and are reported separately; they are not renamed $`\beta_n`$.

#### 13.5.1 Candidate A direct Read-Back operator

At fixed committed state and fixed same-step geometry reference,

```math
B_{\mathrm{rb},A} = \zeta_A\chi_A\operatorname{Diag}(q_A^\star).
```

Thus

```math
r_{A,e}=\chi_Aq_{A,e}^\star, \qquad \beta_{A,e}=\zeta_A\chi_Aq_{A,e}^\star.
```

The total dependence of $`q_A`$ on geometry, baseline current, and the joint root remains in the full root derivative and complete-step map. It is not double-counted inside the frozen direct operator.

#### 13.5.2 Candidate C direct Read-Back operator

For Candidate C, define the full physical-flux to retained-one-form identification

```math
Q_C = I_{4M}G_J.
```

Then

```math
B_{\mathrm{rb},C} = \zeta_C\chi_C Q_C^{-1} \widehat R_{C,M} Q_C,
```

while the retained-coordinate representative is

```math
B_{\mathrm{rb},C,M} = \zeta_C\chi_C\widehat R_{C,M}.
```

The two operators are similar and therefore have the same eigenvalues. Their Euclidean singular values and apparent nonnormality need not agree.

Response norms use the retained one-form metric $`H_{1,\mathrm{form},M}`$ or its physical pullback

```math
W_{\mathrm{rb},C}^{\mathrm{phys}} = Q_C^\top H_{1,\mathrm{form},M}Q_C.
```

If $`\widehat R_{C,M}`$ is $`H_{1,\mathrm{form},M}`$-self-adjoint, the physical operator is self-adjoint in this pulled-back metric. That is not an unweighted Euclidean self-adjointness claim.

If $`\lambda_{M,m}`$ is an eigenvalue of Candidate C’s internal retained one-form Hodge Laplacian $`\Delta_{1,M}`$, then

```math
r_{C,m} = \frac{\chi_C}{1+\tau_C\lambda_{M,m}},
```

```math
\beta_{C,m} = \frac{\zeta_C\chi_C}{1+\tau_C\lambda_{M,m}}.
```

The kinetic threshold

```math
1\in\operatorname{Spec}(B_{\mathrm{rb},a})
```

blocks the frozen direct current inverse. It does not imply $`\alpha=0`$, $`|\mu|=1`$, basin birth, current singular continuation, or topology change.

### 13.6 Spatial scale, projectors, and reference transport

#### 13.6.1 Field-level spatial operator

At a formed geometry $`h_a^\star`$, the positive graph field operator is

```math
L_{\mathrm{sp},a} = \Delta_0(h_a^\star) = H_{0,\mathrm{ref}}^{-1} B_{\mathrm{ref}} H_{1,\mathrm{form}}(h_a^\star) B_{\mathrm{ref}}^\top.
```

The weighted generalized eigenproblem is

```math
B_{\mathrm{ref}} H_{1,\mathrm{form}}(h_a^\star) B_{\mathrm{ref}}^\top\phi_n = \lambda_nH_{0,\mathrm{ref}}\phi_n.
```

This operator lives on the node-field domain with declared boundary and constant/conservation-mode handling. $`\lambda_n`$ describes spatial scale under that geometry and metric.

Candidate C’s internal one-form operator $`\Delta_{1,M}`$ has its own retained-coordinate eigenvalues $`\lambda_{M,m}`$. Those eigenvalues enter its resolvent. They are not the field-level $`\lambda_n`$ merely because both arise from graph-Hodge operators.

Spatial scale cannot be relabeled as $`\alpha`$, $`\beta`$, $`\gamma`$, or $`\mu`$.

#### 13.6.2 Four projector families

The corresponding invariant-subspace projectors live in different spaces:

```text
structural projector -> constrained C tangent with structural metric
temporal projector   -> complete committed-state tangent
Read-Back projector  -> current/form response space
spatial projector    -> node-field spatial space
```

Sorted eigenvalue indices are not cross-operator mode identities. A comparison requires an explicit map between spaces and a declared comparison question.

Candidate A makes the mismatch visible: its structural domain is $`\delta C`$ at fixed $`W_A^\star`$, while its complete temporal tangent contains $`(\delta C,\delta W_A)`$ and, for persistent profiles, $`\delta Z_{4,A}`$. A structural-to-temporal comparison requires a declared injection or projection. There is no identity map by notation.

Candidate C may use $`C`$ coordinates for both structural and nonpersistent temporal objects, but the metrics, operator meanings, and projectors remain distinct. Shared coordinates do not make the projectors equal.

#### 13.6.3 Reference transport on a smooth branch

Across a tracked smooth branch, reference transport must carry at least:

```text
measure weight
cochain or fiber metric
conservation tangent and constraint projector
boundary conditions and operator domain
candidate representation or selector basis
isolated cluster projector
```

Node relabeling acts by similarity on operators and congruence on forms. Edge reorientation uses the declared signed cochain transformation. Neither operation turns an analysis projector into runtime state.

Individual eigenvectors are not transported through degeneracy or cluster crossings. The transport object is the isolated cluster or subspace projector. A hard selector requires an isolated cluster, a smooth filter, or a declared event boundary.

Cross-rank and cross-topology continuation remain blocked without a typed interspace map. Section 12 supplies lifecycle transport, reconstruction, loss, and readmission rules, but those rules do not automatically establish differentiable continuation of an analysis mode across the event.

The local classical derivative envelope remains:

```text
fixed topology
fixed selector rank
fixed operator domain
no unresolved active-set, symmetry, or mode crossing
```

This is an analysis envelope, not a claim that the normative substrate is fixed-topology.

### 13.7 Conditioning, nonnormality, complete-chain sensitivity, and current analysis status

#### 13.7.1 Declared analysis metric

After an architecture and formed branch are instantiated, nonnormality is measured in a declared positive analysis metric $`W_{\mathrm{analysis}}`$:

```math
M^\dagger = W_{\mathrm{analysis}}^{-1} M^\top W_{\mathrm{analysis}},
```

```math
\mathcal N(M) = \left\| M^\dagger M-MM^\dagger \right\|_{W_{\mathrm{analysis}}},
```

and the finite-horizon gain is

```math
G_H(M) = \max_{0\le k\le H} \left\|M^k\right\|_{W_{\mathrm{analysis}}}.
```

A moving branch uses the corresponding transported cocycle norm.

Candidate C has a natural committed-state $`H_0`$ metric on its nonpersistent $`C`$ tangent. Candidate A has the natural positive coordinate $`\omega_A=\log(W_A/W_{\mathrm{ref}})`$, but the accepted sources do not fix the relative metric weight between $`C`$ and $`\omega_A`$. Absolute A nonnormality magnitudes, cross-block angles, and cross-architecture temporal comparisons therefore remain blocked until that metric is declared and pressured.

Nonnormal stability analysis also requires singular values, conditioned invariant subspaces, Schur or equivalent stable-subspace representations, resolvent or pseudospectral checks near the boundary, and finite-horizon cocycle norms. The spectral radius alone gives no bound on finite-time amplification across nonnormal maps.

#### 13.7.2 Local regularity certificate

Solver success is not a regularity certificate. To avoid collision with the structural Lagrange multiplier $`\eta_a`$ used in §13.3, write the D8-B regularity perturbation quantity as $`\eta_{\mathrm{reg},a}`$. For a reference root block $`B_{0,a}`$ and current block $`B_a`$, the accepted perturbative certificate is

```math
\eta_{\mathrm{reg},a} = \left\| B_{0,a}^{-1}(B_a-B_{0,a}) \right\| <1,
```

which implies

```math
\left\|B_a^{-1}\right\| \le \frac{\left\|B_{0,a}^{-1}\right\|} {1-\eta_{\mathrm{reg},a}}.
```

A Lipschitz bound on $`B_a-B_{0,a}`$ can turn this into a conservative local radius. No numerical radius is instantiated by the current investigation.

#### 13.7.3 Complete-chain sensitivity

A nonzero direct field term or nonzero generated geometry does not prove that the complete committed transition consumes the channel nontrivially. For a coupling parameter $`\kappa`$ and same-step root $`Y`$, the exact local sensitivity is

```math
Y_{\kappa} = -B_a^{-1}F_{\kappa},
```

```math
D_{\kappa}\Phi_a^{\mathrm{step}}
=
D_Y\Phi_a^{\mathrm{step}}\,Y_{\kappa}
+
\partial_{\kappa}\Phi_a^{\mathrm{step}}.
```

This is the paper’s notation-preserving rewrite of D8-B’s $`\partial_{\kappa}\Phi_a=\Phi_Y Y_{\kappa}+\Phi_{\kappa}`$, with total and explicit parameter dependence distinguished and the step-map superscript preventing collision with the graph potential.

A positive complete-chain claim requires a preregistered nonzero transition sensitivity or a matched enabled-versus-consumer-off difference. The direction cannot be selected after observing the result.

Equation-level consumption, root-level nonannihilation, distinct retained state, and persistent carrier state do not by themselves establish a nonzero committed endpoint effect. That stronger claim remains under `D10-CL-C-004` and `D10-CL-U-002`.

#### 13.7.4 Realization-local analysis coverage

The current analysis coverage is intentionally uneven because the accepted realizations have different regularity and state contracts.

| Realization | Current accepted analysis surface | Current boundary |
|---|---|---|
| CI | D8-B closes exact architecture-local first/second root derivatives, constrained structural second variation, complete-step Jacobian, direct Read-Back operator, spatial operator, projector transport, and test contracts for A and C | no formed branch, numeric operators, spectra, stability, global root, or endpoint witness |
| OS | explicit one-pass transition and split-consistency residual are accepted | no D8-B-style formed-branch operator instantiation or theorem equating OS with CI |
| RG2b | bounded deterministic Lipschitz invariant section is accepted | classical derivative and spectrum require `D10-CL-C-009` |
| PC | authoritative carrier state, exact ZOH writer, bounded domain, release, and matched-forcing contraction are accepted | no instantiated complete-step spectral operator or endpoint hysteresis |
| CI+PC | local hybrid root, carrier writer, gain audit, and complete transition are accepted | no hybrid-specific formed-branch structural/temporal operator instantiation or stability classification |

The common substrate therefore exposes the interfaces needed to construct profile-local analysis. It does not claim that one classical operator package has already been instantiated for all ten profiles.

#### 13.7.5 Section 13 claim ceiling

Section 13 establishes only:

- the distinction among structural, temporal, Read-Back, and spatial operator families;
- the formed-state, retained-state, branch, clock, and reference-transport requirements;
- the accepted coupled/implicit A and C design-level derivative surfaces;
- the exact structural-domain restrictions for A and C;
- the definitions and type boundaries of $`\alpha`$, $`\mu`$, $`\gamma`$, $`\beta`$, and $`\lambda`$;
- the projector, covariance, moving-space, local-regularity, nonnormality, and complete-chain witness contracts;
- the exact current lack of numerical formed-branch instantiation.

It does not establish:

- numeric $`\alpha`$, $`\beta`$, $`\gamma`$, $`\mu`$, or $`\lambda`$ values;
- a formed V4 branch;
- structural or temporal stability;
- continuation-spectrum identity;
- slow-mode classification;
- nonzero committed endpoint effect;
- global root uniqueness;
- classical RG2b derivatives;
- cross-rank or cross-topology continuation;
- cross-profile comparison or ranking;
- one common analysis metric for A and C;
- runtime implementation.

---

## 14. Inheritance, Specialization, and Reduction

The [GRC9V4 Constitutive Design Investigation](https://github.com/urosj/graph-reflexive-coherence/blob/89055aec9357b3263c60047f0bf2fa54c7255039/implementation/investigations/grc9v4-constitutive-design/README.md) began in the GRC9V3 lineage, but its [accepted D10.2 provenance audit](https://github.com/urosj/graph-reflexive-coherence/blob/89055aec9357b3263c60047f0bf2fa54c7255039/implementation/investigations/grc9v4-constitutive-design/decisions/D10_2FullSubstrateProvenanceAndPromotionAudit.md) separates the graph-generic V4 architecture from the nine-port specialization. The resulting relation is

```math
\boxed{ \mathrm{GRCV4} \xrightarrow{\text{nine-port specialization}} \mathrm{GRC9V4} \xrightarrow{\text{disabled V4 profile}} \mathrm{GRC9V3} }.
```

This factorization is an accepted bounded result for the current D11 successor population. It preserves the D10/D10.2 population unchanged and adds the accepted D11-C graph-generic baseline closure and D11-G9 specialization closure. It is not a universal theorem about every future V4 profile, and it does not by itself implement any of the three substrates.

### 14.1 Graph-generic inheritance from GRC-v3

GRC-v4 inherits the graph substrate and baseline transport lineage already available in [GRC-v3](../2026-02-GRC-V3.md):

- finite oriented graph and stable graph identity;
- scalar vertex resource $`C`$;
- graph incidence and antisymmetric edge current;
- explicit deterministic graph differential contract;
- positive scalar edge-mobility reference;
- graph potential and potential-flow equations;
- one incidence-based continuity write;
- graph measure, charge, and conservation tangent;
- topology-aware identity and lifecycle semantics.

The independently promoted parent objects include:

```text
CORE-C-AUTHORITY
CORE-INCIDENCE-CONTINUITY
CORE-GENERAL-CHARGE
CORE-CHARGE-TANGENT
CORE-STRUCTURAL-CHARGE-PROJECTOR
CORE-UNIT-MEASURE
CORE-EXTERNAL-EVENT-CHARGE

BASE-SCALAR-MOBILITY
BASE-POTENTIAL
BASE-POTENTIAL-FLOW
BASE-GRC-DIFFERENTIAL
```

No ordered-port, row/column-chart, or nine-port capacity premise is required to derive these objects.

GRC-v4 does not simply rename GRC-v3. It adds the profile-explicit causal and structural architecture around the inherited graph dynamics:

- explicit retention, Read-Back, and write-back roles;
- declared candidate and realization authority;
- graph $`K_4`$ and the corrected Hodge/flat/sharp type split;
- generated structural geometry and profile-local temporal realization;
- one complete-step transaction and atomic failure;
- complete lifecycle, migration, event, history-loss, and target-readmission contracts;
- profile-scoped compatibility and successor grammar.

The inherited baseline equations remain graph-generic even where a complete profile uses retained mobility or generated geometry as their inputs.

### 14.2 Graph-generic V4 constitutive and realization content

The governing substrate-independence test is:

> Delete the premise “this came from GRC9V3.” Can the object still be derived from GRC-v3 or general-GRC contracts?

For the current population, the following V4 families survive that test.

#### 14.2.1 Candidate A

The graph-generic Candidate A content includes:

```text
A-GW-FUNCTIONAL
A-WHAT
A-DIRECTIONAL-CONTRAST
A-READ-CLOSURE
A-WRITER-TARGET
A-RETAINED-WRITER
A-STATE-REDUCTION
L-A-INITIALIZER-GRC
```

The promoted functional is exactly the accepted curvature-disabled D7 profile over an admitted deterministic graph differential backend. Promotion does not include the fixed GRC9 row-basis backend or any future curvature-conditioned successor.

#### 14.2.2 Candidate C

The graph-generic Candidate C content includes:

```text
C-SECTOR
C-SELECTOR
C-HODGE-MAPS
C-READ-BACK
C-AUTHORITY
C-BASELINE-TRANSPORT-REFERENCE
C-BASELINE-POTENTIAL
C-BASELINE-CURRENT
```

Its derived sector, Hodge package, retained response, $`C`$-only authority, positive profile/reference transport field, direct retained-Hodge potential, and exact baseline current require general graph-Hodge contracts, not nine-port mechanics. The three D11-C objects are graph-generic, revision-specific Candidate C authority; they do not become inherited core or make $`H_{1,\mathrm{form}}`$ and $`M_{4,C}`$ the same typed object.

#### 14.2.3 Structural geometry and mobility

The graph-generic geometry content includes:

```text
CORE-K-STRUCTURAL-ROLE
GEOM-K4
GEOM-H1-FORM
GEOM-GJ
GEOM-M4
GEOM-K4-TO-H4-TO-h4
GEOM-ASSEMBLY
GEOM-COVARIANCE
```

Core $`K\mapsto g[K]`$ remains substrate-independent theory. Graph $`K_4`$ is its GRC realization on oriented one-forms. $`M_4`$ remains candidate-specific transport mobility and does not inherit authority from $`H_{1,\mathrm{form}}`$, $`G_J`$, $`h_4`$, or overlap assembly.

#### 14.2.4 Realization and lifecycle grammar

All five current realization families survive the graph-generic derivation:

```text
REAL-CI
REAL-OS
REAL-RG2B
REAL-PC
REAL-CI-PC
```

The remaining common complete-step and lifecycle objects also survive; the Candidate A initializer is already listed with Candidate A above:

```text
L-AUTHORITATIVE-CURRENT
L-CONTINUITY-WRITE
L-POSTCONTINUITY-REFRESH
L-ATOMICITY
L-SNAPSHOT-RESET
L-PROFILE-MIGRATION
L-TOPOLOGY-EVENT
L-ORDERED-RECEIPTS
L-SINGULAR-FAIL-CLOSED
L-PROFILE-GRAMMAR
```

The specification-meta grammar is also substrate-independent:

```text
SPEC-PROFILE-GRAMMAR
SPEC-FUTURE-ADMISSION
SPEC-B-SLOT
SPEC-CLAIM-CEILINGS
SPEC-NORMALIZATION-UNITS-GAUGE-DOMAIN-SOLVER
SPEC-COMPOSITION-PROFILE-IDENTITY
SPEC-VERIFICATION-REGISTRY
```

These objects govern profile identity and claims. They are not physical evidence for a candidate or realization.

Across the immutable D10.2 population, the graph-generic/core/meta side contains 54 `promotion_proved` objects and the GRC9 side contains 13 `specialization_only` objects. D11-C adds three graph-generic Candidate C objects; D11-G9 adds ten GRC9V4-only specialization objects. That D10/D11 census is 57 graph-generic/core/meta objects plus 23 specialization objects, or 80 normative objects, without rewriting the D10.2 partition. Later P9 objects have separate authority; this census does not retroactively promote or count them.

#### 14.2.1 Abundance availability is interface authority, not a new functional

The [accepted P9-4.9.1a decision](https://github.com/urosj/graph-reflexive-coherence/blob/89055aec9357b3263c60047f0bf2fa54c7255039/implementation/investigations/grc9v4-constitutive-design/decisions/P9AbundanceInterfaceAuthority.json)
(`P9-4.9.1a-CL-N-001`, `P9-EC-ABUNDANCE-INTERFACE`,
`P9-EC-ABUNDANCE-OBSERVATION`, `P9-EC-ABUNDANCE-FAILURE-AND-CEILING`)
closes an inherited public-interface availability gap. It does not retroactively
supply absent D10/D11 authority or define a numeric measure of abundance.
The policy is `grcv4-family-abundance-diagnostic-v1`.

Enabled V4 retains the common `abundance` key. Without an admitted numeric
family definition, the exact projection is `abundance=null`,
`abundance_status="unavailable_no_admitted_definition"` and
`abundance_observation=null`. A computed zero, no admitted meaning, and failure
of an advertised detector are three different outcomes. Neither charge, node
count nor `basin_attributes` licenses a numeric substitution. No numeric
definition is selected here for generic GRCV4 or enabled GRC9V4.

Numeric availability requires the exact `v4_abundance_diagnostic` capability
and a versioned family definition, detector, domain, units and producing stage
admitted under the applicable V4 interface/specification release. The observation
binds `definition_id`, `detector_id`, `stage`, `observed_state_digest` and
`model_identity`. The digest names the captured committed state for read-only
observation or the fully reconstructed prospective target for a successful step,
not the pre-operation source. Exported observations retain their release context;
scientific model identity alone does not determine diagnostic semantics.

An advertised detector must be total over its advertised domain. Failure on an
otherwise admitted state is a typed conformance/programmer error, not a scientific
or diagnostic outcome. It may abort publication under the atomic API contract
and preserve the full prestate, but its value never controls evolution, admission,
solver disposition, sparks or selection. Unsupported declared definitions cannot
be disguised as unavailable. Diagnostic identity is not a new scientific
model/profile coordinate, state variable or trajectory parameter; changing a
read-only definition need not change otherwise identical substrate physics.

Disabled GRC9V4 retains its exact declared legacy observable projection; this
rule does not rewrite common/V3/GRC9V3 semantics. Numeric abundance, generic basin
detection, increasing abundance and G2 conformance remain unclaimed. The precise
field/type, freshness and consumer obligations belong to the V4 interface
extension; this is an availability contract, not an additional constitutive law.

### 14.3 GRC9V4 as a substantive nine-port specialization

GRC9V4 specializes the common GRC-v4 contract by adding mechanics that require the nine-port substrate or deliberately target GRC9V3 compatibility.

The intrinsic nine-port objects are:

```text
GRC9-ORDERED-PORTS
GRC9-ROW-COLUMN-CHART
GRC9-SATURATION
GRC9-MECHANICAL-EXPANSION
GRC9-HYBRID-SPARK
GRC9-CHILD-BASIN-STABILIZATION
GRC9-COLUMN-COARSE-GRAINING
BASE-GRC9-ROW-BASIS-DIFFERENTIAL
```

They provide:

- nine ordered ports per module;
- the fixed $`3\times 3`$ row/column chart;
- the row-basis differential and flux-summary backend;
- finite local port-capacity saturation;
- column-preserving mechanical expansion;
- the hybrid saturation-plus-degeneracy spark candidate;
- post-expansion child-basin completion;
- chart-specific column coarse-graining and reconstruction.

D11-G9 closes the formerly underdetermined saturated-expansion allocation with ten additional GRC9V4-only objects:

```text
GRC9-EXPANSION-SOURCE-ADMISSION
GRC9-EXPANSION-EXACT-BOUNDARY-MAP
GRC9-EXPANSION-CHIRAL-SAME-PORT-SPINE
GRC9-EXPANSION-GROWTH-PHASE
GRC9-EXPANSION-RECURSIVE-SAME-PORT-TREE
GRC9-EXPANSION-AXIS-BALANCE
GRC9-EXPANSION-BOND-SEED
GRC9-EXPANSION-RESOURCE-MAP
GRC9-EXPANSION-TARGET-READMISSION
GRC9-LEGACY-EXPANSION-DEFICIENCY
```

These objects bind the enabled saturated source gate, reserve the exact old boundary endpoints, choose explicit chirality and conditional growth phase, construct the deterministic same-port tree, preserve row/column balance, initialize new reference bonds, transport current and reset resource state, and require complete target readmission. Appendix A states the exact equations and the defined-domain boundary for unchanged legacy authority.

These mechanics make GRC9V4 substantive. It is not only an adapter around generic GRC-v4.

At the same time, this factorization does not prove that nine ports are uniquely necessary, that every V4 profile needs a port chart, or that generic graph degree pressure is equivalent to GRC9 saturation.

### 14.4 GRC9-specialization-specific compatibility objects

Some objects are specialization-specific not because their mathematics intrinsically requires nine ports, but because their normative target is exact GRC9V3 behavior.

These include:

```text
BASE-DISABLED-TRANSITION
BASE-DISABLED-STATE
BASE-DISABLED-OBSERVABLE
BASE-DISABLED-LIFECYCLE
L-A-INITIALIZER-GRC9V3
```

The graph-generic Candidate A initializer reconstructs a lawful target $`W_A`$ from target graph, context, authoritative $`C`$, and the promoted differential/functional contract. The exact GRC9V3 initializer binding selects the historical GRC9V3 base-conductance reconstruction. Only the latter remains specialization-specific.

Section 12.6 now separately binds the optional P9 target-reference-pass producer
and requires final target readmission. It does not automatically select that
producer for exact GRC9V3 initialization or change Appendix A's binding.

Likewise, exact compatibility with GRC9V3 is not a generic GRC-v4 property. It is an obligation of the GRC9V4 specialization, and D11-G9 limits that exactness to inputs for which unchanged legacy authority defines a unique target. The saturated port-$`5`$ collision lies outside that domain and fails closed without modifying GRC9 or GRC9V3.

### 14.5 Four independent disabled-reduction surfaces

For every one of the ten complete current profiles, exact disabled compatibility is split into four independent surfaces:

1. **transition reduction** — the disabled V4 transition equals the declared GRC9V3 target transition;
2. **state reduction** — authoritative V4 state projects to the profile-scoped GRC9V3 state surface;
3. **observable reduction** — the declared V4 observable/derived surface reduces to its GRC9V3 target;
4. **lifecycle reduction** — snapshot, reset, event, migration, and history semantics reduce to the declared GRC9V3 lifecycle.

The complete matrix is

```math
10\ \text{ profiles} \times 4\ \text{ surfaces} = 40\ \text{ compatibility contracts}.
```

The current profiles are:

| Candidate | CI | OS | RG2b | PC | CI+PC |
|---|---|---|---|---|---|
| A | `A_CI` | `A_OS` | `A_RG2b` | `A_PC` | `A_CI_PC` |
| C | `C_CI` | `C_OS` | `C_RG2b` | `C_PC` | `C_CI_PC` |

Each cell has its own transition, state, observable, and lifecycle obligation. Passing one surface never implies another. “Backward compatible” is therefore too coarse unless the four surfaces and complete-profile scope are named.

These forty rows remain unchanged. D11-G9 adds a separate event-domain boundary: when the disabled branch requests the legacy saturated expansion whose inherited port-$`5`$ clauses collide, the legacy target is undefined. The event returns `legacy_expansion_target_undefined`, identifies the conflicting clauses, and commits no mutation. Executing the enabled V4 expansion is not exact legacy compatibility.

The reduction also does not erase the enabled V4 ontology. It specifies the lawful disabled limit inside the GRC9 specialization. Read-off, writer-off, neutral carrier, migration loss, administrative reset, and disabled V4 compatibility remain distinct interventions.

### 14.6 Meaning and limit of the factorization

The accepted factorization changes the ownership and presentation of the substrate:

```text
GRC-v4 substrate account:
  owns the graph-generic common architecture, A/C profiles,
  realization grammar, complete step, lifecycle, and provenance-bounded claims

GRC9V4 appendix to the substrate account:
  imports GRC-v4 and adds the substantive nine-port mechanics,
  row-basis backend, exact GRC9V3 initializer, and disabled reductions

later normative specifications:
  encode the accepted GRC-v4 and GRC9V4 scientific sources without
  changing their mathematical ownership or introducing a second derivation

GRC9V3:
  remains the exact target of the disabled GRC9V4 profiles
```

This does not change runtime state by itself. D10.2 and D11 wrote no runtime implementation and changed no GRC9/GRC9V3 source authority. They authorize the graph-generic/substrate-specialization decomposition and the two bounded successor closures after human acceptance; they do not claim implementation conformance.

The factorization is bounded to the **current D11 successor population**. The D10.2 label `current_promoted_common` remains historical to its 67-object population; D11 adds authority append-only rather than rewriting that label into permanent universality.

The bounded-completeness condition `D10-CL-C-012` remains fully active. The ten current profiles are the complete currently admitted initial population, not a completeness theorem over all future constitutive, temporal, history, hybrid, or geometry profiles.

D11 reopens and satisfies substrate provenance for exactly its own successor population: three Candidate C objects and eleven contracts in D11-C, followed by ten GRC9V4 specialization objects and twenty contracts in D11-G9. The accepted successor claims `D11-C-CL-O-001` and `D11-G9-CL-N-001` preserve reciprocal edges to their D10 predecessors without changing any predecessor class or status.

### 14.7 Future-profile provenance reopening

Every materially distinct successor must reopen provenance and the earliest accepted contract it changes. This includes a successor that changes:

- state or resource authority;
- retention, Read-Back, or writer law;
- current closure or singular-domain treatment;
- geometry/Hodge/mobility ownership;
- realization timing or persistent history;
- composition gain;
- normalization, units, or gauge;
- event, migration, or lifecycle semantics;
- exact GRC9V3 compatibility.

A successor may remain graph-generic, become GRC9-specific, or require another substrate specialization. Its classification cannot be inherited from the current population merely because it reuses some symbols.

#### Section 14 claim ceiling

Section 14 establishes:

- the graph-generic GRC-v4 common architecture for the current population;
- GRC9V4 as its substantive nine-port specialization;
- exact disabled GRC9V3 compatibility as specialization content;
- the separation of graph-generic, core-theory, GRC9-intrinsic, and GRC9-specialization-specific objects;
- the four-surface compatibility matrix;
- the future-profile provenance reopening rule;
- the D11-C graph-generic Candidate C baseline closure;
- the D11-G9 GRC9V4-only saturated-expansion closure and legacy defined-domain boundary.

It does not establish:

- that every future V4 object is graph-generic;
- that nine ports are unnecessary or uniquely necessary;
- that GRC9V4 is only a compatibility shim;
- that exact GRC9V3 reduction is a generic GRC-v4 theorem;
- runtime implementation or conformance;
- future-exhaustive profile taxonomy.

No new substrate-provenance investigation is required for the current D11 successor population. A new provenance item is activated only by a materially distinct successor or an attempted broader substrate claim.

---

[Continue to §§15–17. Constructive spark completion, claims, and conclusion](15-17-spark-and-claims.md).
