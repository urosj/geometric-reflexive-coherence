# Worked example · What does one unit of contrast cost?

Put three sites in a line. Hold their endpoint values one unit apart. On two
ordinary unit bonds, spreading the difference evenly costs the least. What
happens if the current changes the geometry before we try the *same* test a
second time? The first program follows that experiment on the path. The
second repeats it for two ways of reconstructing the geometry.
[Geometric energy in GRC-v4](../2026-12-GRC-V4-Geometric-Energy.md)

## Start with the middle site

Choose the test field $(1/2,0,-1/2)$. Each bond sees a drop of $1/2$
and charges its square, $1/4$. The whole graph charges $1/2$. If we share
each bond's charge equally between its ends, the middle site pays half of
*both* charges, or $1/4$. Each outer site pays just $1/8$.

Try varying the middle value in Python. Run this from the example directory
so the import finds the accompanying arithmetic.

```python
from fractions import Fraction
from energy_algebra import incidence, mv, transpose

B = incidence(3, [(0, 1), (1, 2)])
half = Fraction(1, 2)
for middle in [0, Fraction(1, 4), half]:
    drops = mv(transpose(B), [half, middle, -half])
    left, right = [drop**2 for drop in drops]
    site_costs = [left / 2, (left + right) / 2, right / 2]
    print(middle, left + right, max(site_costs))
```

| Middle value | Total cost | Largest site cost |
| ---: | ---: | ---: |
| 0 | 1/2 | 1/4 |
| 1/4 | 5/8 | 5/16 |
| 1/2 | 1 | 1/2 |

The endpoint contrast stays one in all three rows. Moving the middle value
by $x$ adds $2x^2$ to the first row's total and $x^2$ to its middle-site
cost. That proves why zero is the best middle value, including values
between the ones we tried. The reciprocals of the two minima give squared
distances of 2 and 4. One asks how far a field can separate the ends with
one unit of energy in total. The other gives every site a unit of its own.
[Global energy, §§1–2](../2026-12-GRC-V4-Geometric-Energy.md#1-a-contrast-on-two-bonds) · [Local budgets, §3](../2026-12-GRC-V4-Geometric-Energy.md#3-where-the-energy-is-assigned)

## Let the graph change its own costs

From this directory, run the first program using Python 3 and its standard library.

```sh
python3 -B verify_energy_geometry.py
```

1. **Try the two signs from the paper's opening.** A coupling makes the cost on one bond depend on the drop on its neighbor. Changing the coupling from $+1/1024$ to $-1/1024$ leaves both occupied-bond lengths identical. The first two lines of output show the unit-contrast cost change from $1025/2048$ to $1023/2048$. The program checks both values against the direct endpoint distance, using the full geometry. [Signed-bond calculation](verify_energy_geometry.py#L435) · [What the full table determines, §2](../2026-12-GRC-V4-Geometric-Energy.md#2-what-the-full-distance-table-determines)
2. **Follow one physical beat.** Start again with unit bonds. This time the physical resource is $(9/4,2,7/4)$. In `first_pc_beat`, the total current moves resource, and the read's edge signal, called the *flat*, supplies the carrier writer. In `check_ordinary_path`, follow that signal into the next geometry. The program encloses $1-e^{-1}$ between consecutive partial sums of its alternating series, so it can check the sign of the change with rational arithmetic. The same test field now costs more and both endpoint distances shrink. [One beat in code](energy_algebra.py#L256) · [Measure the next geometry](verify_energy_geometry.py#L586) · [Worked derivation, §5](../2026-12-GRC-V4-Geometric-Energy.md#5-one-beat-on-a-three-site-path) · [V4 ordinary maps, §H.5](../../../substrates/2026-11-GRC-V4/appendix-h-spark-certificates.md#h5-the-five-complete-ordinary-maps)
3. **Find the site that sets the limit.** The function `local_certificate` checks that the proposed field attains the claimed cost. It then uses a weighted average of site costs as a lower bound for *every* competing field. On the path, putting all the weight on the middle site makes the bound exact. On the cycle, the two sites holding the contrast share that role. The program checks twelve such optima and includes the field, site costs, and weights for each in the optional output. [Optimality check](verify_energy_geometry.py#L198) · [Cycle calculation, §4](../2026-12-GRC-V4-Geometric-Energy.md#4-a-cycle-that-changes-local-distance)
4. **Try a reading the two sites cannot produce.** On two parallel bonds, give one bond a positive value and the other a negative one. A row at their shared site can distinguish them. Replace those independent bond values by differences of site values, and the two differences must agree. In `check_row_probes`, look for the output $(1,-1,0)$. Its edge cost is one, and the scalar constraint has no solution. [Parallel-bond check](verify_energy_geometry.py#L494) · [Directional readings, §6](../2026-12-GRC-V4-Geometric-Energy.md#6-which-row-readings-a-scalar-field-can-realize) · [Nine-port row rule, §A.4](../../../substrates/2026-11-GRC-V4/appendix-a-nine-port-specialization.md#a4-fixed-row-basis-differential-backend)

## Compare two reconstructed geometries

```sh
python3 -B verify_c_reconstructions.py
```

The same three-site path now starts each beat by constructing its geometry
from the resource. In the coupled implicit profile (CI), the flat must
agree with the reading its own geometry produces. In the operator split
profile (OS), a first reading predicts the geometry and a second reading
supplies the current. For each profile the program measures the geometry
that supplies the current, updates the resource, and measures that same
stage on the following beat. [Profile comparison, §7](../2026-12-GRC-V4-Geometric-Energy.md#7-checking-the-path-with-reconstructed-geometry) · [The two stages in code](verify_c_reconstructions.py#L250)

Read the `equilibrium` rows first. With resource $(2,2,2)$, each site sees
the same potential. The current vanishes and both distances stay fixed.
In the six nonuniform cases the changes are small enough that rounding both
distances to six decimal places would hide them. The program prints the
*differences* and checks that the upper bound after the beat is strictly
below the lower bound before it. The appendix proves why the residual bounds
enclose the implicit solution even on the asymmetric input.
[Root enclosure](verify_c_reconstructions.py#L182) · [Endpoint energy calculation](verify_c_reconstructions.py#L222) · [Bounds in the paper](../2026-12-GRC-V4-Geometric-Energy.md#appendix-bounds-for-the-reconstructed-read)

Both programs accept `--output FILE` to save their complete results as JSON.
The first records the inputs and checks for ten graphs and twenty-two
structural states, plus the opening signed-bond calculation. The second
records eight one-beat comparisons, with sixteen measured stages and the
bounds used to certify them. The original calculations were developed in
`GRC9V4-DistancesAndTopologyDynamics/synthesis/paper/energy-geometry`,
revision `1c9899683b22404b84965d0fcfc9589162ae0015`.
