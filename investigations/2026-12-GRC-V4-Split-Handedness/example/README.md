# Worked example · Which daughter gets the bond?

Follow a current into an occupied port and watch which socket the proposed
rule gives to the new core bond. Then follow a later bond through a second
split. The two calculations use the same nine-port chart. [Which way does a site split?](../2026-12-GRC-V4-Split-Handedness.md)

Run the example from this directory. It uses the Python 3 standard library.

```sh
python3 -B verify_split_handedness.py
```

## Give one port a current

The program starts just after the ordinary write, with the original
parent still present. Read a positive current **into** that parent.
Port 2 lies in row 1, column 2. Its old bond follows column 2 to the
second satellite. Suppose its old row tells the new core bond which
column feels the load. At this satellite the address is then row 2,
column 1, which is port 4. Try looking up the satellite's socket in
the two complete wirings. [Where the old bond goes, §1](../2026-12-GRC-V4-Split-Handedness.md#1-which-socket-will-join-the-second-daughter-to-the-core) · [Building the two spines](verify_split_handedness.py#L22)

```python
from verify_split_handedness import decision, spine_ports

for hand in (-1, +1):
    print(hand, spine_ports(hand), spine_ports(hand)[1])

print(decision({2: 1}))
print(decision({2: -1}))
```

The three ports printed for each hand are in satellite order. Only
the negative hand gives port 4 to the second satellite. The calls to
`decision` return the score followed by the hand. The two answers are
`(1, -1)` and `(-1, 1)`. The numbers in the input are multiples of
one small positive current. All unlisted ports are occupied and have
zero current in this example. The signed sum compares the load on
the three sockets of one complete wiring with the load on the three
sockets of the other. [One current and three bonds, §2](../2026-12-GRC-V4-Split-Handedness.md#2-how-can-one-current-choose-three-bonds) · [Tracing each load back to its old port](verify_split_handedness.py#L29)

Keep the input `{2: 1}` and call `decision({2: 1}, exchange=True)`.
This time the same inward current loads the other free column on the
second satellite. That gives port 6 and the positive hand. This switch
in the code is the material choice being tested. The graph supplies
the two wirings, and either coupling can act on exactly the same read.

The *six unequal inward currents* row gives a different kind of puzzle.
Currents at ports 2, 6 and 7 are respectively 1, 2 and 9 in common
units. Those at ports 3, 4 and 8 are 3, 4 and 5. All six differ, yet
both sums are 12. The program returns `(0, None)`. This candidate
policy defers the parent's split at exact cancellation. It uses exact
integer multiples throughout. A numerical interval that still permits
both zero and a strict bias would require a sharper calculation.
[An eligible parent at a tie, §3](../2026-12-GRC-V4-Split-Handedness.md#3-can-an-eligible-parent-have-no-preference) · [Decision in code](verify_split_handedness.py#L46)

## Find the pressure drop on the tree

Where could the port-2 inflow come from? Put one unit at each of the
22 sites in Appendix A. Move $1/64$ of a unit from the outermost site
of arm 2 to its neighbor one step closer to the parent. The parent and
its nine neighbors all still have stock 1. Read the nine pressure
differences, taking neighbor pressure minus parent pressure.

```python
from fractions import Fraction
from verify_split_handedness import tree_pressure_drops

drops = tree_pressure_drops(Fraction(1, 64))
print([str(drops[p]) for p in range(1, 10)])
```

Only the second entry is nonzero and reads `1/64`. Multiply each
entry by the shared positive pressure coefficient $(w+z/2)/64$ to
recover the physical differences. On arm 2 the on-site pressures
cancel, and the stock excess one step beyond the neighbor raises its
pressure. Positive conductance gives an inward current there. Repeat
with `Fraction(-1, 64)` to exchange the two outer stocks and reverse
the current at unchanged total stock. The fraction was chosen for hand
arithmetic on the prescribed tree. The predecessor argument in the
source applies for sufficiently small perturbations without specifying
a numerical radius. [The tree and its pressure law, Appendix A](../2026-12-GRC-V4-Split-Handedness.md#appendix-a-where-could-a-single-inward-current-come-from) · [Pressure differences from the 21 bonds](verify_split_handedness.py#L82)

## Follow the bond through two splits

The second half begins with two founders, A and C, from the recorded
comparison. Both split at tick 4. At tick 8 three new bonds connected
their third daughters, `A.s3` and `C.s3`. Look at the one that formed
through their common neighbor `g6`. At both ends the existing bond to
`g6` was on port 9. That fixes the row in which the new bond needs a
vacant socket. [Why the donor row matters](../../2026-12-GRC-V4-Interface-Contact/2026-12-GRC-V4-Interface-Contact.md#3-which-free-ports-can-use-these-interfaces)

```python
from verify_split_handedness import follow_refill, refill_sockets

for founder_hand in (-1, +1):
    print(refill_sockets(founder_hand)["g6"])
    print(follow_refill(founder_hand)["g6"])
```

Each pair is ordered A end first, C end second. In the fixed-negative
run the inherited bond on port 9 and the core bond on port 8 leave
port 7 free. The first call gives `(7, 7)`. Both ends of the new bond
therefore go to first daughters when these sites split at tick 12.
In the signed-current run the founders took the positive hand. Their
core bonds occupied port 7, leaving port 8 free. Both ends of the
new bond now go to second daughters.
[The recorded two-split comparison, §4](../2026-12-GRC-V4-Split-Handedness.md#4-where-does-the-choice-show-up-two-decisions-later) · [Vacancy at tick 8](verify_split_handedness.py#L61) · [Inheritance at tick 12](verify_split_handedness.py#L74)

The bond formed through `g2` uses ports 1 and 1 in both runs and always
goes to first daughters. Thus the `g2` and `g6` bonds reach the same
pair of sites in the fixed run and different pairs in the signed-current
run. The run record gives 114 bonds and two other pairs joined twice in
each graph. Count each occupied pair once, however many bonds it carries.
This gives $114-2-1=111$ pairs in the fixed run and
$114-2=112$ in the signed-current run.

## Sources and scope

The canonical four-site split gives the two internal wirings and the
port-preserving map for every old edge. The current example starts with
a prescribed fresh read at an eligible parent. The paper's appendix
constructs a setting in which a sufficiently small single-port current
can arise. [Published GRC9v4 split, Appendix A.6.1](../../../substrates/2026-11-GRC-V4/appendix-a-nine-port-specialization.md#a61-boundary-reservation-and-primary-chiral-spine) · [Origin of the current, Appendix A](../2026-12-GRC-V4-Split-Handedness.md#appendix-a-where-could-a-single-inward-current-come-from)

The source investigation is `GRC9V4-DistancesAndTopologyDynamics` at
revision `62e82b3df39d2bce9cb53d66952819bce650237a`. Three files in
`synthesis/paper/split-handedness/` give the arguments behind the example.

- `draft.md`, §§2–3, proves the obstruction at a marked parent fixed by
  a reflection that exchanges the two possible hands.
- `current-and-spine.md`, §2, derives the pressure difference on one
  arm and the local argument for an ordinary predecessor. In
  `coordinated-split.md`, §3, the added outer leaves let each arm's
  stock perturbation preserve the total. The same section gives the
  six unequal currents that cancel.
- `coordinated-split.md`, §§1–2, gives the two local couplings and the
  balanced three-bond displacement. The CPU implementation and its
  independent verification routines are recorded at
  `ce67c31716c07299aba974dc05844513f89e1c6b`.

The cold comparison is in
`05-InnerOuterPattern/analysis/05-18/05-18-10-supplier-replacement/split_handedness/`.
Its `README.md` traces the three donor routes. Its `findings.json` records
the graph counts, and `archive.json` identifies the two runs and their
verified replay. The teaching program takes the founders' observed
hands, the recorded births and the two other double bonds as data.
It reconstructs the forced vacancy, routes each endpoint and checks the
distinct-pair totals. The original CPU runs also evolved the stocks and
currents, tested contact and funding, and admitted the complete splits.
