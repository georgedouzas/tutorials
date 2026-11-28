"""Fixed points of the cusp against mu_1, with a slow sweep up and down."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_filters"))
from figstyle import *  # noqa: E402,F403

import numpy as np  # noqa: E402
from skcomplex.core.engine.runtime import simulate  # noqa: E402
from skcomplex.systems.mathematics.dynamical_systems import CuspFormSystem  # noqa: E402

c = 2 / (3 * np.sqrt(3))
x = np.linspace(-1.5, 1.5, 600)
mu1 = x ** 3 - x
stable = np.abs(x) > 1 / np.sqrt(3)
fig, ax = plt.subplots(figsize=(6.2, 3.6))
for part in (x < -1 / np.sqrt(3), x > 1 / np.sqrt(3)):
    ax.plot(mu1[part], x[part], lw=1.6, color=INK)
mid = ~stable
ax.plot(mu1[mid], x[mid], "--", lw=1.2, color=MUTED)


def sweep(values, x0):
    out = []
    for b1 in values:
        x0 = float(np.asarray(simulate(CuspFormSystem(x0, beta1=float(b1)), until=40.0, dt=1.0).get_values("form.x"))[-1])
        out.append(x0)
    return np.array(out)


b = np.linspace(-0.6, 0.6, 61)
ax.plot(b, sweep(b, -1.5), "o", ms=3, color=ACCENT, label=r"$\mu_1$ increasing")
ax.plot(b[::-1], sweep(b[::-1], 1.5), "o", ms=3, mfc="none", color=STATEMENT, label=r"$\mu_1$ decreasing")
for v in (-c, c):
    ax.axvline(v, color=GRID, lw=0.8)
ax.set_xlabel(r"$\mu_1$")
ax.set_ylabel(r"$x$")
ax.legend(frameon=False, loc="upper left")
fig.tight_layout()
save_figure(fig, "cusp_hysteresis")
