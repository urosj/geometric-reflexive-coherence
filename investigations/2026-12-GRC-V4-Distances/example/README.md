# Worked example · Three distances on one graph

From site `r`, which is closer, `n1` or `n3`? The geometry favors `n1`. The current carried over one beat favors `n3`. Move a little resource to `r` and a third question becomes possible. At which target can you detect the change? The example uses a fifteen-site graph and the Candidate C profile with a persistent carrier. Activity during this beat writes the geometry for the next one. [Distance paper](../2026-12-GRC-V4-Distances.md) · [Graph and starting state](../../../substrates/2026-11-GRC-V4/appendix-h-spark-certificates.md#h7-exact-source-expansion-and-state-transfer)

## Reproduce the comparison

From this directory, run the following command using Python 3 and its standard library.

```sh
python3 -B compare_three_distances.py
```

The program prints the comparison directly to the terminal. It constructs the graph, computes its full-Hodge and occupied-path distances, evolves the unperturbed state for one beat, and repeats that beat for each charge-preserving intervention. The source gains $1/1024$ and site `p` supplies the same amount. A response is detected when the absolute change at a target, divided by $1/1024$, reaches $1/64$. The beat lasts 32 time units. The [comparison protocol](three-distance-protocol.json) gives the initial measurement choices.

| Target from `r` | Full-Hodge distance | Occupied-path distance | Inverse-throughput distance | Normalized response | Sampled result |
|---|---:|---:|---:|---:|---|
| `n1` | 1.333333 | 1.881917 | 4733.128 | 0.0249539 | Detected at 32 |
| `n2` | 1.763834 | 3.763834 | 4490.532 | 0.0000372181 | Censored at 32 |
| `n3` | 1.763834 | 3.763834 | 2641.746 | 0.0000372181 | Censored at 32 |

These are rounded display values. The checks use exact rational arithmetic and integer bounds for square roots. The output also gives the reverse-direction experiment for `r` and `n2`. Only `n2 → r` crosses the threshold with reservoir `p`. On the uniform-resource control the graph and its geometry stay fixed, ordinary current vanishes, and all 182 eligible responses are nonzero and below threshold.

## Read the calculation alongside the papers

Start with the row for `r` and `n1`. Its first two distances use the incoming geometry. The throughput cost uses the current during the beat. The last two columns compare what happens at `n1` in two runs.

1. **Find the sites.** The script starts from the **reset** resource column in the V4 appendix. The expansion divides the resource of one site among three satellites and leaves the new central site empty. The `published` function assigns each end of a bond to a numbered port. [Graph in code](pressure_test.py#L128) · [Graph and transfer rule, §H.7](../../../substrates/2026-11-GRC-V4/appendix-h-spark-certificates.md#h7-exact-source-expansion-and-state-transfer) · [Initial resources, §H.13.1](../../../substrates/2026-11-GRC-V4/appendix-h-spark-certificates.md#h131-first-eight-realizations)
2. **Read the two geometric columns.** The function `resistance` returns the **square** of the Hodge distance. The comparison uses `sqrt_bounds` to enclose its square root, then `shortest_paths` to add these lengths along occupied bonds. The direct and path distances agree across one bond and can differ for more distant sites. [Squared distance in code](verify_exact_examples.py#L100) · [Path calculation](compare_three_distances.py#L46) · [Distance paper, §2](../2026-12-GRC-V4-Distances.md#2-geometric-distance-from-the-structural-hodge)
3. **Follow the current into the throughput column.** In `first_beat`, the total current updates the resource at each site. The same current supplies the functional edge costs. A bond that carries twice as much resource during the window contributes half the cost to a path. V4 specifies the current. The distance paper specifies how to measure it. [One beat in code](compare_three_distances.py#L87) · [V4 read, §H.4.1](../../../substrates/2026-11-GRC-V4/appendix-h-spark-certificates.md#h41-candidate-c-read-at-fixed-h) · [Functional distance, §3](../2026-12-GRC-V4-Distances.md#3-functional-distance-from-observed-current)
4. **Read the response and its time.** In `response_table`, find the run that moves resource from `p` to `r`. At `n1`, take the absolute difference from the reference run and divide by the amount moved. Comparing that number with the threshold gives the last column. A result of `>32` means the observation ended before a crossing was seen. January's travel-time model asks how quickly a route could be traversed under a specified speed law. [Intervention in code](compare_three_distances.py#L142) · [Sampled response, §4](../2026-12-GRC-V4-Distances.md#4-operational-separation-from-a-sampled-response) · [January's travel time, §5.3](../../2026-01-RC-Distance-v4.md#53-travel-time-functional-and-operational-distance)

You can check the distinction between the two geometric columns by hand. Open Python in this directory and try the two-edge path from §2.

```python
from verify_exact_examples import eye, incidence, laplacian, resistance

B = incidence(3, [(0, 1), (1, 2)])
L = laplacian(B, eye(2))
print(resistance(L, 0, 1), resistance(L, 1, 2), resistance(L, 0, 2))
```

This prints `1 1 2`. Taking square roots gives a direct distance of $\sqrt{2}$ between the ends. Following the two occupied bonds costs $1+1=2$. This last step is the same shortest-path construction January uses for a basin graph, here applied to bond lengths computed from the structural Hodge. [January's graph weights and path rule, §§10.3–10.4](../../2026-01-RC-Distance-v4.md#103-edge-weights-intrinsic-length-vs-operational-time)

## Check the geometric identities and intervention choices

```sh
python3 -B verify_exact_examples.py
python3 -B pressure_test.py
```

In `check_first_beat`, follow the variable `flat` into the persistent carrier. Here $f=y/2$ is an **edge** quantity computed by the read. In the geometric proof in §2, the same letter $f$ denotes a freely chosen test field on **vertices**. The carrier supplies the Hodge for the *next* read, which brings `r` and `n2` measurably closer. [One-beat geometry check](verify_exact_examples.py#L164) · [V4 carrier writer, §H.5](../../../substrates/2026-11-GRC-V4/appendix-h-spark-certificates.md#h5-the-five-complete-ordinary-maps) · [Distance paper, §6](../2026-12-GRC-V4-Distances.md#6-what-these-distances-can-tell-us)

The function `dynamic_pressure` repeats the intervention across amplitudes and reservoirs on both backgrounds. Look at `r` and `n2` when the reservoir moves from `p` to `s2`. The detected direction reverses. With `p` held fixed, the script uses `ExactFirstBeat.polynomial` to bound the response for this pair over the whole interval $0<\epsilon\leq 1/64$, including amplitudes between the sampled values. The protocol lists the amplitudes, reservoirs, and thresholds used. [Intervention sweep in code](pressure_test.py#L384) · [Sweep protocol](pressure-protocol.json) · [Distance paper, §5](../2026-12-GRC-V4-Distances.md#5-worked-example-on-one-nine-port-graph)

Each script can save its complete result, including exact fractions, to a file of your choice. For example, `python3 -B compare_three_distances.py --output comparison.json` writes every measured response and the bounds used in the distance comparisons.

The calculation scripts and protocols were adapted from `GRC9V4-DistancesAndTopologyDynamics/synthesis/paper/hodge-distances/checks` at revision `552512c4be44b8c33432ced31e2fcc4f83ba89c1`. The inputs and computations for these checks are included here.
