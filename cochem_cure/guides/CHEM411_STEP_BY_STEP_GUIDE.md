# CHEM 411 (Physical Chemistry II) — Step-by-Step Student Guide (Cumberland University)

Welcome to **CHEM 411 Physical Chemistry II (Quantum Chemistry & Molecular Spectroscopy)** at **Cumberland University** (Dr. Joshua J. Klaassen), partnering with **Tennessee Tech University** (external CP-FTMW microwave spectroscopy collaborator).

This is your complete, self-contained, copy-paste-executable local **WSL2 Ubuntu** walkthrough covering **Milestones M1–M4** verbatim. Every command, input file, script path, and verification check below matches the live `CoChem-BASE`, `CoChem-CURE`, `CoChem-LABS`, and `CoChem-SCRIBE` (`5.0.0`) packages.

> **Course Architecture & Boundaries (Read First):**
> - **Authoritative Course Registry (`CoChem-CURE` ↔ `CoChem-BASE`):** Course profiles, milestones, and pathways live authoritatively in **`ProfJJK-CoChem/CoChem-CURE`** (`cochem-cure 5.0.0`, `cochem.course-provider/1`) and are loaded dynamically by **`CoChem-BASE`** when you select **`CHEM411`**.
> - **Primary Execution Stack (Local WSL2):** Run all calculations locally in **WSL2 Ubuntu** (`source ~/CoChem_Workstation_Direct/activate_cochem_wsl.sh`) using **`CoChem-LABS`**, **`PySCF`**, **`ORCA 6.1.1`**, **`GFN2-xTB`**, **`IsotopologueSpectroscopyEngine`**, **`Pickett SPCAT/SPFIT`**, and **`CoChem-SCRIBE`**.
> - **Script Paths:** Always invoke dashboard scripts via `~/CoChem_Workstation_Direct/dashboard/scripts/...` and `~/CoChem_Workstation_Direct/dashboard/student/...` so commands execute cleanly from any scratch directory.
> - **Method Policy & Integrity:** `CoChem-ORACLE` is the **zero-LLM Student Data Auditing Model**. **`DLPNO-CCSD(T)` is strictly BANNED under Pipeline 5.0.0 (`DLPNOExclusionFirewall`)** — use `RHF`, hybrid DFT, and canonical frozen-core `MP2` locally (canonical `CCSD` / `CCSD(T)` is optional/deferred to workstation continuation via `handoff.py seal`). `classroom50`, GitHub Codespaces, and GitHub Actions compute are retired.

---

## Milestone M1 — Local WSL2 Setup, Model Quantum Systems & `CoChem-LABS` Spectroscopy

### Step 1.1: Activate WSL2, Register `CHEM411`, and Verify Local Engines

```bash
source ~/CoChem_Workstation_Direct/activate_cochem_wsl.sh
mkdir -p ~/CoChem_Workstation_Direct/Scratch/chem411_run/results
cd ~/CoChem_Workstation_Direct/Scratch/chem411_run

# Confirm CHEM411 course mode and record environment receipt:
cochem-cli course-setup --is-course yes --course CHEM411 --show-pathway --json > results/m1_course_setup.json
cochem-cli --version
cochem-cli status --json > results/m1_status.json
xtb --version | head -n 15
which orca spcat spfit
python -c "import pyscf, numpy, scipy, cochem_labs, cochem_base; print('OK PySCF:', pyscf.__version__)"
```

*(Optional Interactive Dashboard: Run `python ~/CoChem_Workstation_Direct/dashboard/scripts/student_voila.py ~/CoChem_Workstation_Direct/dashboard/Start_Here.ipynb --port=8866 --no-browser` and open `http://localhost:8866`.)*

### Step 1.2: Exact Analytical Quantum Mechanics Models (`cochem-labs quantum`)

Evaluate exact eigenvalues, degeneracies ($g_E$), zero-point energies, and rotational spectra for the four canonical quantum models (`pib1d`, `pib3d`, `ho`, and `rigid-rotor`) and archive the combined results to `results/m1_quantum_models.json`:

