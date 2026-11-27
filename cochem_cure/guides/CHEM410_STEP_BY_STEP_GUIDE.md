# CHEM 410 (Physical Chemistry I) — Step-by-Step Student Guide (Cumberland University)

Welcome to **CHEM 410 Physical Chemistry I (Thermodynamics, Statistical Mechanics & Kinetics)** at **Cumberland University** (Dr. Joshua J. Klaassen).

> **Course Architecture & Boundaries:**
> - **Authoritative Course Registry (`CoChem-CURE` ↔ `CoChem-BASE`):** Course profiles, milestones, and pathways live in **`ProfJJK-CoChem/CoChem-CURE`** (`cochem-cure 5.0.0`, `cochem.course-provider/1`) and are loaded dynamically by **`CoChem-BASE`** when you select a course.
> - **Primary Execution Stack (Local WSL2):** Run all calculations locally in **WSL2 Ubuntu** (`source ~/CoChem_Workstation_Direct/activate_cochem_wsl.sh`) using **`CoChem-LABS`**, **`GFN2-xTB`**, **`PySCF`**, **`CoChem-KINETIC`**, and **`CoChem-SCRIBE`**.
> - **Deprecated Surfaces:** `classroom50`, GitHub Codespaces, and GitHub Actions compute are retired.

---

## Milestone M1 — Local WSL2 Setup & `CoChem-LABS` Thermodynamics Demonstrators

```bash
source ~/CoChem_Workstation_Direct/activate_cochem_wsl.sh
cochem-cli status --json
cochem-labs --help
```

Use `CoChem-LABS` to explore real-gas equations of state, phase equilibria, and laboratory chemical compatibility checks with authentic physical models.

---

## Milestone M2 — Statistical Thermodynamics & Partition Functions

Compute equilibrium geometries and harmonic Hessians locally (`xtb molecule.xyz --gfn 2 --ohess` or `PySCF`) to evaluate translational, rotational, and vibrational partition functions, conformational Boltzmann populations, and $\Delta G / \Delta H / \Delta S$ at `298.15 K`.

---

## Milestone M3 — Chemical Kinetics & Reaction Barriers (`CoChem-KINETIC` + `CoChem-LABS`)

```bash
cochem-kinetic --help
```

Analyze multi-step kinetic networks, Arrhenius/Eyring rate constants, and transition-state barriers (verifying a single imaginary vibrational frequency for every transition state).

---

## Milestone M4 — Cryptographic `FactLedger` Provenance & `CHEM410` Handoff

```bash
python scripts/fact_ledger.py --verify results/FactLedger.json
python student/handoff.py handoff_out/CoChem-chem410-*.zip \
  --sidecar handoff_out/CoChem-chem410-*.zip.sha256 \
  --stage ./received
```
