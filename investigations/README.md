# Investigations

These papers take up questions from Reflexive Coherence that can be worked
through in particular examples. The geometry papers start with how the field
defines a space, then follow six graph examples into questions about changing
connections. A separate investigation asks which observations let us recognize
an identity, a spark, or a split.
[From geometry to topology](#from-geometry-to-topology) · [Open questions about pruning and split handedness](#open-questions-about-pruning-and-split-handedness) · [A minimal calculus for typed experience](2025-12-22-RCL-iteration3.md)

## Suggested Reading Order

For a quick comparison of the constructions, see the [concept index](PAPER_CONCEPTS.md).

**How does coherence give rise to a space in which two places can be near or
far?** Start with the January paper. Its worked example varies the amount of
coherence in a narrow bridge between two regions. As the bridge disappears,
so does the route between them. While the bridge exists, even a short route
can take a long time to traverse if coherence moves slowly there.
[RC Geometry: Induced Distance and Support-Derived Space](2026-01-RC-Distance-v4.md)

For basin clocks, shortcuts, and growth by refinement, see [Distance and Spacetime in Reflexive Coherence](2026-01-RC-Distance-Spacetime.md).

### From geometry to topology

On an ordinary beat, the same bonds can give different distances as
coherence flows. The first three graph papers use those distances to
measure separation, calculate geometric energy, and ask whether two
free ports can meet. Contact still leaves both ports free. The next
three papers study events that change the graph itself. Forming a bond
adds a direct route, pruning removes one, and splitting a site passes
its bonds to daughters. The papers use separate worked examples to
trace how such a change can affect later flow.

**Once the graph exists, which of two sites is closer?** The December paper
takes up January's distinction between geometry, flow, and timing on a
fifteen-site GRC-v4 graph. With every bond held fixed, one target is closer
by geometry and the other by the current carried during a beat. To measure
response, the paper moves a little resource and observes when a change
registers at the target. [Geometric, functional, and operational distance in GRC-v4](2026-12-GRC-V4-Distances/2026-12-GRC-V4-Distances.md)

**Set a test field to zero at one end of a path and one at the other. Can
you tell the least energy this requires from the lengths of the bonds?**
The energy paper takes up a two-bond example from the distance paper.
The bonds have the same lengths in two geometries, yet the minimum energy
differs. Knowing the direct Hodge distance between *every pair*
of sites is enough to recover the cost of any scalar test field on the
component. [Geometric energy in GRC-v4](2026-12-GRC-V4-Geometric-Energy/2026-12-GRC-V4-Geometric-Energy.md)

**Can two free ports meet while the sites that carry them move farther
apart?** Take the three-site path again. Draw the triangle whose sides are
the distances between its sites. Give each point to the nearest site,
including ties. The boundaries shared with the middle site give the two
outer ports their interfaces in this construction. One ordinary beat
changes the triangle enough for those boundaries to meet, even as all
three sides grow longer. [Interfaces and contact in GRC9v4](2026-12-GRC-V4-Interface-Contact/2026-12-GRC-V4-Interface-Contact.md)

**Two free ports touch. What would let current flow directly between them
on the next beat?** The formation paper follows the two existing bonds
that brought the ports together. They identify where to draw on the
graph's stored history. Once that history pays for a bond, the current
has a direct route between sites it used to reach by going through their
neighbor. [From contact to bond formation in GRC9v4](2026-12-GRC-V4-Bond-Formation/2026-12-GRC-V4-Bond-Formation.md)

**Suppose we cut the bond we just formed. Would the two ports still
touch?** Both ports are free again. If we leave the old arms with the
history they still hold, a gap opens between the interfaces. On a
four-site path we can ask a second question. If the current turns back,
should the bond let go or carry resource the other way? [When does a bond let go? Edge removal in GRC9v4](2026-12-GRC-V4-Edge-Removal/2026-12-GRC-V4-Edge-Removal.md)

**A site is ready to split. Its nine old bonds will go to the same three
daughters whichever way it splits. What could still change?** Each
daughter needs a bond to the new core, and there are two mirror arrangements
for those three bonds. Follow the current entering just one old port and
ask which socket it could favor on the daughter that inherits it.
[Which way does a site split? Split handedness in GRC9v4](2026-12-GRC-V4-Split-Handedness/2026-12-GRC-V4-Split-Handedness.md)

### Open questions about pruning and split handedness

**Pruning.** On the four-site path, the reversal rule releases a bond when
its current changes direction. Keeping the same bond lets it carry resource
back on the next beat. What property of the attachment would make it yield
at that reversal? [What the reversing bond would have carried](2026-12-GRC-V4-Edge-Removal/2026-12-GRC-V4-Edge-Removal.md#4-what-would-the-reversing-bond-have-carried)

**Split handedness.** Two ways of coupling the same incoming current to
a daughter's free sockets respect the split's mirror symmetry and select
opposite wirings. Which new socket does the old current actually load?
The comparison with a fixed hand traces a later change in neighbors to
the wiring chosen at the first split. All fifteen splits under the current
rule chose the same hand, leaving open whether related sites can come
to use both hands as the graph grows.
[How a current chooses a wiring](2026-12-GRC-V4-Split-Handedness/2026-12-GRC-V4-Split-Handedness.md#2-how-can-one-current-choose-three-bonds) · [The two-generation comparison](2026-12-GRC-V4-Split-Handedness/2026-12-GRC-V4-Split-Handedness.md#4-where-does-the-choice-show-up-two-decisions-later)

## Paper Summaries

### [RCL: A Minimal Calculus for Typed Experience](2025-12-22-RCL-iteration3.md)

This investigation develops a Reflexive Coherence Language (RCL): a minimal
calculus for typed experience. It introduces pattern witnesses, interfaces,
composition expressions, semantic equivalence, primitive experience types
(`identity`, `spark`, `split`), and operational realizability through GRC-v2.

Its main contribution is a bridge from RC phenomenology to implementation:
experience labels are not just informal names, but can be tied to witnesses,
interfaces, recognizers, supports, and graph traces.

### [RC Geometry: Induced Distance and Support-Derived Space](2026-01-RC-Distance-v4.md)

The field determines both where a path can exist and what it costs to follow
it. Coherence, its gradient, and its flux determine a metric wherever coherence
is positive. The paper then represents basins as graph vertices and shows how
the choice of edge weights encodes geometric length, modeled travel time, or
inverse accumulated flux. [From basin geometry to graph distance](2026-01-RC-Distance-v4.md#103-edge-weights-intrinsic-length-vs-operational-time)

### [Distance and Spacetime in Reflexive Coherence](2026-01-RC-Distance-Spacetime.md)

This investigation develops an earlier or companion narrative around distance,
proper time, hierarchical distance, anisotropic shortcuts from flux, and
spacetime growth as refinement. It also connects the distance story to FRC by
showing how scale-expanding hierarchies extend the picture.

Its main contribution is an accessible conceptual bridge: distance, proper
time, and growth are not independent primitives, but consequences of coherence,
support, flux, and basin hierarchy.

### [Geometric, functional, and operational distance in GRC-v4](2026-12-GRC-V4-Distances/2026-12-GRC-V4-Distances.md)

December starts from a graph with its own structural geometry. Changing which
site supplies a small transfer can reverse the direction in which a response
is detected. The graph's own current also reshapes its geometry during a
beat, bringing a pair of sites measurably closer at the next read.
Whether these graph distances approach January's continuum geodesic distance
under refinement remains open. [Worked example and code](2026-12-GRC-V4-Distances/example/README.md) · [Geometric feedback and limits](2026-12-GRC-V4-Distances/2026-12-GRC-V4-Distances.md#6-what-these-distances-can-tell-us)

### [Geometric energy in GRC-v4](2026-12-GRC-V4-Geometric-Energy/2026-12-GRC-V4-Geometric-Energy.md)

The paper asks how the cost of a scalar difference is shared among sites.
Its worked example follows one beat on a three-site path. The current changes
the geometry, making the same endpoint difference more costly on the next
read. When the paper divides the energy among sites and gives each site a
unit budget, the middle site sets the limit. [One beat on a three-site path](2026-12-GRC-V4-Geometric-Energy/2026-12-GRC-V4-Geometric-Energy.md#5-one-beat-on-a-three-site-path)

### [Interfaces and contact in GRC9v4](2026-12-GRC-V4-Interface-Contact/2026-12-GRC-V4-Interface-Contact.md)

The paper specifies which free ports can pair and uses the graph's geometry
to decide when their interfaces touch. Its worked example changes just the
initial resource distribution to test what drives contact. With uniform
resource the gap shrinks toward zero and stays positive at every finite
beat. A separate state has exact contact and zero material available from
the carrier to fund a new bond. [How one beat brings the interfaces together](2026-12-GRC-V4-Interface-Contact/2026-12-GRC-V4-Interface-Contact.md#4-one-beat-that-brings-the-interfaces-into-contact) · [What a new bond would require](2026-12-GRC-V4-Interface-Contact/2026-12-GRC-V4-Interface-Contact.md#6-what-a-new-bond-would-require)

### [From contact to bond formation in GRC9v4](2026-12-GRC-V4-Bond-Formation/2026-12-GRC-V4-Bond-Formation.md)

The paper gives one rule for forming a bond from stored history. The
worked example keeps track of which ports it occupies, what history is
left on the old bonds, and where the resource moves on the first beat
with the new connection. [Worked example and code](2026-12-GRC-V4-Bond-Formation/example/README.md)

### [When does a bond let go? Edge removal in GRC9v4](2026-12-GRC-V4-Edge-Removal/2026-12-GRC-V4-Edge-Removal.md)

This first investigation of removal opens with a hypothetical cut in the
formation paper's Candidate C example. It then tests one proposed rule in
Candidate A that permits release when a bond's current reverses. On a
four-site path, redistributing the same initial resource delays the cut
by one beat. Keeping the reversing bond lets us measure how much resource
it still carries back. [Worked examples and code](2026-12-GRC-V4-Edge-Removal/example/README.md)

### [Which way does a site split? Split handedness in GRC9v4](2026-12-GRC-V4-Split-Handedness/2026-12-GRC-V4-Split-Handedness.md)

The paper derives a choice of wiring from the currents at an eligible
parent under a proposed rule for how each old port acts on the new
sockets. In two runs from the same seed, that choice left different
sockets free for a later bond. At the next split its socket determined
which daughter inherited it. Both graphs then had 55 sites and 114 bonds.
One connected 112 distinct pairs of sites, the other 111.
[Worked example and code](2026-12-GRC-V4-Split-Handedness/example/README.md)

## Conceptual Progression

The investigations can be read as support material for public readers who ask:

- How can RC define space without assuming a fixed container?
- What kind of distance is being measured?
- Why are geodesic, operational, and graph distance different?
- When a current changes the geometry, which site sets the cost of the same contrast on the next beat?
- What can bring two free ports into contact?
- What can pay for a bond between them, and how does the new route change the next beat?
- When a current reverses, what would make its bond let go, and what can that bond still carry?
- How can flow before a split change which daughters become neighbors two decisions later?
- How can experience labels become operationally recognizable?
- How can GRC traces instantiate typed RC phenomena?

## Where To Go Next

- Return to the field formulation that gives rise to the induced metric. [Reflexive Coherence](../core/2025-11-ReflexiveCoherence.md)
- See how a graph distinguishes geometric length, propagation delay, and flux coupling on the same edge. [GRC-v3’s three analytic edge labels](../substrates/2026-02-GRC-V3.md#three-analytic-edge-labels)
- Follow an observed pattern with a controlled probe. [Interrogation of Becoming](../arc-of-becoming/2026-05-InterrogationofBecoming.md)
