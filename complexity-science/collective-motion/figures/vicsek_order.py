"""Polar order of the Vicsek model against the noise, for two sizes at density 4 and for global alignment."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_filters"))
from figstyle import *  # noqa: E402,F403

import numpy as np  # noqa: E402
from skcomplex.core.engine.runtime import simulate  # noqa: E402
from skcomplex.systems.physics.active_matter import VicsekSystem  # noqa: E402

etas = np.linspace(0.05, 1.0, 12)
fig, ax = plt.subplots(figsize=(6.2, 3.6))
for n, size, color, label in ((100, 5.0, ACCENT, "$N = 100$, local"), (400, 10.0, STATEMENT, "$N = 400$, local"), (200, 0.6, EXAMPLE, "$N = 200$, global")):
    phi = [np.asarray(simulate(VicsekSystem(n, size=size, v0=0.3 if size > 1 else 0.01, eta=e, seed=21), until=200, random_state=21).get_values("polarization"))[100:].mean() for e in etas]
    ax.plot(etas, phi, "o-", ms=3, lw=1.2, color=color, label=label)
grid = np.linspace(0.01, 1.0, 200)
ax.plot(grid, np.sinc(grid), "--", lw=1.0, color=EXAMPLE)
ax.set_xlabel(r"noise $\eta$")
ax.set_ylabel(r"polar order $\varphi$")
ax.legend(frameon=False)
fig.tight_layout()
save_figure(fig, "vicsek_order")
