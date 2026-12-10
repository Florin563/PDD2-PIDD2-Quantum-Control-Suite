#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
================================================================================
PDD2 / PIDD2 Quantum Self-Regulating System — Computational Suite
Simulation 1: Non-Markovian Memory Hysteresis Resonance (omega * tau_m = 1)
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
Reproduces and extends Section 5.2 of Article 2 (DOI: 10.5281/zenodo.24963495).
Computes the causal exponential memory integral:
    I(t) = integral_0^t exp(-(t - tau)/tau_m) * V(tau) d(tau)
under periodic modulation V(t) = V0 + dV * sin(omega * t) across dimensionless
frequency regimes omega * tau_m in [0.03, 10.0], demonstrating:
  1. Hysteresis loops (Steady-State Memory Response vs. Drive Modulation)
  2. Sharp ~10x amplification of hysteresis loop area at resonance omega * tau_m = 1
     (Qubit Decoherence Danger Zone vs. Ultrafast Low-Pass Safe Zone)
================================================================================
"""

import numpy as np
import matplotlib.pyplot as plt


def compute_hysteresis_metrics(omega_tau_list, tau_m=1.0, V0=1.0, dV=1.0,
                               n_cycles=8, pts_per_cycle=400):
    """
    Computes steady-state causal memory integral response and hysteresis loop
    area for a range of dimensionless frequencies (omega * tau_m).
    """
    results = []
    for wt in omega_tau_list:
        omega = wt / tau_m
        T = 2.0 * np.pi / omega
        t = np.linspace(0.0, n_cycles * T, n_cycles * pts_per_cycle)
        dt = t[1] - t[0]

        V = V0 + dV * np.sin(omega * t)

        # Exact recursive causal exponential filter integration (O(N), zero drift)
        alpha = np.exp(-dt / tau_m)
        I_mem = np.zeros_like(t)
        for k in range(1, len(t)):
            I_mem[k] = alpha * I_mem[k - 1] + tau_m * (1.0 - alpha) * 0.5 * (V[k] + V[k - 1])

        # Extract final steady-state cycle
        sl = slice(-pts_per_cycle, None)
        V_ss = V[sl]
        I_ss = I_mem[sl]
        t_ss = t[sl]

        # Normalized zero-mean oscillatory components for clean hysteresis loop
        V_osc = V_ss - V0
        I_osc = I_ss - np.mean(I_ss)

        # Enclosed hysteresis loop area via Shoelace formula: |integral I_osc dV_osc|
        area = 0.5 * np.abs(np.dot(V_osc, np.roll(I_osc, -1)) - np.dot(I_osc, np.roll(V_osc, -1)))

        # Phase lag between drive V_osc and memory response I_osc
        phase_lag_rad = np.arctan(wt)

        results.append({
            "omega_tau": wt,
            "t_norm": (t_ss - t_ss[0]) / T,
            "V_osc": V_osc,
            "I_osc": I_osc,
            "area": area,
            "phase_lag_rad": phase_lag_rad
        })
    return results


def generate_figures(output_prefix="pidd2_hysteresis_resonance"):
    plt.rcParams.update({
        "font.family": "sans-serif",
        "font.sans-serif": ["DejaVu Sans", "Arial", "Helvetica"],
        "axes.edgecolor": "#333333",
        "axes.linewidth": 0.9,
        "grid.alpha": 0.3,
        "grid.linestyle": "--"
    })

    # Sweep across dimensionless frequency omega * tau_m
    wt_grid = np.logspace(-1.5, 1.0, 120)
    sweep_data = compute_hysteresis_metrics(wt_grid, tau_m=1.0, V0=1.0, dV=1.0)
    wt_vals = np.array([d["omega_tau"] for d in sweep_data])
    areas = np.array([d["area"] for d in sweep_data])

    # Three benchmark regimes from Article 2, Section 5.2
    regimes = [0.05, 1.00, 5.00]
    regime_data = compute_hysteresis_metrics(regimes, tau_m=1.0, V0=1.0, dV=1.0)

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13.5, 5.8), dpi=300)
    fig.patch.set_facecolor("white")

    # --- Panel A: Hysteresis Loops I_osc vs V_osc ---
    colors = ["#2b5c8f", "#d62728", "#2ca02c"]
    labels = [
        r"Slow (Quasi-static): $\omega \cdot \tau_m = 0.05$ (Area = {:.2f})".format(regime_data[0]["area"]),
        r"RESONANCE PEAK: $\omega \cdot \tau_m = 1.00$ (Area = {:.2f}, MAX)".format(regime_data[1]["area"]),
        r"Ultrafast Filter: $\omega \cdot \tau_m = 5.00$ (Area = {:.2f})".format(regime_data[2]["area"]),
    ]
    styles = ["--", "-", "-."]
    widths = [2.0, 2.8, 2.2]

    for d, col, lab, ls, lw in zip(regime_data, colors, labels, styles, widths):
        ax1.plot(d["V_osc"], d["I_osc"], color=col, linestyle=ls, linewidth=lw, label=lab)
        if d["omega_tau"] == 1.0:
            ax1.fill(d["V_osc"], d["I_osc"], color="#d62728", alpha=0.12)

    ax1.axhline(0, color="#888888", linewidth=0.7)
    ax1.axvline(0, color="#888888", linewidth=0.7)
    ax1.set_title("A. Causal Memory Hysteresis Loops (Drive vs. Integrator)", fontsize=11.5, fontweight="bold", pad=10)
    ax1.set_xlabel(r"Periodic Drive Modulation $\Delta V(t)$ [a.u.]", fontsize=10.5)
    ax1.set_ylabel(r"Oscillatory Memory State $\Delta I(t)$ [a.u.]", fontsize=10.5)
    ax1.grid(True)
    ax1.legend(loc="upper left", fontsize=8.8, frameon=True, facecolor="white", framealpha=0.92)

    # --- Panel B: Resonance Curve & Qubit Engineering Zones ---
    ax2.semilogx(wt_vals, areas, color="#1b365d", linewidth=2.6, label=r"Hysteresis Loop Area $A(\omega \tau_m)$")

    # Highlight Danger Zone (Resonance) and Safe Zone (Ultrafast Low-Pass)
    ax2.axvspan(0.45, 2.2, color="#d62728", alpha=0.12, label=r"Danger Zone: Memory Resonance ($\omega \tau_m \approx 1$)")
    ax2.axvspan(3.0, 10.0, color="#2ca02c", alpha=0.12, label=r"Safe Zone: Ultrafast Low-Pass ($\omega \tau_m \gg 1$)")

    # Plot benchmark points
    for d, col in zip(regime_data, colors):
        ax2.scatter([d["omega_tau"]], [d["area"]], color=col, s=65, zorder=5, edgecolor="black", linewidth=0.8)

    peak_area = regime_data[1]["area"]
    ax2.annotate(
        f"Peak Hysteresis\n($\\omega\\tau_m = 1.0$, Area = {peak_area:.2f})",
        xy=(1.0, peak_area),
        xytext=(1.35, peak_area * 0.88),
        arrowprops=dict(arrowstyle="->", color="#d62728", lw=1.3),
        fontsize=9, fontweight="bold", color="#b01e1e"
    )

    ax2.set_title("B. Hysteresis Resonance & Qubit Coherence Operating Zones", fontsize=11.5, fontweight="bold", pad=10)
    ax2.set_xlabel(r"Dimensionless Frequency $\omega \cdot \tau_m$ (log scale)", fontsize=10.5)
    ax2.set_ylabel("Enclosed Hysteresis Loop Area [a.u.]", fontsize=10.5)
    ax2.set_xlim(wt_grid[0], wt_grid[-1])
    ax2.set_ylim(0, max(areas) * 1.20)
    ax2.grid(True, which="both")
    ax2.legend(loc="lower left", fontsize=8.5, frameon=True, facecolor="white", framealpha=0.92)

    fig.suptitle(
        "PIDD² Quantum Self-Regulating System: Non-Markovian Memory Resonance (Article 2, DOI: 10.5281/zenodo.24963495)",
        fontsize=12.0, fontweight="bold", y=0.97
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
    generate_figures("generated/pidd2_hysteresis_resonance")
