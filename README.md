# PDD² / PIDD² Quantum Self-Regulating System — Computational Suite

[![DOI Art. 1](https://zenodo.org/badge/DOI/10.5281/zenodo.24886521.svg)](https://doi.org/10.5281/zenodo.24886521)
[![DOI Art. 2](https://zenodo.org/badge/DOI/10.5281/zenodo.24963495.svg)](https://doi.org/10.5281/zenodo.24963495)
[![DOI Art. 3](https://zenodo.org/badge/DOI/10.5281/zenodo.24994722.svg)](https://doi.org/10.5281/zenodo.24994722)
[![DOI Art. 4](https://zenodo.org/badge/DOI/10.5281/zenodo.25028772.svg)](https://doi.org/10.5281/zenodo.25028772)
[![DOI Software](https://zenodo.org/badge/DOI/10.5281/zenodo.25044042.svg)](https://doi.org/10.5281/zenodo.25044042)

**Author:** Nicolaie-Florin Dumitru (Independent Researcher, Ploiești, Romania)  
**Theoretical Tetralogy & Software Archive:** Zenodo Permanent DOIs (`10.5281/zenodo.24886521`, `24963495`, `24994722`, `25028772`, `25044042`)  
**License:** Apache License 2.0 (see `LICENSE`)

---

## Overview

This repository contains the official, reproducible Python computational suite accompanying the **PDD² / PIDD² Quantum Control Tetralogy** (Proportional – Integral – Derivative – Second-Order Derivative self-regulating quantum dynamics).

Across four foundational papers, quantum mechanics, non-Markovian tunneling, relativistic spinorial structure, and Planck-scale gravitational decoherence are formulated within a single closed-loop cybernetic control architecture:

1. **Article 1 ([DOI: 10.5281/zenodo.24886521](https://doi.org/10.5281/zenodo.24886521)):** Operator equivalence between the time-dependent Schrödinger equation and a memoryless conservative PDD² loop ($K_i = 0$); planar Lissajous wave-packet geometry for double-slit interference and the Quantum Eraser.
2. **Article 2 ([DOI: 10.5281/zenodo.24963495](https://doi.org/10.5281/zenodo.24963495)):** Activation of the finite-memory integral term ($K_i = -i\kappa, \tau_m > 0$); barrier tunneling (Hartman effect), solid-state semiconductor transport ($T > 0\text{ K}$, phonons, Trap-Assisted Tunneling), weak measurements, and the **quantum hysteresis resonance at $\omega \cdot \tau_m = 1$**.
3. **Article 3 ([DOI: 10.5281/zenodo.24994722](https://doi.org/10.5281/zenodo.24994722)):** Multi-Input Multi-Output (MIMO) extension, past light-cone spatiotemporal memory kernel $I_{ST}(\mathbf{r}, t)$, the **3D Double-Helix Spring** model (rest mass $m_0$ via Zitterbewegung cross-coupling, spin $1/2$ via $4\pi$ double-cover winding, quantized charge $\pm e$ via topological linking chirality), Dirac bispinor equivalence, and continuous CHSH–Bell steering $S_{\text{CHSH}}(K_i) = 2\sqrt{1 + \eta^2(K_i)}$.
4. **Article 4 ([DOI: 10.5281/zenodo.25028772](https://doi.org/10.5281/zenodo.25028772)):** Dimensional proof that $[K_i] \equiv \text{Watt}$ (Power), minimum vacuum memory latency $\tau_{m,\min} = t_P$, natural UV cutoff at $\omega_P = 1/t_P$, Planck Power upper bound $|K_{i,\max}| = P_P = c^5/G$, and Diósi–Penrose gravitational objective collapse $K_{i,\text{grav}} = -i P_P (E_G / E_P) \propto M^2$.
5. **Computational Software Suite v1.0.0 ([DOI: 10.5281/zenodo.25044042](https://doi.org/10.5281/zenodo.25044042)):** Reference Python simulations and 300 DPI figures reproducing the core predictions of Articles 2–4.

---

## Included Simulations

| Script | Visual Output | Physical Phenomenon & Reference |
| :--- | :--- | :--- |
| `pidd2_hysteresis_resonance.py` | `pidd2_hysteresis_resonance.png` | **Simulation 1 (Article 2, Sec. 5.2):** Causal memory integration $I(t) = \int_0^t e^{-(t-\tau)/\tau_m} V(\tau)\,d\tau$ demonstrating the $\sim 10\times$ hysteresis amplification peak at $\omega \cdot \tau_m = 1$ and the safe low-pass operating regime ($\omega \cdot \tau_m \gg 1$) for qubit coherence preservation. |
| `pidd2_chsh_bell_transition.py` | `pidd2_chsh_bell_transition.png` | **Simulation 2 (Article 3, Sec. 3.3):** Continuous CHSH–Bell parameter transition $S_{\text{CHSH}}(K_i) = 2\sqrt{1 + \eta^2(K_i)}$ from the classical bound ($S = 2$) through weak-measurement quantum steering to the Tsirelson bound ($S = 2\sqrt{2}$), preserving strict Gisin no-signaling marginal invariance ($50\% / 50\%$). |
| `pidd2_double_helix_gravity.py` | `pidd2_double_helix_gravity.png` | **Simulation 3 (Articles 3 & 4):** 3D Double-Helix Spring geometry ($4\pi$ double-cover symmetry, elliptical distortion under magnetic barriers) and quadratic mass scaling $|K_{i,\text{grav}}| \propto M^2$ [Watt] across the quantum-to-classical Diósi–Penrose collapse boundary. |

---

## Quick Start

Requires Python 3.9+ with `numpy` and `matplotlib`:

```bash
pip install numpy matplotlib
python pidd2_hysteresis_resonance.py
python pidd2_chsh_bell_transition.py
python pidd2_double_helix_gravity.py
```

---

## Intellectual Property & Hardware Implementation Notice

All theoretical formulations, control-theoretic mappings, and reference simulation scripts in this repository are openly published for scientific verification and reproducibility under the **Apache License 2.0** (`LICENSE`), establishing prior art under permanent Zenodo DOIs.

Specific discrete-time hardware realizations, FPGA firmware architectures, anti-windup compensation algorithms at GHz/THz frequencies, and real-time adaptive gain-tuning protocols for solid-state qubits or nanoscale semiconductor devices remain the intellectual property of the author (**Nicolaie-Florin Dumitru**) and are subject to separate licensing or R&D collaboration agreements.

---

## Citation

If you use this code or build upon the PDD² / PIDD² framework, please cite the software archive and the corresponding papers:

```bibtex
@software{dumitru2026_pidd2_suite,
  author       = {Dumitru, Nicolaie-Florin},
  title        = {{PDD2 / PIDD2 Quantum Self-Regulating System — Computational Suite (v1.0.0)}},
  month        = dec,
  year         = 2026,
  publisher    = {Zenodo},
  version      = {v1.0.0},
  doi          = {10.5281/zenodo.25044042},
  url          = {https://doi.org/10.5281/zenodo.25044042}
}
```
