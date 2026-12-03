#!/usr/bin/env python3
"""Recreate the submitted values (laptop, ell = 4) and the comparison with the archived Jed sweep."""
import csv, json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
T = json.loads((ROOT / "data/laptop/timings.json").read_text())
timings = {r["circuit"]: r for r in T["runs"]}
timings5 = {r["circuit"]: r for r in T["runs_l5"]}
endpoints, convergence = [], []
for qubits, cycle in [(51, 16), (51, 30), (74, 27)]:
    ident = f"floquet_mixed_field_ising_mag_{qubits}qx{cycle}c"
    with (ROOT / f"data/laptop/{ident}_l4_k3.tsv").open(newline="") as f:
        laptop = {int(r["cycle"]): r["M"] for r in csv.DictReader(f, delimiter="\t")}
    with (ROOT / f"data/source/lattice{qubits}.tsv").open(newline="") as f:
        jed = [r for r in csv.DictReader(f, delimiter="\t") if int(r["cycle"]) == cycle][0]
    with (ROOT / f"data/laptop/{ident}_l5_k3.tsv").open(newline="") as f:
        laptop5 = {int(r["cycle"]): r["M"] for r in csv.DictReader(f, delimiter="\t")}
    value = f"{float(laptop[cycle]):.7f}"
    t, t5 = timings[ident], timings5[ident]
    endpoints.append({"circuit": ident, "qubits": qubits, "cycles": cycle, "observable": "mean Z over all qubits",
                      "value": value, "connected_patch_cutoff": 4, "loops_included": True, "conditioning_budget": 3,
                      "precision": "float32", "source_file": f"data/laptop/{ident}_l4_k3.tsv",
                      "runtime_seconds_end_to_end": t["wall_seconds_end_to_end"],
                      "runtime_seconds_propagation": t["wall_seconds_propagation"],
                      "peak_memory_GB": t["peak_rss_GB"], "stored_moments": t["stored_moments"],
                      "laptop_l5_value": f"{float(laptop5[cycle]):.7f}",
                      "laptop_l5_runtime_seconds_end_to_end": t5["wall_seconds_end_to_end"],
                      "laptop_l5_peak_memory_GB": t5["peak_rss_GB"],
                      "archived_jed_l4": jed["loops_l4"], "archived_jed_l12": jed["loops_l12"],
                      "difference_from_jed_l12": f"{float(value) - float(jed['loops_l12']):+.7f}",
                      "certified_error_bound": ""})
    for ell in range(4, 13):
        convergence.append({"circuit": ident, "ell": ell, "value": jed[f"loops_l{ell}"], "source": "archived Jed run"})
for name, rows in [("benchmark_results.csv", endpoints), ("patch_size_comparison.csv", convergence)]:
    with (ROOT / "data" / name).open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
for r in endpoints:
    print(f'{r["circuit"]}: {r["value"]}  ({r["runtime_seconds_end_to_end"]} s, {r["peak_memory_GB"]} GB)')
