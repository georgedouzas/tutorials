"""Mean number of local maxima of NK landscapes with N = 12 against K."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_filters"))
from figstyle import *  # noqa: E402,F403

import numpy as np  # noqa: E402

# Fallback to NumPy: the package's NKLandscapeSystem does not expose its landscape or the
# fitness of a genotype (scikit-complexity #116).


def nk_landscape(N, K, seed):
    rng = np.random.default_rng(seed)
    nbrs = [np.r_[i, rng.choice(np.delete(np.arange(N), i), K, replace=False)] for i in range(N)]
    tables = rng.random((N, 2 ** (K + 1)))
    s = (np.arange(2 ** N)[:, None] >> np.arange(N)) & 1
    F = np.zeros(2 ** N)
    for i in range(N):
        F += tables[i, (s[:, nbrs[i]] * (1 << np.arange(K + 1))).sum(1)]
    return F / N


N = 12
g = np.arange(2 ** N)
Ks = np.arange(N)
counts = [np.mean([np.all([F > F[g ^ (1 << i)] for i in range(N)], axis=0).sum() for F in (nk_landscape(N, K, s) for s in range(6))]) for K in Ks]
fig, ax = plt.subplots(figsize=(6.2, 3.4))
ax.plot(Ks, counts, "o-", ms=4, lw=1.2, color=ACCENT)
ax.axhline(2 ** N / (N + 1), ls="--", lw=1.0, color=STATEMENT)
ax.axhline(1, ls=":", lw=1.0, color=MUTED)
ax.set_yscale("log")
ax.set_xlabel(r"epistasis $K$")
ax.set_ylabel("local maxima")
fig.tight_layout()
save_figure(fig, "nk_maxima")
