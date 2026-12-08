# Which way does a site split? Split handedness in GRC9v4

Uroš Jovanovič · December 2026 · Research investigation · [CC BY-SA 4.0](../../LICENSE)

## Abstract

A site is ready to split. Current enters through its second port. We
already know which daughter will inherit that bond. What could the
current decide if the inheritance is settled? In the four-site split
of GRC9v4 the second daughter has two ways to join the new core.
Choosing one fixes how the other daughters join it. We derive a rule
that lets the currents at the parent's ports choose between these
two mirror wirings. The derivation depends on which new socket an old
current loads. An equally symmetric connection gives the opposite
answer. We then follow a bond through two splits of a closed graph.
The first split leaves port 7 free in one run and port 8 free in the
other. A bond forms between the same two sites in both runs. At their
next split it reaches different daughters. Both graphs then have 55
sites and 114 bonds, yet one connects 111 distinct pairs of sites and
the other connects 112. [Worked example and code](example/README.md)

## 1. Which socket will join the second daughter to the core?

Follow the old bond on port 2 of a site whose nine ports are occupied.
Suppose the site has passed the split test. The four-site replacement
contains a new core and three daughters, called satellites in the
substrate paper. First pass the old bonds to the daughters. To see where
each one goes, lay out the parent's ports in their three rows.

| Parent's ports | First daughter inherits | Second daughter inherits | Third daughter inherits |
| --- | ---: | ---: | ---: |
| Row 1 | 1 | **2** | 3 |
| Row 2 | 4 | 5 | 6 |
| Row 3 | 7 | 8 | 9 |

