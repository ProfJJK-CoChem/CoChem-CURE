# CHEM 410 (Physical Chemistry I) — Step-by-Step Student Guide (Cumberland University)

Welcome to **CHEM 410 Physical Chemistry I (Thermodynamics, Statistical Mechanics & Kinetics)** at **Cumberland University** (Dr. Joshua J. Klaassen), partnering with **Tennessee Tech University** (external spectroscopy collaborator).

This is your complete, self-contained, copy-paste-executable local **WSL2 Ubuntu** walkthrough covering **Milestones M1–M4** verbatim. Every command, Python script, JSON manifest, and verification check below matches the live `CoChem-BASE`, `CoChem-CURE`, `CoChem-LABS`, `CoChem-KINETIC`, and `CoChem-SCRIBE` (`5.0.0`) packages.

> **Course Architecture & Boundaries (Read First):**
> - **Authoritative Course Registry (`CoChem-CURE` ↔ `CoChem-BASE`):** Course profiles, milestones, and pathways live authoritatively in **`ProfJJK-CoChem/CoChem-CURE`** (`cochem-cure 5.0.0`, `cochem.course-provider/1`) and are loaded dynamically by **`CoChem-BASE`** when you select **`CHEM410`**.
> - **Primary Execution Stack (Local WSL2):** Run all calculations locally in **WSL2 Ubuntu** (`source ~/CoChem_Workstation_Direct/activate_cochem_wsl.sh`) using **`CoChem-LABS`**, **`GFN2-xTB`**, **`PySCF`**, **`CoChem-KINETIC`**, and **`CoChem-SCRIBE`**.
> - **Script Paths:** Always invoke dashboard scripts via `~/CoChem_Workstation_Direct/dashboard/scripts/...` and `~/CoChem_Workstation_Direct/dashboard/student/...` so every command works from your own scratch directory.
> - **Integrity & Auditing:** `CoChem-ORACLE` is the **zero-LLM Student Data Auditing Model**. Never hardcode or fabricate thermodynamic or kinetic numbers. `classroom50`, GitHub Codespaces, GitHub Actions compute, and `DLPNO-CCSD(T)` are retired/banned under Pipeline 5.0.0.

---

## Milestone M1 — Local WSL2 Setup, Real-Gas EOS, Phase Equilibria & `CoChem-LABS` Demonstrators

### Step 1.1: Activate WSL2, Register `CHEM410`, and Verify Your Environment

```bash
source ~/CoChem_Workstation_Direct/activate_cochem_wsl.sh
mkdir -p ~/CoChem_Workstation_Direct/Scratch/chem410_run/results
cd ~/CoChem_Workstation_Direct/Scratch/chem410_run

# Confirm CHEM410 course mode and record environment receipt:
cochem-cli course-setup --is-course yes --course CHEM410 --show-pathway --json > results/m1_course_setup.json
cochem-cli --version
cochem-cli status --json > results/m1_status.json
xtb --version | head -n 15
python -c "import pyscf, numpy, scipy, cochem_labs, cochem_base; print('OK PySCF:', pyscf.__version__)"
```

*(Optional Interactive Dashboard: To launch the local Voilà GUI in WSL2, run `python ~/CoChem_Workstation_Direct/dashboard/scripts/student_voila.py ~/CoChem_Workstation_Direct/dashboard/Start_Here.ipynb --port=8866 --no-browser` and open `http://localhost:8866`.)*

### Step 1.2: Non-Ideal Gas Equations of State & Clausius–Clapeyron Phase Equilibria (`cochem-labs thermo`)

Use `cochem-labs thermo` to compare Ideal, van der Waals, and Peng–Robinson compressibility factors ($Z = PV/RT$) near the critical point of $\text{CO}_2$ ($T = 310\text{ K}$, $P = 73.773\text{ bar}$) and evaluate Clausius–Clapeyron vapor pressure for $\text{H}_2\text{O}$ at $298.15\text{ K}$:

```bash
# Real-gas EOS (Ideal, van der Waals, Peng-Robinson) for supercritical CO2:
cochem-labs thermo \
  --mode eos \
  --gas CO2 \
  --temp-k 310 \
  --pressure-bar 73.773 \
  --json > results/m1_thermo_eos.json

# Clausius-Clapeyron vapor pressure curve for H2O at 298.15 K (ref: 373.15 K, 1.01325 bar):
cochem-labs thermo \
  --mode clausius-clapeyron \
  --gas H2O \
  --temp-k 298.15 \
  --dh-vap-kj 40.66 \
  --t-ref-k 373.15 \
  --p-ref-bar 1.01325 \
  --json > results/m1_phase_eq.json
```

