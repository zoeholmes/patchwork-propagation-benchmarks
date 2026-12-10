# Patchwork Propagation for the heavy-hex Floquet Ising benchmarks

**Manuel S. Rudolph ([@MSRudolph](https://github.com/MSRudolph)) and the Patchwork Propagation team**  
EPFL

Patchwork Propagation estimates local observables by evolving reduced density matrices on overlapping patches rather than a global statevector. When a gate couples a patch to its surroundings, a conditional closure sews neighboring patches together, predicting the missing moments from their overlaps. This submission provides magnetization predictions for three registered Quantum Advantage Tracker instances, each computed in under two minutes on a laptop, together with the larger-support cluster runs used to assess them.

The three targets are the mean magnetization after 16 and 30 Floquet cycles on 51 qubits and after 27 cycles on 74 qubits. In each case the observable is M(t) = (1/N) sum_i <Z_i>, averaged over all N physical qubits, from the all-zero initial state. The circuits are read gate by gate from the tracker's published OpenQASM files for the [registered heavy-hex benchmark](https://github.com/quantum-advantage-tracker/quantum-advantage-tracker.github.io/tree/main/data/observable-estimations/circuit-models/floquet_mixed_field_ising). Each Floquet cycle there consists of three sub-layers, each of RX and RZ on every qubit followed by one colour class of RZZ(pi/3) gates.

## Overview of Algorithm

Each patch is represented by its Pauli moments m_P = Tr(rho P). All Pauli strings whose support fits inside a retained patch are included, with shared moments stored only once. The submitted runs combine all connected sets of at most ell = 4 qubits with the 12-qubit loops of the heavy-hex lattice, held whole (6 loops on 51 qubits and 9 on 74 qubits). This stores 100,666,144 moments on 51 qubits and 150,999,424 on 74 qubits, almost all of them on the loops.

A Pauli rotation changes a retained moment through the usual cosine and sine update. When its sine partner is retained, the stored moment supplies that input. When the partner is missing, conditional closure estimates it from overlapping patches. In a measurement setting matching the requested Pauli factors, the old patch supplies the distribution of the retained outcomes. A second patch supplies a conditional prediction for the added outcome, using up to three nearby conditioning qubits. Averaging their product gives the missing moment. All updates for a gate use the same pre-gate values, and the retained set remains fixed. Propagation is in the Schrödinger picture, with coefficients stored in single precision. The algorithm is described in the paper by Manuel S. Rudolph and Zoë Holmes, “Exploiting system geometry and spatial Markovianity to simulate quantum circuits,” [arXiv:2612.06180](https://arxiv.org/abs/2612.06180) (2026). The simulations use [PatchworkPropagation.jl](https://github.com/MSRudolph/PatchworkPropagation.jl), the open-source Julia library released with the paper.

![Fig. 1 of the paper](../figures/paper_fig1.png)

*Fig. 1 of [the paper](https://arxiv.org/abs/2612.06180). (a) Patches on the heavy-hex lattice: the 12-qubit loops and connected sets of up to ell qubits. (b) Magnetization on 51 qubits with conditional closure (blue) and with truncation (green), at ell = 4, 6, ..., 12, against the hardware data and BP PEPS at bond dimension 700. (c) Dynamical regimes of the same circuit on 21 qubits.*

## Predictions and numerical evidence

The submitted runs use patches made of all connected sets of at most ell = 4 qubits of the heavy-hex lattice plus its 12-qubit loops, a conditioning budget of k = 3, and single-precision coefficients. As supporting evidence, we include laptop runs with connected patches of at most ell = 5 qubits, and cluster runs with connected patches of up to ell = 12 qubits (which we will submit to the tracker separately). Both keep the 12-qubit loops and k = 3.

Each laptop run is a single process on a MacBook Pro (MacBookPro18,3), Apple M1 Pro (8 cores: 6 performance, 2 efficiency), 16 GB, with 4 Julia threads and Julia 1.11.2. The submitted ell = 4 runs took 43 s (51 qubits, 16 cycles), 74 s (51 qubits, 30 cycles) and 106 s (74 qubits, 27 cycles) end to end, with a peak memory of at most 1.6 GB. The ell = 5 runs took 43, 74 and 107 s. The [resource note](resources.md) gives the details.

The submitted values are M(16) = 0.3977577 and M(30) = 0.3762371 on 51 qubits, and M(27) = 0.3793113 on 74 qubits. The ell = 5 runs give 0.3967103, 0.3759072 and 0.3781276, and the ell = 12 cluster runs give 0.3976171, 0.3754281 and 0.3784621. The submitted values thus differ from the largest support by +0.0001406, +0.0008090 and +0.0008492, and over all 30 cycles on 51 qubits the root-mean-square difference between the ell = 4 and ell = 12 trajectories is 0.0035. The laptop runs reproduce the cluster runs at the same patch sizes (ell = 4 and ell = 5) to within 1e-6 at every cycle on both lattices, so they are the same computation. On 51 qubits, the trajectories reproduce the prethermal plateau and the late-time oscillations of the hardware data, with maxima near cycles 5, 10, 17, 21 and 26. The [endpoint table](../data/benchmark_results.csv) and the [full support-size comparison](../data/patch_size_comparison.csv) list all values.

The repository also contains the full cluster patch-size sequence and the same construction on a 28-qubit system for which exact dynamics are available, together with a conditioning-budget sweep and support-truncation results.

![Fig. 3 of the paper](../figures/paper_fig3.png)

*Fig. 3 of [the paper](https://arxiv.org/abs/2612.06180). Magnetization of the 28-qubit system without (top) and with (middle) the loops as patches, at ell = 4, 6, ..., 12, against the exact dynamics (dashed). Bottom: the 74-qubit system with loops and the two hardware points.*
