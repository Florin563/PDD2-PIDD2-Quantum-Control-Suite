"""
PIDD2 Quantum Self-Regulation Suite (v2.0.0) — Simulation 3
Reproduces Article 3 & Article 4 (v2.0, DOIs: 10.5281/zenodo.25708407 & 25708442):
Chiral Double-Helix Spring geometry and Diósi–Penrose gravitational gain kappa_grav = P_P*(E_G/E_P).
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

hbar, G, c = 1.054571817e-34, 6.67430e-11, 2.99792458e8
tP = np.sqrt(hbar * G / c**5)
PP = c**5 / G

fig = plt.figure(figsize=(11, 4.7), dpi=300)

ax1 = fig.add_subplot(121, projection="3d")
z = np.linspace(0, 4 * np.pi, 400)
ax1.plot(np.cos(z), np.sin(z), z, color="#1f618d", lw=2.3, label=r"Chiral $\psi_L$ (Left-Handed)")
ax1.plot(np.cos(z + np.pi/2), np.sin(z + np.pi/2), z, color="#c0392b", lw=2.3, label=r"Chiral $\psi_R$ ($\pi/2$ Shifted)")
ax1.set_title("Double-Helix Spring Bispinor (Article 3 v2.0)", fontsize=10.5, fontweight="bold")
ax1.set_xlabel("X"); ax1.set_ylabel("Y"); ax1.set_zlabel("Propagation Z")
ax1.legend(fontsize=8)

ax2 = fig.add_subplot(122)
systems = ["Electron
(1e-15 m)", "C60
(0.5 nm)", "Nanosphere
(50 nm)", "Microsphere
(1 um)", "Dust Grain
(100 um)"]
M = np.array([9.1093837e-31, 1.20e-24, 1.15e-18, 9.20e-15, 9.20e-9])
R = np.array([1e-15, 0.5e-9, 50e-9, 1e-6, 100e-6])
d = np.array([10e-9, 100e-9, 100e-9, 1e-6, 100e-6])

E_G = []
for m, r, dx in zip(M, R, d):
    lam = dx / (2 * r)
    f = (2*lam**2 - 1.5*lam**3 + 0.2*lam**5) if lam <= 1 else (1.2 - 1/(2*lam))
    E_G.append(G * m**2 / r * f)
E_G = np.array(E_G)
kappa_grav = E_G / tP

ax2.bar(systems, kappa_grav, color=["#5dade2", "#2e86c1", "#1b4f72", "#e67e22", "#c0392b"])
ax2.set_yscale("log")
ax2.axhline(PP, color="black", ls="--", lw=1.3, label=r"Planck Power Ceiling $P_P = c^5/G pprox 3.63	imes 10^{52}$ W")
ax2.set_title(r"Gravitational Gain $\kappa_{\mathrm{grav}} = E_G / t_P$ (Article 4 v2.0)", fontsize=10.5, fontweight="bold")
ax2.set_ylabel(r"Gravitational Integrative Gain $\kappa_{\mathrm{grav}}$ (W)")
ax2.grid(True, axis="y", ls=":", alpha=0.6)
ax2.legend(fontsize=8)

plt.tight_layout()
plt.savefig("pidd2_double_helix_gravity.png", dpi=300)
print("Saved pidd2_double_helix_gravity.png")