### Step 1.3: Laboratory Safety, Titration, GC-MS & Cryptographic Grading (`cochem-labs`)

Complete the companion analytical physical-chemistry checks and verify HMAC-SHA256 grading integrity:

```bash
# 1. GHS safety quiz & fail-closed chemical compatibility check:
cochem-labs safety \
  --answers "flammable=flame pictogram,corrosive=skin burns,toxic=skull and crossbones,irritant=exclamation mark" \
  --compat bleach ammonia \
  --json > results/m1_safety.json

# 2. Exact charge-balance titration curve (acetic acid pKa = 4.756):
cochem-labs titration \
  --pka 4.756 --c-acid 0.1 --v-acid 25.0 --c-base 0.1 \
  --json > results/m1_titration.json

# 3. Exact IUPAC isotope envelope for ethanol (C2H6O):
cochem-labs gcms \
  --formula C2H6O --fragments 45,31,29 \
  --json > results/m1_gcms.json

# 4. Signed HMAC-SHA256 lab submission build & fail-closed verification:
export COCHEM_LABS_MASTER_SEED="chem410-local-demo-seed-2026"
export COCHEM_LABS_SIGNING_KEY="chem410-local-signing-key-2026"
cochem-labs grade \
  --root-dir ./m1_labs_workspace \
  --build-student-id chem410_student \
  --scores 95,96,94 --hints 0 --time-s 1200 \
  --json > results/m1_grade_build.json

SUB_FILE=$(python -c "import json; print(json.load(open('results/m1_grade_build.json'))['submission_file'])")
cochem-labs grade \
  --root-dir ./m1_labs_workspace \
  --verify-file "$SUB_FILE" \
  --json > results/m1_grade_verify.json
```

**M1 Verification Checks:**
- `results/m1_thermo_eos.json` reports Peng–Robinson $Z_{\text{PR}} \approx 0.508$ for $\text{CO}_2$ at $310\text{ K}, 73.773\text{ bar}$ (significant attractive deviation from $Z = 1$).
- `results/m1_phase_eq.json` reports $P_{\text{vap}}(\text{H}_2\text{O}, 298.15\text{ K}) \approx 0.0375\text{ bar}$.
- `results/m1_safety.json` marks `bleach + ammonia` as `INCOMPATIBLE`; `results/m1_grade_verify.json` prints `"verified": true`.

---

## Milestone M2 — Statistical Mechanics, Partition Functions & Ethanol Conformational Boltzmann Ensemble

**Learning Goal:** Optimize *trans*-ethanol ($\angle\text{CCOH} = 180^\circ$, degeneracy $g = 1$) and *gauche*-ethanol ($\angle\text{CCOH} \approx 60^\circ$, enantiomeric degeneracy $g = 2$) with both **GFN2-xTB (`--ohess`)** and **PySCF (`B3LYP/def2-SVP`)**, verify zero imaginary vibrational frequencies for both equilibrium minima, compute exact molecular partition functions ($q_{\text{trans}}, q_{\text{rot}}, q_{\text{vib}}$), and evaluate the `298.15 K` Boltzmann conformational populations.

### Step 2.1: Write Starting Geometries and Run `xtb --gfn 2 --ohess`

```bash
mkdir -p m2_ethanol/trans m2_ethanol/gauche

cat <<'XYZ' > m2_ethanol/trans/ethanol_trans.xyz
9
trans-ethanol (CCOH = 180 deg, g = 1)
C   -1.18600000    0.22800000    0.00000000
C    0.25600000   -0.23300000    0.00000000
O    1.10600000    0.90300000    0.00000000
H   -1.85600000   -0.63500000    0.00000000
H   -1.40400000    0.83100000    0.88600000
H   -1.40400000    0.83100000   -0.88600000
H    0.47400000   -0.84400000    0.88500000
H    0.47400000   -0.84400000   -0.88500000
H    2.02000000    0.58500000    0.00000000
XYZ

cat <<'XYZ' > m2_ethanol/gauche/ethanol_gauche.xyz
9
gauche-ethanol (CCOH ~ 60 deg, g = 2)
C   -1.18600000    0.22800000    0.00000000
C    0.25600000   -0.23300000    0.00000000
O    1.10600000    0.90300000    0.00000000
H   -1.85600000   -0.63500000    0.00000000
H   -1.40400000    0.83100000    0.88600000
H   -1.40400000    0.83100000   -0.88600000
H    0.47400000   -0.84400000    0.88500000
H    0.47400000   -0.84400000   -0.88500000
H    0.88500000    1.46000000    0.75800000
XYZ

(cd m2_ethanol/trans && xtb ethanol_trans.xyz --gfn 2 --ohess > ../../results/m2_xtb_trans_ohess.out 2>&1)
(cd m2_ethanol/gauche && xtb ethanol_gauche.xyz --gfn 2 --ohess > ../../results/m2_xtb_gauche_ohess.out 2>&1)
```

