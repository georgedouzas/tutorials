"""Potential f of the block model of segregation for Bertin's peaked utility at several temperatures."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_filters"))
from figstyle import *  # noqa: E402,F403

import numpy as np  # noqa: E402

r = np.linspace(1e-3, 1 - 1e-3, 999)
U = np.where(r <= 0.5, r ** 2, 0.25 + 2 * (r - 0.5) - (r ** 2 - 0.25))
fig, ax = plt.subplots(figsize=(6.2, 3.6))
for T, color in ((0.0, INK), (0.2, ACCENT), (0.5, EXAMPLE), (0.8, STATEMENT)):
    ent = np.where(T > 0, T * (r * np.log(r) + (1 - r) * np.log(1 - r)), 0.0)
    ax.plot(r, ent - U, color=color, lw=1.4, label=rf"$T = {T:g}$")
ax.set_xlabel(r"block density $\rho$")
ax.set_ylabel(r"$f(\rho)$")
ax.legend(frameon=False)
fig.tight_layout()
save_figure(fig, "block_potential")
