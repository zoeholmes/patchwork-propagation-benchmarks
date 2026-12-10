# Patchwork Propagation benchmark results

**Manuel S. Rudolph ([@MSRudolph](https://github.com/MSRudolph)) and the Patchwork Propagation team, EPFL**

Patchwork Propagation estimates the magnetization dynamics of the 51- and 74-qubit heavy-hex Floquet Ising circuits by propagating local state information on overlapping patches. This repository supplies the numerical predictions, their measured laptop resources, the patch-size comparison, and the methodological description for submissions to the Quantum Advantage Tracker.

**Paper:** Manuel S. Rudolph and Zoë Holmes, *Exploiting system geometry and spatial Markovianity to simulate quantum circuits*, [arXiv:2612.06180](https://arxiv.org/abs/2612.06180) (2026).

**Code:** [PatchworkPropagation.jl](https://github.com/MSRudolph/PatchworkPropagation.jl), the open-source Julia library used for all simulations.

## Registered benchmark predictions

The submitted observable is the mean of the single-qubit Z expectations over all qubits, from the all-zero product state. Each value comes from a single run on a laptop (MacBook Pro with an Apple M1 Pro, 8 cores and 16 GB of memory; Julia 1.11.2 with 4 threads). The patches are all connected sets of at most ell = 4 qubits plus the 12-qubit loops, and the conditioning budget is k = 3. The [submission note](docs/submission_note.md) describes the method and the checks, and the [resource note](docs/resources.md) gives the full timing details.

| Tracker instance | Magnetization | Runtime (s, end to end) | Peak memory (GB) |
| --- | ---: | ---: | ---: |
| `floquet_mixed_field_ising_mag_51qx16c` | 0.3977577 | 43 | 1.15 |
| `floquet_mixed_field_ising_mag_51qx30c` | 0.3762371 | 74 | 1.16 |
| `floquet_mixed_field_ising_mag_74qx27c` | 0.3793113 | 106 | 1.60 |

The submitted values carry no error bars. As supporting evidence, a laptop run with ell = 5 (same loops and k) gives 0.3967103, 0.3759072 and 0.3781276 in 43, 74 and 107 s, and cluster runs with ell = 12, the largest patch size computed, give 0.3976171, 0.3754281 and 0.3784621. The ell = 12 runs will be submitted to the tracker separately.

![Fig. 1 of the paper](figures/paper_fig1.png)

*Fig. 1 of [the paper](https://arxiv.org/abs/2612.06180). (b) shows the magnetization on 51 qubits with conditional closure at ell = 4, 6, ..., 12 against the hardware data.*

## Reproducing the results

```bash
python3 scripts/extract_results.py
```

This command reproduces the tables from the stored data, using only the Python standard library. It does not rerun the simulations.

## Contents

- `data/laptop/`: the laptop trajectories (`*_l4_k3`, submitted; `*_l5_k3`, supporting), run metadata and measured timings.
- `data/source/`: unchanged figure-data tables from the paper, including the cluster runs at ell = 4 through 12. See the [data note](data/README.md) for details.
- `docs/`: the [submission note](docs/submission_note.md) and [resource details](docs/resources.md).

Hardware and other classical-reference curves come from Leviatan et al., [arXiv:2607.24937](https://arxiv.org/abs/2607.24937), and the [tracker benchmark definition](https://github.com/quantum-advantage-tracker/quantum-advantage-tracker.github.io/tree/main/data/observable-estimations/circuit-models/floquet_mixed_field_ising).
