"""O-information and S-information along Jensen's mixtures from copy through independence to exclusive or."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_filters"))
from figstyle import *  # noqa: E402,F403

import numpy as np  # noqa: E402
from skcomplex.core.analysis import information  # noqa: E402

states = np.array([[a, b, c] for a in range(2) for b in range(2) for c in range(2)])
indp = np.full(8, 1 / 8)
copy = np.array([0.5, 0, 0, 0, 0, 0, 0, 0.5])
xor = np.array([0.25, 0, 0, 0.25, 0, 0.25, 0.25, 0])
alphas = np.linspace(0, 2, 41)
om, si = [], []
for a in alphas:
    p = (1 - a) * copy + a * indp if a <= 1 else (2 - a) * indp + (a - 1) * xor
    d = np.repeat(states, np.round(p * 40000).astype(int), axis=0)
    om.append(float(information(d, kind="o-information").information))
    si.append(float(information(d, kind="total-correlation").information + information(d, kind="dual-total-correlation").information))
fig, ax = plt.subplots(figsize=(6.2, 3.4))
ax.axhline(0, color=GRID, lw=0.8)
ax.plot(alphas, si, color=ACCENT, lw=1.5, label=r"$\Sigma$ (structure)")
ax.plot(alphas, om, color=STATEMENT, lw=1.5, label=r"$\Omega$ (redundancy minus synergy)")
ax.set_xticks([0, 1, 2], ["copy", "independent", "exclusive or"])
ax.set_xlabel(r"mixing parameter $\alpha$")
ax.set_ylabel("bits")
ax.legend(frameon=False)
fig.tight_layout()
save_figure(fig, "o_information")