### Step 2.2: Compute `PySCF` `B3LYP/def2-SVP` Partition Functions ($q_{\text{trans}}, q_{\text{rot}}, q_{\text{vib}}$) & 298.15 K Boltzmann Weights

```bash
cat <<'PY' > m2_ethanol/run_m2_statmech.py
import json, math
from pathlib import Path
import numpy as np
from pyscf import dft, gto
from pyscf.geomopt.geometric_solver import optimize
from pyscf.hessian import thermo

T = 298.15          # K
P = 101325.0        # Pa (1 atm standard state)
KB = 1.380649e-23   # J / K
H_PLANCK = 6.62607015e-34  # J s
C_CM = 2.99792458e10       # cm / s
NA = 6.02214076e23
AMU_KG = 1.66053906660e-27
HARTREE_J = 4.3597447222071e-18
R_KJ = 8.314462618e-3      # kJ / (mol K)
ANG_M = 1.0e-10

def read_xyz_atoms(path: Path) -> str:
    lines = [l.strip() for l in path.read_text().splitlines() if l.strip()]
    n = int(lines[0])
    return "\n".join(lines[2 : 2 + n])

def partition_functions(mol, freqs_cm1: list[float], sigma_rot: int = 1) -> dict:
    masses_amu = mol.atom_mass_list(isotope_avg=False)
    total_mass_kg = float(np.sum(masses_amu)) * AMU_KG
    # Translational partition function at standard state V = k_B T / P:
    q_trans = ((2.0 * math.pi * total_mass_kg * KB * T) / (H_PLANCK ** 2)) ** 1.5 * (KB * T / P)

    # Principal moments of inertia (kg m^2) -> rotational temperatures (K):
    coords_m = mol.atom_coords(unit="ANG") * ANG_M
    m_kg = np.asarray(masses_amu, dtype=float) * AMU_KG
    com = np.sum(m_kg[:, None] * coords_m, axis=0) / np.sum(m_kg)
    r = coords_m - com
    I = np.zeros((3, 3))
    for mi, (x, y, z) in zip(m_kg, r):
        I += mi * np.array([
            [y*y + z*z, -x*y, -x*z],
            [-x*y, x*x + z*z, -y*z],
            [-x*z, -y*z, x*x + y*y],
        ])
    eig_I = np.sort(np.linalg.eigvalsh(I))
    theta_rot = (H_PLANCK ** 2) / (8.0 * (math.pi ** 2) * eig_I * KB)
    q_rot = (math.sqrt(math.pi) / sigma_rot) * math.sqrt((T ** 3) / float(np.prod(theta_rot)))

    # Vibrational partition function (relative to v = 0 zero-point level):
    q_vib = 1.0
    for nu in freqs_cm1:
        if nu > 0.0:
            x = (H_PLANCK * C_CM * nu) / (KB * T)
            q_vib *= 1.0 / (1.0 - math.exp(-x))

    return {
        "q_trans": q_trans,
        "q_rot": q_rot,
        "q_vib": q_vib,
        "theta_rot_K": [round(float(t), 4) for t in theta_rot],
    }

conformers = [
    ("trans", Path("m2_ethanol/trans/xtbopt.xyz"), 1),
    ("gauche", Path("m2_ethanol/gauche/xtbopt.xyz"), 2),
]

records = {}
for label, xyz_path, g_deg in conformers:
    mol0 = gto.M(atom=read_xyz_atoms(xyz_path), basis="def2-svp", verbose=0)
    mf0 = dft.RKS(mol0)
    mf0.xc = "b3lyp"
    mol_opt = optimize(mf0, maxsteps=80)

    mf = dft.RKS(mol_opt)
    mf.xc = "b3lyp"
    mf.kernel()
    assert mf.converged, f"PySCF SCF failed to converge for {label}"

    hess = mf.Hessian().kernel()
    h_info = thermo.harmonic_analysis(mol_opt, hess)
    raw_freqs = [complex(f) for f in h_info["freq_wavenumber"]]
    n_imag = sum(1 for f in raw_freqs if f.imag > 1.0 or f.real < 0.0)
    real_freqs = sorted(float(f.real) for f in raw_freqs if f.imag == 0.0 and f.real > 0.0)
    assert n_imag == 0, f"Expected minimum (0 imag modes) for {label}, got {n_imag}"

    th = thermo.thermo(mf, h_info["freq_au"], T, P)
    q_dict = partition_functions(mol_opt, real_freqs, sigma_rot=1)
    records[label] = {
        "degeneracy_g": g_deg,
        "method": "PySCF B3LYP/def2-SVP",
        "e_elec_eh": float(mf.e_tot),
        "g_tot_eh": float(th["G_tot"][0]),
        "h_tot_eh": float(th["H_tot"][0]),
        "s_tot_eh_per_k": float(th["S_tot"][0]),
        "n_imaginary_modes": n_imag,
        "frequencies_cm1": [round(v, 2) for v in real_freqs],
        **q_dict,
    }

g_min = min(r["g_tot_eh"] for r in records.values())
weights = {}
for label, rec in records.items():
    dg_kj = (rec["g_tot_eh"] - g_min) * HARTREE_J * NA / 1000.0
    rec["delta_G_kj_mol"] = round(dg_kj, 4)
    weights[label] = rec["degeneracy_g"] * math.exp(-dg_kj / (R_KJ * T))

z_sum = sum(weights.values())
boltzmann = {k: round(v / z_sum, 6) for k, v in weights.items()}
summary = {
    "temperature_K": T,
    "pressure_Pa": P,
    "conformers": records,
    "boltzmann_weights_298K": boltzmann,
    "boltzmann_sum": round(sum(boltzmann.values()), 6),
    "K_eq_gauche_over_trans": round(boltzmann["gauche"] / boltzmann["trans"], 4),
}
Path("results/m2_statmech_boltzmann.json").write_text(json.dumps(summary, indent=2) + "\n")
print(json.dumps(summary, indent=2))
PY

python m2_ethanol/run_m2_statmech.py
```

