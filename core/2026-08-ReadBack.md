# Read-Back

## How Retained Continuation Becomes Active in Reflexive Coherence

**Date:** 2026-08-07  
**Status:** Draft 3 — core reconstruction and mathematical investigation (revised 2026-12-08)

Copyright © 2026 Uroš Jovanovič, CC BY-SA 4.0.

## Abstract

[*The Continuation Spectrum*](./2026-08-TheContinuationSpectrum.md)
distinguishes stiff, soft, marginal, and energetically unstable directions around a
constrained equilibrium. On its conserved-density gradient-flow branch, the
relaxation rates test whether an excited perturbation persists over a chosen
observation time. The corresponding slow sector can be empty. Where a trace
does persist, two questions remain. How does it change present activity, and
under what conditions does that activity change what will later be retained?

Mature coherence-only RC defines the primitive state as

$$
\mathcal S_{\mathrm{coh}}=(C,J_C),
$$

yet retains a separate read-back current $j$ in the coherence tensor and the
constitutive current law without completing an equation that reconstructs
$j$ from the permitted state. This paper addresses that closure problem. The
developmental lineage calls for a directional, compatibility-selective response
to present activity, conditioned on retained coherence. Reflexivity further
requires a path by which the resulting current can change later retention.
These requirements motivate the
reconstructed class

$$
\boxed{
 j^\flat =
\mathfrak R_M
\bigl(\mathcal T_M,h[C];J_C^\flat\bigr),
\qquad
\mathfrak R_M(\cdot;0)=0,
}
$$

where $\mathcal T_M=(C_M^{(\Delta)},u_M^{(\mathrm{dyn})})$ records the broad
spatial component and, when used, the slow projection of a first variation
around a selected equilibrium. The lineage constrains a class of responses.
A Hodge-spectral realization supplies one candidate. Holding retention and
geometry fixed gives the partial current response

$$
\boxed{
\delta j^\flat =
\mathcal R_M\thinspace{}\delta J_C^\flat.
}
$$

With the background field, tensor, and metrics frozen, add a small probe
one-form $\delta\mathbf f$ to the current law. In the retained metric's
one-form space the resulting current perturbation obeys

$$
\boxed{
(I-\zeta_C\mathcal R_{M,\ast})\delta\mathbf J_C =
\delta\mathbf f.
}
$$

Its modal gains $\beta_a=\zeta_Cr_a$ determine the driven susceptibility
$1/(1-\beta_a)$ wherever the frozen inverse exists. They define a kinetic spectrum,
distinct from continuation stiffness $\alpha_n$ and relaxation rate $\gamma_n$.
Here $\alpha_n$ belongs to the reduced constrained functional, $\gamma_n$ to
the conserved-density gradient-flow branch, and $\beta_a$ to the explicit
read-back-current branch. A common continuum generator remains open. With an
established current $j_{\ast}\neq0$ and responsive geometry, the linearization
couples current, retention, and metric variations. A threshold expressed through
a current-only effective operator requires that the other variables can be
eliminated locally.

The write path follows from measure-valued continuity. For
$C_M^{(\Delta)}=P_M^{(\Delta)}[C]C$, it is

$$
\boxed{
D_t^{\mathrm{vol}}C_M^{(\Delta)} =
-P_M^{(\Delta)}\nabla_iJ_C^i +
(\mathcal D_t^{\mathrm{write}}P_M^{(\Delta)})C
}
$$

for a closed system. A bulk source contributes its projection, and a prescribed
normal boundary flux enters the weak balance through its boundary integral.
The volume-covariant derivative accounts for the changing induced
measure. The write derivative $\mathcal D_t^{\mathrm{write}}P$ combines
transport to a fixed Hilbert space with the commutator required by the
volume-covariant product rule. The two terms distinguish changes in retained
amplitudes from changes in the retained basis.

The write equation gives a test for a return into retention. On fixed geometry
a divergence-free current can activate read-back while leaving every retained
scalar amplitude unchanged. Near $j_{\ast}=0$ the direct read-back term is
linear in current amplitude and the tensor contribution is quadratic.
How long a structural change persists depends on the dynamics. The
reconstruction thus identifies how retained formation can modulate present
current and the conditions under which that current writes back into later
retention.

---

## Formal Status, Inheritance, and Scope

This paper inherits the continuation geometry derived in [*The Continuation Spectrum*](./2026-08-TheContinuationSpectrum.md). It does not repeat the constrained second-variation derivation, the fine-sector bounds, or the construction of the relaxation operator except where a compact reminder is required to distinguish the spectra used here.

The paper also does not restore the old ROM memory field as an independent primitive. The coherence-only state remains

$$
\mathcal S_{\mathrm{coh}}=(C,J_C).
$$

The read-back relation and all associated projectors and operators must be constructed without adding another primitive field. The field-level retained component is an instantaneous state functional. The dynamically retained perturbation is instead a local analytical object relative to a selected formed branch, as made explicit below.

Five epistemic statuses are kept distinct.

- **Inherited** — explicitly present in the existing RC lineage.
- **Derived** — follows from inherited equations under assumptions stated here.
- **Reconstructed** — not written explicitly in mature RC, but constrained by the documented function and compression history of the retained term.
- **Candidate** — one mathematically natural realization of a reconstructed relation, without a uniqueness claim.
- **Open** — not fixed by the present constitutive closure or derivation.

The primary inherited papers are:

- [*Reflexive Organism Model*](./2025-08-ReflexiveOrganismModel.md), which gives the explicit fast–memory–read-back loop;
- [*Seeds of Life*](./2025-11-SeedsOfLife.md), which makes reflexive feedback mode-selective and spectral;
- [*Coherence*](./2025-11-Coherence.md), which begins compressing memory into coherence while retaining $j$;
- [*Reflexive Coherence*](./2025-11-ReflexiveCoherence.md), which defines the coherence-only state and the spectral fast/memory decomposition;
- [*Reflexive Coherence: A Geometric Theory of Identity, Choice, and Abundance*](./2025-11-RC-IdentityChoiceAbundance.md), which interprets geometric update as learning and later formation;
- [*Fractal Reflexive Coherence*](./2025-11-FractalReflexiveCoherence.md), which later identifies $j$ with ordinary coherence current in some equations and extends continuity across scale.

The continuation-spectrum inheritance supplies structural curvature, measure-consistent relaxation, and an explicit transformation between their representations:

$$
\mathscr H_{\ast}u_n=\alpha_nu_n,
$$

where $\alpha_n$ is structural continuation stiffness;

$$
\rho=C\frac{dV_h}{d\nu},
\qquad
r=L_{\ast}u,
$$

for the conserved-density representation, and

$$
\widetilde{\mathscr G}_{\ast} =
\mathscr A_{\rho,\ast}^{1/2}
\mathscr H_{\rho,\ast}
\mathscr A_{\rho,\ast}^{1/2},
\qquad
w=T_{\ast}u,
$$

whose eigenvalues $\gamma_n$ determine linear relaxation or growth on the
declared branch. Whether a spatially broad perturbation persists depends on
the curvature, the mobility, and the time over which it is observed.

The closure boundary is equally important. Continuation stiffness $\alpha_n$
is obtained from the constrained functional on the reduced branch declared in
the companion paper. Relaxation rates $\gamma_n$ belong specifically to its
assumed conserved-density gradient-flow branch. Read-back gains $\beta_a$
below belong to the inherited explicit read-back-current branch. The three are
used as related analytical structures, not as spectra of one fully closed
dynamical generator. Combining them would require a unified constitutive law
and a new generator, generally non-self-adjoint when read-back includes delay,
directed cycling, or non-normal amplification.

Two retained objects must remain distinct. The inherited field-level spatial component is

$$
C_M^{(\Delta)} =
P_M^{(\Delta)}C.
$$

This is a state-level retained field: once the instantaneous coherence state,
geometry, and cutoff are declared, it is fixed without selecting a nearby
reference identity.

A dynamically slow perturbation around a formed identity is

$$
u_M^{(\mathrm{dyn})} =
P_{M,u}u,
\qquad
P_{M,u} =
T_{\ast}^{-1}\widetilde P_MT_{\ast}.
$$

Here $u=\delta C$ is a first variation along a mass-preserving family through
$C_{\ast}(t)$. The inherited linearization assumes fixed support and an
interior positive equilibrium. The slow projection depends on that branch,
its mobility, and the observation horizon. It vanishes when the rate cutoff
selects no admissible mode.

They are related only in regimes where the spatial and relaxation representations align. Any retained projector used below must be derived from the coherence state and induced geometry, remain separated by a spectral gap when differentiated, and vary covariantly along the regular branch being studied.

For formulas that can be conditioned by either retained representation, use the bookkeeping tuple

$$
\mathcal T_M =
\left(
C_M^{(\Delta)},
u_M^{(\mathrm{dyn})}
\right).
$$

The tuple does not assert that both entries are primitive or globally defined.
It records which state-level and branch-relative retained inputs a local
read-back realization has declared.

The paper uses a Riemannian spatial slice $(\Sigma,h[C])$ whenever elliptic spectral theory is invoked. On unbounded domains or in the absence of compact resolvent, sums over eigenmodes must be replaced by spectral measures. The conceptual reconstruction survives, but the discrete notation does not.

The inherited continuation Hessian is likewise a reduced coherence operator.
It applies on a no-current, frozen-current, or smoothly slaved-current branch.
For an active recurrent identity with independent current perturbations, a
joint $(C,J_C)$ continuation operator or a justified Schur-complement
reduction remains open. This matters at $j_{\ast}\neq0$, where the current paper
already finds first-order tensor and metric feedback.

Using $\mathfrak R_M$ as an instantaneous functional also assumes **Markov
sufficiency**: the declared tuple $(C,J_C,\mathcal T_M,h)$ must contain all
historically relevant information needed for read-back. Coherence-only RC
intends such compression, but the reconstruction does not prove it. A failed
Markov assumption would require explicit history, delay, or additional state.

