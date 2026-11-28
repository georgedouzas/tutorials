"""Delay plots of the Lorenz x for a small, a well-chosen and a large delay."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_filters"))
from figstyle import *  # noqa: E402,F403

import numpy as np  # noqa: E402
from skcomplex.core.engine.runtime import simulate  # noqa: E402
from skcomplex.systems.mathematics.dynamical_systems import LorenzSystem  # noqa: E402

x = np.ravel(simulate(LorenzSystem(), until=100, dt=0.01).get_values("lorenz.x"))[2000:]
fig, axes = plt.subplots(1, 3, figsize=(7.2, 2.6), sharex=True, sharey=True)
for ax, tau in zip(axes, (2, 17, 120)):
    ax.plot(x[:-tau], x[tau:], lw=0.3, color=ACCENT)
    ax.set_title(rf"$\tau = {tau}$")
    ax.set_xlabel(r"$w_n$")
axes[0].set_ylabel(r"$w_{n+\tau}$")
fig.tight_layout()
save_figure(fig, "delay_choice")
