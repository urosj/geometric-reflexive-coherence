# Interfaces and contact in GRC9v4

Uroš Jovanovič · December 2026 · Research investigation · [CC BY-SA 4.0](../../LICENSE)

## Abstract

Can two existing bonds bring free ports at their outer ends into contact?
We study one mechanism in GRC9v4. The bonds lead to a common neighbor,
and the distances among the three sites determine a triangle. In that
triangle we assign each outer site’s chosen free port the boundary its
region shares with the neighbor’s region. On a three-site path, one
ordinary beat brings those boundaries into contact even as every pair
of sites grows farther apart.
With the same initial geometry and a uniform resource, the gap approaches
zero and stays positive at every finite beat. A third state has exact
contact and no stored material available to fund a bond under the
carrier-extraction rule. Together these cases distinguish a geometric
opportunity for a topology change from the event that would carry it out.
[Worked example and code](example/README.md)

## 1. Can ports meet while sites move apart?

Pick any two sites $u$ and $v$ in one connected component. Their Hodge
distance measures how different a scalar field can make their values under
a unit energy budget. Now suppose $u$ has two free ports. Whichever port
we point to, the distance from $u$ to $v$ is the same. What in the wiring
could tell us where a particular port on $u$ might meet one on $v$?

Take the path $u\to w\to v$ from the energy paper. Each of its two bonds
occupies a numbered port at each end. We choose this path because the
existing bonds give us two things to work with. At each outer site, the
bond to $w$ identifies a row in which to look for a compatible free port.
The common neighbor $w$ also supplies a third corner. Draw the triangle
whose sides are the three pairwise Hodge distances. Its shape comes
entirely from the graph's own measurements.
The third side represents the direct *measurement* between $u$ and $v$.
The graph still has two bonds. [Distance from the structural Hodge](../2026-12-GRC-V4-Distances/2026-12-GRC-V4-Distances.md#2-geometric-distance-from-the-structural-hodge) · [The triangle and its energy](../2026-12-GRC-V4-Geometric-Energy/2026-12-GRC-V4-Geometric-Energy.md#2-what-the-full-distance-table-determines)

Now give each corner the part of the triangle closest to it. A point tied
for nearest belongs to every region in that tie. For this paper we
assign the free port on $u$ the boundary
shared by $u$ and $w$. We assign the free port on $v$ the boundary shared
by $v$ and $w$. These boundaries are the two **interface supports**. For a
compatible pair of ports, we say they are **in contact** when the supports
have a point in common. Section 3 gives the port rule used in the example.

![Three triangles with the two interface segments highlighted. In the first they stop at different points of the base. In the second they meet at its midpoint. In the third they meet inside.](example/contact-faces.png)\
*Figure 1. The solid and dashed segments are the two interfaces. The
middle corner $w$ owns the points nearer to it than to either endpoint.
The three drawings illustrate triangle shapes. The changes produced by
the actual beat in §4 are much smaller.*

On the unit path, the two short sides have length one and the long side
has length $\sqrt2$. The angle at $w$ is a right angle. In a right
triangle the midpoint of the long side is equidistant from all three
corners. You can already locate the contact in the middle panel by hand.
If the angle at $w$ opens a little, the two boundaries hit the long side
in different places. If it closes a little, they meet in the interior.
What changes in an ordinary beat is the graph's own geometry. The worked
example will start with the first outcome and end with the third.

## 2. Where two interfaces meet

Fix three distinct sites in one connected component and the stage at which
the graph supplies its geometry. Write $R_{ij}=d_H(i,j)^2$ for the squared
direct Hodge distance. To decide which panel of Figure 1 applies, compute

$$
A=R_{uw},\qquad B=R_{vw},\qquad c=\frac{A+B-R_{uv}}{2}.
$$

Why these three numbers? Take $w$ as the origin of the drawing. Call the
vectors from $w$ to $u$ and $v$ respectively $r$ and $s$. Their squared
lengths are $A$ and $B$. The third side has squared length
$\lVert r-s\rVert^2=A+B-2\langle r,s\rangle$. Thus $c$ is the inner
product of the two arms. Its sign tells us whether the angle at $w$ is
acute, right, or obtuse. The inner products at the other two corners are
$A-c$ and $B-c$.

On a larger graph these are still the distances in the **whole component**.
With oriented vertex-by-edge incidence $\mathsf B$ and structural edge form
$H$, set $L=\mathsf BH\mathsf B^\top$ and let $K=L^+$ be its inverse on
mean-zero fields, extended by zero on constants. In vertex coordinates
$r=e_u-e_w$ and $s=e_v-e_w$. The inner products are taken with $K$. Two
independent differences on the same component give a positive-definite
Gram matrix

$$
G=\begin{pmatrix}A&c\\c&B\end{pmatrix},\qquad D=AB-c^2>0.
$$

This recovers the triangle directly from the energy paper. The choice of
which regions belong to free ports is a further piece of the model. The
other sites of the component help set the distances. The three selected
anchors compete for the points of *this* triangle.

**The contact test.** Any point shared by both interfaces must be equally
far from all three corners. In an ordinary triangle that is its
circumcenter. It lies inside or on the triangle precisely when all three
angles are at most a right angle. The necessary and sufficient test for the
two closed supports to intersect is therefore

$$
0\le c\le\min(A,B).
$$

The upper bound matters. A positive $c$ says the angle at $w$ is acute.
An obtuse angle at $u$ or $v$ can still take one of the proposed interfaces
out of the triangle altogether.

| Geometry | What the two supports do |
| --- | --- |
| $c<0$ | Two segments stop short of one another. Each has a closest point on side $uv$. |
| $c=0$ | The two segments meet at the midpoint of $uv$. |
| $0<c<\min(A,B)$ | The two segments meet inside the triangle. |
| $c=\min(A,B)>0$ | One support has shrunk to a point. The other still contains it. |
| $c>\min(A,B)$ | One support is empty. There is no pair of points on which to measure a gap. |

**How to find the point or the gap.** Write a point as $p=xr+ys$ with
$x,y\ge0$ and $x+y\le1$. A point tied between $u$ and $w$ satisfies
$\lVert p-r\rVert^2=\lVert p\rVert^2$, hence $Ax+cy=A/2$. For that
point to belong to their shared face, $v$ must be at least as far away,
which gives $cx+By\le B/2$. Interchange the two arms for the second
face. Solving both tie equations gives

$$
x_*=\frac{B(A-c)}{2D},\qquad
y_*=\frac{A(B-c)}{2D},\qquad
1-x_*-y_*=\frac{c(A+B-2c)}{2D}.
$$

All three coordinates must be nonnegative. Since $A+B-2c=R_{uv}>0$,
these signs give the contact test above, including the boundary equalities.
The companion independently clips each tie line to the triangle and to
the third-owner inequality. That also distinguishes a point face from an
empty one. [Exact face checks](example/README.md)

When $c<0$, the closest ends of the segments lie on $uv$. Parametrize
that side by $p=xr+(1-x)s$. Substituting in the two tie equations gives
$x=(A-2c)/(2(A-c))$ on the first interface and $x=B/(2(B-c))$ on the
second. The difference of these fractions, multiplied by the side length
$\sqrt{R_{uv}}$, gives

$$
\operatorname{gap}=\frac{(-c)R_{uv}^{3/2}}{2(A-c)(B-c)} .
$$

One can check that this measures the *minimum* by moving either endpoint
back along its permitted segment. At this pair both one-sided derivatives
of squared separation are positive, and squared separation is convex in
the two segment positions. Appendix A gives the derivatives. A positive
gap can be very small. Rounding it to zero would change the contact
decision.

## 3. Which free ports can use these interfaces?

The nine-port chart gives each site three rows of three slots. On our path
let the first bond occupy $(u,1)$ and $(w,1)$ and the second occupy
$(w,2)$ and $(v,1)$. Slots 2 and 3 at each outer site are free. Which
ones may use the boundaries we just constructed? [Nine-port chart and occupied slots](../../substrates/2026-11-GRC-V4/appendix-a-nine-port-specialization.md#a2-port-labeled-graph)

For the examples we choose this rule. Take two occupied bonds with a common
middle site and distinct outer sites that have no bond between them. Choose
a slot label that is free at both outer sites. At **each** outer site the
slot must be in the same row as its existing bond to the middle site.
The site reads resource differences separately for each row, so a new bond
in that slot would contribute to the same local directional reading as the
existing bond.
The record of the two occupied bonds, the middle site, and the proposed
free pair is called a **donor assembly**. The word *donor* identifies
where to construct the supports. Whether it has anything to contribute to
a birth is a separate calculation in §6.

With this rule $(u,2)$ can meet $(v,2)$, and $(u,3)$ can meet $(v,3)$.
Pairing $(u,2)$ with $(v,3)$ would also use two free slots in the right
rows. Our requirement of a common label excludes that pair. Both rules can
be evaluated from the port data. Choosing a rule specifies which question
the geometry should answer. The two bonds at the middle site may occupy
different rows.

Consider a chain of four sites, $a\to b\to c\to d$. This rule can test
compatible free ports on $a$ and $c$ through their common neighbor $b$.
The distance from $a$ to $d$ is just as well defined, but the rule leaves
their ports untested because they share no neighbor. We can ask a broader
question by letting each outer site use an occupied bond of its own.
Appendix B works through this choice on the same chain, including what
it predicts when the endpoints are many bonds apart.
[Contact without a common neighbor](#appendix-b-contact-without-a-common-neighbor)

A catalogue for this policy is finite. At a site with all nine ports
occupied there are at most $\binom{9}{2}=36$ pairs of donor bonds. The
existing bond already uses one of the three slots in the required row at
each outer site, leaving at most two common labels per arm pair. The bound
is therefore 72 records per middle site on a simple loop-free graph.
Two records can compete for the same slot.

**Why keep the donor in the record?** On a four-site cycle, the two
opposite sites can choose the same pair of free slots through either of
two middle sites. Both resulting triangles measure their shared side with
the same $K$. Yet the two donor sites compete in different triangles.
At the midpoint of that side, the two outer sites can tie for nearest in
one triangle while the other triangle assigns the midpoint to its middle
site alone. To see how that can happen, compare the squared distances
from the midpoint to the donor and to an outer site. Their difference is
$c$ for the triangle with that donor. On the example cycle this difference
is positive for one donor and negative for the other. The companion checks
both signs using one common graph and edge form. [Four-site example and port catalogue](example/README.md)

## 4. One beat that brings the interfaces into contact

Keep the same two bonds and follow the compatible pair of free slots
$(u,2)$ and $(v,2)$. In Candidate C with a persistent carrier, the state
retains a symmetric matrix $Z$ from one beat to the next. With unit
references the structural edge form is $H=I+Z/2$. Start from

$$
C=(3+2^{-10},\,3,\,3-2^{-10}),\qquad
Z=\begin{pmatrix}2^{-12}&-2^{-50}\\-2^{-50}&2^{-12}\end{pmatrix}.
$$

Why these values? The three resources are almost equal. Their slight
imbalance produces a small current. The diagonal of $Z$ stores more
history than this quiet beat can renew, while the tiny negative cross
term starts the two faces just on the separated side of the contact test.
This makes it possible to see two distinct effects of the same update.

**What determines contact on this path?** The unit flow from $u$ to $w$
uses only the first bond. The unit flow from $v$ to $w$ runs backward
along the second. In the chosen orientation their edge coordinates are
$(1,0)$ and $(0,-1)$. Their inner products with the inverse edge form
$H^{-1}$ give the three entries of $G$. On this particular graph,

$$
G=\frac{1}{\det H}
\begin{pmatrix}H_{22}&H_{12}\\H_{12}&H_{11}\end{pmatrix},
\qquad c=\frac{H_{12}}{\det H}.
$$

The sign of the cross term thus decides on which side of $c=0$ we
start. The positive diagonals are close to one and $H_{12}=-2^{-51}$,
so $c<0$ and both faces are present with a positive gap. On a larger
graph other routes could carry part of either unit flow. Section 2's
whole-component calculation is needed there.

**What writes the next geometry?** First carry out an ordinary read at the
incoming resource and geometry. The total current $J$ moves the resource.
The read also gives a signed edge signal $\xi$ called the *current flat*.
Both its entries are positive and lie between $540\times10^{-9}$ and
$542\times10^{-9}$ in this state. Appendix A shows how the check obtains
them. The persistent writer combines the old carrier with a source $S$
formed from this incoming signal.

$$
S=\frac14
\begin{pmatrix}2\xi_1^2&\xi_1\xi_2\\
                \xi_1\xi_2&2\xi_2^2\end{pmatrix},\qquad
Z_{\rm next}=\rho Z+(1-\rho)S,\qquad \rho=e^{-1}.
$$

Each diagonal counts the two endpoints of a bond. The cross term counts
the one site shared by the two bonds. The quarter is the selected
profile's source weight. Its beat duration and carrier relaxation time
are both 32, so the fraction of old history that survives is
$e^{-32/32}=e^{-1}$. These are the same coefficients used in the energy
paper. [How one beat writes geometry](../2026-12-GRC-V4-Geometric-Energy/2026-12-GRC-V4-Geometric-Energy.md#5-one-beat-on-a-three-site-path) · [V4 ordinary maps](../../substrates/2026-11-GRC-V4/appendix-h-spark-certificates.md#h5-the-five-complete-ordinary-maps)

The new contribution to the cross term is positive. Is it large enough
to overcome what survives of the negative entry? Using $0.36<\rho<0.38$
and the lower bound on each flat gives

$$
(Z_{\rm next})_{12}>
-0.38\,2^{-50}+0.62\,(540\times10^{-9})^2/4>0.
$$

At the next read, $H_{\rm next}=I+Z_{\rm next}/2$. Its off-diagonal entry
is now positive and smaller than either diagonal. The three angle tests
are strict, so the supports meet **inside** the triangle. The resource
update stays in the admitted range and conserves its total of nine.
Both outer slots are still free.

**Why do all three distances increase?** In this state the diagonal
memory that decays is much larger than the source diagonal written back.
More precisely, $Z-S$ is positive definite. The old carrier's smallest
eigenvalue is $2^{-12}-2^{-50}$, whereas the largest eigenvalue of $S$
is at most $3(542\times10^{-9})^2/4$ by its maximum absolute row sum.
Consequently $H_{\rm next}$ is strictly smaller than $H$ as a quadratic
form. On this path the flow serving any pair of distinct sites is unique.
Its squared Hodge distance is that flow's cost under $H^{-1}$. Inversion
reverses the strict ordering, so **each** of the three squared distances
increases. For example, the squared distance between the outer sites
rises from about $1.999755889$ to $1.999910190$. The change in triangle
shape is enough for the two faces to meet. [Reproduce the two sign checks](example/README.md)

**A gap that closes only in the limit.** Keep exactly the same initial
carrier and set all resources to 3. Every potential difference, current,
and flat then vanishes. The writer simply gives $Z_n=\rho^nZ_0$ after $n$
beats. Its negative cross term stays negative at every finite $n$, hence
$c_n<0$ and the gap stays positive. In the limit $H_n$ approaches $I$,
and the gap formula in §2 tends to zero. A tolerance that declares a small
gap to be contact would eventually report a meeting in this quiet control.

## 5. Contact with reconstructed geometry

Can contact also arise when the system reconstructs its geometry at the
start of each beat? Two other Candidate C profiles use a pair of edge
signals $\xi$ to generate

$$
\mathcal G(\xi)=I+\frac18
\begin{pmatrix}2\xi_1^2&\xi_1\xi_2\\
                \xi_1\xi_2&2\xi_2^2\end{pmatrix}.
$$

The eighth is the same quarter-strength source followed by the half-strength
contribution to $H$. Here the geometry is reconstructed without a stored
$Z$. On the isolated path $c=\xi_1\xi_2/(8\det\mathcal G(\xi))$.
The two signals having opposite signs gives separation. With the small
signals in this example, a change to equal signs gives interior contact.

The **coupled implicit** profile (CI) uses an edge signal that agrees
with the read at the geometry it generates. The **operator split** profile
(OS) reads first at $I$ to predict the signal, then reads again at the
predicted geometry, at the same resource. That second read supplies the
transport current. For each profile we measure the geometry used to
compute that current. After updating the resource we reconstruct the same
stage again. [The two reads in the energy paper](../2026-12-GRC-V4-Geometric-Energy/2026-12-GRC-V4-Geometric-Energy.md#7-checking-the-path-with-reconstructed-geometry)

Use the same wiring with the asymmetric resource
$C=(3+7/4096,\,3-6/4096,\,3-1/4096)$. The following intervals enclose the
geometry-generating signals for **each** profile. All entries in the two
signal columns are in units of $10^{-10}$.

| Stage | First bond | Second bond | Result |
| --- | ---: | ---: | --- |
| Geometry used for the incoming beat | $(11000,11010)$ | $(-167,-166)$ | Separated |
| Corresponding geometry at the new resource | $(9520,9540)$ | $(535,537)$ | Interior contact |

The second signal changes sign. In each profile the new three-site
resource state admits another ordinary read.
The reflected input also reaches contact in one beat. An input with a
symmetric excess at the middle site stays separated over the checked beat,
and the uniform input gives exact boundary contact at both stages. The
calculation uses interval bounds small enough to certify the signs.
Appendix A gives the domain on which the implicit solution exists and the
two-pass error is controlled. [Run the reconstruction checks](example/README.md)

## 6. What a new bond would require

Return to the unit path. Give every site resource 3 and set $Z=0$. Now
$(A,B,c)=(1,1,0)$ *exactly*. The two compatible free ports touch at the
midpoint of $uv$. How much stored carrier material could this assembly
supply to a proposed bond?

In a formation law that draws from positive-semidefinite carrier history,
a positive debit of amount $a$ in a nonzero donor direction $q$ is available
only if $Z-aqq^\top$ remains positive semidefinite. With $Z=0$, evaluate
the remainder on $q$ itself. Its value is $-a(q^\top q)^2$, negative for
every $a>0$. Thus the available debit under this rule is **zero**. This
control starts in exact contact. The quiet control in §4 starts with stored
history and never reaches contact in any finite number of beats.

This leaves a precise task for a formation law. It must say which
assemblies may act, how they fund a proposal, how competing proposals can
use a shared slot or shared material, and when the system commits to one.
The successor must give the new bond two actual ports, assign its
reference and history under the chosen profile, and admit the next
ordinary read. That is the point at which the new wiring can change where
current flows. The next paper works through a contact that can fund a bond.
Starting from the same state, it follows the next beat once with the new
bond and once with the ports still free. [From contact to bond formation in GRC9v4](../2026-12-GRC-V4-Bond-Formation/2026-12-GRC-V4-Bond-Formation.md)

There is one geometric result we can already carry across such an event.
Suppose an independently admitted change increases $L$ by $tbb^\top$,
where $t>0$ and $b=e_u-e_v$ connects this assembly's own two endpoints.
Appendix A shows that the two geometric faces of this triangle still
intersect if they intersected before. If the change actually puts a bond
in the two free slots, those slots are now occupied and their assembly
leaves the catalogue. The remaining free pairs must be evaluated using
the updated component geometry.

The common-neighbor construction distills the November 2026 investigation
*Interface supports, compatibility and literal contact in GRCV4*. Appendix B
develops a separate proposal for this edition. The companion reproduces the
examples for both policies using exact or bounded arithmetic.
[Worked example and source notes](example/README.md)

## Appendix A. Calculations behind the contact checks

**The separated gap.** Call the two closest candidates on side $uv$ in §2
$P$ and $Q$, on the $uw$ and $vw$ faces respectively. The other ends of
those segments lie at the arm midpoints $P_0=(1/2,0)$ and $Q_0=(0,1/2)$.
Writing $P-Q=\delta(1,-1)$ gives
$\delta=(-c)R_{uv}/(2(A-c)(B-c))>0$. Move the first point toward $P_0$
while keeping $Q$ still, or the second toward $Q_0$ while keeping $P$
still. The two derivatives of half the squared separation are

$$
\langle P-Q,P_0-P\rangle_G=\frac{\delta D}{2(A-c)},\qquad
-\langle P-Q,Q_0-Q\rangle_G=\frac{\delta D}{2(B-c)}.
$$

Both are positive. All feasible motions from this pair are nonnegative
combinations of the two, and the objective is a convex quadratic. This
proves the closest-point claim. For two nonempty closed faces the minimum
is attained because the triangle is compact. In particular a zero minimum
really does supply a point of contact.

**The read at fixed geometry.** Orient both edges from $u$ toward $v$ and
give the tail of each edge the $+1$ incidence sign. Let $d=\mathsf B^\top C$
list the two resource drops and put $M=\mathsf B^\top\mathsf B$. The selected
two-well site potential has slope $s(z)=(z-2)^3-(z-2)$. The neighbor
weight $1/64$ sets the contribution of the spatial variation to potential.
The mobility $1/1024$ converts its signed difference into baseline current.
In edge coordinates the read is

$$
\begin{aligned}
j_0&=-\frac1{1024}\left(\frac{MHd}{64}-\mathsf B^\top s(C)\right),\\
(3I/4+HM)y&=j_0,\qquad J=j_0+y/4,\qquad \xi=H^{-1}y/2,\\
C_{\rm next}&=C-32\mathsf BJ .
\end{aligned}
$$

The solve accounts for feedback during the same beat. Two half-strength
gains return one quarter of $y$ to the baseline, leaving $3I/4$ on the
left after substitution. The total current transports resource for 32
time units. Lowering the half-strength read with $H^{-1}$ supplies the
edge signal that the geometry rule uses. Evaluating these equations at
the rational input of §4 gives the two flat bounds quoted there.
The first post-beat resource is approximately
$(3.0009072583,\,3.0000001907,\,2.9990925510)$. Its sum is exactly nine
since the columns of $\mathsf B$ sum to zero. The initial carrier and its
source are positive semidefinite. Their convex combination has trace
below $1/64$, and $H\ge I$ keeps the nonconstant scalar eigenvalues at
least at the reference gap of one. The companion bounds $e^{-1}$ between
successive partial sums of its alternating series and checks the resource
and flat again at the next read. [Candidate C at fixed geometry, §H.4.1](../../substrates/2026-11-GRC-V4/appendix-h-spark-certificates.md#h41-candidate-c-read-at-fixed-h) · [Derivation of the site law and current](../2026-12-GRC-V4-Distances/2026-12-GRC-V4-Distances.md#how-one-beat-moves-resource)

**Bounds for the reconstructed reads.** Section 5 uses the resource range
$47/16\le C_i\le49/16$ with $\lVert\mathsf B^\top C\rVert_\infty\le1/16$.
Take both flat coordinates in the closed ball
$\lVert\xi\rVert_\infty\le r=1/32$. The resource is now near 3, so we
must recompute the energy paper's bounds for the slope on this interval.
For $s'(z)=3(z-2)^2-1$ its largest absolute value there is $611/256$.
The resulting bound on $\mathsf B^\top s(C)$ enters the first line of the
fixed read above.

For clarity, let $F_C(\xi)$ be the flat produced by that read at
$H=\mathcal G(\xi)$. Put $u_0=3r^2/8$, the largest absolute row sum
allowed for $H-I$. Use the maximum absolute row sum for matrix norms.
Here $\lVert M\rVert_\infty=3$ and $\lVert(3I/4+M)^{-1}\rVert_\infty=4/7$.
On the ball,
$\alpha=1/(1-u_0)$ bounds the norm of $H^{-1}$ and
$\beta=4/(7-12u_0)$ bounds the inverse in the filter. They follow by
perturbing the two matrices about $H=I$. Define $d_m=1/16$,
$\eta=1/1024$, and
$Y=\beta\eta d_m(611/256+3(1+u_0)/64)$, an upper bound on
$\lVert y\rVert_\infty$. Differentiating the filter and $H^{-1}y/2$ gives

$$
\begin{aligned}
\lVert F_C(\xi)\rVert_\infty
 &\le \alpha Y/2 < 1/20000,\\
\lVert DF_C(\xi)\rVert_\infty
 &\le \frac{\alpha}{2}
 \left[\beta\left(3\eta d_m/64+3Y\right)+\alpha Y\right]\frac{3r}{4}
 < 1/250000.
\end{aligned}
$$

Here $3r/4$ bounds the derivative of the geometry generator. The first
bound keeps the output in the ball, and the second gives a contraction
constant $\ell<1$ throughout it. For CI there is a unique fixed point
in the whole two-coordinate ball. A test flat in that ball has distance
to the root at most its residual divided by $1-\ell$. The checker applies
this estimate over the complete interval enclosing the new resource. For
OS, the predictor and corrector flats differ by at most $\ell/20000$.
Using the generator derivative on that smaller image ball bounds the
spectral norm of their geometry difference by $3/(4\cdot10^{14})$,
within the profile tolerance $10^{-11}$. These bounds apply at inputs in
the stated domain. The companion checks that the finite examples stay in
it at the next stage. [Energy paper's derivative argument](../2026-12-GRC-V4-Geometric-Energy/2026-12-GRC-V4-Geometric-Energy.md#appendix-bounds-for-the-reconstructed-read) · [Reconstruction checker](example/verify_reconstructed_contact.py)

**An update along the two endpoints.** On the mean-zero subspace,
the inverse corresponding to $L_{\rm new}=L+tbb^\top$ is

$$
K_{\rm new}=K-\frac{t(Kb)(Kb)^\top}{1+t\,b^\top Kb}.
$$

To see what this does to the angle tests, put $x=A-c$, $y=B-c$ and
$d_0=1+t(x+y)$. Since $b=r-s$, its inner products with the two arms
are $x$ and $-y$. Applying the update to the three entries of $G$ gives

$$
c_{\rm new}=c+\frac{txy}{d_0},\qquad
A_{\rm new}-c_{\rm new}=\frac{x}{d_0},\qquad
B_{\rm new}-c_{\rm new}=\frac{y}{d_0}.
$$

If the original faces intersected, $c,x,y$ are nonnegative.
All three angle conditions persist for that triangle. For example, give
the unit path a third unit bond between $u$ and $v$. Substituting
$(A,B,c)=(1,1,0)$ and $t=1$ gives $(2/3,2/3,1/3)$. The triangle now
has three equal sides and the meeting point is in its interior. For an
assembly with a different endpoint direction the cross term can have
either sign. Applying the same test to its new triangle is part of
determining the opportunities after a change.

## Appendix B. Contact without a common neighbor

On the chain $a\to b\to c\to d$, the port at $a$ already has an occupied
bond next to it in its row. So does the port at $d$. What if each port
uses its **own** neighbor to locate its interface? The two neighbors may
then be different sites. This is a proposed extension developed for this
edition. The Hodge geometry supplies the distances. The following choice
specifies what the two ports occupy within that geometry.

### Give each port its own arm

Pick any two sites $u,v$ in the same connected component. Keep the simple,
loop-free graph and port choices of §3 for a first connection. The sites
are distinct and have no existing bond between them, and the proposed
slots are free and have the same label. At $u$ choose an occupied bond
in the free slot's row, ending
at $i$. At $v$ do the same, ending at $j$. Keep the identities of the two
bonds. We allow $i=j$ and $i\ne j$. No bound on the number of bonds
between $u$ and $v$ enters this choice.

If the two arms lead to the same neighbor, draw the triangle of §1. If
they lead to different neighbors, draw the tetrahedron with corners
$u,i,j,v$. Its six side lengths are the six pairwise Hodge distances in
the **full component**. This tetrahedron is a way to represent the six
measurements. It requires no physical three-dimensional space for the
graph to inhabit.

Within this closed triangle or tetrahedron, give each point to the nearest
of its corners, keeping ties. Assign the port on $u$ the face shared by
$u$ and $i$, and the port on $v$ the face shared by $v$ and $j$. A face
here may be a polygon, a segment, a point, or empty. Two ports have a
contact opportunity when **at least one eligible choice of arms** gives
faces that intersect. If a row has no occupied arm, there is no such
choice. If several choices succeed, keep their identities. The support
assigned to a port can depend on which partner and arms we are testing.
Across different connected components the metric supplies no relative
placement for this construction.

### Try it by hand on four sites

Give the three bonds of $a\to b\to c\to d$ unit geometry, $H=I$. Put the
outer bonds in slot 1 at $a$ and $d$ and consider their free slots numbered
2. The two supports are the $ab$ and $cd$ faces. To find their meeting
point, look for a point equally far from **all four** sites. On the first
face $a$ and $b$ tie for nearest. On the second $c$ and $d$ also tie for
nearest. At a shared point those four distances must agree.

On a unit path, the squared Hodge distance counts the bonds along the
unique route. The three adjacent pairs therefore have squared distance
1, the two pairs two steps apart have squared distance 2, and the outer
pair has squared distance 3. Coordinates realizing exactly those six
measurements are

$$
a=(0,0,0),\qquad b=(1,0,0),\qquad c=(1,1,0),\qquad d=(1,1,1).
$$

Try the midpoint of the side $ad$. Its coordinates are $(1/2,1/2,1/2)$.
From any of the four corners, each coordinate differs by $1/2$ in
magnitude, giving squared distance $3/4$. The midpoint lies on the
tetrahedron and belongs to both closed faces. The outer ports have
**boundary contact** under the extended rule. Section 3's catalogue
does not contain this pair. Both rules have used the same graph and the
same site distances.

![Projection of the tetrahedron. The interface beside the first bond and the interface beside the last bond share only the midpoint of the side joining a and d.](example/four-anchor-contact.png)\
*Figure 2. The unit path has three occupied bonds. In the step coordinates
above, the $ab$ interface lies in the plane $x=1/2$ and the $cd$
interface in the plane $z=1/2$. The tetrahedron restricts the coordinates
to $0\le z\le y\le x\le1$, so those planes meet inside it only at $M$.*

### Decide contact from the distances alone

The hand calculation suggests an exact test. List the distinct corners as
$p_0,\ldots,p_k$, where $k=2$ for the triangle and $k=3$ for the
tetrahedron. Use $p_0$ as the origin and use the arms $r_i=p_i-p_0$
as coordinate vectors. Let $R_{ij}=d_H(p_i,p_j)^2$. As in §2, the
squared lengths and the inner products can all be read from the distance
table. Put

$$
G_{ij}=\frac{R_{i0}+R_{j0}-R_{ij}}{2},
\qquad h_i=\frac{R_{i0}}{2}, \qquad 1\le i,j\le k .
$$

Write the sought point as $p=p_0+\sum_{j=1}^k z_j r_j$. To be as far from
$p_i$ as from $p_0$ it must satisfy $2\langle p-p_0,r_i\rangle=R_{i0}$.
Thus all ties together give the small linear system $Gz=h$. The differences
of distinct site anchors are linearly independent here, and $K=L^+$ is
positive definite on those balanced differences. Thus $G$ is invertible
and the solution gives the unique point equidistant from all the corners
in their affine span.

Does that point belong to the chosen triangle or tetrahedron? Its weights
at the corners, in order, are

$$
\lambda_0=1-\sum_{j=1}^k z_j,\qquad
\lambda_j=z_j\quad(1\le j\le k).
$$

The weights sum to one. **Contact holds exactly when every weight is
nonnegative.** Strictly positive weights put it in the interior. A zero
weight with the rest nonnegative puts it on the boundary. A negative
weight puts the equidistant point outside, so the two faces have no common
point. If both faces exist, compactness then gives a positive gap. An
empty face must be identified separately before reporting a gap. Clipping
to the hull of the chosen corners matters here. Without it, the
equidistant point would count for every eligible choice of arms.

For a shared neighbor, take that site as $p_0$. Then $G$ has diagonal
$A,B$ and cross term $c$ from §2. The three weights are precisely
$1-x_*-y_*,x_*,y_*$, giving the original $0\le c\le\min(A,B)$ test.
Allowing separate neighbors extends that construction while preserving
its answer on each original assembly. [Check both rules on the same graph](example/README.md#try-two-ports-with-different-neighbors)

### Can ordinary activity change the answer?

Return to the four-site chain. The first hand calculation sat exactly on
the boundary. To see the faces start apart and then meet, keep both
endpoint slots free and use the persistent-carrier profile of §4. In path
order give the sites resources $(9/4,17/8,15/8,7/4)$. Give the carrier
$Z$ diagonal entries $2^{-12}$, cross entries $-2^{-50}$ between
neighboring bonds, and zero between the two outer bonds. As in §4,
$H=I+Z/2$. This gives the two ends identical geometry and leaves the
resource free to flow. Reflecting the path exchanges the end resources and
takes each site value $C_i$ to $4-C_i$. The slope of the site potential is
odd about 2, so the two identically oriented outer bonds give equal edge
signals and the next geometry also has reflection symmetry.

Reflection symmetry makes the weights at $b$ and $c$ equal. Call their
common value $m$. The four weights, from $a$ to $d$, are then
$(1/2-m,m,m,1/2-m)$. There is a short way to follow $m$ through the
beat. Write the edge form in the order of the three oriented bonds as

$$
H=\begin{pmatrix}g&t&0\\t&k&t\\0&t&g\end{pmatrix}.
$$

The step coordinates used in the hand example still represent the sites.
The metric on those coordinates is now $W=H^{-1}$, since the path has a
unique flow for each unit demand. In those coordinates the equal-distance
point with the stated weights is $y=(1/2+m,1/2,1/2-m)$. Equating its
squared distances to $a$ and $b$ gives $2(Wy)_1=W_{11}$, hence

$$
m=-\frac{W_{12}+W_{13}}{2(W_{11}-W_{13})}
  =\frac{t(g-t)}{2(gk-2t^2)} .
$$

Initially $t=-2^{-51}$, giving a negative $m$. Both faces exist. At the
midpoint of each outer bond its two ends tie strictly ahead of either
other site, as the checker verifies from all six distances. The two free
ports therefore start with a positive gap.

One ordinary read produces equal flats on the two outer bonds, each
between $-5\times10^{-5}$ and $-4\times10^{-5}$. The middle flat lies
between $-8\times10^{-5}$ and $-7\times10^{-5}$. Their neighboring
products are positive. The same writer used in §4 puts one quarter of
each product into the source cross entry. Over the beat this outweighs
the surviving negative cross entry and makes $t$ positive.

| Geometry used for the contact test | Inner weight $m$ | What the endpoint ports do |
| --- | ---: | --- |
| Incoming geometry | About $-2.22\times10^{-16}$ | Two nonempty faces are separated |
| Next ordinary read | Between $1.5\times10^{-10}$ and $1.6\times10^{-10}$ | The faces meet in the interior |

The resource update conserves the total of eight. The companion bounds
the writer and the following read and checks the signs before rounding.
This is a fixed-wiring example of the **proposed** contact rule changing
its answer under ordinary GRC9v4 evolution. The graph has three occupied
bonds throughout. [Follow the four-site beat](example/verify_distant_beat.py)

### What the broader policy permits

How far apart can the eligible ports be? Take a unit path of any length
with distinct outer neighbors. Let $M$ be the midpoint between its two
endpoints $a,d$ in the Hodge geometry. For any site $x$ along the route,
squared Hodge distances add, $R_{ax}+R_{xd}=R_{ad}$. The midpoint identity
then gives

$$
\lVert M-x\rVert^2
=\frac{R_{ax}+R_{xd}}2-\frac{R_{ad}}4
=\frac{R_{ad}}4 .
$$

In particular both outer sites and both of their chosen neighbors are
equally far from $M$. The geometric test therefore has **no intrinsic
cutoff in the number of bonds**. The companion checks an eight-bond unit
path. For a profile that requires only the constant mode to lie below
the selector cutoff, graph admission also depends on the first nonzero
eigenvalue. On a unit path with $n$ sites it is $2-2\cos(\pi/n)$, which
eventually drops below the $1/64$ cutoff used in §4. The geometric
identity holds at every length. Using this policy to model *short-range*
contact would require a physical reason to limit its reach.

The candidate count changes as well. For any one free label, at most
two occupied bonds in its row can support it at each end. That gives
at most four arm pairs per label, or 36 records per pair of sites over
the nine labels. A full catalogue can thus grow quadratically in the
number of sites. The unit-path example explains how many remote pairs
can qualify even on a sparsely wired graph.

### Can a site three bonds away be closer than one two bonds away?

There is a reason to consider some of these pairs. A free port may already
have partners it could meet through a common neighbor. How far away are
they in the graph's own geometry? Compare candidates at the **same free
port and the same incoming state**. Take the nearest partner whose slots
qualify and whose interfaces touch under the common-neighbor rule of §3.
Its squared Hodge distance gives a local benchmark. One possible policy
would give a pair without a common neighbor priority for further study if
its interfaces also touch and it is strictly closer than that benchmark
**at both ends**. A tie gives no strict preference. An endpoint with no
such local partner supplies no benchmark.

On the eight-bond unit path, use free slot 3 throughout, with the path
bonds occupying slots 1 and 2 at internal sites. Each end has a partner
two bonds away in boundary contact, at squared distance 2. The two far
ends touch under the broader rule, but their squared distance is 8.
The proposed comparison therefore passes over the distant pair. Now
keep the bonds at unit strength and change the wiring.

Join $u$ to $v$ by three paths, each of the form
$u\to a_i\to b_i\to v$ for $i=1,2,3$, with distinct intermediate sites.
At both $u$ and $v$, let the three branches use slots 1, 3 and 4,
respectively. Each intermediate site uses slots 1 and 3. Look at free
slot 2 on both ends. At $u$ the partners accessible through a common
neighbor in its row are $b_1$ and $b_2$. At $v$ they are $a_1$ and $a_2$.
The triangle test gives interior contact for all four comparisons. The
pair $u,v$ has no common neighbor. Choosing its two arms on branch 1
gives four corner weights $(5/18,2/9,2/9,5/18)$ in path order, so its
interfaces also meet in the interior.

With $H=I$, squared Hodge distance is the least sum of squared bond
flows carrying a unit demand between the chosen sites. A unit demand
from $u$ to $v$ splits evenly over the three paths. Its cost over nine
bonds is $9(1/3)^2=1$. From $u$ to $b_1$ there are two routes to compare.
The direct one has two bonds. The detour uses the two other three-bond
paths in parallel, then one bond back from $v$ to $b_1$. Its effective
resistance is $3/2+1=5/2$. The direct route and detour are themselves in
parallel, giving

$$
R_{uv}=1,\qquad
R_{ub_1}=\left(\frac12+\frac{1}{5/2}\right)^{-1}
=\frac{10}{9}.
$$

By symmetry the other local comparisons also give $10/9$. The pair
three bonds apart is strictly closer than **every eligible common-neighbor
partner** at either free port. Several parallel routes can make two sites
geometrically close even when reaching them takes more bonds.

### What would either new bond tighten?

Hold the incoming state fixed. Compare two hypothetical changes, each
adding one unit-strength bond to that same geometry. One joins $u$ to
$v$ and the other joins $u$ to $b_1$. For a candidate with endpoint
demand $b$ and any measuring pair with demand $g$, the incoming squared
distance of the measuring pair is $R_g=g^\top Kg$. Appendix A's update
gives its decrease as

$$
R_g-R_g^{\rm new}
=\frac{(g^\top Kb)^2}{1+b^\top Kb}.
$$

To read the numerator, apply a unit test demand at the proposed endpoints
in the original graph. Measure the potential difference at the pair
specified by $g$ and square it. This predicts how much the prescribed
addition would tighten that particular distance.

| What we measure | Add $u$–$v$ | Add $u$–$b_1$ |
| --- | ---: | ---: |
| Decrease between the new bond's own ends | $1/2$ | $100/171$ |
| Decrease across the existing middle bond $a_1$–$b_1$ | $1/18$ | $25/171$ |
| Decrease across the existing middle bond $a_2$–$b_2$ | $1/18$ | $4/171$ |

The first row measures a different pair for each proposal. The next two
rows hold the measuring pair fixed. A test demand from $u$ to $v$ puts
$1/3$ through each middle bond. From $u$ to $b_1$, the direct branch
carries $5/9$ and each of the other branches carries $2/9$. These values
give the two fixed-probe rows above. The closer partner spreads the change
evenly over the branches. Choosing the common-neighbor partner tightens
branch 1 more and branch 2 less. [Reproduce the comparison](example/README.md#compare-nearby-partners-and-the-effects-of-a-bond)

With uniform resource 3 and an empty carrier, the contacts in this example
already exist and the carrier-funded law of §6 has zero material to spend.
The two disjoint arms locate faces. To fund a bond between them, a
formation law would have to identify the history it can debit, perhaps
at the endpoints or along a specified route.

From one state that can fund either birth, we could follow each successor
alongside a third run that keeps the original wiring. All three would use
the same ordinary law. Where would the current change at the next read,
and which remaining contacts would survive?
That would measure the feedback from a birth. For its *anticipated*
effect to influence the choice before commitment, the system would also
need a rule for reading that effect from its present state.
