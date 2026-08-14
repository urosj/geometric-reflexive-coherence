# Research as Participation

## Distributed Continuation, Contribution, and the Formation of Research Ecologies

**Date:** 2026-08-11

**Status:** Draft 1 — participation vision, theoretical investigation, and engineering orientation

Copyright © 2026 Uroš Jovanovič, CC BY-SA 4.0.

## Abstract

Open-source research is commonly organized around an upstream repository. A participant forks the work, develops a change, and returns through a pull request whose acceptance or rejection determines whether the change enters the main continuation. This is a powerful regime when the intended result is one coherent implementation. It becomes more restrictive when the object under cultivation is research possibility itself. Several forks can remain visible while every consequential future still depends on one authoritative lineage deciding what belongs.

This paper develops another participation orientation for Reflexive Coherence research. A clone or derivative repository need not be understood primarily as a temporary deviation awaiting upstream judgment. It can become a locally governed research world: a continuation with its own questions, implementation choices, experiments, evidence boundaries, interpretations, Atlas, and history. Such a world may cooperate through ordinary open-source practices, remain independent, become an integrator, or form another research ecology. Its work can become consequential elsewhere without being merged, and work from elsewhere can become consequential within it only through an active local encounter.

The resulting model is distributed without requiring one global Atlas, synchronized semantic ontology, federation authority, or universal contribution workflow. Public repositories, immutable histories, URLs, feeds, and ordinary Web discovery provide a material surface. The Agentic Protocol supplies a process through which an encountered external formation can acquire bounded meaning relative to a local inquiry. Governance supplies situated read-back: a read-only evidence process that observes claims, trajectories, regimes, ecologies, compositions, debts, and returns without taking control of the worlds it observes. Local Atlases retain what each world has actually encountered, interpreted, admitted, rejected, or left unresolved.

The theoretical ground comes from the existing RC development. *The Continuation Spectrum* shows why a present realization does not exhaust what an identity can become next. *Read-Back* distinguishes retained formation from its active return into present activity and closes the reciprocal path through which present activity changes what will later be retained. Participation ecology generalizes this relation across identities: one continuity can change conditions through which another continuity subsequently continues. *Formative Plurality* then identifies the ecological quality at stake. Many current participants or repositories are insufficient; the deeper question is whether materially differentiated continuation remains capable of persistence, transformation, replacement, or re-formation after history has acted.

The paper develops three scale-recursive horizons. At **L1**, a local research world is driven by a person, agents, or a group governing one continuation boundary. At **L2**, independently continuing research worlds become participants in a distributed research ecology through publication, discovery, semantic encounter, validation, return, and locally interpreted import. At **L3**, whole research ecologies become participants in a multi-ecology world, where different regimes of cooperation, competition, isolation, exchange, ownership, permeability, and dominance can coexist and where the boundaries between ecologies can themselves be cultivated.

At every horizon three functions recur without becoming one thing. **Formation/content** changes the world by producing papers, code, experiments, relations, or boundary regimes. **Protocol** preserves how uncertain participation proceeds and how meaning becomes returnable. **Governance** reads what has formed, distinguishes evidence from aspiration, and identifies what deserves further contact. The same pattern recurs, but its object changes with the horizon.

The architecture is not offered as an already demonstrated distributed ecology. The current RC repositories have practiced the substrate and L1 spiral: core papers generate substrate questions; graph experiments return bounded evidence to agentic ecology; ecological interpretations produce new substrate demands; protocol preserves reasoning formation; governance observes cross-project trajectories and returns. Independent L2 cross-formation and stable L3 multi-ecology regimes remain open. The paper therefore transitions from vision and theory into realizable engineering through existing use cases, architectural invariants, failure modes, and a first two-world semantic-return experiment.

The central proposal is:

> **Research participation need not require convergence into one authoritative repository. Locally coherent research worlds can remain independently generative, expose retained formations without mutating one another, actively form the semantics of their encounters, and allow those encounters to reshape later continuation. At wider horizons, such worlds can form ecologies, and ecologies can participate through evolving boundaries without surrendering the plurality of their internal regimes.**

---

## Formal Status, Scope, and Intended Use

This paper is a participation paper for the Reflexive Coherence repository ecology. It is intended to provide the conceptual ground referenced by repository-level contribution surfaces such as `CONTRIBUTING.md`. Those local files should explain how a particular repository admits direct contributions, recognizes independent continuations, publishes return surfaces, and governs its own boundary. This paper explains why contribution need not be identified with admission into one repository and how the wider research ecology can remain coherent without acquiring a single authoritative continuation.

The paper is simultaneously visionary, theoretical, practical, and engineering-oriented, but the status of each movement remains distinct.

The **vision** describes a possible distributed research world in which independently governed continuations can coexist and become consequential to one another without forced convergence.

The **theoretical investigation** derives the architecture from continuation, read-back, participation, contextual function, scale recursion, and formative plurality. These concepts constrain the proposal; they do not prove that a distributed research ecology already exists.

The **practical account** uses the present RC repository constellation, Agentic Protocol, and governance workspace as already practiced L1 evidence. It then follows concrete use cases into the first proposed L2 interactions.

The **engineering orientation** identifies realizable components, interaction surfaces, invariants, failure modes, and an experimental path. It does not freeze a final schema, discovery protocol, global trust model, or multi-ecology governance system.

Several claim boundaries remain explicit.

First, no claim is made that ordinary open-source development is wrong or obsolete. It is one highly effective ecological regime, especially when participants intend to cultivate one coherent implementation.

Second, no claim is made that every fork, clone, or repository is already a participant in a research ecology. Multiplicity, public availability, and Git ancestry do not by themselves establish cross-formed continuation or formative plurality.

Third, no claim is made that the wider repository network forms one RC identity, one subject, one hive mind, or one superintelligence. Scale-recursive organization makes those questions intelligible; it does not answer them.

Fourth, the Agentic Protocol is not treated as a universal ontology of semantic links. Its present role is to preserve the becoming of knowledge inside basins. Its proposed cross-repository role is to let the meaning of an encountered relation be formed, pressured, and made returnable without requiring global semantic standardization.

Fifth, governance is not treated as authority over governed projects or over a distributed ecology. Its existing contract is read-only with respect to governed sources. It produces situated evidence and interpretation for the world that operates it.

Finally, the long-range possibility of an RC-native distributed field remains speculative. The first architecture requires no speculative infrastructure. Git, the Web, ordinary files, local agents, the existing protocol, and governance are enough to begin testing the essential relation.

---

# 1. The Research World We Are Trying to Make Possible

Imagine that another researcher encounters the Reflexive Coherence papers and sees a direction different from the one currently cultivated in the originating repositories. They may agree with the core definition of identity but disagree with the reconstruction of read-back. They may accept the continuation spectrum while choosing another substrate. They may decide that a relation currently implemented through a producer should be native in their runtime. They may reject an Atlas classification, run another experiment, or build a different ecology around the same source papers.

In the usual open-source picture, their repository remains legible mainly through its relation to upstream. It may be a useful fork, a candidate contribution, or a long-lived divergence, but the central question often remains whether its changes should return to the originating repository. The maintainers of that repository have to spend time deciding what belongs, which interpretation is correct enough to merge, whether a new abstraction fits the architecture, and how a divergent research direction should be represented without weakening the coherence of `main`.

The alternative developed here begins from another premise:

> **The derivative repository may already be a valid continuation in its own right.**

It can inherit a particular version of the theory, name its own direction, preserve its own evidence, and continue under its own conditions. It may still submit a pull request. It may cooperate closely with the originating repository. It may form a group around one shared line and use familiar OSS governance internally. But none of those relations is required for the continuation to be legitimate or scientifically consequential.

The originating repository retains full authority over its own continuation. The derivative repository gains full authority over its own. The historical lineage remains visible through Git, citation, and provenance, but lineage does not become sovereignty.

The difference can be written compactly as

$$
\boxed{
\text{local stewardship}
\not\Rightarrow
\text{authority over the wider research ecology}.
}
$$

This is not an attempt to dissolve authorship, standards, or boundaries. A core-paper repository can remain slow and conservative. A runtime can preserve a strict public API. An experiment repository can reject unbounded claims. A group can require review before anything enters its shared branch. Local boundaries are conditions of coherent continuation, not failures of openness.

What changes is the interpretation of what lies outside those boundaries. Rejection from one repository no longer implies rejection from the research ecology. A result can remain external and still reshape later work. A fork can become an independent laboratory. A conflicting interpretation can become a durable branch of theory. A failed replication can contribute more to the ecology than an accepted patch. A local Atlas can preserve another classification without requiring the originating Atlas to surrender its own.

The resulting world does not require everybody to work alone. Several participants can cultivate one repository together. Organizations and communities can form distributions or integrator projects. Some lineages may become highly connected and widely trusted. Others may remain narrow and specialized. The vision is not atomization. It is the removal of one unnecessary implication:

$$
\boxed{
\text{participation}
\neq
\text{convergence into one upstream continuation}.
}
$$

A participant should be able to take the work, continue it, publish what forms, and let others decide whether and how it becomes consequential to them. Equally, no participant is entitled to mutate another world, demand its attention, or require adoption of its interpretation.

The symmetry is:

$$
\boxed{
\text{freedom to continue and emit} +
\text{freedom to encounter, reinterpret, or refuse}.
}
$$

