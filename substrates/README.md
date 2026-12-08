# Substrates

The `substrates/` directory contains constructive and implementation-oriented
papers for Geometric Reflexive Coherence. If the `core/` papers define the
field theory, these papers ask how RC can be represented, simulated, discretized,
refined, and run as an evolving substrate.

The central question is:

```text
What computational substrate can preserve the RC loop while allowing identity,
geometry, topology, scale, and causal time to become part of the dynamics?
```

The substrate lineage can be read as:

```text
coherence landscape primitives
  -> graph RC
  -> basin-attribute graph RC
  -> nine-port mechanical graph RC
  -> Lorentzian/event-driven graph RC
  -> LGRC9V3 packet-loop and pulse-surface specializations

GRC-v3 + The Continuation Spectrum + Read-Back -> GRC-v4
GRC-v4 + nine-port mechanics -> GRC9V4
```

## Suggested Reading Order

To follow the implementation lineage, begin with a single graph update.

1. Trace how coherence moves between nodes while the total stays fixed. [Graph Reflexive Coherence V2](2025-12-GRC-V2.md)
2. See what a node must store to describe the shape of a basin. [Graph Reflexive Coherence V3](2026-02-GRC-V3.md)
3. Follow the reconnection of neighboring edges when a node expands. [Graph Reflexive Coherence 9](2026-04-GRC-9.md)
4. Track coherence while it is in flight between nodes with local clocks. [Lorentzian Graph Reflexive Coherence](2026-05-LGRC-9.md)
5. Examine the controls on a packet loop that can restart itself. [Native Packet-Loop Semantics in LGRC9V3](2026-05-LGRC9V3-Native-Packet-Loops.md)
6. Explore a proposal for recording how a pulse interacts with the substrate. [Causal Pulse-Substrate Surfaces in LGRC9V3](2026-05-LGRC9V3-Causal-Pulse-Substrate-Surfaces.md)

If you're interested in cell-like structures, start with how ridges, channels,
and basins fit together, then follow steps 1–3. [Compositional Construction of Cellular Coherence Landscapes](2026-02-ComposingCells.md)

For the graph-generic successor to GRC-v3, read
[Graph Reflexive Coherence V4 by chapter](2026-11-GRC-V4.md) or save the
[complete Markdown paper](2026-11-GRC-V4-full.md). Its nine-port specialization
builds on [GRC-9](2026-04-GRC-9.md).

Use the [concept index](PAPER_CONCEPTS.md) to compare terms across substrates or the [section-by-section guide](PAPER_CONTENT.md) to locate a derivation.

## Paper Summaries

### [Graph Reflexive Coherence V2](2025-12-GRC-V2.md)

This paper defines RC on a weighted graph. Nodes carry coherence, edges carry
conductance and flux, and the closed loop mirrors the continuum theory:
coherence generates tensor-like local geometry, geometry generates conductance,
conductance and potential generate flux, and flux updates coherence.

Its main contribution is the first self-contained discrete GRC definition:
identity basins, sparks, seed/front propagation, abundance, topology change, and
exact budget preservation on a graph.

### [Compositional Construction of Cellular Coherence Landscapes](2026-02-ComposingCells.md)

This paper develops a landscape language for constructing cell-like RC
structures from primitive field elements: basins, plateaus, valleys, ridges, and
saddles. It maps these primitives to biological cell-like structures through
the coherence tensor.

Its main contribution is the compositional vocabulary for PDE and graph
interpretation: cells are not initialized as arbitrary blobs but as structured
coherence landscapes with membrane-like ridges, internal basins, channels, and
communication paths.

### [Graph Reflexive Coherence V3](2026-02-GRC-V3.md)

This paper refines GRC-v2 by replacing scalar-only nodes with basin-attribute
nodes. Each node becomes a local chart that can store gradient, Hessian, flux
summary, effective basin mass, and hierarchy labels. It also separates dynamic
conductance from analytic edge labels for distance, delay, and coupling.

Its main contribution is representational precision: non-uniform identity
basins no longer have to be approximated only by many scalar nodes, and
different notions of distance are no longer forced into one edge weight.

### [Graph Reflexive Coherence V4](2026-11-GRC-V4.md)

