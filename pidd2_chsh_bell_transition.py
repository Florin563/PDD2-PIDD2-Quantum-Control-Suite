#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
================================================================================
PDD2 / PIDD2 Quantum Self-Regulating System — Computational Suite
Simulation 2: Continuous CHSH-Bell Transition via Weak Detectors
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
Reproduces and illustrates Section 3.3 of Article 3 (DOI: 10.5281/zenodo.24994722)
and Section 4.1 of Article 2 (DOI: 10.5281/zenodo.24963495).
Models a MIMO entangled spin-singlet pair subject to a tunable weak detector
on arm A with integrative gain K_i in [0, inf) and interaction transit time dt.
Computes:
  1. Phase-locking efficiency eta(K_i) = 1 - exp(-|K_i| * dt / hbar)
  2. Continuous CHSH-Bell correlation parameter:
         S_CHSH(K_i) = 2 * sqrt(1 + eta(K_i)^2)
     smoothly bridging the Classical Bell Bound (S = 2) and the Quantum
     Tsirelson Bound (S = 2*sqrt(2) ~= 2.828) without violating Gisin's
     no-signaling condition (50%-50% local marginal invariance).
================================================================================
"""

import numpy as np
import matplotlib.pyplot as plt


def phase_locking_efficiency(xi):
    """
    Computes Phase-Locked Loop (PLL) attractor locking efficiency eta(xi)
    as a function of dimensionless integrative action xi = |K_i| * dt / hbar.
    """
    return 1.0 - np.exp(-xi)


def chsh_bell_parameter(eta):
    """
    Computes the continuous CHSH-Bell parameter S_CHSH(K_i) = 2 * sqrt(1 + eta^2)
    derived in Article 3, Section 3.3 (DOI: 10.5281/zenodo.24994722).
    """
    return 2.0 * np.sqrt(1.0 + eta ** 2)


def bell_correlation_curve(theta_diff, eta):
    """
    Effective Bell correlation E_eff(theta_A - theta_B) = -eta * cos(theta_A - theta_B)
    ranging from uncoupled/classical threshold to full quantum singlet correlation.
    """
    return -eta * np.cos(theta_diff)


def generate_figures(output_prefix="pidd2_chsh_bell_transition"):
    plt.rcParams.update({
        "font.family": "sans-serif",
        "font.sans-serif": ["DejaVu Sans", "Arial", "Helvetica"],
        "axes.edgecolor": "#333333",
        "axes.linewidth": 0.9,
        "grid.alpha": 0.3,
        "grid.linestyle": "--"
    })

    # Dimensionless integrative coupling xi = |K_i| * dt / hbar
    xi = np.linspace(0.0, 5.0, 500)
    eta = phase_locking_efficiency(xi)
    S_chsh = chsh_bell_parameter(eta)

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13.5, 5.8), dpi=300)
    fig.patch.set_facecolor("white")

    # --- Panel A: Continuous CHSH-Bell Transition S(K_i) ---
    ax1.plot(xi, S_chsh, color="#1b365d", linewidth=2.8,
             label=r"$S_{\mathrm{CHSH}}(K_i) = 2\sqrt{1 + \eta^2(K_i)}$")

    # Classical and Tsirelson bounds
    ax1.axhline(2.0, color="#555555", linestyle="--", linewidth=1.4,
                label=r"Classical Bell Bound ($S = 2.000$)")
    ax1.axhline(2.0 * np.sqrt(2.0), color="#d62728", linestyle="--", linewidth=1.4,
                label=r"Quantum Tsirelson Bound ($S = 2\sqrt{2} \approx 2.828$)")

    # Shaded Quantum Steering / Non-Local Violation Zone
    ax1.fill_between(xi, 2.0, S_chsh, color="#2b5c8f", alpha=0.14,
                     label="Quantum Steering & Bell Violation Regime")

    # Benchmark operating points
    benchmarks = [
        (0.0, "Unitary Free Flight\n($K_i = 0, S = 2.00$)", "#555555", (0.35, 2.06)),
        (0.7, "Weak Detector Steering\n($\\eta \\approx 0.50, S \\approx 2.24$)", "#e67e22", (1.25, 2.22)),
        (3.5, "Strong PLL Attractor Lock\n($\\eta \\to 1, S \\to 2\\sqrt{2}$)", "#d62728", (2.35, 2.66)),
    ]
    for x_pt, text_lbl, col, text_pos in benchmarks:
        y_pt = chsh_bell_parameter(phase_locking_efficiency(x_pt))
        ax1.scatter([x_pt], [y_pt], color=col, s=65, zorder=5, edgecolor="black", linewidth=0.8)
        ax1.annotate(
            text_lbl,
            xy=(x_pt, y_pt),
            xytext=text_pos,
            arrowprops=dict(arrowstyle="->", color=col, lw=1.2),
            fontsize=8.5, fontweight="bold", color=col
        )

    ax1.set_title("A. Continuous CHSH-Bell Transition via Weak Detector Gain", fontsize=11.5, fontweight="bold", pad=10)
    ax1.set_xlabel(r"Dimensionless Integrative Coupling $\xi = |K_i|\Delta t / \hbar$", fontsize=10.5)
    ax1.set_ylabel(r"CHSH Correlation Parameter $S_{\mathrm{CHSH}}(K_i)$", fontsize=10.5)
    ax1.set_xlim(0, 5.0)
    ax1.set_ylim(1.9, 2.95)
    ax1.grid(True)
    ax1.legend(loc="lower right", fontsize=8.3, frameon=True, facecolor="white", framealpha=0.92)

    # --- Panel B: Angular Bell Correlation & Gisin No-Signaling Invariance ---
    theta_deg = np.linspace(0, 180, 360)
    theta_rad = np.deg2rad(theta_deg)

    eta_levels = [
        (0.25, r"Weak Coupling ($\eta = 0.25, S = 2.06$)", "#2ca02c", "-."),
        (0.65, r"Intermediate Steering ($\eta = 0.65, S = 2.39$)", "#e67e22", "--"),
        (1.00, r"Full PLL Singlet Lock ($\eta = 1.00, S = 2.83$)", "#1b365d", "-"),
    ]
    for e_val, lbl, col, ls in eta_levels:
        ax2.plot(theta_deg, bell_correlation_curve(theta_rad, e_val),
                 color=col, linestyle=ls, linewidth=2.3, label=lbl)

    # Local marginal probability line (Gisin No-Signaling theorem)
    ax2.axhline(0.0, color="#888888", linewidth=1.0)
    ax2.text(90, 0.08, "Local Marginal at B: $\\langle \\sigma_B \\rangle = 0$ (50% / 50% — Gisin No-Signaling Preserved)",
             ha="center", fontsize=8.4, style="italic", color="#333333",
             bbox=dict(boxstyle="round,pad=0.25", facecolor="#f7f9fc", edgecolor="#cccccc"))

    # Highlight CHSH optimal angles (22.5 deg and 67.5 deg)
    for ang in [22.5, 67.5, 112.5, 157.5]:
        ax2.axvline(ang, color="#d62728", linestyle=":", alpha=0.45, linewidth=1.0)
    ax2.text(22.5, -0.96, r"$22.5^\circ$", color="#b01e1e", fontsize=8, ha="center")
    ax2.text(67.5, -0.96, r"$67.5^\circ$", color="#b01e1e", fontsize=8, ha="center")

    ax2.set_title("B. Coupled MIMO Phase Correlation $E(\\theta_A - \\theta_B)$", fontsize=11.5, fontweight="bold", pad=10)
    ax2.set_xlabel(r"Relative Analyzer Angle $|\theta_A - \theta_B|$ [degrees]", fontsize=10.5)
    ax2.set_ylabel(r"Joint Spin Correlation $E(\theta_A, \theta_B)$", fontsize=10.5)
    ax2.set_xlim(0, 180)
    ax2.set_ylim(-1.12, 1.12)
    ax2.grid(True)
    ax2.legend(loc="upper left", fontsize=8.3, frameon=True, facecolor="white", framealpha=0.92)

    fig.suptitle(
        "PIDD² MIMO Quantum Control: Continuous CHSH-Bell Transition & Past Light-Cone Memory (Article 3, DOI: 10.5281/zenodo.24994722)",
        fontsize=11.5, fontweight="bold", y=0.97
    )
    fig.text(
        0.5, 0.012,
        "Author: Nicolaie-Florin Dumitru (Ploiesti, Romania) • License: Apache 2.0 • Tetralogy DOIs: 24886521 | 24963495 | 24994722 | 25028772",
        ha="center", fontsize=8.5, color="#444444"
    )

    plt.tight_layout(rect=[0, 0.03, 1, 0.93])
    png_path = f"{output_prefix}.png"
    plt.savefig(png_path, dpi=300)
    plt.close(fig)
    print(f"[OK] Generated high-resolution figure: {png_path}")


if __name__ == "__main__":
    generate_figures("generated/pidd2_chsh_bell_transition")
