"""Order parameter of the Kuramoto model against the coupling: simulations with normal frequencies, the self-consistent root, and the Lorentzian law."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_filters"))
from figstyle import *  # noqa: E402,F403

import numpy as np  # noqa: E402
from scipy.integrate import quad  # noqa: E402
from scipy.optimize import brentq  # noqa: E402
from scipy.stats import norm  # noqa: E402
from skcomplex.core.engine.runtime import simulate  # noqa: E402
from skcomplex.systems.physics.synchronization import KuramotoSystem  # noqa: E402

Kc = 2 * np.sqrt(2 / np.pi)
F = lambda r, K: K * quad(lambda x: np.cos(x) ** 2 * norm.pdf(K * r * np.sin(x)), -np.pi / 2, np.pi / 2)[0] - 1
Kgrid = np.linspace(0.5, 4.0, 141)
root = [brentq(F, 1e-9, 1.0, args=(K,)) if K > Kc else 0.0 for K in Kgrid]
Ks = np.arange(0.5, 4.01, 0.5)
sim = [float(np.asarray(simulate(KuramotoSystem(300, K=float(K), sigma=1.0, seed=181), until=60).get_values("order")).ravel()[-30:].mean()) for K in Ks]
fig, ax = plt.subplots(figsize=(6.2, 3.6))
ax.plot(Kgrid, root, color=STATEMENT, lw=1.6, label="self-consistency, normal")
ax.plot(Kgrid, np.sqrt(np.clip(1 - Kc / Kgrid, 0, None)), color=MUTED, lw=1.0, ls="--", label=r"$\sqrt{1 - K_c/K}$")
ax.plot(Ks, sim, "o", color=ACCENT, ms=5, label="300 oscillators")
ax.axvline(Kc, color=MUTED, lw=0.8, ls=":")
ax.set_xlabel(r"coupling $K$")
ax.set_ylabel(r"order parameter $r$")
ax.legend(frameon=False)
fig.tight_layout()
save_figure(fig, "kuramoto_onset")