V3 describes learning as a change in basin geometry and conductance that biases
later flow. V4 gives two ways to calculate how retained structure modifies
present current. Candidate A compares
retained edge mobility with its instantaneous reference. Candidate C selects a
pattern from the vertex coherence field and uses it to modulate current. Both
specify how the current then changes what the next step will read. On a
four-vertex graph, ten-step runs for all ten profiles separate the baseline
and Read-Back contributions to each node's update. The reconstructed
Read-Back current agrees with the next recorded step in all 90 comparisons.
[Read-Back](../core/2026-08-ReadBack.md) · [Graph runs and numerical reports](https://github.com/urosj/graph-reflexive-coherence/blob/89055aec9357b3263c60047f0bf2fa54c7255039/examples/grcv4/README.md#retained-reports)

V3 uses a local Hessian to describe the shape of a basin near a node. The
continuation question concerns the whole formation. Which redistributions
preserve its charge, how strongly does it resist them, and do they grow or
decay under repeated updates? V4 identifies the charge-preserving variations,
defines their restoring stiffness through a constrained second variation, and
uses the derivative of the complete step to study growth or decay.
Numerical continuation spectra on a formed branch remain open.
[The Continuation Spectrum](../core/2026-08-TheContinuationSpectrum.md) · [Graph analysis in §13](2026-11-GRC-V4/13-14-analysis-and-inheritance.md#13-continuation-and-analysis-interfaces)

V4 also develops two parts of the V3 algorithm. V3 stores direction in each
node's tensor and uses a scalar conductance on each edge. V4 gives pairs of
incident edges a role in shaping geometry and specifies transport mobility
separately. When a graph or profile changes, V4 specifies which history
transfers, how to initialize the target, and when to roll back. The
implementation tested migration from C into all five A realizations.
[Structural geometry](2026-11-GRC-V4/04-07-resource-and-geometry.md#63-structural-crossing-and-geometry-profile) · [Migration tests](https://github.com/urosj/graph-reflexive-coherence/blob/89055aec9357b3263c60047f0bf2fa54c7255039/implementation/phase-9-grcv4/tranche-7/P9-7.2a-InitializerRuntimeReview.md)

V3 requires a completed spark to produce a stable child basin. In V4's
nine-port specialization, GRC9V4, that criterion becomes an executable test.
It tracks the actual parent through a charge-preserving expansion and certifies
that subsequent dynamics sustains the descendants. Across the ten specified
native cases, the event gained one local child and the reset comparison gained zero.
[V3 spark criterion](2026-02-GRC-V3.md#b4-discrete-attractor-count-change) · [GRC9V4 construction](2026-11-GRC-V4/15-17-spark-and-claims.md#152-spatial-children-parent-lineage-and-local-gain) · [Native implementation evidence](https://github.com/urosj/graph-reflexive-coherence/blob/89055aec9357b3263c60047f0bf2fa54c7255039/implementation/phase-9-grcv4/tranche-10/P9-10.6-ReleaseDisposition.md)

### [Graph Reflexive Coherence 9](2026-04-GRC-9.md)

This paper introduces a nine-port mechanical specialization of GRC. Each node
has a 3x3 port bundle: rows provide local geometric directions, while columns
provide stable interface families for refinement, boundary routing, and
multiscale coarse-graining.

Its main contribution is mechanical discreteness. Sparks can expand saturated
sinks into local modules, boundary edges can be reassigned deterministically,
and invertible column coarse-graining gives a local multiscale interface.

### [Lorentzian Graph Reflexive Coherence](2026-05-LGRC-9.md)

This paper adds causal time to graph RC. Ordinary GRC evolves through globally
indexed spatial slices. LGRC treats evolution as a causal history: nodes carry
local proper time, edges carry causal delay, coherence can be in flight, and
updates occur when influence is causally available.

Its main contribution is the event-driven substrate: scheduler order, snapshot
order, and proper time are separated. Identity persistence is measured over
proper-time windows, and conservation includes both node coherence and in-flight
packet coherence.

### [Native Packet-Loop Semantics in LGRC9V3](2026-05-LGRC9V3-Native-Packet-Loops.md)

This paper records a narrow implementation-supported LGRC9V3 result:
packetized causal execution can reproduce conserved, self-rearming polarized
packet loops under controls.

Its main contribution is not an agency or movement claim. It is a runtime
specialization claim: native LGRC9V3 can support D2.3-equivalent packet-loop
semantics without an adapter, while preserving node-plus-packet conservation.

### [Causal Pulse-Substrate Surfaces in LGRC9V3](2026-05-LGRC9V3-Causal-Pulse-Substrate-Surfaces.md)

This paper proposes a conservative extension surface for LGRC9V3: packet-contact
history, pulse/substrate response, and producer eligibility evidence can be
exposed to policy-gated producers without allowing producers to mutate coherence
directly.

Its main contribution is a future native-surface contract. It records the
evidence that motivates the surface while keeping the claim boundary explicit:
the surface is supported as a contract proposal, not yet as a native movement or
agency claim.

## Conceptual Progression

The substrate sequence can be read as a movement from representation to runtime:

```text
landscape primitives:
  what structures should the field contain?

GRC-v2:
  how do we run the RC loop on a graph?

GRC-v3:
  how do nodes remember basin geometry and separate distance types?

GRC-v4:
  how does retained structure change the next current and survive a change of graph?

GRC-9:
  how do we make topology refinement mechanical and port-local?

LGRC:
  how do we make time causal rather than only a global scheduler index?

LGRC9V3 specializations:
  how do packet loops and pulse-substrate surfaces run under strict claim limits?
```

## Claim Discipline

The substrate papers use different claim levels:

- GRC-v2, GRC-v3, GRC-9, and LGRC are substrate definitions or refinements.
- Composing Cells is a constructive landscape vocabulary, not a biological cell
  simulation claim.
- Native Packet Loops records a narrow supported runtime specialization.
- Causal Pulse-Substrate Surfaces proposes a future native surface and preserves
  explicit claim limits.

## Where To Go Next

- Read the argument about fixed local dynamics that motivated the move to graphs. [Reflexive Coherence Dynamics](../observations/2025-12-Observations.md)
- See how a continuum field gives rise to different edge weights for length and travel time. [Induced Distance, §10.3](../investigations/2026-01-RC-Distance-v4.md#103-edge-weights-intrinsic-length-vs-operational-time)
- Design a controlled change to test what keeps an observed pattern going. [Interrogation of Becoming](../arc-of-becoming/2026-05-InterrogationofBecoming.md)