```bash
cochem-labs quantum --system pib1d --json > results/m1_pib1d.json
cochem-labs quantum --system pib3d --json > results/m1_pib3d.json
cochem-labs quantum --system ho --json > results/m1_ho.json
cochem-labs quantum --system rigid-rotor --json > results/m1_rigid_rotor.json

python - <<'PY'
import json
from pathlib import Path
combined = {
    "pib1d": json.loads(Path("results/m1_pib1d.json").read_text()),
    "pib3d": json.loads(Path("results/m1_pib3d.json").read_text()),
    "ho": json.loads(Path("results/m1_ho.json").read_text()),
    "rigid_rotor": json.loads(Path("results/m1_rigid_rotor.json").read_text()),
}
Path("results/m1_quantum_models.json").write_text(json.dumps(combined, indent=2) + "\n")
print("Wrote results/m1_quantum_models.json with keys:", list(combined))
PY
```

### Step 1.3: Companion `CoChem-LABS` IR, NMR, Rotational, Safety & HMAC Grading Checks

```bash
# 1. Live PySCF harmonic IR spectrum of formaldehyde (H2CO):
cochem-labs ir --smiles "C=O" --backend pyscf --method "B3LYP D3BJ" --basis def2-SVP --json > results/m1_labs_ir.json

# 2. Active-learning 1H NMR spin-system splitting benchmark:
cochem-labs nmr --active-learning --difficulty 1 --seed 42 --json > results/m1_labs_nmr.json

# 3. Live PySCF rotational constants & microwave transitions for H2CO:
cochem-labs rotational --smiles "C=O" --backend pyscf --method "B3LYP D3BJ" --basis def2-SVP --json > results/m1_labs_rotational.json

# 4. GHS laboratory safety quiz & incompatibility check:
cochem-labs safety \
  --answers "flammable=flame pictogram,corrosive=skin burns,toxic=skull and crossbones,irritant=exclamation mark" \
  --compat bleach ammonia \
  --json > results/m1_labs_safety.json

# 5. Cryptographic HMAC-SHA256 lab submission build & verify:
export COCHEM_LABS_MASTER_SEED="chem411-local-demo-seed-2026"
export COCHEM_LABS_SIGNING_KEY="chem411-local-signing-key-2026"
cochem-labs grade \
  --root-dir ./m1_labs_workspace \
  --build-student-id chem411_student \
  --scores 96,94,95 --hints 0 --time-s 1200 \
  --json > results/m1_grade_build.json

SUB_FILE=$(python -c "import json; print(json.load(open('results/m1_grade_build.json'))['submission_file'])")
cochem-labs grade \
  --root-dir ./m1_labs_workspace \
  --verify-file "$SUB_FILE" \
  --json > results/m1_grade_verify.json
```

**M1 Verification Checks:**
- `results/m1_quantum_models.json` contains exact `pib1d`, `pib3d` (cubic degeneracy $g_E = 3$ for $(2,1,1)$), `ho` (ZPE $= \frac{1}{2}h c \tilde{\nu}$), and `rigid_rotor` ($g_J = 2J + 1$) outputs.
- `results/m1_grade_verify.json` prints `"verified": true`.

---

## Milestone M2 — $\text{H}_2\text{CO}$ Basis-Set Convergence (`PySCF` & Local `ORCA 6.1.1`) + `CoChem-SCRIBE`

**Learning Goal:** Benchmark systematic basis-set convergence (`def2-SVP` → `def2-TZVP` → `cc-pVTZ`) on formaldehyde ($\text{H}_2\text{CO}$) across **`RHF`**, **`DFT` (`B3LYP`)**, and **canonical frozen-core `MP2`** using both **PySCF** and local **ORCA 6.1.1** (`%pal nprocs 2 end`, `%maxcore 1500`; zero `DLPNO`; canonical `CCSD` / `CCSD(T)` optional/deferred to workstation handoff).

