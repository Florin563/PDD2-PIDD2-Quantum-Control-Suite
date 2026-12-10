#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
================================================================================
PDD2 / PIDD2 Quantum Self-Regulating System — Computational Suite
Simulation 3: 3D Double-Helix Spring, Magnetic Distortion & Gravitational Collapse
================================================================================
Author: Nicolaie-Florin Dumitru (Ploiesti, Romania)
Date: December 2026
License: Apache License 2.0 (see LICENSE file for full terms)

Official Zenodo Tetralogy Registry (Prior Art & Theoretical Foundation):
- Article 1 (Foundations, Double-Slit & Quantum Eraser): DOI 10.5281/zenodo.24886521
- Article 2 (Tunneling, Semiconductors, Weak Detector & Hysteresis Resonance): DOI 10.5281/zenodo.24963495
- Article 3 (MIMO Non-Locality, Bell Entanglement, Double-Helix Spring & Dirac): DOI 10.5281/zenodo.24994722
- Article 4 (Planck Scale, [Ki] = Watt, Planck Power, Diosi-Penrose Collapse): DOI 10.5281/zenodo.25028772

Description:
Reproduces and visualizes the geometric and Planck-scale synthesis of Article 3
(DOI: 10.5281/zenodo.24994722) and Article 4 (DOI: 10.5281/zenodo.25028772):
  1. 3D Double-Helix Spring geometry (two orthogonal helical components
     shifted by pi/2, 4*pi spin-1/2 double-cover symmetry, topological linking).
  2. Transverse Lissajous cross-section: circular free-space state vs.
     asymmetric elliptical deformation in a magnetic/spin-orbit barrier.
  3. Quadratic mass scaling (M^2) of gravitational integrative gain:
         |K_{i,grav}| = P_P * (E_G / E_P)
     and collapse timescale tau_G = hbar / E_G across mass regimes from
     single electrons to macroscopic dust grains (Table 2 of Article 4).
