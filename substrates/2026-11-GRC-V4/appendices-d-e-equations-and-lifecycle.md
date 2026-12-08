[GRC-v4 · Contents](../2026-11-GRC-V4.md#contents)

## Appendix D. Exact Candidate and Realization Equations

The equations here retain the general substrate and original admitted
baseline account. Appendix H.4–H.6 gives the explicitly selected quartic
slices and complete ordinary maps used for the spark results.

### D.1 Purpose and equation identity

This appendix is a compact equation register for the current admitted population

```math
\{\mathrm A,\mathrm C\}
\times
\{\mathrm{CI},\mathrm{OS},\mathrm{RG2b},\mathrm{PC},\mathrm{CI+PC}\}.
```

It does not replace the causal, authority, and lifecycle explanations in Sections 5–12. In particular, an equation printed here does not by itself establish runtime reachability, persistence, endpoint effect, stability, nonabsorbability, or preference.

The common role notation is:

| Symbol | Role |
|---|---|
| $`C_k`$ | authoritative scalar resource at beat $`k`$ |
| $`W_{A,k}`$ | authoritative Candidate A retained edge mobility |
| $`Z_{4,a,k}`$ | authoritative PC/CI+PC structural carrier for candidate $`a`$ |
| $`J_{0,a}`$ | candidate/profile baseline current with the explicit read gate disabled |
| $`j_{a,\mathrm{flux}}`$ | explicit Read-Back current in physical-flux coordinates |
| $`j_a^\flat`$ | lowered structural one-form used by the $`K_4`$ source |
| $`J_{C,a}`$ | one authoritative physical current for continuity |
| $`S_a=\Delta K_{4,a}`$ | candidate-specific structural source |
| $`H_{\mathrm{profile}}`$ | admitted $`K_4\mapsto h_4`$ geometry profile |

The common current-composition interface is

```math
J_{C,a}=J_{0,a}+\zeta_a j_{a,\mathrm{flux}},
```

but its actual solve remains candidate- and realization-specific.

### D.2 Candidate A equation package

#### D.2.1 State and mobility authority

For a nonpersistent A profile,

```math
X_{A,k}=(C_k,W_{A,k}),
\qquad
W_{A,k,e}>0.
```

For persistent A profiles,

```math
X_{A,k}^{\mathrm{persistent}}
=
(C_k,W_{A,k},Z_{4,A,k}).
```

Candidate A owns transport mobility through

```math
M_{4,A}(W_A)=\eta\,\operatorname{Diag}(W_A).
```

At reference geometry, the inherited potential and baseline flow are

```math
\Phi_{A,i}^{D7}
=
\kappa_c\sum_{e\sim i}W_{A,e}
\bigl(C_i-C_{\operatorname{nbr}(e,i)}\bigr)
-
V_{\mathrm{site}}'(C_i),
```

```math
J_{0,A,e}^{D7}
=
-\eta W_{A,e}
\bigl(\Phi_{A,u}^{D7}-\Phi_{A,v}^{D7}\bigr),
```

or equivalently

```math
J_{0,A}^{D7}
=
-M_{4,A}(W_A)d_0\Phi_A^{D7}.
```

When a realization supplies nonreference geometry,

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
\bigl[\Delta_0(h)-\Delta_0(h_{\mathrm{ref}})\bigr]C,
```

```math
J_{0,A}(C,W_A,h)
=
-M_{4,A}(W_A)d_0\Phi_A(C,W_A,h).
```

The geometry term changes the potential/current consumer. It does not transfer mobility authority from $`W_A`$ to $`h_4`$.

#### D.2.2 Conductance functional, reference, and contrast

The accepted current Candidate A profile uses the curvature-disabled functional

```math
G_{W,e}(C,J)
=
\max\!\left(
W_{\mathrm{floor}},
\exp\!\left[
-\alpha\frac{C_u+C_v}{2}
-\frac{\beta}{2}\lVert D_u(C)-D_v(C)\rVert^2
-\frac{\gamma}{2}J_e^2
\right]
\right).
```

The fresh pre-read reference is

```math
\widehat W_{A,k}
=
G_W(C_k,J_{0,A,k}),
```

and the retained directional contrast is

```math
q_{A,e}
=
\frac{W_{A,e}-\widehat W_{A,e}}
{W_{A,e}+\widehat W_{A,e}}.
```

$`\widehat W_A`$ and $`q_A`$ are derived surfaces. Neither is an independently written state coordinate.

#### D.2.3 Read-Back and fixed-geometry current closure

The explicit A read is

```math
j_{A,\mathrm{flux}}
=
\chi_A\operatorname{Diag}(q_A)J_{C,A},
```

and the authoritative current obeys

```math
J_{C,A}
=
J_{0,A}+\zeta_Aj_{A,\mathrm{flux}}.
```

On the regular fixed-geometry algebraic profile, edgewise,

```math
J_{C,A,e}
=
\frac{J_{0,A,e}}
{1-\zeta_A\chi_Aq_{A,e}}.
```

The matched binary-gate difference is

```math
J_{C,A}(\chi_A=1)-J_{C,A}(\chi_A=0)
=
\frac{\zeta_Aq_AJ_{0,A}}
{1-\zeta_Aq_A},
```

understood elementwise on the admitted fixed-geometry domain. This is constitutive sensitivity, not a completed physical nonabsorbability or endpoint claim.

#### D.2.4 Structural source

The physical read current is lowered by

```math
j_A^\flat=G_J(h)j_{A,\mathrm{flux}},
```

and the structural source is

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

$`S_A`$ is $`K_4`$-valued. It is not a second physical current, a committed carrier, $`H_{1,\mathrm{form}}`$, $`h_4`$, or $`M_4`$.

#### D.2.5 Continuity target and retained writer

After the one authoritative current has been accepted,

```math
C_{k+1}
=
C_k-\Delta t_kBJ_{C,A,k}
+B_{\mathrm{ext},k}+S_{\mathrm{ext},k}.
```

After resource and charge admission, every final-$`C`$ differential input is rebuilt and

```math
W_{\mathrm{drv},A,k}
=
G_W(C_{k+1},J_{C,A,k}).
```

With

```math
a_{A,k}=\exp\!\left(-\frac{\Delta t_k}{\tau_A}\right),
\qquad 0<a_{A,k}<1,
```

the accepted single writer is

```math
\log W_{A,k+1}
=
a_{A,k}\log W_{A,k}
+
(1-a_{A,k})\log W_{\mathrm{drv},A,k},
```

or equivalently

```math
W_{A,k+1}
=
W_{A,k}^{a_{A,k}}
W_{\mathrm{drv},A,k}^{1-a_{A,k}}.
```

The new $`W_{A,k+1}`$ never re-enters the beat-$`k`$ current solve.

### D.3 Candidate C equation package

#### D.3.1 State authority and selector

For a nonpersistent C profile,

```math
X_{C,k}=C_k.
```

Persistent C profiles add only their realization carrier:

```math
X_{C,k}^{\mathrm{persistent}}=(C_k,Z_{4,C,k}).
```

At the accepted current pre-read or trial geometry, bind

```math
H_{1,\mathrm{form,pre}}:=H_{1,\mathrm{form}}(h),
```

```math
H_{0,\mathrm{pre}}:=H_0(h),
\qquad
B_{\mathrm{pre}}:=B,
```

then form

```math
L_{0,\mathrm{sym,pre}}
=
H_{0,\mathrm{pre}}^{-1/2}
B_{\mathrm{pre}}
H_{1,\mathrm{form,pre}}
B_{\mathrm{pre}}^\top
H_{0,\mathrm{pre}}^{-1/2}.
```

The basis-independent selector is

```math
Q_M
=
\mathbf 1_{[0,\Lambda_C]}
\!\left(L_{0,\mathrm{sym,pre}}\right),
```

with physical-coordinate projector

```math
P_M^\Delta
=
H_{0,\mathrm{pre}}^{-1/2}
Q_M
H_{0,\mathrm{pre}}^{1/2},
```

and selected content

```math
T_{C,k}=P_M^\Delta C_k.
```

On a fixed-rank smooth chart,

```math
\lambda_m<\Lambda_C<\lambda_{m+1}.
```

When geometry is active, the full dependence is written $`P_M(h)`$ and $`T_C(h)=P_M(h)C_k`$.

#### D.3.2 Selected-content Hodge modulation

The normalized selected content is

```math
\rho_{C,v}
=
\tanh\!\left(\frac{T_{C,v}}{C_{\mathrm{ref}}}\right),
```

with edge content

```math
r_{C,e}
=
\frac{\rho_{C,u}+\rho_{C,v}}{2}.
```

Define

```math
\mathsf D_C
=
\operatorname{Diag}\!\left(
\exp\!\left[\frac{\kappa_{M,C}}{2}r_C\right]
\right).
```

The accepted Hodge package is

```math
H_{0,M}=H_{0,\mathrm{pre}},
```

```math
H_{1,\mathrm{form},M}
=
\mathsf D_CH_{1,\mathrm{form,pre}}\mathsf D_C.
```

The pre/reference-form-to-selected/retained-form identification is

```math
I_{4M}
=
H_{1,\mathrm{form},M}
H_{1,\mathrm{form,pre}}^{-1},
```

```math
I_{4M}^{-1}
=
H_{1,\mathrm{form,pre}}
H_{1,\mathrm{form},M}^{-1}.
```

The one-form Hodge Laplacian is

```math
\Delta_{1,M}
=
B^\top H_{0,M}^{-1}B H_{1,\mathrm{form},M}.
```

#### D.3.3 Direct baseline transport

The complete Candidate C profile binds

```math
W_{C,\mathrm{tr}}:E_{\mathrm{stable}}\to\mathbb R_{>0},
```

with separate constructors

```math
H_{1,\mathrm{form,ref}}=\operatorname{Diag}(W_{C,\mathrm{tr}}),
\qquad
M_{4,C}=\eta_C\operatorname{Diag}(W_{C,\mathrm{tr}}),
\qquad \eta_C>0.
```

Within the same-profile law,

```math
D_{T_C}M_{4,C}=D_hM_{4,C}=0.
```

The retained stiffness, potential, and baseline current are

```math
\mathcal L_{0,M}=BH_{1,\mathrm{form},M}d_0,
```

```math
\boxed{
\Phi_{0,C}
=\kappa_{\Phi,C}BH_{1,\mathrm{form},M}d_0C
-V'_{C,U}(C),
}
```

```math
\boxed{
J_{0,C}=-M_{4,C}d_0\Phi_{0,C}.
}
```

At $`\kappa_{M,C}=0`$ and $`h=h_{\mathrm{ref}}`$,

```math
H_{1,\mathrm{form},M}=\operatorname{Diag}(W_{C,\mathrm{tr}}),
```

```math
\Phi_{0,C,i}
=
\kappa_{\Phi,C}
\sum_jW_{C,\mathrm{tr},ij}(C_i-C_j)
-V'_{C,U,i}(C_i),
```

```math
J_{0,C,e}
=
-\eta_CW_{C,\mathrm{tr},e}(B^\top\Phi_{0,C})_e.
```

This exact inherited scalar-mobility reduction preserves $`M_{4,C}`$, $`H_{1,\mathrm{form},M}`$, and $`G_J`$ as separate typed objects.

$`J_{0,C}`$ is prepared before the fixed-geometry current solve and satisfies $`D_JJ_{0,C}=0`$ inside that solve. The profile uses units $`[J]=[C]/[t]`$, $`[\kappa_{\Phi,C}]=[\Phi]/([H_1]\,[C])`$, $`[M_{4,C}]=[J]/[\Phi]`$, and $`[\eta_C]=[J]/([\Phi]\,[H_1])`$. The potential is defined modulo one constant per connected component because only $`d_0\Phi_{0,C}`$ enters current.

The exact switch separation is:

```text
kappa_M,C = 0 -> remove retained-Hodge conditioning from the direct baseline
chi_C = 0     -> remove explicit causal Read-Back only
zeta_C = 0    -> J_C,C = J_0,C
tau_C = 0     -> remove resolvent filtering only
```

The D11-C profile is `C-HM-STIFFNESS-BASELINE-v1`, with objects `C-BASELINE-TRANSPORT-REFERENCE`, `C-BASELINE-POTENTIAL`, and `C-BASELINE-CURRENT`. It is not evaluated, substituted, or used as an approximation on the disabled GRC9V3 branch; that branch remains owned by exact legacy dispatch wherever unchanged legacy authority defines a unique target.

#### D.3.4 Ungated resolvent and corrected physical-current identification

The intrinsic response is ungated:

```math
\widehat R_{C,M}
=
(I+\tau_C\Delta_{1,M})^{-1}.
```

The full physical-flux to retained-one-form identification is

```math
\boxed{Q_C=I_{4M}G_J}.
```

The ungated physical-flux response is

```math
\widehat R_{C,\mathrm{flux}}
=
Q_C^{-1}\widehat R_{C,M}Q_C.
```

Equivalently, the intrinsic one-form response to physical current $`J`$ is

```math
r_C^\flat(J,h)
=
I_{4M}^{-1}
\widehat R_{C,M}
I_{4M}
G_J(h)J.
```

The causal gate is applied exactly once:

```math
j_C^\flat(J,h)=\chi_Cr_C^\flat(J,h),
```

```math
j_{C,\mathrm{flux}}(J,h)
=
G_J(h)^{-1}j_C^\flat(J,h).
```

#### D.3.5 Fixed-geometry current closure and regularity

The physical current satisfies

```math
J_{C,C}
=
J_{0,C}
+
\zeta_Cj_{C,\mathrm{flux}}(J_{C,C},h),
```

or

```math
J_{C,C}
=
J_{0,C}
+
\zeta_C\chi_C
\widehat R_{C,\mathrm{flux}}J_{C,C}.
```

Thus

```math
L_{C,\mathrm{flux}}
=
I-\zeta_C\chi_C\widehat R_{C,\mathrm{flux}},
```

```math
J_{C,C}=L_{C,\mathrm{flux}}^{-1}J_{0,C}
```

on the exact regular domain.

If $`\nu_i\ge0`$ are the retained-coordinate eigenvalues of $`\Delta_{1,M}`$, then

```math
r_i=\frac{1}{1+\tau_C\nu_i},
```

and regularity requires

```math
1-\zeta_C\chi_Cr_i\ne0
\qquad\text{for every admitted mode }i.
```

The physical block is similar to the retained-coordinate block:

```math
L_{C,\mathrm{flux}}
=
Q_C^{-1}
\bigl(I-\zeta_C\chi_C\widehat R_{C,M}\bigr)
Q_C.
```

Exact invertibility transfers by similarity. Euclidean singular-value margins do not transfer unchanged.

#### D.3.6 Structural source and resource-mediated write-back

The structural source is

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

After continuity writes $`C_{k+1}`$, Candidate C rederives

```math
T_{C,k+1}=P_{M,k+1}^\Delta C_{k+1}.
```

The selected-content change decomposes as

```math
T_{C,k+1}-T_{C,k}
=
P_{M,k}^\Delta(C_{k+1}-C_k)
+
(P_{M,k+1}^\Delta-P_{M,k}^\Delta)C_{k+1}.
```

On a fixed-selector stratum,

```math
T_{C,k+1}-T_{C,k}
=
P_M^\Delta(C_{k+1}-C_k).
```

No independent $`T_C`$ or Hodge writer exists.

### D.4 Coupled Implicit realization

#### D.4.1 Common root surface

For candidate $`a\in\{A,C\}`$, CI solves

```math
F_a(Y_a;X_{a,k},U_k)=0,
\qquad
Y_a=(J_a,h_a).
```

The variables $`(J_a,h_a)`$ are same-beat algebraic unknowns, not persistent state.

#### D.4.2 Candidate A CI root

Within every residual evaluation,

```math
\widehat W_A(h)
=
G_W\!\left(C_k,J_{0,A}(C_k,W_{A,k},h)\right),
```

```math
q_A(h)
=
\frac{W_{A,k}-\widehat W_A(h)}
{W_{A,k}+\widehat W_A(h)},
```

```math
j_{A,\mathrm{flux}}(J,h)
=
\chi_A\operatorname{Diag}(q_A(h))J,
```

```math
j_A^\flat(J,h)=G_J(h)j_{A,\mathrm{flux}}(J,h),
```

```math
S_A(J,h)
=
\zeta_A\iota_A\!\left(\mathcal A_\star(j_A^\flat(J,h))\right).
```

The joint residual is

```math
F_{J,A}
=
J-J_{0,A}(C_k,W_{A,k},h)
-\zeta_Aj_{A,\mathrm{flux}}(J,h)=0,
```

```math
F_{h,A}
=
h-H_{\mathrm{profile}}\!\left(
K_{4,\mathrm{base}}+S_A(J,h),
 h_{4,\mathrm{ref}},U_k
\right)=0.
```

The admitted result is the unique regular local root on the preregistered bounded branch connected to the $`\kappa_H=0`$ reference profile.

#### D.4.3 Candidate C CI root

For each trial $`h`$ reconstruct

```text
h -> P_M(h) -> T_C(h) -> H_M(T_C,h)
H_M(T_C,h) -> Phi_0,C(C_k,T_C,h,U_k)
             -> J_0,C(C_k,T_C,h,U_k)
H_M(T_C,h) and h -> I_4M(T_C,h) -> Delta_1,M(T_C,h)
                    -> Rhat_C,M(T_C,h)
h -> G_J(h)
J_0,C, I_4M, Rhat_C,M, and G_J
  -> the fixed-h Candidate C current contribution inside the joint root.
```

Then

```math
r_C^\flat(J,h)
=
I_{4M}(T_C,h)^{-1}
\widehat R_{C,M}(T_C,h)
I_{4M}(T_C,h)
G_J(h)J,
```

```math
j_C^\flat(J,h)=\chi_Cr_C^\flat(J,h),
```

```math
j_{C,\mathrm{flux}}(J,h)=G_J(h)^{-1}j_C^\flat(J,h),
```

```math
S_C(J,h)
=
\zeta_C\iota_C\!\left(\mathcal A_\star(j_C^\flat(J,h))\right).
```

The joint residual is

```math
F_{J,C}
=
J-J_{0,C}(C_k,T_C(h),h,U_k)
-\zeta_Cj_{C,\mathrm{flux}}(J,h)=0,
```

```math
F_{h,C}
=
h-H_{\mathrm{profile}}\!\left(
K_{4,\mathrm{base}}+S_C(J,h),
 h_{4,\mathrm{ref}},U_k
\right)=0.
```

Exactly one self-consistent regular root on the admitted fixed-rank selector stratum is required. Zero, multiple, singular, disconnected, or nonfinite roots fail closed.

### D.5 Operator Split realization

#### D.5.1 Frozen stage order

OS executes exactly

```text
X_k -> J^(0) -> j_flat^(0) -> Delta K4^(0)
    -> h^(1) -> J^(1) -> X_(k+1).
```

There is one predictor, one geometry update, one full fixed-geometry corrector, and no silent second iteration.

#### D.5.2 Candidate A OS equations

At reference geometry, solve the fixed-geometry A current for $`J_A^{(0)}`$. Then

```math
j_A^{\flat,(0)}
=
G_J(h_{\mathrm{ref}})
\chi_A\operatorname{Diag}(q_A^{(0)})J_A^{(0)},
```

```math
S_A^{(0)}
=
\zeta_A\iota_A\!\left(\mathcal A_\star(j_A^{\flat,(0)})\right),
```

```math
h_A^{(1)}
=
H_{\mathrm{profile}}\!\left(K_{4,\mathrm{base}}+S_A^{(0)}\right).
```

At fixed $`h_A^{(1)}`$ recompute the corrected potential, baseline current, $`\widehat W_A`$, $`q_A`$, and full A current. Only $`J_A^{(1)}`$ enters continuity.

#### D.5.3 Candidate C OS equations

At reference geometry, solve

```math
J_C^{(0)}
=
J_{0,C}(C_k,T_C(h_{\mathrm{ref}}),h_{\mathrm{ref}},U_k)
+
\zeta_Cj_{C,\mathrm{flux}}(J_C^{(0)},h_{\mathrm{ref}}).
```

Then

```math
j_C^{\flat,(0)}
=
\chi_C I_{4M}^{-1}
\widehat R_{C,M}
I_{4M}G_JJ_C^{(0)},
```

```math
S_C^{(0)}
=
\zeta_C\iota_C\!\left(\mathcal A_\star(j_C^{\flat,(0)})\right),
```

```math
h_C^{(1)}
=
H_{\mathrm{profile}}\!\left(K_{4,\mathrm{base}}+S_C^{(0)}\right).
```

At fixed $`h_C^{(1)}`$ rebuild the selector, sector, Hodge package, $`\Phi_{0,C}`$, $`J_{0,C}`$, $`I_{4M}`$, $`\widehat R_{C,M}`$, and $`G_J`$, then solve

```math
J_C^{(1)}
=
J_{0,C}(C_k,T_C(h_C^{(1)}),h_C^{(1)},U_k)
+
\zeta_Cj_{C,\mathrm{flux}}(J_C^{(1)},h_C^{(1)}).
```

Only $`J_C^{(1)}`$ enters continuity.

#### D.5.4 Split-consistency residual

Define

```math
\widehat h_a^{(1)}
=
H_{\mathrm{profile}}\!\left(
K_{4,\mathrm{base}}+S_a(J_a^{(1)},h_a^{(1)})
\right),
```

```math
r_{h,a}^{OS}=h_a^{(1)}-\widehat h_a^{(1)}.
```

For the accepted coupled residual,

```math
F_a^{CI}(J_a^{(1)},h_a^{(1)})
=
(0,r_{h,a}^{OS}).
```

The current equation is closed at the corrected geometry; the geometry fixed point is deliberately not reclosed.

### D.6 Reconstructed Geometry realization

RG2b uses a deterministic invariant section rather than persistent geometry state. Define

```math
\Psi_{a,\Gamma}(X)
=
\Phi_{a,\mathrm{lag}}(X,\Gamma(X)),
```

```math
G_{a,\kappa}(X,h)
=
H_{\mathrm{profile}}\!\left(
K_{4,\mathrm{base}}
+S_a(C_a(h;X,U),h)
\right).
```

The invariant-section equation is

```math
\Gamma_a(\Psi_{a,\Gamma_a}(X))
=
G_{a,\kappa}(X,\Gamma_a(X)),
```

or equivalently

```math
\Gamma_a=\mathcal T_a\Gamma_a.
```

At neutral structural coupling,

```math
G_{a,0}(X,h)=h_{\mathrm{ref}},
\qquad
\Gamma_{a,0}(X)=h_{\mathrm{ref}}.
```

The admitted fixed-domain construction uses

```math
K_-\Subset K\Subset U,
```

with a $`C^0`$ graph-transform contraction factor

```math
q_0<1,
```

and containment

```math
\Psi_{a,\Gamma}(K_-)\subseteq K.
```

The accepted result is a unique bounded Lipschitz section relative to the frozen family-local completion. No classical $`C^1`$ derivative or RG spectrum is inferred.

For C-RG2b, the exact selector, Hodge, $`\Phi_{0,C}`$, and $`J_{0,C}`$ chain is rebuilt inside the fixed-$`h`$ current evaluator after the target section has been admitted.

### D.7 Persistent Carrier realization

For $`a\in\{A,C\}`$,

```math
Z_{4,a,k}\in\mathcal B_{R,a}\subset\mathcal K_{4,a},
```

```math
K_{4,a,k}=K_{4,\mathrm{base}}+Z_{4,a,k},
```

```math
h_{a,k}=H_{\mathrm{profile}}(K_{4,a,k}),
```

```math
S_{a,k}=\Delta K_{4,a}(J_{C,a,k},h_{a,k}).
```

For C-PC, $`h_{C,k}`$ is derived from old committed $`Z_{4,C,k}`$ and the exact selector/Hodge/$`\Phi_{0,C}`$/$`J_{0,C}`$ chain is rebuilt before the current solve and continuity.

With

```math
a_{\mathrm{PC},a,k}
=
\exp\!\left(-\frac{\Delta t_k}{\tau_{\mathrm{PC},a}}\right),
\qquad
\tau_{\mathrm{PC},a}>0,
```

the exact scalar-ZOH writer is

```math
Z_{4,a,k+1}
=
a_{\mathrm{PC},a,k}Z_{4,a,k}
+
(1-a_{\mathrm{PC},a,k})S_{a,k}.
```

It is the exact held-source step of

```math
\tau_{\mathrm{PC},a}\frac{dZ_{4,a}}{dt}
=-Z_{4,a}+S_a.
```

The declared carrier ball and source envelope are

```math
\mathcal B_{R,a}
=
\{Z:\lVert Z\rVert_K\le R_a\},
```

```math
m_a(R_a)
=
\sup_{X\in K_{X,a},\,Z\in\mathcal B_{R,a}}
\lVert S_a(X,Z)\rVert_K,
```

with admission conditions

```math
m_a(R_a)\le R_a,
```

```math
H_{\mathrm{profile}}(K_{4,\mathrm{base}}+\mathcal B_{R,a})
\subseteq\mathcal H_{\mathrm{adm}}.
```

From neutral state,

```math
Z_{4,a,k}=0,\quad S_{a,k}\ne0
\Longrightarrow
Z_{4,a,k+1}=(1-a_{\mathrm{PC},a,k})S_{a,k}\ne0.
```

With zero source,

```math
Z_{4,a,k+1}=a_{\mathrm{PC},a,k}Z_{4,a,k},
```

and for variable positive durations,

```math
Z_{4,a,n}
=
\exp\!\left(
-\sum_{k<n}\frac{\Delta t_k}{\tau_{\mathrm{PC},a}}
\right)Z_{4,a,0}.
```

These equations establish the accepted carrier formation, finite-time persistence, and asymptotic release laws. They do not establish a nonzero downstream endpoint hysteresis.

### D.8 Coupled Implicit plus Persistent Carrier realization

CI+PC uses old committed history inside the joint root and writes the same root source prospectively. For candidate $`a`$,

```math
K_{\mathrm{eff},a}
=
K_{4,\mathrm{base}}
+Z_{4,a,k}
+\rho_{\mathrm{inst},a}S_a(J_a,h_a).
```

The geometry residual is

```math
F_{h,a}
=
h_a-H_{\mathrm{profile}}(K_{\mathrm{eff},a},h_{4,\mathrm{ref}},U_k)=0,
```

paired with the accepted candidate-specific CI current residual.

For A,

```math
F_{h,A}
=
h_A-H_{\mathrm{profile}}\!\left(
K_{4,\mathrm{base}}+Z_{4,A,k}
+\rho_{\mathrm{inst},A}S_A(J_A,h_A),
 h_{4,\mathrm{ref}},U_k
\right)=0.
```

For C,

```math
F_{h,C}
=
h_C-H_{\mathrm{profile}}\!\left(
K_{4,\mathrm{base}}+Z_{4,C,k}
+\rho_{\mathrm{inst},C}S_C(J_C,h_C),
 h_{4,\mathrm{ref}},U_k
\right)=0.
```

Every C-CI+PC residual evaluation rebuilds `C-HM-STIFFNESS-BASELINE-v1` at the trial geometry; no selector, Hodge, potential, or baseline-current cache has authority across evaluations.

After a valid root $`(J_a^\star,h_a^\star)`$,

```math
Z_{4,a,k+1}
=
a_{\mathrm{PC},a,k}Z_{4,a,k}
+
(1-a_{\mathrm{PC},a,k})S_a(J_a^\star,h_a^\star).
```

The same source $`S_a(J_a^\star,h_a^\star)`$ appears in the immediate geometry path and the history writer. A second post-continuity source would define another profile.

For constant source $`S`$,

```math
K_{\mathrm{eff}}
\longrightarrow
K_{4,\mathrm{base}}+(1+\rho_{\mathrm{inst}})S.
```

The accepted primary value $`\rho_{\mathrm{inst}}=1`$ gives

```math
K_{\mathrm{eff}}
\longrightarrow
K_{4,\mathrm{base}}+2S.
```

This gain-two limit is an explicit profile property, not an error or amplitude equivalence with CI or PC.

### D.9 Exact realization ablations

| Enabled profile | Controlled change | Exact accepted reduction |
|---|---|---|
| CI+PC | $`\rho_{\mathrm{inst}}=0`$ with PC retained | PC |
| CI+PC | $`Z_{4,a,k}=0`$, PC disabled, $`\rho_{\mathrm{inst}}=1`$ | CI |
| CI+PC | $`\rho_{\mathrm{inst}}=0`$, PC disabled, $`Z_{4,a,k}=0`$ | fixed-reference transition |
| Candidate A | $`\chi_A=0`$ | explicit A read off; direct $`W_A`$ mobility remains |
| Candidate C | $`\kappa_{M,C}=0`$ | retained-Hodge conditioning removed from the direct baseline; supplied generated geometry remains |
| Candidate C | $`\chi_C=0`$ | explicit C read off; retained-Hodge direct baseline remains active |
| Candidate C | $`\tau_C=0`$ | explicit resolvent filtering removed; direct baseline remains active |
| Candidate A or C | $`\zeta_a=0`$ | read has no causal current/structural consumer |
| PC | $`S_{a,k}=0`$ | native exponential carrier release |
| OS | add a second geometry correction | **not** a reduction; defines a new realization/profile |

### D.10 Appendix D claim ceiling

Appendix D establishes a lookup-complete equation surface for the accepted current A/C-by-realization population. It does not add:

- a universal candidate equation;
- a common root theorem across all realizations;
- a persistent geometry state for nonpersistent profiles;
- a Candidate C hidden-sector writer;
- a $`C^1`$ RG2b section;
- global CI or CI+PC roots;
- an iterative OS convergence theorem;
- endpoint hysteresis, stability, nonabsorbability, or ranking;
- a future-exhaustive profile roster.

---

## Appendix E. Complete-Step, Lifecycle, Migration, and Event Contracts

### E.1 Purpose and lifecycle authority

This appendix collects the accepted transaction and lifecycle contracts. It does not turn serializer fields, receipts, roots, caches, or analysis objects into runtime causal state.

The lifecycle tuple is

```math
\mathfrak X
=
(X_{\mathrm{current}},X_{\mathrm{reset}},Q_{\mathrm{target}}),
```

interpreted together with graph, orientation, boundary, context-contract, complete-profile, capability, parameter, and receipt identity.

A normal beat has the invariant outer form

```text
one admitted prestate and complete profile
  -> profile-local provisional realization
  -> one authoritative current
  -> one resource write
  -> resource and charge validation
  -> declared candidate/history writers
  -> complete postcondition validation
  -> one atomic commit, or no commit.
```

### E.2 Authoritative lifecycle coordinates by profile class

| Profile class | Current/reset dynamic coordinates | Derived but nonauthoritative surfaces |
|---|---|---|
| A-CI, A-OS, A-RG2b | $`C`$, $`W_A`$ | potential, $`J_0`$, $`\widehat W_A`$, $`q_A`$, $`J_C`$, $`K_4`$, $`h_4`$, solver work |
| C-CI, C-OS, C-RG2b | $`C`$ | selector, $`T_C`$, Hodge package, $`\Phi_{0,C}`$, $`J_{0,C}`$, $`I_{4M}`$, resolvent, $`J_C`$, $`K_4`$, $`h_4`$, solver work |
| A-PC, A-CI+PC | $`C`$, $`W_A`$, $`Z_{4,A}`$ | current/geometry and all transient root or fixed-$`h`$ surfaces |
| C-PC, C-CI+PC | $`C`$, $`Z_{4,C}`$ | Candidate C derived chain plus current/geometry and transient root surfaces |

The scientific snapshot additionally binds the graph and stable identities, complete profile, context contract, $`Q_{\mathrm{target}}`$, current and reset states, profile-local semantic configuration, and ordered lifecycle receipts. Every Candidate C snapshot binds the exact stable-edge-ID to $`W_{C,\mathrm{tr}}`$ map and `C-HM-STIFFNESS-BASELINE-v1` digest as profile/reference context, not dynamic candidate state.

### E.3 Complete ordinary-step transaction

| Stage | Required input | Provisional output | Required gate | Failure effect |
|---|---|---|---|---|
| 1. Pre-admission | complete profile, graph, context, authoritative current/reset state, $`Q_{\mathrm{target}}`$, time, solver/domain identity | admitted prestate identity | type, domain, charge, capability, semantic identity | no mutation |
| 2. Pre-read reconstruction | authoritative prestate and current context | fresh differential, selector, Hodge, baseline, carrier-derived, or section surfaces | deterministic reconstruction under active profile | no mutation |
| 3. Profile-local realization | accepted candidate and realization equations | provisional current, geometry, source, solver receipt | exact profile stage order and domain | no mutation |
| 4. Solver disposition | provisional root/corrector/reconstruction | one classified disposition | only `valid_root` may continue | no mutation |
| 5. Current authority | valid profile-local result | one $`J_{C,p,k}`$ | finite, typed, branch/stratum-consistent | no mutation |
| 6. Continuity | $`C_k`$, $`J_{C,p,k}`$, typed ordinary external terms | $`C_{k+1}^{\mathrm{cont}}`$ | continuity executes once | no mutation until final commit |
| 7. Resource/charge gate | provisional $`C_{k+1}^{\mathrm{cont}}`$ | admitted $`C_{k+1}`$ | finite, nonnegative, $`Q_\varpi(C_{k+1})=Q_{\mathrm{target},k+1}`$; current projection is identity/no-op | discard provisional beat |
| 8. Post-$`C`$ refresh | admitted $`C_{k+1}`$ and solved current | fresh final-$`C`$ surfaces | no stale pre-continuity cache | discard provisional beat |
| 9. Candidate writer | A: $`W_{\mathrm{drv},A}`$; C: rederivation only | provisional $`W_{A,k+1}`$ or C-derived surfaces | candidate-specific positivity/domain/readmission | discard provisional beat |
| 10. History writer | old $`Z_{4,a,k}`$ and accepted same-beat source | provisional $`Z_{4,a,k+1}`$ where enabled | one writer, no same-beat read of new history | discard provisional beat |
| 11. Final postconditions | complete provisional target state | admitted target state and receipts | state, geometry, current, carrier, serializer, lifecycle, capability | discard provisional beat |
| 12. Atomic commit | fully admitted target | new authoritative state | all coordinates commit together | otherwise original prestate remains authoritative |

For positive duration, the profile’s regular domain applies. For zero duration, the ordinary transition is identity only on an already admitted state with no impulse and no temporal writer advancement. Negative duration fails closed. An instantaneous exchange is a typed event, not an ordinary zero-duration beat.

### E.4 Solver dispositions

| Disposition | Meaning | May continue? | Authority boundary |
|---|---|---|---|
| `valid_root` | finite, residual-checked, admitted, deterministic, branch/stratum-consistent result | yes | still provisional until resource, writer, and final postcondition gates pass |
| `domain_failure` | state, geometry, carrier, selector, floor, or profile domain violated | no | no fallback current |
| `singular` | required current/root block singular | no | singular continuation requires a distinct accepted profile |
| `conditioning_failure` | required conditioning margin or solver certificate fails | no | numerical return alone has no authority |
| `nonfinite` | nonfinite root, current, geometry, writer, or state | no | no partial commit |
| `no_admitted_root` | no root satisfies the accepted branch/stratum contract | no | no cached-root fallback |
| `multiple_admitted_roots` | more than one admissible root remains without a deterministic accepted selector | no | prior root, iteration order, and hidden RNG cannot choose |

### E.5 Snapshot, restoration, reset, and replay matrix

| Operation | Authoritative input | Lawful result | Explicitly forbidden overread |
|---|---|---|---|
| Snapshot | complete lifecycle identity | serialized scientific state and semantic configuration sufficient for deterministic reconstruction | serializing all caches as if they were causal state |
| Restoration | accepted snapshot | reconstructed, re-admitted state exposed only after all checks pass | silent charge rebasing or hidden history creation |
| Reset | current transformed reset baseline | return to $`X_{\mathrm{reset}}`$ under the current graph/profile/lifecycle identity | return to obsolete pre-event bytes or archived history |
| `set_state()` | active profile plus proposed authoritative current coordinates | update current state only, then reconstruct and re-admit | silently rebasing reset, charge target, graph, profile, or history |
| Duplication | one admitted lifecycle state | deep-independent copy of every authoritative mutable coordinate and receipt | shared mutable candidate/carrier/cache authority |
| Replay | same scientific identity and same subsequent inputs/events | equivalent disposition and next scientific state | treating byte equality as sufficient when profile/context/history semantics differ |

### E.6 Representation, context, and regime-change matrix

| Change class | Scientific treatment | State policy | Analysis consequence |
|---|---|---|---|
| Graph relabeling or edge-coordinate reorientation | covariant representation change | transform every typed object under declared permutations/congruences | not a new physical history or topology event |
| Same-contract context value change | ordinary declared input plus refresh/readmission | retain authoritative state unless profile says otherwise | may require new derived surfaces or RG2b section reconstruction |
| Context schema, units, representation, or semantics change | profile/context migration | typed source-target map and receipt | old and new analysis objects are not identified automatically |
| Boundary-contract change | lifecycle migration or topology event | transform current/reset/target and re-admit | operator domain changes; classical branch continuation may stop |
| Floor/selector/active-set change within normative runtime rules | admitted nonsmooth regime change or fail-closed boundary | follow profile’s declared one-sided/tangent/event semantics | classical derivative need not exist |
| Topology or graph-space dimension change | typed topology event | whole-lifecycle continuation | requires explicit interspace map for any mode continuation claim |

### E.7 Ordered profile migration

A profile migration is

```math
\mathcal M_{p\to q}:X_p\longrightarrow X_q,
```

extended to current and reset state by

```math
\widetilde{\mathcal M}_{p\to q}
(X_{\mathrm{current}},X_{\mathrm{reset}})
=
(\mathcal M_{p\to q}(X_{\mathrm{current}}),
 \mathcal M_{p\to q}(X_{\mathrm{reset}})).
```

Every receipt binds the ordered pair $`(p_{\mathrm{source}},p_{\mathrm{target}})`$.

| Migration class | Authoritative map | Required target work and receipt |
|---|---|---|
| Same candidate, nonhistory $`\to`$ nonhistory | preserve candidate-authoritative state; change realization identity | rebuild target derived surfaces; target readmission; archive source completion identity where relevant |
| Same candidate, nonhistory $`\to`$ history | preserve candidate state; initialize current/reset $`Z_{4,a}=0`$ | admit target carrier/geometry/root or fixed-$`h`$ contract; record that no prior history was reconstructed |
| Same candidate, history $`\to`$ nonhistory | preserve candidate state; archive/drop current/reset $`Z_{4,a}`$ | target readmission; receipt persistent-history removal; do not call it native release |
| PC $`\to`$ CI+PC | preserve candidate state and $`Z_{4,a}`$ only under exact shared carrier, $`K_4`$, geometry-profile, writer, $`\tau_{\mathrm{PC}}`$, norm, and domain identity | add immediate timing; admit composite root domain; receipt timing change |
| CI+PC $`\to`$ PC | preserve candidate state and $`Z_{4,a}`$; remove immediate path | admit fixed-$`h`$ PC profile; receipt same-beat timing removal |
| A $`\to`$ C | preserve $`C`$; archive/drop $`W_A`$ and A-specific $`Z_{4,A}`$; initialize target $`Z_{4,C}=0`$ if needed | explicit directional loss; rebuild selector/Hodge/current and optional carrier |
| C $`\to`$ A | preserve $`C`$; initialize $`W_A`$ with $`I_A^{\mathrm{GRC}}`$; initialize target $`Z_{4,A}=0`$ if needed | positive-$`W_A`$, current, geometry, carrier readmission; receipt that no A history was fabricated |

Any change to $`H_{\mathrm{profile}}`$, $`K_{4,\mathrm{base}}`$, $`\tau_{\mathrm{PC}}`$, $`\rho_{\mathrm{inst}}`$, carrier norm/domain, writer identity, RG completion, selector policy, $`W_A`$ policy, solver/root selector, context-contract semantics, or $`Q_{\mathrm{target}}`$ rule is an identity-bearing migration rather than an in-place edit.

### E.8 Graph-generic Candidate A history-free initializer

The inherited role $`I_A^{\mathrm{GRC}}`$ did not select its reference-current
producer. The separate optional P9 contract in
[§12.6](11-12-step-and-lifecycle.md#126-graph-generic-candidate-a-history-free-initializer) now selects
`grcv4-a-target-reference-pass-v1`:

```text
target C and fixed target recipes, independently for current/reset
  -> fresh D(C)
  -> auxiliary W_base = G_W(C, 0)
  -> reference potential and baseline J_ref, with no full auxiliary current solve
  -> unchanged full G_W(C, J_ref), using original unfloored exponent channels
  -> provisional W_A_init
  -> complete final target readmission and atomic lifecycle publication
```

The auxiliary W is not retained authority and need not pass a full-current or
realization-state chart. Exactly one pass is used, without implicit neutrality,
copied source history, fallback flux or output-dependent target-chart repair.
Keep the numerical and acyclic policy/profile/invocation identities of §12.6.2.
Identical target operands give identical numerical outputs despite different
current/reset record roles; archived initialized endpoints are checked without
constraining subsequently evolved W to the initializer.

Record history-free A construction separately from source C carrier loss and
target carrier-zero initialization. Section 12.6.4 gives the execution evidence
for positive whole-target migration through all five A realization paths.
The exact GRC9V3 base-conductance initializer remains Appendix A specialization
content, not an automatic instance of the new generic producer.

### E.9 Typed topology-event equations

A topology event is

```math
\mathcal E_{-\to+}:
(\mathfrak X^-,\mathcal G^-,p^-,U^-)
\longrightarrow
(\mathfrak X^+,\mathcal G^+,p^+,U^+),
```

with whole-lifecycle map

```math
(X_{\mathrm{current}}^-,X_{\mathrm{reset}}^-,Q_{\mathrm{target}}^-)
\longrightarrow
(X_{\mathrm{current}}^+,X_{\mathrm{reset}}^+,Q_{\mathrm{target}}^+).
```

The resource and charge equations are

```math
C^+=T_{C,\mathrm{evt}}C^-+\Delta C_{\mathrm{event}},
```

```math
\varpi_+^\top T_{C,\mathrm{evt}}=\varpi_-^\top,
```

```math
\Delta Q_{\mathrm{event}}
=\varpi_+^\top C^+-\varpi_-^\top C^-,
```

```math
Q_{\mathrm{target}}^+
=Q_{\mathrm{target}}^-+\Delta Q_{\mathrm{event}}
=\varpi_+^\top C^+.
```

$`\Delta Q_{\mathrm{event}}`$ receipts the actual resource map; it does not replace $`\Delta C_{\mathrm{event}}`$.

### E.10 Candidate and realization event policies

| State/surface | Lawful target treatment | Loss boundary |
|---|---|---|
| Resource $`C`$ | typed $`T_{C,\mathrm{evt}}`$ plus explicit $`\Delta C_{\mathrm{event}}`$ | untyped resize or unreceipted change is not an event |
| Candidate A $`W_A`$ | exact old-edge lineage plus an admitted positive target initializer, another admitted full-target edge-history policy, or explicit full-target history loss | selected policy is identity-bearing and fixed before target construction; missing history cannot be fabricated and the event cannot switch policy after observing admission |
| Candidate C $`W_{C,\mathrm{tr}}`$ reference map | target complete profile supplies the exact positive finite map before reconstruction | implicit copying, resizing, interpolation, or treatment as history is forbidden |
| Candidate C selector/sector/Hodge/baseline/read surfaces | rederive from admitted target $`C^+`$, exact target $`W_{C,\mathrm{tr}}`$, and target graph/profile | derived surfaces are not transported history payload |
| Persistent $`Z_{4,a}`$ | typed bounded covariant $`L_{K4,\mathrm{evt}}`$, or archive/drop and canonical zero target | no generic lossless map without typed lineage |
| CI/CI+PC | reconstruct target root, branch, and domain | source root/cache has no target authority |
| OS | reconstruct target predictor, geometry, corrector, and residual | no predictor/corrector cache transport |
| RG2b | reconstruct target extension-relative section under frozen target completion | previous section values are not history authority |
| Reset baseline | apply the same event/history policy as current state | reset may not resurrect an obsolete graph/profile |

When typed $`K_4`$ history transport is admitted,

```math
L_{K4,\mathrm{evt}}:
\mathcal K_4(\mathcal G^-)
\longrightarrow
\mathcal K_4(\mathcal G^+),
```

```math
Z_{4,a}^+=L_{K4,\mathrm{evt}}(Z_{4,a}^-).
```

A congruence-like map

```math
Z_{4,a}^+=L_1Z_{4,a}^-L_1^*
```

is lawful only when the source/target one-form pairing, adjoint, dimensions, orientation action, and target domain are declared. Otherwise

```math
Z_{4,a}^+=0
```

with an explicit structural-history-loss receipt.

#### E.10.1 GRC9V4 saturated-expansion event profile

The enabled `grc9v4_axis_preserving_chiral_same_port_expansion_v1` event additionally binds:

```text
exactly saturated source-port bijection
boundary endpoints reserved before internal allocation
explicit module chirality
canonical growth phase, when and only when a remainder exists
same-port primary and recursive tree
stable event/node/edge role identities
fixed positive internal bond seed and zero incoming reference current
one current/reset resource distribution
Candidate A, Candidate C, and whole-carrier history policies
complete target reconstruction and readmission
```

Its phase/chirality gate has the exact precommit dispositions:

```text
missing chirality
  -> module_chirality_required

rho > 0 and growth_phase is absent
  -> module_growth_phase_required

rho = 0 and growth_phase is not none
  -> reject_noncanonical_inactive_growth_phase
```

The target capacity is $`D_{\mathrm{ext,max}}(n)=9n-2(n-1)=7n+2`$. The event is one GRC9V4 specialization of the common lifecycle contract, not a generic graph-event rule. If unchanged legacy authority does not define a unique disabled target, the event returns `legacy_expansion_target_undefined` without mutation.

### E.11 Ordered receipt schemas

#### E.11.1 Profile-migration receipt

```text
operation = profile_migration
source graph/context/profile identity
target graph/context/profile identity
current-state map
reset-state map
Q_target policy
candidate history preserved / initialized / archived / dropped
persistent history preserved / initialized / archived / dropped
target reconstruction performed
target readmission disposition
information-loss classification
atomic commit identity
```

#### E.11.2 Topology-event receipt

```text
operation = topology_event
source graph and profile identity
target graph and profile identity
resource map T_C_evt
Delta_C_event
Delta_Q_event
Q_target_minus and Q_target_plus
current/reset transformation policy
Candidate A policy: old-edge lineage plus positive target initializer / another admitted full-target policy / explicit full-target history loss
Candidate C target W_C,tr map and target rederivation
persistent K4 history map / archive / reset
GRC9V4 chirality and canonical growth phase, where applicable
realization reconstruction
information-loss classification
target readmission result
atomic commit identity
```

Receipt fields describe the ordered crossing. Endpoint support alone is not crossing evidence.

### E.12 Failure and atomicity matrix

| Failure point | Examples | Required disposition |
|---|---|---|
| Pre-admission | invalid profile, context, time, charge, state, capability | original state remains authoritative |
| Profile-local realization | singular, underconditioned, nonfinite, no root, multiple roots, invalid RG section | discard every provisional surface |
| Continuity/resource | nonfinite/negative $`C`$, charge mismatch, nonidentity current projection | no candidate/history writer may commit |
| Candidate writer | invalid $`W_{\mathrm{drv},A}`$, positivity/floor failure, C target reconstruction failure | discard continuity and all writers |
| Carrier writer | carrier-domain, source, coefficient, or same-source identity failure | discard the entire beat |
| GRC9V4 expansion chirality | required module chirality absent | `module_chirality_required`; commit no event mutation |
| GRC9V4 active growth phase | $`\rho>0`$ and `growth_phase` absent | `module_growth_phase_required`; commit no event mutation |
| GRC9V4 inactive growth phase | $`\rho=0`$ and `growth_phase` is not `none` | `reject_noncanonical_inactive_growth_phase`; commit no event mutation |
| Lifecycle crossing | missing map, unsupported event, invalid receipt, failed target readmission | source lifecycle tuple remains authoritative |
| Serialization/replay | incompatible schema/profile/context or unreconstructible scientific state | restored target is not exposed |

### E.13 Appendix E claim ceiling

Appendix E establishes the accepted design-level transaction and lifecycle grammar, the D11-C target-reference-map requirement, and the D11-G9 specialization event boundary. It does not establish runtime serializer conformance, bitwise portability, successful support for every topology change, generic lossless history transport, smooth operator continuation across events, native runtime release, endpoint hysteresis, or implementation authorization.

---

[Continue to Appendices F–G. Analysis interfaces and provenance](appendices-f-g-analysis-and-provenance.md).
