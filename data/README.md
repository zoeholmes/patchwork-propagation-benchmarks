# Data provenance

`laptop/` holds the laptop runs: for each instance, the magnetization after every cycle (`*_l4_k3.tsv`, submitted; `*_l5_k3.tsv`, supporting), the run metadata (`*.json`), and the measured end-to-end timings and peak memory (`timings.json`). The runs read the tracker's QASM files unchanged and used connected patches of at most four (or five) qubits plus the 12-qubit lattice loops, a conditioning budget of three qubits, and single-precision coefficients.

The files in `source/` are unchanged copies from the manuscript archive supplied by the authors on December 3, 2026. `source_manifest.json` records the corresponding archive members and SHA-256 checksums. Tables use tab separation, a header row, and `nan` for unavailable values. Magnetization is the mean of the single-qubit Z expectations over all qubits.

The manuscript's data description attributes the archived heavy-hex simulations to EPFL Jed runs in October 2026, using the same simulation library. These runs propagated moments gate by gate in the Schrödinger picture in single precision. Missing moments were predicted using up to three nearby conditioning sites, except in the separate conditioning-budget sweep. A `truncated` label denotes setting unavailable inputs to zero. Their `loops_l4` and `loops_l5` columns agree with the laptop runs to within 1e-6.

- `lattice51.tsv`: 51-qubit trajectories for connected-patch cutoffs 4 through 12, with loops and conditional closure (`loops_l*`), as well as comparison data.
- `lattice74.tsv`: 74-qubit trajectories with the same choices and hardware data at cycles 25 and 27.
- `patch28.tsv`: 28-qubit trajectories, exact statevector reference, and closed and truncated patch-size sequences.
- `patch28_rmse.tsv`: 28-qubit errors over cycles 10 through 30 and memory measurements or estimates, as specified in the original column names.
- `patch28_depth.tsv`: 28-qubit trajectories at connected-patch cutoff 9 with all three loops included, varying the conditioning budget from 0 to 5.
- `patch28_depth_cost.tsv`: timings for that separate 28-qubit conditioning-budget experiment.

The 51-qubit hardware and classical comparison curves were digitized from Leviatan et al., arXiv:2607.24937, or taken from the Quantum Advantage Tracker, as documented in the original archive. The 74-qubit hardware values and intervals came from the tracker. These are comparison data, not exact references. The columns `hardware_low` and `hardware_high` contain interval endpoints, not simulation error estimates.

`benchmark_results.csv` and `patch_size_comparison.csv` are generated with `scripts/extract_results.py`. The field `difference_from_jed_l12` is an empirical difference between two approximate calculations and must not be interpreted as a certified error bound.
