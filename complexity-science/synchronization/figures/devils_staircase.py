"""Rotation number of the sine circle map against the bare rotation, for K = 1 and K = 0.5."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_filters"))
from figstyle import *  # noqa: E402,F403

import numpy as np  # noqa: E402
from skcomplex.core.engine.runtime import simulate  # noqa: E402
from skcomplex.systems.mathematics.dynamical_systems import CircleMapSystem  # noqa: E402

Oms = np.linspace(0.0, 1.0, 301)
fig, ax = plt.subplots(figsize=(6.2, 3.6))
for K, color in ((0.5, MUTED), (1.0, ACCENT)):
    rho = []
    for Om in Oms:
        th = np.asarray(simulate(CircleMapSystem(0.1, Omega=float(Om), K=K), until=800).get_values("map.theta")).ravel()[300:]
        rho.append(Om - K * np.mean(np.sin(2 * np.pi * th)) / (2 * np.pi))
    ax.plot(Oms, rho, color=color, lw=1.4, label=f"$K = {K}$")
ax.set_xlabel(r"bare rotation $\Omega$")
ax.set_ylabel(r"rotation number $\rho$")
ax.legend(frameon=False)
fig.tight_layout()
save_figure(fig, "devils_staircase")
