# Contributing and Participating

This repository is one locally governed continuation of the Reflexive
Coherence research lineage. Direct contributions are welcome, but participation
in the wider research ecology does not require convergence into this
repository. Independent theoretical continuations, implementations,
validations, critiques, and derivative research worlds may remain external and
still become consequential to this lineage.

For the wider participation model, see
[Research as Participation](docs/2026-08-ResearchAsParticipation.md). This file
defines the local contribution boundary of this repository.

## Local Sovereignty and Independent Continuation

Participation depends on two freedoms that must remain together:

1. You are free to continue and publish your own research line. You do not need
   this repository's permission to create another coherent continuation.
2. This repository is free to decide what enters its own continuation.
   Publication elsewhere does not create an obligation to merge, endorse,
   review, or respond.

Maintainer authority is local. Acceptance means that a contribution has been
adopted into this repository's history and claim boundary; it does not make the
contribution universally correct. Declining a contribution means only that it
is not entering this continuation in its present form.

## Choose a Participation Path

| Path | Where the work lives | Who governs it | Merge required? |
| --- | --- | --- | --- |
| **Direct contribution** | This repository or an admitted branch | This repository's maintainers and contributors | Yes, for entry here |
| **Independent continuation** | Your own repository or research world | You or your group | No |
| **External return** | Your own repository, with a bounded reference to the source relation | Each research world interprets the relation locally | No |
| **Independent use** | Your own work, within the license | You | No |

A pull request is one participation path, not the definition of participation.

## Local Admission Boundary

This is a papers-first research archive. It directly maintains formal papers,
theoretical investigations, interpretive arcs and essays, research
orientation, observations, collaboration history, and small supporting
utilities.

Direct contributions may include:

- corrections to derivations, terminology, references, or repository maps;
- bounded extensions or pressures on existing claims;
- investigations and interpretations whose status is clearly distinguished
  from core theory;
- observations, replications, negative results, and evidence-bound summaries
  returned from implementation repositories;
- improvements to program orientation and repository documentation;
- maintenance of local utilities and publication surfaces.

The admission threshold depends on the target surface. `core/` changes slowly
and carries the highest burden because it defines this lineage's formal spine.
New conceptual directions will often fit better in `investigations/`, one of
the theoretical arcs, `essays/`, or an independent continuation. The `docs/`
surface carries cross-program orientation, but hosting a document there does
not turn it into core theory, protocol law, or universal governance.

Large simulations and maintained implementations normally belong in companion
repositories:

