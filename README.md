# Patchwork Propagation benchmark results

**Manuel S. Rudolph and the Patchwork Propagation team, EPFL**

Patchwork Propagation estimates the magnetization dynamics of the 51- and 74-qubit heavy-hex Floquet Ising circuits by propagating local state information on overlapping patches. This repository supplies the numerical predictions, their measured laptop resources, the patch-size comparison, and the methodological description for submissions to the Quantum Advantage Tracker.

**Forthcoming paper:** Manuel S. Rudolph and Zoë Holmes, *Exploiting system geometry and spatial Markovianity to simulate quantum circuits*. Forthcoming on arXiv, expected December 4, 2026. The identifier will be added when available. See [the citation](CITATION.bib).

## Registered benchmark predictions

The submitted observable is the mean of the single-qubit Z expectations over **all** physical qubits, from the all-zero product state. Every value below comes from a single run on a laptop (MacBook Pro (MacBookPro18,3), Apple M1 Pro (8 cores: 6 performance, 2 efficiency), 16 GB; 4 Julia threads, Julia 1.11.2). The circuits are read directly from the tracker's published OpenQASM files. The patches are all connected sets of at most ell = 4 qubits plus the 12-qubit loops of the heavy-hex lattice, and the conditioning budget is k = 3. Coefficients are stored in single precision.

| Tracker instance | Magnetization | Runtime (s, end to end) | Peak memory (GB) | Archived ell = 12 run | Difference |
| --- | ---: | ---: | ---: | ---: | ---: |
| `floquet_mixed_field_ising_mag_51qx16c` | 0.3977577 | 43 | 1.15 | 0.3976171 | +0.0001406 |
| `floquet_mixed_field_ising_mag_51qx30c` | 0.3762371 | 74 | 1.16 | 0.3754281 | +0.0008090 |
| `floquet_mixed_field_ising_mag_74qx27c` | 0.3793113 | 106 | 1.60 | 0.3784621 | +0.0008492 |

A second laptop run with connected patches of at most five qubits gives 0.3967103, 0.3759072 and 0.3781276 for the three instances, in 43, 74 and 107 s. It is included as supporting evidence and is not submitted.

The runtime is the elapsed time of the whole process, including Julia start-up and compilation. Peak memory is the maximum resident set size of that process. The last two columns compare with the archived cluster run at ell = 12, the largest support computed. Their difference measures sensitivity to the support. It is **not an error bar or a certified bound** on the error relative to the exact circuit. [Machine-readable predictions](data/benchmark_results.csv) and [all archived patch sizes](data/patch_size_comparison.csv) are included.

![Laptop ell = 4 trajectories, the archived ell = 12 runs and the hardware data](figures/laptop_l4.png)

## Method and validation

The [submission note](docs/submission_note.md) explains the representation, conditional closure, validation, and resource reporting. Each distinct Pauli moment is stored once. A gate reads retained moments directly and estimates an unavailable input from conditional outcome distributions supplied by overlapping patches, using up to three nearby conditioning qubits.

The laptop ell = 4 runs reproduce the archived ell = 4 cluster runs to within 1e-7 at every cycle. The full trajectories follow the late-time oscillations of the larger-support runs and of the hardware data. The archive also includes a 28-qubit instance with an exact statevector reference, support-truncation comparisons, and a conditioning-budget sweep. These provide empirical tests of the approximation. They do not certify the three larger-system predictions.

## Reproducing the results

```bash
python3 scripts/extract_results.py
python3 -m pip install -r requirements.txt
python3 scripts/plot_results.py
python3 scripts/plot_laptop.py
```

These commands reproduce the tables and figures from the stored data. They do not rerun the simulations. The simulation code is not part of this data release; the algorithm is described in the forthcoming paper.

## Contents and provenance

- `data/laptop/` holds the laptop trajectories (`*_l4_k3`, submitted; `*_l5_k3`, supporting), the metadata of each run, and the measured timings (`timings.json`).
- `data/source/` contains unchanged figure-data tables from the authors' manuscript archive, including the cluster runs at ell = 4 through 12.
- `data/source_manifest.json` records their original archive paths and SHA-256 hashes.
- `data/benchmark_results.csv` contains the three reported predictions with runtimes and the comparison with ell = 12.
- `docs/submission_note.md` provides the method and validation statement, and `docs/resources.md` the resource details.
- `tracker/` contains the text for the three submission forms.

Hardware and other classical-reference curves in the archived tables come from Leviatan et al., [arXiv:2607.24937](https://arxiv.org/abs/2607.24937), and the [tracker benchmark definition](https://github.com/quantum-advantage-tracker/quantum-advantage-tracker.github.io/tree/main/data/observable-estimations/circuit-models/floquet_mixed_field_ising). Their provenance is described in [the data note](data/README.md). These reference values are not exact circuit values.

These submissions credit Manuel S. Rudolph and the Patchwork Propagation team at EPFL. Corrections and additional evidence will be recorded in the repository and the corresponding tracker issues.
