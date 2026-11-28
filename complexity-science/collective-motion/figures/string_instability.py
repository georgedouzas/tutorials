"""Amplification of a speed oscillation from one car to the next in Gros's delayed linear car-following model."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_filters"))
from figstyle import *  # noqa: E402,F403

import numpy as np  # noqa: E402
from skcomplex.core.engine.runtime import simulate  # noqa: E402
from skcomplex.systems.engineering.traffic import DelayedCarFollowingSystem  # noqa: E402

lam = 1.0
omega = np.linspace(0.02, 3.0, 300)
fig, ax = plt.subplots(figsize=(6.2, 3.6))
for T, color in ((0.3, ACCENT), (0.5, EXAMPLE), (1.0, STATEMENT)):
    ratio = lam / np.abs(lam + 1j * omega * np.exp(1j * omega * T))
    ax.plot(omega, ratio, lw=1.4, color=color, label=f"$T = {T}$")
    for w in (0.25, 0.75, 1.5):
        tr = simulate(DelayedCarFollowingSystem(4, reaction=lam, T=T, omega=w, amplitude=0.05), until=300, dt=0.01)
        a = [np.ptp(np.asarray(tr.get_values(f"car_{j}.v"))[-int(2 * np.pi / w / 0.01) * 2:]) for j in (2, 3)]
        ax.plot(w, a[1] / a[0], "o", ms=4, color=color)
ax.axhline(1.0, lw=0.8, ls=":", color=MUTED)
ax.set_xlabel(r"frequency $\omega$ of the lead car")
ax.set_ylabel(r"amplitude ratio $|a_{j+1}/a_j|$")
ax.legend(frameon=False)
fig.tight_layout()
save_figure(fig, "string_instability")
