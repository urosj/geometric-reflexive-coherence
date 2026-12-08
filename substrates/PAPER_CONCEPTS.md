# Substrate Paper Concepts

This file is a compressed concept map for the substrate papers. It is meant for
quick orientation: what each substrate paper defines, what problem it solves,
and where to go for a specific implementation concept.

For a more detailed section-level digest, see
[PAPER_CONTENT.md](PAPER_CONTENT.md).

## At A Glance

| Paper | Main question | Central concepts | New contribution |
| --- | --- | --- | --- |
| [GRC-v2](2025-12-GRC-V2.md) | How can RC run on a graph? | Coherence nodes, conductance, flux, budget, sinks, sparks, seed fronts | First closed graph RC definition. |
| [Composing Cells](2026-02-ComposingCells.md) | What field primitives build a cell-like RC landscape? | Basin, plateau, valley, ridge, saddle, membrane, organelle, channel | Landscape vocabulary for compositional field construction. |
| [GRC-v3](2026-02-GRC-V3.md) | How can graph nodes represent non-uniform basins? | Basin-attribute nodes, gradient, Hessian, flux summary, multi-metric edges | Enriched graph substrate with differential basin summaries. |
| [GRC-v4](2026-11-GRC-V4.md) | How does history change the next current, and when does a split leave a stable child? | Continuation stiffness, Read-Back gain, edge geometry, history transfer, spark completion | Two graph realizations of Read-Back, graph operators for continuation analysis, and certified nine-port spark examples. |
| [GRC-9](2026-04-GRC-9.md) | How can refinement become mechanical and local? | Nine ports, rows, columns, mechanical spark expansion, G/Split | Port-labeled graph substrate for deterministic refinement and multiscale interface. |
| [LGRC-9](2026-05-LGRC-9.md) | How can graph RC have causal time? | Proper time, edge delay, event queue, causal packets, lapse, causal cones | Event-driven RC with node-plus-packet conservation. |
| [Native Packet Loops](2026-05-LGRC9V3-Native-Packet-Loops.md) | Can LGRC9V3 support self-rearming packet loops natively? | Route aspects, surplus trigger, self-rearm evidence, native E3 result | Narrow supported packet-loop runtime specialization. |
| [Causal Pulse-Substrate Surfaces](2026-05-LGRC9V3-Causal-Pulse-Substrate-Surfaces.md) | What native surface should expose pulse/substrate contact history? | Packet-contact history, producer eligibility, pulse-substrate response, controls | Proposed conservative native surface contract. |

## Concept Flow

```text
field primitives
  -> graph loop
  -> basin-attribute nodes
  -> nine-port mechanical refinement
  -> event-driven causal time
  -> packetized runtime semantics
  -> pulse-substrate extension surface

basin-attribute nodes + continuation and Read-Back
  -> GRC-v4 retention, current response, and write-back
  -> GRC9V4 nine-port expansion and child-basin tests
```

The sequence progressively removes assumptions that are too rigid for RC:

- fixed blobs become compositional landscapes;
- fixed PDE grids become graph substrates;
- scalar graph nodes become basin charts;
- arbitrary topology edits become mechanical port-local refinement;
- global update steps become causal event histories;
- direct flux assumptions become packetized, auditable runtime surfaces.

## Paper Concept Notes

### GRC-v2

**Core idea:** RC can be represented as a closed loop on a weighted graph while
preserving budget, flux, identity basins, and topology-changing events.

**Important concepts:**

- coherence density on nodes
- edge conductance as induced geometry
- graph coherence functional
- node potential
- directed flux
- discrete continuity
- budget preservation
- sinks and identity basins
- sparks and soft splits
- seed/front propagation

**Read this for:** the base graph formulation.

### Composing Cells

**Core idea:** cell-like RC structures should be built from coherence landscape
primitives rather than simple Gaussian blobs.

**Important concepts:**

- basin/well
- plateau
- valley/channel
- ridge/membrane
- saddle
- multi-well potentials
- membrane physics via gradient terms
- intracellular flux pathways
- DSL for landscape definition

**Read this for:** the field-language bridge between mathematical landscapes
and biological/cell-like interpretation.

### GRC-v3

**Core idea:** scalar nodes are not enough to represent non-uniform identity
basins. Nodes should store local differential summaries.

**Important concepts:**

- basin-attribute bundle
- discrete gradient
- discrete Hessian
- net flux summary
- basin mass
- hierarchy labels
- base conductance
- geometric length
- temporal delay
- flux coupling
- discrete choice/collapse/learning

**Read this for:** the enriched graph representation and the separation of
dynamic conductance from analytic distances.

### GRC-v4

Two core papers motivate different graph questions. *The Continuation
Spectrum* asks which deformations a formed state resists and how disturbances
evolve. *Read-Back* asks how retained structure modifies present current and
how that current changes what a later step can read.
[The Continuation Spectrum](../core/2026-08-TheContinuationSpectrum.md) · [Read-Back](../core/2026-08-ReadBack.md)

