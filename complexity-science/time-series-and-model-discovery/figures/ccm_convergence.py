"""Cross-map skills against library size for a drive and its response."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_filters"))
from figstyle import *  # noqa: E402,F403

import numpy as np  # noqa: E402
from scipy.spatial import cKDTree  # noqa: E402
from skcomplex.core.analysis import embedding  # noqa: E402
from skcomplex.core.engine.runtime import simulate  # noqa: E402
from skcomplex.systems.physics.synchronization import RosslerDrivenLorenzSystem  # noqa: E402


def ccm(x, y, d, tau, L, w=10):
    v = np.asarray(embedding(x, kind="delay", delay=tau, dimension=d).points)[:L]
    yy = y[(d - 1) * tau:][:len(v)]
    dist, idx = cKDTree(v).query(v, k=d + 2 * w + 2)
    psi = np.empty(len(v))
    for i in range(len(v)):
        ok = np.abs(idx[i] - i) > w
        dd, jj = dist[i][ok][:d + 1], idx[i][ok][:d + 1]
        u = np.exp(-dd / max(dd[0], 1e-12))
        psi[i] = np.dot(u / u.sum(), yy[jj])
    return float(np.corrcoef(psi, yy)[0, 1])


Ls = [200, 400, 800, 1600, 3200, 6400, 9000]
fig, ax = plt.subplots(figsize=(6.2, 3.4))
for k, ls in ((2.0, "-"), (10.0, "--")):
    run = simulate(RosslerDrivenLorenzSystem(k, auxiliary=False), until=500, dt=0.05)
    drive, resp = np.ravel(run.get_values("drive.x2"))[400:], np.ravel(run.get_values("response.y"))[400:]
    ax.plot(Ls, [ccm(resp, drive, 3, 3, L) for L in Ls], ls, marker="o", ms=3, color=ACCENT, label=rf"response estimates drive, $k = {k:g}$")
    ax.plot(Ls, [ccm(drive, resp, 3, 6, L) for L in Ls], ls, marker="s", ms=3, color=STATEMENT, label=rf"drive estimates response, $k = {k:g}$")
ax.set_xscale("log")
ax.set_xlabel(r"library size $N_s$")
ax.set_ylabel("cross-map skill")
ax.legend(frameon=False, fontsize=8, loc="center right", bbox_to_anchor=(1.0, 0.45))
fig.tight_layout()
save_figure(fig, "ccm_convergence")
