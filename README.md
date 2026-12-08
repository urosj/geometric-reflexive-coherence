# Geometric Reflexive Coherence

**How can what a system does now change what it can do next?**

Reflexive Coherence (RC) starts with a field that defines its own space.
Where coherence is present determines the extent of that space. How it is
distributed and how it moves determine distances within it. Its evolution
forms a **closed dynamical loop**. Flow redistributes the field, and the
changed field shapes the routes the next flow can take. Given an initial
state, the system can evolve on its own, without an outside signal to
process or an output it must deliver.

## First Contact

**What happens when movement helps make the paths that guide it?**

In *What Can Become?*, one traveler searches for a trail that already
exists. Another repeatedly crosses open ground until a track forms. That
gives later travelers a route they can recognize and follow. The track
guides their footsteps, and where those footsteps fall shapes the track in turn.
[Finding a path and making a path](orientation/2026-07-WhatCanBecome.md#2-finding-a-path-and-making-a-path).

Could one system play both parts, traveler and ground? Picture four places
joined by paths. Each holds some *coherence*, the quantity the model tracks
as it moves from place to place. In this example, the first crossing leaves
one path a little harder to cross. To work out what happens next, you need
to know where the coherence ended up and how its movement changed the path.
[Try the four-node example](QUICK_START.md).

For a guided course through the theory, follow the [First Pass Guide](FIRST_PASS_GUIDE.md).
To explore a particular question or enter from another field, use the
[orientation guide](orientation/README.md#explore-by-question).

## The Reflexive Loop

The coherence tensor `K` depends on the density `C`, its gradients, and the
flux `J`. It determines the geometry `g` that guides the flux. The continuity
equation closes the loop by relating the change in density to the net flow
into or out of each region.

```text
field C  →  tensor K  →  geometry g  →  flux J
   ↑                                       │
   └──── redistribution by continuity ─────┘
```

The qualifier **geometric** refers to that dependence of flow on the field’s
own geometry. A route can strengthen or weaken as coherence flows. Either
change can carry a memory if it persists and influences later flow.
A pattern of flow can in turn sustain an identity.

This is an open research archive. It includes definitions, experiments,
interpretations, failed approaches, and open hypotheses. Each paper gives the
assumptions and evidence for its claims.

## Research Paths

| Reading path | What the papers ask |
| --- | --- |
| [Mathematics](core/README.md#suggested-reading-order) | How can a field define its own geometry? What lets an identity persist across scales or split into two? |
| [Embedded observation](arc-of-becoming/README.md#suggested-reading-order) and [ontology](arc-of-participation/README.md) | How can an observer inside a system recognize a pattern they did not anticipate? What gives that pattern a role in its surroundings? |
| [Engineering](essays/2026-07-EngineeringReflexiveCoherenceEcologies.md) | How can one participant change the shared conditions another will encounter? For models of flow, delay, and changing connections, see the [graph substrates](substrates/README.md#suggested-reading-order). |
| [Developmental practice](reflexive-coherence-development/2026-06-ReflexiveCoherenceDevelopment-UsersGuide.md) | When a new capacity appears, how can you tell whether it will persist after you withdraw support? |
| [Research participation](docs/2026-08-ResearchAsParticipation.md) | How can independent groups build on each other’s findings while choosing their own questions and methods? |

## One Research Program

> **How can a system form the geometry, identities, functions, and possibilities
> through which its own evolution occurs?**

```mermaid
flowchart TD
    ROM[Reflexive Organism Model] --> CORE[RC and FRC Core]
    CORE --> INV[Investigations]
    CORE --> SUB[Continuum and Graph Substrates]
    SUB --> OBS[Experimental Observations]
    OBS --> SUB

    CORE --> AOB[Arc of Becoming]
    AOB --> RCD[Reflexive Coherence Development]

    CORE --> AOP[Arc of Participation]
    AOB --> AOP
    AOP --> ESS[Agency and Sentience Essays]

    INV --> ENG[Engineering RC Ecologies]
    SUB --> ENG
    RCD --> ENG
    AOP --> ENG
    ESS --> ENG

    ENG --> AE[Agentic Ecology]
```

The diagram is not a hierarchy of truth or maturity. It records dependency and
influence. Formal papers, experiments, interpretations, and engineering work
answer different kinds of questions and should not be promoted into one
another without evidence.

## The Conceptual Spine

The work began with the
[Reflexive Organism Model](core/2025-08-ReflexiveOrganismModel.md), an attempt to
describe a self-contained and scale-recursive organism whose memory, agency,
experience, and organization remain internally coupled.

[Seeds of Life](core/2025-11-SeedsOfLife.md) and
[Coherence](core/2025-11-Coherence.md) exposed a simplification: many apparent
subsystems could be understood as expressions of one conserved field.
[Reflexive Coherence](core/2025-11-ReflexiveCoherence.md) then gave the
coherence-only formulation.

[Identity, Choice, and Abundance](core/2025-11-RC-IdentityChoiceAbundance.md)
developed basins, collapse, sparks, local irreducibility, and structural
abundance. [Fractal Reflexive Coherence](core/2025-11-FractalReflexiveCoherence.md)
made coherence and identity explicitly scale-resolved.

[The Continuation Spectrum](core/2026-08-TheContinuationSpectrum.md) then
locates the constrained directions, stiffnesses, and branch-specific
relaxation rates of possible next continuation. [Read-Back](core/2026-08-ReadBack.md)
reconstructs how retained formation can become active in present current and
how present flow writes what can later return.

On a finite graph, GRC-v3 describes how an event changes local geometry and
conductance. GRC-v4 gives two executable laws for how retained structure
changes the next current. It also specifies the operators for studying which
redistributions of coherence a whole graph resists and how those disturbances
evolve. Numerical continuation spectra on a formed branch remain open.
The nine-port specialization makes V3’s stable-child criterion testable.
Across ten specified examples, ordinary dynamics after expansion sustained
one additional local child. The reset comparison gained zero.
[GRC-v3](substrates/2026-02-GRC-V3.md) · [GRC-v4 paper](substrates/2026-11-GRC-V4.md) · [Nine-port completion evidence](substrates/2026-11-GRC-V4/15-17-spark-and-claims.md#156-accepted-witnesses)

How can flow change which sites are neighbors? On a three-site path,
one beat can change the distances enough for two free ports to meet.
The wiring is still the same. In the bond-formation example, stored
history pays for a bond between the ports, and the next current has a
direct route. This is where changing geometry leads into **graph
topology**. The series also asks what could make a bond let go and
how the wiring chosen at one split can change which daughters become
neighbors at the next.
[From geometry to topology](investigations/README.md#from-geometry-to-topology)

The later tracks follow consequences that the core leaves open. The Arc of
Becoming asks how an embedded observer can inquire without knowing the next
important class. Reflexive Coherence Development asks how conditions for native
capacity can be cultivated. The Arc of Participation asks where function
resides, how identity forms, and why existence is already participatory. The
engineering work asks how those relations can be made observable and
constructible without reducing them to isolated components or predefined
roles.

At the program level, [`docs/`](docs/README.md) asks how the research process
itself can become participatory: how locally governed research continuations
can remain independent, become consequential to one another, and form wider
research ecologies without requiring one authoritative continuation.

## How To Read Claims

Documents in this repository do not all make the same kind of claim.

- **Formal definitions and equations** state the proposed mathematical ground
  or a declared specialization.
- **Formal scaffolds** expose dependencies without claiming a completed
  calculus or theorem.
- **Interpretive theses** investigate what the formal relations may imply for
  agency, experience, participation, knowledge, meaning, or life.
- **Observations** report what a particular experiment or research path
  disclosed.
- **Supported results** hold under the controls and realization described in
  the relevant paper.
- **Open hypotheses and blocked paths** identify what still requires proof,
  implementation, discrimination, or a different substrate.

Contextual, interpretive, or phenomenological claims are not substitutes for
formal or experimental claims. Conversely, a formal object does not by itself
establish the experiential or ecological interpretation proposed for it.

## Repository Map

| Directory | Purpose |
| --- | --- |
| [`orientation/`](orientation/README.md) | Program-level introductions and research entry points |
| [`docs/`](docs/README.md) | Cross-program orientation for participation, continuation, and the research ecology |
| [`core/`](core/README.md) | ROM, RC, identity and abundance, FRC, continuation, and read-back foundations |
| [`investigations/`](investigations/README.md) | Support-derived space, distance and energy, changes in graph topology, and typed experience |
| [`substrates/`](substrates/README.md) | Continuum and graph constructions, including GRC-v4 retention and Read-Back, nine-port spark completion, and Lorentzian graph dynamics |
| [`observations/`](observations/README.md) | Experimental and conceptual corrections from the research path |
| [`arc-of-becoming/`](arc-of-becoming/README.md) | Phenomenology and methodology for irreducible becoming |
| [`reflexive-coherence-development/`](reflexive-coherence-development/README.md) | Condition-oriented development and practical guides |
| [`arc-of-participation/`](arc-of-participation/README.md) | Contextual function, identity formation, participation, scale, and existence |
| [`essays/`](essays/README.md) | Agency, sentience, and ecological-engineering interpretations |
| [`basin/`](basin/README.md) | Live collaboration artifacts, tensions, and promotion history |
| [`misc/`](misc/README.md) | Historical and transitional notes |
| [`utils/`](utils/README.md) | Local Markdown-to-PDF helpers |

The [background note](BACKGROUND.md) records some of the observations that
motivated the earliest organismal questions.

## Companion Projects

- [graph-reflexive-coherence](https://github.com/urosj/graph-reflexive-coherence)
  implements GRC-v2, GRC-v3, and GRC-v4, the nine-port models GRC9, GRC9V3,
  and GRC9V4, and the event-driven LGRC9V3 branch.
- [reflexive-coherence-sim](https://github.com/urosj/reflexive-coherence-sim)
  is the PDE and adaptive-voxel simulation laboratory.
- [reflexive-coherence-agentic-ecology](https://github.com/urosj/reflexive-coherence-agentic-ecology)
  develops agents, shared media, primitives, and experimental ecologies.
- [reflexive-coherence-agentic-protocol](https://github.com/urosj/reflexive-coherence-agentic-protocol)
  develops basin-based multi-agent collaboration protocols.
- [reflexive-organism-model](https://github.com/urosj/reflexive-organism-model)
  preserves the originating ROM theory and implementation path.

For a worked GRC-v4 example, the four-vertex runs show how much of each node’s
update comes from baseline flow and how much comes from Read-Back. They also
compare the predicted current with the current recorded on the next step.
[Four-vertex runs](https://github.com/urosj/graph-reflexive-coherence/blob/89055aec9357b3263c60047f0bf2fa54c7255039/examples/grcv4/README.md#retained-reports)

Large simulations and maintained implementations remain in their companion
repositories so this repository can remain a papers-first research archive.

## Open Laboratory

The project welcomes mathematical corrections, critical investigations,
replications, alternative substrates, implementation experiments, and careful
reports of where a claim overreaches or a mechanism remains underspecified.

Participation does not require convergence into this repository. Independent
theoretical continuations, implementations, validations, critiques, and
derivative research worlds can remain external and still become consequential
to this lineage. See
[Research as Participation](docs/2026-08-ResearchAsParticipation.md) for the
wider participation model and [CONTRIBUTING.md](CONTRIBUTING.md) for this
repository's local participation and admission boundary.

Substantive direct work in this repository usually begins in
[`basin/`](basin/README.md), where propositions, implementations, validations,
interpretations, tensions, and promotions can retain their history. See
[basin/INDEX.md](basin/INDEX.md) for the current artifact map.

## Citation And License

Citation metadata is available in [CITATION.cff](CITATION.cff). The papers and
documentation are released under the
[Creative Commons Attribution-ShareAlike 4.0 International License](LICENSE).
