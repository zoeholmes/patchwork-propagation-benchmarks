# Data provenance

`laptop/` holds the laptop runs: for each instance, the magnetization after every cycle (`*_l4_k3.tsv`, submitted; `*_l5_k3.tsv`, supporting), the run metadata (`*.json`), and the measured end-to-end timings and peak memory (`timings.json`). The runs read the tracker's QASM files unchanged.

The files in `source/` are the figure-data tables of [the paper](https://arxiv.org/abs/2612.06180), copied unchanged. `source_manifest.json` records their paths in the paper's data archive and their SHA-256 checksums. Tables use tab separation, a header row, and `nan` for unavailable values. The Patchwork Propagation runs in them use the same library and settings as the laptop runs, including conditioning budget k = 3, except in the separate conditioning-budget sweep. A `truncated` label denotes setting unavailable inputs to zero instead of using the closure.

- `lattice51.tsv`: 51-qubit trajectories for connected-patch cutoffs 4 through 12, with loops and conditional closure (`loops_l*`), as well as comparison data.
- `lattice74.tsv`: 74-qubit trajectories with the same choices and hardware data at cycles 25 and 27.
- `patch28.tsv`: 28-qubit trajectories, exact statevector reference, and closed and truncated patch-size sequences.
- `patch28_rmse.tsv`: 28-qubit errors over cycles 10 through 30 and memory measurements or estimates, as specified in the original column names.
- `patch28_depth.tsv`: 28-qubit trajectories at connected-patch cutoff 9 with all three loops included, varying the conditioning budget from 0 to 5.
- `patch28_depth_cost.tsv`: timings for that separate 28-qubit conditioning-budget experiment.

The 51-qubit hardware and classical comparison curves were digitized from Leviatan et al., arXiv:2607.24937, or taken from the Quantum Advantage Tracker, as documented in the paper's data archive. The 74-qubit hardware values and intervals came from the tracker.
