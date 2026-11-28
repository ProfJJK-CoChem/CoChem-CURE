# CHEM 312L Step-by-Step Student Guide (Cumberland University)

Welcome to **CHEM 312 / 312L Organic Chemistry II Laboratory** at **Cumberland University** (Dr. Joshua J. Klaassen), partnering with **Tennessee Tech University** (external CP-FTMW microwave spectroscopy collaborator).

This is your **single end-to-end guide** from Day 1 through Milestone 4 (`M1`–`M4`). Every local WSL2 activation command, script path, CREST flag, manifest schema, and handoff step below matches the live `CoChem-BASE` and `CoChem-CURE` (`cochem.course-provider/1`) repositories verbatim.

> **Course Architecture & Boundaries (Read First):**
> - **Authoritative Course Registry (`CoChem-CURE` ↔ `CoChem-BASE`):** Course profiles, selections, milestones, and pathways live authoritatively in **`ProfJJK-CoChem/CoChem-CURE`** (`cochem-cure 5.0.0`, `cochem.course-provider/1`) and are loaded dynamically by **`CoChem-BASE`** when you answer **Yes** to *"Is this a course?"*.
> - **Primary Execution Stack (Local WSL2):** CHEM 312L runs locally in **WSL2 Ubuntu** (`source ~/CoChem_Workstation_Direct/activate_cochem_wsl.sh`) using authentic open-source engines (`PySCF`, `xTB`, `CREST 3.0.2`, `AIMNet2`, `SPCAT`, `TOPOS`, `TORQ`, `CoChem-KINETIC`, `CoChem-SCRIBE`).
> - **Script & Starter Input Paths:** Always reference dashboard scripts and starter geometries via `~/CoChem_Workstation_Direct/dashboard/...` so every command executes cleanly from your scratch workspace.
> - **Deprecated / Retired Compute Surfaces:** Legacy `classroom50`, GitHub Codespaces, and GitHub Actions compute workflows are **deprecated** in favor of local WSL2 execution (historical workflow references are kept at the bottom strictly for archival compatibility). `DLPNO-CCSD(T)` is banned under Pipeline 5.0.0. `CoChem-ORACLE` is the **zero-LLM Student Data Auditing Model**.
> - **All Submissions Go to Canvas:** Every Milestone PDF (`M1`–`M4`) and verified `cochem.student-handoff/2` `.zip` + `.zip.sha256` bundle is submitted through your **Canvas** assignment.
> - **Standardized Lab Conventions:** Nicolet iS50 diamond ATR-FTIR spectra are recorded at **`0.5 cm^-1` resolution** (`n_1 = 2.417`, `45.0 deg`). Your AI disclosure log is **`AI_Usage_Log.md`** (starter template committed at the root of `~/CoChem_Workstation_Direct/dashboard`).

---

## Plain-English Organic Chemistry 2 Professor Handoff Box

- **What you submit to your professor:** Upload your Milestone PDF (with your local Commit SHA, `FactLedger` SHA-256, and `AI_Usage_Log.md`) **and** your verified `cochem.student-handoff/2` `.zip` + `.zip.sha256` bundle to the **Canvas assignment**.
- **What your professor does with it (in Organic Chemistry 2 terms):** Verifies your SHA-256 hashes, grades your rubric (with `CoChem-ORACLE` zero-LLM Student Data Auditing Model checks), and runs high-precision quantum chemistry calculations (canonical coupled-cluster theory via `cochem_workstation_job_runner`) on Cumberland's department research computers using your verified 3D structures to pin down subtle hydrogen-bond strengths, exact transition-state barrier heights, and microwave rotational constants.
- **What your professor hands back to you:** Graded Canvas rubric feedback, the unblinded Week 12 research-grade reference key (so you can compare your DFT energies, carbonyl shifts, and barriers against high-accuracy theory), and the Tennessee Tech University CP-FTMW spectroscopy collaborator's experimental rotational comparison for your M3/M4 report and poster.

---

## Stage 0 — Day-1 Local WSL2 Setup (5 Minutes)

### Step 1: Activate the Pre-Provisioned WSL2 Environment & Register `CHEM312L`

1. Open your **WSL2 Ubuntu** terminal, activate the CoChem workstation stack, and create your scratch directory:

