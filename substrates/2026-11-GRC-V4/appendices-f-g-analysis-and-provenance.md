[GRC-v4 · Contents](../2026-11-GRC-V4.md#contents)

## Appendix F. Continuation and Analysis Interfaces and Nonclaims

This appendix retains the broader analysis-interface scope. The local
full-state contraction certificates in §15 and Appendix H are separate
instantiations; they do not claim numerical continuation spectra or the
architecture-wide analysis package below.

### F.1 Purpose and lineage rule

This appendix collects the analysis interfaces already exposed by Section 13. It does not instantiate a formed branch, numerical operator, spectrum, metric, stability result, endpoint witness, or profile comparison.

The D10.2 registry audits parent normative objects and subordinate specification equations/contracts. It does not enumerate every algebraic derivative used by D3, D8-A, and D8-B. Therefore the analysis equations below retain direct lineage to those accepted records, followed by the relevant D10 claim and verification boundaries. They do not receive invented D10.2 identifiers.

### F.2 Formed-state and branch prerequisites

| Analysis prerequisite | Required content | Blocked substitute |
|---|---|---|
| Structural reference state | constrained critical state on declared structural domain | initialized or merely nonneutral state |
| Retained structural state | structural reference state plus accepted retained-formation/retaining contract | slow coefficient or persistent bytes alone |
| Smooth branch $`X_\star(\theta)`$ | same transported functional, identity/basin semantics, tangent, metric, constraints, boundary, and isolated subspace | sequence of unrelated snapshots |
| Branch clock | declared relation among branch parameter $`\theta`$, runtime clock, and temporal analysis clock | assuming all clocks coincide |
| Smooth chart | fixed topology, operator domain, selector rank, and unresolved active-set/mode crossings absent | treating event or rank crossing as an ordinary derivative point |
| Reference transport | measure, metric, tangent/projector, boundary/domain, candidate basis, and isolated cluster projector | index-matching eigenvectors across states |

Retained formation and structural stationarity remain distinct. A lifecycle continuation is not automatically a differentiable analytical continuation.

### F.3 Four noninterchangeable operator families

| Family | Native object | Native space | Spectral label | Meaning | Not interchangeable with |
|---|---|---|---|---|---|
| Structural | constrained second variation of $`F_{\mathrm{struct}}`$ | admitted structural tangent/tangent cone | $`\alpha_n`$ | restoring, marginal, or unstable structural direction | temporal multiplier, read gain, spatial scale |
| Temporal | derivative of complete committed-state map | complete committed-state tangent | $`\mu_n`$; $`\gamma_n`$ only with clock/log branch | step multiplier or declared rate | structural Hessian or solver Jacobian |
| Read-Back | frozen-state derivative of explicit read current | physical-current or identified one-form space | $`\beta_n`$ | direct enacted response gain | full step Jacobian or structural stiffness |
| Spatial | positive graph field operator at formed geometry | node-field space | $`\lambda_n`$ | graph spatial scale | any of $`\alpha`$, $`\beta`$, $`\mu`$, $`\gamma`$ |

### F.4 Coupled-root derivatives

For CI profiles,

```math
F_a(Y_a;X_a)=0,
\qquad
Y_a=(J_a,h_a),
```

with root block

```math
B_a=D_YF_a.
```

Here $`B_a`$ is the coupled root Jacobian, not graph incidence. On the declared regular chart,

```math
D_XY_a[u]
=-B_a^{-1}D_XF_a[u].
```

On the accepted $`C^2`$ subchart,

```math
\begin{aligned}
D_X^2Y_a[u,v]
={}&-B_a^{-1}\Bigl(
D_{XX}^2F_a[u,v]
+D_{XY}^2F_a[u,D_XY_a[v]]\\
&\qquad
+D_{YX}^2F_a[D_XY_a[u],v]
+D_{YY}^2F_a[D_XY_a[u],D_XY_a[v]]
\Bigr).
\end{aligned}
```

Classical derivatives stop at singular root blocks, topology changes, selector-rank changes, or undeclared nonsmooth active-set crossings.

### F.5 Structural continuation and $`\alpha`$

For the current ten profiles, the structural constraint uses $`Q_\varpi(C)`$ with fixed $`\varpi`$, so $`D_hQ_\varpi=0`$. The $`Q(C,h)`$ notation below is the broader inherited analysis envelope for a separately declared geometry-dependent quadrature or measure profile; it is not a second current-population charge law.

On a smooth slaved branch,

```math
F_{\mathrm{struct},a}^{\mathrm{red}}(C)
=
P_{\mathrm{struct}}(C,h_a(C);\text{fixed candidate context})
-
\eta_a[Q(C,h_a(C))-Q_0].
```

With

```math
L_a(C,h)=P_{\mathrm{struct}}(C,h)-\eta_a[Q(C,h)-Q_0],
```

the complete reduced second variation is

```math
\begin{aligned}
D^2F_{\mathrm{struct},a}^{\mathrm{red}}[u,v]
={}&D_{CC}^2L_a[u,v]
+D_{Ch}^2L_a[u,Dh_a[v]]
+D_{hC}^2L_a[Dh_a[u],v]\\
&+D_{hh}^2L_a[Dh_a[u],Dh_a[v]]
+D_hL_a[D^2h_a[u,v]].
\end{aligned}
```

For the graph-field contribution on the current fixed graph stratum, take the fixed diagonal vertex measure $`H_0=\operatorname{diag}(\mu)`$ of §6.3. Then

```math
P_G(C,H)
=
\frac{\kappa_C}{2}(d_0C)^\top H(d_0C)
+
\sum_i(H_0)_{ii}W_{\mathrm{pot}}(C_i),
```

where $`H`$ is the branch-evaluated one-form Hodge/geometry operator in the graph Dirichlet term, not Candidate A’s retained mobility or the complete geometry/lifecycle state,

and with $`e^\star=d_0C^\star`$,

```math
\begin{aligned}
Q_a[u,v]
={}&\kappa_C(d_0u)^\top H_a(d_0v)
+u^\top H_0\operatorname{Diag}(W_{\mathrm{pot}}''(C^\star))v\\
&+\kappa_C(d_0u)^\top H_a'[v]e^\star
+\kappa_C(d_0v)^\top H_a'[u]e^\star
+\frac{\kappa_C}{2}(e^\star)^\top H_a''[u,v]e^\star.
\end{aligned}
```

On the declared structural tangent $`V_a`$ and metric,

```math
Q_{\mathrm{struct},a}[u,v]
=\langle u,\mathcal C_{\mathrm{struct},a}v\rangle_a,
```

```math
\mathcal C_{\mathrm{struct},a}u_n=\alpha_nu_n.
```

Only after the complete functional, tangent, metric, constraints, nulls, boundary conditions, and branch are instantiated does $`\alpha_n`$ carry a structural interpretation.

Candidate A’s current structural domain is $`\delta C`$ at fixed $`W_A^\star`$ unless a new joint structural functional is supplied. Candidate C’s sector remains derived from $`\delta C`$ and selector differentiation; it is not an independent structural coordinate. Its complete structural chain includes the accepted $`\delta H_{1,\mathrm{form},M}`$, $`\delta\Phi_{0,C}`$, and $`\delta J_{0,C}`$ terms from `D11-C-EC-C-J0-DERIVATIVE`; omitting the direct baseline derivative would not represent the accepted C profile.

### F.6 Complete temporal map, $`\mu`$, and $`\gamma`$

The committed-state map is written $`\Phi_a^{\mathrm{step}}`$ to avoid collision with graph potential. Its derivative is

```math
M_a=D_X\Phi_a^{\mathrm{step}},
```

with multipliers

```math
M_av_n=\mu_nv_n.
```

A rate

```math
\gamma_n=-\frac{\log\mu_n}{\Delta t}
```

is finite for a nonzero multiplier with a declared positive step duration and a chosen logarithm branch. A zero multiplier has no finite logarithmic rate.

For the nonpersistent graph-generic A-CI profile of §13.4.1, the two-input writer gives

```math
\delta C^+
=
\delta C-\Delta t\,B_{\mathrm{ref}}\delta J_A
+D\,\mathrm{boundary}_A[\delta X],
```

```math
\begin{aligned}
\delta W_A^+
={}&a_A\operatorname{Diag}\!\left(\frac{W_A^+}{W_A}\right)\delta W_A\\
&+(1-a_A)\operatorname{Diag}\!\left(\frac{W_A^+}{W_{\mathrm{drv},A}}\right)
DG_W[\delta C^+,\delta J_A].
\end{aligned}
```

Writing

```math
\mathsf J_{A,C}=D_CJ_A,
\qquad
\mathsf J_{A,W}=D_{W_A}J_A,
```

```math
P_C=I-\Delta t\,B_{\mathrm{ref}}\mathsf J_{A,C}
+D_C\,\mathrm{boundary}_A,
```

```math
P_W=-\Delta t\,B_{\mathrm{ref}}\mathsf J_{A,W}
+D_{W_A}\,\mathrm{boundary}_A,
```

```math
D_CW_{\mathrm{drv},A}=G_{C,W}P_C+G_{J,W}\mathsf J_{A,C},
```

```math
D_{W_A}W_{\mathrm{drv},A}=G_{C,W}P_W+G_{J,W}\mathsf J_{A,W},
```

gives the block map

```math
M_A=
\begin{bmatrix}
P_C&P_W\\
D_CW_A^+&D_{W_A}W_A^+
\end{bmatrix}.
```

The separately defined nine-port quartic A writer also uses incoming conductance in its weighted row means. Its writer-target derivative includes the direct $`\partial_W\mathcal W[\delta W]`$ term described in §13.4.1.

For the nonpersistent C-CI profile, with $`P_J`$ the current-block projection $`P_J(\delta J,\delta h)=\delta J`$ defined in §13.4.2,

```math
M_C
=
I-\Delta t\,B_{\mathrm{ref}}P_J(-B_C^{-1}D_CF_C)
+D\,\mathrm{boundary}_C.
```

Here $`D_CF_C`$ includes the full D11-C baseline path

```text
C -> P_M -> T_C -> H_1,form,M -> Phi_0,C -> J_0,C
```

before the total-current and root derivatives are assembled.

Persistent profiles require the exact additional $`\delta Z_{4,a}`$ writer blocks. They are not inferred from the nonpersistent matrices.

At a fixed point, the linearized step on the unprotected admissible tangent space is asymptotically stable exactly when

```math
\rho(M_a)<1
```

where $`M_a`$ here is restricted to that space. When the spectral radius is one, linearization alone generally leaves nonlinear attraction undecided. The general profile calculation above leaves the multipliers unevaluated.

For a moving branch,

```math
M_k:T_{X_k}\mathcal X\longrightarrow T_{X_{k+1}}\mathcal X,
```

```math
\widetilde M_k
=
U_{k+1\to0}M_kU_{0\to k},
```

```math
\widetilde M_{n:0}
=
\widetilde M_{n-1}\cdots\widetilde M_0.
```

The output transport is indexed by $`k+1`$, not $`k`$.

### F.7 Direct Read-Back and $`\beta`$

The frozen-state direct operator is

```math
R_{\mathrm{dir},a}=D_Jj_a,
\qquad
R_{\mathrm{dir},a}w_n=r_nw_n,
```

with enacted operator

```math
B_{\mathrm{rb},a}=\zeta_aR_{\mathrm{dir},a},
\qquad
\beta_n=\zeta_ar_n.
```

For Candidate A,

```math
B_{\mathrm{rb},A}
=
\zeta_A\chi_A\operatorname{Diag}(q_A^\star),
```

```math
r_{A,e}=\chi_Aq_{A,e}^\star,
\qquad
\beta_{A,e}=\zeta_A\chi_Aq_{A,e}^\star.
```

For Candidate C, with

```math
Q_C=I_{4M}G_J,
```

```math
B_{\mathrm{rb},C}
=
\zeta_C\chi_CQ_C^{-1}\widehat R_{C,M}Q_C,
```

```math
B_{\mathrm{rb},C,M}
=
\zeta_C\chi_C\widehat R_{C,M}.
```

The pulled-back physical response metric is

```math
W_{\mathrm{rb},C}^{\mathrm{phys}}
=
Q_C^\top H_{1,\mathrm{form},M}Q_C.
```

If $`\lambda_{M,m}`$ is an eigenvalue of $`\Delta_{1,M}`$,

```math
r_{C,m}=\frac{\chi_C}{1+\tau_C\lambda_{M,m}},
```

```math
\beta_{C,m}=\frac{\zeta_C\chi_C}{1+\tau_C\lambda_{M,m}}.
```

The kinetic threshold

```math
1\in\operatorname{Spec}(B_{\mathrm{rb},a})
```

blocks the frozen direct current inverse; it does not imply structural marginality, temporal neutrality, spark, basin birth, or topology change.

### F.8 Spatial operator and $`\lambda`$

At formed geometry,

```math
L_{\mathrm{sp},a}
=
\Delta_0(h_a^\star)
=
H_{0,\mathrm{ref}}^{-1}
B_{\mathrm{ref}}
H_{1,\mathrm{form}}(h_a^\star)
B_{\mathrm{ref}}^\top.
```

The weighted eigenproblem is

```math
B_{\mathrm{ref}}H_{1,\mathrm{form}}(h_a^\star)B_{\mathrm{ref}}^\top\phi_n
=
\lambda_nH_{0,\mathrm{ref}}\phi_n.
```

Candidate C’s internal retained-coordinate $`\lambda_{M,m}`$ values are not automatically the field-level $`\lambda_n`$ values.

### F.9 Projectors and reference transport

| Projector | Native space | Required metric/domain | Forbidden identification |
|---|---|---|---|
| Structural | constrained $`C`$ tangent or declared tangent cone | structural metric, constraints, null handling | temporal or selector projector |
| Temporal | complete committed-state tangent | complete-state analysis metric | structural Hessian projector |
| Read-Back | physical-current or retained one-form response space | current/response metric | spatial projector |
| Spatial | node-field space | graph measure, boundary, constant-mode handling | sorted-index identity with any other family |

Across a smooth branch, transport must carry measure, metric, tangent, constraints, boundary/operator domain, candidate/selector basis, and isolated cluster projector. Individual eigenvectors are not transported through degeneracy or cluster crossings; isolated subspaces are.

Cross-rank and cross-topology spectral continuation remains blocked without a typed differentiable interspace map. Lifecycle readmission alone does not supply one.

### F.10 Nonnormality, regularity, and complete-chain sensitivity

For declared positive analysis metric $`W_{\mathrm{analysis}}`$,

```math
M^\dagger=W_{\mathrm{analysis}}^{-1}M^\top W_{\mathrm{analysis}},
```

```math
\mathcal N(M)=\lVert M^\dagger M-MM^\dagger\rVert_{W_{\mathrm{analysis}}},
```

```math
G_H(M)=\max_{0\le k\le H}\lVert M^k\rVert_{W_{\mathrm{analysis}}}.
```

Candidate A’s relative metric weight between $`C`$ and $`\omega_A=\log(W_A/W_{\mathrm{ref}})`$ remains unfrozen, so absolute A nonnormality and cross-profile temporal magnitudes remain unavailable.

For reference root block $`B_{0,a}`$,

```math
\eta_{\mathrm{reg},a}
=
\lVert B_{0,a}^{-1}(B_a-B_{0,a})\rVert<1,
```

which implies

```math
\lVert B_a^{-1}\rVert
\le
\frac{\lVert B_{0,a}^{-1}\rVert}
{1-\eta_{\mathrm{reg},a}}.
```

For coupling parameter $`\kappa`$,

```math
Y_\kappa=-B_a^{-1}F_\kappa,
```

```math
D_\kappa\Phi_a^{\mathrm{step}}
=
D_Y\Phi_a^{\mathrm{step}}Y_\kappa
+
\partial_\kappa\Phi_a^{\mathrm{step}}.
```

A positive complete-chain effect requires a preregistered nonzero transition sensitivity or matched enabled-versus-consumer-off difference. Equation-level consumption and distinct carrier state alone do not prove a committed endpoint effect.

### F.11 Realization-local analysis coverage

| Realization | Accepted current analysis surface | Current boundary |
|---|---|---|
| CI | exact design-level first/second root derivatives, constrained structural second variation, complete-step Jacobian, direct read operator, spatial operator, projector transport, and test contracts for A/C | no formed branch, numerical operators, spectra, stability, global roots, or endpoint witness |
| OS | exact one-pass transition and split-consistency residual | no theorem equating OS with CI and no instantiated formed-branch operator package |
| RG2b | bounded deterministic Lipschitz invariant section | no classical derivative or spectrum without the accepted differentiability condition |
| PC | authoritative carrier, exact ZOH writer, bounded domain, release, matched-forcing contraction | no instantiated complete-step spectrum or endpoint hysteresis |
| CI+PC | local hybrid root, carrier writer, gain audit, complete transition | no hybrid-specific formed-branch operator instantiation or stability classification |

### F.12 Uninstantiated evidence obligations and nonclaims

| Desired stronger statement | Missing evidence or declaration | Current treatment |
|---|---|---|
| Numerical $`\alpha`$, $`\beta`$, $`\mu`$, $`\gamma`$, or $`\lambda`$ | formed branch, coefficients, domains, metrics, operators, numerical evaluation | not claimed |
| Structural or temporal stability | instantiated structural and committed-state operators plus appropriate spectral/nonnormal analysis | not claimed |
| Candidate A absolute nonnormality | complete-state analysis metric fixing relative $`C`$/$`\log W_A`$ weight | not claimed |
| Classical RG2b spectrum | accepted $`C^1`$ invariant-section result | not claimed |
| Cross-event mode continuation | differentiable typed interspace transport and isolated cluster tracking | not claimed |
| Endpoint hysteresis | complete-chain committed-state or observable witness | not claimed |
| Physical A/C nonabsorbability | matched baseline-reparameterization discriminator | not claimed |
| Profile preference/ranking | matched formed-branch units, capacities, amplitudes, and objective | explicitly blocked without evidence |
| One universal continuation spectrum | identification theorem among four operator families | explicitly rejected |

### F.13 Appendix F claim ceiling

Appendix F defines analysis interfaces and their exact prerequisites. It does not instantiate a formed branch, classical package for all ten profiles, numerical modes, stability, cross-event mode identity, endpoint effect, candidate discrimination, analysis metric for A, or profile ranking.

---

## Appendix G. D11 and P9 Initializer Authority and Provenance Register

Sections G.1–G.4 retain the append-only D11 authority and its historical census.
Section G.5 separately records the P9 initializer successor. This appendix does
not reproduce or rewrite the immutable D10/D10.2 register or reclassify its claims.

### G.1 Accepted sources and claims

| Successor | Accepted record | Selected profile | Claim and class |
|---|---|---|---|
| D11-C | [Candidate C baseline transport and mobility resolution](https://github.com/urosj/graph-reflexive-coherence/blob/89055aec9357b3263c60047f0bf2fa54c7255039/implementation/investigations/grc9v4-constitutive-design/decisions/D11CCandidateBaselineTransportAndMobilityResolution.md) | `C-HM-STIFFNESS-BASELINE-v1` | `D11-C-CL-O-001` — `optional_profile_normative` |
| D11-G9 | [Axis-preserving expansion port-allocation resolution](https://github.com/urosj/graph-reflexive-coherence/blob/89055aec9357b3263c60047f0bf2fa54c7255039/implementation/investigations/grc9v4-constitutive-design/decisions/D11G9CanonicalExpansionPortAllocationResolution.md) | `grc9v4_axis_preserving_chiral_same_port_expansion_v1` | `D11-G9-CL-N-001` — `GRC9V4_specialization_normative` |

The D11-C selected candidate is `D11-C-T3a`, with decision digest `82e8008e8edade39db7b5327a31a807031b712dcc86b3fe3e8c0977bda51e797`. The D11-G9 selected candidate is `D11-G9-P4a`, with decision digest `a0813ceead2c992ec197790abd8a0ceea167ae2d952f853cf48f1db4d8001615`.

### G.2 Append-only normative objects

| Successor | Objects |
|---|---|
| D11-C | `C-BASELINE-TRANSPORT-REFERENCE`, `C-BASELINE-POTENTIAL`, `C-BASELINE-CURRENT` |
| D11-G9 | `GRC9-EXPANSION-SOURCE-ADMISSION`, `GRC9-EXPANSION-EXACT-BOUNDARY-MAP`, `GRC9-EXPANSION-CHIRAL-SAME-PORT-SPINE`, `GRC9-EXPANSION-GROWTH-PHASE`, `GRC9-EXPANSION-RECURSIVE-SAME-PORT-TREE`, `GRC9-EXPANSION-AXIS-BALANCE`, `GRC9-EXPANSION-BOND-SEED`, `GRC9-EXPANSION-RESOURCE-MAP`, `GRC9-EXPANSION-TARGET-READMISSION`, `GRC9-LEGACY-EXPANSION-DEFICIENCY` |

### G.3 Append-only equation and lifecycle contracts

The eleven Candidate C contracts are:

| Contract ID | Governed surface |
|---|---|
| `D11-C-EC-C-TR-REFERENCE-FIELD` | exact positive stable-edge reference map |
| `D11-C-EC-C-M4-FACTORIZATION` | separately typed Hodge and mobility constructors |
| `D11-C-EC-C-HM-STIFFNESS` | unnormalized retained-Hodge stiffness |
| `D11-C-EC-C-DIRECT-POTENTIAL-DECOMPOSITION` | generated and retained direct-potential terms |
| `D11-C-EC-C-J0-CURRENT` | exact direct baseline current |
| `D11-C-EC-C-J0-REFERENCE-REDUCTION` | inherited scalar-mobility reference reduction |
| `D11-C-EC-C-J0-SWITCH-SEPARATION` | distinct $`\kappa_M`$, $`\chi`$, $`\zeta`$, and $`\tau`$ controls |
| `D11-C-EC-C-J0-COVARIANCE` | vertex/edge coordinate covariance |
| `D11-C-EC-C-J0-DERIVATIVE` | complete smooth-stratum baseline derivative |
| `D11-C-EC-C-J0-REALIZATION-COVERAGE` | exact rebuild stage in all five C realizations |
| `D11-C-EC-C-J0-LIFECYCLE` | reference-map serialization, event reconstruction, and readmission |

The twenty GRC9V4 expansion contracts are:

| Contract ID | Governed surface |
|---|---|
| `D11-G9-EC-SATURATED-SOURCE-PORT-BIJECTION` | exact nine-port source admission |
| `D11-G9-EC-N-CAPACITY-FLOOR` | capacity-derived size and four-node canonical floor |
| `D11-G9-EC-BOUNDARY-RESERVE-FIRST` | old boundary endpoint reservation |
| `D11-G9-EC-EXACT-OLD-PORT-MAP` | old-edge identity and port-preserving map |
| `D11-G9-EC-MODULE-CHIRALITY` | explicit mirror choice |
| `D11-G9-EC-PRIMARY-LATIN-TRANSVERSAL` | primary same-port chiral spine |
| `D11-G9-EC-GROWTH-PHASE` | conditional canonical remainder phase |
| `D11-G9-EC-BRANCH-ROW-IDENTITY` | fixed row identity per branch |
| `D11-G9-EC-LOCAL-COLUMN-ROTOR` | chirality-ordered outward rotor |
| `D11-G9-EC-BRANCH-BFS-PARENT` | deterministic creation-order parent selection |
| `D11-G9-EC-SAME-PORT-INTERNAL-EDGE` | identical local port at both internal endpoints |
| `D11-G9-EC-RECURSIVE-NONSTALL` | finite-size recursive nonstall property |
| `D11-G9-EC-ROW-COLUMN-BALANCE` | row and column imbalance at most one |
| `D11-G9-EC-TREE-AND-CAPACITY` | connected acyclic module and $`D_{\mathrm{ext,max}}(n)=7n+2`$ |
| `D11-G9-EC-FIXED-BOND-SEED` | positive chart-neutral new-edge seed |
| `D11-G9-EC-RESOURCE-DISTRIBUTION` | one current/reset resource map |
| `D11-G9-EC-PORT-PLAN-DETERMINISM` | identity-bearing deterministic plan |
| `D11-G9-EC-DIHEDRAL-COVARIANCE` | rotation/reflection covariance of chirality and phase |
| `D11-G9-EC-LIFECYCLE-READMISSION` | whole-lifecycle target reconstruction and atomic readmission |
| `D11-G9-EC-LEGACY-DEFINED-DOMAIN` | mutation-free boundary where legacy target authority is undefined |

### G.4 Bounded witnesses, debt, and population accounting

The accepted D11-C algebra witness, [`witness_d11_c_hm_stiffness_baseline.py`](https://github.com/urosj/graph-reflexive-coherence/blob/89055aec9357b3263c60047f0bf2fa54c7255039/implementation/investigations/grc9v4-constitutive-design/scripts/witness_d11_c_hm_stiffness_baseline.py), records closure residual $`6.206335383118183\times10^{-17}`$, zero unit-charge residual, baseline dissipation $`1.952643684081568`$, retained-geometry direct-path effect $`0.4006081131911638`$, and zero orientation-covariance error. The accepted D11-G9 combinatorial witness, [`witness_d11_g9_canonical_expansion.py`](https://github.com/urosj/graph-reflexive-coherence/blob/89055aec9357b3263c60047f0bf2fa54c7255039/implementation/investigations/grc9v4-constitutive-design/scripts/witness_d11_g9_canonical_expansion.py), covers 23,256 admitted plan cases over $`D_{\mathrm{eff}}=9,\ldots,5000`$, both chiralities, and 1,000 source-edge shuffles, with its endpoint, tree, capacity, phase, rotation, and reflection checks passing.

These are design/algebra and finite combinatorial witnesses only. They do not establish runtime atomicity, implementation conformance, history transport, target readmission, stability, or endpoint behavior.

Historical D10/D11 population accounting after both supplements is (later P9
additions are not counted or promoted by this census):

```text
current claims                  = 39 D10 + 2 D11 = 41
historical claim nodes          = 29, unchanged
debt transformations            = 29 D10 + 2 resolved D11 = 31
verification obligations        = 10 inherited pending + 7 D11 pending + 1 historical preclose disposition = 18
normative objects               = 67 D10.2 + 3 D11-C + 10 D11-G9 = 80
equation/contract rows          = 152 D10.2 + 11 D11-C + 20 D11-G9 = 183
```

`D11-C-DEBT-BASELINE-TRANSPORT-AUTHORITY` and `D11-G9-DEBT-CANONICAL-PORT-ALLOCATION`
are resolved boundedly. The D11 source records retain their seventeen forward
obligations; the earlier D11 paper integration supplied the paper side of the
two paper-then-specification obligations. These historical dispositions do not
re-audit subsequent implementation or establish initializer migration evidence.

### G.5 P9 target-reference-pass initializer

The [accepted initializer design](https://github.com/urosj/graph-reflexive-coherence/blob/89055aec9357b3263c60047f0bf2fa54c7255039/implementation/investigations/grc9v4-constitutive-design/decisions/P9CandidateAInitializerReferencePassProposal.md)
and [structured authority](https://github.com/urosj/graph-reflexive-coherence/blob/89055aec9357b3263c60047f0bf2fa54c7255039/implementation/investigations/grc9v4-constitutive-design/decisions/P9CandidateAInitializerReferencePassAuthority.json)
are separately admitted P9 successors. This paper's integration follows the
accepted [proposal](https://github.com/urosj/graph-reflexive-coherence/blob/89055aec9357b3263c60047f0bf2fa54c7255039/implementation/investigations/grc9v4-constitutive-design/drafts/GRCV4-proposal.md#126-graph-generic-candidate-a-history-free-initializer),
not a new source-rule selection made during paper editing.

| Source row | Paper location | Accepted meaning and limit |
| --- | --- | --- |
| `P9-7.2a-CL-O-INIT-001` at `/claim` | §§8.11, 12.6, 16.2; App. E.8 | Optional bounded construction, not inherited core, uniqueness or executed C→A |
| `P9-EC-A-INITIALIZER-REFERENCE-PASS` at `/contracts/0` | §12.6.1–12.6.3 | One target-only pass, full final conductance law, exact numerical staging, identity and final-admission boundary |
| `P9-O-A-INITIALIZER-REFERENCE-PASS` at `/object` | §§12.6, 14.4 | Graph-generic construction object; exact GRC9V3 initialization remains separate |
| `P9-7.2a-DEBT-A-INITIALIZER-SOURCE` at `/debt` | §12.6.4 | Producer choice resolved at bounded design scope |
| `P9-7.2a-VO-A-INITIALIZER-INTEGRATION` at `/verification_obligations/0` | §12.6.2–12.6.4 | Forward document/payload binding, implementation, five-realization evidence and aggregate review; not backward evidence |

The [forensic admission](https://github.com/urosj/graph-reflexive-coherence/blob/89055aec9357b3263c60047f0bf2fa54c7255039/implementation/investigations/grc9v4-constitutive-design/tools/exploratory-side-tool/records/P972aInitializerAdmission.json)
retains source/edge witnesses and separate claim, contract, object and debt
traces. The new contract has required support for this optional design;
`D10.2-EC-PARENT-L-A-INITIALIZER-GRC` retains its historical
`indeterminate_requires_review` association. Neither the old conditional role
nor supplied-flux construction evidence is retroactively labeled as this producer.

The reference-current design resolves the producer choice. The [initializer runtime review](https://github.com/urosj/graph-reflexive-coherence/blob/89055aec9357b3263c60047f0bf2fa54c7255039/implementation/phase-9-grcv4/tranche-7/P9-7.2a-InitializerRuntimeReview.md)
records accepted specification binding, implementation, the five A target
realizations and aggregate P9-7.2a closure on the declared fixtures. The
historical source associations above retain their original dispositions. G2/G3
admission, generic events, spark formation and exact GRC9V3 compatibility each
have their own evidence and scope.

---

### G.6 Later spark-completion authority

The [all-ten applicability record](https://github.com/urosj/graph-reflexive-coherence/blob/89055aec9357b3263c60047f0bf2fa54c7255039/implementation/investigations/grc9v4-constitutive-design/decisions/SparkCompletionAllTenApplicability.md)
and [shorter-endpoint authority](https://github.com/urosj/graph-reflexive-coherence/blob/89055aec9357b3263c60047f0bf2fa54c7255039/implementation/investigations/grc9v4-constitutive-design/decisions/SparkCompletionEarlierSC3Authority.md)
bind the scientific successors used in §15 and Appendix H. The former retains
the family-specific domain, full-map and event/window claims; the latter adopts
the revised C_OS, C_CI, C_PC, C_CI_PC and A_OS endpoints through ten conditional
claims and seven exact contracts. Neither changes the historical D10/D11 census.

The [shorter-endpoint specification](https://github.com/urosj/graph-reflexive-coherence/blob/89055aec9357b3263c60047f0bf2fa54c7255039/specs/grc-9-v4-spark-completion-earlier.md)
binds those revised contracts. The other five families retain their accepted
family authorities. This full manuscript is their integrated editorial
presentation, not a replacement for accepted source hashes or a new native
completion grant. Exact data and historical references are listed in Appendix H.14.

---

[Continue to Appendix H and bibliography. Spark proofs, exact inputs, and computational evidence](appendix-h-spark-certificates.md).
