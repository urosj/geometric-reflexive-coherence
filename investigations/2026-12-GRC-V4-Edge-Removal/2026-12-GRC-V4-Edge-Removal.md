# When does a bond let go? Edge removal in GRC9v4

Uroš Jovanovič · December 2026 · Research investigation · [CC BY-SA 4.0](../../LICENSE)

## Abstract

Suppose we remove the bond that the preceding paper just formed. The two
ports are free again. Do they still touch? On the three-site path in
persistent Candidate C, we impose the cut at the instant of birth.
Keeping the history of the surviving bonds leaves a gap between the
interfaces. Returning the history that
paid for the bond restores contact and recovers the original next beat.
We then ask what might make a bond let go during the system's own
evolution. In persistent Candidate A we give the model a reversal rule
and let it decide at each beat boundary. On a closed four-site path the
middle current reverses after four ticks. The rule removes the bond,
and the next beat runs on two disconnected pairs. Redistributing
the same total resource delays the cut to tick eight. Keeping the bond at
the first cut is also viable and carries resource back across the middle
on the next beat. This first investigation establishes what one release
rule does and leaves open which physical property of an attachment would
make reversal a reason to release it. [Worked examples and code](example/README.md)

## 1. If we cut the new bond, do the ports meet again?

Return to the instant of formation on the path $u\to w\to v$. The bond
from $u$ to $v$ has just occupied slot 2 at each end. No time has yet
elapsed on the triangle. Take that third edge away and keep the two old
bonds, their numbered slots, and the resource at every site. As a drawing
of who is connected to whom, the result is the original path. What would
the system read if it looked again at the two free ports?
[The bond at the instant of formation](../2026-12-GRC-V4-Bond-Formation/2026-12-GRC-V4-Bond-Formation.md#3-at-what-point-does-a-bond-appear)

The answer depends on what the cut does to history. Recall how the
live state paid for the bond. The old route used both arms in their
forward direction, so its edge coordinates were $q=(1,1)^\top$.
Formation withdrew $aqq^\top$ from their stored history, with
$a=1/256$, and gave the new bond reference $a$. Its own history began
at zero. A **bare cut** discards the new edge and keeps the entries
belonging to the two arms. In matrix terms this is *principal
restriction*, keeping the rows and columns for surviving edges. At this
instant the cut leaves

$$
Z_{\mathrm{cut}}=\frac1{256}
\begin{pmatrix}1&-1\\-1&1\end{pmatrix},
\qquad H_{\mathrm{cut}}=I+Z_{\mathrm{cut}}/2 .
$$

Multiply the history matrix by $q$. Both entries vanish. The arms still
have memory, but every positive withdrawal along this route would make
the remainder negative in that direction. There is also a geometric
change. Recall the triangle whose corners are the three sites and whose
side lengths are their structural distances. Before birth it was
right-angled at $w$, so the two interfaces met at the midpoint of the
long side. On the released path the inner product of the arms at $w$ is
$-1/514$. The angle has opened beyond a right angle. The interfaces end
at different points, a distance $\sqrt{2}/514$ apart. Appendix A derives
both numbers. [Where two interfaces meet](../2026-12-GRC-V4-Interface-Contact/2026-12-GRC-V4-Interface-Contact.md#2-where-two-interfaces-meet)

There is a second possible edit. Along with removing the edge, **refund**
its reference by returning the original debit $aqq^\top$ to the arms that
paid it. In this example we know the donor and amount exactly. The
restored history is $I/128$, the ports meet again, and the original state
is recovered. The table compares four states with the same site
resources. Each last-column value comes from advancing that row's state
once with the preceding paper's ordinary beat of duration 32.

| State at the comparison | Slots 2 at $u,v$ | Squared endpoint distance | Resource at $v$ after one beat |
| --- | --- | ---: | ---: |
| Before formation | Free, in contact | $512/257$ | 2.7620212539 |
| Bond just formed | Occupied | $256/129$ | 2.7621583349 |
| Bare cut | Free, separated | $2$ | 2.7620268865 |
| Cut and refund | Free, in contact | $512/257$ | 2.7620212539 |

The bare cut relinquishes $1/256$ in the formation paper's material
account $\operatorname{tr}H$. All three sites keep their resource.
The refund restores the material account as well. If a release law
requires that account to balance, it must say where the relinquished
amount goes. A history return also needs a donor assignment when several
routes could have paid. Here the path has only one. The two edits were
imposed to compare their effects. What could cause the system itself to
choose a cut? [Reproduce the four readings](example/README.md#cut-the-bond-that-just-formed)

## 2. What can a reversal tell the bond?

For the occurrence question we turn to a different realization. The
first example used Candidate C and gave the newborn a small structural
reference. The reversal investigation uses **Candidate A with a persistent
carrier**. Here each occupied edge has unit structural reference and a
separate positive mobility $W_e$ that governs transport. On an ordinary
beat, mobility and history can change while the two sockets stay occupied.
A bond carrying zero current can carry current again when the pressures
at its endpoints differ. [Candidate A read and writer](../../substrates/2026-11-GRC-V4/appendix-h-spark-certificates.md#h42-candidate-a-read-and-writer)

Suppose the current flowed from site 2 toward site 3 during a beat.
Read it again at the end of the beat, while the bond still exists. Now it
points from 3 back toward 2. The system can detect this change using
two quantities it already calculates. What physical event, if any,
should follow?

The proposed **reversal rule** compares the current that actually moved
resource during the completed beat, $J_e^{\mathrm{in}}$, with the fresh
current on the same wiring, $J_e^{\mathrm{end}}$. A strict reversal marks an
edge for possible release when

$$
J_e^{\mathrm{in}}J_e^{\mathrm{end}}<0 .
$$

Changing the orientation used to record the bond negates both currents
and preserves the test. A zero at either read leaves the bond unmarked.
The test uses the two readings at the chosen cadence. It gives no time
of rupture inside the beat.

For the examples below the model takes one closed four-tick write before
each decision. Spark and ordinary bond formation have first opportunity.
When both are absent, apply the reversal test. Only the middle bond is
ever marked at a cut in these runs, and each of its endpoints still has
an unmarked bond. The event therefore releases the middle bond and keeps
all four sites. It keeps each site's post-write stock of resource, each
surviving bond's slots and mobility, and the principal block of carrier
history. The model also applies the cut to its held reset state, retaining
that state's own stocks and history, and checks both targets before
committing. Site retirement would require a further stock transfer and
does not occur in these examples. [Topology events and the two lifecycle roles](../../substrates/2026-11-GRC-V4/11-12-step-and-lifecycle.md#127-typed-topology-events-and-whole-lifecycle-continuation)

The hypothesis enters precisely at the mark. On an oriented Candidate A
bond the current is a **positive** conductance times the pressure at its
tail minus the pressure at its head. A strict reversal establishes that
the two pressures exchanged order. At each read the current points down
the prevailing pressure difference. The fresh current would carry resource
back if the bond survived into the next beat. Calling that reversal
a reason to detach adds a property of the material. The next two
sections put a number on what that choice does.

## 3. How can the same bond let go a beat later?

Lay out the path $1$–$2$–$3$–$4$. Give every bond unit reference,
unit mobility and zero initial history. Pick the arrows
$2\to1$, $2\to3$, $4\to3$ so that a positive middle current goes from
the left pair toward the right. At site 2 the bonds to 1 and 3 use
slots 1 and 4. At site 3 the bonds to 2 and 4 use slots 1 and 4. Each
end site uses slot 1. These assignments put the two arms of each
interior site in distinct rows and specify the ports needed for an
actual topology query.

Write $\varepsilon=2^{-64}$. Take initial stocks in site order to be
$(1,65,64,128)\varepsilon$. Why choose these values? Site 2 has
$64\varepsilon$ more than site 1, and site 4 has $64\varepsilon$ more
than site 3. Across the middle, the difference is only $\varepsilon$.
In the first beat site 2 delivers resource to 1 while site 3 receives
resource from 4. The small middle difference can turn around even while
both outside currents keep their direction. The small common scale lets
us predict the signs by hand from the first-order read. The companion
also evaluates the full equations at that finite scale. [Predicting the first reversal](#appendix-b-why-the-first-read-changes-sign)

Now give the same four sites $(5,69,60,124)\varepsilon$. Four units of
$\varepsilon$ have moved from **each** right-hand site to its left-hand
counterpart in preparing this second initial condition. Both outside
differences are still $64\varepsilon$. The middle difference has grown
from one to nine units. In each run the graph starts with the same total
$258\varepsilon$, the same uniform reset stock and no external exchange.

| Starting stocks in units of $\varepsilon$ | Tick 0 | Tick 4, before decision | Tick 8, before decision |
| --- | ---: | ---: | ---: |
| $(1,65,64,128)$ | $+8.969$ | $-51.783$ · cut | bond already absent |
| $(5,69,60,124)$ | $+96.719$ | $+28.469$ · keep | $-28.455$ · cut |

The table gives the middle current in units of $\varepsilon/1024$.
The denominator 1024 is the mobility scale in the baseline current
law. Scaling the values for display makes these small signed currents
legible. The decisions use the signs of the full reads. In the first
run the two outside currents are positive at ticks 0 and 4. In the
second they remain positive through tick 8. Every site has at most
two occupied ports, which rules out a nine-port spark. At each query on
the intact path the two-arm interfaces are separated, so no new bond
takes priority. Appendix B shows how to verify that last condition.

The same law therefore cuts the same edge in both runs. Moving resource
at the start gave that bond one more beat of transport. In each case
the cut frees slot 4 at site 2 and slot 1 at site 3. The four sites keep
the stocks they reached on their own trajectory. Once the pairs are
disconnected, the common-neighbor formation rule has no donor path
across the cut. [Follow both decisions](example/README.md#follow-the-middle-current)

## 4. What would the reversing bond have carried?

Return to tick 4 in the first run, just before release. Make a comparison
from this one physical state. Let the reversal rule cut the bond on one
copy. On the other, skip that cut and keep the path for one more beat.
There is enough stock for the ordinary write on **both** wirings. What
can we measure that gives a direct answer about the missing bond?

Watch the total stock $Q_{\mathrm{left}}=C_1+C_2$. Whatever goes from 2 to 1
stays inside the pair. Only the middle current can take resource out of
it or bring resource back. With positive current oriented from 2 to 3,
continuity on the held path gives

$$
Q_{\mathrm{left}}(8)-Q_{\mathrm{left}}(4)=-4J_{23}(4).
$$

The factor four is the duration for which the fresh tick-4 current is now
used. In the units of the table, that current was about $-51.783$.
Multiplying by $-4\varepsilon/1024$ gives a **gain** of about
$0.2022763\varepsilon$ for the left pair. On the released graph the
left pair is a whole component and its gain is exactly zero. Currents
on its surviving bond can still move stock from one site to the other.

![Four sites shown twice. Releasing the middle bond leaves two disconnected pairs. Keeping it allows the reversed current to flow from site 3 back to site 2.](example/return-current.png)

*Figure 1. Both branches start with the live tick-4 stocks of the first
run. The arrow shows the current carried across the middle during ticks
4–8 if the bond survives. The indicated transfer is the change in the
combined stock of sites 1 and 2.*

The return transfer is the physical opportunity this particular release
gives up. It also suggests the question a stronger attachment model would
have to answer. At the end of the first beat the old bond has a use,
its mobility is positive, and either successor can take the next beat.
What property of this attachment makes it yield at that change of
direction? A different proposed mechanism lets an occupied port yield
to a funded challenger. That question needs a state with an actual
challenger at the occupied row. On this path the rows have vacancies
and the cut has no such explanation. [Reproduce the return transfer](example/README.md#keep-the-reversing-bond-for-one-more-beat)

An occupied bond can also survive a change of wiring at one end. Suppose
the site at that end is ready to split. One of its daughters inherits the
old bond and gains a bond to the new core. Could the current on the old
bond help decide which socket the new one occupies?
[Which way does a site split?](../2026-12-GRC-V4-Split-Handedness/2026-12-GRC-V4-Split-Handedness.md)

## Appendix A. Geometry on the released path

For the path in §1, send a unit from each outer site toward $w$. The
first test flow uses the first edge forward and the second uses the
second edge backward. Their squared lengths are the diagonal entries
of $H^{-1}$. Their inner product $c$ is the negative of its off-diagonal
entry. This follows because each test flow has only one possible route.
With unit references on the survivors we obtain

$$
H_{\mathrm{cut}}=\frac1{512}\begin{pmatrix}513&-1\\-1&513\end{pmatrix},
\qquad
H_{\mathrm{cut}}^{-1}=\frac1{514}\begin{pmatrix}513&1\\1&513\end{pmatrix}.
$$

The squared arm lengths are both $513/514$ and $c=-1/514$. Subtract
twice $c$ from the sum of those lengths to get the squared base
$R_{uv}=2$. For equal arms with $c<0$, the contact paper's nearest-face
calculation gives a gap of $2|c|/\sqrt{R_{uv}}$, here $\sqrt{2}/514$.
Rounding that small gap to zero would declare the newly freed ports to be
in contact again. [Contact and the separated gap](../2026-12-GRC-V4-Interface-Contact/2026-12-GRC-V4-Interface-Contact.md#2-where-two-interfaces-meet)

**How much can a single cut lengthen its own connection?** There is
a bound for Candidate A under the unit-reference assumptions of §2.
As above, use squared structural distance $R_{uv}=d_H(u,v)^2$. If the
edge is a bridge, its removal puts the endpoints in different components
and the cost of a unit transfer becomes infinite. Otherwise suppose all
other incidences and all sites survive. Give each surviving edge unit
reference and let $k$ be the minimum of the reference test-field energy
over vertex fields with $f_u-f_v=1$. Here we use the energy convention
$E(f)=f^\top BHB^\top f$. The minimum with the physical $H$ is
$1/R_{uv}$. [Why the reciprocal gives the distance](../2026-12-GRC-V4-Geometric-Energy/2026-12-GRC-V4-Geometric-Energy.md#2-what-the-full-distance-table-determines)

In the reference graph the minimum before the cut is $k+1$. The extra
unit edge contributes exactly $(f_u-f_v)^2=1$ for every trial field.
Suppose the occupied structural Hodge obeys $H\succeq\alpha I$ and the
released Hodge obeys $H'\preceq\beta I$ with positive $\alpha,\beta$.
The physical occupied minimum is at least $\alpha(k+1)$. Testing the
released form on the surviving reference minimizer gives an upper bound
$\beta k$. Taking the ratio gives

$$
\frac{R_{\mathrm{released}}}{R_{\mathrm{occupied}}}\ \ge\
\frac{\alpha}{\beta}\left(1+\frac1k\right).
$$

In the bounded nine-port sector, $H=I+Z/2$ with $Z$ positive
semidefinite and with maximum absolute row sum less than $1/64$ in
both states. Hence $\alpha=1$ works and $H'\prec(129/128)I$.
There are at most eight surviving bonds at either endpoint. A trial field
equal to one at $u$ and zero elsewhere costs at most eight on the
surviving reference graph, so $0<k\le8$. It follows that

$$
\frac{R_{\mathrm{released}}}{R_{\mathrm{occupied}}}>\frac{9/8}{129/128}
=\frac{48}{43}.
$$

The strict inequality comes from the strict target history bound. The
constant can be approached if parallel edges on distinct ports are
allowed: start with nine parallel unit bonds and zero history, remove one,
and choose released history $zI$ on the remaining eight. The ratio is
$9/[8(1+z/2)]$ as $z$ tends up to $1/64$. This is a sharp bound over
these allowed *structural forms*. A particular release map may constrain
the target further. The bound concerns the removed bond's own endpoints.
It also explains why the profile matters in §1: the newborn Candidate C
reference is $1/256$. Its bare cut gives the much smaller ratio
$2/(256/129)=129/128$.

## Appendix B. Why the first read changes sign

Let $B$ be the vertex-by-edge incidence matrix with positive sign at
the tail. Write the initial stock as $C=\varepsilon p$ and the three
stock drops, in units of $\varepsilon$, as $d=B^\top p$. On our path
the first and third drops are both 64. Write $m$ for the middle one.
For the chosen orientations,

$$
d=(64,m,64)^\top,\qquad
M=B^\top B=\begin{pmatrix}2&1&0\\1&2&1\\0&1&2\end{pmatrix}.
$$

The diagonal counts the two endpoints of a bond. Adjacent columns have
their shared site at the same end of their arrows, giving the two
positive cross-entries. The site-pressure law is
$s(x)=(x-2)^3-(x-2)$, with slope 11 at zero stock. The initial weights
and references are one, and history is zero. To first order in
$\varepsilon$, the coefficient of $\varepsilon/1024$ in the incoming
current is therefore $y=(11I-M/64)d$. The 11 comes from the local
pressure slope, the $M/64$ from the neighbor term, and $1/1024$ from
the transport coefficient. The A read-back gain correction vanishes in
the zero-stock limit. [Coefficients of the Candidate A read](../../substrates/2026-11-GRC-V4/appendix-h-spark-certificates.md#h42-candidate-a-read-and-writer)

Continuity writes $C'=C-4BJ$. Thus the leading vector of stock drops
at the fresh read is $d_1=d-My/256$, since $4/1024=1/256$. The
written mobilities tend to one and the written history tends to zero
with $\varepsilon$. The coefficient of the fresh current is
$(11I-M/64)d_1$. With $m=1$ the first pair of signed middle
coefficients is approximately $+8.969,-51.783$. With $m=9$ it is
$+96.719,+28.469$. This calculation explains the choice of seeds.
The finite-input tests use the ordinary nonlinear read, including the
mobility and carrier writers, again at the second beat.

**Is a formation decision waiting ahead of the cut?** On the intact
tree the unit flows for a two-arm contact are unique. At either middle
site both arms point in or both point out. The inner product of the two
test flows toward that site is thus the corresponding *adjacent* entry
of $H^{-1}$. At the intact-path decisions in §3 the written $H$ is
positive definite and tridiagonal with positive adjacent entries.
For example $(H^{-1})_{12}=-H_{12}H_{33}/\det H<0$. The other adjacent
entry has the same sign. Both possible donor triangles are obtuse at
their middle site, excluding contact for every slot choice. After the
cut each component has only one edge. This accounts for the complete
growth opportunity in these examples. [Testing donor faces](../2026-12-GRC-V4-Interface-Contact/2026-12-GRC-V4-Interface-Contact.md#2-where-two-interfaces-meet)

This edition draws on the December edge-removal investigation and the
four-site cold-path experiment in *Mechanics of edge and site
retirement*. The immediate newborn comparison, the second distribution
of the same charge, and the measurement of return transfer connect those
results to the public series. [Source notes and reproduction](example/README.md#sources-and-scope)