```bash
source ~/CoChem_Workstation_Direct/activate_cochem_wsl.sh
mkdir -p ~/CoChem_Workstation_Direct/Scratch/chem312_run/{data,results}
cd ~/CoChem_Workstation_Direct/Scratch/chem312_run

cochem-cli course-setup --is-course yes --course CHEM312L --show-pathway --json > results/m1_course_setup.json
```

2. Verify local binaries and Python engines are live on `PATH` (using `head -n 15` so full version lines are visible):

```bash
cochem-cli --version
xtb --version | head -n 15
crest --version | head -n 15
which spcat spfit
python -c "import pyscf, numpy, scipy, cochem_base; print('OK PySCF:', pyscf.__version__)"
```

3. Starter folders and templates are available under `~/CoChem_Workstation_Direct/dashboard/`:
   - `AI_Usage_Log.md` — Fill in as you complete `M1`–`M4`.
   - `targets/team_card.yaml` — Record your team's assigned molecule, dimer, and reaction inputs.
   - `student/starter_inputs.py` — Materializes verified starter geometries (`hcooh_start.xyz`, `hcooh_water_dimer.xyz`, `ethanol_start.xyz`, `h2co_start.xyz`) directly into your scratch directory (`--write-dir .`).
   - `data/` — Place your wet-lab Nicolet iS50 ATR-FTIR `.csv` files here.
   - `results/` — Save all local script outputs (`.csv`, `.json`, `.md`, `FactLedger.*`) here.

### Step 2: Materialize Starter Geometries & Run Your Day-1 Local Smoke Test (`ethanol_start.xyz`)

Materialize all four verified starter `.xyz` inputs locally with `starter_inputs.py --write-dir .`, then run a quick local conformer check using **CREST 3.0.2** with the mandatory `--legacy --xnam "$(which xtb)" --nocross` flags:

```bash
mkdir -p ~/CoChem_Workstation_Direct/Scratch/chem312_day1
cd ~/CoChem_Workstation_Direct/Scratch/chem312_day1
python ~/CoChem_Workstation_Direct/dashboard/student/starter_inputs.py --write-dir .
crest ethanol_start.xyz --gfn2 --legacy --xnam "$(which xtb)" --nocross -T 2 --quick > crest_ethanol.out 2>&1
```

*(Optional Voilà GUI: launch `python ~/CoChem_Workstation_Direct/dashboard/scripts/student_voila.py ~/CoChem_Workstation_Direct/dashboard/Start_Here.ipynb --port=8866 --no-browser` and open `http://localhost:8866`.)*

---

## Local WSL2 Course Calculation Commands (`M1`–`M4`)

### M1 (Weeks 1–4) — Conformers, MLFF Screening & CPU PySCF (`student/conformers.py` + `CREST 3.0.2`)

First materialize `hcooh_start.xyz`, `hcooh_water_dimer.xyz`, `ethanol_start.xyz`, and `h2co_start.xyz` in your scratch directory using `student/starter_inputs.py --write-dir .`. Always pass **`--legacy --xnam "$(which xtb)" --nocross`** whenever invoking `crest` 3.0.2 directly:

```bash
cd ~/CoChem_Workstation_Direct/Scratch/chem312_run
python ~/CoChem_Workstation_Direct/dashboard/student/starter_inputs.py --write-dir .

# Direct CREST 3.0.2 conformer search (monomer):
crest ./hcooh_start.xyz \
  --gfn2 --legacy --xnam "$(which xtb)" --nocross -T 2 > results/m1_crest_hcooh.out 2>&1

# Integrated conformer + charge-aware AIMNet2/MACE + CPU PySCF pipeline:
python ~/CoChem_Workstation_Direct/dashboard/student/conformers.py \
  --xyz ./hcooh_start.xyz \
  --charge 0 --multiplicity 1 \
  --mlff auto --method B3LYP-D3BJ --basis def2-SVP \
  --solvation gas --frequencies \
  --course-id CHEM312 \
  --output-dir results/m1_hcooh
```

*(Note: `student/conformers.py` supports both `--xyz`/`--output-dir` flags and legacy positional `filename work output` arguments. For Week 10 NAS reaction profiles, run `cochem-kinetic rxn-profile` locally with `$COCHEM_AIMNET_PYTHON` exported by `activate_cochem_wsl.sh`.)*

---

## Local WSL2 Analysis CLI Cheat-Sheet (`M2`–`M4` Real Scripts)

Run these commands directly inside your activated WSL2 terminal (`~/CoChem_Workstation_Direct/Scratch/chem312_run`). Every command below is copy-pasteable and uses verified dashboard script paths and flags.

