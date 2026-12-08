# Geometric, functional, and operational distance in GRC-v4

Uroš Jovanovič · December 2026 · Research investigation · [CC BY-SA 4.0](../../LICENSE)

## Abstract

From one site on a nine-port graph, which of two other sites is closer? The
geometry of the graph gives one answer, the current carried by its edges gives
the opposite answer, and a timed perturbation depends on where the compensating
resource came from. We construct all three measurements on the same finite
Graph Reflexive Coherence V4 (GRC-v4) system. The structural Hodge induces a
metric on vertices and a second metric along occupied edges. Accumulated
current induces a path metric on the edges that carried resource during a
specified window. Operational separation measures the first sampled response
to a charge-preserving intervention. An exact one-beat example exhibits the
reversal in geometric and functional ordering. Redistributing the same total
resource uniformly leaves the initial geometry intact, eliminates background
current, and changes which responses are detected. [Worked example and code](example/README.md)

## 1. Three questions about the same graph

Imagine two routes out of a site. One is short according to the graph's
geometry. The other carries more resource during the next step. If we move a
little resource to the starting site, where will a change first be detectable?
Each question calls for a different observation.

| Question | What the observer needs | What the answer measures |
| --- | --- | --- |
| How far apart are two sites in the current structure? | One snapshot of the graph and its structural Hodge | Geometric distance, either directly or along occupied edges |
| How strongly were they connected by flow? | The total current on each edge throughout a declared window | Functional path cost, lower along edges with greater throughput |
| How soon does a change at the source register at the target? | Two admitted initial states, an evolution rule, a clock, and a detection threshold | Time to a sampled response, or the end of observation without a detection |

