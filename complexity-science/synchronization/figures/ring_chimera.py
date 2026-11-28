"""Snapshot of the phases of a chimera state on a ring of 100 identical oscillators with coupling range 14."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_filters"))
from figstyle import *  # noqa: E402,F403

import numpy as np  # noqa: E402
from skcomplex.core.engine.runtime import simulate  # noqa: E402
from skcomplex.systems.physics.synchronization import NonlocalRingChimeraSystem  # noqa: E402

th = np.asarray(simulate(NonlocalRingChimeraSystem(100, R=14, alpha=1.46, seed=136), until=300).get_values("ring.theta"))[-1]
fig, ax = plt.subplots(figsize=(6.2, 3.2))
ax.plot(np.arange(100), np.angle(np.exp(1j * th)), "o", ms=3, color=ACCENT)
ax.set_xlabel(r"oscillator $i$")
ax.set_ylabel(r"phase $\varphi_i$")
fig.tight_layout()
save_figure(fig, "ring_chimera")