### 1. M2 — Kramers–Kronig ATR-FTIR Correction (`scripts/kk_atr_correct.py`)

Corrects optical red-shifts in single-bounce diamond ATR-FTIR spectra (`0.5 cm^-1` resolution, `n_1 = 2.417`, `45.0 deg`):

```bash
python ~/CoChem_Workstation_Direct/dashboard/scripts/kk_atr_correct.py \
  --input data/nicolet_is50_hcooh_atr.csv \
  --n-inf 1.3714 \
  --angle-deg 45.0 \
  --n-crystal 2.417 \
  --output-csv results/m2_hcooh_kk.csv \
  --output-json results/m2_hcooh_kk.json
```

*(Backward-compatible shorthand aliases `--csv`, `--angle`, `--crystal diamond` (`diamond`/`znse`/`ge`), and `--out` are also accepted and produce identical output.)*

### 2. M3 — 2×2 Martin Fermi Resonance Deperturbation (`scripts/fermi_deperturb.py`)

Recovers unperturbed $\nu_1^0$, dark overtone $2\nu_2^0$, coupling $|W|$, and mixing angle $\theta$ from an observed Fermi doublet:

```bash
python ~/CoChem_Workstation_Direct/dashboard/scripts/fermi_deperturb.py \
  --nu-plus 1742.0 \
  --nu-minus 1712.0 \
  --intensity-ratio 0.65 \
  --label HCOOH_CO_dyad \
  --output-json results/m3_fermi_dyad.json \
  --output-md results/m3_fermi_dyad.md
```

### 3. M3 — 1:1 NCI Dimer, PySCF Counterpoise BSSE (`student/bsse_counterpoise.py`) & Complexation Shift (`scripts/vdw_titration_diff.py`)

Run CREST NCI dimer discovery, compute the Boys–Bernardi counterpoise BSSE interaction energy in PySCF (`student/bsse_counterpoise.py`), and evaluate the 1:1 carbonyl complexation shift (using `--co-window 1650,1950` so unscaled `B3LYP-D3BJ/def2-SVP` C=O stretches near `1871 cm^-1` are captured cleanly; unmeasured experimental slots remain honestly `PENDING`):

```bash
# 1. CREST 3.0.2 NCI dimer search:
crest ./hcooh_water_dimer.xyz \
  --gfn2 --nci --legacy --xnam "$(which xtb)" --nocross -T 2 > results/m3_crest_nci.out 2>&1

# 2. Pure-PySCF Boys-Bernardi counterpoise BSSE (HCOOH atoms 0-4, H2O atoms 5-7):
python ~/CoChem_Workstation_Direct/dashboard/student/bsse_counterpoise.py \
  --dimer-xyz ./hcooh_water_dimer.xyz \
  --frag-a-atoms 0,1,2,3,4 \
  --frag-b-atoms 5,6,7 \
  --method B3LYP-D3BJ \
  --basis def2-SVP \
  --output-json results/m3_bsse_counterpoise.json

# 3. 1:1 complexation shift & titration table:
python ~/CoChem_Workstation_Direct/dashboard/scripts/vdw_titration_diff.py \
  --complex-label "HCOOH...H2O" \
  --monomer-json results/m1_hcooh/pyscf.json \
  --bsse-json results/m3_bsse_counterpoise.json \
  --co-window 1650,1950 \
  --output-csv results/m3_vdw_diff.csv \
  --output-md results/m3_vdw_diff.md \
  --output-json results/m3_vdw_diff.json
```

*(Note: `--dimer-json results/m3_dimer_ir.json` is optional if you also run a separate dimer frequency calculation. Add `--exp-monomer-csv data/monomer_atr.csv --exp-complex-csv data/complex_atr.csv --kk-correct` once experimental titration spectra are collected.)*

### 4. M3 — 6-Shard Barone GVPT2 (`scripts/gvpt2_shard_runner.py`) & Week 10 NAS Kinetics (`cochem-kinetic`)

Run all 6 deterministic displaced-geometry GVPT2 shards locally in WSL2, aggregate fail-closed into `gvpt2_shard_manifest.json`, and run your Week 10 NAS reaction profile with `cochem-kinetic`:

```bash
# Plan K=6 displaced-geometry shards:
python ~/CoChem_Workstation_Direct/dashboard/scripts/gvpt2_shard_runner.py plan \
  --xyz ./hcooh_start.xyz \
  --output-dir results/m3_gvpt2_plan \
  --n-shards 6 \
  --step-size 0.01

# Run shards 0..5 locally:
for SID in 0 1 2 3 4 5; do
  python ~/CoChem_Workstation_Direct/dashboard/scripts/gvpt2_shard_runner.py run-shard \
    --plan results/m3_gvpt2_plan/gvpt2_plan.json \
    --shard-id "$SID" \
    --output-dir results/m3_gvpt2_shards \
    --method B3LYP-D3BJ \
    --basis def2-SVP
done

# Aggregate all 6 shards fail-closed into gvpt2_shard_manifest.json:
python ~/CoChem_Workstation_Direct/dashboard/scripts/gvpt2_shard_runner.py aggregate \
  --plan results/m3_gvpt2_plan/gvpt2_plan.json \
  --shards-dir results/m3_gvpt2_shards \
  --output-dir results/m3_gvpt2_out

# Week 10 NAS reaction profile (inspect built-in CHEM 312 specs and run):
cochem-kinetic list-specs
cochem-kinetic rxn-profile \
  --input-dir ./nas_rxn_inputs \
  --output-dir ./results/m3_nas_rxn \
  --spec team4_ec_cyclization \
  --basis def2-svp --solvation-model pcm
```

### 5. M4 — Kraitchman $|r_s|$ (`scripts/kraitchman_rs.py`), 8–18 GHz `SPCAT` (`scripts/spcat_runner.py`) & `CoChem-SCRIBE`

Computes planar or 3D rigid-rotor substitution coordinates $|a|, |b|, |c|$ (Costain imaginary coordinates $r_s^2 < 0$ are flagged honestly as `imaginary: true`, `abs_rs_angstrom: null`), predicts 8–18 GHz CP-FTMW transitions via compiled `spcat`, and renders FARIR-audited publication figures:

```bash
# 1. Kraitchman |r_s| coordinates for HCOOH -> HCOOD:
python ~/CoChem_Workstation_Direct/dashboard/scripts/kraitchman_rs.py \
  --parent-abc 77512.23 12055.11 10416.12 \
  --iso-abc 75900.10 11680.45 10112.88 \
  --parent-mass-amu 46.005479 \
  --delta-mass-amu 1.006277 \
  --mode planar \
  --course-id CHEM312 \
  --output-json results/m4_kraitchman_rs.json \
  --output-md results/m4_kraitchman_rs.md

# 2. Predict 8-18 GHz CP-FTMW transitions via Pickett SPCAT (with Be guard flag):
python ~/CoChem_Workstation_Direct/dashboard/scripts/spcat_runner.py \
  --a-mhz 77512.23 --b-mhz 12055.11 --c-mhz 10416.12 \
  --mu-a 1.40 --temperature-k 2.0 \
  --freq-min-ghz 8.0 --freq-max-ghz 30.0 \
  --constant-type Be --allow-unvibrated-be \
  --output-json results/m4_spcat_hcooh.json \
  --output-csv results/m4_spcat_hcooh.csv

# 3. Render FARIR-audited kinetic reaction profile via CoChem-SCRIBE:
cochem-scribe render-kinetic \
  --input ./results/m3_nas_rxn/stationary_table.csv \
  --out-png ./results/m4_nas_profile.png \
  --out-pdf ./results/m4_nas_profile.pdf \
  --manifest ./results/m4_nas_figure_manifest.json

cochem-scribe audit-farir --path ./results > results/m4_farir_audit.json
```

### 6. M4 — `chem312_manifest.json`, `student/handoff.py seal` & Cryptographic `FactLedger` (`m1_..m4_`)

Create `chem312_manifest.json`, seal and verify your `cochem.student-handoff/2` archive for `cochem_workstation_job_runner`, and build/verify `FactLedger.json` (`m1_..m4_` filename conventions ensure all 4 milestones map cleanly with zero `PENDING` entries):

