"""Master stability function of the Rössler system coupled through its first or its second variable."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_filters"))
from figstyle import *  # noqa: E402,F403

import numpy as np  # noqa: E402
from scipy.integrate import solve_ivp  # noqa: E402

a, b, c = 0.2, 0.2, 5.7
s0 = solve_ivp(lambda t, u: [-u[1] - u[2], u[0] + a * u[1], b + u[2] * (u[0] - c)], (0, 200), [1, 1, 1], rtol=1e-8).y[:, -1]


def msf(al, idx, blocks=25):
    def rhs(t, u):
        x, y, z = u[:3]
        J = np.array([[0, -1, -1], [1, a, 0], [z, 0, x - c]])
        J[idx, idx] -= al
        return np.r_[-y - z, x + a * y, b + z * (x - c), (J @ u[3:].reshape(3, 3)).ravel()]
    u, total = np.r_[s0, np.eye(3).ravel()], 0.0
    for _ in range(blocks):
        u = solve_ivp(rhs, (0, 10), u, rtol=1e-7, atol=1e-9).y[:, -1]
        q, r = np.linalg.qr(u[3:].reshape(3, 3))
        total += np.log(abs(r[0, 0]))
        u[3:] = q.ravel()
    return total / (10 * blocks)


alphas = np.array([0.0, 0.1, 0.2, 0.4, 0.7, 1.0, 1.5, 2.0, 3.0, 4.0, 5.0, 6.0])
fig, ax = plt.subplots(figsize=(6.2, 3.6))
for idx, color, label in ((0, ACCENT, r"through $x_1$"), (1, STATEMENT, r"through $x_2$")):
    ax.plot(alphas, [msf(al, idx) for al in alphas], "o-", ms=3, lw=1.3, color=color, label=label)
ax.axhline(0, color=MUTED, lw=0.8, ls="--")
ax.set_xlabel(r"$\alpha = \sigma\mu_k$")
ax.set_ylabel(r"$\Lambda(\alpha)$")
ax.legend(frameon=False)
fig.tight_layout()
save_figure(fig, "master_stability")