One explicit continuum metric is $g=K/(\lambda_C C)$ on $C>0$. The distance
investigation builds $K$ from an auxiliary metric and uses the ordinary flux
for its stress-bearing current. A retained, selective response requires a
further constitutive choice, and its effect on continuation stiffness depends
on that choice. [*RC Distance v4*, §§3.1–3.3](../investigations/2026-01-RC-Distance-v4.md)

The graph investigations provide two concrete comparisons. Verification of
GRC9V3 found bounded persistence of a neutral coordinate, leaving native
read-back and write-back unestablished. In GRCv4, Candidate C constructs a
retained-sector Hodge response and updates the scalar resource through the
resulting current. November 2026 GRC9V4 results also document completed sparks
on ten specified graph profiles. These examples depend on the graph laws
and profiles used. The general nonlinear continuum response and a generator
combining its gain with relaxation remain open.
[GRC9V3 verification][v3-verification] · [GRCv4, §9][v4-candidate] · [GRC9V4 spark results][v4-sparks]

---

# 1. Retention Is Not Yet Participation

[*The Continuation Spectrum*](./2026-08-TheContinuationSpectrum.md) ended with a distinction that the existing fast–slow vocabulary can easily obscure.

A continuation may become slow enough to remain present in identity. That does not yet mean that it is participating in what the identity is doing now.

A trace can remain unused. A route can exist without traffic. A stable deformation can be retained without affecting the next movement. A slow mode can persist mathematically while the current trajectory lies elsewhere. Retention says that prior formation has not disappeared. Participation requires that what remains becomes consequential to present unfolding and that the present event can change what will remain later.

The distinction can be written minimally as

$$
\boxed{
\text{retention}
\neq
\text{read-back}
\neq
\text{write-back}.
}
$$

**Retention** is the persistence of formed continuation.

**Read-back** is the return of that retained formation into present activity.

**Write-back** is the change to retained formation produced by present activity.

Only their closure gives a reflexive participatory loop.

The continuation paper already supplied a local account of capacity. Around a formed identity $C_{\ast}$, the constrained continuation operator

$$
\mathscr H_{\ast}u_n=\alpha_nu_n
$$

describes the curvature along admissible deformations. On the specified
gradient-flow branch the relaxation operator gives their linear decay or
growth rates. An excited slow mode can carry a perturbation across the
observation interval.

But none of those facts alone says how a retained mode influences current flux.

This is not a secondary implementation detail. It is the point at which capacity becomes cultivation. If the slow sector never returns into current activity, it is an archive without consequence. If current activity cannot change the slow sector, it is a fixed background rather than reflexive identity. Becoming would still take place inside a landscape, but the landscape would not be formed by the becoming taking place through it.

The mature coherence-only equations already signal that another relation is required. They retain both an ordinary coherence current $J_C$ and a read-back current $j$. The task of this paper is to determine why that distinction survived the reduction and what form it can take once memory has become retained coherence rather than a separate field.

The answer should not begin from a desired model of learning, habit, or ecology. It must arise from the relation the core already contains.

---

# 2. The Current That Survived Compression

The developmental sequence in `core/` is not merely historical context. It constrains the mathematical meaning of the current that mature RC retained.

## 2.1 ROM: memory is read, not merely stored

The Reflexive Organism Model begins with an explicit fast–slow architecture. Fast fields and actions change on the timescale of current interaction. Memory or morphology changes more slowly, often through an equation of the form

$$
\tau_M\dot M =
-M+\mathcal F(\overline x,\overline\phi),
\qquad
\tau_M\gg1.
$$

The slow field does two things at once. It integrates repeated or coarse activity, and it forgets when that activity no longer maintains it. The term $-M$ does not erase history in the sense that an event never occurred. It prevents every historical effect from becoming permanent structure.

The feedback current appears when this slow formation returns into present activity. One ROM construction is

$$
 j^\mu =
\frac{\delta S}{\delta(\nabla_\mu M)}
\thinspace{}\rho_{\mathrm{compat}}(M,AI),
$$

where the functional derivative measures response to memory gradients and $\rho_{\mathrm{compat}}$ measures whether present fast organization can be encoded and decoded through the retained structure.

The ant realization uses a more concrete expression,

$$
 j^\mu =
\rho_{\mathrm{trail}}v^\mu.
$$

Here a slow pheromone field weights current movement. The equations differ, but their shared role is clear:

$$
\boxed{
\text{retained slow structure}
\longrightarrow
\text{directional influence on current activity}.
}
$$

The current is not identical with memory. A trail can remain when no ant moves. Nor is it identical with movement. Ants can move without being supported by a retained trail. The read-back current names present movement insofar as it closes through what prior activity has formed.

ROM states the return path just as directly:

$$
\boxed{
\text{current}
\longrightarrow
\text{memory update}
\longrightarrow
\text{future current}.
}
$$

This is the functional meaning that must survive any coherence-only reconstruction.

## 2.2 *Seeds of Life*: read-back becomes mode-selective gain

*Seeds of Life* preserves the loop but changes the mathematical language. A reflexive cycle is linearized as

$$
\delta\mathbf x(t+\Delta t) =
\mathcal F\thinspace{}\delta\mathbf x(t),
$$

and its gain is measured by the spectral radius

$$
G =
\rho(\mathcal F) =
\max_i|\lambda_i(\mathcal F)|.
$$

The paper explicitly identifies read-back currents as the microscopic carriers of the feedback relation. If an asymmetric current survives across enough fast cycles, the slow memory timescale accumulates it. The resulting geometric deformation then reinforces the same current in later cycles. A mode that was previously damped can move toward self-reinforcement.

The conceptual transformation is important:

$$
\boxed{
\text{read-back}
\longrightarrow
\text{mode-selective loop gain}.
}
$$

Not every current is amplified equally. Read-back is already spectral in the sense that some recurrent patterns close through the loop more strongly than others.

The spectrum here belongs to a one-beat update operator. It is not the spatial Laplace spectrum later used to separate fast and memory components of $C$, and it is not the continuation spectrum derived in the preceding paper. The developmental sequence therefore leaves several distinct spectral objects that must now be related without being conflated.

## 2.3 *Coherence*: scalar memory is compressed first

*Coherence* begins the successful elimination of an independent memory field. It represents old memory through slowly accumulated coherence and maps the old memory-gradient contribution into slow coherence geometry. In this transition,

$$
M
\longrightarrow
C_{\mathrm{slow}}.
$$

Yet the same paper retains

$$
K_{\mu\nu}
\supset
\zeta_Cj_\mu j_\nu
$$

and calls $j_\mu$ the existing read-back current. It argues that the read-back contribution is already present in the coherence tensor.

That is structurally correct but derivationally incomplete. It locates the geometric effect of read-back. It does not explain how the current is obtained once the separate memory field has been removed.

The compression therefore succeeds unevenly:

$$
\boxed{
\text{slow scalar state}
\longrightarrow
\text{slow coherence},
}
$$

while

$$
\boxed{
\text{directional read-back relation}
\longrightarrow
\text{retained but underdefined}.
}
$$

## 2.4 Mature RC keeps $j$ distinct from $J_C$

*Reflexive Coherence* completes the coherence-only reduction by defining

$$
\mathcal S_{\mathrm{coh}}=(C,J_C)
$$

and decomposing the scalar coherence field into Laplace–Beltrami modes,

$$
C(x,t) =
\sum_kc_k(t)\phi_k(x),
\qquad
-\Delta_{h[C]}\phi_k=\lambda_k\phi_k.
$$

A spatial cutoff separates fast and memory sectors:

$$
F(t)=\lbrace{}c_k:\lambda_k>\Lambda\rbrace{},
\qquad
M(t)=\lbrace{}c_k:\lambda_k\le\Lambda\rbrace{}.
$$

The preceding paper tests the temporal meaning of that split. The relaxation
spectrum determines whether any admissible modes persist on the chosen time
horizon, including whether the broad spatial sector contains such modes.

Despite this scalar compression, mature RC still writes

$$
K_{\mu\nu} =
\lambda_CCg_{\mu\nu} +
\xi_C\nabla_\mu C\nabla_\nu C +
\zeta_Cj_\mu j_\nu
$$

and

$$
J_C^\mu =
g^{\mu\nu}
\left(
\lambda_C\nabla_\nu C +
\xi_C\nabla^\alpha C K_{\nu\alpha} +
\zeta_Cj_\nu
\right).
$$

Thus $j$ enters both the present current and the geometry that will condition later current.

The equations themselves therefore preserve the old read/write bridge. What they no longer provide is its coherence-only constitutive closure.

This is the exact point from which reconstruction can proceed.

---

# 3. What Read-Back Must Preserve

The lineage does not determine one unique formula. It does make arbitrary continuation impossible.

A coherence-only read-back relation must satisfy the following contract.

### It must be derived

No independent memory or read-back field may be added to the primitive state. Any $j$ must be a functional of $C$, $J_C$, and structures induced from them.

### It must be conditioned by retention

At least some change in retained formation must be capable of changing the response to a given current. A particular current can be insensitive to that change.

### It must require present activity

Stored formation is not an active current. The passive condition should be

$$
\mathfrak R_M(\cdot;0)=0.
$$

Thus $J_C=0$ implies $j=0$, even though retained coherence may remain nonzero.

### It must be compatibility-selective

Not every present current is supported equally by every retained formation. The response must distinguish currents that close through what has formed from currents that cut across it.

### It must be directional

The output is a current one-form. It must retain more than scalar intensity because it enters present flux linearly and geometry anisotropically through $j\otimes j$.

### It must be reflexive

A realization of the closed loop must admit activity for which retained formation alters present current and that current writes into a retained input of later read-back. Section 6 identifies which currents can write in a given realization.

### It must admit a bounded passive regime

Before a mode becomes self-reinforcing, the current closure must remain locally solvable. A usable reconstruction therefore needs a declared regime in which feedback gain is bounded away from singularity.

