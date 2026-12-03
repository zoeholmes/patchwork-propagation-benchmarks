#!/usr/bin/env python3
"""Laptop ell = 4 trajectories against the archived Jed ell = 12 runs and the hardware data."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
ROOT = Path(__file__).resolve().parents[1]
plt.rcParams.update({"font.size": 11, "axes.spines.top": False, "axes.spines.right": False})
fig, axs = plt.subplots(1, 2, figsize=(11, 3.9), sharey=True, layout="constrained")
for ax, (inst, ref, nq, marks) in zip(axs, [("51qx30c", "lattice51.tsv", 51, (16, 30)), ("74qx27c", "lattice74.tsv", 74, (27,))]):
    L = np.genfromtxt(ROOT / f"data/laptop/floquet_mixed_field_ising_mag_{inst}_l4_k3.tsv", names=True, delimiter="\t")
    J = np.genfromtxt(ROOT / "data/source" / ref, names=True, delimiter="\t")
    ax.plot(J["cycle"], J["loops_l12"], color="0.65", lw=3, label=r"archived Jed run, $\ell=12$")
    L5 = np.genfromtxt(ROOT / f"data/laptop/floquet_mixed_field_ising_mag_{inst}_l5_k3.tsv", names=True, delimiter="\t")
    ax.plot(L5["cycle"], L5["M"], color="#8f9bd6", lw=1.1, ls="--", label=r"laptop, $\ell=5$")
    ax.plot(L["cycle"], L["M"], color="#3448a4", lw=1.4, label=r"laptop, $\ell=4$ (submitted)")
    h = np.isfinite(J["hardware"])
    ax.errorbar(J["cycle"][h], J["hardware"][h], yerr=[J["hardware"][h] - J["hardware_low"][h], J["hardware_high"][h] - J["hardware"][h]],
                fmt="o", ms=3.5, mfc="none", color="#222222", lw=0.8, label="hardware")
    for c in marks:
        ax.axvline(c, color="0.85", lw=0.9, zorder=0)
    ax.set(xlim=(0, 30.5), ylim=(0.15, 0.5), xlabel="Floquet cycle", title=f"{nq} qubits")
axs[0].set_ylabel("magnetization M"); axs[0].legend(frameon=False, fontsize=9)
fig.savefig(ROOT / "figures/laptop_l4.png", dpi=190)