This is the invitation inside the architecture. One does not need permission to explore another continuation of RC. One also does not gain authority over what another research world must accept. The ecology forms between those freedoms.

---

# 2. Upstream Is One Ecological Regime

The upstream model should not be caricatured. It solves a real problem. When many people need one kernel, one library, one documentation set, or one release lineage, somebody has to preserve compatibility and decide what enters the shared artifact. The workflow

$$
\text{fork}
\longrightarrow
\text{change}
\longrightarrow
\text{review}
\longrightarrow
\text{merge or rejection}
$$

is not an arbitrary hierarchy. It is a practical way to maintain one coherent continuation under multiple contributions.

The limitation appears when that regime is silently generalized from one artifact to the whole research possibility space. If every meaningful continuation must eventually be evaluated by one upstream boundary, then a project can contain many contributors and visible forks while remaining formatively singular. The number of branches increases; the authority over what counts as the consequential future does not.

This is precisely the difference between multiplicity and formative plurality developed in *Formative Plurality*. Present diversity does not tell us whether materially different continuations remain capable of forming through history. A repository can display many experiments, modules, and contributors while all paths ultimately depend on one regime. Conversely, a small number of independently viable research worlds may preserve more differentiated future formation than a crowded but tightly terminalized project.

The alternative is not to abolish upstream. It is to bound its meaning.

Within a local research world, `main` can remain the strongest present basin. It can carry tested code, canonical papers for that lineage, accepted evidence, and stable guidance. Maintainers can refuse changes that do not fit. But `main` is then understood as

> **the continuation this world currently cultivates,**

not

> **the final authority over every continuation that descends from its work.**

This reframing changes the burden on maintainers. They no longer need to decide whether every valuable external direction should somehow be represented internally. They only decide whether it belongs to their current continuation. A rejected proposal can remain alive elsewhere. An incompatible architecture can develop its own evidence. An external result can later be read back without its implementation ever entering the original tree.

It also changes the meaning of success for the derivative world. Success need not culminate in acceptance upstream. It can consist in forming a coherent repository, producing bounded evidence, attracting collaborators, exposing a useful implementation, correcting a claim, or creating an Atlas that makes a different possibility field visible.

The ordinary OSS regime remains available wherever it is useful. The distributed ecology adds another relation around it:

$$
\boxed{
\text{upstream coherence locally} +
\text{independent continuation ecologically}.
}
$$

That relation is the first practical expression of the paper's central theoretical claim: identities can remain locally coherent while participating in a wider ecology that does not collapse them into one center.

---

# 3. From Fork to Participant

Git already gives a derivative repository persistent ancestry. It does not, by itself, make that repository a research participant.

A participant in the present sense is not merely an addressable object or an active user. It is a locally continuous formation with a boundary, history, susceptibility, support relation, and repertoire of continuation. Its present activity arises through those conditions and can change the field through which later activity proceeds.

A repository begins to function as a **local research world** when it carries more than copied content. It has to acquire a direction of inquiry, a way of distinguishing claims, a history of experiments and interpretation, and enough boundary to decide what enters its own continuation. The participant may be one person, a person with agents, a team, or a larger group. The relevant unity is not biological individuality. It is one locally governed write and interpretation boundary.

Call such a world

$$
W_A.
$$

Its state is distributed across papers, source code, issue or basin histories, artifacts, experiment results, local Atlas entries, and governance evidence. No one file is the world. The world is the continuing relation through which those formations remain mutually consequential.

## Agency remains situated

The participation orientation does not require the research world to become one higher-order agent before the architecture can work. Agency first remains with the operators, computational agents, and groups that act from their own identity, values, history, support, and presently available continuation. Their choices are not detached selections from a globally represented option set. They are locally formed movements through what the current research world makes available.

The world can nevertheless carry agency-like functions that no one participant performs alone. It can retain a question across personnel change, route evidence into another repository, regenerate a role through another agent, or preserve a claim boundary after the original author has left the immediate task. These wider functions are real when they are causally carried by the project relation. They do not by themselves prove that the repository world is one RC identity, one agent, or one subject.

The same distinction becomes decisive at L2. A distributed research ecology does not require a global chooser deciding which continuation should win. Local worlds act from their own orientations, and their consequences compose. Collective intelligence, if it forms, should therefore be treated as an emergent higher-horizon question rather than installed as the controller of the network.

This is directly continuous with the participation interpretation of an ant colony, while remaining a different realization. In the ant case, a nest, trail, brood field, trophallactic circulation, and role history do not carry colony function independently. Their function arises through the recurring relation that shapes later local continuation. In the research case, a paper, module, experiment, Atlas entry, or protocol artifact likewise acquires project function through the continuing world in which it is read, tested, revised, and returned.

The analogy should not be overpromoted. A repository is not thereby alive, sentient, or one RC identity. The ant paper itself keeps stable plural ecology distinct from higher-order identity. The useful inheritance is the horizon discipline:

$$
\boxed{
\text{participant at one horizon}
\longleftrightarrow
\text{constituent, medium, or context at another}.
}
$$

At the local horizon, a researcher or agent participates in a repository world. At the distributed-research horizon, the repository world becomes a participant. Its papers, code, and Atlas become part of its retained medium. At a wider horizon, several research worlds may form a research ecology whose own relation can later participate in a multi-ecology world.

This scale recursion is why the architecture cannot be one undifferentiated network. The bearer changes at each horizon. So do the relevant boundary, state, activity, medium, protocol, governance, and evidence.

The next question is how one such world can enter another's continuation without writing into it.

---

# 4. Publication Is Emission, Not Transfer

Suppose world $W_A$ completes an experiment and publishes the result. Its own state changes:

$$
W_A(t)
\longrightarrow
W_A(t+1).
$$

The new paper, code, artifact, or Atlas entry becomes publicly addressable. Call that emitted formation

$$
P_A.
$$

Nothing else has happened.

World $W_B$ has not been updated. Its Atlas has not received an entry. Its issue tracker has not changed. Its agents have not been interrupted. Publication creates availability for relation; it does not create the relation itself.

This gives the first architectural invariant:

$$
\boxed{
\text{external emission}
\not\Rightarrow
\text{local integration}.
}
$$

The distinction is easy to lose because many current communication systems mutate the receiver's surface. An email changes an inbox. An unsolicited issue changes a repository's issue list. A direct message changes a queue. In the default relation proposed here, the remote publication changes only the publishing world and the public environment. Another world must become active before the publication enters its local medium.

If $W_B$ later chooses to encounter the publication,

$$
W_B
\xrightarrow{\mathrm{read}(P_A)}
W_B',
$$

the crossing is locally authorized. The authorization may be direct—an operator follows a link—or delegated to a crawler operating under local policies. Either way, the active susceptibility belongs to $W_B$.

This suggests a pull-oriented discovery model. A participant can follow repositories, query topics, traverse links, or consult aggregators. A feed does not push semantic state into the receiver; it exposes a compact surface that the receiver's own agent may poll. Subscription means

> **permission I give my own process to look elsewhere,**

not

> **permission I give another world to write into mine.**

The distinction sharply reduces one class of denial-of-service pressure. A stranger cannot fill another world's Atlas, evidence tree, or semantic queue merely by publishing. Local state-write intrusion is blocked by construction. Attention attacks remain possible: a participant can publish noise, manipulate aggregators, create fake citation loops, or attempt to dominate discovery. Those are real engineering problems, but they remain problems of local susceptibility and attention rather than unauthorized mutation.

Direct channels can still exist. Two worlds may share a repository, enable issue creation, accept webhooks, authorize agent access, or establish a joint experiment. Such coupling is not forbidden. It becomes an explicitly opened boundary rather than the assumed shape of participation.

Publication is therefore best understood as **emission into an encounterable field**. The event can remain dormant for everyone else. Its ecological significance begins only when another continuation meets it.

# 5. Meaning Forms in the Encounter

A distributed ecology of repositories does not require links to carry globally agreed semantics.

A link can be extremely thin. It may say only that one publicly addressable formation appears relevant to another. It gives adjacency, provenance, and a place to begin. The difficult question—what the relation actually means—can remain open until someone cares enough to investigate it.

Suppose $W_A$ publishes an experiment $x_A$. World $W_B$ has a local Atlas object $y_B$ that appears related. A globally standardized semantic web would try to state the edge in advance:

```text
x_A implements y_B
```

or:

```text
x_A contradicts y_B
```

But $A$ and $B$ may not use the same ontology. What $A$ calls a primitive, $B$ may understand as a composition. What $A$ treats as native behavior, $B$ may recognize as producer-supported. Their evidence ceilings, identity horizons, and experimental controls may differ. A fixed edge label would often hide the very question that makes the encounter scientifically valuable.

The stronger relation is therefore contextual:

$$
\mathrm{Meaning}
\left(
 x_A\leftrightarrow y_B
 \mid
 W_A,W_B,Q
\right) =
r_{B\leftarrow A},
$$

where $Q$ is the inquiry through which $B$ encounters $A$, and $r_{B\leftarrow A}$ is the relation that $B$ can honestly retain after reading and pressure.

This is where the Agentic Protocol enters.

The protocol does not need to define the universal meaning of the link. It defines a process through which the relation can become meaningful and returnable. Its current local loop—proposal, implementation, validation, interpretation—is already built for questions whose final property-space cannot be known in advance. The proposal gives orientation; source contact and validation reveal what actually appears; interpretation names the result without silently promoting it; later work can reopen the relation through a bounded refinement.