These requirements already exclude two tempting identifications.

First,

$$
j=C_M^{(\Delta)}
$$

is type-inconsistent. A scalar retained field is not a current.

Second,

$$
j=J_C
$$

collapses activity and activity-through-retention into one object. It can be a simplifying limit, but it removes the relation the lineage was trying to express.

Unless another metric is declared, $J_C^\flat=h[C]^\flat J_C$ denotes the
physical current lowered with the instantaneous spatial metric. When the
read-back operator acts in the retained-geometry one-form space, the
reconstruction includes the bundle identification defined in Section 4.2.
The reconstructed class allows nonlinear response,

$$
\boxed{
 j^\flat =
\mathfrak R_M
\bigl(\mathcal T_M,h[C];J_C^\flat\bigr),
\qquad
\mathfrak R_M(\cdot;0)=0.
}
$$

At a reference current, hold the retained inputs, the metrics, and the identifications of one-form spaces fixed. The partial linear response to current is

$$
\boxed{
\delta j^\flat =
\mathcal R_M\thinspace{}\delta J_C^\flat,
\qquad
\mathcal R_M =
D_J\mathfrak R_M\big|_{\ast}.
}
$$

When the reconstruction is itself taken to be linear in the regime under study, this becomes

$$
\boxed{
 j^\flat =
\mathcal R_MJ_C^\flat.
}
$$

The remaining question is what geometric information can define $\mathcal R_M$.

---

# 4. From Retained Continuation to a Directional Response

## 4.1 Declaring what is retained

The inherited coherence-only paper already supplies a field-level retained projector. Let

$$
P_M^{(\Delta)}[C] =
\mathbf 1_{[0,\Lambda]}(-\Delta_{h[C]})
$$

and define

$$
\boxed{
C_M^{(\Delta)} =
P_M^{(\Delta)}[C]C.
}
$$

The notation inherits the old word *memory*, but $C_M^{(\Delta)}$ is not an independent field. It is the broad spatial component of the same coherence state and is therefore a state-level retained field. This field-level definition is the one used in the spatial write equation derived below.

[*The Continuation Spectrum*](./2026-08-TheContinuationSpectrum.md) tests temporal retention on a declared relaxation branch. Let $C_\varepsilon(t)$ be a smooth family in the regular fixed-mass manifold with $C_0(t)=C_{\ast}(t)$. Its first variation

$$
u(t)=\left.\partial_\varepsilon C_\varepsilon(t)\right|_{\varepsilon=0},
\qquad DQ[C_{\ast}(t)]u(t)=0,
$$

is a tangent vector at the tracked formed state. A finite difference between two fields of equal mass generally has a normal component when $Q[C]=\int C\,dV_{h[C]}$ is nonlinear. For example, on a positive branch with $dV_{h[C]}=C\,d\nu$, equal mass gives

$$
DQ[C_{\ast}](C-C_{\ast})=2\int C_{\ast}(C-C_{\ast})\,d\nu
=-\int(C-C_{\ast})^2\,d\nu.
$$

For distinct fields this difference lies outside the tangent space. The continuation paper maps the first variation to the self-adjoint relaxation representation by

$$
w=T_{\ast}u.
$$

For an observation interval of length $\tau$, a rate cutoff $\Gamma=1/\tau$ selects neutral modes and decaying modes with an e-folding time of at least $\tau$. For a declared cutoff define

$$
\widetilde P_M =
\mathbf 1_{[0,\Gamma]}
(\widetilde{\mathscr G}_{\ast}),
\qquad
\boxed{
P_{M,u} =
T_{\ast}^{-1}\widetilde P_MT_{\ast}.
}
$$

The dynamically retained perturbation is

$$
\boxed{
u_M^{(\mathrm{dyn})} =
P_{M,u}u.
}
$$

The selected space can be empty, and a particular perturbation can have zero projection into a nonempty space. A dynamically retained trace requires a nonzero component that persists on the observation interval. To track it smoothly, assume that the selected spectral cluster stays isolated and the branch stays regular. Use a smooth identification of the constrained tangent spaces along $C_{\ast}(t)$ and denote the resulting vector and operator derivatives by $D_t^{\mathcal H}$. The first-variation write equation is the product rule

$$
\boxed{
D_t^{\mathcal H}u_M^{(\mathrm{dyn})} =
(D_t^{\mathcal H}P_{M,u})u +
P_{M,u}D_t^{\mathcal H}u.
}
$$

Here $D_t^{\mathcal H}u$ tracks the first variation along the chosen reference branch. The derivative of $P_{M,u}=T_{\ast}^{-1}\widetilde P_MT_{\ast}$ differentiates both coordinate maps as well as the spectral projector. Thus the dynamical retained perturbation depends on the reference branch, its relaxation law, and the observation interval.

The spatial and dynamical retained sectors need not coincide. A broad spatial mode can relax quickly if its structural stiffness is large. A finer deformation can remain slow if moving-volume kinematics, mobility, or continuation curvature makes it so. A concrete RC realization must therefore declare whether read-back is conditioned by $C_M^{(\Delta)}$, by $u_M^{(\mathrm{dyn})}$, or by a justified mapping between them. The undifferentiated symbol $P_M$ is not used to identify these distinct operators.

For a candidate that uses retained formation to define the geometry seen by current, denote the slow or coarse geometry schematically by

$$
h_M=h[C_M^{(\Delta)},u_M^{(\mathrm{dyn})};C].
$$

The exact map is open because the core does not yet specify the full metric closure. The notation means only that the read-back operator must depend on geometry as formed by the retained sector, not on an externally fixed background.

## 4.2 A pointwise local response is useful but incomplete

Let

$$
m=dC_M^{(\Delta)}
$$

be the retained scalar gradient, and let

$$
\boxed{
\mathbf J_C^{(M)} :=
h_M^\flat J_C =
\mathsf I_{h\to h_M}J_C^\flat,
\qquad
\mathsf I_{h\to h_M} :=
h_M^\flat\circ h^\sharp.
}
$$

be the present current represented in the one-form space of $h_M$. All Hodge
operators and $h_M$ inner products below act on this representation. To keep
the formulas readable, write $\mathbf J_C=\mathbf J_C^{(M)}$ throughout the
Hodge construction and frozen-metric calculations below. The response output
is likewise represented as $j_M^\flat=h_M^\flat j$; the inherited physical
one-form is recovered with $\mathsf I_{h\to h_M}^{-1}$. On a frozen metric
branch these identifications are fixed and can be absorbed into the linear
response operator $\mathcal R_M$. We retain the shorter symbol $j^\flat$ for
$j_M^\flat$ in the displayed reconstruction formulas.

At one point, consider a parity-even covariant response **linear in** $\mathbf J_C$, with $m$ the only distinguished covector. At fixed retained state, orthogonal changes of frame that leave $m$ invariant permit separate responses along $m$ and perpendicular to it. The local law has the form

$$
\boxed{
 j^\flat =
a\thinspace{}\mathbf J_C +
b\thinspace{}\langle\mathbf J_C,m\rangle_{h_M}\thinspace{}m,
}
$$

where $a$ and $b$ depend on retained scalar data such as $C_M^{(\Delta)}$ and $|m|^2$. At $m=0$ only the isotropic response survives. A nonlinear local response can also include $|\mathbf J_C|^2m$. This term is covariant, parity-even, and vanishes at zero current. For nonzero $\mathbf J_C$ perpendicular to $m$, it points along $m$, a direction the displayed linear law cannot produce for that input.

This class recovers two important lineage limits.

If $a$ is a scalar trail strength and $b=0$, retained formation weights present motion as in the ROM ant example.

If $b\neq0$, current aligned with a retained gradient receives another directional contribution, resembling the earlier compatibility-gated response to memory gradients.

But the class cannot carry every read-back structure already used in the lineage. The exact one-form $dC_M^{(\Delta)}$ privileges gradient-like flow. It cannot by itself retain arbitrary circulation, vorticity, or topologically persistent loops. If a historical circulation stops and later activity returns, its direction is absent from $(dC_M^{(\Delta)},J_C)$ unless it has been encoded in the wider geometry.

That limitation directs the reconstruction from the scalar field toward the vectorial spectrum of retained geometry.

## 4.3 Currents belong to the one-form spectrum

On a Riemannian spatial slice, the canonical elliptic operator on current one-forms is the Hodge Laplacian

$$
\boxed{
\Delta_1^{(M)} =
d\delta_M+\delta_Md.
}
$$

Under self-adjoint boundary conditions, suppose

$$
\Delta_1^{(M)}\psi_a =
\nu_a\psi_a,
\qquad
\langle\psi_a,\psi_b\rangle_{h_M} =
\delta_{ab}.
$$

Then the present current decomposes as

$$
\mathbf J_C =
\sum_aJ_a\psi_a.
$$

A mode-selective read-back response can be written

$$
\boxed{
\mathcal R_M =
\sum_a
r_a[\mathcal T_M,h_M]
|\psi_a\rangle\langle\psi_a|,
}
$$

and therefore

$$
\boxed{
 j^\flat =
\sum_ar_aJ_a\psi_a.
}
$$

The isotropic baseline

$$
\mathcal R_M =
r_M(\Delta_1^{(M)})
$$

is a special case in which the response coefficient depends only on the Hodge eigenvalue. To assign unequal weights within a degenerate Hodge eigenspace, a realization must supply a retained-state operator or splitting that selects those directions independently of the arbitrary eigenbasis. Nonlinear response can also make the weights depend on current amplitude and context.

This construction is a candidate, not a theorem of current RC. Its attraction is structural.

A current one-form admits the Hodge decomposition

$$
\boxed{
\mathbf J =
d\varphi+\delta\Psi+h,
}
$$

where the terms are respectively gradient-like, circulation-like, and harmonic/topologically persistent under the chosen boundary conditions. A one-form response can therefore preserve the loop and circulation structures already invoked in *Seeds of Life* without adding another directional memory field.

