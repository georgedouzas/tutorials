"""Share of ants on route 1 in Gros's binary decision process, for two orderings of the site qualities."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_filters"))
from figstyle import *  # noqa: E402,F403

import numpy as np  # noqa: E402
from skcomplex.core.engine.runtime import simulate  # noqa: E402
from skcomplex.systems.general.dynamics import DynamicalSystem  # noqa: E402


def ants(Q1, Q2, rho=1.0, Gamma=1.0, T=0.5):
    return DynamicalSystem(states={"r1": 0.5, "p1": 0.1, "p2": 0.1}, element="ants", equations={
        "r1": lambda s: ((rho - s.target.r1) * s.target.p1 - s.target.r1 * s.target.p2) / (2 * T),
        "p1": lambda s: -Gamma * s.target.p1 + Q1 * s.target.r1,
        "p2": lambda s: -Gamma * s.target.p2 + Q2 * (rho - s.target.r1)})


fig, ax = plt.subplots(figsize=(6.2, 3.4))
for (Q1, Q2), color in (((1.0, 0.8), ACCENT), ((0.8, 1.0), STATEMENT)):
    tr = simulate(ants(Q1, Q2), until=60.0, dt=0.1)
    ax.plot(tr.times, tr.get_values("ants.r1"), lw=1.5, color=color, label=f"$Q_1 = {Q1}$, $Q_2 = {Q2}$")
ax.set_xlabel(r"time $t$")
ax.set_ylabel(r"share on route 1, $\rho_1/\rho$")
ax.set_ylim(-0.03, 1.03)
ax.legend(frameon=False)
fig.tight_layout()
save_figure(fig, "ant_decision")
