"""Distribution of wealth in the unit-exchange model against the geometric Boltzmann-Gibbs law."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_filters"))
from figstyle import *  # noqa: E402,F403

import numpy as np  # noqa: E402
from skcomplex.core.engine.runtime import simulate  # noqa: E402
from skcomplex.systems.economics.econophysics import BoltzmannWealthSystem  # noqa: E402

tr = simulate(BoltzmannWealthSystem(200), until=400, random_state=1216)
pooled = np.concatenate([np.asarray(tr.get_agents("traders", f).values["wealth"], int) for f in range(200, 401)])
k = np.arange(0, 9)
freq = np.bincount(pooled, minlength=len(k))[: len(k)] / len(pooled)
fig, ax = plt.subplots(figsize=(6.2, 3.4))
ax.bar(k, freq, color=ACCENT, width=0.7, label="simulation")
ax.plot(k, 0.5 ** (k + 1), "o-", color=STATEMENT, ms=4, lw=1.2, label=r"$2^{-(k + 1)}$")
ax.set_yscale("log")
ax.set_xlabel(r"wealth $k$ in units")
ax.set_ylabel("share of agents")
ax.legend(frameon=False)
fig.tight_layout()
save_figure(fig, "boltzmann_gibbs")