| Concept | Starting point in GRC-v3 | What GRC-v4 specifies |
| --- | --- | --- |
| Continuation | A node's spatial Hessian measures local basin shape. | A constrained second variation measures the stiffness of a change to the graph field. The derivative of the complete update determines how a perturbation evolves. Numerical spectra on a formed branch remain open. |
| Retention and Read-Back | A collapse changes conductance and biases future flow. | A stores edge mobility and compares it with a fresh reference. C selects retained content from vertex coherence and recomputes it after flow redistributes coherence. Both specify how to calculate the resulting current. |
| Directional geometry | A node tensor represents direction. Each edge has scalar conductance. | Currents on incident edges can contribute off-diagonal terms to the structural geometry. A separate mobility law specifies how potential differences drive flux. |
| Timing | A step regenerates geometry and conductance in a prescribed sequence. | Five realizations specify when new geometry affects flow. For example, a coupled implicit step solves current and geometry together, while a persistent carrier keeps a structural contribution for later steps. |
| State across changes | Split or merge redistributes node mass and records ancestry. | An event maps both the current state and its reset baseline, records which history transfers or is lost, and checks that the target can take over. A failed operation rolls back. |
| Spark completion | A soft split must yield an additional stable child basin. | GRC9V4 follows the actual parent's descendants and certifies a region in which the full update preserves the new spatial organization. |

### GRC-9

**Core idea:** a nine-port node gives GRC a small mechanical interface for
direction, boundary routing, spark expansion, and multiscale coarse-graining.

**Important concepts:**

- port-labeled graph
- 3x3 port bundle
- mode rows
- polarity columns
- mechanical sparks
- deterministic boundary reassignment
- state transfer and invariants
- invertible column coarse-graining
- Split
- GRC-v3 family lift

**Read this for:** local mechanical topology refinement and the nine-port
substrate.

### LGRC-9

**Core idea:** graph RC needs causal history, not only synchronous global
updates. Proper time and causal delay should participate in the substrate.

**Important concepts:**

- scheduler index
- snapshot index
- local proper time
- edge delay
- lapse
- shift as chart transport
- causal cones
- geometric, operational, and causal distances
- flux packets
- event queue
- LGRC implementation levels
- identity persistence in proper time

**Read this for:** event-driven RC and emergent causal time.

### Native Packet Loops

**Core idea:** native LGRC9V3 can execute a conserved self-rearming packet loop
under a narrow supported claim.

**Important concepts:**

- route aspects
- pole masks
- channel routes
- surplus trigger producer
- self-rearm evidence
- producer/step boundary
- native E3 result
- snapshot, telemetry, replay
- claim discipline

**Read this for:** the first narrow native packet-loop runtime support result.

### Causal Pulse-Substrate Surfaces

**Core idea:** pulse/substrate behavior needs a native surface that records
contact history and producer eligibility without letting producers mutate
coherence directly.

**Important concepts:**

- packet-contact history
- pulse-substrate response
- producer eligibility
- event links and ordering
- surface update semantics
- pulse-substrate coupling producer
- feedback-coupled pulse producer
- controls
- native implementation requirements
- remaining work

**Read this for:** the proposed next native LGRC9V3 surface and its claim
boundaries.

## Find Concepts Quickly

| If you are looking for... | Start with... |
| --- | --- |
| Base graph RC loop | [GRC-v2](2025-12-GRC-V2.md) |
| Cell-like landscape primitives | [Composing Cells](2026-02-ComposingCells.md) |
| Basin attributes and Hessian summaries | [GRC-v3](2026-02-GRC-V3.md) |
| Multiple distance labels on graph edges | [GRC-v3](2026-02-GRC-V3.md) |
| Retained mobility and the vertex-field Read-Back law | [GRC-v4 §§8–10](2026-11-GRC-V4/08-10-constitutive-families.md) |
| Structural stiffness, temporal multipliers, Read-Back gain, and spatial scale | [GRC-v4 §13.2](2026-11-GRC-V4/13-14-analysis-and-inheritance.md#132-the-four-operator-families) |
| History transfer, reset, and rollback | [GRC-v4 §§11–12](2026-11-GRC-V4/11-12-step-and-lifecycle.md) |
| Nine-port mechanics | [GRC-9](2026-04-GRC-9.md) |
| Mechanical spark expansion | [GRC-9](2026-04-GRC-9.md) |
| Stable child organization after expansion | [GRC9V4 completion criterion](2026-11-GRC-V4/15-17-spark-and-claims.md#153-full-state-stability-and-the-completion-window) |
| Causal time and event queues | [LGRC-9](2026-05-LGRC-9.md) |
| Proper-time identity persistence | [LGRC-9](2026-05-LGRC-9.md) |
| Native packet loops | [Native Packet Loops](2026-05-LGRC9V3-Native-Packet-Loops.md) |
| Pulse-substrate extension surface | [Causal Pulse-Substrate Surfaces](2026-05-LGRC9V3-Causal-Pulse-Substrate-Surfaces.md) |

## Minimal Reading By Goal

For a **graph theory first pass**:

1. [GRC-v2](2025-12-GRC-V2.md)
2. [GRC-v3](2026-02-GRC-V3.md)
3. [GRC-9](2026-04-GRC-9.md)

For a **causal runtime first pass**:

1. [LGRC-9](2026-05-LGRC-9.md)
2. [Native Packet Loops](2026-05-LGRC9V3-Native-Packet-Loops.md)
3. [Causal Pulse-Substrate Surfaces](2026-05-LGRC9V3-Causal-Pulse-Substrate-Surfaces.md)

For a **landscape/cell first pass**:

1. [Composing Cells](2026-02-ComposingCells.md)
2. [GRC-v3](2026-02-GRC-V3.md)
3. [GRC-9](2026-04-GRC-9.md)

For an **implementation claim-discipline first pass**:

1. [LGRC-9](2026-05-LGRC-9.md)
2. [Native Packet Loops](2026-05-LGRC9V3-Native-Packet-Loops.md)
3. [Causal Pulse-Substrate Surfaces](2026-05-LGRC9V3-Causal-Pulse-Substrate-Surfaces.md)