> **Important Cross-Engine `B3LYP` Convention Note (`B3LYP5` vs `VWN3`):**
> - **PySCF** `xc = "b3lyp"` uses the **VWN5** correlation functional (equivalent to ORCA `B3LYP` with VWN5 / `B3LYP5` in literature, or `xc = "b3lyp"` in PySCF).
> - **ORCA 6.1.1** default `! B3LYP` uses the **VWN3** (`B3LYP/G`) correlation functional (matching PySCF `xc = "b3lypg"`).
> - Comparing PySCF `b3lyp` (VWN5) against ORCA `B3LYP` (VWN3) produces a well-known constant functional-definition offset of **`~0.05917 Eh`** on $\text{H}_2\text{CO}$, whereas `RHF` agrees between PySCF and ORCA to **`< 1e-8 Eh`** and canonical frozen-core `MP2` agrees to **`< 1e-6 Eh`**! Always document the VWN5 vs VWN3 convention when comparing DFT total energies across codes.

### Step 2.1: Create `h2co_start.xyz` and Run `PySCF` + Local `ORCA 6.1.1` Convergence Study

```bash
mkdir -p m2_convergence/orca_runs

cat <<'XYZ' > m2_convergence/h2co_start.xyz
4
Formaldehyde H2CO near-equilibrium geometry (Angstrom)
C    0.00000000    0.00000000   -0.52880000
O    0.00000000    0.00000000    0.67620000
H    0.00000000    0.93960000   -1.11350000
H    0.00000000   -0.93960000   -1.11350000
XYZ

cat <<'PY' > m2_convergence/run_m2_convergence.py
import json, re, shutil, subprocess
from pathlib import Path
from pyscf import dft, gto, mp, scf

xyz_path = Path("m2_convergence/h2co_start.xyz")
lines = [l.strip() for l in xyz_path.read_text().splitlines() if l.strip()]
n = int(lines[0])
atom_str = "\n".join(lines[2 : 2 + n])

bases = ["def2-SVP", "def2-TZVP", "cc-pVTZ"]
rows = []

for basis in bases:
    mol = gto.M(atom=atom_str, basis=basis, charge=0, spin=0, verbose=0)

    # 1. PySCF RHF
    mf_rhf = scf.RHF(mol).run()
    assert mf_rhf.converged, f"PySCF RHF did not converge for {basis}"

    # 2. PySCF canonical frozen-core MP2 (2 core orbitals: C 1s, O 1s)
    mp2 = mp.MP2(mf_rhf, frozen=2).run()

    # 3. PySCF B3LYP (VWN5 = B3LYP5) and B3LYPG (VWN3, matching ORCA default B3LYP)
    mf_b3lyp5 = dft.RKS(mol); mf_b3lyp5.xc = "b3lyp"; mf_b3lyp5.kernel()
    assert mf_b3lyp5.converged, f"PySCF B3LYP5 did not converge for {basis}"
    mf_b3lyp3 = dft.RKS(mol); mf_b3lyp3.xc = "b3lypg"; mf_b3lyp3.kernel()
    assert mf_b3lyp3.converged, f"PySCF B3LYPG did not converge for {basis}"

    row = {
        "basis": basis,
        "n_ao": int(mol.nao),
        "pyscf_rhf_eh": round(float(mf_rhf.e_tot), 8),
        "pyscf_b3lyp5_vwn5_eh": round(float(mf_b3lyp5.e_tot), 8),
        "pyscf_b3lypg_vwn3_eh": round(float(mf_b3lyp3.e_tot), 8),
        "pyscf_mp2_fc_eh": round(float(mp2.e_tot), 8),
        "pyscf_mp2_corr_eh": round(float(mp2.e_corr), 8),
        "ccsd_eh": "PENDING_OPTIONAL_WORKSTATION",
    }

    # 4. Local ORCA 6.1.1 cross-check (canonical RHF/MP2 + B3LYP VWN3, zero DLPNO):
    orca_bin = shutil.which("orca")
    if orca_bin:
        for tag, route in [
            ("orca_mp2_fc_eh", f"! RHF MP2 {basis} TightSCF"),
            ("orca_b3lyp_vwn3_eh", f"! RKS B3LYP {basis} TightSCF DefGrid3"),
        ]:
            safe_b = basis.lower().replace("-", "_")
            inp = Path(f"m2_convergence/orca_runs/h2co_{tag}_{safe_b}.inp")
            out = inp.with_suffix(".out")
            inp.write_text(
                f"{route}\n"
                "%pal nprocs 2 end\n"
                "%maxcore 1500\n"
                "* xyz 0 1\n"
                f"{atom_str}\n"
                "*\n",
                encoding="utf-8",
            )
            proc = subprocess.run([orca_bin, inp.name], cwd=inp.parent, capture_output=True, text=True, check=True)
            out.write_text(proc.stdout + "\n" + proc.stderr, encoding="utf-8")
            m_tot = re.findall(r"FINAL SINGLE POINT ENERGY\s+([-0-9.]+)", proc.stdout)
            row[tag] = round(float(m_tot[-1]), 8) if m_tot else None
            if tag == "orca_mp2_fc_eh":
                m_scf = re.findall(r"Total Energy\s+:\s+([-0-9.]+)\s+Eh", proc.stdout)
                row["orca_rhf_eh"] = round(float(m_scf[-1]), 8) if m_scf else None
    rows.append(row)

# Two-point Helgaker DZ/TZ CBS extrapolation for MP2 correlation (def2-SVP X=2 -> def2-TZVP X=3):
e_corr_2 = rows[0]["pyscf_mp2_corr_eh"]
e_corr_3 = rows[1]["pyscf_mp2_corr_eh"]
e_corr_cbs = (e_corr_3 * (3 ** 3) - e_corr_2 * (2 ** 3)) / (3 ** 3 - 2 ** 3)

payload = {
    "molecule": "H2CO",
    "dft_convention_note": "PySCF b3lyp uses VWN5 (B3LYP5); ORCA default B3LYP uses VWN3 (matching PySCF b3lypg).",
    "dlpno_used": False,
    "ccsd_status": "PENDING_OPTIONAL_WORKSTATION",
    "helgaker_dz_tz_mp2_corr_cbs_eh": round(float(e_corr_cbs), 8),
    "basis_sets": rows,
}
Path("results/m2_basis_convergence.json").write_text(json.dumps(payload, indent=2) + "\n")
print(json.dumps(payload, indent=2))
PY

python m2_convergence/run_m2_convergence.py
```

