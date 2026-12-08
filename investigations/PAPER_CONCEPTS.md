# Investigation Concepts

This file is a compressed concept map for the `investigations/` directory.

## At A Glance

| Paper | Main question | Central concepts | New contribution |
| --- | --- | --- | --- |
| [RCL](2025-12-22-RCL-iteration3.md) | Can RC experience be typed operationally? | Pattern witness, interface, semantic quotient, `identity`, `spark`, `split`, recognizers | Defines a minimal calculus for typed experience and GRC trace interpretation. |
| [RC Geometry (January)](2026-01-RC-Distance-v4.md) | How does coherence determine where a path can exist and how long it is? | Support, induced metric, geodesics, travel time, basin graphs | Derives distance from a coherence field and gives three ways to weight a graph of its basins. |
| [Distance and Spacetime](2026-01-RC-Distance-Spacetime.md) | How do distance, proper time, and growth emerge from RC? | Basin clocks, hierarchical distance, flux shortcuts, spacetime refinement, FRC extension | Provides the narrative bridge from RC distance to proper time and scale. |
| [Distances in GRC-v4 (December)](2026-12-GRC-V4-Distances/2026-12-GRC-V4-Distances.md) | Which sites are close by geometry, by flow, or by timed response? | Structural Hodge, occupied-edge paths, accumulated current, sampled intervention response | Computes all three on one admitted graph and exhibits a reversal of the geometric and functional rankings. |
| [Geometric energy in GRC-v4](2026-12-GRC-V4-Geometric-Energy/2026-12-GRC-V4-Geometric-Energy.md) | What does it cost to maintain a difference between two sites, and where does that cost fall? | Scalar energy, endpoint contrast, local energy budgets, nine-port row readings | Recovers scalar energy from all pairwise Hodge distances and shows how the local allocation changes the largest contrast allowed by per-site budgets. |
| [Interfaces and contact in GRC9v4](2026-12-GRC-V4-Interface-Contact/2026-12-GRC-V4-Interface-Contact.md) | When can compatible free ports touch? | Three-site triangle, nearest-site regions, port compatibility, interface gap | For the chosen supports, derives an exact contact test from three Hodge distances and shows contact after one beat with the same two bonds. |
| [From contact to bond formation in GRC9v4](2026-12-GRC-V4-Bond-Formation/2026-12-GRC-V4-Bond-Formation.md) | When can stored history fund a bond between two touching ports? | Directional carrier debit, port occupancy, first current on the new bond | Follows one funded formation and compares the next ordinary beat with the beat on the original wiring. |
| [When does a bond let go? Edge removal in GRC9v4](2026-12-GRC-V4-Edge-Removal/2026-12-GRC-V4-Edge-Removal.md) | What does cutting a bond undo, and what could make a bond detach? | History retained after a cut, current reversal, resource transfer across a bridge | Gives a first test of a reversal rule on a four-site path where the time of release depends on the initial resource distribution. |
| [Which way does a site split? Split handedness in GRC9v4](2026-12-GRC-V4-Split-Handedness/2026-12-GRC-V4-Split-Handedness.md) | How can current at a parent select one of two mirror wirings? | Split symmetry, signed port currents, socket inheritance | Derives a hand under an explicit coupling and traces its effect on which daughters a later bond connects. |

## Distance in the field and on the graph

January starts with a coherence field. Its support determines where paths can exist, and its basins can become the nodes of a graph. December starts with the live sites and occupied bonds of a finite GRC-v4 state. A site can carry zero resource and still have a geometric distance to its neighbors.

| Measurement | January · continuum and basin graph | December · graph with fixed topology |
| --- | --- | --- |
| Geometric length | Minimize curve length in the field-induced metric. Geodesic distances can supply lengths for basin-graph edges. | Measure the largest contrast a test field can sustain between two sites at unit structural cost. Use these Hodge distances as bond lengths to measure shortest paths on occupied edges. |
| Flow coupling | Weight an edge by inverse accumulated flux across a basin interface, with a positive floor. | Weight each occupied bond by inverse normalized throughput during a specified window. If every path includes a bond that carried zero current throughout the window, the functional distance is infinite. |
| Operational time | Find the fastest path given a speed law. | Evolve a reference state and a state with a small resource transfer. Record the first sampled threshold crossing at the target. An observation can end before any crossing. |

