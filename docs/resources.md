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

Supporting runs with connected patches of at most five qubits (not submitted):

| Instance | End-to-end runtime (s) | Propagation only (s) | Peak memory (GB) | Stored moments |
| --- | ---: | ---: | ---: | ---: |
| `floquet_mixed_field_ising_mag_51qx16c` | 43.3 | 37.8 | 1.18 | 100,701,568 |
| `floquet_mixed_field_ising_mag_51qx30c` | 73.7 | 68.5 | 1.22 | 100,701,568 |
| `floquet_mixed_field_ising_mag_74qx27c` | 106.6 | 101.3 | 1.38 | 151,056,448 |

The end-to-end runtime is the elapsed time of the process measured with `/usr/bin/time`, including Julia start-up, package loading, compilation, circuit parsing and patch construction. It is the value entered in the tracker's classical-runtime field. "Propagation only" is the time spent applying the circuit and evaluating M(t) after every cycle. Peak memory is the maximum resident set size of the whole process, including the Julia runtime. The stored moments are held in single precision, so the 51-qubit state itself occupies 0.40 GB and the 74-qubit state 0.60 GB.

No quantum processor was used to generate the submitted classical predictions. Hardware data are comparison data only, and the quantum-resource fields are left blank.

## Larger-support runs

The archived comparison runs with connected patches of up to ell = 12 qubits were computed on EPFL's Jed cluster in October 2026. The forthcoming paper reports that the whole Ising numerical study, including those runs, cost less than CHF 6 there. These runs serve as evidence for the submitted values and are not themselves submitted.
