"""Recurrence plots of a periodic signal, the logistic map and noise at the same recurrence rate."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_filters"))
from figstyle import *  # noqa: E402,F403

import numpy as np  # noqa: E402
from skcomplex.core.analysis import embedding, recurrence  # noqa: E402
from skcomplex.core.engine.runtime import simulate  # noqa: E402
from skcomplex.systems.mathematics.dynamical_systems import LogisticMapSystem  # noqa: E402

z = np.ravel(simulate(LogisticMapSystem(0.3, r=4.0), until=400).get_values("map.x"))
series = (("periodic", np.sin(np.arange(400) * 2 * np.pi / 50)), ("logistic map", z[:400]), ("noise", np.random.default_rng(2601).random(400)))
fig, axes = plt.subplots(1, 3, figsize=(7.2, 2.7))
for ax, (name, s) in zip(axes, series):
    r = recurrence(np.asarray(embedding(s, kind="delay", delay=1, dimension=2).points), rate=0.05)
    M = r.matrix.toarray()
    i, j = np.nonzero(M)
    ax.plot(i, j, ",", color=INK)
    ax.set_title(f"{name}, DET {float(r.determinism):.2f}")
    ax.set_aspect("equal")
    ax.set_xticks([0, 200, 400])
    ax.set_yticks([0, 200, 400])
fig.tight_layout()
save_figure(fig, "recurrence_plots", raster=True)
