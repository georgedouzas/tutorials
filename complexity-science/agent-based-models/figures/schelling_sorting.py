"""Schelling's city at the start and after ten steps, with tolerance 0.3."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_filters"))
from figstyle import *  # noqa: E402,F403

import numpy as np  # noqa: E402
from matplotlib.colors import ListedColormap  # noqa: E402
from skcomplex.core.engine.runtime import simulate  # noqa: E402
from skcomplex.systems.social.segregation import SchellingSystem  # noqa: E402

L = 40
tr = simulate(SchellingSystem(L, L, density=0.9, minority=0.5, threshold=0.3, random_state=1301), until=10, random_state=1301)
cmap = ListedColormap(["white", ACCENT, STATEMENT])
fig, axes = plt.subplots(1, 2, figsize=(6.4, 3.3))
for ax, f, title in ((axes[0], 0, "start"), (axes[1], 10, "after 10 steps")):
    snap = tr.get_agents("residents", f)
    grid = np.zeros((L, L))
    loc = np.asarray(snap.locations)
    grid[loc[:, 0], loc[:, 1]] = np.asarray(snap.values["kind"]) + 1
    ax.imshow(grid, cmap=cmap, vmin=0, vmax=2, interpolation="nearest")
    ax.set_title(title)
    ax.set_xticks([])
    ax.set_yticks([])
fig.tight_layout()
save_figure(fig, "schelling_sorting")