If the retained geometry encodes a directional organization, a present current with a component in the corresponding response modes can activate it.

## 4.4 Compatibility can become a derived relation

ROM carried a separate compatibility scalar. A positive self-adjoint read-back operator permits a coherence-only descendant.

If

$$
0\le\mathcal R_M\le I,
$$

define, for nonzero current,

$$
\boxed{
\rho_{\mathrm{rb}}(J_C) =
\frac{
\langle\mathbf J_C,\mathcal R_M\mathbf J_C\rangle_{h_M}
}{
\langle\mathbf J_C,\mathbf J_C\rangle_{h_M}
}.
}
$$

Then

$$
0\le\rho_{\mathrm{rb}}\le1.
$$

Its meaning is direct:

> What is the average response weight of the present current, weighted by its squared modal amplitudes?

This is not proposed as a universal replacement for every earlier compatibility quantity. It is available under a passive positive-response assumption. If read-back contains delay, inhibition, rotation, or non-normal amplification, $\mathcal R_M$ need not be self-adjoint or positive, and compatibility must be characterized through its symmetric part, singular values, or full transfer response.

The important result is more basic: compatibility need not remain another primitive. It can become a relation between present current and retained continuation geometry.

---

# 5. When the Present Current Equation Closes

Lower the inherited current law with $h[C]$ and then transport the full equation into the retained-geometry one-form space with $\mathsf I_{h\to h_M}$. On a frozen metric branch it can be written

$$
\mathbf J_C =
\mathbf J_0 +
\zeta_Cj^\flat.
$$

Here

$$
\mathbf J_C=h_M^\flat J_C,
\qquad
\mathbf J_0=
\mathsf I_{h\to h_M}(J_0^\flat),
\qquad
j^\flat=h_M^\flat j.
$$

All three terms now belong to the same $h_M$ one-form space. The fixed metric
identification is therefore included in $\mathcal R_{M,\ast}$ in the linear
closure below.

The physical one-form before retained-geometry transport has components

$$
(J_0^\flat)_\mu =
\lambda_C\nabla_\mu C +
\xi_C\nabla^\alpha C K_{\mu\alpha}.
$$

This notation does not make $\mathbf J_0$ independent of read-back, because

$$
K_{\mu\nu} =
K_{\mu\nu}^{(0)} +
\zeta_Cj_\mu j_\nu.
$$

To measure the direct response, add a prescribed probe one-form $\mathbf f$ to the right-hand side of the current law and linearize at $\mathbf f=0$. Hold $C$, the retained inputs, $h$, $h_M$, and $K$ fixed. The baseline then has $\delta\mathbf J_0=0$ and the imposed drive is $\delta\mathbf f$. Freezing the explicit tensor term $\zeta_C j\otimes j$ is automatic to first order at $j_{\ast}=0$. At an established current, holding $K$ fixed isolates the direct response by assumption. In these frozen one-form coordinates,

$$
\delta j^\flat =
\mathcal R_{M,\ast}\delta\mathbf J_C.
$$

The first-order current equation is

$$
\boxed{
(I-\zeta_C\mathcal R_{M,\ast})
\delta\mathbf J_C =
\delta\mathbf f.
}
$$

The probe measures constitutive susceptibility. The original, unforced equation is recovered at $\mathbf f=0$.

If

$$
1\notin\mathrm{Spec}(\zeta_C\mathcal R_{M,\ast}),
$$

the frozen linear current closure is locally invertible:

$$
\boxed{
\delta\mathbf J_C =
(I-\zeta_C\mathcal R_{M,\ast})^{-1}
\delta\mathbf f.
}
$$

A sufficient bound is

$$
\lVert\zeta_C\mathcal R_{M,\ast}\rVert<1.
$$

Then the inverse has the Neumann expansion

$$
\boxed{
\delta\mathbf J_C =
\delta\mathbf f +
\zeta_C\mathcal R_{M,\ast}\delta\mathbf f +
(\zeta_C\mathcal R_{M,\ast})^2\delta\mathbf f +
\cdots.
}
$$

Each term is another traversal of the frozen read-back loop.

For the self-adjoint candidate, let $\mathcal R_{M,\ast}\psi_a=r_a\psi_a$ and resolve the probe into the same orthonormal eigenbasis. Define

$$
\boxed{
\beta_a=\zeta_Cr_a.
}
$$

Then

$$
\boxed{
\delta J_a =
\frac{\delta f_a}{1-\beta_a}.
}
$$

The coefficient $\beta_a$ is the **read-back gain** of an enacted current mode.

For

$$
0<\beta_a<1,
$$

retained formation amplifies enactment of that mode.

For

$$
\beta_a<0,
$$

the magnitude of that modal response is reduced.

As

$$
\beta_a\to1^-,
$$

the response to a fixed nonzero probe component grows. At

$$
\beta_a=1,
$$

the linear closure is singular and nonlinear saturation, geometry change, time dependence, or another branch must resolve the response.

This is the singular threshold for the frozen current equation. The
continuation stiffness and the existence of an attracting basin require
separate structural and dynamical tests.

When the metric and retained state are allowed to respond, work in a fixed local representation of their bundles. Around an established current $j_{\ast}\neq0$, the physical read-back one-form contributes to the tensor at first order,

$$
\delta K^{(j)} =
\zeta_C
\left(
j_{\ast}^{\flat_h}\otimes\delta j^{\flat_h} +
\delta j^{\flat_h}\otimes j_{\ast}^{\flat_h}
\right).
$$

Here $j^{\flat_h}=h^\flat j$ is the physical one-form entering $K$. Write $z$ for the branch variables determined together with current, including $K$, $h$, $h_M$ and the declared retained inputs as applicable. Denote the read-back law in retained one-form coordinates by $\mathfrak R_M^{(M)}(z;\mathbf J_C)$. Its full variation in those coordinates is

$$
\boxed{
\delta j_M^\flat =
D_J\mathfrak R_M^{(M)}[\delta\mathbf J_C]
+D_z\mathfrak R_M^{(M)}[\delta z].
}
$$

Differentiating $j^{\flat_h}=\mathsf I_{h\to h_M}^{-1}j_M^\flat$ also differentiates the inverse identification. The same rule applies to the transported baseline current. Let $G(\mathbf J_C,z)=\mathbf J_0(z)+\zeta_C\mathfrak R_M^{(M)}(z;\mathbf J_C)$ and let $E(\mathbf J_C,z)=0$ denote the constitutive equations for $z$ on a specified instantaneous branch. At fixed field and control parameters, the response to the probe is governed by the coupled derivative

$$
\begin{pmatrix}
I-G_J & -G_z\\
E_J & E_z
\end{pmatrix}_{\ast}
\begin{pmatrix}\delta\mathbf J_C\\ \delta z\end{pmatrix}
=
\begin{pmatrix}\delta\mathbf f\\ 0\end{pmatrix}.
$$

Assume the derivatives are defined on the declared branch spaces and $E_z$ has a bounded inverse there. Eliminating $\delta z$ gives the reduced current equation

$$
\boxed{
(I-\mathcal B_{\mathrm{rb},\ast}^{\mathrm{eff}})\delta\mathbf J_C=\delta\mathbf f,
\qquad
\mathcal B_{\mathrm{rb},\ast}^{\mathrm{eff}}=
\left(G_J-G_z E_z^{-1}E_J\right)_{\ast}.
}
$$

Under that assumption the coupled derivative loses invertibility exactly when $1\in\mathrm{Spec}(\mathcal B_{\mathrm{rb},\ast}^{\mathrm{eff}})$. If the auxiliary equations cannot be solved this way, local linear solvability must be tested on the full coupled derivative. Either test concerns the instantaneous constitutive equations. Temporal growth requires an evolution law.

The distinction is central:

$$
\boxed{
\beta_a =
\text{ease or gain of present enactment},
}
$$

whereas

$$
\boxed{
\alpha_n =
\text{structural stiffness of possible continuation}.
}
$$

A route can become easy to take while the identity remains far from structural transformation.

This is the first form of cultivation the reconstructed current reveals: **kinetic cultivation**, in which retained formation changes how readily a present continuation is enacted.

---

# 6. When Flow Writes into Retained Coherence

For read-back to close a reflexive loop, the resulting current must be able to change what will be read later. Projecting the continuity equation gives a test for this return path.

Let

$$
C_M^{(\Delta)} =
P_M^{(\Delta)}[C]C.
$$

Use the volume-covariant derivative

$$
D_t^{\mathrm{vol}}C =
\partial_tC+\theta_hC,
\qquad
\theta_h =
\frac12\mathrm{tr}_h\dot h.
$$

For the changing scalar Hilbert bundle, choose the unitary identification
$U_t:\mathcal H_t\to\mathcal H_0$ inherited from the continuation paper and let

$$
\nabla_t^{\mathcal H}f =
U_t^{-1}\partial_t(U_tf)
$$

be the unitary Hilbert-bundle connection, and let

$$
D_t^{\mathcal H}P =
U_t^{-1}
\partial_t(U_tPU_t^{-1})
U_t
$$

be its induced operator derivative. The volume-covariant derivative and the
unitary connection are not identical. Define the zero-order volume connection
$\Theta_t$ by

$$
D_t^{\mathrm{vol}}f =
\nabla_t^{\mathcal H}f +
\Theta_tf.
$$

For the canonical scalar transport

$$
U_tf =
\left(\frac{\omega_t}{\omega_0}\right)^{1/2}f,
$$

one has

$$
\nabla_t^{\mathcal H}f =
\partial_tf+\frac12\theta_hf,
\qquad
\Theta_t=\frac12\theta_h.
$$

The operator derivative that satisfies the volume-covariant product rule is
therefore

$$
\boxed{
\mathcal D_t^{\mathrm{write}}P =
D_t^{\mathcal H}P +
[\Theta_t,P].
}
$$

It obeys

