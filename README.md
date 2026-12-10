# PDD² / PIDD² Quantum Self-Regulating System — Computational Suite

[![License](https://img.shields.io/badge/License-Apache_2.0-blue.svg)](LICENSE)
[![Tetralogy Article 1](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.24886521-blue)](https://doi.org/10.5281/zenodo.24886521)
[![Tetralogy Article 2](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.24963495-blue)](https://doi.org/10.5281/zenodo.24963495)
[![Tetralogy Article 3](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.24994722-blue)](https://doi.org/10.5281/zenodo.24994722)
[![Tetralogy Article 4](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25028772-blue)](https://doi.org/10.5281/zenodo.25028772)

**Author:** Nicolaie-Florin Dumitru (Ploiești, Romania)  
**Date:** December 2026  

---

## Overview

This repository provides clean, reproducible Python simulations accompanying the **PDD² / PIDD² Quantum Control Tetralogy**—a closed-loop automatic control formulation of quantum mechanics, non-Markovian decoherence, relativistic spinorial dynamics, and Planck-scale gravitational collapse.

### Official Zenodo Theoretical Tetralogy (Prior Art Registry)
1. **Article 1 (Foundations, Schrödinger Equivalence, Double-Slit & Quantum Eraser — SISO, $K_i = 0$):**  
   DOI: [`10.5281/zenodo.24886521`](https://doi.org/10.5281/zenodo.24886521)
2. **Article 2 (Quantum Tunneling, Semiconductors, Weak Detector & Hysteresis Resonance at $\omega \cdot \tau_m = 1$):**  
   DOI: [`10.5281/zenodo.24963495`](https://doi.org/10.5281/zenodo.24963495)
3. **Article 3 (MIMO Non-Locality, Bell Entanglement, 3D Double-Helix Spring, Spin 1/2, Charge $\pm e$ & Dirac Equation):**  
   DOI: [`10.5281/zenodo.24994722`](https://doi.org/10.5281/zenodo.24994722)
4. **Article 4 (Planck Scale, Dimensional Identity $[K_i] \equiv \text{Watt}$, Planck Power $P_P$, Diósi–Penrose Collapse $K_{i,\text{grav}} \propto M^2$):**  
   DOI: [`10.5281/zenodo.25028772`](https://doi.org/10.5281/zenodo.25028772)

---

## Included Simulations

### 1. `pidd2_hysteresis_resonance.py` — Non-Markovian Memory Hysteresis Resonance ($\omega \cdot \tau_m = 1$)
* **Theoretical Reference:** Article 2, Section 5.2 (`DOI: 10.5281/zenodo.24963495`).
* **Summary:** Evaluates the causal exponential memory integral $I(t) = \int_0^t e^{-(t-\tau)/\tau_m} V(\tau)\,d\tau$ under periodic modulation, demonstrating a sharp **~10× amplification** of hysteresis loop area at $\omega \cdot \tau_m = 1$ and delineating Qubit Coherence Operating Zones (avoiding oxide-trap resonance vs. operating in the ultrafast low-pass regime $\omega \cdot \tau_m \gg 1$).

### 2. `pidd2_chsh_bell_transition.py` — Continuous CHSH–Bell Transition via Weak Detectors
* **Theoretical Reference:** Article 3, Section 3.3 (`DOI: 10.5281/zenodo.24994722`) & Article 2, Section 4.1 (`DOI: 10.5281/zenodo.24963495`).
* **Summary:** Models a MIMO entangled spin-singlet pair subject to a tunable weak detector on arm A. Demonstrates how $S_{\text{CHSH}}(K_i) = 2\sqrt{1 + \eta^2(K_i)}$ smoothly bridges the classical Bell bound ($2$) and the quantum Tsirelson bound ($2\sqrt{2} \approx 2.828$) while strictly preserving Gisin's no-signaling marginal invariance.

### 3. `pidd2_double_helix_gravity.py` — 3D Double-Helix Spring & Gravitational Objective Collapse
* **Theoretical Reference:** Article 3, Section 1.2 (`DOI: 10.5281/zenodo.24994722`) & Article 4, Sections 2–5 (`DOI: 10.5281/zenodo.25028772`).
* **Summary:** Visualizes the 3D Double-Helix Spring geometry ($4\pi$ spin-$1/2$ double cover), transverse Lissajous elliptical deformation in magnetic barriers, and the quadratic mass scaling ($M^2$) of gravitational integrative gain $|K_{i,\text{grav}}| = P_P (E_G / E_P)$ [Watt] driving Diósi–Penrose objective collapse across the mesoscopic boundary ($10^8 - 10^{11}$ amu).

---

## Quick Start

```bash
pip install numpy matplotlib
python pidd2_hysteresis_resonance.py
python pidd2_chsh_bell_transition.py
python pidd2_double_helix_gravity.py
```

---

## Intellectual Property & Citation

* **Code License:** Licensed under the **Apache License, Version 2.0** (see `LICENSE`), preserving author attribution and patent grant protections.
* **Hardware / FPGA Implementation Notice:** This public repository provides reference physical simulations of the theoretical framework. Real-time discretized FPGA compensator architectures, anti-windup stabilization algorithms, and hardware calibration protocols remain proprietary to the author.

### How to Cite
```bibtex
@misc{dumitru2026pidd2code,
  author       = {Dumitru, Nicolaie-Florin},
  title        = {{PDD2 / PIDD2 Quantum Self-Regulating System: Computational Simulation Suite}},
  year         = {2026},
  month        = dec,
  publisher    = {Zenodo / GitHub},
  note         = {Accompanying Tetralogy DOIs: 10.5281/zenodo.24886521, 10.5281/zenodo.24963495, 10.5281/zenodo.24994722, 10.5281/zenodo.25028772}
}
```