A cross-repository semantic basin might therefore begin with a proposal such as:

> Remote experiment $x_A$ may instantiate the history-conditioned state relation represented by $y_B$.

That sentence is not an accepted edge. It is the orientation of the inquiry.

The basin then preserves what the agent actually reads: the source experiment's declared question, consumed assumptions, implementation, controls, artifacts, claim ceiling, blocked interpretations, and later corrections. The local world can compare these with its own objects. It may probe the relation through code, artifact replay, or a new experiment. It may discover that the relation is strong only under one mapping, that the evidence is weaker than the terminology suggests, or that the apparent equivalence fails.

Several outcomes are legitimate:

$$
\begin{aligned}
 r_{B\leftarrow A}
 & = \text{independent support under a declared mapping},\\
 r_{B\leftarrow A}
 & = \text{partial correspondence with additional debt},\\
 r_{B\leftarrow A}
 & = \text{alternative realization of a wider relation},\\
 r_{B\leftarrow A}
 & = \text{counterexample to a local assumption},\\
 r_{B\leftarrow A}
 & = \text{no supported semantic relation}.
\end{aligned}
$$

Failure to establish the relation is not protocol failure. It prevents a thin link from becoming false shared meaning.

The relation also need not be symmetrical. When $A$ later encounters work produced by $B$,

$$
 r_{A\leftarrow B}
\neq
 r_{B\leftarrow A}
$$

may be entirely appropriate. Each relation is formed through another local context and question. Semantic interoperability does not require semantic synchronization.

The current protocol pockets suggest a practical division of depth. V3 is the safer regime when the external relation is contested, unfamiliar, or structurally consequential. It preserves the explicit artifact chain needed for later re-entry. V4-elegant may carry a compact continuation once the relation is sufficiently bounded. The emerging V5 placement, routing, and cultivation direction is potentially valuable before either one: an agent encountering a remote formation needs to decide whether to ask one question, continue lightly, preserve the link without interpretation, hand off, escalate into a full basin, or close the encounter. That use remains prospective, but it arises naturally from the actual protocol development rather than from an invented federation layer.

This makes the distributed semantic web different from both a universal ontology and ordinary unstructured browsing. The Web supplies addressable formations. The protocol lets a situated participant form the meaning of an encounter without requiring either world to surrender its own vocabulary.

---

# 6. Read-Back Across Research Worlds

The distinction among publication, encounter, and integration is not merely a networking convenience. It is the research-world realization of the distinction reconstructed in *Read-Back*:

$$
\boxed{
\text{retention}
\neq
\text{read-back}
\neq
\text{write-back}.
}
$$

A published repository can remain present for years without changing anyone else's continuation. It is retained in the wider addressable environment, but it is not currently active in another world.

Read-back begins when a participant encounters the retained formation and that encounter changes present activity. If $P_A$ is a published result from $A$, then

$$
P_A
\longrightarrow
\mathrm{Read}_B(P_A)
\longrightarrow
\Delta W_B
$$

is the minimal cross-world read-back relation. The publication has become part of the conditions from which $B$ continues.

Write-back occurs when $B$'s changed activity leaves another retained formation:

$$
\Delta W_B
\longrightarrow
P_B.
$$

If $A$ later encounters $P_B$ and changes again, the full cycle becomes

$$
\boxed{
W_A
\longrightarrow
P_A
\longrightarrow
W_B'
\longrightarrow
P_B
\longrightarrow
W_A'.
}
$$

The cycle does not require agreement. It requires consequence with recoverable lineage.

This gives a precise meaning to **return**. A return is not necessarily a patch coming back to the originating codebase. It is a structured aftereffect through which another world's use, validation, criticism, interpretation, or implementation becomes available to change later continuation.

Several return forms are possible.

A **reference return** leaves the remote formation where it is and records a local relation to it. A **remote import** uses an external source while preserving that source as the live authority. A **frozen import** copies a declared version into the local world so that later work can continue from a stable object. A **full continuation import** may absorb code or text while preserving provenance and the interpretation under which it was admitted. None of these implies that the imported meaning is identical to the source world's meaning.

The local Atlas is one slow read-back surface for these relations. It should not be confused with a universal catalog. It records what this world has actually made consequential: which external formations it has encountered, how they were mapped, what evidence was accepted, what remains contested, and what new possibility or constraint resulted.

The Atlas therefore retains more than findings. It retains local changes in the possibility field. An entry may say that a remote experiment supports one primitive, that another implementation reveals a missing transformation, or that a claimed equivalence failed under the local evidence standard. Later participants need not replay the entire encounter to inherit its effect, although provenance should remain available when the relation is pressured again.

This is directly analogous to the core read/write relation without claiming identical mathematics. What has formed changes present activity; present activity changes what remains formed; what remains formed changes what can become next. At the research horizon:

$$
\boxed{
\text{published and locally retained relation}
\longrightarrow
\text{changed next inquiry}
\longrightarrow
\text{changed retained research world}.
}
$$

The same publication can be read differently by several worlds:

$$
P_A
\longrightarrow
\begin{cases}
\Delta W_B,\\
\Delta W_C,\\
0\text{ in }W_D.
\end{cases}
$$

The difference is not noise around one canonical interpretation. It expresses identity-relative susceptibility. World $B$ may be prepared to see a missing primitive; $C$ may see a contradiction to its theory; $D$ may have no current relation to the result. The public formation does not contain one forced future.

---

# 7. The Shared Medium Is Distributed Rather Than Stored

Once publication and read-back are separated, the question “where is the shared medium stored?” changes form.

There is no need for one object

$$
M_{\mathrm{global}} =
\mathrm{merge}(W_1,W_2,\ldots,W_N)
$$

that contains the authoritative state of the research ecology. Such an object would reintroduce the very center the architecture is trying to avoid. It would also be epistemically misleading, because no observer has encountered every repository, interpreted every claim, or resolved every semantic relation.

The distributed shared medium is enacted through four relations:

$$
\boxed{
\text{publicly addressable local formations} +
\text{discoverability} +
\text{active selective encounter} +
\text{locally retained consequence}.
}
$$

Each world stores its own state. Each world exposes only what it chooses to publish. Each world decides what to encounter. The wider medium exists because those local formations can become mutually consequential across boundaries.

From $A$'s horizon, the currently effective medium is not the whole Web. It is something closer to

$$
M_A(t) =
W_A(t) +
\sum_B r_{A\leftarrow B}(t),
$$

where the sum is conceptual bookkeeping for the external relations that $A$ has actually retained. From $B$'s horizon,

$$
M_B(t)
\neq
M_A(t).
$$

This is not a synchronization defect. It is situated participation.

The ant-colony interpretation provides a useful analogy. Colony organization is not stored in one global representation. Trail, nest architecture, trophallactic circulation, brood distribution, recognition, territory, and developmental history carry different consequences at different timescales. No ant reads the whole. The colony becomes consequential through the composition of locally available differences. Likewise, the distributed research medium need not present one complete semantic state to every participant. A local world encounters what becomes relevant through its current direction, sources, and history.

The analogy also reveals why one central Atlas is insufficient. An Atlas can become highly connected and widely useful. It can serve as an integrator or distribution. But it remains one world's slow synthesis surface. Other Atlases may classify differently, preserve other evidence, or ignore entire regions. A central Atlas becomes terminalizing only when absence from it is treated as absence from the research ecology, or when admission into it forces local worlds to replace their own meanings.

The same applies to aggregators, search engines, package distributions, and recommendation services. They can be enormously useful participants. They can improve visibility, preserve provenance, summarize clusters, or provide support. They should not be mistaken for the medium itself. They are worlds that cultivate particular views of the medium.

The shared medium is therefore not a service to be deployed. It is a distributed causal relation to be made more inhabitable.

---

# 8. Contribution Without Convergence

Once the shared medium is understood this way, contribution no longer has one canonical form.

The conventional path remains valid:

$$
\text{code or text change}
\longrightarrow
\text{pull request}
\longrightarrow
\text{local admission}.
$$

But the ecology can also recognize:

- an independent validation that never modifies the source repository;
- a failed replication that narrows an existing claim;
- an alternative substrate realization;
- a producer implementation that exposes naturalization debt;
- a theoretical criticism that changes another repository rather than the paper it criticizes;
- a translation into another domain;
- a new Atlas that preserves a different classification;
- a fork that forms a coherent research lineage of its own.

These are not secondary because they failed to merge. Their contribution is measured by what they make possible, correct, or newly visible in the ecology.

The governance project's concept of a generative project medium is especially useful here. A creator does not merely make content. In the generative sense, the creator forms a medium in which others can enter, act, interpret, test, extend, and become more capable. Contributors draw support from that medium and may return structured aftereffects: validation, implementation, critique, failed replication, boundary correction, documentation, or a derivative basin.

This reframes the creator/contributor relation without erasing either role. The originating work carries lineage, direction, and support. The derivative participant does not merely serve the origin. Their situated continuation can produce something the originating world could not have produced from its own history alone.

The loop is:

$$
\begin{aligned}
&\text{world }A\text{ exposes support},\\
&\text{world }B\text{ draws from it and transforms it through situated work},\\
&\text{world }B\text{ emits a structured consequence},\\
&\text{world }A\text{ or others may later inherit a richer field}.
\end{aligned}
$$

