"""Survival function of relative wealth in the Bouchaud-Mezard model against the inverse gamma law."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_filters"))
from figstyle import *  # noqa: E402,F403

import numpy as np  # noqa: E402
from scipy.stats import invgamma  # noqa: E402
from skcomplex.core.engine.runtime import simulate  # noqa: E402
from skcomplex.systems.economics.finance import BouchaudMezardWealthSystem  # noqa: E402

W = np.asarray(simulate(BouchaudMezardWealthSystem(500, J=0.5, sigma=1.0), until=40, random_state=1405).get_values("agents.W"))
w = np.sort((W[-100:] / W[-100:].mean(axis=1, keepdims=True)).ravel())
surv = 1 - np.arange(len(w)) / len(w)
x = np.logspace(-1, 1.5, 200)
fig, ax = plt.subplots(figsize=(6.2, 3.6))
ax.loglog(w, surv, color=ACCENT, lw=1.4, label="500 agents")
ax.loglog(x, invgamma(2.0, scale=1.0).sf(x), color=STATEMENT, lw=1.2, ls="--", label=r"inverse gamma, $\mu = 2$")
ax.set_xlabel(r"relative wealth $w$")
ax.set_ylabel(r"$P(w' > w)$")
ax.legend(frameon=False)
fig.tight_layout()
save_figure(fig, "pareto_tail")
