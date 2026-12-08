# Quick Start · Can a Path Remember?

Imagine a world made of one thing that can gather in one place or spread
out. In Reflexive Coherence, we call it *coherence*. The places where
coherence is present make up its world. As it moves, it can change how
easily it will pass that way again.

Try that idea with four places joined by three paths. The paths stay
connected as drawn. Nothing enters or leaves. Watch what happens on the
path from the middle to the right.

```text
left ─── middle ──→ right
           │
         bottom
```

**Suppose you pause this world after one step.** You write down how much
coherence is at each place. If you rebuilt it from that note, would it
carry on as before?

In the first recorded step, some coherence moves from the middle to the
right. That flow also helps change the path it took. Each path has a number
for how easily it lets coherence through. Here it falls from 2 to about
1.9986, so the path is a little harder to cross. On the second step, the
model uses that new value to work out how much gets through.

So you need to save how easily each path lets coherence through, as well as
how much coherence is at each place. The changed path carries a memory of
the crossing.

**Why call this *reflexive*?** The path shapes the flow, and the flow changes
the very path that shaped it. The next time coherence passes through, it
encounters the effect of its own earlier movement. That crossing can change
the path again.

What happens when a path made by one traveler becomes a choice for the
next? [Follow the path story](orientation/2026-07-WhatCanBecome.md#2-finding-a-path-and-making-a-path).
For a guided route through the papers, see the [First Pass Guide](FIRST_PASS_GUIDE.md).

## Check the two steps against the recorded run

The paper calls a path an *edge*, its ease of passage *conductance*, and
the rate at which coherence crosses it *current*. In this run the model
compares the stored conductance with a value it calculates for the present
step. The extra current from that comparison is called *Read-Back*.

| Step | Conductance at start | Baseline current | Read-Back contribution | Total current to the right |
| --- | ---: | ---: | ---: | ---: |
| 1 | 2.00000 | 13,931 | +49 | 13,980 |
| 2 | 1.99857 | 13,915 | +49 | 13,964 |

Currents are shown in millionths of a model unit, rounded to the nearest
whole number. Using the amounts and conductances saved after step 1
reproduces the current recorded in step 2.

In the GRC-v4 report, open the operator-split (OS) run for Candidate A.
The middle-to-right path is `e001`, the second entry in each list of edge
values. [Recorded steps](https://github.com/urosj/graph-reflexive-coherence/blob/89055aec9357b3263c60047f0bf2fa54c7255039/examples/grcv4/results/candidate_a_five.md#os) · [Full-precision data](https://github.com/urosj/graph-reflexive-coherence/blob/89055aec9357b3263c60047f0bf2fa54c7255039/examples/grcv4/results/candidate_a_five.json)

For the equations, see [how the stored conductance affects the current](substrates/2026-11-GRC-V4/08-10-constitutive-families.md#85-directional-contrast) and [how the current changes the conductance](substrates/2026-11-GRC-V4/08-10-constitutive-families.md#810-formation-retention-and-release-in-a).