================================================================================
"""

import numpy as np
import matplotlib.pyplot as plt


# Fundamental Physical Constants (CODATA / SI)
HBAR = 1.054571817e-34       # Reduced Planck constant [J*s]
C = 2.99792458e8             # Speed of light [m/s]
G = 6.67430e-11              # Gravitational constant [m^3/(kg*s^2)]

# Planck Scale Units (Article 4, Section 2)
T_P = np.sqrt(HBAR * G / C**5)           # Planck time ~ 5.391e-44 s
E_P = np.sqrt(HBAR * C**5 / G)           # Planck energy ~ 1.956e9 J
P_P = C**5 / G                           # Planck power ~ 3.628e52 W
AMU = 1.66053906660e-27                  # Atomic mass unit [kg]


def diosi_penrose_gain(mass_kg, radius_m, delta_x_m):
    """
    Computes Diosi-Penrose gravitational self-energy E_G, gravitational
    integrative gain |K_{i,grav}| [Watt], and objective collapse timescale
    tau_G [seconds] per Eqs. (7)-(8) of Article 4 (DOI: 10.5281/zenodo.25028772).
    """
    mass_kg = np.asarray(mass_kg, dtype=float)
    radius_m = np.asarray(radius_m, dtype=float)
    delta_x_m = np.asarray(delta_x_m, dtype=float)

    E_G = np.where(
        delta_x_m < radius_m,
        G * (mass_kg**2) * (delta_x_m**2) / (radius_m**3),
        G * (mass_kg**2) / radius_m
    )
    K_i_grav = P_P * (E_G / E_P)  # [Watt]
    tau_G = HBAR / E_G            # [seconds]
    return E_G, K_i_grav, tau_G


def generate_figures(output_prefix="pidd2_double_helix_gravity"):
    plt.rcParams.update({
        "font.family": "sans-serif",
        "font.sans-serif": ["DejaVu Sans", "Arial", "Helvetica"],
        "axes.edgecolor": "#333333",
        "axes.linewidth": 0.9,
        "grid.alpha": 0.3,
        "grid.linestyle": "--"
    })

    fig = plt.figure(figsize=(15.5, 5.6), dpi=300)
    fig.patch.set_facecolor("white")

    # --- Panel A: 3D Double-Helix Spring Model (Article 3, Section 1.2) ---
    ax1 = fig.add_subplot(1, 3, 1, projection="3d")
    phi = np.linspace(0, 4.0 * np.pi, 600)  # 4*pi = 720 deg spin-1/2 double cover
    z = phi / (4.0 * np.pi)

    # Helix 1 (Left-chiral component psi_L) and Helix 2 (Right-chiral component psi_R, shifted by pi/2)
    x1, y1 = np.cos(phi), np.sin(phi)
    x2, y2 = np.cos(phi + np.pi / 2.0), np.sin(phi + np.pi / 2.0)

    ax1.plot(x1, y1, z, color="#1b365d", linewidth=2.3, label=r"Chiral Helix $\psi_L$ ($\phi$)")
    ax1.plot(x2, y2, z, color="#d62728", linewidth=2.3, label=r"Chiral Helix $\psi_R$ ($\phi + \pi/2$)")

    # Cross-coupling elastic rungs (Zitterbewegung proportional feedback K_p = m0*c^2/hbar)
    for idx in np.linspace(0, len(phi) - 1, 24, dtype=int):
        ax1.plot([x1[idx], x2[idx]], [y1[idx], y2[idx]], [z[idx], z[idx]],
                 color="#888888", linewidth=0.75, alpha=0.65)

    ax1.set_title("A. 3D Double-Helix Spring\n(Spin 1/2: $4\\pi$ Winding & Mass Coupling)", fontsize=10.5, fontweight="bold", pad=8)
    ax1.set_xlabel("X", fontsize=8.5, labelpad=-4)
    ax1.set_ylabel("Y", fontsize=8.5, labelpad=-4)
    ax1.set_zlabel("Propagation z ($4\\pi$)", fontsize=8.5, labelpad=-4)
    ax1.tick_params(labelsize=7.5)
    ax1.view_init(elev=22, azim=-55)
    ax1.legend(loc="upper left", fontsize=7.8, frameon=True, facecolor="white", framealpha=0.9)

    # --- Panel B: Transverse Cross-Section (Free Circle vs. Magnetic Ellipse) ---
    ax2 = fig.add_subplot(1, 3, 2)
    theta = np.linspace(0, 2.0 * np.pi, 400)

    # Free space: symmetric circular Lissajous projection (K_i = 0)
    u_free = np.cos(theta)
    v_free = np.sin(theta)

    # Magnetic / spin-orbit barrier: asymmetric attenuation + phase tilt -> polarization ellipse
    rot = np.deg2rad(28.0)
    a_ell, b_ell = 1.0, 0.42
    u_raw = a_ell * np.cos(theta)
    v_raw = b_ell * np.sin(theta)
    u_mag = u_raw * np.cos(rot) - v_raw * np.sin(rot)
    v_mag = u_raw * np.sin(rot) + v_raw * np.cos(rot)

    ax2.plot(u_free, v_free, color="#1b365d", linewidth=2.4,
             label="Free Space ($K_i = 0$): Symmetric Circle")
    ax2.plot(u_mag, v_mag, color="#d62728", linestyle="--", linewidth=2.4,
             label="Magnetic Barrier: Elliptical Spin Filtering")
    ax2.fill(u_mag, v_mag, color="#d62728", alpha=0.10)

    # Error vector annotation triggering K_i
    ax2.annotate(
        "Asymmetric Phase Error\n(Triggers $K_i$ PLL)",
        xy=(u_mag[95], v_mag[95]),
        xytext=(-0.15, -1.25),
        arrowprops=dict(arrowstyle="->", color="#d62728", lw=1.3),
        fontsize=8.3, fontweight="bold", color="#b01e1e", ha="center"
    )

    ax2.axhline(0, color="#888888", linewidth=0.7)
    ax2.axvline(0, color="#888888", linewidth=0.7)
    ax2.set_aspect("equal", "box")
    ax2.set_xlim(-1.38, 1.38)
    ax2.set_ylim(-1.38, 1.38)
    ax2.set_title("B. Transverse Lissajous Slice\n(Spin Polarization & $K_i$ Activation)", fontsize=10.5, fontweight="bold", pad=8)
    ax2.set_xlabel(r"Orthogonal Component $\mathrm{Re}(\Psi)$ [a.u.]", fontsize=9.5)
    ax2.set_ylabel(r"Orthogonal Component $\mathrm{Im}(\Psi)$ [a.u.]", fontsize=9.5)
    ax2.grid(True)
    ax2.legend(loc="upper right", fontsize=7.8, frameon=True, facecolor="white", framealpha=0.92)

    # --- Panel C: Gravitational Gain |K_{i,grav}| ~ M^2 & Objective Collapse ---
    ax3 = fig.add_subplot(1, 3, 3)

    # Continuous mass sweep for silica spheres (density rho = 2200 kg/m^3, delta_x = R)
    rho_silica = 2200.0
    masses_sweep = np.logspace(-25, -8, 250)
    radii_sweep = (3.0 * masses_sweep / (4.0 * np.pi * rho_silica)) ** (1.0 / 3.0)
    _, K_grav_sweep, tau_G_sweep = diosi_penrose_gain(masses_sweep, radii_sweep, radii_sweep)

    ax3.loglog(masses_sweep, K_grav_sweep, color="#1b365d", linewidth=2.6,
               label=r"$|K_{i,\mathrm{grav}}| = P_P (E_G / E_P) \propto M^2$")

    # Benchmark points from Table 2 of Article 4
    benchmarks = [
        ("Electron", 9.11e-31, 1e-15, 1e-8, "#2ca02c"),
        (r"$C_{60}$", 1.20e-24, 3.5e-10, 1e-7, "#2ca02c"),
        ("Nanosphere\n(R=50 nm)", 1.15e-18, 50e-9, 100e-9, "#e67e22"),
        ("Microsphere\n(R=1 $\\mu$m)", 9.20e-15, 1e-6, 1e-6, "#d62728"),
        ("Dust Grain\n(R=100 $\\mu$m)", 9.20e-9, 100e-6, 100e-6, "#8b0000"),
    ]
    for name, m_b, r_b, dx_b, col in benchmarks:
        _, k_b, _ = diosi_penrose_gain(m_b, r_b, dx_b)
        ax3.scatter([m_b], [k_b], color=col, s=55, zorder=5, edgecolor="black", linewidth=0.8)
        offset_y = 2.8 if m_b < 1e-20 else 0.14
        offset_x = 1.6 if m_b < 1e-20 else 0.25
        ax3.annotate(name, xy=(m_b, k_b), xytext=(m_b * offset_x, k_b * offset_y),
                     fontsize=7.6, fontweight="bold", color=col)

    # Mesoscopic Quantum-to-Classical Crossover Band (~10^8 - 10^11 amu)
    m_cross_low = 1e8 * AMU
    m_cross_high = 1e11 * AMU
    ax3.axvspan(m_cross_low, m_cross_high, color="#e67e22", alpha=0.15,
                label="Mesoscopic Crossover ($10^8 - 10^{11}$ amu)")

    ax3.set_title("C. Gravitational Collapse Scaling\n($|K_{i,\\mathrm{grav}}|$ [Watt] vs. Mass $M$)", fontsize=10.5, fontweight="bold", pad=8)
    ax3.set_xlabel("System Mass $M$ [kg] (log scale)", fontsize=9.5)
    ax3.set_ylabel(r"Gravitational Gain $|K_{i,\mathrm{grav}}|$ [Watt]", fontsize=9.5)
    ax3.set_xlim(1e-32, 1e-7)
    ax3.set_ylim(1e-31, 1e15)
    ax3.grid(True, which="both")
    ax3.legend(loc="upper left", fontsize=7.6, frameon=True, facecolor="white", framealpha=0.92)

    fig.suptitle(
        "PIDD² Geometric & Planck-Scale Synthesis: 3D Double-Helix Spring & Gravitational Collapse (Articles 3 & 4)",
        fontsize=11.5, fontweight="bold", y=0.97
    )
    fig.text(
        0.5, 0.012,
        "Author: Nicolaie-Florin Dumitru (Ploiesti, Romania) • License: Apache 2.0 • Tetralogy DOIs: 24886521 | 24963495 | 24994722 | 25028772",
        ha="center", fontsize=8.5, color="#444444"
    )

    plt.tight_layout(rect=[0, 0.03, 1, 0.92])
    png_path = f"{output_prefix}.png"
    plt.savefig(png_path, dpi=300)
    plt.close(fig)
    print(f"[OK] Generated high-resolution figure: {png_path}")


if __name__ == "__main__":
    generate_figures("generated/pidd2_double_helix_gravity")
