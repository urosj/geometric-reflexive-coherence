# Worked example · What changes on the beat after a bond forms?

Watch the last site $v$ on the path $u\to w\to v$. A new bond would give
it a second incoming route. How much more resource would actually reach
it in one beat? Keep the incoming resource fixed, query the two free
ports, and follow both wirings from there. [From contact to bond formation in GRC9v4](../2026-12-GRC-V4-Bond-Formation.md)

Run this command from the directory containing the example. It uses the
Python 3 standard library.

```sh
python3 -B verify_bond_formation.py
```

## Find the pair before doing any arithmetic

At $u$ the bond to $w$ occupies slot 1, leaving 2 and 3 free in that
row. At $v$ the bond to $w$ occupies slot 3, leaving 1 and 2 free.
Try changing only that last occupied slot. These commands can be entered
in Python in this directory.

```python
from verify_bond_formation import path_query, prepared_path

for occupied in (3, 1):
    query = path_query(prepared_path(outer_port=occupied))
    print(occupied, query["active"], query["amount"], query["selected"])
```

With slot 3 occupied, the only active label is 2. With slot 1 occupied,
both labels 2 and 3 are active and the selected label is `None`. Each
candidate would spend the same $1/256$ on a first bond between the same
two sites. The competition rule lets both pass individually and withholds
both when they occur together. [Contact and port catalogue, §1](../2026-12-GRC-V4-Bond-Formation.md#1-which-two-ports-would-the-new-bond-occupy) · [Query in code](verify_bond_formation.py#L116)

## Account for the new edge

In the default example, a unit trip through the middle uses both arms, so
the donor direction has coordinates $(1,1)$. The program spends the full
amount available in that direction. There is still history in the
perpendicular direction $(1,-1)$. Multiply the remaining two-by-two block
by each of these vectors to see which survives. [The withdrawal, §2](../2026-12-GRC-V4-Bond-Formation.md#2-what-can-the-two-old-bonds-supply) · [Constructing the triangle](verify_bond_formation.py#L154)

The program builds the edge form on each graph independently. Its trace
is $257/128$ on both, the squared distance between the endpoints drops
from $512/257$ to $256/129$, and the energy of the resource used as a
test field increases by $1/4096$. The formation potential changes by
$-1/262144$. The two energy changes use the same spatial term with
different signs and coefficients, as derived in §3. [Event accounts, §3](../2026-12-GRC-V4-Bond-Formation.md#3-at-what-point-does-a-bond-appear) · [Computing the accounts](verify_bond_formation.py#L201) · [Checking the target faces](verify_bond_formation.py#L256)

## Read the two columns at the far endpoint

The column headed *Hold* skips the event once to give us a comparison on
the original wiring. *Form* follows the actual selected event. In both
cases $v$ starts with $11/4$ units. Multiply each incoming current by the
beat duration 32 and add it to that starting value. In Python the exact
calculation is short.

```python
from verify_bond_formation import DURATION, STOCK, run

result = run()
path = result["hold"]
triangle = result["formed"]
print(STOCK[2] + DURATION * path["current"][1])
print(STOCK[2] + DURATION * (triangle["current"][1] + triangle["current"][2]))
print(float(triangle["post"][2] - path["post"][2]))
```

The extra resource at $v$ is about $0.00013708$. In the two runs the
middle site ends with exactly $247555/82176$. If you had watched only
that site's resource, you would have missed the change in *both* of its
currents. The program also checks the same triangle on reset. That role
starts with uniform resources and reads zero current. [First current, §4](../2026-12-GRC-V4-Bond-Formation.md#4-follow-the-first-current-through-the-new-bond) · [Calculating an ordinary beat](verify_bond_formation.py#L214) · [Comparing the two outputs](verify_bond_formation.py#L266)

The number printed as `S[2,2]` is the ordinary writer's source on the
third edge. Multiply it by $1-e^{-1}$ to find the stored diagonal at the
end of the beat. Its old value was zero. In the zero-carrier control the
same writer prepares the open path. The program checks both the sign that
puts the contact in the interior and a positive amount along the donor
direction. You can also inspect `result["uniform_query"]` to see how
leveling just the resource removes the force for formation even on the
funded path. [What can keep the path open?](../2026-12-GRC-V4-Bond-Formation.md#5-what-can-keep-the-path-open) · [Writer and its two inputs](verify_bond_formation.py#L236) · [Changing the starting conditions](verify_bond_formation.py#L284)

Use `python3 -B verify_bond_formation.py --output bond.json` to keep the
exact readings. Fractions are recorded as strings. Each ordinary result
contains the two matrices `retained_history` and `writer_source`. Their
weighted sum with weights $e^{-1}$ and $1-e^{-1}$ gives the exact next
carrier. Keeping the common exponential symbolic allows the code to check
the signs and bounds without deciding equality from rounded entries.
[Read and writer equations, Appendix B](../2026-12-GRC-V4-Bond-Formation.md#appendix-b-how-to-reproduce-the-next-beat)

## Where the rule and the example come from

The source investigation is
`GRC9V4-DistancesAndTopologyDynamics` at revision
`62e82b3df39d2bce9cb53d66952819bce650237a`. Three passages specify the
parts used here.

- *From contact to formation and continuation in GRCV4*, §3
  (`synthesis/paper/formation-continuation/draft.md`), gives the maximum
  debit from the full positive-semidefinite carrier, including the case
  where it is singular.
- Report 02-24, *Finite atomic formation for A and C*, §§3–4 and §7,
  gives the Candidate C contrast rule, inhibition between conflicting
  proposals, and the conversion of a debit into a new reference.
- Report 02-29, *Edge formation integrated with native expansion*, §§3–4,
  §6 and §8, supplies the variable-reference Candidate C read, the
  resource and carrier domain, the reset convention and the calendar
  used here. The example uses its single-edge formation case.

The path with one common free label, the starting resources and history,
and the matched one-beat comparison were chosen for this edition. The
contact construction, ordinary writer and event lifecycle can also be
read directly in this repository. [Three-site contact](../../2026-12-GRC-V4-Interface-Contact/2026-12-GRC-V4-Interface-Contact.md#2-where-two-interfaces-meet) · [GRC-v4 ordinary maps](../../../substrates/2026-11-GRC-V4/appendix-h-spark-certificates.md#h5-the-five-complete-ordinary-maps) · [Event lifecycle and admission](../../../substrates/2026-11-GRC-V4/11-12-step-and-lifecycle.md#127-typed-topology-events-and-whole-lifecycle-continuation)
