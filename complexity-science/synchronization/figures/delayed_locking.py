"""Graphical solution of the locking condition of two delay-coupled oscillators for two delays."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_filters"))
from figstyle import *  # noqa: E402,F403

import numpy as np  # noqa: E402

W = np.linspace(0.0, 1.6, 2001)
fig, ax = plt.subplots(figsize=(6.2, 3.4))
ax.plot(W, W, color=INK, lw=1.2, label=r"$\Omega$")
for T, color in ((1.0, ACCENT), (6.0, STATEMENT)):
    ax.plot(W, 1 - 0.9 * np.sin(W * T), color=color, lw=1.4, label=rf"$1 - 0.9\sin({T:g}\Omega)$")
ax.set_xlabel(r"locking frequency $\Omega$")
ax.legend(frameon=False)
fig.tight_layout()
save_figure(fig, "delayed_locking")
