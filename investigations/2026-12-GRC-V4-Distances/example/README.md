# Worked example · Three distances on one graph

From site `r`, which is closer, `n1` or `n3`? The structural geometry favors `n1`. When each edge costs the inverse of its normalized throughput, the cheaper path leads to `n3`. A small charge transfer lets us ask a third question. Which target crosses the detection threshold within one beat? The [distance paper](../README.md) compares these measurements on the 15-site, 16-edge C_PC graph from [Appendix H of the V4 substrate](../../../substrates/2026-11-GRC-V4/appendix-h-spark-certificates.md).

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

## Check the geometric identities and intervention choices

```sh
python3 -B verify_exact_examples.py
python3 -B pressure_test.py
```

The first check verifies the finite-change identity, a cycle perturbation invisible to vertex distances, and the first-beat contraction on the 15-site graph. The second runs the [parameter sweep](pressure-protocol.json) and checks small graphs with explicit ports. It finds two Hodge forms with the same occupied-path distances but different squared end-to-end distances, $2048/1025$ and $2048/1023$. Across both backgrounds it records 681 admitted perturbation evaluations. Changing the compensating site from `p` to `s2` reverses which direction crosses the threshold between `r` and `n2`.

Each script can save its complete result, including exact fractions, to a file of your choice. For example, `python3 -B compare_three_distances.py --output comparison.json` writes every measured response and the bounds used in the distance comparisons.

The calculation scripts and protocols were adapted from `GRC9V4-DistancesAndTopologyDynamics/synthesis/paper/hodge-distances/checks` at revision `552512c4be44b8c33432ced31e2fcc4f83ba89c1`. The inputs and computations for these checks are included here.