$$
D_t^{\mathrm{vol}}(PC) =
(\mathcal D_t^{\mathrm{write}}P)C +
P D_t^{\mathrm{vol}}C.
$$

On a fixed spatial domain with evolving metric, the source-free measure-valued continuity law gives

$$
D_t^{\mathrm{vol}}C =
-\nabla_iJ_C^i.
$$

Therefore the field-level spatial write equation is

$$
\boxed{
D_t^{\mathrm{vol}}C_M^{(\Delta)} =
-P_M^{(\Delta)}\nabla_iJ_C^i +
(\mathcal D_t^{\mathrm{write}}P_M^{(\Delta)})C.
}
$$

With a bulk source $S_{\mathrm{coh}}$ per unit induced volume, it becomes

$$
\boxed{
D_t^{\mathrm{vol}}C_M^{(\Delta)} =
-P_M^{(\Delta)}\nabla_iJ_C^i +
P_M^{(\Delta)}S_{\mathrm{coh}} +
(\mathcal D_t^{\mathrm{write}}P_M^{(\Delta)})C.
}
$$

The two internal terms give a test for spatial write-back. Their sum is the instantaneous covariant change due to redistribution and projector transport. Either contribution may vanish, and the two can cancel.

## Writing retained amplitudes

The term

$$
-P_M^{(\Delta)}\nabla\cdot J_C
$$

projects current redistribution into the broad spatial sector. A nonzero projection changes retained amplitudes on fixed geometry.

On fixed geometry, the current contribution to the coefficient of a retained scalar mode $\phi_m$ satisfies

$$
\langle\phi_m,-\nabla\cdot J_C\rangle =
\langle d\phi_m,J_C^\flat\rangle
-\int_{\partial\Sigma}\phi_m\,h(J_C,n)\,dS_h,
$$

where $n$ is the outward unit normal. The boundary term vanishes under no-flux conditions. With boundary exchange it already accounts for the normal current. A bulk source contributes the separate term $\langle\phi_m,S_{\mathrm{coh}}\rangle$.

A current can activate read-back while leaving every scalar retained coefficient unchanged. For example, take a constant current on a flat periodic domain in the frozen, driven diagnostic of Section 5. Its divergence vanishes. If the read-back operator has nonzero response on that current, $j^\flat=\mathcal R_M\mathbf J_C\ne0$, yet the source-free continuity law gives $\partial_t C=0$. With fixed geometry and cutoff the projector is constant, so $\partial_t C_M^{(\Delta)}=0$ as well.

For activity to leave a dynamical trace over a chosen observation interval, its cumulative write must reach a component that persists over that interval. Projecting onto a broad spatial mode establishes only the spatial part of this test.

## Changes in the retained subspace

The term

$$
(\mathcal D_t^{\mathrm{write}}P_M^{(\Delta)})C
$$

has a different meaning. Since $P_M^{(\Delta)}$ depends on the induced geometry, present participation can change the very modes classified as spatially retained. The corresponding tangent-space statement uses $D_t^{\mathcal H}P_{M,u}$ in the write equation for $u_M^{(\mathrm{dyn})}$.

A retained subspace can rotate as the geometry changes. Its projector measures changes of the subspace itself and is invariant under a choice of basis within it. A sharp cutoff can also reclassify a mode as its eigenvalue crosses the cutoff.

On an interval where the selected cluster stays separated from the rest of the spectrum and the transported resolvent is differentiable, choose the unitary transport $U_t:\mathcal H_t\to\mathcal H_0$ inherited from the continuation paper and define

$$
\overline{\mathscr S}(t) =
U_t\mathscr S(t)U_t^{-1},
\qquad
\overline P_M(t) =
\frac{1}{2\pi i}
\oint_\Gamma
(z-\overline{\mathscr S}(t))^{-1}dz.
$$

Here $\mathscr S$ is the spatial operator or the self-adjoint relaxation representative. The same contour $\Gamma$ must enclose the selected cluster throughout the interval. Differentiating on the fixed Hilbert space gives

$$
\boxed{
\partial_t\overline P_M =
\frac{1}{2\pi i}
\oint_\Gamma
\overline R(z,t)
(\partial_t\overline{\mathscr S})
\overline R(z,t)
\thinspace{}dz,
}
$$

and transport back to the instantaneous Hilbert space gives

$$
\boxed{
D_t^{\mathcal H}P_M =
U_t^{-1}
(\partial_t\overline P_M)
U_t.
}
$$

For the field-level write law, the volume-connection commutator above converts this derivative to $\mathcal D_t^{\mathrm{write}}P_M$. For the dynamical projector on coherence perturbations, the conjugation $P_{M,u}=T_\ast^{-1}\widetilde P_M T_\ast$ in Section 4.1 must also be differentiated, including the variation of $T_\ast$. At a cutoff crossing, the projector selected by the fixed threshold may jump. The smooth cluster derivative applies on intervals of unchanged spectral membership.

## Retention can weaken without erasing history

The rate cutoff can select an empty sector on the admissible tangent space. In that case $P_{M,u}=0$ and the dynamical construction supplies no retained perturbation at the chosen horizon. Suppose instead that the selected sector contains an excited, stable mode of relaxation rate

$$
\gamma_m>0.
$$

On the frozen linear gradient-flow branch, in the absence of continuing forcing and basis drift, its amplitude obeys

$$
\dot m_m=-\gamma_m m_m,
$$

and therefore

$$
\boxed{
m_m(t) =
m_m(t_0)e^{-\gamma_m(t-t_0)}.
}
$$

Over an observation interval of duration $H$, the surviving fraction is $e^{-\gamma_m H}$. For $\gamma_m H\ll1$ appreciable amplitude can persist. A zero rate gives a neutral mode in this linear approximation. A later change of the basis can redistribute the original perturbation across the new modes.

This gives three native routes by which an earlier cultivation can weaken:

1. **relaxation** — the retained amplitude decays when it is no longer maintained;
2. **counter-writing** — other current redistributes coherence away from the old mode;
3. **basis drift** — the geometry changes what the old mode means or whether it remains slow.

The total coherence invariant does not preserve every retained coefficient. History remains irreversible as an event in the trajectory, but the accessibility bias formed by that event need not remain permanent.

This distinction repairs an ambiguity in the later language of learning as non-reversible geometric update. Non-reversibility of the event does not imply monotonic deepening of every resulting mode.

---

# 7. From Kinetic Reuse to Structural Cultivation

The reconstruction identifies two ways in which prior formation can affect later continuation.

The first has already appeared in the current closure. Read-back gain $\beta_a$ changes the immediate amount of current enacted through an existing mode.

The second arises because read-back current also enters the coherence tensor:

$$
K^{(j)}_{\mu\nu} =
\zeta_Cj_\mu j_\nu.
$$

Through

$$
K
\longrightarrow
g[K],
$$

recurrent read-back can change the geometry that defines both later current and the continuation operator.

## 7.1 Linear current response and quadratic tensor response

Suppose the system begins near a state with

$$
j_{\ast}=0
$$

and present current has small amplitude $\varepsilon$. Under a regular linear response,

$$
j=O(\varepsilon).
$$

The immediate read-back contribution to current is therefore first order:

$$
\Delta J_{\mathrm{rb}}=O(\varepsilon).
$$

But the structural tensor contribution is second order:

$$
j\otimes j=O(\varepsilon^2).
$$

These estimates compare amplitudes at the same instant. An active response can affect the current at first order while its direct contribution through $j\otimes j$ is of second order. Other changes in $C$ or geometry can already enter at first order.

Once an established read-back current exists,

$$
j_{\ast}\neq0,
$$

a small perturbation gives

$$
\delta(j\otimes j) =
j_{\ast}\otimes\delta j +
\delta j\otimes j_{\ast},
$$

which can transmit a first-order change in the tensor to the metric. Both the size and the sign of the resulting effect on a continuation depend on the constitutive response. The duration of any inscription requires an evolution law and an estimate of persistence after the current changes or ceases.

## 7.2 Read-back gain itself is cultivated

The operator $\mathcal R_M$ depends on the retained state and geometry. Consider a differentiable family on a regular branch with constant $\zeta_C$, transported to a fixed Hilbert space. For the passive self-adjoint candidate, let $q_a$ be a normalized eigenmode with simple isolated eigenvalue

$$
\mathcal R_Mq_a=r_aq_a,
\qquad
\beta_a=\zeta_Cr_a.
$$

The gain derivative is

$$
\boxed{
\dot\beta_a =
\zeta_C
\langle q_a,(D_t\mathcal R_M)q_a\rangle.
}
$$

For a non-normal response, take a simple isolated eigenvalue of algebraic multiplicity one. Let $q_a$ be its right eigenvector and $p_a$ a left eigenvector, normalized by $\langle p_a,q_a\rangle=1$. Differentiating the eigenvalue equation and pairing with $p_a$ gives

$$
\boxed{
\dot\beta_a =
\zeta_C\langle p_a,(D_t\mathcal R_M)q_a\rangle.
}
$$

The distinction between the two eigenvectors matters even for finite-dimensional response matrices (Greenbaum, Li and Overton, 2020). Along a declared differentiable constitutive branch,

$$
D_t\mathcal R_M =
D_{\mathcal T_M}\mathcal R_M[D_t\mathcal T_M] +
D_h\mathcal R_M[\dot h] +
\cdots.
$$

Current redistribution and motion of the retained subspace can change the future gain if they change $\mathcal R_M$ and the derivative has a nonzero matrix element in the indicated eigenvectors. Even a changing operator can leave a particular gain fixed.

A real modal gain may increase under compatible use or decrease during relaxation. Competing participation may redistribute the retained geometry and suppress the old mode. Geometry can also rotate the read-back basis while leaving its eigenvalues fixed.

Kinetic cultivation describes this change in current accessibility. Its rate depends on how quickly the retained inputs and their response evolve.

## 7.3 Structural cultivation moves the continuation spectrum

