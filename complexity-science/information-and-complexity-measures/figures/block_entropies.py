"""Block entropies of four binary sources with the asymptotes of the two Markov-type sources."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_filters"))
from figstyle import *  # noqa: E402,F403

import numpy as np  # noqa: E402
from skcomplex.core.analysis import entropy  # noqa: E402
from skcomplex.core.engine.runtime import simulate  # noqa: E402
from skcomplex.systems.mathematics.stochastic_processes import HiddenMarkovSourceSystem, MarkovSourceSystem  # noqa: E402

M = 10
golden = np.ravel(simulate(MarkovSourceSystem(((0.0, 1.0), (0.5, 0.5))), until=100000, dt=1, random_state=1960).get_values("source.symbol"))
even_sys = HiddenMarkovSourceSystem(((0.5, 0.5, 0.0), (0.0, 0.0, 1.0), (0.5, 0.5, 0.0)), ((0.0, 1.0), (1.0, 0.0), (1.0, 0.0)))
even = np.ravel(simulate(even_sys, until=100000, dt=1, random_state=1961).get_values("source.symbol"))
coin = np.random.default_rng(1962).integers(2, size=100000)
crystal = np.arange(100000) % 2
m = np.arange(M + 1)
fig, ax = plt.subplots(figsize=(6.2, 3.6))
for x, name, col in ((coin, "coin tosses", MUTED), (even, "even process", STATEMENT), (golden, "no two zeros", ACCENT), (crystal, "crystal 0101...", EXAMPLE)):
    ax.plot(m, np.ravel(entropy(x, kind="block", dimension=M).entropy), "o-", ms=3.5, lw=1.2, color=col, label=name)
H13 = -(1 / 3) * np.log2(1 / 3) - (2 / 3) * np.log2(2 / 3)
ax.plot(m, np.log2(3) - 4 / 3 + 2 * m / 3, "--", lw=1, color=ACCENT)
ax.plot(m, H13 + 2 * m / 3, "--", lw=1, color=STATEMENT)
ax.set_xlabel(r"block length $m$")
ax.set_ylabel(r"block entropy $S_m$ (bits)")
ax.set_ylim(0, 8.5)
ax.legend(frameon=False, loc="upper left")
fig.tight_layout()
save_figure(fig, "block_entropies")