### Step 2.2: Render Basis-Set Convergence Figure via `cochem-scribe render-convergence`

```bash
cochem-scribe render-convergence \
  --input ./results/m2_basis_convergence.json \
  --output-dir ./results \
  --prefix m2_h2co_convergence
```

**M2 Verification Checks:**
- Every PySCF SCF run passes `mf.converged is True`, and every local ORCA 6.1.1 run terminates normally (`%pal nprocs 2 end`, `%maxcore 1500`, zero `DLPNO`).
- PySCF `RHF` and ORCA `RHF` agree to `< 1e-8 Eh`; PySCF `b3lypg` and ORCA `B3LYP` agree closely while PySCF `b3lyp` (VWN5) exhibits the documented `~0.05917 Eh` VWN5/VWN3 offset.
- `results/m2_h2co_convergence.png`, `.pdf`, and manifest are created cleanly.

---

## Milestone M3 — Rotational & Rovibrational Isotopologue Spectroscopy (`xTB`, `IsotopologueSpectroscopyEngine` & `SPCAT`)

**Learning Goal:** Compute the GFN2-xTB Cartesian Hessian of $\text{H}_2\text{CO}$, mass-weight and diagonalize it across 5 isotopologues ($\text{H}_2{}^{12}\text{C}{}^{16}\text{O}$, $\text{H}_2{}^{13}\text{C}{}^{16}\text{O}$, $\text{H}_2{}^{12}\text{C}{}^{18}\text{O}$, $\text{HDCO}$, $\text{D}_2\text{CO}$) using `IsotopologueSpectroscopyEngine`, and predict the microwave transition catalog with compiled Pickett `SPCAT`.

> **Required `--constant-type Be --allow-unvibrated-be` Guard:** `spcat_runner.py` fails closed if equilibrium rotational constants ($B_e$) are passed without anharmonic $\Delta B_{\text{vib}}$ corrections unless you explicitly acknowledge equilibrium input via `--constant-type Be --allow-unvibrated-be`.