The daughter keeps the port number. Our old bond therefore ends at
port 2 of the second daughter. Now join that daughter to the core.
The construction assigns **row 2** to their new bond, with the same
port number at both ends. Port 5 came down the second column and is
already occupied on the daughter. That leaves **4 or 6**. Both
choices preserve the old bond on port 2. [Boundary reservation and the two wirings](../../substrates/2026-11-GRC-V4/appendix-a-nine-port-specialization.md#a61-boundary-reservation-and-primary-chiral-spine)

Why would the choice on one daughter settle the other two? The three
new bonds must use each column once as well as each row once. Try port
4 on the second daughter. It uses column 1. The third daughter already
holds port 9 and its new bond must use row 3. Of its two candidates, 7
also uses column 1, so it must take 8. This leaves column 3 for the
first daughter, at port 3. Starting with port 6 instead gives the
other complete wiring.

| Core bond to | Positive hand | Negative hand |
| --- | ---: | ---: |
| First daughter | 2 | 3 |
| Second daughter | 6 | **4** |
| Third daughter | 7 | 8 |

Port 2 can appear again on the first daughter because each site has its
own nine sockets. The old port-2 bond still belongs to the second
daughter in both columns of the table.

These are the two **hands** of the split. Reflecting the port chart
exchanges them. The plus and minus signs name the two wirings in this
chart. The published split takes its hand as part of the event. Our
question is how the graph could supply that choice from its own activity.

## 2. How can one current choose three bonds?

Return to the old bond at port 2. We use Candidate A with persistent
carrier history. Finish one ordinary beat and read the fresh current on
each of the parent's bonds while the parent still exists. Write $I_p$
for the current at old port $p$, positive when it enters the parent.
An edge drawn with its arrow pointing out of the parent gets the
opposite sign when we read it inward. Reversing the arrow in the
drawing leaves this reading unchanged. [Candidate A current](../../substrates/2026-11-GRC-V4/appendix-h-spark-certificates.md#h42-candidate-a-read-and-writer)

Suppose only port 2 carries an inward current and the other eight read
zero. The material still needs a way for that current to act on a
particular new socket. Try the following connection. The old port's
**column** tells us which daughter receives the bond. Let the old
port's **row** tell us which column it loads on that daughter. Port 2
is in row 1, column 2. Its bond passes to daughter 2, and its current
loads column 1 of that daughter's new row. Row 2, column 1 is **port
4**. There is a reason to try this correspondence. If the second
daughter later splits, the endpoint at port 4 will go to *its* first
daughter. The original row 1 would then be readable one split later
as the column of a real bond. [A closed graph that produces the one-port current](#appendix-a-where-could-a-single-inward-current-come-from)

Make two further assumptions about the forming bonds. An inward
current favors engagement at its assigned socket in proportion to the
current. An outward current acts in the opposite direction, with the
same proportionality at every socket. The three new bonds also stay
balanced as we compare a displacement toward one wiring with a
displacement toward the other. Hold the currents fixed during this
comparison. At the beat boundary choose the complete wiring toward
which their combined load would move the sockets.
Favoring port 4 then favors the whole negative hand. Reverse the
current at port 2 and the same connection favors the positive hand.

For several currents at once we can do the same calculation with a
table. Each entry gives the **old port supplying the load**, followed
by the **new port it loads**. For example, old port 8 is in row 3,
column 2. On daughter 2 it loads column 3, hence new port 6.

| Daughter | Toward the positive hand | Toward the negative hand |
| --- | --- | --- |
| First | $4\to2$ | $7\to3$ |
| Second | $8\to6$ | $2\to4$ |
| Third | $3\to7$ | $6\to8$ |

Moving toward the negative hand engages all three sockets on the
right and gives up the three on the left. Add the inward currents on
the right and subtract those on the left. This gives

$$
P_I=(I_7+I_2+I_6)-(I_4+I_8+I_3).
$$

A positive value favors the **negative** hand, because the first sum
loads that wiring. A negative value favors the **positive** hand.
Ports 1, 5 and 9 are on the diagonal of the old chart. Their row and
column coincide, so the proposed direct connection gives them no
preference between the two available sockets. The rule uses the
signed currents on the individual bonds. Two daughters can favor one
hand and still be outweighed by a larger current on the third.
[Work out the sign on a single port](example/README.md#give-one-port-a-current)

The balance assumption has a short check. Give the first daughter a
fraction $u_1$ of engagement in its positive socket and $1-u_1$ in its
negative socket, and likewise for $u_2,u_3$. Column 1 receives $1-u_2$
at port 4 and $u_3$ at port 7. Keeping its total at one forces
$u_2=u_3$. Column 2 receives $u_1$ at port 2 and $1-u_3$ at port 8,
so $u_1=u_3$ as well. There is only one displacement left. Increasing
it favors all three positive sockets by the same amount. This explains
why their loads enter as one sum. The fractional values describe a
comparison at the decision boundary. A committed split writes three
whole bonds together.

**What singles out port 4?** We could connect the old row to the
*other* available socket on each daughter. The same port-2 inflow would
then favor port 6. This alternative also respects reflection, preserves
every old endpoint and balances the new bonds. The experiment below
uses the first connection. What feature of the forming material would
single it out remains open.

## 3. Can an eligible parent have no preference?

Imagine reflecting a parent together with its surroundings and all
the currents reaching it. Suppose the reflection leaves that entire
input, including the particular parent, unchanged. If a deterministic
rule chose the positive hand, describing the event in the reflected
chart would require it to choose the negative hand on exactly the
same input. Either choice leads to the same contradiction. A system
with that symmetry cannot select a unique hand while respecting the
reflection. A reflection that exchanges *two different parents* gives
no such contradiction. They can take opposite hands.

A tie in our sum has a second possible origin. Let port 2 carry an
inward current $2j$ and ports 4 and 8 each carry $j$, with $j>0$
and all other currents zero. Both sides of the comparison receive
$2j$. One side gets its load on one bond and the other on two, so no
reflection exchanging the sides preserves this current pattern. Here
the parent contains a distinction that the sum discards.

The signed-current policy **defers** a parent at a proved exact tie.
Another eligible parent with a strict preference can still split.
If the available numerical bounds permit both a tie and a strict
sign, the decision remains unresolved. Deferral requires proof of
equality. Even an eligible parent can keep waiting. On a closed graph
with uniform stock, every bond has zero pressure difference. Ordinary
writes leave that stock uniform, so another such write supplies no
current bias.

At a joint decision we read every eligible parent on the same incoming
physical state, before replacing any of them. The selected wiring is
also used for the held reset, the state from which the system could
restart. Each state transfers its own resource and history, and both
targets must pass their checks before the split commits. In the
equal-share example below the core starts with zero stock and each
daughter receives a third of its parent's stock under either hand.
[Whole-lifecycle completion](../../substrates/2026-11-GRC-V4/appendix-a-nine-port-specialization.md#a64-whole-lifecycle-completion-and-legacy-boundary)

## 4. Where does the choice show up two decisions later?

Start two runs from the same closed ten-site seed. Both use four-tick
ordinary writes and allow splits and bond formation. One run gives every
eligible split the fixed negative hand. The other lets the fresh
currents choose by §2. At tick 4 the same four founders split. Every
current score is strictly negative. The current rule gives all four the
positive hand. Look at just two founders, A and C, and follow their
**third** daughters, recorded as `A.s3` and `C.s3`.

**Tick 4.** On each third daughter the core bond takes port 8 in the
fixed run and port 7 in the current-selected run. Both daughters also
have an inherited bond on port 9 leading to the same middle site,
called g6. Look only at that row. With ports 8 and 9 occupied, the
fixed run leaves port 7 free. With ports 7 and 9 occupied, the other
run leaves port 8 free.

**Tick 8.** The two third daughters form a bond using the route through
g6. Each end needs a vacancy in the row of its route to g6. The bond takes
port 7 at both ends in the fixed run and port 8 at both ends in the
current-selected run. A second bond between these daughters forms through
a different middle site, g2, and takes port 1 at each end in both runs.
Names such as g6 identify the donor route. Once formed, the bond joins
`A.s3` directly to `C.s3`. Across the whole graph both runs make 33
bonds at this decision, between the same site pairs. [Why the donor row matters](../2026-12-GRC-V4-Interface-Contact/2026-12-GRC-V4-Interface-Contact.md#3-which-free-ports-can-use-these-interfaces)

**Tick 12.** The same eleven descendants split in both runs, including
`A.s3` and `C.s3`. Where do our two bonds go? Port 1 passes to the first
daughter. Port 7 also passes to the first daughter, so the two bonds
remain parallel in the fixed run. Port 8 passes to the second
daughter. In the current-selected run the g2 bond joins the two first
daughters and the g6 bond joins the two second daughters.

![The bonds formed through g2 and g6 join the third daughters of A and C at tick 8. At tick 12 they reach the same pair of first daughters under the fixed hand and two different pairs under signed-current selection.](example/split-inheritance.png)

*Figure 1. Follow two of the three bonds that formed between the third
daughters of A and C. The dashed bond, formed through g2, gives a common
reference. It keeps port 1 at both ends in both runs.*

There are now 55 sites and 114 bonds in each graph. The fixed run has
three pairs joined by two bonds apiece. Counting each pair once gives
$114-3=111$ distinct pairs. The current-selected run has two such
double bonds and hence $114-2=112$ pairs. The counts still differ if we
erase every port number and rename every site. The source investigation
also applied either tick-12 hand to each saved tick-12 input. Each
input kept its own count under both choices. The difference came from
the vacancy left at **tick 4**, when the bond we have followed did
not yet exist. [Follow the bond through two splits](example/README.md#follow-the-bond-through-two-splits)

On the next ordinary write the two graphs move resource differently.
For example, the second daughter of `C.s3` reaches stock about
$0.00088923$ in the fixed run and $0.00090762$ in the current-selected
run. The certified stock intervals differ without overlap at all 55
corresponding sites on the write into tick 16. Tick 12 was the last
completed topology decision. All fifteen splits in the current-selected
run took the positive hand over these two generations. Whether related
sites on a growing seed can come to use both hands and sustain different
patterns of growth is a further question. Here one can already trace
what a single socket choice did to the graph on which the next current
flowed. [Run record and scope of the teaching example](example/README.md#sources-and-scope)

## Appendix A. Where could a single inward current come from?

The comparison in §2 starts with one current at port 2. Could a closed
graph present such a read to an eligible parent? Give the parent nine
neighbors and give all ten sites one unit of stock. Extend each of the
six off-diagonal arms (ports 2, 3, 4, 6, 7 and 8) by two further sites
in a line. The tree now has 22 sites. Put one unit everywhere, then,
on the arm through port 2 alone, transfer an amount $t$ from its
outermost site to the site two bonds from the parent. The two stocks
become $1-t$ and $1+t$, respectively. The total is still 22. All
nine neighbors still have exactly the parent's stock, so its three row
gradients vanish and its occupied ports pass the research split test.
[Saturation and the spark candidate](../../substrates/2026-11-GRC-V4/appendix-a-nine-port-specialization.md#a5-saturation-and-the-hybrid-spark-candidate)

Why does a current appear on just that arm? With uniform positive
mobility $w$ and diagonal persistent history $Z=zI$, the Candidate A
pressure at site $i$ simplifies to

$$
\mu_i=s(C_i)-\frac{w+z/2}{64}\sum_{j\sim i}(C_i-C_j).
$$

Here $s(C_i)$ is the on-site pressure. It has the same value at the
parent and at all nine neighbors. The sum reads the stock differences
on the bonds touching $i$. The factor $w+z/2$ combines the live
mobility with the diagonal history contribution, and $1/64$ is the
gradient coefficient of Candidate A. At the parent every difference
is zero. At its port-2 neighbor the sum is $-t$, because that site
touches the richer site one bond farther out. The compensating stock
at the end of the arm lies one bond beyond this read. The neighbor's
pressure therefore exceeds the parent's by $(w+z/2)t/64$. All eight
other neighbors remain at the parent's pressure. Positive conductance
then gives just one inward current. Exchanging the two outer stocks
reverses it. [Calculate the nine pressure differences](example/README.md#find-the-pressure-drop-on-the-tree)

This calculation describes a state at a boundary. To reach it by an
ordinary write also requires compatible mobility and history. The
source investigation proves local existence of such predecessors
around a uniform state with positive carrier, for sufficiently small
$|t|$ at fixed total stock. The worked example uses the resulting sign.
The ten-site runs in §4 start from their own cold seed.
[Candidate A pressure and current](../../substrates/2026-11-GRC-V4/appendix-h-spark-certificates.md#h42-candidate-a-read-and-writer) · [Sources for the single-port construction](example/README.md#sources-and-scope)
