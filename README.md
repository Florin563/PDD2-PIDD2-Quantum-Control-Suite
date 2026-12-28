# PDD² / PIDD² Quantum Self-Regulating System — Computational Suite (`v2.0.0`)

[![DOI Art. 1 v2](https://zenodo.org/badge/DOI/10.5281/zenodo.25708091.svg)](https://doi.org/10.5281/zenodo.25708091)
[![DOI Art. 2 v2](https://zenodo.org/badge/DOI/10.5281/zenodo.25708328.svg)](https://doi.org/10.5281/zenodo.25708328)
[![DOI Art. 3 v2](https://zenodo.org/badge/DOI/10.5281/zenodo.25708407.svg)](https://doi.org/10.5281/zenodo.25708407)
[![DOI Art. 4 v2](https://zenodo.org/badge/DOI/10.5281/zenodo.25708442.svg)](https://doi.org/10.5281/zenodo.25708442)
[![DOI Software v2](https://zenodo.org/badge/DOI/10.5281/zenodo.25715145.svg)](https://doi.org/10.5281/zenodo.25715145)
[![License: Apache 2.0](https://img.shields.io/badge/License-Apache_2.0-blue.svg)](https://opensource.org/licenses/Apache-2.0)

**Author:** Nicolaie-Florin Dumitru (Independent Researcher & Industrial Control Systems Engineer, Ploiești, Romania)  
**Version:** `2.0.0` (Synchronized with Zenodo Version 2.0 publications — December 2026)

---

## Overview

This repository provides reproducible Python simulations and visual diagnostics accompanying the four-part **PDD² / PIDD² Quantum Control Tetralogy** (revised v2.0 edition):

1. **Article 1 (v2.0) — Non-Relativistic Quantum Dynamics & Stochastic Collapse:**  
   *A Cybernetic PIDD² Self-Regulating Model of Quantum Dynamics: Wavepacket Lissajous Representation and an Ultrafast Interferometric Test for Quantum Memory*  
   **Zenodo DOI (v2.0):** [10.5281/zenodo.25708091](https://doi.org/10.5281/zenodo.25708091) *(v1.0: `10.5281/zenodo.24886521`)*

2. **Article 2 (v2.0) — Non-Markovian Tunneling & Solid-State Decoherence:**  
   *Non-Markovian Dynamics of Quantum Tunneling and Decoherence in Semiconductors: A Cybernetic PIDD² Self-Regulating Approach and Geometric Lissajous Representation*  
   **Zenodo DOI (v2.0):** [10.5281/zenodo.25708328](https://doi.org/10.5281/zenodo.25708328) *(v1.0: `10.5281/zenodo.24963495`)*

3. **Article 3 (v2.0) — Multi-Particle Non-Locality, Bell Correlations & Dirac Spinors:**  
   *Non-Local and Spinorial Dynamics in the Quantum Self-Regulating System (PIDD²): Entanglement, Bell Correlations, and the Relativistic Dirac Limit*  
   **Zenodo DOI (v2.0):** [10.5281/zenodo.25708407](https://doi.org/10.5281/zenodo.25708407) *(v1.0: `10.5281/zenodo.24994722`)*

4. **Article 4 (v2.0) — Planck-Scale Memory Kernel & Gravitational Decoherence:**  
   *Planck-Scale Memory Kernel, Gravitational Decoherence, and Objective Collapse in the Quantum Self-Regulating System (PIDD²)*  
   **Zenodo DOI (v2.0):** [10.5281/zenodo.25708442](https://doi.org/10.5281/zenodo.25708442) *(v1.0: `10.5281/zenodo.25028772`)*

---

## Repository Structure (`v2.0.0`)

* `pidd2_hysteresis_resonance.py` / `.png` — Numerical integration of the causal memory kernel $I(t) = \int_0^t e^{-(t-	au)/	au_m} V(	au)\,d	au$, illustrating the Debye-type hysteresis loop area peak at $\omega \cdot 	au_m = 1$, the true phase lag $rctan(\omega 	au_m)$, and the high-frequency low-pass attenuation regime ($\omega \cdot 	au_m \gg 1$).
* `pidd2_chsh_bell_transition.py` / `.png` — Continuous CHSH–Bell correlation curve under partial (weak) measurements $S_{	ext{CHSH}}(\eta) = 2\sqrt{2}\,\eta$ ($\eta \in [0, 1]$), highlighting the classical bound ($S = 2$ at $\eta = 1/\sqrt{2} pprox 0.707$), the Tsirelson bound ($2\sqrt{2}$), and Gisin no-signaling compliance.
* `pidd2_double_helix_gravity.py` / `.png` — 3D visualization of the chiral bispinor $(\psi_L, \psi_R)$ Double-Helix Spring geometry ($4\pi$ spinor symmetry) alongside the Diósi–Penrose gravitational collapse scaling $\kappa_{	ext{grav}} = P_P (E_G / E_P) \propto M^2$ and recalculated collapse times $	au_G = \hbar / E_G$ for homogeneous spheres.

---

## Quick Start

```bash
pip install numpy scipy matplotlib
python pidd2_hysteresis_resonance.py
python pidd2_chsh_bell_transition.py
python pidd2_double_helix_gravity.py
```

---

## Citation

If you use this software or the underlying theoretical framework, please cite:

```bibtex
@software{dumitru_2026_pidd2_suite_v2,
  author       = {Dumitru, Nicolaie-Florin},
  title        = {{PDD2 / PIDD2 Quantum Self-Regulating System — Computational Suite (v2.0.0)}},
  month        = dec,
  year         = 2026,
  publisher    = {Zenodo},
  version      = {2.0.0},
  doi          = {10.5281/zenodo.25715145},
  url          = {https://doi.org/10.5281/zenodo.25715145}
}
```

## License

This project is licensed under the **Apache License 2.0** — see the `LICENSE` file for details.