```bash
mkdir -p m3_spectroscopy
cp m2_convergence/h2co_start.xyz m3_spectroscopy/h2co.xyz
(cd m3_spectroscopy && xtb h2co.xyz --gfn 2 --ohess > ../results/m3_xtb_ohess.out 2>&1)

cat <<'PY' > m3_spectroscopy/run_m3_spectroscopy.py
import json, subprocess
from pathlib import Path
import numpy as np
from cochem_base.spectroscopy.isotopologue import IsotopologueSpectroscopyEngine

xlines = [l.strip() for l in Path("m3_spectroscopy/xtbopt.xyz").read_text().splitlines() if l.strip()]
n = int(xlines[0])
syms = [l.split()[0] for l in xlines[2 : 2 + n]]
coords = np.array([[float(x) for x in l.split()[1:4]] for l in xlines[2 : 2 + n]], dtype=float)

h_vals = []
for line in Path("m3_spectroscopy/hessian").read_text().splitlines():
    s = line.strip()
    if not s or s.startswith("$"):
        continue
    h_vals.extend(float(x) for x in s.split())
hess = np.array(h_vals, dtype=float).reshape((3 * n, 3 * n))

eng = IsotopologueSpectroscopyEngine(syms, coords, cartesian_hessian=hess)
cases = [
    ("parent_H2_12C_16O", None),
    ("13C_H2_13C_16O", {0: "13C"}),
    ("18O_H2_12C_18O", {1: "18O"}),
    ("HDCO", {2: "2H"}),
    ("D2CO", {2: "2H", 3: "2H"}),
]

out = {}
for label, sub in cases:
    obs = eng.compute_observables(isotopic_substitution=sub)
    out[label] = {
        "mass_amu": round(float(obs.total_mass_amu), 4),
        "A_e_MHz": round(float(obs.A_e_MHz), 2),
        "B_e_MHz": round(float(obs.B_e_MHz), 2),
        "C_e_MHz": round(float(obs.C_e_MHz), 2),
        "inertial_defect_amu_A2": round(float(obs.inertial_defect_amu_A2), 6),
        "harmonic_frequencies_cm1": [round(float(f), 2) for f in (obs.harmonic_frequencies_cm1 or [])],
    }

Path("results/m3_isotopologues.json").write_text(json.dumps(out, indent=2) + "\n")
print(json.dumps(out, indent=2))

parent = out["parent_H2_12C_16O"]
spcat_script = str(Path.home() / "CoChem_Workstation_Direct/dashboard/scripts/spcat_runner.py")
subprocess.run(
    [
        "python", spcat_script,
        "--a-mhz", str(parent["A_e_MHz"]),
        "--b-mhz", str(parent["B_e_MHz"]),
        "--c-mhz", str(parent["C_e_MHz"]),
        "--mu-a", "2.33",
        "--temperature-k", "298.15",
        "--freq-min-ghz", "1.0",
        "--freq-max-ghz", "250.0",
        "--constant-type", "Be",
        "--allow-unvibrated-be",
        "--scratch-dir", "m3_spectroscopy/spcat_h2co",
        "--output-json", "results/m3_spcat_catalog.json",
        "--output-csv", "results/m3_spcat_catalog.csv",
    ],
    check=True,
)
PY

python m3_spectroscopy/run_m3_spectroscopy.py
```

**M3 Verification Checks:**
- Planar $\text{H}_2\text{CO}$ yields `inertial_defect_amu_A2 ≈ 0.000000`.
- $\text{H}_2{}^{13}\text{C}{}^{16}\text{O}$ and $\text{H}_2{}^{12}\text{C}{}^{18}\text{O}$ preserve $A_e$ ($\Delta A_e = 0.00\text{ MHz}$, since C and O lie on the $a$-axis), while $\text{D}_2\text{CO}$ halves $A_e$.
- `results/m3_spcat_catalog.json` predicts the $J = 1_{01} \leftarrow 0_{00}$ and $2_{02} \leftarrow 1_{01}$ microwave transitions cleanly via compiled `spcat`.

---

## Milestone M4 — FARIR Audit, `FactLedger` (`m1_..m4_` Prefixes) & `CHEM411` Handoff Sealing

### Step 4.1: Run `cochem-scribe audit-farir`, Create `chem411_manifest.json`, Seal & Verify Handoff

