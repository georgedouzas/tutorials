"""Opinions of the Deffuant model over time for confidence 0.1."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_filters"))
from figstyle import *  # noqa: E402,F403

import numpy as np  # noqa: E402
from skcomplex.core.engine.runtime import simulate  # noqa: E402
from skcomplex.systems.social.opinion_dynamics import DeffuantSystem  # noqa: E402

tr = simulate(DeffuantSystem(200, confidence=0.1, random_state=1703), until=200, random_state=1703)
fig, ax = plt.subplots(figsize=(6.2, 3.6))
for f in range(0, 201, 2):
    x = np.asarray(tr.get_agents("people", f).values["opinion"])
    ax.plot(np.full(len(x), tr.times[f]), x, ",", color=ACCENT, alpha=0.6)
ax.set_xlabel(r"step $t$")
ax.set_ylabel(r"opinion $x$")
fig.tight_layout()
save_figure(fig, "deffuant_clusters")
