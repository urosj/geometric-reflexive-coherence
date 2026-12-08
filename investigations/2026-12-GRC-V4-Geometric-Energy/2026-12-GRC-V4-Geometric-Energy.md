# Geometric energy in GRC-v4

Uroš Jovanovič · December 2026 · Research investigation · [CC BY-SA 4.0](../../LICENSE)

## Abstract

Suppose we know the length of every bond in a graph. Can we tell how much it
costs to hold the two ends of a path one unit apart in value? Two bonds already
give a counterexample. Knowing the Hodge distance between **every pair** of
sites in a connected component, however, determines the cost of every scalar
field on that component. A new question arises when each site has its own
energy allowance. Two ways of assigning the same total cost to the sites
can then give different distances.
We derive both constructions, distinguish the directional readings available
to a scalar field from those available to independent bond values, and follow
one ordinary GRC-v4 beat on a three-site path. The current leaves the wiring
intact and changes what the next geometry charges for the very same contrast.
[Worked example and code](example/README.md)

## 1. A contrast on two bonds

Take three sites in a line, $0\to1\to2$. Put a number at each site. Call
these numbers $f_0,f_1,f_2$ and require $f_0-f_2=1$. We are free to choose
the middle value. What choice makes that unit contrast cheapest?

Let $g_1=f_0-f_1$ and $g_2=f_1-f_2$. With unit cost on each bond, the
energy is $g_1^2+g_2^2$. The contrast fixes $g_1+g_2=1$, so spreading it
evenly gives the minimum $1/2$. For instance, take $f=(1/2,0,-1/2)$. The
word **energy** here means the structural quadratic cost of a **test field**.
We can try any middle value on the same snapshot. The physical resource $C$
at each vertex keeps its value during this calculation.

On a finite graph let $B$ be the vertex-by-edge incidence matrix, with $+1$
at the tail and $-1$ at the head. Then $g=B^\top f$ lists all the bond
differences with their signs. Fix an admitted GRC-v4 state, including its
reference, boundary conditions, and the stage at which its profile supplies
the symmetric positive-definite edge form $H$, the structural Hodge. The
graph-local support of this form keeps separate components independent. We
use the normalization

$$
E_H(f)=g^\top H g=f^\top L f,\qquad L=BHB^\top .
$$

An off-diagonal entry of $H$ makes the cost on two bonds depend on their
differences together. For the path above, take
$H_t=\left(\begin{smallmatrix}1&t\\t&1\end{smallmatrix}\right)$ with
$t=1/1024$ or $-1/1024$. These two choices lie in the signed-carrier domain
examined in the distance paper. The cross term in the energy is $2t g_1g_2$.
Writing $g_1=1/2+x$ and $g_2=1/2-x$ gives

$$
E_{H_t}(f)=\frac{1+t}{2}+2(1-t)x^2.
$$

