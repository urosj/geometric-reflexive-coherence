# Worked example · When do two free ports meet?

There are two occupied bonds, $u\to w$ and $w\to v$. Watch the two free
ports numbered 2 at $u$ and $v$. First draw the places assigned to the
ports. Then let the graph take one ordinary beat and draw them again.
[Interfaces and contact in GRC9v4](../2026-12-GRC-V4-Interface-Contact.md)

## Try the triangle before the beat

Put the two outer sites at $(-1,0)$ and $(1,0)$ and the middle site at
$(0,h)$. This reproduces the drawings in Figure 1. Both squared arm
lengths are $1+h^2$, and the squared distance between the outer sites
is 4. Half of the sum of the first two numbers minus the third gives
$c=h^2-1$. Varying just $h$ lets us watch two interfaces move on the page
without yet choosing a resource state.

Open Python in this directory and try the calculation.

```python
from fractions import Fraction
from verify_contact import contact_faces

for height in [Fraction(2, 3), Fraction(1), Fraction(3, 2)]:
    arm_squared = 1 + height**2
    cross = (2 * arm_squared - 4) / 2
    result = contact_faces(arm_squared, arm_squared, cross)
    print(height, cross, result["status"], result["gap_squared"])
```

| Height | Cross term $c$ | What the drawing shows | Squared gap |
| ---: | ---: | --- | ---: |
| 2/3 | −5/9 | Separated segments | 25/81 |
| 1 | 0 | Meeting on the base | 0 |
| 3/2 | 5/4 | Meeting in the interior | 0 |