January lets current contribute to the field's metric. December follows that feedback through one beat. The current updates the geometry, and the next read places two sites closer with the same bonds. Identifying this finite-graph distance with a continuum geodesic under refinement remains open. [January's coherence tensor](2026-01-RC-Distance-v4.md#32-definition-and-motivation-of-the-coherence-tensor) · [December's one-beat calculation](2026-12-GRC-V4-Distances/2026-12-GRC-V4-Distances.md#6-what-these-distances-can-tell-us)

## Find Concepts Quickly

| If you are looking for... | Start with... |
| --- | --- |
| Support-derived space | [RC Distance v4](2026-01-RC-Distance-v4.md) |
| Proof that the induced metric is Riemannian | [RC Distance v4](2026-01-RC-Distance-v4.md) |
| Geodesic distance | [RC Distance v4](2026-01-RC-Distance-v4.md) |
| Operational travel-time distance | [RC Distance v4](2026-01-RC-Distance-v4.md) |
| Graph distance bridge | [RC Distance v4](2026-01-RC-Distance-v4.md) |
| Hodge distance and occupied-edge length in GRC-v4 | [Geometric distance from the structural Hodge](2026-12-GRC-V4-Distances/2026-12-GRC-V4-Distances.md#2-geometric-distance-from-the-structural-hodge) |
| Inverse-throughput distance and threshold response on one graph | [Nine-port worked example](2026-12-GRC-V4-Distances/2026-12-GRC-V4-Distances.md#5-worked-example-on-one-nine-port-graph) |
| Recovering scalar energy from all pairwise Hodge distances | [What the full distance table determines](2026-12-GRC-V4-Geometric-Energy/2026-12-GRC-V4-Geometric-Energy.md#2-what-the-full-distance-table-determines) |
| Energy budgets at individual sites | [Where the energy is assigned](2026-12-GRC-V4-Geometric-Energy/2026-12-GRC-V4-Geometric-Energy.md#3-where-the-energy-is-assigned) |
| Which nine-port row readings a scalar field can realize | [Directional probes and their costs](2026-12-GRC-V4-Geometric-Energy/2026-12-GRC-V4-Geometric-Energy.md#6-which-row-readings-a-scalar-field-can-realize) |
| Interface supports and the gap between them | [Where two interfaces meet](2026-12-GRC-V4-Interface-Contact/2026-12-GRC-V4-Interface-Contact.md#2-where-two-interfaces-meet) |
| Which free slots can pair on a nine-port graph | [Port compatibility](2026-12-GRC-V4-Interface-Contact/2026-12-GRC-V4-Interface-Contact.md#3-which-free-ports-can-use-these-interfaces) |
| Contact between ports whose sites have no common neighbor | [A proposed rule and a four-site example](2026-12-GRC-V4-Interface-Contact/2026-12-GRC-V4-Interface-Contact.md#appendix-b-contact-without-a-common-neighbor) |
| Contact and the material available for a new bond | [What a new bond would require](2026-12-GRC-V4-Interface-Contact/2026-12-GRC-V4-Interface-Contact.md#6-what-a-new-bond-would-require) |
| Withdrawing stored history and following current after a bond forms | [From contact to bond formation](2026-12-GRC-V4-Bond-Formation/2026-12-GRC-V4-Bond-Formation.md) · [Worked example](2026-12-GRC-V4-Bond-Formation/example/README.md) |
| Contact after removing a new bond and transport after a current reversal | [Edge removal](2026-12-GRC-V4-Edge-Removal/2026-12-GRC-V4-Edge-Removal.md) · [Worked examples](2026-12-GRC-V4-Edge-Removal/example/README.md) |
| Mirror symmetry at a splitting site and the ports its daughters inherit | [Split handedness](2026-12-GRC-V4-Split-Handedness/2026-12-GRC-V4-Split-Handedness.md) · [Worked example](2026-12-GRC-V4-Split-Handedness/example/README.md) |
| Basin-local clocks | [Distance and Spacetime](2026-01-RC-Distance-Spacetime.md) |
| Hierarchical distances | [Distance and Spacetime](2026-01-RC-Distance-Spacetime.md) |
| Flux-induced shortcuts | [Distance and Spacetime](2026-01-RC-Distance-Spacetime.md) |
| Typed experience | [RCL](2025-12-22-RCL-iteration3.md) |
| Pattern witnesses | [RCL](2025-12-22-RCL-iteration3.md) |
| `identity`, `spark`, `split` primitives | [RCL](2025-12-22-RCL-iteration3.md) |
| GRC traces as operational semantics | [RCL](2025-12-22-RCL-iteration3.md) |

## Minimal Reading By Goal

To follow **geometry and changing graph topology**, start with space and
distance, then follow a pair of free ports from contact to a new bond.

1. [RC Distance v4](2026-01-RC-Distance-v4.md)
2. [Distance and Spacetime](2026-01-RC-Distance-Spacetime.md)
3. [Distances in GRC-v4](2026-12-GRC-V4-Distances/2026-12-GRC-V4-Distances.md)
4. [Geometric energy in GRC-v4](2026-12-GRC-V4-Geometric-Energy/2026-12-GRC-V4-Geometric-Energy.md)
5. [Interfaces and contact in GRC9v4](2026-12-GRC-V4-Interface-Contact/2026-12-GRC-V4-Interface-Contact.md)
6. [From contact to bond formation in GRC9v4](2026-12-GRC-V4-Bond-Formation/2026-12-GRC-V4-Bond-Formation.md)
7. [When does a bond let go? Edge removal in GRC9v4](2026-12-GRC-V4-Edge-Removal/2026-12-GRC-V4-Edge-Removal.md)
8. [Which way does a site split? Split handedness in GRC9v4](2026-12-GRC-V4-Split-Handedness/2026-12-GRC-V4-Split-Handedness.md)

The last two papers test proposed rules for release and for choosing a
split's wiring. [Open questions about pruning and split handedness](README.md#open-questions-about-pruning-and-split-handedness)

For a **typed-experience first pass**:

1. [RCL](2025-12-22-RCL-iteration3.md)
2. `../arc-of-becoming/2026-01-LanguageOfBecoming.md`

For a **graph implementation first pass**:

1. [RC Distance v4](2026-01-RC-Distance-v4.md)
2. [RCL](2025-12-22-RCL-iteration3.md)
3. `../substrates/2025-12-GRC-V2.md`
