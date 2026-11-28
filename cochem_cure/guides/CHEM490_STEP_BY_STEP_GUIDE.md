# CHEM 490 Directed Research — Step-by-Step Student Guide (Cumberland University)

Welcome to **CHEM 490 Directed Research in Computational Chemistry** at **Cumberland University** (Dr. Joshua J. Klaassen), partnering with **Tennessee Tech University** (external CP-FTMW / GruLab SURF microwave spectroscopy collaborator).

This is your **single end-to-end guide** for Weeks 1–16 (`M1`–`M4`) of CHEM 490. Every local WSL2 activation step, ORCA 6.1.1 / VPT2 deck, CREST 3.0.2 flag, workstation runner handoff manifest, and analysis CLI command below matches the live `CoChem-BASE` and `CoChem-CURE` (`cochem.course-provider/1`) architecture verbatim.

> **Course Architecture & Boundaries (Read First):**
> - **Authoritative Course Registry (`CoChem-CURE` ↔ `CoChem-BASE`):** Course profiles, selections, milestones, and pathways live authoritatively in **`ProfJJK-CoChem/CoChem-CURE`** (`cochem-cure 5.0.0`, `cochem.course-provider/1`) and are loaded dynamically by **`CoChem-BASE`** when you answer **Yes** to *"Is this a course?"*.
> - **Primary Execution Stack (Local WSL2):** CHEM 490 runs locally in **WSL2 Ubuntu** via `source ~/CoChem_Workstation_Direct/activate_cochem_wsl.sh` using `PySCF`, `xTB`, `CREST 3.0.2`, `ORCA 6.1.1` (local `revDSD-PBEP86-D4/2021` + standalone hybrid-DFT VPT2), `TOPOS`, `BENCH`, `TORQ`, `GEOM`, `SCRIBE`, `spfit`/`spcat`, plus the optional `CoChem-SPYFY` add-on (`bash ~/CoChem_Workstation_Direct/dashboard/scripts/install_optional_spyfy.sh`).
> - **Script Paths:** Always invoke dashboard scripts via `~/CoChem_Workstation_Direct/dashboard/scripts/...` and `~/CoChem_Workstation_Direct/dashboard/student/...` so every command runs cleanly from your own scratch directory.
> - **Deprecated / Retired Compute Surfaces:** `classroom50`, GitHub Codespaces, and GitHub Actions compute are **deprecated** in favor of local WSL2 workstations. `CoChem-ORACLE` is the **zero-LLM Student Data Auditing Model**.
> - **High-End Coupled-Cluster Handoff (`cochem_workstation_job_runner`):** Higher-end canonical **`CCSD`** and **`CCSD(T)`** calculations (and `CCSD(T)/CBS` extrapolations) are submitted via **`cochem_workstation_job_runner`** using verified `cochem.student-handoff/2` bundles. **`DLPNO-CCSD(T)` is strictly BANNED under Pipeline 5.0.0 (`DLPNOExclusionFirewall`)** — use canonical `CCSD` / `CCSD(T)` or local `revDSD-PBEP86-D4/2021` instead.

---

## Plain-English CHEM 490 Student ↔ Professor Research Handoff

- **What you run locally in WSL2:** Conformer searches (`CREST 3.0.2`), `xTB` / `PySCF` screening, local ORCA 6.1.1 **`revDSD-PBEP86-D4/2021`** equilibrium geometries (`Opt NumFreq`) and standalone hybrid-DFT **B3LYP-D4/def2-TZVPP** **`VPT2`** anharmonic rotational/vibrational corrections, plus `TOPOS`, `BENCH`, `TORQ`, `GEOM`, `SCRIBE`, and `spfit`/`spcat` analysis.
- **What you hand off to `cochem_workstation_job_runner`:** Seal your verified `cochem.student-handoff/2` `.zip` + `.zip.sha256` bundle (`~/CoChem_Workstation_Direct/dashboard/student/handoff.py seal` with `course_id: "CHEM490"`, `target_continuation: "workstation"`) so Dr. Klaassen can run higher-end canonical **`CCSD` / `CCSD(T)`** or **`revDSD`** calculations on Cumberland University's department research computers (`DLPNO-CCSD(T)` is banned under Pipeline 5.0.0 `DLPNOExclusionFirewall`).
- **What Dr. Klaassen hands back to you:** Converged canonical ORCA `.out`/`.xyz` files (for example, `professor_orca_return_h2o_ccsd.out`) for local parsing and Helgaker CBS extrapolation with `cochem-bench`, plus experimental rotational spectroscopy data from our **Tennessee Tech University** CP-FTMW collaborators for Kraitchman $r_s$, weighted $r_0$, and Pickett `spfit`/`spcat` analysis.