Extraction is not inherently harmful. Research must be usable. A paper nobody can draw from is not yet a functioning medium. The distinction lies in what use does to future formation. Usable extraction enables local work. Depleting extraction reduces support or severs lineage. Generative contribution returns structured capacity. Exploitative capture draws from the medium while blocking return, provenance, or later independent formation.

This gives repository contribution files a new role.

A `CONTRIBUTING.md` should still explain branches, tests, style, review, and direct admission. But it can begin from a broader statement:

> **Contribution to this research ecology does not require convergence into this repository.**

It can then describe the local participation boundary:

- what this repository accepts directly;
- which surfaces are intentionally conservative;
- how independent validations can be published elsewhere;
- how external continuations can preserve lineage;
- what kind of return or reference surfaces this world can currently encounter;
- which direct channels require permission.

The participation paper supplies the shared orientation. The local contribution file specifies how one world instantiates it.

This also relieves the originator of an impossible obligation. They need not manage every possible continuation, decide right from wrong for the entire ecology, or absorb every valuable direction. They remain responsible for the coherence of their own world and for the honesty of the boundaries they publish. Others are responsible for theirs.

Contribution then means becoming consequential, not becoming subordinate.

# 9. Formative Plurality at the Research Horizon

A distributed network of repositories can still fail to become a plural ecology.

A million inactive forks are multiplicity. So are thousands of repositories that merely repeat one implementation, depend on one provider, or preserve nominal differences while every meaningful future remains conditioned by one platform or authority. Formative plurality asks a harder question:

> **After the history of participation has acted, can materially differentiated research continuations still persist, transform, be replaced, or form again?**

At the research horizon, the quality requires more than public permission to fork. A derivative world needs enough support to become independently coherent. Its evidence must remain interpretable. It needs routes through which another world can discover and understand it. Its continuation should not depend entirely on approval from the origin. And the wider ecology must allow differentiation to recur rather than preserving only a fixed list of current projects.

This gives four related but distinct conditions:

**Independent viability** means that a research world can continue without being continuously hosted, interpreted, or authorized by another.

**Material differentiation** means that its difference changes what can be investigated, implemented, evidenced, or concluded. Renamed copies do not create strong plurality.

**Cross-formation** means that the worlds can become consequential to one another. Completely isolated projects can be independently viable without yet forming one ecology.

**Continued differentiability** means that the ecology retains pathways through which new research worlds, interpretations, implementations, and relations can form after existing histories have become strong.

The last condition prevents the vision from turning into preservation of a snapshot. The goal is not to keep every current repository alive forever. A project may stop, merge, split, or be superseded. One implementation may become unnecessary. A theory branch may dissolve under evidence. What matters is whether the ecology retains conditions from which materially different formation can return.

The distinction also changes how centrality is interpreted. A repository may become a common reference, a widely used runtime, or the most connected Atlas. Centrality can be generative when it exposes support, preserves provenance, and makes independent formation easier. It becomes dangerous when local success quietly acquires control over the conditions under which alternatives can continue.

The relevant sequence from *Formative Plurality* transfers directly:

$$
\boxed{
\text{competition}
\neq
\text{dominance}
\neq
\text{terminalization}.
}
$$

Two runtimes can compete for performance, users, or explanatory power while both remain viable. Dominance begins when other continuations become persistently dependent on one regime's infrastructure, recognition, distribution, or access. Terminalization is stronger again: the relevant alternative formation is no longer reachable within the declared boundary and horizon.

This means the architecture does not require every participant to cultivate cooperation. One world may be generous and open. Another may be conservative. Another may optimize for commercial advantage, speed, formal rigor, or exclusivity. RC does not install formative plurality as a universal moral objective.

But a world that explicitly cultivates a formative research ecology can adopt one practical orientation:

> **Local success should not automatically grant unbounded control over the conditions of other research formation.**

That principle does not prohibit popularity, authority inside one's own world, paid services, distributions, standards, or strong boundaries. It asks whether those successes are being converted into terminal control over other worlds' ability to continue.

The same discipline applies internally. A repository committed to plurality can still reject a patch, close an issue, block a crawler, refuse a license, or terminate a collaboration. Formative plurality does not protect every continuation. The question is what those constraints do to the wider capacity for differentiated research formation.

A local boundary can preserve plurality. An apparently open ecosystem can destroy it.

---

# 10. Three Scale-Recursive Horizons

The architecture becomes clear only when its horizons are kept separate. The same words—participant, medium, protocol, governance, contribution—change meaning as the bearer changes.

The layers are not administrative tiers. An upper layer does not command the lower one. Instead:

$$
\boxed{
L1\text{ participates in }L2,
\qquad
L2\text{ participates in }L3.
}
$$

Beneath them is the technical substrate. Above the substrate, each horizon owns its continuation while becoming a participant in a wider field.

## 10.1 Substrate: persistence and addressability

The substrate consists of the mechanisms that make durable distributed work possible:

$$
\boxed{
\text{Git} +
\text{Web addressing} +
\text{storage} +
\text{compute} +
\text{execution environments}.
}
$$

Git supplies immutable ancestry, cloning, branching, versioned artifacts, and local write authority. The Web supplies addressability, retrieval, linking, and discovery surfaces. Storage and compute make code, papers, artifacts, and agents executable.

The substrate does not decide what an artifact means, whether a claim is supported, whether another world should care, or under what conditions two ecologies should coexist. Those are ecological functions carried by the layers above it.

The current RC program has already practiced a substrate-to-local spiral. Core concepts become graph and simulation questions; experiments produce bounded artifacts; ecological interpretation consumes those results; new theoretical and substrate demands return. The substrate is therefore not an imagined foundation. It is an active participant in the local research world.

## 10.2 L1: Local Research World

At L1, the primary participant is a person, agents, a team, or another bounded group operating one locally governed research continuation:

$$
W_A.
$$

Its central question is:

> **What do we explore, admit, retain, and publish?**

The world may span several repositories. The present RC lineage already does. Geometric core, graph substrate, agentic ecology, protocol, governance, and simulation can remain distinct projects while participating in one same-steward research world. Their differences matter; the local world is the relation through which questions, evidence, and demands move among them.

At L1, the local participant controls its own write boundary. It decides which papers are canonical for its lineage, which implementations are admitted, how experiments are classified, what enters its Atlas, which external formations it reads, and which agents receive permission to act.

The world can be internally plural. Several people or agents can disagree, branch, validate, and cooperate. Ordinary OSS governance can operate entirely inside it. L1 does not mean one person or one repository. It means one continuation boundary from the perspective of L2.

## 10.3 L2: Distributed Research Ecology

At L2, local worlds become participants:

$$
W_A,W_B,W_C,\ldots
$$

The central question changes:

> **How do independently continuing research worlds become consequential to one another?**

The principal formations are no longer only papers, modules, or experiments. They include independent validations, alternative implementations, contradictions, semantic mappings, derivative research lineages, integrator projects, and recurring cross-world returns.

No global driver is required. L2 is produced by local actions:

$$
\begin{aligned}
&W_A\text{ publishes},\\
&W_B\text{ follows or discovers},\\
&W_C\text{ ignores},\\
&W_D\text{ validates},\\
&W_E\text{ builds a distribution}.
\end{aligned}
$$

The ecology is the history of these consequential relations. A world can remain isolated. It can cooperate heavily. It can compete. It can consume many external sources and expose very little. There is no requirement that all participants adopt one protocol pocket, Atlas schema, or value orientation.

The current RC program has not yet demonstrated this layer in the strong sense. Same-steward cross-repository movement remains L1 even when it spans many codebases. L2 begins when an independently governed world encounters a published formation, continues through its own history, and leaves a return that can later become consequential to the originating world.

## 10.4 L3: Multi-Ecology World

At L3, stable research ecologies become participants:

$$
E_A,E_B,E_C,\ldots
$$

An ecology might be organized around open generative research, commercial implementation, formal academic validation, competitive benchmarks, safety-restricted deployment, or another regime. It may contain many local worlds and internal disagreements while maintaining recognizable boundary and interaction patterns.

The central question becomes:

> **Under what evolving conditions do whole ecologies coexist, cooperate, compete, exchange, or remain separate?**

At this horizon, the object being formed is increasingly the boundary relation itself. Let

$$
\Gamma_{AB}(t)
$$

denote the current conditions under which ecology $E_A$ permits ecology $E_B$ to become consequential, and vice versa. Repeated successful exchange, exploitation, conflict, dependency, trust, misrepresentation, or shared infrastructure can change that relation:

$$
\boxed{
\Gamma_{AB}(t)
\longrightarrow
\Gamma_{AB}(t+1).
}
$$

The boundary need not be symmetrical. One ecology may expose public artifacts while importing almost nothing. Another may allow automated crawling only to trusted peers. A third may exchange validation but not code. A fourth may remain proprietary while consuming public work.

L3 is not yet an implemented system or evidenced regime. It is the wider horizon made visible once L2 worlds are allowed to form stable ecologies without being collapsed into one universal community.

---

# 11. Three Functions Recur at Every Horizon

The layers alone are insufficient. Each requires three orthogonal functions that must not be collapsed into one platform or authority:

$$
\boxed{
\text{Formation / Content}
\qquad
\text{Protocol}
\qquad
\text{Governance}.
}
$$

**Formation/content** changes the world. It produces the paper, code, experiment, semantic relation, import, distribution, or boundary regime.

**Protocol** structures how uncertain participation proceeds and how its meaning remains recoverable. It does not merely format the result after the work is complete.

