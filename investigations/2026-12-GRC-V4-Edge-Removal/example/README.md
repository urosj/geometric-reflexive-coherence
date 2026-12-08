# Worked examples · What can a released bond still do?

The first example removes a newly formed bond at a chosen instant. The
second follows an occupied bond to the instant at which a proposed
release rule acts. Run these commands from this directory in a checkout
of the repository. Both programs use the Python 3 standard library.
The first also reads the public companion from the preceding paper
so that the three-site state is the very one used at formation.
[When does a bond let go? Edge removal in GRC9v4](../2026-12-GRC-V4-Edge-Removal.md)

## Cut the bond that just formed

```sh
python3 -B verify_newborn_cut.py
```

Look at the rows headed *original* and *bare_cut*. In both rows slot 2 is
free at each endpoint and the only route between them passes through the
middle site. Yet the donor amount has gone from $1/256$ to zero and the
squared gap has gone from zero to $1/132098$. To see why, ask the two
old bonds to supply one unit in their common forward direction.

```python
from verify_newborn_cut import formation, release_newborn

original = formation.prepared_path()
triangle = formation.build_target(original, formation.path_query(original))
bare_cut = release_newborn(triangle)
q = [1, 1]
print(formation.apply(original.history, q))
print(formation.apply(bare_cut.history, q))
```

The first vector has $1/128$ in each entry. The second is exactly zero.
The path spent its preparation when it made the bond. The bare cut
returns the ports to the free set. The *refund* row additionally puts
the original debit back on the two arms. Compare the last column to
see which edit also recovers the original ordinary beat. The reported
$c$ is the inner product of the two arms at the middle site. A negative
value puts the interfaces on opposite sides of the midpoint. The
squared gap in the table is a distance **between interfaces**.
$R_{uv}$ is a squared distance **between sites**.
[Geometry on the released path](../2026-12-GRC-V4-Edge-Removal.md#appendix-a-geometry-on-the-released-path) · [Reading the arms, gap and donor](verify_newborn_cut.py#L36) · [Charge and material at formation](../../2026-12-GRC-V4-Bond-Formation/2026-12-GRC-V4-Bond-Formation.md#3-at-what-point-does-a-bond-appear)

To inspect exact fractions for all three currents on the triangle or
for the two currents on the path, run
`python3 -B verify_newborn_cut.py --output cut.json`. Each row records
its own currents and final stocks. The script's last check illustrates
the separate unit-reference bound in Appendix A using parallel edges.
[Matched edits in code](verify_newborn_cut.py#L91) · [Checking the distance bound](verify_newborn_cut.py#L70)

## Follow the middle current

```sh
python3 -B verify_reversal.py
```

Focus on the middle of the four-site path. The orientation $2\to3$
is the same for both runs. The first run reads about $+8.969$ at tick
zero and $-51.783$ at tick four, in units of $\varepsilon/1024$. Those
are the current used for the four-tick write and the fresh current at
its completion. Under the reversal rule the middle bond comes out at
that boundary. The bonds $2\to1$ and $4\to3$ survive, and each pair
keeps its two sites.

Read the second run down to tick eight. Its sign sequence is positive,
positive, negative. The graph, total charge, cold history and decision
rule are the same in both runs. The extra initial resource difference
between 2 and 3 lasts one more beat. The program checks that growth
has no prior event on **each** intact-path query. On this tree every
two-arm donor points to an obtuse angle in the current distance
triangle. After release each component has only one edge.
[The two starting distributions](../2026-12-GRC-V4-Edge-Removal.md#3-how-can-the-same-bond-let-go-a-beat-later) · [Ordinary read and writers](verify_reversal.py#L202) · [Testing all donor arms](verify_reversal.py#L241) · [Checking the two event traces](verify_reversal.py#L319)

## Keep the reversing bond for one more beat

In the first run, read the line headed *next four ticks*. This is a
fork at tick four. Both branches have already completed their first
ordinary write and have identical stocks. In the released branch,
every current in the left pair goes between sites 1 and 2, so the pair's
net exchange is exactly zero. In the held branch the same two sites
gain resource through the surviving $3\to2$ flow.

You can recover the amount from the printed current alone. Use its
sign in the original $2\to3$ orientation, undo the display scale and
multiply by the duration. This prints the return transfer in units of
$\varepsilon$.

```python
scaled_middle_current = -51.782733917   # Rounded only for this hand check.
print(-4 * scaled_middle_current / 1024)
```

The program computes the transfer from the full interval for the
current. It also checks the stocks of the two sites after each write.
Its enclosure for the gain on the held graph, divided by $\varepsilon$,
is strictly between $0.20227630436420$ and $0.20227630436421$.
[One beat on each wiring](../2026-12-GRC-V4-Edge-Removal.md#4-what-would-the-reversing-bond-have-carried) · [Measuring the exchange](verify_reversal.py#L302)

## Sources and scope

The initial path and formation event of the first program come directly
from the preceding paper. Its prescribed cuts act before any ordinary
write on the newborn. The second program evaluates the four-site
Candidate A equations using outward-rounded rational intervals. For
example, it retains enough precision to decide the tiny cross terms
that exclude contact. The two distributions were also run through the
source investigation's ordinary and pruning routines. All four decisions
and the signed middle currents agreed with the teaching program.
[Public formation example](../../2026-12-GRC-V4-Bond-Formation/example/README.md) · [Candidate A transport and mobility](../../../substrates/2026-11-GRC-V4/appendix-h-spark-certificates.md#h42-candidate-a-read-and-writer) · [Persistent carrier writer](../../../substrates/2026-11-GRC-V4/appendix-h-spark-certificates.md#h5-the-five-complete-ordinary-maps)

The source project is `GRC9V4-DistancesAndTopologyDynamics` at revision
`62e82b3df39d2bce9cb53d66952819bce650237a`. Three passages locate the
results behind the edition.

- *What changes when a relation is removed?*, §4
  (`synthesis/paper/edge-removal/draft.md`), proves the unit-reference
  endpoint bound and gives the parallel-edge family that approaches it.
- *Mechanics of edge and site retirement*, §§2–5
  (`06-SelfAssembly/00-mechanics-of-pruning.md`), gives the release rule,
  its target in both lifecycle roles, and the cold four-site case with
  the first distribution. *Can ordinary evolution exhaust an attachment?*,
  §1 (`synthesis/paper/edge-removal/persistence.md`), explains the
  positive conductance of a functioning bond at either current sign.
- *Formation and release* (`06-SelfAssembly/formation-and-release.md`)
  develops the funding question when more than one route could have paid.
  Here the Candidate C comparison uses the known single debit on the
  published three-site path. The second four-site distribution and the
  measurement of return flow were added for this edition.

The teaching programs check the pictured graphs. In particular, the
reversal example can resolve every growth and pruning decision on these
paths without implementing general formation, spark, or site retirement.
The question of a physical cause for rupture is open even when the
specified event and its next beat are fully reproducible.