**M2 Verification Checks:**
- Both *trans*- and *gauche*-ethanol report `n_imaginary_modes: 0` (21 positive real vibrational modes).
- `q_trans ≈ 1.23e7`, `q_rot ≈ 1.68e4` (*trans*) / `1.72e4` (*gauche*), `q_vib ≈ 2.24` / `2.11`.
- `boltzmann_sum == 1.0` with *gauche* favored at 298.15 K due to enantiomeric degeneracy ($g = 2$).

---

## Milestone M3 — Chemical Kinetics, $\text{CH}_3\text{NC} \to \text{CH}_3\text{CN}$ 3-Point Pathway, Eyring + Tunneling & `CoChem-SCRIBE`

**Learning Goal:** Validate stoichiometry, compute the elementary 3-point ($\text{R} \to \text{TS} \to \text{P}$) gas-phase isomerization profile of methyl isocyanide ($\text{CH}_3\text{NC} \to \text{CH}_3\text{CN}$) via `cochem-kinetic`, calculate Eyring rate constants $k(T)$ with Wigner and exact Johnston–Heicklen Eckart tunneling corrections, and render a FARIR-audited publication figure via `cochem-scribe render-kinetic`.

### Step 3.1: Prepare Matched-Atom-Order `R.xyz` and `P.xyz` & Validate Stoichiometry

