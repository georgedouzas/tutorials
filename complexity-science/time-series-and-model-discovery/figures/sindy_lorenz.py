"""Coefficients of the sparse identification of the Lorenz system and a trajectory of the identified model."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_filters"))
from figstyle import *  # noqa: E402,F403

import numpy as np  # noqa: E402
from scipy.integrate import solve_ivp  # noqa: E402
from skcomplex.core.analysis import sparse_identification  # noqa: E402
from skcomplex.core.engine.runtime import simulate  # noqa: E402
from skcomplex.systems.mathematics.dynamical_systems import LorenzSystem  # noqa: E402

true = simulate(LorenzSystem(), until=60, dt=0.01)
X = np.column_stack([np.ravel(true.get_values(f"lorenz.{c}")) for c in "xyz"])
s = sparse_identification(true, dt=0.01)
C = np.asarray(s.coefficients)
lib = lambda u: np.array([1, u[0], u[1], u[2], u[0] ** 2, u[0] * u[1], u[0] * u[2], u[1] ** 2, u[1] * u[2], u[2] ** 2])
f = lambda u: np.array([10 * (u[1] - u[0]), 28 * u[0] - u[1] - u[0] * u[2], u[0] * u[1] - 8 / 3 * u[2]])
tt = np.arange(0, 10, 0.01)
a = solve_ivp(lambda t, u: C @ lib(u), (0, 10), X[5000], t_eval=tt, rtol=1e-9).y
b = solve_ivp(lambda t, u: f(u), (0, 10), X[5000], t_eval=tt, rtol=1e-9).y
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(6.4, 5.0))
k = np.arange(len(s.features))
for row, (name, col) in enumerate(zip((r"$\dot x$", r"$\dot y$", r"$\dot z$"), SERIES)):
    ax1.bar(k + (row - 1) * 0.27, C[row], width=0.27, color=col, label=name)
ax1.set_xticks(k, [rf"${n.replace(' ', '')}$" for n in s.features])
ax1.set_ylabel("coefficient")
ax1.axhline(0, color=GRID, lw=0.8)
ax1.legend(frameon=False, ncol=3)
ax2.plot(tt, b[0], color=INK, lw=1.0, label="true")
ax2.plot(tt, a[0], "--", color=STATEMENT, lw=1.0, label="identified")
ax2.set_xlabel(r"time $t$")
ax2.set_ylabel(r"$x$")
ax2.legend(frameon=False)
fig.tight_layout()
save_figure(fig, "sindy_lorenz")