---

## Stage 1 (Milestone M1, Weeks 1–4) — Local WSL2 Workstation Setup & Optional Voilà Dashboard

### Step 1.1: Activate the Pre-Provisioned WSL2 Environment & Register `CHEM490`

```bash
source ~/CoChem_Workstation_Direct/activate_cochem_wsl.sh
mkdir -p ~/CoChem_Workstation_Direct/Scratch/chem490_run/results
cd ~/CoChem_Workstation_Direct/Scratch/chem490_run

cochem-cli course-setup --is-course yes --course CHEM490 --show-pathway --json > results/m1_course_setup.json
cochem-cli status --json > results/m1_status.json
cochem-cli audit
cochem-cli addons
xtb --version | head -n 15
crest --version | head -n 15
which xtb crest orca spfit spcat topos cochem-bench cochem-torq cochem-geom cochem-scribe
python -c "import cochem_base, pyscf, cochem_bench, cochem_scribe; print('PySCF', pyscf.__version__)"
```

### Step 1.2: Optional Local Voilà Browser Dashboard (`port 8866`)

To use the four-tab Voilà GUI (`1 · Setup`, `2 · Add your molecule`, `3 · Run assigned calculation`, `4 · Read and save results`) locally on WSL2:

```bash
python ~/CoChem_Workstation_Direct/dashboard/scripts/student_voila.py \
  ~/CoChem_Workstation_Direct/dashboard/Start_Here.ipynb \
  --port=8866 --no-browser
```

Open `http://localhost:8866` in your browser, confirm **Local computer (Linux)** is selected, upload `.xyz` inputs, run `xTB` or `PySCF` calculations, and download verified `.zip` bundles.

---

## Stage 2 (Milestone M2, Weeks 5–8) — Local WSL2 `revDSD-PBEP86-D4/2021` + Split `Opt` / `VPT2` Workflow (ORCA 6.1.1)

Local WSL2 workstations with ORCA 6.1.1 support publication-grade double-hybrid equilibrium geometries and VPT2 anharmonic rotational/vibrational corrections for small complexes.

> **Four Mandatory ORCA 6.1.1 Deck Rules (Method Matrix §4.4 & E2E Verified):**
> 1. **Space-separated dispersion keyword:** ORCA 6.1.1 requires space-separated **`B3LYP D4`** on the `!` route line (hyphenated `B3LYP-D4` as an ORCA keyword causes fatal exit 4; note that `revDSD-PBEP86-D4/2021` is a single compound functional name with the mandatory `/2021` suffix).
> 2. **Split `Opt` and `VPT2` into TWO separate decks:** Combining `Opt` and `VPT2` on the same ORCA 6.1.1 route line runs geometry optimization only and **silently skips the entire VPT2 anharmonic module**! Always optimize first (`Opt`), then run a standalone `! ... VPT2` job on the converged `.xyz`.
> 3. **Use `Opt` only (never `TightOpt`):** `TightOpt` is forbidden by Method Matrix §4.4 (`TIGHTOPT_FORBIDDEN`). Use `! ... Opt` with `TightSCF DefGrid3`.
> 4. **WSL2 resource limits & RIJCOSX:** Always use **`%pal nprocs 2 end`** and **`%maxcore 1500`** on student WSL2 hosts, and include **`RIJCOSX AutoAux`** on `revDSD-PBEP86-D4/2021` and **`RIJCOSX def2/J`** on `B3LYP D4`.

### Step 2.1: Materialize Starter Geometry & Run Double-Hybrid Equilibrium Geometry (`revDSD-PBEP86-D4/2021` + `RIJCOSX AutoAux`)

Materialize `h2co_start.xyz` (and `hcooh_start.xyz`, `hcooh_water_dimer.xyz`, `ethanol_start.xyz`) locally via `student/starter_inputs.py --write-dir .`. Typical wall time for a 4–5 atom molecule (e.g., $\text{H}_2\text{CO}$ or $\text{HCOOH}$) with `def2-TZVPP RIJCOSX AutoAux` is **~54–65 seconds** locally in WSL2:

```bash
python ~/CoChem_Workstation_Direct/dashboard/student/starter_inputs.py --write-dir .
```

