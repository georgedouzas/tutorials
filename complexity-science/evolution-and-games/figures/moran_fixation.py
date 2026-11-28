"""Fixation probability of a single mutant in the Moran process against its selection coefficient."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_filters"))
from figstyle import *  # noqa: E402,F403

import numpy as np  # noqa: E402
from skcomplex.core.engine.runtime import simulate  # noqa: E402
from skcomplex.systems.biology.evolution import MoranProcessSystem  # noqa: E402

s = np.linspace(-0.3, 1.0, 200)
fig, ax = plt.subplots(figsize=(6.2, 3.6))
for N, color in ((10, ACCENT), (30, STATEMENT)):
    r = 1 / (1 + s)
    P = np.where(np.abs(s) < 1e-9, 1 / N, (1 - r) / (1 - r ** N))
    ax.plot(s, P, lw=1.4, color=color, label=f"$N = {N}$")
for sv in (-0.2, 0.2, 0.6):
    hits = 0
    for seed in range(80):
        tr = simulate(MoranProcessSystem(10, selection=sv), until=150, random_state=seed)
        hits += tr.get_agents("population", len(tr.times) - 1).values["trait"].mean() == 1
    ax.plot(sv, hits / 80, "o", ms=4, color=ACCENT)
ax.plot(s, s / (1 + s) * (s > 0), ":", lw=1.0, color=MUTED)
ax.set_xlabel(r"selection coefficient $s$")
ax.set_ylabel(r"fixation probability $P_f(1)$")
ax.legend(frameon=False)
fig.tight_layout()
save_figure(fig, "moran_fixation")