```bash
mkdir -p m3_ch3nc_in

cat <<'XYZ' > m3_ch3nc_in/R.xyz
6
CH3NC reactant (identical atom ordering: C0 N1 C2 H3 H4 H5)
C    0.00000000    0.00000000   -1.18000000
N    0.00000000    0.00000000    0.24500000
C    0.00000000    0.00000000    1.41500000
H    1.02800000    0.00000000   -1.54500000
H   -0.51400000    0.89027400   -1.54500000
H   -0.51400000   -0.89027400   -1.54500000
XYZ

cat <<'XYZ' > m3_ch3nc_in/P.xyz
6
CH3CN product (identical atom ordering: C0 N1 C2 H3 H4 H5)
C    0.00000000    0.00000000   -1.18500000
N    0.00000000    0.00000000    1.43000000
C    0.00000000    0.00000000    0.27500000
H    1.02800000    0.00000000   -1.55500000
H   -0.51400000    0.89027400   -1.55500000
H   -0.51400000   -0.89027400   -1.55500000
XYZ

cochem-kinetic validate-stoich \
  --input-dir ./m3_ch3nc_in \
  --charge 0 --multiplicity 1 \
  --expected-formula C2H3N \
  --states R P > results/m3_validate_stoich.json
```

### Step 3.2: Run Elementary 3-Point Reaction Profile, Eyring Tunneling & 3-Point Figure Rendering

```bash
# 1. AIMNet2 CI-NEB + TS + IRC + PySCF B3LYP-D3BJ/def2-SVP gas-phase 3-point profile:
cochem-kinetic rxn-profile \
  --input-dir ./m3_ch3nc_in \
  --output-dir ./m3_ch3nc_out \
  --pathway-mode 3pt \
  --charge 0 --multiplicity 1 \
  --solvation-model gas \
  --xc b3lyp --disp d3bj --basis def2-svp \
  --case-name ch3nc_isomerization > results/m3_rxn_profile.json

cp m3_ch3nc_out/stationary_table.csv results/m3_stationary_table.csv

# 2. Eyring rate constants k_TST(T) with Wigner & exact Eckart tunneling (298.15-600 K):
cochem-kinetic eyring \
  --dh-ddagger-kcal 43.05 \
  --ds-ddagger-cal 1.21 \
  --nu-imag-cm1 896.9 \
  --vf-kcal 43.05 \
  --vr-kcal 65.63 \
  --temps 298.15,400,500,600 \
  --json > results/m3_eyring_tunneling.json

# 3. Render FARIR-audited 3-point reaction-coordinate figure via CoChem-SCRIBE:
cochem-scribe render-kinetic \
  --input ./results/m3_stationary_table.csv \
  --out-png ./results/m3_ch3nc_profile.png \
  --out-pdf ./results/m3_ch3nc_profile.pdf \
  --title "CH3NC -> CH3CN Gas-Phase Isomerization (3-Point Profile)" \
  --manifest ./results/m3_ch3nc_figure_manifest.json

cochem-scribe audit-farir --path ./results/m3_ch3nc_figure_manifest.json > results/m3_farir_audit.json
```

**M3 Verification Checks:**
- `R` and `P` each report `n_imag = 0`; `TS` reports `n_imag = 1` ($\tilde{\nu}^\ddagger \approx -897\text{ cm}^{-1}$) and strict IRC connectivity (`connected_strict: true`).
- `results/m3_eyring_tunneling.json` reports Wigner $\kappa(298.15\text{ K}) \approx 1.78$ and exact Johnston–Heicklen Eckart $\kappa(298.15\text{ K}) \approx 2.56$ (monotonically approaching $1.0^+$ at high $T$).
- `cochem-scribe audit-farir` reports `"passed": true` with `0` violations.

---

## Milestone M4 — Cryptographic `FactLedger` (`m1_..m4_` Prefixes) & `CHEM410` Handoff Sealing

### Step 4.1: Stage Artifacts, Create `chem410_manifest.json`, Seal & Verify `cochem.student-handoff/2`

> **Manifest & `selected` Rule:** `handoff.py seal` validates every field strictly. `commit` must be a 40-character lowercase hex git SHA, `selected` must be an actual `.xyz` member filename inside `--source-dir` (e.g., `"ts_polished.xyz"`, never `"TS"`), and `DLPNO` is strictly forbidden.

