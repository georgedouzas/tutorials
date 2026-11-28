"""The plane of the scaling exponents c and d with the classical, Tsallis and stretched-exponential classes."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_filters"))
from figstyle import *  # noqa: E402,F403

import numpy as np  # noqa: E402

fig, ax = plt.subplots(figsize=(6.2, 3.8))
ax.axhspan(1.0, 1.25, color=GRID, alpha=0.5, lw=0)
ax.axhspan(-0.25, 0.0, color=GRID, alpha=0.5, lw=0)
ax.text(3.0, 1.14, "SK2 violated", color=MUTED, ha="center", va="center")
ax.text(1.5, -0.13, "SK3 violated", color=MUTED, ha="center", va="center")
ax.plot([0, 0], [0, 1], color=STATEMENT, lw=2.5, label=r"Tsallis $(q, 0)$")
ax.plot([0, 3.5], [1, 1], color=ACCENT, lw=2.5, label=r"stretched exponentials $(1, d)$")
pts = [((1, 1), "Shannon, Rényi; independent coins", INK, (-30, -26)), ((2, 1), r"ageing walk, $\beta = 1/2$", EXAMPLE, (-20, 8)),
       ((0, 0.75), r"join-a-club, $n^+ = 4$", EXERCISE, (8, 2)), ((0, 2 / 3), r"$W = N^3$", ORANGE, (8, -4)), ((0, 0.6), r"Pólya urn, $\gamma = 0.2$", MUTED, (8, -12))]
for (d, c), lab, col, off in pts:
    ax.plot(d, c, "o", ms=7, color=col, zorder=4)
    ax.annotate(lab, (d, c), xytext=off, textcoords="offset points", color=col, fontsize=9)
ax.set_xlim(-0.4, 3.5)
ax.set_ylim(-0.25, 1.25)
ax.set_xlabel(r"$d$")
ax.set_ylabel(r"$c$")
ax.legend(frameon=False, loc="center right")
fig.tight_layout()
save_figure(fig, "cd_classes")