```orca
# Save as m2_revdsd_opt.inp
! revDSD-PBEP86-D4/2021 def2-TZVPP RIJCOSX AutoAux TightSCF DefGrid3 Opt NumFreq
%pal nprocs 2 end
%maxcore 1500
* xyzfile 0 1 h2co_start.xyz
```

```bash
orca m2_revdsd_opt.inp > results/m2_revdsd_opt.out
```

### Step 2.2: Anharmonic VPT2 Vibrational & Rotational Corrections ($\Delta B_{\text{vib}}$) — Two-Step Split Decks

- **Important ORCA 6.1.1 Limitation:** ORCA 6.1.1 removed **analytic MP2 Hessians**, so native `! VPT2` cannot run directly on double-hybrid `revDSD-PBEP86-D4/2021`.
- Use **one of two verified local WSL2 VPT2 routes**:
  - **Route A (Composite Hybrid-DFT Native `VPT2`, ~4.2–5.5 min for 4–5 atoms):** Combine the `revDSD-PBEP86-D4/2021` equilibrium rotational constants $B_e$ with anharmonic $\Delta B_{\text{vib}}$ from a two-step **B3LYP-D4/def2-TZVPP** calculation (`Opt` deck followed by a standalone `VPT2` deck) to form $B_0 = B_e(\text{revDSD}) + \Delta B_{\text{vib}}(\text{B3LYP-D4})$.
  - **Route B (External Displaced-`NumFreq` VPT2 at `revDSD-PBEP86-D4/2021`, ~16–22 min):** Run displaced numerical Hessians (`NumFreq`) externally around the `revDSD-PBEP86-D4/2021` minimum when pure double-hybrid anharmonic cubic/quartic force constants are required.

**Deck 2A — Optimize at `B3LYP D4 / def2-TZVPP` (`Opt` ONLY):**

```orca
# Save as m2_b3lyp_d4_opt.inp
! B3LYP D4 def2-TZVPP RIJCOSX def2/J TightSCF DefGrid3 Opt
%pal nprocs 2 end
%maxcore 1500
* xyzfile 0 1 m2_revdsd_opt.xyz
```

**Deck 2B — Standalone `VPT2` at the converged `m2_b3lyp_d4_opt.xyz` (NO `Opt` keyword!):**

```orca
# Save as m2_b3lyp_d4_vpt2.inp
! B3LYP D4 def2-TZVPP RIJCOSX def2/J TightSCF DefGrid3 VPT2
%pal nprocs 2 end
%maxcore 1500
* xyzfile 0 1 m2_b3lyp_d4_opt.xyz
```

```bash
orca m2_b3lyp_d4_opt.inp > results/m2_b3lyp_d4_opt.out
orca m2_b3lyp_d4_vpt2.inp > results/m2_b3lyp_d4_vpt2.out
```

---

## Stage 3 — Week-by-Week CHEM 490 Local WSL2 CLI Reference

### Week 5 (M2) — Conformer Discovery (`CoChem-TOPOS`, `xTB`, `CREST 3.0.2`)

Always pass **`--legacy --xnam "$(which xtb)" --nocross`** when running CREST 3.0.2:

```bash
topos --help
xtb h2o_hf_dimer.xyz --opt tight --gfn 2
crest h2o_hf_dimer.xyz --gfn2 --nci --legacy --xnam "$(which xtb)" --nocross -T 2 > results/m2_crest_nci.out 2>&1
```

### Week 6 (M2) — ORCA Output Parsing & CBS Extrapolation (`CoChem-BENCH`)

Parse returned canonical workstation ORCA outputs (such as `professor_orca_return_h2o_ccsd.out`) and perform two-point Helgaker CBS extrapolation:

```bash
cochem-bench parse-orca results/m2_revdsd_opt.out > results/m2_bench_revdsd.json
cochem-bench audit --help
```

### Weeks 7–8 (M2) — 1D Torsional PES & Anharmonic Analysis (`CoChem-TORQ`)

Scan torsional coordinates and extract VPT2 rotational constants & quartic centrifugal distortion constants:

```bash
cochem-torq --help
```

### Weeks 9–10 (M3) — Weighted $r_0$, Kraitchman $r_s$, 8–18 GHz CP-FTMW Prediction & Optional `CoChem-SPYFY`