```bash
mkdir -p m4_handoff_stage handoff_out received
cp ./hcooh_start.xyz m4_handoff_stage/input.xyz
cp ./hcooh_start.xyz m4_handoff_stage/refined.xyz
cp results/m3_bsse_counterpoise.json results/m4_kraitchman_rs.json m4_handoff_stage/

DASH_SHA=$(git -C ~/CoChem_Workstation_Direct/dashboard rev-parse HEAD 2>/dev/null || echo "0000000000000000000000000000000000000000")

cat <<EOF > chem312_manifest.json
{
  "schema": "cochem.student-handoff/2",
  "course_id": "CHEM312",
  "collaborator_institution": "Tennessee Tech University",
  "workflow_type": "conformer",
  "input_name": "hcooh_start.xyz",
  "starting_xyz": "input.xyz",
  "primary_xyz": "refined.xyz",
  "selected": "refined.xyz",
  "candidate_count": 1,
  "charge": 0,
  "multiplicity": 1,
  "length_unit": "angstrom",
  "method": "B3LYP-D3BJ",
  "basis": "def2-SVP",
  "solvation": "gas",
  "solvent_name": null,
  "hessian_calculated": true,
  "n_imaginary_modes": 0,
  "target_continuation": "workstation",
  "continuation_calc_kind": "opt_freq",
  "repository": "ProfJJK-CoChem/CoChem-BASE",
  "commit": "${DASH_SHA}",
  "run_id": "chem312-hcooh-2026",
  "attempt": "1",
  "student_id": "chem312_student",
  "metadata": {
    "wet_lab_instrument": "Nicolet iS50 diamond ATR-FTIR (0.5 cm^-1, 45.0 deg, n1=2.417)"
  }
}
EOF

# Seal verified cochem.student-handoff/2 .zip + .zip.sha256:
python ~/CoChem_Workstation_Direct/dashboard/student/handoff.py seal \
  --source-dir ./m4_handoff_stage \
  --manifest ./chem312_manifest.json \
  --output ./handoff_out > results/m4_handoff_seal.json

# Verify sealed ZIP + .sha256 sidecar fail-closed:
ZIP_PATH=$(ls handoff_out/CoChem-chem312-*.zip | head -n 1)
python ~/CoChem_Workstation_Direct/dashboard/student/handoff.py \
  "$ZIP_PATH" \
  --sidecar "${ZIP_PATH}.sha256" \
  --stage ./received > results/m4_handoff_verify.json

# Build FactLedger.json and FactLedger.md across M1-M4 artifacts:
python ~/CoChem_Workstation_Direct/dashboard/scripts/fact_ledger.py \
  --course-id CHEM312 \
  --project-label CHEM312_CURE_Dossier \
  --artifacts \
    results/m1_course_setup.json \
    results/m2_hcooh_kk.json \
    results/m3_fermi_dyad.json \
    results/m3_bsse_counterpoise.json \
    results/m3_vdw_diff.json \
    results/m4_kraitchman_rs.json \
    results/m4_spcat_hcooh.json \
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

## Deprecated / Legacy GitHub Actions Workflows (Historical Archive Reference Only)

> **Deprecated Notice:** GitHub Actions compute runners, GitHub Codespaces, and `classroom50` are **deprecated** for CHEM 312L. Execute all calculations locally in WSL2 above. The historical `workflow_dispatch` filenames below are retained strictly for reading archived artifacts:
> - `student_conformers.yml` (legacy M1 conformer workflow)
> - `04_crest_nci_dimer_bsse.yml` (legacy M3 dimer NCI & counterpoise BSSE workflow)
> - `05_gvpt2_6shard_anharmonic.yml` (legacy M3 6-shard GVPT2 workflow)
> - `06_aimnet2_neb_pyscf_rxn_profile.yml` (legacy Week 10 NAS reaction-profile workflow)
> - `07_spcat_8_18ghz_prediction.yml` (legacy M4 8–18 GHz SPCAT prediction workflow)

---

## Pre-Submission Checklist (Every Milestone `M1`–`M4`)

1. All calculations ran authentically in local WSL2 (`source ~/CoChem_Workstation_Direct/activate_cochem_wsl.sh`).
2. Local Commit SHA and `FactLedger` SHA-256 are pasted into your Milestone PDF.
3. `python ~/CoChem_Workstation_Direct/dashboard/scripts/fact_ledger.py --verify results/FactLedger.json` prints `"verified": true` and `"pending_milestone_count": 0`.
4. `python ~/CoChem_Workstation_Direct/dashboard/student/handoff.py "$ZIP_PATH" --sidecar "${ZIP_PATH}.sha256" --stage ./received` exits `0`.
5. `AI_Usage_Log.md` is updated and included with your Canvas submission.
6. Milestone PDF + verified `.zip` + `.zip.sha256` are uploaded to your **Canvas** assignment.
