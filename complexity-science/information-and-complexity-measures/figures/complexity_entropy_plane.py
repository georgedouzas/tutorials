"""The complexity-entropy plane for the logistic map, white noise and red noise, with the boundary curves."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_filters"))
from figstyle import *  # noqa: E402,F403

import numpy as np  # noqa: E402
from scipy.signal import lfilter  # noqa: E402
from skcomplex.core.analysis import complexity  # noqa: E402
from skcomplex.core.engine.runtime import simulate  # noqa: E402
from skcomplex.systems.mathematics.dynamical_systems import LogisticMapSystem  # noqa: E402

rs = np.linspace(3.5, 4.0, 60)
pts = []
for r in rs:
    z = np.ravel(simulate(LogisticMapSystem(0.3, r=float(r)), until=6000).get_values("map.x"))[500:]
    c = complexity(z, dimension=4)
    pts.append((float(c.entropy[0]), float(c.complexity[0])))
pts = np.array(pts)
rng = np.random.default_rng(1964)
white = complexity(rng.normal(size=20000), dimension=4)
red = complexity(lfilter([1.0], [1.0, -0.9], rng.normal(size=20000)), dimension=4)
lo, hi = np.asarray(white.minimum), np.asarray(white.maximum)
fig, ax = plt.subplots(figsize=(6.2, 3.8))
ax.plot(lo[:, 0], lo[:, 1], color=GRID, lw=1.2)
ax.plot(hi[:, 0], hi[:, 1], color=GRID, lw=1.2)
sc = ax.scatter(pts[:, 0], pts[:, 1], c=rs, cmap="viridis", s=14, zorder=3)
ax.plot(white.entropy, white.complexity, "s", ms=6, color=STATEMENT, label="white noise")
ax.plot(red.entropy, red.complexity, "^", ms=6, color=ORANGE, label="red noise")
fig.colorbar(sc, ax=ax, label=r"logistic map $r$")
ax.set_xlabel(r"normalised permutation entropy $H_S$")
ax.set_ylabel(r"statistical complexity $C_{JS}$")
ax.legend(frameon=False, loc="upper left")
fig.tight_layout()
save_figure(fig, "complexity_entropy_plane")