In the linear reconstruction regime, express the read-back law in the
physical one-form coordinates entering $K$. With the identification of
Section 4.2, its operator is
$\mathcal R_M^{(h)}=\mathsf I_{h\to h_M}^{-1}\mathcal R_M\mathsf I_{h\to h_M}$.
Then

$$
j^{\flat_h}=\mathcal R_M^{(h)}J_C^{\flat_h}.
$$

In a fixed local representation, $D_t\mathcal R_M^{(h)}$ includes the changing
identifications. The product rule gives

$$
\boxed{
D_t j^{\flat_h} =
(D_t\mathcal R_M^{(h)}) J_C^{\flat_h} +
\mathcal R_M^{(h)} D_tJ_C^{\flat_h}.
}
$$

Then

$$
\boxed{
D_t K^{(j)} =
\zeta_C
\left(
(D_tj^{\flat_h})\otimes j^{\flat_h} +
j^{\flat_h}\otimes(D_tj^{\flat_h})
\right).
}
$$

The induced geometry changes through

$$
D_t g =
D_Kg[D_t K],
$$

and the continuation operator changes through

$$
D_t\mathscr H_{\ast} =
D_C\mathscr H_{\ast}[\dot C] +
D_g\mathscr H_{\ast}[D_t g] +
\cdots.
$$

For a simple normalized continuation mode,

$$
\boxed{
\dot\alpha_n =
\langle u_n,(D_t\mathscr H_{\ast})u_n\rangle.
}
$$

Along a reduced branch on which these derivatives exist, a possible route for structural change is

$$
\boxed{
J_C
\longrightarrow
\mathcal T_M
\longrightarrow
\mathcal R_M
\longrightarrow
j
\longrightarrow
K
\longrightarrow
g
\longrightarrow
\mathscr H_{\ast}
\longrightarrow
\lbrace{}\alpha_n\rbrace{}.
}
$$

**Structural cultivation** occurs when present participation changes the local geometry of later continuation. Each arrow requires a nonzero response in the relevant direction for a change to propagate along the entire route.

On the general continuum branch, the derivative of the metric law $g[K]$
is still unspecified. A realization must supply it to determine whether a
given recurrent current hardens, softens, or rotates a continuation mode.

## 7.4 Direction of flow and structural axis are different

The current $j$ changes sign under reversal:

$$
j\longrightarrow-j.
$$

The geometric tensor does not:

$$
(-j)\otimes(-j) =
j\otimes j.
$$

The instantaneous tensor therefore encodes a structural axis. For a response linear in the driving current at fixed retained inputs, reversing that current also reverses $j$. Persistence of the axis after use depends on the retained-state and metric dynamics.

A route used repeatedly in both directions can remain structurally important. Reversing current does not automatically erase the pathway. Weakening generally requires relaxation, redistribution into other modes, change of geometry, or loss of the slow classification.

This distinction is useful far beyond literal paths. It applies wherever recurrent two-way participation forms a relation whose structural significance is not reducible to the direction of one present transfer.

---

# 8. Elastic, Plastic, and Formative Participation

The reconstructed loop permits a classification by how deeply one episode changes later continuation. These are not new primitives and need not form a mandatory sequence.

## Elastic participation

Present activity is modulated by retained formation,

$$
\beta_a\neq0,
$$

but leaves negligible persistent change in the retained and continuation structures:

$$
\Delta\mathcal T_M\approx0,
\qquad
\Delta\beta_a\approx0,
\qquad
\Delta\alpha_n\approx0.
$$

The event closes through the current ecology but relaxes through essentially the same capacity geometry.

## Plastic participation

Present activity writes persistently into retained coherence:

$$
\Delta\mathcal T_M\neq0.
$$

Later kinetic accessibility changes. For example, a tracked gain may satisfy

$$
\Delta\beta_a\neq0,
$$

and structural stiffness may also drift,

$$
\Delta\alpha_n\neq0,
$$

while relevant directions of the tracked equilibrium remain restoring,

$$
\alpha_n>0
$$

at that equilibrium. To classify this as plasticity of the *same* identity, the associated spatial basin must also retain its attraction, invariance, and reflexive closure. Learning, habituation, route reinforcement, sensitization, role stabilization, and forgetting belong here only when a concrete domain mapping supports the relation.

Plasticity need not be permanent. A retained mode can relax, be counter-written, or leave the slow basis.

## Formative participation

A tracked structural mode becomes marginal when its stiffness reaches

$$
\boxed{
\alpha_n=0.
}
$$

At this point the quadratic restoring curvature vanishes along $u_n$. On the conserved-density gradient-flow branch, a stiffness approaching zero from above gives critical slowing under the companion paper's assumptions on the density map and mobility on the relevant spectral subspace.

On that branch, negative constrained curvature gives a linearly growing component for perturbations with a projection onto the unstable dynamical subspace. An exact unperturbed equilibrium remains a solution. If a trajectory leaves its neighborhood, the nonlinear dynamics determine whether that departure leads to a different realization of the same identity, a phase change, relocation, merge, split, or dissolution.

The distinction among the three regimes is therefore one of participatory depth:

$$
\boxed{
\text{elastic: current changes},
}
$$

$$
\boxed{
\text{plastic: later accessibility changes},
}
$$

$$
\boxed{
\text{formative: the organization of possible continuation changes}.
}
$$

---

# 9. Read-Back, Choice, and Spark

The lineage uses several thresholds that become clearer once kinetic gain and structural continuation are separated.

*Seeds of Life* uses the spectral radius of a one-beat temporal feedback operator. In the present reconstruction, the algebraic marginality condition of the frozen constitutive closure is instead

$$
\boxed{
1\in
\mathrm{Spec}
\left(
\zeta_C\mathcal R_M
\right),
}
$$

or equivalently $0\in\mathrm{Spec}(I-\zeta_C\mathcal R_M)$. At this point the frozen constitutive closure becomes marginal or singular. This does not by itself make a current mode temporally self-sustaining; that claim requires a temporal loop equation.

For the passive positive self-adjoint candidate whose leading eigenvalue approaches $+1$, the condition reduces to

$$
\rho(\zeta_C\mathcal R_M)=1.
$$

Without those assumptions, spectral radius one could instead arise from $-1$ or a complex unit-modulus eigenvalue and would not make $I-\zeta_C\mathcal R_M$ singular.

The continuation paper introduces a different threshold:

$$
\boxed{
\alpha_n=0.
}
$$

Here the reduced equilibrium has zero quadratic restoring curvature along one admissible field variation.

The spatial test in the RC spark theorem concerns an interior birth of minima. Consider a smooth family on a fixed compact boundaryless domain, or a family with the relevant critical points confined to a compact interior region and no critical points entering or leaving through its boundary. Nondegenerate critical points continue locally with the same index. For the number of interior minima to change, the family must therefore pass through a point satisfying

$$
\boxed{
\nabla C=0,
\qquad
\det\mathrm{Hess}_x(C)=0.
}
$$

If an interior minimum enters through a boundary, its Hessian can remain positive throughout the crossing. Applying the interior test to an RC basin also requires the model's correspondence between spatial minima and attracting, invariant basins of the current dynamics.

One possible relation among the three events is

$$
\boxed{
\begin{gathered}
\text{read-back closure marginality}
\longrightarrow \text{structural writing}\\
\longrightarrow \text{continuation marginality}
\longrightarrow \text{basin birth, conditionally}.
\end{gathered}
}
$$

The arrows are possible, not compulsory. A habitual current may remain inside one stable identity indefinitely. A structural transition may arise through other terms before read-back gain approaches one. A zero continuation mode may resolve without changing basin count.

Choice remains downstream of finite continuation organization. Where several compatible attractor basins already exist, collapse actualizes one continuation. Read-back can reweight the currents entering those basins and collapse can write the result back into retained geometry. No additional chooser is introduced.

Thus:

$$
\boxed{
\text{read-back changes how possibilities are enacted};
}
$$

$$
\boxed{
\text{cultivation changes what possibilities remain available};
}
$$

$$
\boxed{
\text{collapse makes one finite continuation actual}.
}
$$

---

# 10. What FRC Inherits—and What Its Simplification Removes

Fractal Reflexive Coherence extends the field to

$$
C(x,t;\sigma)
$$

and allows coherence to move across scale. This supplies a stronger language for retained identity that can redistribute among scale slices while a wider continuation tube remains coherent.

In several places, however, FRC identifies

$$
j_\mu=Cv_{C,\mu}=J_{C,\mu}.
$$

Within the present reconstruction, this is the simplifying limit

$$
\mathcal R_M=I
$$

up to coupling normalization: every present coherence current is treated as read-back current.

That identification may be adequate for a scale-transfer derivation in which the distinction is not being studied. It should not be used retroactively as a derivation that ordinary activity and activity-through-retention are always identical.

FRC also provides a second direction in which a trace could persist, through redistribution across scale. A scale-resolved read-back operator would require a separate construction on the position–scale manifold. The candidate in this paper acts on a spatial slice.

---

# 11. A Trace Can Exist Without Being Read