The earlier RC distance investigation posed these questions for a graph derived
from coherence support. Here the starting point is an existing finite GRC-v4
graph. Each occupied edge has an identity, an orientation for recording
current, and, in the nine-port realization, a numbered slot at each end. A live
vertex can carry zero resource. The substrate supplies the geometry and
evolution of these objects. The observer chooses a window, an intervention,
and what counts as a response. [Earlier distance construction, §§10.3–10.4](../2026-01-RC-Distance-v4.md#103-edge-weights-intrinsic-length-vs-operational-time) · [GRC-v4 structural geometry, §6](../../substrates/2026-11-GRC-V4/04-07-resource-and-geometry.md#6-structural-geometry-hodge-typing-and-mobility)

## 2. Geometric distance from the structural Hodge

Fix a finite graph with closed boundary, oriented vertex–edge incidence matrix
$B$, and a state admitted by a specified V4 profile. Fix also the stage at
which the profile supplies its symmetric positive-definite edge form
$H=H_{1,\mathrm{form}}$, the **structural Hodge**. This choice matters in a
system whose own activity changes its geometry. For example, the persistent
carrier (PC) profile reads geometry from the incoming carrier. The carrier
written during this beat supplies geometry for the next read.

For a scalar test field $f$ on the vertices, $B^\top f$ lists its edge
differences. The structural cost of those differences is

$$
\mathcal E_H(f)=(B^\top f)^\top H(B^\top f)=f^\top L_H f,
\qquad L_H=BHB^\top.
$$

**Proposition.** On each connected component the largest endpoint contrast
at unit cost defines a metric. With $b_{ij}=e_i-e_j$ and $L_H^+$ the
Moore–Penrose pseudoinverse,

$$
d_H(i,j)=\sup_{\mathcal E_H(f)\leq 1}\lvert f_i-f_j\rvert
=\sqrt{b_{ij}^\top L_H^+ b_{ij}}.
$$

For any demand $b$ summing to zero on each component, the dual identity is

$$
b^\top L_H^+ b=\min_{Bz=b}z^\top H^{-1}z.
$$

**Proof.** Positivity of $H$ gives $\ker L_H=\ker B^\top$, the fields constant
on each component. On their orthogonal complement Cauchy–Schwarz gives the
supremum, with equality along $L_H^+ b_{ij}$ for distinct endpoints. Thus
$d_H$ is the Euclidean distance between the images of $e_i$ and $e_j$ under
$(L_H^+)^{1/2}$, which separates distinct vertices in a component. For the
dual identity take $z_0=HB^\top L_H^+ b$. It has $Bz_0=b$. Every other
feasible chain is $z_0+c$ with $Bc=0$, so its extra cost is
$c^\top H^{-1}c\geq 0$. Across components independent constant shifts make
the contrast unbounded. We assign distance $+\infty$ there and zero from any
vertex to itself, including an isolated vertex. $\square$

The minimizing chain is an analytic probe. To measure a cost along physical
bonds, assign each occupied non-loop edge $e=\{u,v\}$ length
$\ell_e=d_H(u,v)$ and minimize over paths of those edges:

$$
D_G(i,j)=\min_{\gamma:i\leadsto j}\sum_{e\in\gamma}\ell_e.
$$

Positive lengths give a path metric on each component. The triangle inequality
for $d_H$ gives $d_H\leq D_G$, with equality on each occupied non-loop edge.
A two-edge path with $H=I$ makes the distinction visible by hand. A unit chain
between its ends carries one unit on each edge, so its dual cost is two and
$d_H=\sqrt{2}$. The two adjacent lengths are each one, so walking the path
costs $D_G=2$. Giving each edge an interval of its assigned length realizes
$D_G$ as an ordinary metric-graph distance.

### What the path lengths leave out

Off-diagonal entries of $H$ can change the cost of a contrast across two
edges while preserving both adjacent lengths. On a consistently oriented
three-vertex path, put $a=1/1024$ and consider

$$
H_{\pm}=\begin{pmatrix}1&\pm a\\ \pm a&1\end{pmatrix}.
$$

Both choices give adjacent squared distances $1/(1-a^2)$ and hence the same
$D_G$. The unique unit chain between the ends is $(1,1)^\top$. Its cost
gives end-to-end $d_H^2=2/(1\pm a)$, different in the two cases. For the
minus sign this exceeds the sum of the adjacent squared distances. Taking
the square root in the metric definition matters. Both matrices occur in
the admitted small signed-carrier neighborhood of the Candidate C persistent
carrier profile. Even knowing all vertex distances leaves some edge geometry
undetermined. Adding $cc^\top$ to $H$ leaves $BHB^\top$ unchanged whenever
$Bc=0$ and the resulting form is admitted. [Exact geometric checks](example/README.md)

Changes in geometry on a fixed graph also admit an exact comparison. Write
$L_{\pm}=BH_{\pm}B^\top$, $q_{\pm}=B^\top L_{\pm}^+ b$, and
$R_{\pm}=b^\top L_{\pm}^+ b$ for a fixed component-balanced demand. The
difference-of-inverses identity on the complement of the constant modes gives

$$
R_+-R_-=-q_+^\top(H_+-H_-)q_-.
$$

If the change in $H$ is positive semidefinite, the minimum-chain formula
shows that $d_H$ can only decrease or stay fixed. The same holds for $D_G$
because every occupied-edge cost obeys that bound. The sign of an actual
change is a question about the profile and state.

## 3. Functional distance from observed current

Take a window of committed ordinary beats on a fixed graph. For beat $k$ use
its duration $h_k>0$ and the **total current** $J_k$ used to update vertex
resources. Choose a positive reference quantity of resource $Q_{\mathrm{ref}}$.
The accumulated throughput and inverse-throughput cost of edge $e$ are

$$
a_e=\frac{1}{Q_{\mathrm{ref}}}\sum_k h_k\lvert (J_k)_e\rvert,
\qquad
w_e=\begin{cases}1/a_e,&a_e>0,\\+\infty,&a_e=0.\end{cases}
$$

Define $D_F(i,j)$ as the minimum sum of these costs along occupied paths.
This dimensionless distance is a metric on each component of the
positive-throughput graph. Each retained cost is positive, reversing a path
preserves it, and concatenation gives the triangle inequality. Between
components $D_F=+\infty$.

The measurement counts each parallel edge separately. For example, two
parallel bonds of throughput $a$ each give a minimum cost $1/a$ between
their endpoints. Pooling their throughput first would give $1/(2a)$.
A positive floor on throughput would also change the measurement. Here a
zero-throughput edge has infinite cost throughout. With $Q_{\mathrm{ref}}$
fixed, extending the window can lower a cost simply by accumulating more
activity. The absolute value also discards direction and temporal order. A
low-cost path records where flow occurred during that window.

## 4. Operational separation from a sampled response

Start two copies of the same complete profile. The reference starts at $X_0$.
The other starts at an admitted state $\widetilde X_0$ obtained by a declared
intervention. Choose a target observable $O_j$ with the same initial value in
both copies, then evolve both on the same ordinary beat schedule. At elapsed
time $t_n=\sum_{k<n}h_k$ measure

$$
r_{ij}(n)=\frac{\lvert O_j(\widetilde X_n)-O_j(X_n)\rvert}{s_\epsilon},
\qquad
\tau_{\mathcal P}(i\to j)=\inf\{t_n:r_{ij}(n)\geq\theta\}.
$$

Here $s_\epsilon>0$ has the observable's units. The protocol $\mathcal P$
specifies the intervention, normalization, target, threshold $\theta>0$,
sampling clock, and horizon. A crossing at the first post-beat sample gives
that sampled time. An uninterrupted observation ending at $T$ without a
crossing is **right-censored at $T$**. An inadmissible intervention makes the
comparison undefined. Inferring an infinite time would require an admitted
continuation for arbitrarily large times with no crossing. Different sources
start different evolutions, so concatenating paths supplies no triangle
inequality for this observable.

## 5. Worked example on one nine-port graph

The starting graph has fifteen sites and sixteen occupied edges. Site $r$
has a single neighbor $p$. From $p$ there are bonds to $n_1,n_5,n_9$.
Each $n_i$ also bonds to one of three satellites in cyclic order
$s_1,s_2,s_3,s_1,\ldots$. The three satellites each bond to the central
site $o$. These are the target bonds of the published nine-port expansion.
Use its reset-origin Candidate C state with a persistent carrier, total
resource 21, zero resource at $o$, and zero incoming carrier. The structural
Hodge for the first read is therefore $H=I$. Both published port assignments
give this incidence. [Target graph and resource transfer](../../substrates/2026-11-GRC-V4/appendix-h-spark-certificates.md#h7-exact-source-expansion-and-state-transfer) · [Exact starting resources](../../substrates/2026-11-GRC-V4/appendix-h-spark-certificates.md#h131-first-eight-realizations)

For this state the first read and resource update reduce to the following
equations, with $s(c)=(c-2)^3-(c-2)$ applied at each vertex:

$$
\begin{aligned}
\Phi &= BB^\top C/64-s(C), & j_0 &= -B^\top\Phi/1024,\\
y &= (3I/4+B^\top B)^{-1}j_0, & J &= j_0+y/4,\\
C^+ &= C-32BJ. &&
\end{aligned}
$$

Thus one solve supplies $J$ for the functional measurement and $C^+$ for the
response measurement. The geometry columns below use the incoming $H$. The
accompanying calculation solves the read independently in vertex and edge
coordinates, verifies charge and the one-beat resource and carrier bounds,
and checks the reported shortest paths by enumerating simple paths from $r$.
[Candidate C read](../../substrates/2026-11-GRC-V4/appendix-h-spark-certificates.md#h41-candidate-c-read-at-fixed-h) · [Worked example](example/README.md)

For $D_F$ use one beat of duration 32, $Q_{\mathrm{ref}}=21$, and zero floor.
For the response, transfer $\epsilon=1/1024$ from $p$ to the source site
$i$ at time zero. Measure $O_j=C_j$ outside the two altered sites. Divide
the absolute response by $\epsilon$ and test it against $\theta=1/64$ at the
end of the beat. Both evolutions conserve total resource. The numbers below
are rounded for reading. The comparisons use exact rational values and
integer-certified square-root bounds.

| Target from $r$ | Hodge distance $d_H$ | Occupied path $D_G$ | Inverse throughput $D_F$ | Normalized response | Sampled result |
| --- | ---: | ---: | ---: | ---: | --- |
| $n_1$ | 1.333333 | 1.881917 | 4733.128 | 0.0249539 | Detected at 32 |
| $n_2$ | 1.763834 | 3.763834 | 4490.532 | 0.0000372181 | Censored at 32 |
| $n_3$ | 1.763834 | 3.763834 | 2641.746 | 0.0000372181 | Censored at 32 |

**Which site is closer?** From $r$, geometry ranks $n_1$ ahead of $n_3$.
Throughput ranks $n_3$ ahead of $n_1$. With resource moved from $p$ to $r$,
the response at $n_1$ crosses the threshold in the first beat and the one at
$n_3$ stays below it. The complete scan with $r$ as source also detects
$n_5$ and $n_9$. The comparison concerns rankings within each column. The
two geometric distances carry units of inverse square-root Hodge, the
throughput cost is dimensionless, and the response time uses the beat clock.

**Does the direction belong to the pair?** With $p$ as reservoir, moving
resource to $n_2$ gives a normalized response of about $0.027236$ at $r$,
above threshold. Moving it to $r$ gives only $0.0000372181$ at $n_2$.
Now take the same amount from $s_2$ instead. The responses are about
$0.000108839$ and $0.0350539$ respectively, reversing the detected direction.
Ten other admissible common reservoirs yield no crossing in either direction.
The remaining site $o$ cannot supply the debit. With $p$ held fixed, the
original directional result persists throughout $0<\epsilon\leq 1/64$.
It is a property of the specified intervention and state.

**What if the geometry stays the same and the current changes?** Set the
resource at every site to $21/15$, retaining the graph, $H=I$, zero carrier,
and clock. The uniform state is a fixed point with $J=0$. Both geometric
distances keep their values. Every off-diagonal functional distance becomes
infinite under the chosen convention. All 182 eligible source–target pairs
with reservoir $p$ still give a nonzero response to a perturbation. None
reaches $1/64$ in the first beat, compared with 67 crossings in the original
state. Geometry alone consequently determines neither the functional
distance nor the threshold-crossing relation.

## 6. What these distances can tell us

There is a measurable feedback from activity to geometry even on this fixed
graph. In the nonuniform example $d_H(r,n_2)^2$ starts at $28/9$. During
the beat the profile writes a carrier from its current flat $f=y/2$. Let
$N$ be the entrywise absolute value of $B$ and $F=\operatorname{diag}(f)$.
The next pre-read uses the Hodge

$$
H_{\mathrm{next}}=I+\frac{1-e^{-1}}{2}\,\frac{F N^\top N F}{4}.
$$

The increment is positive semidefinite. For the pair $r,n_2$ it has a
strictly positive quadratic form on the edge differences of the original
unit-demand solution. The squared distance decreases by an amount strictly
between $7.29\times10^{-8}$ and $7.54\times10^{-8}$. This calculation uses
the carrier writer and bounds its exponential factor. It illustrates the
distinction between measuring the incoming structure and measuring the
structure left by the same beat. [Exact one-beat geometry check](example/verify_exact_examples.py)

In the nine-port chart a free slot has a vertex anchor. Pulling $d_H$ back
to slots assigns zero distance to two slots on the same vertex. Whether two
slots can form a bond requires an additional contact rule. Likewise, using
a distance across a split requires a declared correspondence between the
old and new sites. The results here concern fixed-topology observations.
Identifying a graph distance with a continuum length would require a
discretization and calibration argument.

The structural and path-metric results hold for any admitted finite state
satisfying their hypotheses. The observed rankings and detection times
belong to the specified Candidate C state, window, and intervention. The
November 2026 investigation *Geometric operational and functional distances
in GRCV4* supplies the constructions and exact comparisons for this edition.
The companion includes its worked example, uniform control, and reservoir
and threshold checks in standard-library Python. [Reproduce the calculations](example/README.md)
