# From contact to bond formation in GRC9v4

Uroš Jovanovič · December 2026 · Research investigation · [CC BY-SA 4.0](../../LICENSE)

## Abstract

Two free ports have met. At present, anything that flows from one end of
their path to the other must pass through the middle site. What would let
some of it pass directly between them on the next beat? We follow one
edge-formation rule for Candidate C with a persistent carrier in GRC9v4.
The two existing bonds identify a direction in stored history. At a beat
boundary, an unopposed contact with a resource contrast can spend the
history available in that direction to establish a new bond. On a
three-site path we compute the amount by hand, account for it on the new
graph, and run the next ordinary beat on both wirings. Each old bond then
carries slightly less current, yet more resource reaches the far endpoint.
Two changes to the starting state reveal what contact alone leaves open.
An empty carrier can acquire preparation through ordinary activity. Two
competing port pairs can each have enough preparation and still leave the
path open. [Worked example and code](example/README.md)

## 1. Which two ports would the new bond occupy?

Start with three sites and just two bonds, oriented $u\to w\to v$.
The contact paper gave the free ports at the ends of this path places
where they could meet. It even followed an ordinary beat that brought
their interfaces together. Stop at a boundary where they already touch.
If we now draw a third line from $u$ to $v$, which two slots does it
occupy, and where does its initial strength come from?
[How the two interfaces meet](../2026-12-GRC-V4-Interface-Contact/2026-12-GRC-V4-Interface-Contact.md#2-where-two-interfaces-meet)

We use a fresh starting state so that both answers are visible by hand.
At $w$ the two arms occupy slots 1 and 2. At $u$ the first arm occupies
slot 1. At $v$ put the other arm in slot **3**. Each outer arm still
belongs to the row containing slots 1, 2 and 3. Under the contact paper's
rule the new pair needs the same free label at both ends, in the row of
the arm at each end. At $u$ the choice is 2 or 3. At $v$ it is 1 or 2.
Only **2** occurs in both lists. This small change of wiring will matter
again in §5. [Which free ports can use these interfaces?](../2026-12-GRC-V4-Interface-Contact/2026-12-GRC-V4-Interface-Contact.md#3-which-free-ports-can-use-these-interfaces)

![Two drawings of the same three sites. Before formation the two bonds run through w, leaving slot 2 free at u and v. After formation a third bond joins those two slots.](example/port-conversion.png)

*Figure 1. Read the lines as occupied bonds and the numbers beside them as
endpoint slots. The placement on the page is schematic. The distances
that decide contact come from the two occupied bonds before formation.*

Give the sites resources $C=(13/4,3,11/4)$ in path order. We have moved a
quarter unit from one end of a uniform state to the other. The total is
nine, and the outer sites differ by half a unit. Each old bond has a
reference of one, the strength it contributes to the geometry even with
no history. For the stored part choose $Z=I/128$. This puts both
directions halfway to the profile's carrier norm bound of $1/64$, and
the zero cross-entry makes the contact easy to locate.
In this Candidate C profile the structural edge form is $H=D+Z/2$, where
$D$ is the diagonal matrix of bond references. On the starting path this
gives $H=(257/256)I$.

To check contact, observe that the unit flows from the middle to the two
outer sites use different edges. Their inner product under $H^{-1}$ is
zero. Both squared arm lengths are $256/257$, so the distance triangle
is right-angled at $w$. The midpoint of its long side belongs to both
interfaces. We now have a particular contact, a resource contrast, and a
time at which to query the formation rule. There is still no direct
current between $u$ and $v$ because the graph has no such edge.

## 2. What can the two old bonds supply?

Orient a possible new edge from $u$ to $v$. To send a unit along its
present route, send one unit along the first arm and the same unit along
the second. The two entries of this **donor direction** are therefore
$q=(1,1)^\top$. Let $B$ be the vertex-by-edge incidence matrix, with a
positive sign at the tail. The middle receives and passes on equal amounts.
This is the identity $Bq=e_u-e_v$, which we will use again after formation.

The formation rule treats positive-semidefinite carrier history as a
possible source of material. To fund a bond of reference $a$, withdraw
$aqq^\top$ from $Z$. Why a matrix of this form? A withdrawal along just
this route should cost nothing in a direction perpendicular to it. Tested
on any edge pattern $x$, the debit is $a(q^\top x)^2$. Requiring the
remaining carrier to be positive semidefinite means every such pattern
still has a nonnegative amount. This use of history as material is a
choice for this investigation. The general persistent carrier can also
be signed. [Persistent history in GRC-v4](../../substrates/2026-11-GRC-V4/11-12-step-and-lifecycle.md#128-history-preservation-history-loss-and-the-continuation-boundary)

Test the remainder on $q$ itself. Its original eigenvalue is $1/128$.
Since $q^\top q=2$, the withdrawal reduces that eigenvalue by $2a$.
The perpendicular direction $(1,-1)^\top$ keeps its original eigenvalue.
The largest admissible amount and the resulting old-edge block are

$$
a=\frac{1}{256},\qquad
Z-aqq^\top=\frac{1}{256}
\begin{pmatrix}1&-1\\-1&1\end{pmatrix}.
$$

Add the entries in either row of that matrix. They sum to zero. The
direction that served the whole path is spent, even though both diagonal
entries are positive. Counting those entries as two separate reserves
would offer material the path can no longer supply. Appendix A gives the
same test for a carrier with correlations to other edges.

## 3. At what point does a bond appear?

The November investigation adds an **atomic formation rule** to ordinary
evolution. Atomic means that the graph changes at the boundary between
beats. The rule assigns no time to a fabrication process. Here the
calendar offers at most one topology action per completed ordinary beat,
and we take the initial state at such a query. It has no saturated
site and there is no expansion request. The following conditions specify
the single-bond case we need.

1. Find the free same-row, same-label pairs supported by a two-arm path
   between sites with no existing bond. Read their interface contact in
   the current geometry.
2. Require positive material in the actual donor direction and a nonzero
   resource contrast across the proposed bond. In the Candidate C rule
   the contrast makes the event energetically downhill. Use the full
   available amount for an isolated bond.
3. Two active proposals that need the same port or would make the same
   first adjacency inhibit each other. In our example the complete list
   contains just the one port pair from §1.
4. Construct the proposed target, check its geometry, resource, history
   and reset state, and commit the change together. The next ordinary
   beat starts on that graph.

These are extra constitutive choices. One could, for instance, admit all
the same ordinary reads and still keep the two slots free at this
boundary. We will run that alternative once to measure the effect of this
particular birth. If several compatible outputs survive on a larger graph,
their debits must fit in the **same** carrier. Our single-route calculation
covers the case where there is only one output to fund.
[Typed topology events and readmission](../../substrates/2026-11-GRC-V4/11-12-step-and-lifecycle.md#127-typed-topology-events-and-whole-lifecycle-continuation)

**Write the third edge.** Keep every site and its resource. Keep both old
reference values. Give the new edge reference $a=1/256$ and start its
carrier row and column at zero. In edge order $uw,wv,uv$ the target is

$$
D^+=\operatorname{diag}(1,1,a),\qquad
Z^+=\begin{pmatrix}
a&-a&0\\
-a&a&0\\
0&0&0
\end{pmatrix},\qquad H^+=D^++Z^+/2 .
$$

Here $+$ means immediately after formation. The two old bonds furnished
the reference for the third. The trace of the old history has fallen by
$2a$, so its contribution to $\operatorname{tr}H$ has fallen by $a$. The
new reference adds exactly $a$. Thus $\operatorname{tr}H=257/128$ on both
sides of the event. Separately, $C^+=C$ keeps the resource at **each**
site fixed. The first account tells us what paid for the reference. The
second tells us that any resource delivered along this route must travel
on a subsequent beat.

**What changes in the geometry?** Write $b=e_u-e_v$ and $L=BHB^\top$.
The added reference supplies $abb^\top$ to the vertex form. The history
spent on the arms takes away $(a/2)(Bq)(Bq)^\top$. These have the same
endpoint direction, so the net change simplifies to

$$
L^+=L+\frac a2 bb^\top.
$$

For a fixed test field $x$, the energy $x^\top Lx/2$ rises by
$a(x_u-x_v)^2/4$. Holding a difference between the endpoints just became
more costly. Equivalently, if $R$ was their squared Hodge distance, the
new value is $R/(1+aR/2)$. In this example it falls from $512/257$ to
$256/129$. The contact paper shows that this particular change preserves
the intersection of the donor's own two faces. Slots 2 at $u$ and $v$
are now occupied, so their pair leaves the catalogue.
[Distance update on the same triangle](../2026-12-GRC-V4-Interface-Contact/2026-12-GRC-V4-Interface-Contact.md#appendix-a-calculations-behind-the-contact-checks)

The energetic test in step 2 has a precise sign. The Candidate C event
potential counts the spatial term at the physical resource as
$-\kappa C^\top LC/2$, with $\kappa=1/64$ from the ordinary neighbor
coupling. Its other terms depend on the fixed resource and on the
conserved trace. Inserting the change in $L$ gives

$$
\Delta F_C=-\frac{\kappa a}{4}(C_u-C_v)^2=-\frac1{262144}.
$$

This explains why the rule asks for a resource contrast. Give all three
sites resource 3 while keeping the prepared carrier. The ports still
touch and the amount is still $1/256$, but the force from this term is
zero and the rule holds. For the original unequal resources the spatial
test-field cost rises by $1/4096$. Multiplying that rise by $-1/64$
gives the drop in the event potential above.
[Scalar test-field energy](../2026-12-GRC-V4-Geometric-Energy/2026-12-GRC-V4-Geometric-Energy.md#2-what-the-full-distance-table-determines)

**Could the system actually use the target?** All three references are
positive and the residual history is positive semidefinite. The old
unit path already has a first nonconstant vertex eigenvalue of one.
The positive history and the added connection keep the vertex geometry
above this profile's cutoff of $1/64$ on every mean-zero field. The model
also keeps a reset state from which it can restart. Here that state has
resource $(3,3,3)$ and zero carrier. It acquires the same third reference
and retains its own zero history and uniform resource. Its read on the
triangle has zero current. The live state enters the next
beat with the half-unit endpoint difference. [Reset and lifecycle](../../substrates/2026-11-GRC-V4/11-12-step-and-lifecycle.md#1231-reset)

## 4. Follow the first current through the new bond

Make two copies of the live state at the query. In one, leave the original
two slots free. In the other, carry out the funded event. There is no
drive at the boundary. Give each copy one ordinary beat of duration 32
with the same continuity and carrier writers. The table shows the signed
result, taking each current as positive in its arrow direction. Appendix B
and the companion give the actual read on each graph.

| Quantity | Keep the path | Form the bond |
| --- | ---: | ---: |
| Current on $u\to w$ | 0.0007662131 | 0.0007660378 |
| Current on $w\to v$ | 0.0003756642 | 0.0003754889 |
| Current on $u\to v$ | no edge | 0.0000044591 |
| Resource at $u$ after the beat | 3.22548118 | 3.22534410 |
| Resource at $w$ after the beat | 3.01249757 | 3.01249757 |
| Resource at $v$ after the beat | 2.76202125 | 2.76215833 |

Read the table from $v$. It starts at $2.75$ in both runs. On the path
it can receive only $32J_{wv}$. On the triangle it receives
$32(J_{wv}+J_{uv})$. The new bond delivers about $0.00014269$ directly.
The old bond into $v$ delivers about $0.00000561$ less than before.
The sum leaves $v$ about **0.00013708** ahead of the path after one beat.
At $w$ the two arm currents fall by exactly the same amount in this
example. Looking only at the final resource at $w$ would miss the
change in both currents through it. [Reproduce the two columns](example/README.md#read-the-two-columns-at-the-far-endpoint)

The new bond also begins to acquire history of its own. Its history
diagonal was zero at formation. Its first read supplies a nonzero edge
signal $f_{uv}$, the *current flat* from which the persistent writer makes
geometry. For this edge the first written diagonal is
$(1-e^{-1})f_{uv}^2/2$, about $2.55\times10^{-8}$. The factor one half
counts the bond's two endpoints at the writer's weight of one quarter
each. At the following read that number is part of $H$. This is how
activity on a bond that did not exist a beat ago can enter the geometry
of later beats. [Ordinary read and carrier write](../../substrates/2026-11-GRC-V4/appendix-h-spark-certificates.md#h5-the-five-complete-ordinary-maps)

## 5. What can keep the path open?

**Remove the preparation.** Keep the same slots and the same unequal
resources, and set $Z=0$. The unit path still gives a right triangle.
For every $a>0$, the proposed remainder $-aqq^\top$ is negative on $q$.
The two ports touch and the resource difference would favor a bond, but
there is nothing to spend at this query.

Now let that unfunded path take one ordinary beat. The resource contrast
produces positive flats $f_1,f_2$ on the two arms. The writer puts a
positive entry proportional to $f_1 f_2$ between them. The next distance
triangle has an acute middle angle and the two interfaces meet in its
interior. There is also material to draw on now. Up to a common positive
factor the written carrier has diagonal $2f_1^2,2f_2^2$ and cross-entry
$f_1 f_2$. Its determinant is proportional to $3f_1^2 f_2^2>0$.
Every nonzero direction now has positive capacity, including the route
$q$. At the next query the two ports are still free, with the contact now
interior and the donor newly prepared. The open path's own activity
supplied what was missing at the first query.

**Restore the competing port.** Return to the *funded* starting state,
but move the occupied endpoint at $v$ from slot 3 back to slot 1, as in
the previous paper. Free labels 2 and 3 now occur at both ends. In this
Candidate C read that change within the row leaves the resource, Hodge
distances and donor amount exactly as they were. Both port pairs pass
their individual tests. Yet both propose the first $uv$ bond and depend
on the same old arms. Under the mutual-inhibition rule the system takes
neither proposal. The full amount would have sufficed for either one
alone. A policy that picks a winner or shares the carrier would be a
different occurrence rule.

Together these cases locate the feedback in one topology change. The old
wiring determines which pairs may meet. Ordinary activity can prepare the
direction that one such pair would spend. When the rule commits a birth,
the next ordinary beat has another route on which to carry resource and
write history. The argument covers a first adjacency through a common
neighbor under the persistent Candidate C rule. The four-anchor construction
in the previous appendix gives more distant ports a contact geometry.
A corresponding donor, funding rule and target map for those ports remain
open. [Contact without a common neighbor](../2026-12-GRC-V4-Interface-Contact/2026-12-GRC-V4-Interface-Contact.md#appendix-b-contact-without-a-common-neighbor)

Return once more to our triangle, just before its first ordinary beat.
Suppose we remove the new bond and keep the history left on the two arms.
Slots 2 at $u$ and $v$ are free again. Would their interfaces still meet?
The next investigation starts with that cut, then asks what could make
an occupied bond let go. [When does a bond let go? Edge removal in GRC9v4](../2026-12-GRC-V4-Edge-Removal/2026-12-GRC-V4-Edge-Removal.md)

## Appendix A. How much can a direction supply on a larger graph?

Suppose a route uses two edges of a larger component with a
positive-semidefinite carrier $Z$. Give $q$ two
signed unit entries along the route and zeros elsewhere. The candidate
amount still has to satisfy $Z-aqq^\top\succeq0$ on the **full** edge
space. Correlations with other edges can matter even if those edges
have zero entries in $q$.

If any null direction $n$ of $Z$ has $n^\top q\ne0$, its remaining
quadratic value would be $-a(n^\top q)^2$. This rules out every positive
amount. If every null direction is orthogonal to $q$, then $q$ lies in
the range of $Z$. Take any solution of $Zx=q$. By Cauchy–Schwarz,
$(q^\top y)^2=(x^\top Zy)^2\le (x^\top Zx)(y^\top Zy)$, with equality
at $y=x$. Consequently the largest
amount is

$$
a_{\max}=\frac{1}{q^\top x}=\frac{1}{q^\top Z^\dagger q}
\qquad (q\in\operatorname{ran} Z).
$$

Here $Z^\dagger$ inverts the positive eigenvalues and leaves the kernel
at zero. For §2, solve $Zx=q$ by multiplying both sides by 128. Then
$q^\top x=256$. There is no extra factor for the two arms because their
number already enters through $q^\top q=2$. Full withdrawal leaves $x$
in the kernel of the residual. In particular the same direction cannot
supply a second positive debit immediately.

## Appendix B. How to reproduce the next beat

Keep the incidence signs from §2. At an incoming state, $D$ lists
the positive references, $H=D+Z/2$ supplies geometry, and $B^\top B$
compares edge incidences. Use the variable-reference Candidate C read

$$
\begin{aligned}
\mu &= s(C)-L C/64, & s(z)&=(z-2)^3-(z-2),\\
j_0 &= D B^\top\mu/1024, &
(3I/4+H B^\top B)y&=j_0,\\
J &= j_0+y/4, & f&=H^{-1}y/2 .
\end{aligned}
$$

The site law $s$ is the slope of the selected two-well potential. The
neighbor weight $1/64$ and mobility scale $1/1024$ are the same as in the
distance paper. The extra $D$ in $j_0$ matters on the triangle. It
weights baseline transport on the new bond by its actual reference
$1/256$. On the old path $D=I$ and the read reduces to the one already
used in the contact paper. Solving for $y$ includes feedback during this
read. Two half-strength gains give the quarter correction in the total
current. Lowering $y/2$ by $H^{-1}$ gives the flat for the carrier write.
[Coefficients and the unit-reference read](../../substrates/2026-11-GRC-V4/appendix-h-spark-certificates.md#h41-candidate-c-read-at-fixed-h) · [The same read on a path](../2026-12-GRC-V4-Interface-Contact/2026-12-GRC-V4-Interface-Contact.md#appendix-a-calculations-behind-the-contact-checks)

Apply continuity once, $C'=C-32BJ$. For the persistent write use the
same incoming flat. With $|B|$ the entrywise absolute incidence and
$\rho=e^{-32/32}=e^{-1}$,

$$
S(f)=\tfrac14\operatorname{diag}(f)|B|^\top|B|\operatorname{diag}(f),
\qquad Z'=\rho Z+(1-\rho)S(f).
$$

The product $|B|^\top|B|$ counts shared endpoints. It gives the diagonal
factor of two used in §4 and the single shared endpoint in the control
of §5. Both the old history and this source are positive semidefinite.
The worked example checks that the resources stay in $[0,4]$, that the
history stays inside the profile's norm bound $1/64$, and that the
updated states can be read on their respective graphs. All currents and
resource values in §4 are rational before rounding. Only the mix of old
and new history involves $e^{-1}$.

This edition draws the directional funding argument from *From contact to
formation and continuation in GRCV4*. Its occurrence rule and
variable-reference read come from the November atomic-formation and
edge-integration investigations. The three-site comparison and controls
were constructed for this paper. [Source notes and executable example](example/README.md)
