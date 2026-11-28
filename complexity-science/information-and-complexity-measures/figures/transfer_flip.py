"""Transfer entropy of a driven binary series in both directions against the flip probability."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_filters"))
from figstyle import *  # noqa: E402,F403

import numpy as np  # noqa: E402
from skcomplex.core.analysis import information  # noqa: E402

rng = np.random.default_rng(1963)
x = rng.integers(2, size=30000)
eps = np.linspace(0.0, 0.5, 21)
fwd, back = [], []
for e in eps:
    y = np.roll(x, 1) ^ (rng.random(30000) < e)
    te = information(np.column_stack([x, y]), kind="transfer").information
    fwd.append(te[0, 1])
    back.append(te[1, 0])
e = np.linspace(1e-6, 0.5, 400)
fig, ax = plt.subplots(figsize=(6.2, 3.4))
ax.plot(e, 1 + e * np.log2(e) + (1 - e) * np.log2(1 - e), color=INK, lw=1, label=r"$1 - H(\varepsilon)$")
ax.plot(eps, fwd, "o", ms=4, color=ACCENT, label=r"$T_{X \to Y}$")
ax.plot(eps, back, "s", ms=4, color=STATEMENT, label=r"$T_{Y \to X}$")
ax.set_xlabel(r"flip probability $\varepsilon$")
ax.set_ylabel("transfer entropy (bits)")
ax.legend(frameon=False)
fig.tight_layout()
save_figure(fig, "transfer_flip")
