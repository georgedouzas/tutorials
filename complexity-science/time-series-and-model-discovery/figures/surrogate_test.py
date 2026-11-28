"""Nearest-neighbour prediction error of a noisy Rossler series against amplitude-adjusted surrogates."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_filters"))
from figstyle import *  # noqa: E402,F403

import numpy as np  # noqa: E402
from scipy.spatial import cKDTree  # noqa: E402
from skcomplex.core.engine.runtime import simulate  # noqa: E402
from skcomplex.systems.mathematics.dynamical_systems import RosslerSystem  # noqa: E402

rng = np.random.default_rng(2212)
x = np.ravel(simulate(RosslerSystem(), until=614.3, dt=0.1).get_values("rossler.x"))[2000:]
x = x + 0.1 * x.std() * rng.normal(size=x.size)


def ft(s):
    X = np.fft.rfft(s - s.mean())
    ph = rng.uniform(0, 2 * np.pi, len(X))
    ph[0] = ph[-1] = 0.0
    return np.fft.irfft(np.abs(X) * np.exp(1j * ph), n=len(s)) + s.mean()


def aaft(s):
    g = np.sort(rng.normal(size=len(s)))[np.argsort(np.argsort(s))]
    return np.sort(s)[np.argsort(np.argsort(ft(g)))]


def err(s, tau=15, h=10):
    n = len(s) - 2 * tau - h
    v = np.column_stack([s[:n], s[tau:n + tau], s[2 * tau:n + 2 * tau]])
    fut = s[2 * tau + h:2 * tau + h + n]
    L = n // 2
    idx = cKDTree(v[:L]).query(v[L:], k=5)[1]
    return float(np.sqrt(np.mean((fut[:L][idx].mean(axis=1) - fut[L:]) ** 2)) / s.std())


sur = [err(aaft(x)) for _ in range(99)]
fig, ax = plt.subplots(figsize=(6.2, 3.2))
ax.hist(sur, bins=20, color=MUTED, label="99 surrogates")
ax.axvline(err(x), color=STATEMENT, lw=2, label="data")
ax.set_xlabel("relative prediction error one time unit ahead")
ax.set_ylabel("count")
ax.legend(frameon=False)
fig.tight_layout()
save_figure(fig, "surrogate_test")