- [reflexive-coherence-sim](https://github.com/urosj/reflexive-coherence-sim)
  for PDE and adaptive-voxel simulations;
- [graph-reflexive-coherence](https://github.com/urosj/graph-reflexive-coherence)
  for graph-based GRC implementations;
- [reflexive-coherence-agentic-ecology](https://github.com/urosj/reflexive-coherence-agentic-ecology)
  for agents, shared media, primitives, and experimental ecologies;
- [reflexive-coherence-agentic-protocol](https://github.com/urosj/reflexive-coherence-agentic-protocol)
  for the full agentic collaboration protocol.

Those projects define their own admission boundaries. Results from them may be
referenced, interpreted, or summarized here without moving their maintained
implementation into this repository.

### Where Direct Contributions Belong

- `orientation/`: introductions and entry points into the research content.
- `core/`: the formal spine and foundational theory.
- `substrates/`: continuum, graph, GRC, GRC9, LGRC, and LGRC9V3 substrate
  papers.
- `arc-of-becoming/`: phenomenological and embedded-observer methodology.
- `arc-of-participation/`: contextual function, identity formation,
  participation, scale, and existence.
- `reflexive-coherence-development/`: condition-oriented development papers
  and practice guides.
- `investigations/`: focused research notes and exploratory calculi.
- `observations/`: empirical and conceptual observations.
- `essays/`: interpretive and engineering extensions.
- `docs/`: cross-program orientation about the research lineage and ecology.
- `basin/`: live direct-collaboration artifacts and promotion history.
- `misc/`: historical or transitional material outside the current paper
  sequences.
- `utils/`: small local publication helpers.

## Direct Contributions

Use the direct path when you want a result to become part of this repository's
maintained continuation.

Before opening a substantial change, identify:

- the question or pressure that produced the change;
- the source paper, claim, commit, experiment, or artifact being consumed;
- what changed and why;
- what evidence supports the change;
- the strongest claim the evidence permits;
- what remains unresolved, scaffolded, producer-mediated, or
  realization-specific;
- which existing files, claims, experiments, or interpretations are affected.

Small corrections, broken links, formatting repairs, and obvious metadata
fixes can go directly to the target file. Changes that alter theory, public
semantics, evidence boundaries, experiment contracts, or repository
architecture need enough visible reasoning that another participant can later
recover what was attempted and why.

### For Papers and Theory

Distinguish whether the contribution is a:

- correction of an inherited statement;
- derivation under declared assumptions;
- reconstruction from lineage;
- interpretation;
- diagnostic example;
- conjecture or open question.

Do not move a claim into a more authoritative surface merely because it is
interesting or mathematically expressed. State its formal status and strongest
supported claim.

### For Code and Experiments

Code retained here should be small enough to support the papers-first role.
Include, as applicable:

- tests or a clear reason tests are not relevant;
- deterministic artifacts or replay instructions;
- consumed contracts and frozen assumptions;
- controls and falsifiers;
- compatibility implications;
- producer/native status and remaining naturalization debt;
- provenance and result status;
- the exact claim ceiling supported by the implementation or experiment.

Passing a test does not automatically establish the wider theoretical
interpretation. Negative results, failed replications, counterexamples, and
exposed support debt are valid contributions when their boundary is explicit.

## Basin Workflow for Direct Work

Use [`basin/`](basin/README.md) when a substantial direct contribution benefits
from a recoverable account of how it formed, especially when it:

- proposes a new interpretation, correction, or continuation;
- pressures an existing claim;
- compares evidence across papers, implementations, or observations;
- introduces a term, distinction, or diagram;
- changes how the repository explains the theory;
- leaves unresolved tension that later readers should be able to recover.

The usual movement is:

```text
proposition -> implementation -> validation -> interpretation -> promotion
```

The promoted paper or guide is the stable snapshot. The basin retains the
history that explains why the snapshot exists. A basin is a local method for
direct contribution here, not a requirement for independent continuation or
external return.

Create a dated directory:

```text
basin/YYYY-MM-DD-ShortTopic/
  README.md
  artifact-space/
    index.md
```

Templates for proposition, implementation, validation, interpretation, and
promotion artifacts are in [`basin/templates/`](basin/templates/). Use stable
artifact names of the form:

```text
<aspect>-<subject-slug>-<actor-slug>.md
```

Keep the subject slug stable across an artifact chain. If a narrower concern
develops its own propositions, implementations, validations, and possible
promotion, open a child basin under `refinements/` rather than treating
`refinement` as an artifact role.

Record enough for a later reader to recover:

- what was proposed or pressured;
- the source material and tension involved;
- what evidence was checked and what was implemented;
- what changed after validation or counter-pressure;
- what the result does not prove;
- what was promoted and what remains unresolved.

See the [basin guide](basin/README.md) for the complete artifact roles,
templates, and refinement structure, and the [basin index](basin/INDEX.md) for
the current artifact map.

## Evidence, Claims, and Promotion

Classification is not promotion. Naming a pattern does not make it
established. State the strongest useful claim the evidence supports and then
state the ceiling.

Do not silently promote:

- a sign into a stable capacity;
- scaffolded success into native capacity;
- one run into a regime;
- a mechanism into an ecology;
- source-reported success into independent verification;
- local semantic similarity into identity;
- a merged contribution into universal authority.

When promoting basin work into a stable paper or guide, identify the result as
a definition, observation, supported result, blocked path, or future-work note.
If a maturity label is useful, use it conservatively:

- `experimental`: a local idea without validation yet;
- `validated-local`: positive validation inside one basin or realization;
- `probe-proven`: survived a meaningful pressure test or independent check;
- `reusable`: appears to travel beyond one basin;
- `stable`: survived repeated reuse without reopening its core claim.

Promotion should cite its source basin and supporting artifacts, name the files
changed, and preserve remaining tensions. Unknown, blocked, unsupported, and
realization-dependent are valid results.

## Pull Requests and Review

A substantive pull request should include, as applicable:

- the stable-file changes proposed for admission;
- links to any basin or external evidence supporting them;
- tests, validation, or rendering checks relevant to the changed surface;
- the contribution's claim boundary and unresolved tensions.

When a basin was used, link the promotion artifact to the changed stable files.
Direct pull requests to paper files remain appropriate for small, obvious
corrections.

Review decides whether the change belongs in this repository, whether its
evidence and status are represented accurately, and whether it preserves the
coherence of affected surfaces. It does not decide whether the contributor may
continue the work elsewhere.

## Independent Continuations

An independent continuation may reinterpret the papers, implement another
substrate, define another experiment family, maintain another taxonomy or
Atlas, or use another evidence and governance regime.

If you want the relation to this lineage to remain recoverable later, it is
useful to preserve:

- the source repository and commit or release consumed;
- what was inherited unchanged;
- where and why the continuation diverged;
- its claim boundaries and evidence status;
- its license and attribution obligations.

Do not imply that this repository endorses an external continuation unless
that relation has been explicitly established.

## Returning Work Without Merging It

Independent validation, failed replication, alternative implementation,
counterexample, boundary correction, domain mapping, or theoretical
reconstruction can become consequential here without being merged.

A useful external return should provide one bounded pointer and enough context
to understand the proposed relation:

```markdown
# External Return

## Source consumed
- Repository:
- Commit / release:
- Relevant artifact or claim:

## Local work
- Repository:
- Experiment / implementation / paper:
- What was changed or tested:

## Result
- Strongest supported claim:
- Evidence and controls:
- Blocked stronger claims:

## Proposed relation
- Why this may matter to the source work:
- What remains uncertain or interpretation-dependent:
```

Publish an external return in your own space. This repository encounters
external work through active discovery and local interpretation; external
publication does not mutate this repository's state.

If this repository exposes or explicitly permits a direct notification
channel, one bounded pointer may also be sent through that channel. A GitHub
issue can serve as such a channel only when it is enabled and accepted for that
purpose. This is an opt-in coupling, not the default return mechanism. A
pointer invites local examination; it does not create an obligation to merge,
endorse, review, or respond.

## Agentic Protocol

Use the Agentic Protocol when the meaning, relation, or claim itself needs to
be formed and pressured rather than merely documented, for example when work
is contested, unfamiliar, structurally consequential, or involves a semantic
relation whose interpretation should remain recoverable.

Protocol artifacts are support for inquiry, not compliance decoration. Small
and obvious maintenance changes should remain small.

## Governance

Governance may inspect this repository and produce bounded evidence, claims,
trajectory, regime, ecology, composition, or return interpretations in its own
workspace. Governance does not modify this repository from a governance cycle.
Any governance finding that becomes consequential here must return through a
separately authorized local contribution or project action.

## Conduct and Boundaries

Participation does not require agreement, but it requires respect for local
boundaries, provenance, and the ability of others to continue. Do not
misrepresent endorsement, erase lineage, flood repositories to force
attention, or use automated agents for unsolicited high-volume submissions.
Non-response is not acceptance or rejection of a scientific claim.

All direct participation is also governed by the
[Code of Conduct](CODE_OF_CONDUCT.md) and [license](LICENSE).

## Quick Guidance

- **I found a typo or broken link:** open a small pull request.
- **I have a substantial correction or extension:** use the direct path and
  open a basin when its reasoning history should remain recoverable.
- **I have a major alternative theory or design:** an independent continuation
  may be the clearer path; propose direct admission only when convergence is
  useful.
- **I independently validated or contradicted a result:** publish it in your
  own space and provide one bounded return pointer.
- **I want to reinterpret the theory:** propose an investigation here or form
  another theory lineage.
- **I want to use the work independently:** do so within the license; return is
  welcomed but not compelled.
- **I want ordinary shared-repository collaboration:** pull requests and local
  review remain available when participants choose that regime.