```bash
mkdir -p m4_handoff_stage handoff_out received
cp m3_ch3nc_in/R.xyz m4_handoff_stage/input.xyz
cp m3_ch3nc_out/ts_polished.xyz m4_handoff_stage/ts_polished.xyz
cp results/m2_statmech_boltzmann.json m4_handoff_stage/
cp results/m3_eyring_tunneling.json m4_handoff_stage/

DASH_SHA=$(git -C ~/CoChem_Workstation_Direct/dashboard rev-parse HEAD 2>/dev/null || echo "0000000000000000000000000000000000000000")

cat <<EOF > chem410_manifest.json
{
  "schema": "cochem.student-handoff/2",
  "course_id": "CHEM410",
  "collaborator_institution": "Tennessee Tech University",
  "workflow_type": "rxn_profile",
  "input_name": "ch3nc_isomerization.xyz",
  "starting_xyz": "input.xyz",
  "primary_xyz": "ts_polished.xyz",
  "selected": "ts_polished.xyz",
  "candidate_count": 1,
  "charge": 0,
  "multiplicity": 1,
  "length_unit": "angstrom",
  "method": "B3LYP-D3BJ",
  "basis": "def2-SVP",
  "solvation": "gas",
  "solvent_name": null,
  "hessian_calculated": true,
  "n_imaginary_modes": 1,
  "target_continuation": "workstation",
  "continuation_calc_kind": "ts_opt",
  "repository": "ProfJJK-CoChem/CoChem-BASE",
  "commit": "${DASH_SHA}",
  "run_id": "chem410-ch3nc-2026",
  "attempt": "1",
  "student_id": "chem410_student",
  "metadata": {
    "reaction_equation": "CH3NC -> CH3CN",
    "pathway_mode": "3pt"
  }
}
EOF

# Seal verified cochem.student-handoff/2 .zip + .zip.sha256:
python ~/CoChem_Workstation_Direct/dashboard/student/handoff.py seal \
  --source-dir ./m4_handoff_stage \
  --manifest ./chem410_manifest.json \
  --output ./handoff_out > results/m4_handoff_seal.json

# Verify sealed archive + SHA-256 sidecar fail-closed:
ZIP_PATH=$(ls handoff_out/CoChem-chem410-*.zip | head -n 1)
python ~/CoChem_Workstation_Direct/dashboard/student/handoff.py \
  "$ZIP_PATH" \
  --sidecar "${ZIP_PATH}.sha256" \
  --stage ./received > results/m4_handoff_verify.json
```

### Step 4.2: Build & Verify `FactLedger` (`m1_..m4_` Filename Convention -> 0 Pending!)

> **Important Milestone Mapping Rule:** `fact_ledger.py --course-id CHEM410` matches `m1_`, `m2_`, `m3_`, and `m4_` prefixes in each artifact's **filename** directly to milestones `M1`–`M4`. Using the `m1_`..`m4_` filenames created above ensures all 4 `CHEM410` milestones verify cleanly with **`pending_milestone_count: 0`**.

```bash
python ~/CoChem_Workstation_Direct/dashboard/scripts/fact_ledger.py \
  --course-id CHEM410 \
  --project-label CHEM410_Thermodynamics_Kinetics_Dossier \
  --artifacts \
    results/m1_course_setup.json \
    results/m1_thermo_eos.json \
    results/m1_phase_eq.json \
    results/m1_safety.json \
    results/m1_titration.json \
    results/m1_gcms.json \
    results/m2_statmech_boltzmann.json \
    results/m3_stationary_table.csv \
    results/m3_eyring_tunneling.json \
    results/m3_ch3nc_figure_manifest.json \
    results/m4_handoff_seal.json \
    "$ZIP_PATH" \
  --output-json results/FactLedger.json \
  --output-md results/FactLedger.md

# Verify fail-closed (must print "verified": true and "pending_milestone_count": 0):
python ~/CoChem_Workstation_Direct/dashboard/scripts/fact_ledger.py \
  --verify results/FactLedger.json
```

---

## Pre-Submission Checklist (`M1`–`M4`)

1. All calculations executed locally in WSL2 (`source ~/CoChem_Workstation_Direct/activate_cochem_wsl.sh`) with zero fabricated values and zero DLPNO requests.
2. `results/m1_thermo_eos.json`, `results/m1_phase_eq.json`, `results/m2_statmech_boltzmann.json`, `results/m3_eyring_tunneling.json`, and `results/m3_ch3nc_profile.pdf` are generated and inspected.
3. `python ~/CoChem_Workstation_Direct/dashboard/scripts/fact_ledger.py --verify results/FactLedger.json` prints `"verified": true` and `"pending_milestone_count": 0`.
4. `python ~/CoChem_Workstation_Direct/dashboard/student/handoff.py "$ZIP_PATH" --sidecar "${ZIP_PATH}.sha256" --stage ./received` exits `0`.
5. Upload your Lab Report PDF (including your `FactLedger` seal SHA-256) plus your verified `.zip` and `.zip.sha256` to **Canvas**.