Use `cochem-geom` for weighted $r_0$ fitting, `kraitchman_rs.py --course-id CHEM490` for exact rigid-rotor Kraitchman single-substitution $|r_s|$ coordinates (honestly flagging Costain imaginary coordinates where $r_s^2 < 0$), and `spcat_runner.py` for 8–18 GHz CP-FTMW predictions at $T_{\text{rot}} = 2.0\text{ K}$:

```bash
# 1. Weighted r_0 benchmark (non-CCSD local fit):
cochem-geom benchmark-h2o --output-json results/m3_geom_h2o.json

# 2. Kraitchman |r_s| substitution coordinates (flags imaginary r_s^2 < 0 honestly as null):
python ~/CoChem_Workstation_Direct/dashboard/scripts/kraitchman_rs.py \
  --parent-abc 835840.3 435351.7 278139.8 \
  --iso-abc 701931.5 272912.6 192055.2 \
  --parent-mass-amu 18.010565 \
  --delta-mass-amu 1.006277 \
  --course-id CHEM490 \
  --label H2O_HDO \
  --output-json results/m3_h2o_hdo_kraitchman.json \
  --output-md results/m3_h2o_hdo_kraitchman.md

# 3. 8-18 GHz CP-FTMW Pickett SPCAT prediction at T_rot = 2.0 K:
python ~/CoChem_Workstation_Direct/dashboard/scripts/spcat_runner.py \
  --a-mhz 410000 --b-mhz 7260 --c-mhz 7140 \
  --mu-a 4.07 --temperature-k 2.0 \
  --freq-min-ghz 8.0 --freq-max-ghz 18.0 \
  --constant-type Be --allow-unvibrated-be \
  --output-json results/m3_h2o_hf_8_18ghz.json \
  --output-csv results/m3_h2o_hf_8_18ghz.csv

# 4. Optional CoChem-SPYFY / GruLab SURF rotational-fitting add-on:
bash ~/CoChem_Workstation_Direct/dashboard/scripts/install_optional_spyfy.sh
cochem-spyfy info
```

*(Remember Method Matrix §3.0: distinguish equilibrium $B_e$ from vibrationally corrected ground-state $B_0 = B_e + \Delta B_{\text{vib}}$ before comparing with Tennessee Tech CP-FTMW line frequencies.)*

---

## Stage 4 (Milestone M4, Weeks 11–16) — `CoChem-SCRIBE`, `chem490_manifest.json`, `handoff.py seal` & `FactLedger`

### Step 4.1: Publication Figures & FARIR Audit (`CoChem-SCRIBE`)

```bash
cochem-scribe render-geom \
  --input ./results/m3_geom_h2o.json \
  --out-png ./results/m4_geom_h2o.png \
  --out-pdf ./results/m4_geom_h2o.pdf \
  --manifest ./results/m4_geom_h2o_manifest.json

cochem-scribe audit-farir --path ./results > results/m4_farir_audit.json
```

### Step 4.2: Create `chem490_manifest.json`, Seal & Verify `cochem.student-handoff/2` (`cochem_workstation_job_runner`)

Seal your converged geometry for higher-end canonical **`CCSD` / `CCSD(T)`** or **`revDSD`** continuation on `cochem_workstation_job_runner` (strict `DLPNOExclusionFirewall` — zero DLPNO):

```bash
mkdir -p m4_handoff_stage handoff_out received
cp h2co_start.xyz m4_handoff_stage/input.xyz
cp m2_revdsd_opt.xyz m4_handoff_stage/revdsd_opt.xyz
cp results/m2_bench_revdsd.json m4_handoff_stage/

DASH_SHA=$(git -C ~/CoChem_Workstation_Direct/dashboard rev-parse HEAD 2>/dev/null || echo "0000000000000000000000000000000000000000")

cat <<EOF > chem490_manifest.json
{
  "schema": "cochem.student-handoff/2",
  "course_id": "CHEM490",
  "collaborator_institution": "Tennessee Tech University",
  "workflow_type": "vpt2_anharmonic",
  "input_name": "h2co_start.xyz",
  "starting_xyz": "input.xyz",
  "primary_xyz": "revdsd_opt.xyz",
  "selected": "revdsd_opt.xyz",
  "candidate_count": 1,
  "charge": 0,
  "multiplicity": 1,
  "length_unit": "angstrom",
  "method": "revDSD-PBEP86-D4/2021",
  "basis": "def2-TZVPP",
  "solvation": "gas",
  "solvent_name": null,
  "hessian_calculated": true,
  "n_imaginary_modes": 0,
  "target_continuation": "workstation",
  "continuation_calc_kind": "revdsd",
  "repository": "ProfJJK-CoChem/CoChem-BASE",
  "commit": "${DASH_SHA}",
  "run_id": "chem490-h2co-2026",
  "attempt": "1",
  "student_id": "chem490_researcher",
  "metadata": {
    "dlpno_excluded": true,
    "optional_workstation_upgrade": "canonical CCSD(T)/cc-pVTZ"
  }
}
EOF

# Seal verified cochem.student-handoff/2 .zip + .zip.sha256:
python ~/CoChem_Workstation_Direct/dashboard/student/handoff.py seal \
  --source-dir ./m4_handoff_stage \
  --manifest ./chem490_manifest.json \
  --output ./handoff_out > results/m4_handoff_seal.json

# Verify sealed archive + SHA-256 sidecar fail-closed:
ZIP_PATH=$(ls handoff_out/CoChem-chem490-*.zip | head -n 1)
python ~/CoChem_Workstation_Direct/dashboard/student/handoff.py \
  "$ZIP_PATH" \
  --sidecar "${ZIP_PATH}.sha256" \
  --stage ./received > results/m4_handoff_verify.json
```

