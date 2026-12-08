# Observations

The `observations/` directory contains research observations and retrospective
claims from the experimental path. These notes are not the main formal theory;
they record what the experiments revealed about PDE limits, graph resolution,
support, disjointness, and the need for multiscale/fractal structure.

The current observations focus on:

```text
PDE-only RC limitations
  -> graph-based resolution
  -> support disjointness
  -> need for FRC / F-GRC
```

## Suggested Reading Order

1. See which assumptions about fixed local dynamics motivated the move to an evolving graph. [Reflexive Coherence Dynamics](2025-12-Observations.md)
2. Follow what happens to communication when two regions of support become disconnected. [Disjoint Supports and Internal Canals](2026-02-ConnectedSpace.md)

Use the [concept index](PAPER_CONCEPTS.md) to compare the two observations.

## Paper Summaries

### [Reflexive Coherence Dynamics: PDE Impossibility and Graph-Based Resolution](2025-12-Observations.md)

This observation paper records a major turning point in the experimental path.
It starts from the variational construction of RC, then examines PDE
simulations and argues that fixed-operator PDE semiflows cannot intrinsically
select identity in the required reflexive sense.

Its main contribution is the PDE-to-graph transition: PDEs remain useful, but
identity selection and strong reflexivity require nonlocal or structurally
state-dependent operators. This motivates GRC and later graph substrates.

### [Disjoint Supports, Internal Canals, and the Need for Fractal Reflexive Coherence](2026-02-ConnectedSpace.md)

This observation paper studies what happens when support becomes disconnected.
In RC, there is no host space that keeps disconnected supports coupled. If the
support is disjoint, the pieces are actually disconnected unless a coupling
structure exists. The same logic applies in GRC: no edge means no coupling.

Its main contribution is the support-connectivity lesson. Internal canals,
fission, and disjoint basins show why single-scale support has a failure mode
and why Fractal RC or F-GRC is the cleaner multiscale fix.

## Conceptual Progression

The observations can be read as two experimental corrections:

```text
PDE-only RC is useful but insufficient for intrinsic identity selection.
Disconnected support is not secretly connected by a background host.
```

Together they motivate:

- graph substrates for explicit topology and nonlocal structure;
- GRC-9 for more mechanical internal canal/fission behavior;
- FRC/F-GRC for multiscale identity and coupling across scale.

## Where To Go Next

- Follow the graph response to the fixed-operator obstruction. [Graph Reflexive Coherence V2](../substrates/2025-12-GRC-V2.md)
- Inspect how nine ports let a node expand and reconnect to its neighbors. [Graph Reflexive Coherence 9](../substrates/2026-04-GRC-9.md)
- Explore how a field indexed by scale can represent nested structure. [Fractal Reflexive Coherence](../core/2025-11-FractalReflexiveCoherence.md)
