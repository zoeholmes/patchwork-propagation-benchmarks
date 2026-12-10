# Computational resources

All three submitted values were computed on one laptop:

- MacBook Pro (MacBookPro18,3), Apple M1 Pro, 8 cores: 6 performance, 2 efficiency, 16 GB;
- Julia 1.11.2 with 4 threads, single-precision coefficients;
- one process per instance, run one after another on 2026-12-03.

| Instance | End-to-end runtime (s) | Propagation only (s) | Peak memory (GB) | Stored moments |
| --- | ---: | ---: | ---: | ---: |
| `floquet_mixed_field_ising_mag_51qx16c` | 42.5 | 37.0 | 1.15 | 100,666,144 |
| `floquet_mixed_field_ising_mag_51qx30c` | 74.0 | 68.7 | 1.16 | 100,666,144 |
| `floquet_mixed_field_ising_mag_74qx27c` | 105.9 | 100.9 | 1.60 | 150,999,424 |

Supporting runs with connected patches of at most five qubits plus the 12-qubit loops, conditioning budget k = 3 (not submitted):

| Instance | End-to-end runtime (s) | Propagation only (s) | Peak memory (GB) | Stored moments |
| --- | ---: | ---: | ---: | ---: |
| `floquet_mixed_field_ising_mag_51qx16c` | 43.3 | 37.8 | 1.18 | 100,701,568 |
| `floquet_mixed_field_ising_mag_51qx30c` | 73.7 | 68.5 | 1.22 | 100,701,568 |
| `floquet_mixed_field_ising_mag_74qx27c` | 106.6 | 101.3 | 1.38 | 151,056,448 |

The end-to-end runtime is the elapsed time of the process measured with `/usr/bin/time`, including Julia start-up, package loading, compilation, circuit parsing and patch construction. It is the value entered in the tracker's classical-runtime field. "Propagation only" is the time spent applying the circuit and evaluating M(t) after every cycle. Peak memory is the maximum resident set size of the whole process, including the Julia runtime. The stored moments are held in single precision, so the 51-qubit state itself occupies 0.40 GB and the 74-qubit state 0.60 GB.

## Larger-support runs

The cluster runs from the paper, with connected patches of up to ell = 12 qubits, were computed on an EPFL cluster in October 2026. They use the same 12-qubit loops, conditioning budget k = 3 and single-precision coefficients as the laptop runs. Each run had a whole node to itself (2 × Intel Xeon Platinum 8360Y, 72 cores) and used 72 threads. The table gives their cost on the 51-qubit lattice over 30 cycles.

| ell | Time per cycle (s) | Wall time | Peak memory (GiB) |
| --- | ---: | ---: | ---: |
| 2–6 | 0.52–0.54 | 27–28 s | 1.3–1.6 |
| 7 | 0.56 | 29 s | 1.4 |
| 8 | 0.64 | 31 s | 1.5 |
| 9 | 1.16 | 48 s | 2.1 |
| 10 | 4.44 | 148 s | 5.8 |
| 11 | 24.5 | 757 s | 32.1 |
| 12 | 153.4 | 4,696 s (1 h 18 min) | 200.9 |

The time per cycle is the median over cycles 2 to 30. The first cycle is slower because it includes compilation (162 s at ell = 12). The wall time covers the whole process, including about 10 s of Julia start-up. The paper ([arXiv:2612.06180](https://arxiv.org/abs/2612.06180)) reports that the whole Ising numerical study, including these runs, cost less than CHF 6. These runs serve as evidence for the submitted values and will be submitted to the tracker separately.