### Step 4.3: Build & Verify `FactLedger` (`m1_..m4_` Filename Convention -> 0 Pending!)

> **Important Milestone Mapping Rule:** Prefix milestone artifact filenames with `m1_`, `m2_`, `m3_`, and `m4_` so `fact_ledger.py --course-id CHEM490` maps every artifact unambiguously to `M1`–`M4` with **`pending_milestone_count: 0`**.

```bash
python ~/CoChem_Workstation_Direct/dashboard/scripts/fact_ledger.py \
  --course-id CHEM490 \
  --project-label CHEM490_Capstone_Research_Dossier \
  --artifacts \
    results/m1_course_setup.json \
    results/m1_status.json \
    results/m2_revdsd_opt.out \
    results/m2_b3lyp_d4_vpt2.out \
    results/m2_bench_revdsd.json \
    results/m3_geom_h2o.json \
    results/m3_h2o_hdo_kraitchman.json \
    results/m3_h2o_hf_8_18ghz.json \
    results/m4_geom_h2o_manifest.json \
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

## Troubleshooting Quick Reference

| Symptom | Cause & Fix |
| --- | --- |
| ORCA 6.1.1 rejects `revDSD-PBEP86-D4` | ORCA 6.1.1 requires the explicit `/2021` functional keyword plus `RIJCOSX AutoAux`: `! revDSD-PBEP86-D4/2021 def2-TZVPP RIJCOSX AutoAux TightSCF DefGrid3 Opt NumFreq`. |
| ORCA 6.1.1 exits `4` on hyphenated B3LYP dispersion | ORCA 6.1.1 requires space-separated **`B3LYP D4`** on the `!` route line (`! B3LYP D4 def2-TZVPP RIJCOSX def2/J TightSCF DefGrid3`). |
| ORCA 6.1.1 finishes optimization but prints no VPT2 output | Combining `Opt` and `VPT2` on one ORCA 6 route line skips the VPT2 module. Split into a separate `Opt` deck followed by a standalone `VPT2` deck reading the converged `.xyz`. |
| ORCA 6.1.1 fails on `! revDSD-PBEP86-D4/2021 VPT2` | ORCA 6.1.1 removed analytic MP2 Hessians. Use composite `revDSD-PBEP86-D4/2021` geometry (~54 s) + standalone hybrid DFT `B3LYP D4` `VPT2` (~4.2–5.5 min), or external displaced-`NumFreq` VPT2 (~16–22 min). |
| CREST 3.0.2 cannot locate `xtb` or hangs in GC | Pass `--legacy --xnam "$(which xtb)" --nocross` on every CREST 3.0.2 command. |
| `spcat_runner.py` fails on unvibrated `Be` or reports `PENDING` | Activate WSL2 first (`source ~/CoChem_Workstation_Direct/activate_cochem_wsl.sh`) and pass `--constant-type Be --allow-unvibrated-be` when supplying equilibrium $B_e$ constants without $\Delta B_{\text{vib}}$. |
| Imaginary Kraitchman coordinate (`r_s^2 < 0`) | Real physical Costain zero-point vibrational effect near a principal axis or symmetry plane (for example, $c$-axis of planar $\text{H}_2\text{O}$). Report `null` / `IMAGINARY` honestly; never replace with `0.0`. |
