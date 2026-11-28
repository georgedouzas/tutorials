"""Trajectory of one calm agent of Charbonneau's panic crowd for four panicked fractions, from one initial state."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_filters"))
from figstyle import *  # noqa: E402,F403

import numpy as np  # noqa: E402
from scipy.spatial import cKDTree  # noqa: E402

# Fallback to NumPy and SciPy: the package's ActivePassiveFlockingSystem has no second kind that flocks (scikit-complexity #113).


def trajectory(panic, n=342, steps=5000, r0=0.025, eps=25.0, rf=0.1, mu=10.0, dt=0.01, seed=1, agent=-1):
    rng = np.random.default_rng(seed)
    x, v = rng.random((n, 2)), rng.uniform(-0.05, 0.05, (n, 2))
    p = np.zeros(n, bool)
    p[:int(round(panic * n))] = True
    al, v0, et = (np.where(p, b, a)[:, None] for a, b in zip((1.0, 0.02, 0.1), (0.1, 0.05, 10.0)))
    path, pos = [np.zeros(2)], np.zeros(2)
    for k in range(steps):
        i, j = cKDTree(x, boxsize=1.0).query_pairs(rf, output_type="ndarray").T
        d = x[i] - x[j]
        d -= np.round(d)
        r = np.sqrt((d ** 2).sum(1))
        V = np.zeros((n, 2)); np.add.at(V, i, v[j]); np.add.at(V, j, v[i])
        nV = np.linalg.norm(V, axis=1, keepdims=True); nV[nV == 0] = 1
        c = r <= 2 * r0
        f = (eps * (1 - r[c] / (2 * r0)) ** 1.5 / r[c])[:, None] * d[c]
        rep = np.zeros((n, 2)); np.add.at(rep, i[c], f); np.add.at(rep, j[c], -f)
        s = np.linalg.norm(v, axis=1, keepdims=True); s[s == 0] = 1e-12
        F = rep + al * V / nV + mu * (v0 - s) / s * v + et * rng.uniform(-1, 1, (n, 2))
        pos = pos + v[agent] * dt
        x = (x + v * dt) % 1.0
        v = v + F * dt
        if k % 25 == 24:
            path.append(pos.copy())
    return np.array(path)


fig, ax = plt.subplots(figsize=(5.2, 5.2))
for f, color in ((0.0, ACCENT), (0.02, EXAMPLE), (0.1, ORANGE), (0.2, STATEMENT)):
    xy = trajectory(f)
    ax.plot(xy[:, 0], xy[:, 1], lw=1.4, color=color, label=f"{100 * f:.0f}% panicked")
t = np.linspace(0, 2 * np.pi, 200)
for R in (2, 4, 6):
    ax.plot(R * np.cos(t), R * np.sin(t), ":", lw=0.8, color=MUTED)
ax.set_aspect("equal")
ax.set_xlabel(r"$x$")
ax.set_ylabel(r"$y$")
ax.legend(frameon=False, loc="lower left")
fig.tight_layout()
save_figure(fig, "panic")
