"""
PDD2 / PIDD2 Quantum Self-Regulating System — Simulation 1 (v2.0.0)
Non-Markovian Memory Response at omega * tau_m = 1 (Article 2, Section 5.2, DOI: 10.5281/zenodo.25708328)
Author: Nicolaie-Florin Dumitru (Ploiesti, Romania)
License: Apache-2.0
"""
import numpy as np
import matplotlib.pyplot as plt

def run_hysteresis_simulation():
    tau_m = 1.0
    kappa = 0.8
    dV = 1.0
    wt_grid = np.logspace(-1.5, 1.3, 400)
    phase_lag = np.arctan(wt_grid)
    amplitude = kappa / np.sqrt(1.0 + wt_grid**2)
    loop_area = kappa * np.pi * (dV**2) * tau_m * wt_grid / (1.0 + wt_grid**2)

    print("omega*tau_m | Phase Lag (rad) | Amplitude | Loop Area (a.u.)")
    for wt in (0.05, 1.0, 5.0):
        lag = np.arctan(wt)
        amp = kappa / np.sqrt(1.0 + wt**2)
        area = kappa * np.pi * (dV**2) * tau_m * wt / (1.0 + wt**2)
        print(f"{wt:11.2f} | {lag:15.3f} | {amp:9.2f} | {area:16.2f}")

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4.6), dpi=300)
    ax1.semilogx(wt_grid, loop_area, color='#b91c1c', lw=2.5, label='Hysteresis Loop Area (Debye Peak)')
    ax1.axvline(1.0, color='#111827', ls='--', lw=1.2, label='Resonance ω·τ_m = 1')
    ax1.scatter([0.05, 1.0, 5.0],
                [kappa * np.pi * w / (1.0 + w**2) for w in (0.05, 1.0, 5.0)],
                color='#1e3a8a', zorder=5, s=45)
    ax1.set_title('Debye-Type Memory Loop Area vs. ω·τ_m', fontsize=11, fontweight='bold')
    ax1.set_xlabel('Normalized Frequency ω·τ_m (log scale)', fontsize=10)
    ax1.set_ylabel('Hysteresis Loop Area (a.u.)', fontsize=10)
    ax1.grid(True, which='both', ls=':', alpha=0.6)
    ax1.legend(fontsize=8.5)

    ax2.semilogx(wt_grid, phase_lag, color='#1d4ed8', lw=2.3, label='Phase Lag arctan(ω·τ_m) [rad]')
    ax2.semilogx(wt_grid, amplitude, color='#047857', lw=2.3, ls='-.', label='Response Amplitude κ / √(1+(ω·τ_m)²)')
    ax2.axvline(1.0, color='#111827', ls='--', lw=1.2)
    ax2.set_title('Phase Lag & Response Amplitude (Art. 2 v2)', fontsize=11, fontweight='bold')
    ax2.set_xlabel('Normalized Frequency ω·τ_m (log scale)', fontsize=10)
    ax2.set_ylabel('Magnitude (rad / a.u.)', fontsize=10)
    ax2.grid(True, which='both', ls=':', alpha=0.6)
    ax2.legend(fontsize=8.5)

    plt.tight_layout()
    plt.savefig('pidd2_hysteresis_resonance.png', dpi=300)
    plt.close()

if __name__ == '__main__':
    run_hysteresis_simulation()
