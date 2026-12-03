#!/usr/bin/env python3
"""Plot the archived trajectories. This script does not run a simulation."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
plt.rcParams.update({"font.size": 11, "axes.spines.top": False,
                     "axes.spines.right": False, "savefig.dpi": 190})
fig, all_axes = plt.subplots(2, 3, figsize=(12.0, 5.8), layout="constrained",
                             gridspec_kw={"height_ratios": [1, 1.3]})
orders = [4, 6, 8, 10, 12]
colors = ["#c6c9ec", "#a0a6dc", "#747fc9", "#515fba", "#3448a4"]
for column, (fname, title) in enumerate(zip(
                            ["lattice51.tsv", "lattice74.tsv", "patch28.tsv"],
                            ["51 qubits", "74 qubits", "28 qubits: exact comparison"])):
    data = np.genfromtxt(ROOT / "data/source" / fname, names=True, delimiter="\t")
    for row in range(2):
        ax = all_axes[row, column]
        for ell, color in zip(orders, colors):
            ax.plot(data["cycle"], data[f"loops_l{ell}"], color=color,
                    lw=1.7 if ell == 12 else 1.1, label=fr"$\ell={ell}$")
        if "hardware" in data.dtype.names:
            good = np.isfinite(data["hardware"]) & (data["cycle"] > 0)
            interval = good & np.isfinite(data["hardware_low"]) & np.isfinite(data["hardware_high"])
            ax.plot(data["cycle"][good], data["hardware"][good], "o", ms=3,
                    color="#333333", label="Hardware")
            if interval.any():
                ax.errorbar(data["cycle"][interval], data["hardware"][interval],
                    yerr=np.vstack([data["hardware"][interval]-data["hardware_low"][interval],
                                    data["hardware_high"][interval]-data["hardware"][interval]]),
                    fmt="none", ecolor="#333333", elinewidth=0.8, capsize=2)
        else:
            ax.plot(data["cycle"], data["exact"], color="#d9447e", lw=1.6,
                    ls="--", label="Exact")
        if row == 0:
            ax.set(title=title, xlim=(0, 30), ylim=(0, 1.025))
            ax.legend(frameon=False, fontsize=8, ncol=2, loc="upper right")
        else:
            ax.set(xlabel="Floquet cycle", xlim=(10,30), ylim=(0.335,0.425))
        ax.grid(alpha=0.15)
all_axes[0,0].set_ylabel("Mean magnetization")
all_axes[1,0].set_ylabel("Late-time detail")
fig.savefig(ROOT / "figures/benchmark_trajectories.png")
plt.close(fig)

fig, axes = plt.subplots(1, 3, figsize=(10.8, 3.3), layout="constrained")
for ax, (n, t) in zip(axes, [(51,16), (51,30), (74,27)]):
    data = np.genfromtxt(ROOT / "data/source" / f"lattice{n}.tsv", names=True, delimiter="\t")
    row = data[data["cycle"] == t][0]
    ax.plot(range(4,13), [row[f"loops_l{ell}"] for ell in range(4,13)], "o-",
            color="#3448a4", ms=4)
    ax.set(title=f"{n} qubits, cycle {t}", xlabel=r"Connected-patch cutoff $\ell$")
    ax.set_xticks(range(4,13,2))
    ax.ticklabel_format(axis="y", style="plain", useOffset=False)
    ax.grid(alpha=0.2)
axes[0].set_ylabel("Predicted magnetization")
fig.savefig(ROOT / "figures/endpoint_patch_sweep.png")
plt.close(fig)