At height $2/3$ the two ends of the segments are at $-5/18$ and $5/18$
on the horizontal axis. Their separation is $5/9$, which you can check
against the first row without calculating a matrix inverse. The source
code obtains the faces by clipping the lines of equal distance. In the
last two rows it returns the meeting point in **arm coordinates** with
the middle site as origin, so the pair of numbers it returns uses a
different basis from the picture. [Contact test and coordinates, §2](../2026-12-GRC-V4-Interface-Contact.md#2-where-two-interfaces-meet) · [Clipping the two faces](verify_contact.py#L61)

## Follow the free ports on the graph

Run the following command from this directory. The programs use only the
Python 3 standard library and the accompanying files.

```sh
python3 -B verify_contact.py
```

First look at the two rows headed *Incoming* and *Next read*. The
cross term goes from approximately $-4.439808\times10^{-16}$ to
$+2.292618\times10^{-14}$. Both values would print as zero to six decimal
places. The program checks the sign using exact fractions or rational
enclosures. It also checks that the two other angle tests are positive.

| Squared distance | Incoming | Next read |
| --- | ---: | ---: |
| $u$ to $w$ | 0.999877945 | 0.999955095 |
| $w$ to $v$ | 0.999877945 | 0.999955095 |
| $u$ to $v$ | 1.999755889 | 1.999910190 |

These displayed distances are rounded. Each increases. Use the exact
values for $c$ from the program if you want to recover the contact test
by subtracting squared distances. Rounding the three distances *before*
the subtraction would swamp the change in sign.

1. **Find the ports.** Each outer site uses slot 1 for its bond to the middle. Slots 2 and 3 are free in the same row. The catalogue accepts both common labels. Open the four-cycle example to see how keeping the *middle site* in the record changes the answer for the very same two free slots. [Port catalogue](verify_contact.py#L113) · [Static examples](verify_contact.py#L187) · [Compatibility, §3](../2026-12-GRC-V4-Interface-Contact.md#3-which-free-ports-can-use-these-interfaces)
2. **Follow the physical beat.** The function `fixed_read` returns both the current that transports resource and the edge signal that writes geometry. In `check_persistent_beat`, follow that signal into the off-diagonal entry of the writer. Two consecutive partial sums for $e^{-1}$ bound the part of the old carrier that survives. At the end, the program compares all three pairs of sites at the two reads. [Read in code](contact_read.py#L276) · [Persistent beat in code](verify_contact.py#L251) · [One beat, §4](../2026-12-GRC-V4-Interface-Contact.md#4-one-beat-that-brings-the-interfaces-into-contact) · [V4 ordinary maps, §H.5](../../../substrates/2026-11-GRC-V4/appendix-h-spark-certificates.md#h5-the-five-complete-ordinary-maps)
3. **Change one starting condition.** Keep the old carrier and set all resources to 3. The current is zero, so the old negative cross term simply decays. It keeps its sign at every finite beat. Then set the carrier to zero as well. This gives exact midpoint contact from the start, and the proposed positive debit has no carrier material to draw on. [Control states in code](verify_contact.py#L302) · [What a new bond would require, §6](../2026-12-GRC-V4-Interface-Contact.md#6-what-a-new-bond-would-require)

The program also tests point and missing faces on a triangle with a weak
reference bond. Its outer sites are already adjacent, so the triangle
tests the geometry and is excluded from the catalogue of possible first
connections. A separate conditional calculation gives a unit path a
specified new edge and checks the updated triangle by two methods.
[Whole-component geometry](verify_contact.py#L24) · [Conditional endpoint update](verify_contact.py#L332)

## Compare two ways of reconstructing geometry

```sh
python3 -B verify_reconstructed_contact.py
```

In the coupled implicit profile (CI), the flat and the geometry it produces
must agree in the same read. In the operator split profile (OS), the first
read predicts the geometry, and the second read at that geometry supplies
the transport current. For each profile, compare the stage that *supplies
the current* with the corresponding stage at the next resource.
[Reconstruction in the paper, §5](../2026-12-GRC-V4-Interface-Contact.md#5-contact-with-reconstructed-geometry) · [Stage selection in code](verify_reconstructed_contact.py#L88)

The program tests four starting states under each profile. The
asymmetric input and its reflection reach interior contact. A symmetric
excess at the middle site leaves the faces separated for the measured
beat. The uniform control stays at exact boundary contact. The two
profiles use different procedures, so the checker certifies their results
separately. [Root and error bounds](verify_reconstructed_contact.py#L29) · [One-beat comparisons](verify_reconstructed_contact.py#L112)

Both programs accept `--output FILE`. For example,
`python3 -B verify_contact.py --output contact.json` records the exact
face coordinates, the finite gap or missing-face result, the resource
update, and the bounds used to compare the two reads. The reconstruction
program saves the eight cases and their implicit-root or two-pass bounds.

## Try two ports with different neighbors

At the ends of the four-site chain $a	o b	o c	o d$, select the free
slots numbered 2. They have no common neighbor. Appendix B lets the slot
at $a$ use its bond to $b$ and the slot at $d$ its bond to $c$. The first
question is whether the $ab$ and $cd$ faces of the resulting tetrahedron
share a point. [The broader policy and its derivation](../2026-12-GRC-V4-Interface-Contact.md#appendix-b-contact-without-a-common-neighbor)

```sh
python3 -B verify_distant_contact.py
python3 -B verify_distant_beat.py
```

1. **Read the four weights.** The static checker labels $a,b,c,d$ as 0, 1, 2, 3. On the unit path it gives $(1/2,0,0,1/2)$ for their common equidistant point. Half the weight on each endpoint places the point at the midpoint of the side joining them. Give the neighboring bonds a small positive or negative coupling and watch the two middle weights. When all four weights are positive, the point is inside. When a weight is negative, the point has left the tetrahedron. [From distances to weights](verify_distant_contact.py#L35) · [Three fixed geometries](verify_distant_contact.py#L116)
2. **Look at which arms gave the answer.** On the same wiring, free slot 3 at site 2 shares its row with two occupied bonds. In one of the checked geometries, the port pair at sites 0 and 2 has two records. One has meeting faces and one does not. The program keeps both records. It also checks the outer ports on an eight-bond unit path to show how far boundary contact can reach. [Choosing arms](verify_distant_contact.py#L71) · [Comparing eligible records](verify_distant_contact.py#L164)
3. **Run an ordinary beat.** The second program replaces the chosen static perturbations with a geometry written by the current. Start at `path_read` and follow the three edge signals into the source. The middle two weights begin below zero and become positive at the next read. On a uniform-resource control with the same initial carrier, the faces stay separated at every finite beat. [Three-bond read](verify_distant_beat.py#L43) · [Inner weight calculation](verify_distant_beat.py#L61) · [One beat and its control](verify_distant_beat.py#L74)

These two appendix programs also accept `--output FILE`. The static check
records the selected arms, the squared distances and the weights for each
case. The dynamic check records the incoming and next geometries and the
bounds used to certify the sign change. These four-site results were
derived for Appendix B.

## Compare nearby partners and the effects of a bond

Run `python3 -B verify_distant_contact.py` and look at the final table.
Three branches of three bonds each join the same sites. At free slot 2,
the site at the far end of all three branches is geometrically closer
than either eligible partner two bonds away. The `Starting R` column gives
their **squared** Hodge distances, 1 and 10/9. As a control, the program
also checks free slot 3 on the eight-bond unit path. There the shared-neighbor
partner is closer, with squared distance 2 against 8.

Now follow the same existing bond down a column. Adding a unit bond
between the far ends gives the same decrease on every middle bond. Adding
it to the two-step partner gives a larger decrease on its own branch and
a smaller one on the other two. The code constructs each proposed geometry
separately from the original, recomputes all 28 pairwise distances, and
checks the changes against the formula in Appendix A. These are geometric
comparisons. The physical state with uniform resource and an empty carrier
would still need material to fund a birth.
[Exact comparison in code](verify_distant_contact.py#L207) · [Partner distances in the paper](../2026-12-GRC-V4-Interface-Contact.md#can-a-site-three-bonds-away-be-closer-than-one-two-bonds-away) · [Effects of each bond](../2026-12-GRC-V4-Interface-Contact.md#what-would-either-new-bond-tighten)

The original proofs and cases for the common-neighbor policy are in
`GRC9V4-DistancesAndTopologyDynamics/synthesis/paper/interface-contact`
at revision `c04b746e6dc86fbc9725f4be9f04be26c1f2b7fa`. The shared
arithmetic and fixed read in this directory are adapted from the public
energy example so this example can be run on its own. [Geometric energy companion](../../2026-12-GRC-V4-Geometric-Energy/example/README.md)