The August 2026 ant-colony companion illustrates the difference between a retained medium and the activity that reuses it. It interprets pheromone deposition and trail following as an instance of this relation. An ant-specific operator or spectrum would require a separate model. [*The Ant Colony as an Ecology of Participation*](https://github.com/urosj/reflexive-coherence-agentic-ecology/blob/main/papers/2026-08-AntColonyAsEcologyOfParticipation.md)

A pheromone trail may remain while no ant traverses it:

$$
C_M^{\mathrm{trail}}\neq0,
\qquad
J_C=0,
\qquad
j=0.
$$

The ecology retains history, but the history is not currently active.

When movement returns,

$$
J_C\neq0,
$$

and has a component on which the retained route geometry gives nonzero response, read-back becomes active in the linear candidate:

$$
j=\mathcal R_MJ_C.
$$

Repeated use can write into the retained sector. Non-use can permit relaxation. Other traffic can redistribute the trace. Changed geometry can make a formerly retained route cease to be a slow or compatible continuation.

The trail example illustrates four conditions for interpreting the candidate in a concrete ecology.

- retained history can exist without present read-back;
- activity can occur without strong support from retained history;
- compatible reuse can change later accessibility;
- a cultivated bias can weaken without undoing the fact that it once formed.

The same distinction can later be tested against role migration, nest architecture, developmental organization, trophallactic circulation, production pathways, resource regimes, and other ecologies. Each mapping requires evidence for what persists, how activity reads it, and how use changes its later effect.

---

# 12. Unfolding, Capacity, and Cultivation

The continuation paper gave the three simultaneous aspects of becoming an initial mathematical form. The read-back reconstruction specifies how they can be related when the constitutive response and write path are active.

## Unfolding

Unfolding is the actual present coherence current:

$$
\boxed{J_C.}
$$

It is what is becoming now through the current geometry.

## Capacity

Capacity has several coupled faces.

The continuation spectrum

$$
\boxed{\lbrace{}\alpha_n\rbrace{}}
$$

describes structural accessibility and resistance.

The relaxation spectrum

$$
\boxed{\lbrace{}\gamma_n\rbrace{}}
$$

describes decay or growth on the conserved-density gradient-flow branch.

The read-back spectrum

$$
\boxed{\lbrace{}\beta_a\rbrace{}}
$$

describes how retained formation supports or inhibits enactment of present current modes in the frozen explicit-current diagnostic.

Finite attractor basins describe nonlinear continuations already formed beyond the local spectrum.

Capacity is therefore not one amount of possibility. It is a formed relation among what can be enacted, what can be structurally accommodated, how quickly it responds, and which finite continuations already exist.

## Cultivation

Cultivation is the participatory change of that capacity:

$$
\boxed{
\left(
D_t\mathcal T_M,
D_t\mathcal R_M,
D_t\mathscr H_{\ast}
\right),
}
$$

or spectrally,

$$
\boxed{
\left(
\dot m_a,
\dot\beta_a,
\dot\alpha_n
\right).
}
$$

When the projected write changes retained formation and the read-back response depends on that change, present activity can alter the conditions encountered by later activity.

The triplet therefore organizes the analytical handoff as

$$
\boxed{
J_C
\longrightarrow
(\mathcal T_M,\mathcal R_M,\mathscr H_{\ast})
\longrightarrow
J_C'.
}
$$

This relation is structural and constitutive bookkeeping, not yet a unified
temporal generator carrying both $\gamma_n$ and $\beta_a$.

Choice is not a fourth layer. It remains the local experience of collapse where several finite continuations are resolved into one unfolding, after which the resulting geometry participates in cultivation.

Read-back makes the meaning of participation exact enough to carry forward:

> **Participation is present activity entering what has been retained, being changed through that relation, and changing the retained conditions of later activity.**

---

# Conclusion: What Remains Returns

The coherence-only reduction did not simply eliminate the fast–slow loop of ROM. It compressed the slow state into coherence and left the return relation unfinished.

[*The Continuation Spectrum*](./2026-08-TheContinuationSpectrum.md) gives a
test for temporal retention around an interior constrained equilibrium. A
perturbation carries a trace over a chosen interval when it excites a mode
that persists on that interval. Both its decay rate and its amplitude matter.

But a slow continuation is not yet participatory merely because it persists.

The developmental derivation in Section 2 shows why $j$ survived the scalar compression: mature RC retained the return current separately from ordinary coherence flux without completing its coherence-only constitutive closure.

The reconstructed class is

$$
\boxed{
 j^\flat =
\mathfrak R_M(\mathcal T_M,h;J_C^\flat),
\qquad
\mathfrak R_M(\cdot;0)=0.
}
$$

At fixed retained input and geometry its partial current response is

$$
\boxed{
\delta j^\flat =
\mathcal R_{M,\ast}\delta J_C^\flat,
}
$$

with a mode-selective one-form operator as one candidate. The modal gain
$\beta_a$ determines the amplification of a current probe. The stiffness $\alpha_n$
measures structural curvature, and $\gamma_n$ measures temporal relaxation
on the conserved-density gradient-flow branch.

With the background field, tensor, and metrics frozen, the response to an
additive probe $\delta\mathbf f$ in the retained one-form space obeys

$$
(I-\zeta_C\mathcal R_{M,\ast})\delta\mathbf J_C =
\delta\mathbf f.
$$

With responsive geometry, local solvability depends on the coupled
constitutive equations. A current-only threshold follows when the auxiliary
linearized equations can be solved for their variations. Measure-valued
continuity gives a separate, exact test for the spatial write

$$
D_t^{\mathrm{vol}}C_M^{(\Delta)} =
-P_M^{(\Delta)}\nabla\cdot J_C +
(\mathcal D_t^{\mathrm{write}}P_M^{(\Delta)})C,
$$

where projected redistribution and motion of the projector can each contribute.
Even a brief write can leave a trace if the change it produces persists over
the interval of interest. Fixed geometry, a fixed cutoff, and a divergence-free current give zero on
the right even when retained structure modulates that current.

Near zero read-back current the direct contribution to flow is first order
in amplitude and the contribution $j\otimes j$ is second order. Around an
established current even the tensor can respond at first order. Predicting
the duration or sign of structural cultivation requires the metric and
evolution laws of the realization.

When a retained trace modulates current, the current writes into retention,
and that change affects a later response, the read/write loop closes:

$$
\boxed{
\begin{gathered}
\text{retained continuation}\longrightarrow\text{modulated current}\\
\longrightarrow\text{lasting write}\longrightarrow\text{changed later response}.
\end{gathered}
}
$$

This gives participation ecology a concrete question for each realization.
Which trace changes present flow, which part of that flow writes into
retention, and what difference does that write make when the trace is next
read?

---

# Appendix A: Source Concordance for Read-Back

Section 2 contains the developmental argument. This appendix records only its source-level inheritance.

| Source | Inherited relation | Change carried forward | Status here |
|---|---|---|---|
| *Reflexive Organism Model* | $\tau_M\dot M=-M+\mathcal F(\bar x,\bar\phi)$; $j^\mu=(\delta S/\delta\nabla_\mu M)\rho_{\mathrm{compat}}$; ant limit $j^\mu=\rho_{\mathrm{trail}}v^\mu$ | Slow-formed structure returns directionally into present activity | Inherited lineage |
| *Seeds of Life* | $\delta\mathbf x(t+\Delta t)=\mathcal F\delta\mathbf x(t)$ and gain $G=\rho(\mathcal F)$ | Read-back becomes mode-selective loop gain | Inherited lineage |
| *Coherence* | $K_{\mu\nu}\supset\zeta_Cj_\mu j_\nu$ while slow state moves into accumulated coherence | Scalar compression is explicit; vector closure remains open | Inherited transition |
| *Reflexive Coherence* | Primitive state $(C,J_C)$; memory as a low spectral component of $C$; $j$ retained in tensor and current law | Produces the mature coherence-only reconstruction problem | Inherited |
| *Fractal Reflexive Coherence* | Some equations identify $j=J_C$ | Supplies a simplifying limit, not a derivation of the general relation | Inherited extension |

---

# Appendix B: Frozen Linear Current Closure

Let $H_1=L^2(\Omega^1(\Sigma),h_M)$, and suppose $\mathcal R_{M,\ast}:H_1\to H_1$ is bounded. Hold $C$, the retained inputs, $h$, $h_M$, and $K$ fixed as in Section 5. Then $\delta\mathbf J_C=\mathsf I_{h_{\ast}\to h_{M,\ast}}\delta J_C^\flat$ and $\delta\mathbf J_0=0$. For an additive probe $\mathbf f\in H_1$ with background value zero, the first-order current equation is

$$
\delta\mathbf J_C =
\delta\mathbf f +
\zeta_C\mathcal R_{M,\ast}\delta\mathbf J_C.
$$

Therefore

$$
(I-\zeta_C\mathcal R_{M,\ast})\delta\mathbf J_C =
\delta\mathbf f.
$$

If

$$
1\notin\mathrm{Spec}(\zeta_C\mathcal R_{M,\ast}),
$$

the operator is invertible. If

$$
\lVert\zeta_C\mathcal R_{M,\ast}\rVert<1,
$$

the inverse is represented by the norm-convergent Neumann series

$$
(I-\zeta_C\mathcal R_{M,\ast})^{-1} =
\sum_{n=0}^{\infty}
(\zeta_C\mathcal R_{M,\ast})^n.
$$

For an eigenmode $\psi_a$ of the self-adjoint candidate,

$$
\mathcal R_{M,\ast}\psi_a=r_a\psi_a,
$$

and

$$
\delta J_a =
\frac{\delta f_a}{1-\zeta_Cr_a}.
$$

The linear closure becomes singular when

$$
\zeta_Cr_a=1.
$$

At this eigenvalue a probe with nonzero component along $\psi_a$ has no solution in the frozen linear model. A zero probe component leaves the response in that direction undetermined. When a smooth constitutive branch allows the retained inputs and metrics to vary, Section 5 gives the corresponding coupled derivative. A bounded inverse of its auxiliary block $E_z$ permits reduction to $I-\mathcal B_{\mathrm{rb},\ast}^{\mathrm{eff}}$.

---

# Appendix C: Moving Retained Projectors

Let $\mathscr S(t)$ be the declared self-adjoint spectral operator on the instantaneous Hilbert space $\mathcal H_t$, with a retained spectral cluster separated by a gap. Choose a unitary transport

$$
U_t:\mathcal H_t\longrightarrow\mathcal H_0
$$

and define

$$
\overline{\mathscr S}(t) =
U_t\mathscr S(t)U_t^{-1}.
$$

For scalar functions, $U_t$ includes the square root of the volume-density ratio. For one-forms, it also transports the changing fiber metric. If $\Gamma$ encloses only the retained cluster, the fixed-space Riesz projector is

$$
\overline P_M(t) =
\frac{1}{2\pi i}
\oint_\Gamma
(z-\overline{\mathscr S}(t))^{-1}dz.
$$

Let

$$
\overline R(z,t) =
(z-\overline{\mathscr S}(t))^{-1}.
$$

Differentiating

$$
(z-\overline{\mathscr S})\overline R=I
$$

gives

$$
\partial_t\overline R =
\overline R
(\partial_t\overline{\mathscr S})
\overline R.
$$

Therefore

$$
\boxed{
\partial_t\overline P_M =
\frac{1}{2\pi i}
\oint_\Gamma
\overline R(z,t)
(\partial_t\overline{\mathscr S})
\overline R(z,t)dz.
}
$$

Returning to the physical Hilbert bundle, define

$$
\boxed{
D_t^{\mathcal H}P_M =
U_t^{-1}
(\partial_t\overline P_M)
U_t.
}
$$

If $\Theta_t=D_t^{\mathrm{vol}}-\nabla_t^{\mathcal H}$ is the scalar volume connection, the derivative entering the field-level write law is

$$
\boxed{
\mathcal D_t^{\mathrm{write}}P_M =
D_t^{\mathcal H}P_M +
[\Theta_t,P_M].
}
$$

For canonical volume transport, $\Theta_t=\theta_h/2$. A change of spectral operator can leave its selected subspace fixed, in which case $D_t^{\mathcal H}P_M=0$. The contour formula holds on intervals where the same isolated cluster represents the selection and the transported resolvent is differentiable. At a sharp cutoff crossing, one must check the new spectral membership before applying the write equation on the next regular interval.

---

# Appendix D: The One-Form Read-Back Candidate

Let

$$
\Delta_1^{(M)} =
d\delta_M+\delta_Md
$$

on current one-forms, with self-adjoint boundary conditions. Suppose

$$
\Delta_1^{(M)}\psi_a =
\nu_a\psi_a.
$$

A bounded mode response defines

$$
\mathcal R_M =
\sum_ar_a|\psi_a\rangle\langle\psi_a|.
$$

The modes are orthonormal in the retained one-form space. Unequal weights within a degenerate Hodge eigenspace require a splitting specified by retained data.

The simplest isotropic candidate is

$$
\mathcal R_M=r_M(\Delta_1^{(M)}).
$$

The operator is bounded when

$$
\sup_a|r_a|<\infty.
$$

If

$$
0\le r_a\le1,
$$

then $\mathcal R_M$ is a positive contraction and the derived compatibility quotient satisfies

$$
0\le
\frac{\langle J,\mathcal R_MJ\rangle}{\langle J,J\rangle}
\le1.
$$

A general RC read-back law may need non-self-adjoint response to represent delay, directed cycling, or non-normal amplification. The Hodge construction is therefore a canonical passive candidate, not a uniqueness result.

---

# Appendix E: Status and Claim Concordance

| Relation | Status | Ground |
|---|---|---|
| $\mathcal S_{\mathrm{coh}}=(C,J_C)$ | Inherited | *Reflexive Coherence* |
| $K=\lambda_CCg+\xi_C\nabla C\nabla C+\zeta_Cjj$ | Inherited | *Coherence*; mature RC |
| $J_C^\mu=g^{\mu\nu}(\lambda_C\nabla_\nu C+\xi_C\nabla^\alpha C K_{\nu\alpha}+\zeta_Cj_\nu)$ | Inherited | *Reflexive Coherence* |
| Explicit fast state, slow memory, and feedback current | Inherited lineage | ROM |
| One-beat feedback operator and spectral radius | Inherited lineage | *Seeds of Life* |
| Memory as a slow spectral component of $C$ | Inherited | *Reflexive Coherence* |
| Continuation stiffness $\alpha_n$ | Inherited from preceding derived paper | Reduced constrained functional; independent of the selected temporal closure |
| Conserved-density transformation $T_{\ast}$ and relaxation rate $\gamma_n$ | Inherited from preceding derived paper | Specific to the assumed conserved-density gradient-flow branch |
| $C_M^{(\Delta)}=P_M^{(\Delta)}C$ | State-level retained field | Instantaneous functional of the declared state, geometry, and cutoff |
| $u_M^{(\mathrm{dyn})}=P_{M,u}\,\delta C$ | Branch-relative analytical object | First variation tangent to the mass constraint. The chosen rate cutoff can select an empty sector. |
| $\mathcal T_M=(C_M^{(\Delta)},u_M^{(\mathrm{dyn})})$ | Bookkeeping tuple | Does not make both entries primitive or globally intrinsic state data |
| $j^\flat=\mathfrak R_M(\mathcal T_M,h;J_C^\flat)$ | Reconstructed class | Lineage and closure contract |
| $\delta j^\flat=\mathcal R_M\,\delta J_C^\flat$ | Partial current response | Retained inputs and geometry are held fixed. The corresponding finite relation assumes linearity in current. |
| Hodge spectral response for $\mathcal R_M$ | Candidate | Canonical covariant one-form construction |
| $\mathbf J_C^{(M)}=h_M^\flat J_C=\mathsf I_{h\to h_M}J_C^\flat$ | Declared bundle identification | Places the physical current in the retained-geometry Hodge space |
| $(I-\zeta_C\mathcal R_{M,\ast})\delta\mathbf J_C=\delta\mathbf f$ | Driven diagnostic | Prescribed probe at fixed field, retained input, tensor, and metrics |
| Current-only threshold $1\in\mathrm{Spec}(\mathcal B_{\mathrm{rb},\ast}^{\mathrm{eff}})$ | Conditional reduction | Requires an invertible auxiliary block in the coupled linearization |
| $D_t^{\mathrm{vol}}C_M^{(\Delta)}=-P_M^{(\Delta)}\nabla\cdot J_C+(\mathcal D_t^{\mathrm{write}}P_M^{(\Delta)})C$ | Derived | Product rule + measure-valued continuity + Hilbert-bundle transport and volume-connection correction |
| Read-back gain $\beta_a=\zeta_Cr_a$ | Frozen modal diagnostic | An additive probe in this eigenmode has susceptibility $1/(1-\beta_a)$ for $\beta_a\ne1$. |
| $1\in\mathrm{Spec}(\zeta_C\mathcal R_M)$ | Diagnostic singularity condition | General frozen constitutive threshold; spectral-radius form requires a positive self-adjoint leading mode |
| Kinetic versus structural cultivation | Amplitude-order distinction at $j_{\ast}=0$ | A lasting change requires a nonzero write that persists and affects later response. |
| Elastic/plastic/formative participation | Interpretive classification | Section 8 |
| Universal reinforcement, universal forgetting, or inevitable spark | Not established | Sign depends on retained and metric closure |
| Exact nonlinear form of $\mathfrak R_M$ | Open | Not fixed by current RC |
| Exact retained projector and cutoff | Open by realization | Spatial split inherited; transformed dynamic refinement available |
| Exact sign of $j\otimes j$ on continuation stiffness | Open | Requires explicit $g[K]$ closure |
| Joint $(C,J_C)$ continuation operator | Open | Needed for general active recurrent identities beyond reduced current branches |
| Markov sufficiency of $(C,J_C,\mathcal T_M,h)$ | Open assumption | Coherence compression intends, but does not prove, complete historical sufficiency |
| Unified generator carrying both $\gamma_n$ and $\beta_a$ | Open | Requires a constitutive closure combining conserved gradient flow with explicit read-back current |

---

# Bibliography

- **Kato, T.** (1995). *Perturbation Theory for Linear Operators* (2nd ed.). Springer.
- **Greenbaum, A., Li, R.-C., & Overton, M. L.** (2020). First-order perturbation theory for eigenvalues and eigenvectors. *SIAM Review*, 62(2), 463–482. [Article and Theorem 1](https://doi.org/10.1137/19M124784X).
- **Schwarz, G.** (1995). *Hodge Decomposition: A Method for Solving Boundary Value Problems*. Springer.
- **Jovanovič, U.** (2025). [*Reflexive Organism Model*](./2025-08-ReflexiveOrganismModel.md).
- **Jovanovič, U.** (2025). [*Seeds of Life*](./2025-11-SeedsOfLife.md).
- **Jovanovič, U.** (2025). [*Coherence in Reflexive Organism Model*](./2025-11-Coherence.md).
- **Jovanovič, U.** (2025). [*Reflexive Coherence*](./2025-11-ReflexiveCoherence.md).
- **Jovanovič, U.** (2025). [*Reflexive Coherence: A Geometric Theory of Identity, Choice, and Abundance*](./2025-11-RC-IdentityChoiceAbundance.md).
- **Jovanovič, U.** (2025). [*Fractal Reflexive Coherence*](./2025-11-FractalReflexiveCoherence.md).
- **Jovanovič, U.** (2026). [*The Continuation Spectrum*](./2026-08-TheContinuationSpectrum.md).
- **Jovanovič, U.** (2026). [*The Ant Colony as an Ecology of Participation*](https://github.com/urosj/reflexive-coherence-agentic-ecology/blob/main/papers/2026-08-AntColonyAsEcologyOfParticipation.md).

[v3-verification]: https://github.com/urosj/graph-reflexive-coherence/blob/89055aec9357b3263c60047f0bf2fa54c7255039/experiments/2026-08-B1-GR-grc9v3-continuation-readback-verification/README.md
[v4-candidate]: https://github.com/urosj/graph-reflexive-coherence/blob/89055aec9357b3263c60047f0bf2fa54c7255039/implementation/investigations/grc9v4-constitutive-design/drafts/2026-11-GRC-V4.md#9-constitutive-family-c-derived-c-sector-hodge-response
[v4-sparks]: https://github.com/urosj/graph-reflexive-coherence/blob/89055aec9357b3263c60047f0bf2fa54c7255039/implementation/phase-9-grcv4/tranche-10/P9-10.6-ReleaseDisposition.md