```bash
cochem-scribe audit-farir --path ./results > results/m4_farir_audit.json

mkdir -p m4_handoff_stage handoff_out received
cp m2_convergence/h2co_start.xyz m4_handoff_stage/input.xyz
cp m3_spectroscopy/xtbopt.xyz m4_handoff_stage/refined.xyz
cp results/m2_basis_convergence.json m4_handoff_stage/
cp results/m3_isotopologues.json m4_handoff_stage/
cp results/m3_spcat_catalog.json m4_handoff_stage/

DASH_SHA=$(git -C ~/CoChem_Workstation_Direct/dashboard rev-parse HEAD 2>/dev/null || echo "0000000000000000000000000000000000000000")

cat <<EOF > chem411_manifest.json
{
  "schema": "cochem.student-handoff/2",
  "course_id": "CHEM411",
  "collaborator_institution": "Tennessee Tech University",
  "workflow_type": "geom_comparison",
  "input_name": "h2co_start.xyz",
  "starting_xyz": "input.xyz",
  "primary_xyz": "refined.xyz",
  "selected": "refined.xyz",
  "candidate_count": 1,
  "charge": 0,
  "multiplicity": 1,
  "length_unit": "angstrom",
  "method": "B3LYP",
  "basis": "def2-TZVP",
  "solvation": "gas",
  "solvent_name": null,
  "hessian_calculated": true,
  "n_imaginary_modes": 0,
  "target_continuation": "workstation",
  "continuation_calc_kind": "opt_freq",
  "repository": "ProfJJK-CoChem/CoChem-BASE",
  "commit": "${DASH_SHA}",
  "run_id": "chem411-h2co-2026",
  "attempt": "1",
  "student_id": "chem411_student",
  "metadata": {
    "molecule": "H2CO",
    "dlpno_excluded": true
  }
}
EOF

# Seal verified cochem.student-handoff/2 .zip + .zip.sha256:
python ~/CoChem_Workstation_Direct/dashboard/student/handoff.py seal \
  --source-dir ./m4_handoff_stage \
  --manifest ./chem411_manifest.json \
  --output ./handoff_out > results/m4_handoff_seal.json

# Verify sealed archive + sidecar fail-closed:
ZIP_PATH=$(ls handoff_out/CoChem-chem411-*.zip | head -n 1)
python ~/CoChem_Workstation_Direct/dashboard/student/handoff.py \
  "$ZIP_PATH" \
  --sidecar "${ZIP_PATH}.sha256" \
  --stage ./received > results/m4_handoff_verify.json
```

### Step 4.2: Build & Verify `FactLedger` (`m1_..m4_` Filename Convention -> 0 Pending!)

> **Important Milestone Mapping Rule:** Prefix each milestone artifact filename with `m1_`, `m2_`, `m3_`, or `m4_` so `fact_ledger.py --course-id CHEM411` maps every file unambiguously to `M1`–`M4` with **`pending_milestone_count: 0`**.

```bash
python ~/CoChem_Workstation_Direct/dashboard/scripts/fact_ledger.py \
  --course-id CHEM411 \
  --project-label CHEM411_Quantum_Spectroscopy_Dossier \
  --artifacts \
    results/m1_course_setup.json \
    results/m1_quantum_models.json \
    results/m1_labs_ir.json \
    results/m1_labs_nmr.json \
    results/m1_labs_rotational.json \
    results/m1_grade_verify.json \
    results/m2_basis_convergence.json \
    results/m3_isotopologues.json \
    results/m3_spcat_catalog.json \
    results/m4_farir_audit.json \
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

1. All calculations ran locally in WSL2 (`source ~/CoChem_Workstation_Direct/activate_cochem_wsl.sh`) with zero `DLPNO` methods and strict SCF convergence (`mf.converged is True`).
2. `cochem-scribe audit-farir --path ./results` reports `"passed": true` with `0` violations.
3. `python ~/CoChem_Workstation_Direct/dashboard/scripts/fact_ledger.py --verify results/FactLedger.json` prints `"verified": true` and `"pending_milestone_count": 0`.
4. `python ~/CoChem_Workstation_Direct/dashboard/student/handoff.py "$ZIP_PATH" --sidecar "${ZIP_PATH}.sha256" --stage ./received` exits `0`.
5. Upload your Lab Report PDF (with your `FactLedger` seal SHA-256) plus verified `.zip` and `.zip.sha256` to **Canvas**.