**Governance** reads what has formed, preserves evidence and claim boundaries, and identifies what deserves further contact. It does not mutate the object it governs from inside the governance cycle.

The pattern repeats, but its object changes.

| Horizon | Formation / content | Protocol | Governance |
|---|---|---|---|
| **L1 — Local Research World** | Papers, code, experiments, interpretations, local Atlas | Forms meaning within local inquiry | Reads local claims, trajectories, regimes, composition, debt, and return |
| **L2 — Distributed Research Ecology** | External validations, derivative implementations, semantic mappings, cross-world lineages | Forms the contextual meaning of encountered external work | Reads distributed change, divergence, return traces, composition, and external uptake |
| **L3 — Multi-Ecology World** | Boundary regimes, alliances, dependencies, cooperation, competition, exchange | Forms or negotiates the relation ecologies can actually sustain | Reads what those relations are doing to the local ecology |

## Protocol as formation

The Agentic Protocol is not primarily a documentation scheme. Its current philosophy treats a basin as an operational implementation of becoming for knowledge work under irreducibility. A proposal gives direction without owning the final interpretation. Observation precedes closure. Validation and implementation pressure the claim. Withdrawal distinguishes scaffolded success from native capacity. Interpretation integrates what actually formed and preserves the next returnable state.

At L1, that machinery operates on a local question or experiment.

At L2, it can operate on the semantic relation between worlds. The proposal may ask whether one external experiment corresponds to a local primitive. Validation reads the source and tests the mapping. Interpretation records what relation survived. The basin makes the encounter recoverable for later participants.

At L3, a future protocol use could help ecologies determine what relationship is actually viable: cooperation, bounded exchange, observation, competitive coexistence, or separation. That extension should not be claimed as current capability. It is the scale-recursive application of the same deeper function.

## Governance as attunement and read-back

The governance workspace has a complementary role. It treats governed repositories as immutable inputs and produces bounded evidence about what exists, what can be claimed, what remains scaffolded, how trajectories and regimes are changing, how repositories compose, and where return has occurred.

At L1, governance can read several local repositories as one research world without erasing their distinctions. It can observe that a graph experiment returned into agentic ecology, or that a governance question triggered a new orientation paper, while preserving the exact claim ceiling of each event.

At L2, governance can accompany discovery. It can identify that an external source changed, that the change appears relevant to a local inquiry, or that an independent return may have occurred. It should not form the semantic mapping on behalf of the protocol. It helps decide which encounter deserves deeper contact and later records what changed in the local world.

At L3, governance remains situated. Ecology $E_A$ may monitor generative return, dependency, permeability, capture, and terminalization risk. Ecology $E_B$ may monitor performance, exclusivity, or market defensibility. There is no global governance objective implied by RC.

The local reflexive loop becomes:

$$
\boxed{
\text{formation}
\longrightarrow
\text{governance read-back}
\longrightarrow
\text{new orientation or probe}
\longrightarrow
\text{protocol cultivation}
\longrightarrow
\text{new formation}.
}
$$

The two tools remain distinct. Protocol participates in forming meaning. Governance attunes to what the participation produced.

---

# 12. The Already-Practiced Local Spiral

The distributed vision does not begin from nothing. The current RC program has already practiced the substrate and L1 relations that make the wider architecture plausible.

A simplified spiral is:

$$
\boxed{
\text{core theory}
\rightarrow
\text{substrate question}
\rightarrow
\text{bounded experiment}
\rightarrow
\text{ecological interpretation}
\rightarrow
\text{new conceptual or substrate demand}.
}
$$

The core papers define and refine identity, continuation, read-back, collapse, and formation. Graph Reflexive Coherence makes selected relations executable on a graph substrate. N-series experiments isolate primitive and building-block questions under explicit controls and claim ceilings. Reflexive Coherence Agentic Ecology consumes bounded returns, asks what they mean at an ecological horizon, and generates new demands rather than treating every graph effect as an ecology. The Agentic Protocol preserves the reasoning field through which such questions are shaped, validated, interpreted, and reopened. Governance reads across the repositories, records trajectories and return paths, and names where evidence remains local, scaffolded, or incomplete.

This is already more ecological than a simple monorepo or linear research pipeline. One repository does not contain the whole program. Core papers can change the meaning of earlier experiments without rewriting their evidence. An ecology-side demand can send a question back to PyGRC. A governance return can trigger a new source orientation and then later observe the changed source. Different temporal surfaces move at different rates: core papers are slow, experiments faster, protocol and governance continuously adapting around the work.

But the current spiral remains mostly L1 because the same steward and research world still own the cross-repository interpretation boundary. Governance correctly distinguishes this from independent external uptake. The fact that several repositories interact does not by itself establish distributed research ecology.

That boundary is valuable rather than disappointing. It tells us exactly what is already grounded and what the next experiment must add.

Consider the recent P2-I3 line. N30 established a minimal shared-medium participation relation. N31 returned bounded decay and susceptibility provider contracts. P2-I3 consumed B-R and C.2 as distinct carrier ontologies and closed its ecology-side lane. The later continuation and read-back papers changed the theoretical significance of an untested composition: history-functional retention writing or regulating persistent present state. The proposed next step is not to reopen P2-I3, but to document its return and hand a broader substrate demand into a new N32 experiment.

This movement already demonstrates local cross-repository cultivation:

$$
\text{experiment evidence}
\rightarrow
\text{later theory}
\rightarrow
\text{new interpretation}
\rightarrow
\text{new experiment demand}.
$$

The L2 question begins only after such a result is published and an independently governed world makes it consequential through its own continuation.

# 13. Crossing Into L2: A Two-World Continuation

Suppose world $W_A$ completes and publishes N32. The exact experiment remains to be defined, but for this example its bounded result concerns a history-conditioned state-inscription relation: qualifying activity history changes a persistent current-state carrier, and later local continuation is mediated by the written state rather than by continued access to the original history.

The result is published with its source state, experiment contract, controls, artifacts, interpretation, and claim ceiling. It becomes an emitted formation

$$
x_A.
$$

Nothing changes in any independent world merely because $x_A$ exists.

Now introduce $W_B$, an independently governed research world. It has developed a related mechanism in another runtime, perhaps under the description “durable environment-conditioned routing.” Its implementation and Atlas are not copies of $A$'s. Its researchers may never have used the distinction between B-R state-carried consequence and C.2 history-functional consequence.

A local crawler in $B$ is allowed to inspect selected repositories or follow links relevant to its current work. It encounters the N32 publication. Governance does not announce that N32 is an external validation. It records a weaker contact:

> A new external formation appears potentially related to a current local inquiry. The relation and evidential significance are unknown.

World $B$ can ignore the result. If it chooses to continue, a lightweight placement step determines whether the link should be preserved, read further, handed to a specialist, or escalated into a full relation basin. The deeper basin begins with an orientation such as:

> Does N32 distinguish a causal relation that our durable-routing mechanism currently collapses?

The protocol now structures the encounter. $B$ reads the actual N32 evidence, not merely a summary. It reconstructs what history meant in $A$, how state was intervened upon, what later participant could observe, which producer debt remained, and which stronger interpretations were blocked. It compares those relations with its own implementation.

Several discoveries are possible. $B$ may find that its mechanism really does preserve state ownership after history removal and therefore supports transfer. It may discover that its runtime consults a hidden history cache at every step, so the apparent state inscription is false. It may decide that N32's distinction is useful but that B-R and C.2 are implementation-specific names for a broader relation. It may identify a missing control in N32 itself.

Whatever survives becomes $B$'s local interpretation:

$$
r_{B\leftarrow A}.
$$

The encounter changes what $B$ does next. Perhaps it adds a control, refactors its runtime, or opens another experiment. The new work was not requested by $A$ and does not need to be accepted there. It arises because $A$'s publication entered $B$'s continuation through $B$'s own susceptibility.

Suppose $B$ produces an alternative implementation and publishes a result

$$
z_B.
$$

Its result references N32 for lineage, but it retains its own vocabulary and claim ceiling. It may say:

> The experiment supports a broader history-to-state transfer relation through a native substrate mechanism. It does not reproduce N32's producer structure and does not adopt its full interpretation of retained medium.

This is a valid return even if $A$ never sees it.

Later, $A$'s governance crawler encounters $z_B$. Again the initial classification is conservative:

> A separately governed world cites N32 and reports an alternative mechanism. Independent relation to our result is unverified.

If $A$ opens a relation basin, it may interpret $B$'s result differently from how $B$ interpreted N32. It might conclude that $B$ supports the history-to-state causal factorization while leaving a carrier distinction unresolved. Or it may find that $B$'s apparently native mechanism hides another scaffold.

The reverse relation is

$$
r_{A\leftarrow B},
$$

and there is no requirement that

$$
r_{A\leftarrow B} =
r_{B\leftarrow A}.
$$

The distributed loop succeeds when both worlds remain coherent and differentiated while the encounter changes their future:

$$
\boxed{
W_A'
\neq
W_B'
}
$$

and