Both cases have their minimum at $x=0$. Changing the sign of $t$ changes
that cost from $1025/2048$ to $1023/2048$. The two adjacent Hodge lengths are each
$1/\sqrt{1-t^2}$ in both cases. Someone given only the lengths of the
occupied bonds would see exactly the same path. The missing measurement
is the **direct** Hodge distance from 0 to 2. Its square is $2/(1+t)$,
the reciprocal of the minimum we just computed. [Distance paper, what the path lengths leave out](../2026-12-GRC-V4-Distances/2026-12-GRC-V4-Distances.md#what-the-path-lengths-leave-out) · [Structural Hodge in GRC-v4, §6](../../substrates/2026-11-GRC-V4/04-07-resource-and-geometry.md#6-structural-geometry-hodge-typing-and-mobility)

## 2. What the full distance table determines

Why does a reciprocal appear? The Hodge distance $d_H(i,j)$ is the largest
difference $|f_i-f_j|$ achievable at total energy at most one. Doubling a
field doubles its contrast and quadruples its energy. Scaling a field that
achieves the largest contrast back to a **unit** contrast therefore gives

$$
\min_{f_i-f_j=1} E_H(f)=\frac{1}{d_H(i,j)^2}.
$$

This holds for distinct sites in a connected component. Between components
one can set different constants at zero energy. At a single site it is
impossible to impose a difference from itself. The distinctions matter when
solving for the minimizing field. [Variational definition and proof](../2026-12-GRC-V4-Distances/2026-12-GRC-V4-Distances.md#2-geometric-distance-from-the-structural-hodge)

**Recovering the scalar energy.** Work in one component of $n$ sites. Let
$K=L^+$ be the inverse on fields of mean zero and zero on constants. Given
the complete table $R_{ij}=d_H(i,j)^2$, we can recover $K$. With $e_i$ the
coordinate vector at site $i$ and $\mathbf1$ the vector of ones,

$$
R_{ij}=(e_i-e_j)^\top K(e_i-e_j)=K_{ii}+K_{jj}-2K_{ij}.
$$

Subtract the row and column means and add back the overall mean. This
operation cancels the first two terms. Each row and column of $K$ already
sums to zero, so the last term survives intact. In matrix form, with
$P=I-\mathbf1\mathbf1^\top/n$,

$$
K=-\tfrac12 P R P,\qquad L=K^+ .
$$

Hence all the direct distances determine $E_H(f)$ for **every** scalar field.
Apply the construction separately to disconnected components. It uses every
entry of $R$, including pairs with no direct bond.

**Several contrasts at once.** Suppose we want the values at $u$ and $v$
relative to a third site $w$. Put $T=[e_u-e_w,\ e_v-e_w]$. The two requested
contrasts form the vector $y=T^\top f$. The same reconstruction gives their
joint cost. More generally, if the columns of $T$ are independent and each
sums to zero on every component, set $G=T^\top K T$. Then

$$
f_{\min}=KTG^{-1}y,\qquad
\min_{T^\top f=y}E_H(f)=y^\top G^{-1}y .
$$

Indeed $T^\top f_{\min}=y$ and $Lf_{\min}=TG^{-1}y$. Adding any field
with zero prescribed contrasts adds only its own nonnegative energy, since
the cross term vanishes. For dependent columns, first check whether the
prescribed contrasts are consistent. The formula then uses $G^+$ on the
attainable outputs. An inconsistent prescription has no minimizing field.

For three distinct sites in one component, the diagonal entries of $G$
are $R_{uw}$ and $R_{vw}$. The cross term is
$(R_{uw}+R_{vw}-R_{uv})/2$. These are exactly the entries of the Gram
matrix of a triangle with the three direct Hodge lengths as sides.
Interpolating a scalar field affinely on this triangle gives a squared
gradient cost $y^\top G^{-1}y$. That gives the triangle an energy
interpretation. Assigning it a physical area or interface would take
additional data.

**What even the full table misses.** Orient three bonds around a triangle.
The edge vector $c=(1,1,1)^\top$ has $Bc=0$ because the flow entering each
vertex equals the flow leaving it. Adding $tcc^\top$ to the edge form leaves
$BHB^\top$ untouched. Every scalar probe and every direct vertex distance
therefore gives the same answer, even though a probe along the edge cycle
can distinguish the two forms. This example will matter again when we ask
where a cost is borne.

## 3. Where the energy is assigned

With one bond of unit cost, a unit contrast costs one. How much of that cost
belongs to the site at either end? The global answer permits an equal split
or a split of $1/4$ and $3/4$. Give **each site** an energy allowance of one.
For an endpoint contrast $a$, the equally divided costs are $a^2/2$ at each
end, so $a^2$ can reach 2. With the unequal split the more heavily charged
end reaches its allowance when $3a^2/4=1$. The largest squared contrast is
now $4/3$. The full distance table and total energy are identical in the
two cases. The additional choice was the local allocation.

To make this definition on a larger graph, the **star** of a site $v$ is
the set of its incident bonds. Let $R_v$ restrict an edge vector to that
star. Give that star a symmetric positive-semidefinite cost matrix $H_v$,
so every local cost is nonnegative. The blocks must assemble to $H$ as follows.

$$
H=\sum_v R_v^\top H_v R_v,\qquad
E_v(f)=(R_vB^\top f)^\top H_v(R_vB^\top f).
$$

It follows that $E_H(f)=\sum_v E_v(f)$. For positive allowances $\mu_v$,
the **local-gradient distance** is the largest contrast respecting **all**
the local allowances. Equivalently, prescribe a unit contrast. For each
field, find the site using the largest fraction of its allowance, then
minimize that fraction over the fields. This gives

$$
d_{\mathrm{loc}}(i,j)=\sup_{E_v(f)\leq\mu_v\ \forall v}|f_i-f_j|,
\qquad
\frac{1}{d_{\mathrm{loc}}(i,j)^2}
=\min_{f_i-f_j=1}\max_v\frac{E_v(f)}{\mu_v}.
$$

The second identity follows by rescaling, just as in §2, for distinct
sites within a component. A field with total energy at most the smallest
allowance fits at every site. Conversely, a field satisfying every local
constraint has total energy at most the sum of the allowances. Writing
these bounds for that component gives

$$
\sqrt{\min_v\mu_v}\,d_H(i,j)
\ \leq\ d_{\mathrm{loc}}(i,j)\
\leq\ \sqrt{\sum_v\mu_v}\,d_H(i,j).
$$

These bounds separate distinct sites and keep the distance finite. The same
set of fields is available for every pair, so the ordinary triangle inequality
for field differences gives one for $d_{\mathrm{loc}}$. After fixing an
additive constant, the bounded total-energy ball is compact, so the maximum
is attained. Independent constants give infinite separation across components.
The allowances are measurement choices, including at a site with zero resource.
If a profile already assigns costs to sites, its assignment supplies the
local blocks. Choosing a different allocation defines a different measurement.

**How the examples divide a cost.** For the *equal-star allocation*, divide
each matrix entry $H_{ee'}$ equally among the distinct sites incident to both
bonds. An ordinary diagonal entry is halved between its endpoints. A pair
of bonds meeting at only one site gives its entire cross term to that site.
A loop has one distinct endpoint site and two endpoint slots. Two parallel
bonds have two shared sites. This counting convention assembles the correct
global form whenever its nonzero entries have a shared star.

Local positivity needs a check of its own. In the signed persistent-carrier
examples $H=I+Z/2$, with $\lVert Z\rVert_F\leq 1/64$. Each nonempty
reference block contributes at least $I/2$. Restricting the perturbation to
a star and dividing its entries by positive overlap counts can only reduce
its Frobenius norm. Each local block therefore has smallest eigenvalue at
least $1/2-1/128=63/128$. For a different reference or larger perturbation
the local blocks need their own positivity argument.

## 4. A cycle that changes local distance

Return to the triangle of §2 with $H_t=I+tcc^\top$. Keep the equal-star
rule and all three allowances fixed at one. As $t$ increases from zero to
$1/1024$, the global form increases in positive-semidefinite order. The
direct distances stay fixed. What happens to the largest contrast that
fits at every vertex?

Fix $f_0-f_1=1$. We can subtract a constant and write
$f=(1/2,-1/2,x)$. Each two-bond star has diagonal entries $(1+t)/2$ and
off-diagonal entry $t$. Substituting its two signed bond differences gives
the following average of the costs at sites 0 and 1.

$$
\frac{E_0(f)+E_1(f)}2=\frac{5-3t}{8}+\frac{1+t}{2}\,x^2.
$$

At least one site must pay this much. At $x=0$ the two endpoint costs tie,
and the third site pays only $(1+3t)/4$. For $|t|\leq 1/1024$ the third
cost is smaller, so the lower bound is attained. The unit-contrast calculation
therefore gives

$$
d_{\mathrm{loc}}(0,1)^2=\frac{8}{5-3t},\qquad
d_H(0,1)^2=\frac23 .
$$

The local distance **increases** for positive $t$. Each star receives only
half the diagonal change and all the cross term. Its increment consequently
has one negative eigenvalue, even though the full increment is positive
semidefinite. If **each local block** increases in positive-semidefinite
order with fixed allowances, its constraint only gets tighter and the local
distance can only decrease or stay fixed. Strict decrease requires a check
of which site limits the contrast. For instance, on the single bond of §3,
increase the smaller share from $1/4$ to $1/4+1/1024$ while keeping the
other site's coefficient at $3/4$. The second site still limits the squared
contrast to $4/3$. These comparisons change the structural input by hand.
The next one uses a change produced by the graph itself.

## 5. One beat on a three-site path

Use the path from §1, with ports 1 at each end of the first bond and ports
2 and 1 at the ends of the second. The middle site thus uses two distinct
slots. Set the physical resources to $C=(9/4,2,7/4)$, the initial carrier
to zero, and the reference weights to one. In Candidate C with a persistent
carrier (PC), this gives $H=I$ for the incoming read. Below, $f$ continues
to denote a scalar **test field**. We write $\xi$ for the **edge signal**
called the current flat in the substrate paper. Only the latter writes
the carrier. [Nine-port graph and slot convention](../../substrates/2026-11-GRC-V4/appendix-a-nine-port-specialization.md#a2-port-labeled-graph) · [Candidate C equations](../../substrates/2026-11-GRC-V4/appendix-h-spark-certificates.md#h41-candidate-c-read-at-fixed-h)

**From the resource field to the current.** The selected site law is the same at
every vertex. Its local potential has minima at resources 1 and 3, allowing
the profile to sustain nonuniform stationary patterns. Differentiating
$V(c)=((c-2)^2-1)^2/4$ gives the slope $s(c)=(c-2)^3-(c-2)$.
The baseline potential combines neighbor
differences, weighted by $1/64$, with the negative local slope. At site 0,
the only neighbor has resource 2, so the neighbor term is $(9/4-2)/64=1/256$.
Here $s(9/4)=-15/64$. The site potentials are consequently
$(61/256,0,-61/256)$. Both oriented bonds see the same potential difference.

The profile converts a potential difference into baseline current by a factor
$-1/1024$, giving $j_0=-61/262144$ on each bond. The neighbor weight
$1/64$ and the mobility $1/1024$ come from the selected V4 profile.
Reusing them lets us compare geometries under the same current law.
The filtered edge vector
$y$ solves $(3I/4+B^\top B)y=j_0\mathbf1$ here. The quarter comes from the
product of the two half-strength Read-Back gains. Subtracting that quarter
of the feedback from the identity leaves $3/4$ in the solve. On this path,
$B^\top B$ has diagonal entries 2 and off-diagonal entries $-1$, so it
maps $(1,1)^\top$ to itself. For the equal components of $y$ the solve
therefore reduces to division by $3/4+1=7/4$. We can now track the two
quantities the read produces.

| Quantity on either bond | How it is computed | Where it goes |
| --- | --- | --- |
| Total current $J=-61/229376$ | Baseline plus one quarter of the filtered value | Updates resources by $C^+=C-32BJ$ |
| Current flat $\xi_e=q=-61/917504$ | One half of the filtered value, at $H=I$ | Writes the geometry for the next read |

The duration 32 is the selected beat of this profile. The two negative
currents increase the stock at site 0 by $61/7168$ and decrease it at site
2 by the same amount. The middle site has equal incoming and outgoing
currents. The result is $(16189/7168,2,12483/7168)$ with total resource
still 6. [How one beat moves resource](../2026-12-GRC-V4-Distances/2026-12-GRC-V4-Distances.md#how-one-beat-moves-resource)

**From the read to the next geometry.** Both bonds have two endpoints,
and the two bonds share one site. Their endpoint overlap counts therefore
give the matrix with diagonal 2 and off-diagonal 1 below. The profile's
source weights that matrix by the flat on each bond and divides by four.
Over one beat the initially empty carrier takes up the fraction
$1-e^{-32/32}=1-e^{-1}$ of this source. The next Hodge adds half the
carrier to the identity. Together these choices give

$$
H_{\mathrm{next}}=
 I+k\begin{pmatrix}2&1\\1&2\end{pmatrix},
\qquad k=\frac{(1-e^{-1})q^2}{8}>0 .
$$

The source is positive semidefinite with trace $q^2<1/64$, so the updated
carrier stays within its prescribed bound. The resource is in $[0,4]^3$,
the flat obeys $|q|<1/32$, and the unit path's nonconstant Laplacian
eigenvalues, 1 and 3, remain above the selector cutoff $1/64$ under this
positive increment. These are checks on this fixed-graph ordinary beat.
[Geometry source and carrier rule, Appendix H](../../substrates/2026-11-GRC-V4/appendix-h-spark-certificates.md#h4-constitutive-mechanism-and-the-exact-fixed-geometry-reads)

**Repeat the same unit-contrast measurement.** Let $g_1+g_2=1$ as before.
Under the equal-star rule, the middle site pays
$(g_1^2+g_2^2)/2+k(g_1+g_2)^2$. Its least possible cost is $1/4+k$,
achieved at $g_1=g_2=1/2$. Each end then pays only $1/8+k/4$, so the
middle site is indeed the limiting one. For the **total** energy at the same
field, the two differences point along the eigenvector $(1,1)^\top$ of
$H_{\mathrm{next}}$, with eigenvalue $1+3k$. The orthogonal difference
mode only adds positive cost, so this field also minimizes total energy.

| Measurement between the ends | Incoming $H=I$ | At the next read |
| --- | ---: | ---: |
| Least total energy for unit contrast | $1/2$ | $(1+3k)/2$ |
| Least possible maximum site cost for unit contrast | $1/4$ | $1/4+k$ |
| Squared global distance $d_H^2$ | $2$ | $2/(1+3k)$ |
| Squared local distance $d_{\mathrm{loc}}^2$ | $4$ | $4/(1+4k)$ |

Both distances become strictly smaller. The wiring and the unit contrast
are the same at both reads. It is the system's own current that changed
the cost of sustaining that contrast. On the preceding paper's fifteen-site
example, the local source increments establish that local distances cannot
increase. Here the middle-site calculation lets us prove a strict decrease.
[Run the worked example](example/README.md)

## 6. Which row readings a scalar field can realize

A nine-port site groups its occupied slots into three rows. Each row reports
a weighted average of signed differences on its bonds. The row reads the
neighbor's value minus the site's own value. Since $B^\top f$ records tail
minus head, the tail contributes with a minus sign and the head with a plus sign. An
empty row reads zero. Write $Q_v$ for the map that takes local bond values
to these three readings, using the weights and orientation at the specified
stage. The examples below use unit weights. [Nine-port row rule, Appendix A.4](../../substrates/2026-11-GRC-V4/appendix-a-nine-port-specialization.md#a4-fixed-row-basis-differential-backend)

Consider two sites joined by **two parallel bonds**, both oriented from 0
to 1. They occupy port 1 in the first row and port 4 in the second row at
each end. At site 0, independent bond values $(z_1,z_2)$ give the readings
$(-z_1,-z_2,0)$. To produce $(1,-1,0)$ choose $z=(-1,1)$. With
$H=I$ the equal split assigns $H_0=I/2$ to this site, so the local cost is
$(1^2+1^2)/2=1$.

Now try to produce the same reading with one number at each site. Both
bonds see the same difference $f_0-f_1$. With two scalar values we can
never make one of those bonds read $+1$ and the other $-1$. Even when the
output is feasible, the two costs can differ. The output $(1,1,0)$ costs
one at site 0 and two over the full graph. The second site's allocation is
also charged when a scalar field realizes the contrast.

The general formulas follow from minimizing a quadratic form subject to a
linear constraint as in §2. Let $A_v=Q_v R_v B^\top$, the map from a
vertex field to its row readings. For a prescribed reading $y$,

$$
\begin{aligned}
q_{\mathrm{edge}}(y)
 &=\min_{Q_v z=y}z^\top H_v z
   =y^\top(Q_v H_v^{-1}Q_v^\top)^+y,
   && y\in\operatorname{ran}Q_v,\quad H_v\succ0,\\
q_{\mathrm{scalar}}(y)
 &=\min_{A_v f=y}E_H(f)
   =y^\top(A_v K A_v^\top)^+y,
   && y\in\operatorname{ran}A_v .
\end{aligned}
$$

Here $\operatorname{ran}$ denotes all outputs the indicated map can produce.
For the edge formula, write $M=Q_vH_v^{-1}Q_v^\top$. On the specified
range, $z=H_v^{-1}Q_v^\top M^+y$ realizes the output, and adding a vector
in $\ker Q_v$ can only increase its cost. The scalar formula follows by the
same argument on the mean-zero subspace. Every scalar realization supplies
a feasible local bond vector, and its total energy covers the local cost,
so $q_{\mathrm{edge}}\leq q_{\mathrm{scalar}}$ on the scalar range.
A pseudoinverse applied to the unattainable $(1,-1,0)$ in the parallel-bond
example would silently discard the very part of the reading we wanted.
Feasibility must be checked first.

## 7. Checking the path with reconstructed geometry

The calculation in §5 used a carrier stored from one beat to the next.
Two other Candidate C profiles reconstruct the geometry at the start of
each beat. They let us ask whether the same change in energy cost occurs
when the geometry is obtained in a different way.

For a proposed edge flat $\xi=(\xi_1,\xi_2)$, define the geometry
$\mathcal G(\xi)$ by adding half the star source to the unit reference. On
the path its entries are

$$
\mathcal G(\xi)=I+\frac18
\begin{pmatrix}2\xi_1^2&\xi_1\xi_2\\
                \xi_1\xi_2&2\xi_2^2\end{pmatrix}.
$$

The coefficient is the source's quarter times the geometry's half. The
diagonal factors of two count the two endpoints of each bond. Write $F_C(\xi)$
for the flat returned by reading the resource $C$ at $\mathcal G(\xi)$.
Both variants use the same physical read. They differ in **which geometry
supplies the current for the resource update**.

| Profile | At the incoming resource $C$ | At the new resource $C^+$ |
| --- | --- | --- |
| Coupled implicit (CI) | Find the flat $\xi$ satisfying $F_C(\xi)=\xi$. The geometry and the flat it produces agree. | Solve the same equation at $C^+$. |
| Operator split (OS) | Read once at $I$ to predict $\xi_p=F_C(0)$. Read again at $\mathcal G(\xi_p)$, still using the original $C$. Use this second current for the resource update. | Start a fresh predictor at $C^+$ and use its geometry. |

For $C=(9/4,2,7/4)$ the two components of each relevant flat agree by
symmetry. Both profiles therefore use the geometry from §5,
$I+k\left(\begin{smallmatrix}2&1\\1&2\end{smallmatrix}\right)$,
now with $k=q^2/8$ for the CI root or OS predictor. The magnitude of $q$
increases at the next resource of each profile, so the two squared distances
in §5 decrease in each case. The appendix establishes the root and the
split error bounds, and explains why $|q|$ grows on this particular beat.
The CI equation selects a slightly different incoming geometry from the
OS predictor even at identical resources.

A uniform-resource control makes the scope particularly clear. With
$C=(2,2,2)$ the potential differences and the currents vanish. Both
profiles give $H=I$ at both reads, leaving $d_H^2=2$ and
$d_{\mathrm{loc}}^2=4$. The executable check also covers the reflected
input $(7/4,2,9/4)$ and an asymmetric input $(17/8,33/16,29/16)$,
with independent interval bounds on the latter's two distances. These are
eight one-beat cases and sixteen measured stages. Each measures the
geometry actually consumed by that profile. [Profile definitions, Appendix H.5](../../substrates/2026-11-GRC-V4/appendix-h-spark-certificates.md#h5-the-five-complete-ordinary-maps) · [Reconstruction controls](example/README.md)

## 8. What carries forward

On each connected component, the complete direct-distance table is enough
to reconstruct scalar energy.
To ask *where* the cost is borne, retain the allocation and the site
allowances. To ask *which directional reading* is possible, also retain
the bond identities, the row map, and whether the probe must come from a
scalar field. Each of these distinctions has an example small enough to
check by hand.

They also locate the next question about interfaces. A triangle of anchor
sites can be given an intrinsic geometry, and a row can report a directional
difference. To decide whether two free ports touch, one would still have to
assign them geometric supports and specify when the supports are compatible.
Creating a bond would additionally require a rule for changing the graph.
The measurements here apply at named stages on fixed topology. Claims about
physical length or energy per unit volume would also require calibration and
a measure. The next investigation uses this triangle to follow two free
ports through their first contact on a three-site path. [Interfaces and contact in GRC9v4](../2026-12-GRC-V4-Interface-Contact/2026-12-GRC-V4-Interface-Contact.md)

This edition draws on the November 2026 investigation *Energy geometry in
GRCV4*. Its fixed-graph results concern structural test-field energy.
The companion includes the path calculation, allocation and row
counterexamples, and reconstructed-profile controls in standard-library
Python. [Reproduce the calculations](example/README.md)

## Appendix. Bounds for the reconstructed read

A small numerical residual at one proposed geometry cannot by itself rule
out a second solution. The following bounds explain why an interval around a
computed CI solution suffices here, and why the OS corrector meets its
prescribed tolerance. They are for this three-site path, with
$3/2\le C_i\le5/2$, $\lVert B^\top C\rVert_\infty\le1/2$, and the full
two-dimensional flat ball $\lVert\xi\rVert_\infty\le r=1/32$. Vector norms
below are maximum absolute entries and matrix infinity norms are maximum
absolute row sums.

Put $A=B^\top B$, $d=B^\top C$, $H=\mathcal G(\xi)$, and
$\eta=1/1024$. In bond coordinates the Candidate C read at fixed $H$ is

$$
j_0=-\eta\big(AHd/64-B^\top s(C)\big),\quad
y=(3I/4+HA)^{-1}j_0,\quad
J=j_0+y/4,\quad F_C(\xi)=H^{-1}y/2.
$$

These equations retain $H$ in both the potential difference and the mapping
from $y$ to the flat. At $H=I$ they reduce to the read used in §5.

**Existence and geometry error.** From the explicit two-by-two generator,
$\lVert H-I\rVert_\infty\le u=3r^2/8$ and the norm of its derivative
with respect to $\xi$ is at most $3r/4$. At $H=I$ the filter satisfies
$\lVert(3I/4+A)^{-1}\rVert_\infty=4/7$. Before inversion, the changes
in the two matrices are $H-I$ and $(H-I)A$. Their norms are at most $u$
and $3u$ because $\lVert A\rVert_\infty=3$. The geometric-series bounds are
$\alpha=1/(1-u)$ for $\lVert H^{-1}\rVert_\infty$ and
$\beta=4/(7-12u)$ for $\lVert(3I/4+HA)^{-1}\rVert_\infty$.

The site law obeys $|s'(c)|\le1$ throughout the resource interval. Thus
both $d$ and $B^\top s(C)$ have norm at most $d_{\max}=1/2$. Define
$b_0=\eta d_{\max}(1+3(1+u)/64)$ and $Y=\beta b_0$. These bound the
baseline current and filtered output, respectively. Using the product
rule and $D(H^{-1})[U]=-H^{-1}UH^{-1}$ in the last display gives

$$
\lVert F_C\rVert_\infty\le \alpha Y/2 < 1/5000,\qquad
\lVert D F_C\rVert_\infty\le
\frac{\alpha}{2}
\left[\beta\left(\frac{3\eta d_{\max}}{64}+3Y\right)+\alpha Y\right]
\frac{3r}{4}<1/50000 .
$$

The first bound puts the image inside the flat ball. The second is a
Lipschitz constant below one on the whole ball, including flats with
unequal components. The contraction theorem gives existence and uniqueness
there. For a proposed flat inside the ball, divide its residual norm by
$1-\ell$, where $\ell$ is the Lipschitz bound just obtained. The result
bounds its distance to the true root. When the next resource is known
through an interval, the companion bounds the residual over that entire
interval and uses the same $\ell<1/50000$.

For OS, write $\xi_c=F_C(\xi_p)$ for the corrector flat. Then
$\lVert\xi_c-\xi_p\rVert_\infty\le \lVert\xi_p\rVert_\infty/50000$.
Both flats have norm below $1/5000$. Using the generator derivative on
this smaller ball bounds the **spectral norm** of the geometry discrepancy
by $3/(5\cdot10^{12})<10^{-11}$ (the discrepancy is symmetric, so the row-sum
bound suffices). This checks the required tolerance for the two actual
reads. The bounds apply at each read whose input lies within the stated
domain. The calculation below checks the next input explicitly.

**Why the symmetric beat changes both distances.** On
$C=(2+\delta,2,2-\delta)$, the read preserves equal flat components.
For equal input components $q$, let $h_s=1+3q^2/8$ be the Hodge eigenvalue
on $(1,1)^\top$. Substitution gives the same expression for each
component of the returned flat.

$$
F_\delta(q)=-\frac{\delta(1-\delta^2+h_s/64)}
 {2048\, h_s(3/4+h_s)} .
$$

The CI flat solves $q=F_\delta(q)$. OS uses $q_p=F_\delta(0)$ to
generate its consumed geometry. For $0<\delta\le1/2$ the magnitude on the
right increases with $\delta$ at fixed $h_s$ and decreases with $h_s$ at
fixed $\delta$. The first sign follows from $1-3\delta^2+h_s/64>0$.
For the second, the numerator of the derivative of
$(1-\delta^2+h/64)/(h(3/4+h))$ is
$-(1-\delta^2)(3/4+2h)-h^2/64<0$. Since $h_s$ increases with $|q|$,
the unique CI root grows in magnitude with $\delta$. The explicit formula
for the OS predictor gives the same dependence.

At $\delta=1/4$ the two equal bond currents are negative in each profile.
Thus $\delta^+=\delta-32J_1>\delta$. The bounds above give
$\delta^+\le1/4+32(b_0+Y/4)<1/2$, so the next resource still lies in the
stated domain. Reconstructing there increases $k$ relative to the incoming
stage for that same profile. The two formulas from §5 establish strict
contraction over this beat. At $\delta=0$ the calculation instead gives the
stationary control. [Executable interval bounds](example/verify_c_reconstructions.py)
