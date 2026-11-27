# CHEM 411 (Physical Chemistry II) — Step-by-Step Student Guide (Cumberland University)

Welcome to **CHEM 411 Physical Chemistry II (Quantum Chemistry & Molecular Spectroscopy)** at **Cumberland University** (Dr. Joshua J. Klaassen).

> **Course Architecture & Boundaries:**
> - **Authoritative Course Registry (`CoChem-CURE` ↔ `CoChem-BASE`):** Course profiles, milestones, and pathways live in **`ProfJJK-CoChem/CoChem-CURE`** (`cochem-cure 5.0.0`, `cochem.course-provider/1`) and are loaded dynamically by **`CoChem-BASE`** when you select a course.
> - **Primary Execution Stack (Local WSL2):** Run all calculations locally in **WSL2 Ubuntu** (`source ~/CoChem_Workstation_Direct/activate_cochem_wsl.sh`) using **`CoChem-LABS`**, **`PySCF`**, **`ORCA 6.1.1`**, **`GFN2-xTB`**, **`IsotopologueSpectroscopyEngine`**, **`Pickett SPCAT/SPFIT`**, and **`CoChem-SCRIBE`**.
> - **Deprecated Surfaces:** `classroom50`, GitHub Codespaces, and GitHub Actions compute are retired. `DLPNO-CCSD(T)` is banned under Pipeline 5.0.0.

---

## Milestone M1 — Local WSL2 Setup & `CoChem-LABS` Quantum Mechanics Demonstrators

```bash
source ~/CoChem_Workstation_Direct/activate_cochem_wsl.sh
cochem-cli status --json
cochem-labs --help
```

Explore model quantum systems (particle-in-a-box, harmonic oscillator, rigid rotor, NMR splitting patterns) with authentic numerical solvers in `CoChem-LABS`.

---

## Milestone M2 — Ab Initio Electronic Structure & Basis-Set Convergence (`PySCF` / `ORCA 6.1.1`)

Compare `RHF`, hybrid DFT, and canonical correlated wavefunctions across systematic basis sets (`def2-SVP` → `def2-TZVP` / `cc-pVTZ`), confirming strict SCF convergence (`mf.converged is True`) on every run.

---

## Milestone M3 — Rotational & Vibrational Molecular Spectroscopy (`IsotopologueSpectroscopyEngine` & `SPCAT`)

Compute equilibrium rotational constants ($A_e, B_e, C_e$), inertial defects ($\Delta$), isotopic vibrational shifts, and Pickett `SPCAT` microwave catalogs via `scripts/spcat_runner.py`.

---

## Milestone M4 — Publication Figures, `FactLedger` Provenance & `CHEM411` Handoff

```bash
cochem-scribe --help
python scripts/fact_ledger.py --verify results/FactLedger.json
python student/handoff.py handoff_out/CoChem-chem411-*.zip \
  --sidecar handoff_out/CoChem-chem411-*.zip.sha256 \
  --stage ./received
```
