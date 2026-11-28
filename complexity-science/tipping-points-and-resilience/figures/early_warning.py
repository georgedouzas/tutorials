"""A ramped stochastic fold before it tips, with its rolling variance and lag-one autocorrelation."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_filters"))
from figstyle import *  # noqa: E402,F403

import numpy as np  # noqa: E402
from skcomplex.core.engine.runtime import simulate  # noqa: E402
from skcomplex.systems.physics.climate import RampedStochasticFoldSystem, early_warning  # noqa: E402

tr = simulate(RampedStochasticFoldSystem(rate=0.001, sigma=0.02), until=1500.0, dt=1.0, random_state=1)
x, t = np.asarray(tr.get_values("system.x")), np.asarray(tr.times)
tip = int(np.argmax(x > 0))
ew = early_warning(x[:tip - 50], window=200)
fig, axes = plt.subplots(3, 1, figsize=(6.2, 5.4), sharex=True)
axes[0].plot(t, x, lw=0.8, color=INK)
axes[0].axvline(t[tip], color=STATEMENT, lw=0.8)
axes[0].set_ylabel(r"$x$")
tt = t[:tip - 50]
axes[1].plot(tt, np.asarray(ew.variance)[0], lw=1.2, color=ACCENT)
axes[1].set_ylabel("variance")
axes[2].plot(tt, np.asarray(ew.autocorrelation)[0], lw=1.2, color=EXAMPLE)
axes[2].set_ylabel("lag-one autocorr.")
axes[2].set_xlabel(r"time $t$")
fig.tight_layout()
save_figure(fig, "early_warning")
