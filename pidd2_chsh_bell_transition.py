"""
PIDD2 Quantum Self-Regulation Suite (v2.0.0) — Simulation 2
Reproduces Article 3 (v2.0, DOI: 10.5281/zenodo.25708407), Section 3.3:
CHSH parameter S(eta) = 2*sqrt(2)*eta under partial (weak) measurement sharpness eta in [0, 1].
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

eta = np.linspace(0.0, 1.0, 300)
S_chsh = 2.0 * np.sqrt(2.0) * eta
eta_crit = 1.0 / np.sqrt(2.0)

fig, ax = plt.subplots(figsize=(7.5, 4.6), dpi=300)
ax.plot(eta, S_chsh, color="#154360", lw=2.6, label=r"$S_{\mathrm{CHSH}}(\eta) = 2\sqrt{2}\,\eta$ (Partial Measurement)")
ax.axhline(2.0, color="#c0392b", ls="--", lw=1.6, label="Local Hidden-Variable Bell Bound ($S = 2$)")
ax.axhline(2.0 * np.sqrt(2.0), color="#1e8449", ls=":", lw=1.6, label=r"Tsirelson Quantum Bound ($2\sqrt{2} pprox 2.828$)")
ax.axvline(eta_crit, color="#7f8c8d", ls="-.", lw=1.3, label=r"Violation Threshold $\eta = 1/\sqrt{2} pprox 0.707$")
ax.fill_between(eta, 2.0, S_chsh, where=(S_chsh >= 2.0), color="#2ecc71", alpha=0.18, label="Non-Local Bell Violation Zone")

ax.set_title("CHSH–Bell Correlation under Partial Measurements (Article 3 v2.0)", fontsize=11, fontweight="bold")
ax.set_xlabel(r"Measurement Sharpness $\eta \in [0, 1]$")
ax.set_ylabel(r"CHSH Correlation Parameter $S_{\mathrm{CHSH}}$")
ax.set_xlim(0, 1)
ax.set_ylim(0, 3.05)
ax.grid(True, ls=":", alpha=0.6)
ax.legend(loc="upper left", fontsize=8.5)

plt.tight_layout()
plt.savefig("pidd2_chsh_bell_transition.png", dpi=300)
print("Saved pidd2_chsh_bell_transition.png")
