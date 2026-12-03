# Patchwork Propagation for the heavy-hex Floquet Ising benchmarks

**Manuel S. Rudolph and the Patchwork Propagation team**  
Institute of Physics and Centre for Quantum Science and Engineering, EPFL, Lausanne, Switzerland
Prepared December 3, 2026

Patchwork Propagation estimates local observables by evolving reduced density matrices on overlapping patches rather than a global statevector. The heavy-hex Ising examples test whether this local representation can retain the prethermal plateau and its late-time oscillations. This submission provides magnetization predictions for three registered Quantum Advantage Tracker instances, each computed in under two minutes on a laptop, together with the larger-support cluster runs used to assess them.

The three targets are the mean magnetization after 16 and 30 Floquet cycles on 51 qubits and after 27 cycles on 74 qubits. In each case the observable is M(t) = (1/N) sum_i <Z_i>, averaged over all N physical qubits, from the all-zero initial state. The circuits are read gate by gate from the tracker's published OpenQASM files for the [registered heavy-hex benchmark](https://github.com/quantum-advantage-tracker/quantum-advantage-tracker.github.io/tree/main/data/observable-estimations/circuit-models/floquet_mixed_field_ising). Each Floquet cycle there consists of three sub-layers, each of RX and RZ on every qubit followed by one colour class of RZZ(pi/3) gates.

## Local representation and gate updates

Each patch is represented by its Pauli moments m_P = Tr(rho P). All Pauli strings whose support fits inside a retained patch are included, with shared moments stored only once. The submitted runs combine all connected sets of at most ell = 4 qubits with the 12-qubit loops of the heavy-hex lattice, held whole (6 loops on 51 qubits and 9 on 74 qubits). This stores 100,666,144 moments on 51 qubits and 150,999,424 on 74 qubits, almost all of them on the loops.

A Pauli rotation changes a retained moment through the usual cosine and sine update. When its sine partner is retained, the stored moment supplies that input. When the partner is missing, conditional closure estimates it from overlapping patches. In a measurement setting matching the requested Pauli factors, the old patch supplies the distribution of the retained outcomes. A second patch supplies a conditional prediction for the added outcome, using up to three nearby conditioning qubits. Averaging their product gives the missing moment. All updates for a gate use the same pre-gate values, and the retained set remains fixed. Propagation is in the Schrödinger picture, with coefficients stored in single precision.

## Predictions and numerical evidence

The laptop runs give M(16) = 0.3977577 and M(30) = 0.3762371 on 51 qubits, and M(27) = 0.3793113 on 74 qubits. The archived cluster runs with connected patches of up to ell = 12 qubits give 0.3976171, 0.3754281 and 0.3784621, so the submitted values differ from them by +0.0001406, +0.0008090 and +0.0008492. Over all 30 cycles on 51 qubits, the root-mean-square difference between the ell = 4 and ell = 12 trajectories is 0.0035. The [endpoint table](../data/benchmark_results.csv) and [full support-size comparison](../data/patch_size_comparison.csv) make this comparison explicit.

Laptop runs with connected patches of at most five qubits give 0.3967103, 0.3759072 and 0.3781276. The laptop runs reproduce the archived ell = 4 and ell = 5 cluster runs to within 1e-6 at every cycle on both lattices, which checks that the laptop calculation is the same computation. The trajectories follow the hardware data through the prethermal plateau and its late-time oscillations, with maxima near cycles 5, 10, 17, 21 and 26 on both lattices.

![Laptop ell = 4 trajectories, the archived ell = 12 runs and the hardware data](../figures/laptop_l4.png)

The repository also contains the full archived patch-size sequence and the same construction on a 28-qubit system for which exact dynamics are available, together with a conditioning-budget sweep and support-truncation results. The 28-qubit reference tests the approximation on that system, rather than providing an error certificate for the larger lattices.

![Archived magnetization trajectories for 51, 74 and 28 qubits](../figures/benchmark_trajectories.png)

Approximation errors are assessed empirically here. Differences between patch sizes are not guaranteed error bounds, and the predictions need not lie within every hardware uncertainty interval. Conditional mutual information controls a fresh closure error when exact local inputs are available. The paper also analyzes the propagation of input errors. However, those results are not evaluated as numerical error certificates for the present targets, so the submission leaves the error-bound fields blank.

## Resources and availability

Each submitted value comes from one process on a laptop (MacBook Pro (MacBookPro18,3), Apple M1 Pro (8 cores: 6 performance, 2 efficiency), 16 GB; 4 Julia threads, Julia 1.11.2). The 51-qubit runs took 43 s (16 cycles) and 74 s (30 cycles) end to end, and the 74-qubit run took 106 s, with a peak memory of 1.6 GB or less. The [resource note](resources.md) gives the details.

The data release includes the laptop trajectories and timings, unchanged source tables, checksums, extraction code, and figure-generation code. The simulation code is not part of this release. The algorithm and its guarantees are described in the forthcoming paper by **Manuel S. Rudolph and Zoë Holmes, “Exploiting system geometry and spatial Markovianity to simulate quantum circuits,” expected on arXiv December 4, 2026**. The arXiv identifier will be added when available.