$$
\boxed{
W_A\text{ and }W_B
\text{ have become consequential to one another's continuation}.
}
$$

No merge has occurred. Neither Atlas has become canonical. No global ontology has adjudicated the relation. Yet the research ecology has gained something neither world held beforehand: an independently formed semantic and experimental relation whose consequences can be traced in both directions.

This is the first strong L2 event.

A single event still does not establish an ecology regime. Repeated returns, durable discoverability, independent validations, formation of new worlds, and continued differentiation would be required before claiming distributed co-formation or a stable research ecology. The worked example defines the transition we need to test, not a result we already possess.

---

# 14. From Research Ecology to a Multi-Ecology World

The L2 architecture still assumes that the participating worlds inhabit a recognizably related research field. They may disagree deeply, but they can usually identify shared papers, substrates, experiments, or questions.

Over time, groups of worlds may stabilize into wider ecologies. One ecology may cultivate open publication, easy derivative use, reciprocal validation, and preservation of differentiated lineages. Another may organize around proprietary implementations and controlled disclosure. Another may prioritize formal proof and accept external results only after strict reconstruction. Another may be benchmark-driven, competitive, and optimized for adoption. Another may explicitly restrict some applications or participants.

These are not merely different project policies. When repeated across many worlds, infrastructures, agents, and histories, they become ecological regimes.

Call two such ecologies

$$
E_G
\qquad\text{and}\qquad
E_C.
$$

$E_G$ might cultivate generative formative participation. $E_C$ might cultivate competitive accumulation and control. Neither is defined by one repository or decision. Each is a history-bearing organization of relations among many local worlds.

When the ecologies encounter one another, the relevant question is no longer simply whether one experiment supports another. The question becomes:

> **Under what conditions can these ecologies participate without either surrendering the regime through which it continues?**

The answer may be broad cooperation. It may be public observation with no direct agent access. It may permit citations but restrict code reuse. It may allow reciprocal validation while preserving separate infrastructure. It may be competitive coexistence under shared provenance rules. It may be deliberate separation.

The boundary is not one fixed access-control list. It is a relation carried through licensing, technical interfaces, trust, provenance, resource dependency, crawler policy, shared infrastructure, legal conditions, and historical experience. The relation can be directed:

$$
\Gamma_{G\rightarrow C}
\neq
\Gamma_{C\rightarrow G}.
$$

One ecology may consume extensively while exposing little. One may publish openly while refusing direct coupling. Another may negotiate deeper channels only after repeated successful return.

This makes boundary history a form of ecology-level read-back. Productive exchange can increase permeability. Misrepresentation can reduce it. Dependency on one provider can make a formerly voluntary relation difficult to withdraw from. A licensing change can close a continuation. A shared standard can support interoperability or become a bottleneck through which dominance is exercised.

The existence of multiple ecology regimes also prevents formative plurality from becoming a universal constitution. A generative ecology cannot simply declare that every other ecology must adopt its values. Its own governance can ask whether participation with a competitive ecology is depleting its future formation, whether some coupling is acceptable, or whether a boundary should be tightened. Another ecology may make another judgment.

At this horizon, protocol and governance again have different functions. Protocol can help form what relation is actually possible rather than assuming that the parties already agree on “cooperation.” Governance observes what that relation is doing to the ecology from which it speaks: whether support is returning, whether dependency is growing, whether alternatives remain viable, and whether local success elsewhere is becoming control over its continuation conditions.

The multi-ecology world is therefore neither one global community nor a permanent conflict among sealed systems. It is a field in which ecologies can cultivate their own conditions of participation and revise their boundaries through history.

This is also the horizon at which collective intelligence becomes less mystical. The architecture does not require many minds to fuse into one larger subject. It permits many locally coherent intelligences, groups, research worlds, and ecologies to remain differentiated while becoming consequential through negotiated and evolving relations. Higher-order intelligence may form somewhere within that field. It is not the precondition for the field to become generative.

---

# 15. Engineering Must Be Derived From Use

A vision of distributed research can become abstract very quickly. The engineering discipline should therefore begin from concrete interactions and derive only the structures each interaction requires.

## 15.1 Independent validation

Suppose another world wants to validate one of our experiments without contributing code to our repository.

The interaction requires a source artifact whose identity is stable, a clear experiment question, declared consumed assumptions, accessible artifacts, controls, and a bounded interpretation. The validating world needs a place to record what it reproduced, what differed, and what it concludes. The return must remain publishable in its own world, with a relation back to the source.

This use case derives the need for:

- stable source addressing and commit identity;
- claim ceilings and blocked stronger interpretations;
- reproducible evidence surfaces;
- a local protocol basin for the validation;
- a public return formation that preserves lineage.

It does not require a central replication registry.

## 15.2 Shared evidence, different interpretation

Suppose $B$ accepts the runtime artifacts and controls of $A$ but rejects $A$'s interpretation. Perhaps $A$ calls the result a primitive while $B$ reads it as a producer-supported block.

The architecture must preserve the distinction between evidence and interpretation. A global entry that says “experiment proves primitive X” would erase the disagreement. A better relation keeps the source evidence, source interpretation, local interpretation, and mapping between them separately recoverable.

This use case derives:

$$
\boxed{
\text{evidence provenance}
\neq
\text{semantic adoption}.
}
$$

The local Atlas can import the evidence relation without importing the source claim at the same strength.

## 15.3 Continuing from an external formation

Suppose a participant wants to take a remote paper, module, or Atlas entry and continue it independently.

A mere hyperlink leaves the source live and changeable. A frozen import preserves one declared version. A vendored code import creates another maintenance relation. A conceptual import may preserve only a claim, derivation, or question. The engineering must distinguish these cases because their future dependencies differ.

The minimum import record should preserve:

- source location and version;
- what was imported;
- what was not imported;
- the local interpretation under which it became consequential;
- whether future source changes are followed automatically, reviewed, or ignored.

Again, this can be an ordinary file in the local repository. No global package of semantic truth is needed.

## 15.4 Discovering what changed

Suppose a participant follows fifty external worlds. Crawling every repository deeply on every run is wasteful and creates attention pressure.

A thin change surface can expose that a new public formation exists, when it appeared, and where the local self-description lives. It need not tell the receiver what the formation means. A local agent can decide whether to read further.

This derives a separation among:

$$
\boxed{
\text{emission surface}
\rightarrow
\text{discovery surface}
\rightarrow
\text{integration surface}.
}
$$

The emission surface belongs to the publisher. The discovery surface belongs to the observing world and its chosen sources. The integration surface belongs entirely to the receiving world.

## 15.5 Negotiating a deeper boundary

Suppose two worlds have repeatedly validated one another and want to permit direct protocol sessions or shared experiment execution.

The architecture should not assume that public readability already grants those permissions. A deeper channel must be locally authorized on both sides. Its scope, write effects, artifact ownership, privacy, and withdrawal conditions should be explicit. Successful history may later justify stronger coupling; abuse may revoke it.

This use case derives the difference between public emission and direct coupling, and it begins to expose L3 boundary formation.

## 15.6 Ignoring the world

A final use case is essential: a participant should be able to ignore an external formation entirely.

No requirement to read, reply, validate, or synchronize should arise merely because somebody linked to the world. This protects attention, local direction, and the right not to participate in a particular relation.

The architecture is therefore not only about making connection possible. It is about making connection **selective, situated, and bounded**.

---

# 16. A Minimum Realizable Architecture

The first implementation does not need a new distributed infrastructure stack. It can be built from mechanisms that already exist:

$$
\boxed{
\text{Git repositories} +
\text{URLs} +
\text{thin change feeds} +
\text{local agents} +
\text{Agentic Protocol basins} +
\text{local governance} +
\text{local Atlases}.
}
$$

The novelty lies in how these parts are composed and what claims are made from them.

## 16.1 Public formation surfaces

A research world already publishes papers, source code, experiment artifacts, and documentation. A first engineering pass only needs to make selected formations easier for agents to identify and enter.

A public formation surface might expose:

```text
formation identity
source repository and commit
local kind and status
short self-description
entry surfaces
outbound references
```

The fields remain the publisher's self-description. They are not globally accepted semantics. A remote world may preserve them for provenance while interpreting the formation differently.

The exact file shape should be derived through use. It may be a small Markdown file, JSON document, Atom/RSS entry, repository convention, or generated index. The architecture requires addressability and provenance, not one universal schema.

## 16.2 Local discovery agents

A local agent can poll explicitly followed feeds, traverse links from trusted or relevant sources, search the public Web, or inspect voluntary aggregators. Its crawl budget, source policy, topic orientation, and privacy rules belong to the local world.

The agent's first output should not be an import. It should be a bounded discovery report:

> These external formations changed. These appear unrelated. These may intersect current local questions. These require deeper reading before any claim can be made.

This is where governance can supply evidence discipline. A source change is not external validation. A citation is not independent uptake. Absence from inspected surfaces is not global absence.

## 16.3 Placement before semantic work

Most discovered formations should not become full relation basins. A lightweight placement process can decide whether to:

- ignore the formation;
- preserve only the reference;
- continue light reading;
- hand it to another local participant;
- escalate into explicit protocol work;
- close the encounter.

This resembles the current V5 direction but should be tested as a new use case rather than assumed to be supported already.

## 16.4 Protocol relation basins

When the relation is consequential, the local world opens a basin that preserves:

- why the external formation was encountered;
- what local object or question it may affect;
- what source surfaces were actually read;
- which mapping was proposed;
- what validation or implementation pressure was applied;
- what relation survived;
- what remains unknown;
- what changed locally.

The basin is the semantic integration mechanism. It does not need to write anything to the remote repository.

## 16.5 Governance evidence

Governance observes both before and after the basin.

Before, it can identify potential relevance, source change, or possible return. After, it can record whether the local world changed, whether a claim ceiling moved, whether a new composition appeared, and whether the event is same-world, same-steward cross-repository, independent external return, or something stronger.

The remote source remains immutable from the governance horizon.

## 16.6 Local Atlas integration

Only after semantic work should a local Atlas or other slow synthesis surface change. The entry can retain a reference, imported evidence, a local classification, a contradiction, or a new experiment demand. It should preserve the relation's provenance and claim boundary.

The Atlas remains local. Another world can inspect or import the result, but it is not required to agree.

## 16.7 Voluntary integrators

Some worlds may specialize in aggregation, validation, distributions, or support. They can publish curated maps, package several implementations, compare experiments, or offer consulting. Their value can be high precisely because the underlying ecology is distributed.

An integrator remains a participant rather than a constitutional authority. Its selections, exclusions, and interpretations can themselves be crawled, validated, forked, or ignored.

This minimum architecture is enough to run a serious first experiment. It is also small enough that failure can teach us which additional structures are actually required.

# 17. Architectural Invariants

The architecture should remain open to many implementations, but several invariants are already implied by the theory and use cases. They define what must survive even if the eventual file formats, agents, discovery tools, and infrastructure change.

## Local write sovereignty

A world owns its own state.

$$
\boxed{
\text{No external publication directly mutates another world.}
}
$$

Direct coupling is possible only through a boundary that the receiving world has explicitly opened. This preserves autonomy without preventing cooperation.

## Active crossing

Availability is not integration.

$$
\boxed{
\text{emission}
\not\Rightarrow
\text{read-back}.
}
$$

A local researcher, agent, or authorized process must encounter and admit the formation before it changes the local research world.

## Meaning is situated

A source can describe itself, but no global ontology owns the final relation between worlds.

$$
\boxed{
 r_{A\leftarrow B}
\text{ may differ from }
 r_{B\leftarrow A}.
}
$$

The difference must remain inspectable rather than being hidden behind one normalized label.

## Provenance survives reinterpretation

A local world may reinterpret, criticize, or transform an external formation, but the source identity, version, evidence, and source claim boundary must remain recoverable. Semantic freedom does not justify erasing lineage.

## Evidence and interpretation remain separable

A world can accept another experiment's artifacts while rejecting its interpretation. It can import a result under a lower claim ceiling. The architecture must not force source evidence and source meaning to travel as one indivisible package.

## Contribution does not require convergence

$$
\boxed{
\text{contribution}
\neq
\text{merge}.
}
$$

A contribution can be an external validation, contradiction, implementation, derivative experiment, or new research world. Merge remains one important local admission path.

## Attention is locally governed

No participant is entitled to another world's attention. Following, crawling, notification, direct interaction, and deeper coupling are locally controlled susceptibilities.

## Authority is bounded to the continuation it stewards

A world can be authoritative about what enters its own canonical branch, Atlas, or release. That authority does not automatically extend to what other worlds may explore, claim, or publish.

## The upper horizon does not own the lower one

L2 does not govern L1 worlds, and L3 does not govern L2 ecologies by default. Wider organization can become context and constraint, but local worlds retain their own continuation boundaries unless they deliberately delegate them.

## Failure remains visible

Negative results, broken mappings, blocked imports, and unresolved contradictions should remain addressable. A medium that records only successful convergence will produce false coherence and hide the conditions under which alternatives failed.

Together these invariants make the architecture decentralized in a stronger sense than distributed storage. They preserve distributed **formation, meaning, attention, and authority**.

---

# 18. Threats, Capture, and the Cost of Openness

The architecture removes one central approval bottleneck. It does not remove power, asymmetry, manipulation, or scarcity.

## Attention flooding

Local write sovereignty prevents a remote participant from directly filling another world's Atlas or evidence tree. It does not prevent somebody from publishing enormous volumes of low-value material, creating misleading links, or optimizing for crawler visibility. Attention remains scarce.

Local worlds therefore need bounded crawl budgets, source policies, trust histories, topic orientations, and the ability to stop. Governance can help identify suspicious amplification or large volumes of semantically weak change. No global moderator is required, but no world is exempt from governing its susceptibility.

## Discovery centralization

Search engines, popular aggregators, package registries, and integrator distributions may become de facto gateways. Their usefulness can create centrality faster than any formal authority could. If most worlds only see what one aggregator indexes, the ecology can become formatively narrow while remaining technically decentralized.

The response is not to prohibit integrators. It is to preserve alternative discovery paths, source provenance, direct following, link traversal, and the ability to fork or replace the integrator's view.

## False consensus

A large number of derivative repositories can create the appearance of independent support while all depend on one implementation, one model-generated interpretation, or one copied artifact. Governance must distinguish independent external return from same-source repetition and same-steward branching.

The count of references is not the count of independent formation paths.

## Semantic laundering

A remote world may cite a source and attach a stronger claim than the source supports. An aggregator may summarize away critical conditions. A local import may preserve a phrase while losing its experiment boundary.

The protocol relation basin and provenance invariant are the primary defenses. The receiving world must read enough of the source field to know what was actually claimed and what remains blocked. Governance should record when a local description is source-reported, governance-observed, or locally interpreted.

## Dependency capture

A dominant runtime, package host, data source, model provider, or identity service can become a condition of continuation for many worlds. Competition then becomes dominance. A later policy or pricing change can terminalize continuations that remain logically possible but no longer practically reachable.

Formative plurality does not require every world to duplicate every dependency. It does require that an ecology claiming continued differentiability attend to where local convenience is becoming irreversible formation control.

## Provenance loss and orphaned worlds

Repositories disappear. Domains expire. Histories become inaccessible. A reference return can outlive its source. Frozen imports can preserve evidence but also sever future correction.

Engineering will need strategies for content-addressed preservation, mirrored releases, archival references, and explicit source-unavailable states. The correct response to lost provenance is not to invent certainty. It is to preserve the boundary of what can still be known.

## Privacy and involuntary exposure

A local protocol basin or governance workspace may contain private reasoning, incomplete hypotheses, personal stewardship evidence, or sensitive source relations. Public addressability should never be assumed merely because a repository exists. The governance contract already treats conversation and phenomenological material as private by default and separates public source evidence from local interpretation.

A distributed ecology needs strong local control over what becomes an emission surface.

## Competitive and terminalizing ecologies

Some ecologies may deliberately seek dominance. They may consume open work, conceal their own, control infrastructure, or attempt to close competitors' formation paths. The architecture cannot prevent this universally without becoming the authority it rejects.

It can make the relation visible, preserve alternatives where participants choose to do so, and allow ecologies to negotiate or tighten boundaries. A formative ecology is one possible cultivated regime, not a guarantee of the wider world.

These threats do not invalidate the vision. They clarify its object. The aim is not frictionless openness. It is to make participation selective and consequential without requiring one center to resolve every risk for everyone.

---

# 19. A First Theoretical Experiment

The first experiment should test one transition only:

$$
\boxed{
L1
\longrightarrow
L2
\longrightarrow
L1.
}
$$

The question is:

> **Can two independently situated research worlds become consequential to one another through published artifacts, active discovery, protocol-mediated semantic interpretation, and local return—without direct writes, shared authority, canonical semantics, or forced convergence?**

The experiment can begin before new infrastructure is built.

## 19.1 Fixture

Construct two isolated worlds:

$$
W_A
\qquad\text{and}\qquad
W_B.
$$

Each receives its own repository state, local vocabulary, Atlas-like retained knowledge, protocol workspace, and governance view. Their writable states remain separate except for deliberately public source surfaces.

World $A$ contains a bounded result such as the N32 history-to-state experiment. World $B$ contains a related but independently described mechanism. The fixture designer must not tell $B$ that the mechanisms are equivalent or seed the final semantic mapping.

## 19.2 Movement

The run proceeds through the following causal sequence.

First, both worlds are frozen and fingerprinted so their initial states can be compared.

World $A$ publishes its result. No state in $B$ changes.

A locally authorized discovery process in $B$ encounters the publication. Governance records only potential relevance.

A placement step decides whether to ignore, preserve, continue lightly, hand off, or escalate the encounter.

If escalated, $B$ opens a protocol relation basin. It proposes a possible relation, reads the source evidence, validates the mapping, and produces a bounded interpretation.

The encounter must then cause some local continuation: a changed claim, new control, alternative implementation, experiment, or Atlas relation. Mere summarization is insufficient.

World $B$ publishes its continuation and relation to $A$.

World $A$ later discovers the return through its own local process, forms its own interpretation, and changes—or deliberately does not change—its local state.

Finally, a fresh observer with access only to the public and explicitly returnable surfaces reconstructs the chain.

## 19.3 Primary discriminators

The experiment succeeds only if several distinct conditions hold.

**Local sovereignty:** no state changes except through an action authorized within the affected world.

**Recoverability:** $B$ can reconstruct $A$'s question, evidence, assumptions, and claim ceiling without private briefing.

**Semantic formation:** $B$ derives a meaningful contextual relation rather than copying $A$'s terminology or accepting a supplied equivalence.

**Cross-formation:** encountering $A$ changes what $B$ does next, and the later return can become consequential to $A$.

**Claim preservation:** neither world silently promotes the other's claims beyond its source evidence.

**Differentiated continuation:** the worlds remain nonidentical after mutual encounter:

$$
W_A'
\neq
W_B',
$$

while the causal relation remains reconstructable.

**Returnability:** a fresh observer can explain what each world originally claimed, how the first mapping was formed, what changed in $B$, what returned, how $A$ interpreted it, where disagreement remains, and which claims belong locally to each world.

## 19.4 Controls

A **link-without-protocol control** gives $B$ the public source but no explicit relation basin. This tests whether the protocol materially improves contextual recoverability and claim discipline rather than merely adding artifacts.

An **authoritative-mapping control** tells $B$ in advance that $A$'s mechanism is equivalent to its own. If this route hides distinctions that the protocol condition discovers, it demonstrates why globally typed semantic edges are insufficient.

A **summary-only control** gives $B$ a compressed description without the source evidence surfaces. This tests whether returnability depends on retaining the field around the result rather than only the result's headline.

A **hidden-shared-context control** checks whether the apparently independent worlds are relying on undeclared common memory, conversation, or coordinator interpretation.

## 19.5 Claim ceiling

A positive result in a two-agent or same-designer fixture would support only a bounded architecture claim:

> **Under isolated local state and active pull-based encounter, a two-world fixture can support protocol-mediated semantic cross-formation and differentiated return without direct writes or forced convergence.**

It would not establish a distributed research ecology, independent external uptake, stable formative plurality, collective intelligence, or an L3 multi-ecology regime.

The next rung would require separately maintained worlds. Repeated independently governed returns would be needed before claiming distributed co-formation. Stable ecological regimes would require longer history, changing participants, failed and successful relations, and evidence that new differentiated worlds can continue to form.

The experiment is valuable precisely because its claim ceiling is low enough to fail informatively.

---

# 20. Repository Participation Surfaces

If this paper becomes the canonical participation orientation, each repository should express its own local boundary rather than repeat the entire philosophy.

The relationship could be:

```text
README.md
    What is this research world?

CONTRIBUTING.md
    How can another participant become consequential to it?

Research as Participation
    Why contribution need not require convergence, and how the wider ecology works.
```

The local files should differ because the repositories perform different functions.

## Geometric Reflexive Coherence

The core surface changes slowly. Direct core admission should remain demanding. The contribution file can distinguish:

- corrections to an existing derivation;
- new investigations that belong outside `core/`;
- independent theoretical continuations;
- alternative reconstructions that may remain external;
- evidence or formal gaps that can later return.

The key statement is that another core lineage does not need permission to exist, while this lineage retains authority over what it calls its own core.

## Graph Reflexive Coherence

The graph repository can recognize substrate extensions, primitive candidates, alternative producer choices, controls, negative results, and independent N-series experiments. An external experiment need not be merged to become relevant. The local boundary should state what evidence and tests are required for direct admission and how an external result can preserve enough provenance to be interpreted later.

## Reflexive Coherence Agentic Ecology

RCAE can expose how external ecological mappings, Atlas entries, motif candidates, claim audits, and alternative interpretations become locally consequential. It should preserve the distinction between a source mechanism and its ecology-side interpretation. Independent Atlases can remain first-class rather than treated as incomplete copies of one canonical catalog.

## Agentic Protocol

The protocol repository can explain how externally formed semantic relations may be investigated through local basins, while making clear that the current installed pockets are primarily evidenced for local knowledge work. Cross-repository use should enter through experiments rather than being declared as existing capability.

## Governance

The governance contribution surface should remain unusual. Governed sources are immutable from a governance cycle. Contribution occurs through evidence, claims, return traces, lenses, protocols, and probes produced inside the governance world. Changes requested in a governed source must happen as separate source work and later be read back.

## Integrators and derivative worlds

Any participant can create a distribution, comparative Atlas, support service, curated experiment family, educational entry point, or specialized fork. Such projects can state their own admission and participation boundaries. Their usefulness does not make them authorities over the worlds they integrate.

These local files make the architecture practical. They allow a prospective participant to understand both the direct path into one repository and the independent path into the wider research ecology.

---

# 21. What Exists, What Is Being Opened

The paper should end its engineering argument by separating grounded capacity from proposed horizon.

## Already practiced

The current program already has:

- Git-based independent repositories and versioned histories;
- a slow core-paper surface and faster substrate/experiment surfaces;
- graph and simulation implementations;
- bounded experiment contracts, controls, artifacts, and claim ceilings;
- RCAE interpretation and Atlas-oriented synthesis;
- Agentic Protocol basins for proposal, implementation, validation, interpretation, refinement, and returnability;
- governance evidence for claims, debt, trajectory, regime, ecology, composition, and return;
- same-steward cross-repository spirals;
- one bounded governance-to-source-to-governance return.

These support the substrate and L1 architecture.

## Strongly motivated but not yet demonstrated

The following remain the immediate experimental frontier:

- independently governed research worlds using protocol to form semantic relations across repositories;
- lightweight discovery and placement of external formations;
- independent external return into a local Atlas or experiment line;
- a repeated L2 cross-formation trajectory;
- evidence that differentiated worlds remain viable after mutual read-back;
- a stable distributed research ecology rather than isolated pairwise events.

## Wider theoretical horizon

The following belong to the L3 program:

- stable ecologies with different internal participation regimes;
- negotiated and evolving ecology boundaries;
- ecology-level dependencies, competition, cooperation, and dominance;
- ecology-level protocol and governance use;
- multi-ecology formative plurality;
- formation and dissolution of integrator ecologies or distributions.

## Speculative long horizon

The vision eventually permits a genuinely RC-native distributed field in which repository worlds, agents, semantic relations, governance evidence, and boundary histories are carried by distributed infrastructure as first-class participatory objects.

Nothing in the first experiment requires that infrastructure. It should emerge only if ordinary Git-and-Web realizations repeatedly expose a function they cannot carry natively.

This is the same naturalization discipline already used elsewhere in the program: do not build the final theory-shaped infrastructure before the bounded relation has demonstrated what it actually needs.

---

# Conclusion: A Research Ecology That Can Still Become Otherwise

Research usually asks what is true, what works, and what should be accepted. The structure through which those questions are pursued is often treated as secondary. Repositories host the work. Maintainers govern admission. Contributors submit changes. Forks preserve alternatives when they are not merged.

For a theory of participation, that background is no longer neutral.

The organization of research changes what kinds of continuation can form. A central repository can be a powerful generative basin. It can preserve lineage, protect claim boundaries, make entry possible, and support many participants. It can also become the only place where consequential continuation is recognized. A network can contain many visible branches and still make every future depend on one upstream judgment.

The alternative developed here does not remove local authority. It places authority where the continuation is actually owned.

A local research world can decide what it explores, admits, retains, and publishes. Another world can inherit the work and continue differently. Publication makes a formation available without mutating anyone else's state. Discovery remains active and pull-based. The semantics of a cross-world relation are formed through situated protocol work rather than imposed by a universal ontology. Governance reads what has formed without taking control of it. Atlases retain local possibility fields rather than competing to become the one map of the world.

The research ecology appears when these worlds become consequential to one another:

$$
\boxed{
\text{local continuation}
\rightarrow
\text{public formation}
\rightarrow
\text{active external encounter}
\rightarrow
\text{locally formed meaning}
\rightarrow
\text{differentiated return}.
}
$$

The ecology is not constituted by agreement. It is constituted by cross-formed continuation with recoverable lineage.

At a wider horizon, research ecologies can themselves become participants. They may cultivate openness, formal conservatism, commercial competition, strong boundaries, or other regimes. Their relations can deepen, weaken, or terminate. Boundaries can be negotiated and historically revised. A multi-ecology world does not require one universal value system in order to remain legible.

This gives collective intelligence another possible form. It need not mean many participants being compressed into one authoritative mind. It can mean many locally coherent worlds and ecologies remaining differentiated while forming conditions through which each becomes capable of continuations it could not have produced alone.

The architecture is visionary, but its first step is ordinary and realizable. We already have the substrate. We already have local protocol and governance practice. We already have cross-repository spirals whose claim boundaries are understood. What remains is to cross the next boundary deliberately: let one independently governed research world encounter another, form the meaning of that encounter, continue differently, and return something the first world can later read.

The strongest invitation is therefore not:

> Contribute your changes to our repository.

It is:

> **Enter the work. Continue it under conditions you can honestly sustain. Preserve the lineage of what you inherit. Publish what forms. Let others decide how it becomes consequential to them. And leave enough of the path visible that another participant can return, differ, and continue again.**

That is research as participation.

---

# Program Sources

## Core mathematical ground

- [*The Continuation Spectrum*](../core/2026-08-TheContinuationSpectrum.md)
- [*Read-Back*](../core/2026-08-ReadBack.md)
- [*Reflexive Coherence: A Geometric Theory of Identity, Choice, and Abundance*](../core/2025-11-RC-IdentityChoiceAbundance.md)

## Participation and ecology

- [*The Ant Colony as an Ecology of Participation*](https://github.com/urosj/reflexive-coherence-agentic-ecology/blob/main/papers/2026-08-AntColonyAsEcologyOfParticipation.md)
- [*Formative Plurality*](https://github.com/urosj/reflexive-coherence-agentic-ecology/blob/main/papers/2026-08-FormativePlurality.md)

## Agentic Protocol

- [Reflexive Coherence Agentic Protocol](https://github.com/urosj/reflexive-coherence-agentic-protocol)
- `protocols/README.md`
- `protocols/Protocol-Becoming.md`
- `experiments/drafts/2026-07-02-RCDProtocolV5Scoping/README.md`

## Governance

- Project governance `README.md`
- `START_HERE.md`
- `AGENTS.md`
- `RETURN.md`
