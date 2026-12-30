# CHEM 490 / 490CDR Directed Research — Pipeline 6.0.0 Step-by-Step Student Guide (Cumberland University)

Welcome to **CHEM 490 / 490CDR Directed Research in Computational Chemistry** at **Cumberland University** (Dr. Joshua J. Klaassen), partnering with **Tennessee Tech University** (external CP-FTMW / GruLab SURF microwave spectroscopy collaborator).

This is your **single end-to-end Pipeline 6.0.0 guide** (`2026.12.21-v6.0.0-plus-invariant`, `COCHEM_GCP_COMPUTE_FROZEN=1`, `$0` Oracle MCP control plane) for Weeks 1–16 of CHEM 490 / 490CDR.

> **Course Boundaries & Pipeline 6.0.0 Governance (Read First):**
> - **Solo Private Template Repositories (`S01` & `S02`):**
>   - **Slot `S01` (`SOLO` seat):** `H2···OCS` (`CH2OS`, 4D rigid Jacobi PES) — Private repository **`CoChem-H2-OCS`** (`targets/S01_H2_OCS_TargetCard.json`).
>   - **Slot `S02` (`SOLO` seat):** `HCOOH···OCS` (`C2H2O3S`, 5D rigid / 6D OH-torsion PES) — Private repository **`CoChem-HCOOH-OCS`** (`targets/S02_HCOOH_OCS_TargetCard.json`).
>   - Click **Use this template → Create a new repository** on [`ProfJJK-CoChem/CoChem-BASE`](https://github.com/ProfJJK-CoChem/CoChem-BASE), set visibility strictly to **Private**, and bind with `python scripts/cochem_portal_link.py bind "<cochem://bind/v1/...>"` (zero GitHub Secrets, zero public cross-fork PRs, zero `drive.google.com` URLs in binding URIs).
> - **Retired Legacy Dispatch:** `CoChem-Project-Access` GitHub Issue dispatch, Cloud Pipeline 5.0.0, GCP Spot (`COCHEM_GCP_COMPUTE_FROZEN=1`), ORCA 6.1.1, Classroom50, and GitHub Actions CI compute triggers (`HC-1`) are **permanently retired**.
> - **Student Default DFT (`r2SCAN-D4`) vs. ORCA 7.0.0 (`PZ81`) Professor Escalation (`JobEnvelopeV6@6.0.0`):** Use **`r2SCAN-D4`** as the local open-source DFT default (`grids.level=4` for optimization/frequencies, `grids.level=5` for tight anharmonic differentiation; exact monoisotopic masses). High-precision 6D PES and FTMW escalation packages **`JobEnvelopeV6@6.0.0`** (`auto_launch_colab=False`) through the **$0 Oracle MCP (`cochem-cloud-500`)** to Dr. Klaassen's department workstation (`cochem_workstation_job_runner`) and Colab GPU (`PW-04`) running **ORCA 7.0.0 (`PZ81`)** with **`revDSD-PBEP86-D4/2021`** (+ semi-rigid VPT2 where valid, or adiabatic 1D–3D DVR via `scripts/dvr_6d_bridge.py` for floppy VdW modes) and **canonical `CCSD` / `CCSD(T)` / `CCSD(T)-F12/RI`** (`DLPNO-CCSD(T)` is **banned** on noncovalent VdW dimers under **`EXIT 408`** / `DLPNOExclusionFirewall`; `r2SCAN-3c` and `wB97X-V` are **banned** in ORCA GPU mode under **`EXIT 409`**).
> - **Automatic Finished + Failed Drive Auto-Upload Hook:** Run every `orca`, `xtb`, `crest`, `mlff`/`pyscf`, and `spcat`/`spfit` job through `scripts/cochem_run_hook.py` (or `scripts/run_spcat_spfit_with_hook.py`). Both **finished (`exit == 0`) AND failed/timed-out (`exit != 0`)** runs undergo deterministic `CoChem-ORACLE` validation (`vdw_p600.py`: Hill formula, charge, multiplicity, `PZ81`, `leg_AB` vs `leg_A` monomer-scrape trap, `HC-4` zero-PII scrubber, binary stripping, `<= 16 MiB` cap), emit `run_receipt.json` (`cochem.run-receipt/1`) and `FAILURE_DIAGNOSIS.json` (`cochem.failure-diagnosis/1`), and stage to Google Drive + Portal (`apiStudentCureUploadRunReceipt`) with an automatic **`.cochem/upload_queue/` offline retry spool** (`scripts/cochem_drive_upload.py flush`).
> - **Biweekly `PW-03` Waterfall & Local `PW-12` Grade-at-a-Glance (`60/30/10`):** Biweekly milestones (`B1..B6`, `W15`, `W16`) are checked automatically by the `PW-03` Scheduled Waterfall queue and evaluated locally on Dr. Klaassen's air-gapped **`PW-12` Grade-at-a-Glance** engine (**60%** research execution & verified artifacts / **30%** biweekly check-ins & living research notebook / **10%** capstone manuscript & colloquium; zero numerical grades or PII are ever placed in shared cloud Docs).

---

## Plain-English CHEM 490 / 490CDR Student ↔ Professor Handoff (`CU FERPA Grading Portal` -> Tab `5. CompChem Lab`)

- **What you stage automatically after every run:** `scripts/cochem_run_hook.py` validates every finished or failed calculation locally, strips `.gbw`/`.chk`/`.exe` binaries, enforces `<= 16 MiB`, and writes append-only bundles to `staging/<SLOT>/runs/<run_id>/` + `LATEST_STAGED.json` (or spools to `.cochem/upload_queue/` when offline) plus relays receipts to **CU FERPA Grading Portal -> Tab `5. CompChem Lab`** (`apiStudentCureUploadRunReceipt`). *(Never include student names, emails, A-numbers, or credentials anywhere in your repo or bundles per HC-4.)*
- **What Pipeline 6.0.0 (`$0` Oracle MCP + `cochem_workstation_job_runner`) executes:** After automated SHA-256 verification and `CoChem-ORACLE` gating (`EXIT 408` DLPNO ban on VdW, `EXIT 409` GPU keyword ban, `TargetCard.json` stoichiometry check), Dr. Klaassen executes queued **`JobEnvelopeV6@6.0.0`** (`auto_launch_colab=False`) bundles on Cumberland's workstation (AETHERDESK) and Colab GPU (`PW-04`) using **ORCA 7.0.0 (`PZ81`)**: `revDSD-PBEP86-D4/2021` + `NumFreq` minimum verification + semi-rigid VPT2 and canonical `CCSD` / `CCSD(T)` / `CCSD(T)-F12/RI` CBS benchmarks.
- **What comes back to you:** Download your **`CoChem-ORACLE` verified return package** (`<handle>__VERIFIED_RETURN.zip`, `.sha256`, and HMAC receipt containing converged canonical ORCA 7.0.0 `.out`/`.xyz` files and `CoChem-SCRIBE` tables) directly from **CU FERPA Grading Portal -> Tab `5. CompChem Lab`** for local parsing, two-point Helgaker CBS extrapolation with `cochem-bench`, adiabatic 1D–3D DVR with `scripts/dvr_6d_bridge.py`, and rotational assignment alongside experimental **Tennessee Tech University** CP-FTMW spectra.

---

## Stage 1 — Private Repository Setup, Zero-Secret Binding & TargetCard Lock (`B1`, Weeks 1–2)

### Step 1: Create Your Private `CoChem-[target]` Repository
1. Open [`ProfJJK-CoChem/CoChem-BASE`](https://github.com/ProfJJK-CoChem/CoChem-BASE) and click **Use this template → Create a new repository**.
2. Set visibility to **Private** and name it **`CoChem-H2-OCS`** (`S01`) or **`CoChem-HCOOH-OCS`** (`S02`).
3. Do **not** add GitHub Secrets, do **not** open public cross-fork PRs, and do **not** file legacy `CoChem-Project-Access` GitHub Issues (permanently retired).

### Step 2: Bind Your Repository with Your Personal `cochem://bind/v1/` URI
```bash
python scripts/cochem_portal_link.py bind "cochem://bind/v1/2027SP/CHEM490CDR/S01/SOLO/PRJ-H2OCS/<HMAC8>"
python scripts/cochem_portal_link.py verify --json
python scripts/cochem_portal_link.py target-card --json
```
- Confirm `repo_visibility` is `"private"`, `slot_id` matches your assigned slot (`S01` or `S02`), and your `TargetCard.json` (`targets/S01_H2_OCS_TargetCard.json` or `targets/S02_HCOOH_OCS_TargetCard.json`) loads with zero errors.

### Step 3: Verify the Auto-Upload Run Hook (Finished + Failed)
```bash
python scripts/cochem_run_hook.py \
  --slot-id S01 \
  --target-id h2-ocs \
  --run-id b1_smoke_001 \
  --engine xtb \
  --target-card targets/S01_H2_OCS_TargetCard.json \
  --staging-root ./staging \
  -- xtb --version

# Flush any offline-spooled receipts after reconnecting to Wi-Fi:
python scripts/cochem_drive_upload.py flush --staging-root ./staging --json
```

---

## Stage 2 — Biweekly Research Workflow (`B2`–`B6`, `W14`–`W16`)

### `B2` (Weeks 3–4) — Conformer Discovery (`CoChem-TOPOS`, `xTB`, `CREST 3.0.2`)
Always pass **`--legacy --xnam "$(which xtb)" --nocross`** when running CREST 3.0.2, wrapped by `scripts/cochem_run_hook.py`:
```bash
topos capabilities && topos doctor
python scripts/cochem_run_hook.py --slot-id S01 --target-id h2-ocs --run-id b2_xtb --engine xtb -- \
  xtb h2_ocs_dimer.xyz --opt tight --gfn 2
python scripts/cochem_run_hook.py --slot-id S01 --target-id h2-ocs --run-id b2_crest --engine crest -- \
  crest h2_ocs_dimer.xyz --gfn2 --nci --legacy --xnam "$(which xtb)" --nocross -T 2
```

### `B3` (Weeks 5–6) — 6D PES Sampling, `JobEnvelopeV6@6.0.0`, ORCA 7.0.0 Escalation & CBS (`CoChem-BENCH`, `CoChem-TORQ`)
- Package your 4D (`H2···OCS`) or 5D/6D (`HCOOH···OCS`) Jacobi PES grid into **`JobEnvelopeV6@6.0.0`** with **`auto_launch_colab=False`** for `$0` Oracle MCP execution on Dr. Klaassen's workstation / Colab GPU (`PW-04`).
- **ORCA 7.0.0 `PZ81` Parity:** ORCA 7.0.0 switched the LDA correlation default from `VWN5` (ORCA 6.1.1) to `PZ81`. Never mix ORCA 6.1.1 and ORCA 7.0.0 single points on the same PES!
- **Non-Benchmark `(2,3)` DZ/TZ Flag (C18):** `cochem-bench` explicitly flags two-point **`(2,3)` DZ/TZ CBS extrapolations as non-benchmark** (publication-grade CBS requires at least `(3,4)` TZ/QZ or `(4,5)` QZ/5Z basis pairs).
- **Inspect Qualified Recipes (`CoChem-TORQ`):**
```bash
cochem-torq recipes
cochem-torq matrix | head -n 20
cochem-torq validate --request request.json --execution local_validation
cochem-torq execute --request request.json --output-dir results/torq_run
cochem-bench --help
```

### `B4` (Weeks 7–8) — Adiabatic 1D–3D DVR (`scripts/dvr_6d_bridge.py`), Weighted $r_0$ & Kraitchman $r_s$ (`CoChem-GEOM`, C23)
Because van der Waals dimers possess floppy intermolecular large-amplitude motions (LAMs, $\omega < 100\text{–}120\text{ cm}^{-1}$), compute bound vibrational eigenstates and CS-09 radial cuts with **`scripts/dvr_6d_bridge.py`** (backed by `cochem_core_dvr_solver.py`), perform weighted $r_0$ fitting with `cochem-geom`, and compute Kraitchman single-substitution $|r_s|$ coordinates with `scripts/kraitchman_rs.py --course-id CHEM490`:

> **Methodological Note on PySCF `CCSD/cc-pVDZ` Comparisons (C23):**
> - **Frozen-Core Default:** PySCF `CCSD/cc-pVDZ` uses the **frozen-core approximation** by default (correlating valence electrons only; core-valence correlation requires explicit all-electron / `cc-pCVXZ` calculations on professor compute).
> - **Canonical `CCSD` vs. `CCSD(T)` Structural Bias:** Canonical `CCSD` without perturbative triples `(T)` systematically **underestimates covalent bond lengths** (and therefore **overestimates equilibrium rotational constants $B_e$**). Treat local `CCSD/cc-pVDZ` structures as screening baselines only; benchmark $r_e$/$B_e$ comparisons require **canonical `CCSD(T)`** / `CCSD(T)-F12/RI` or `revDSD-PBEP86-D4/2021` returned from Dr. Klaassen's department compute.

```bash
python scripts/dvr_6d_bridge.py --input results/pes_radial_slice.json --mode radial_1d --mass-amu 1.9519 --output results/dvr_radial_cs09.json
cochem-geom --help
python scripts/kraitchman_rs.py \
  --parent-abc 835840.3 435351.7 278139.8 \
  --iso-abc 701931.5 272912.6 192055.2 \
  --parent-mass-amu 18.010565 \
  --delta-mass-amu 1.006277 \
  --course-id CHEM490 \
  --label H2O_HDO \
  --output-json results/h2o_hdo_kraitchman.json \
  --output-md results/h2o_hdo_kraitchman.md
```

### `B5` (Weeks 9–10) — 8–18 GHz CP-FTMW Prediction, Pickett Hook & `CoChem-SPYFY` / GruLab `SURF`
Generate Watson A-reduction Pickett `.var`/`.int` decks and run `spcat`/`spfit` through `scripts/run_spcat_spfit_with_hook.py` to emit schema-valid `cochem.run-receipt/1` receipts (RMS residuals, line counts, SHA-256s):
```bash
python scripts/spcat_runner.py \
  --a-mhz 24510 --b-mhz 4812 --c-mhz 4599 \
  --mu-a 0.72 --temperature-k 2.0 \
  --freq-min-ghz 8.0 --freq-max-ghz 18.0 \
  --constant-type Be --allow-unvibrated-be \
  --output-json results/h2_ocs_8_18ghz.json \
  --output-csv results/h2_ocs_8_18ghz.csv

python scripts/run_spcat_spfit_with_hook.py \
  --tool spcat \
  --work-dir results/pickett \
  --target-id h2-ocs \
  --run-id b5_spcat_001 \
  --slot-id S01 \
  --output-receipt results/pickett/run_receipt.json

cochem-spyfy info
```
*(Distinguish equilibrium $B_e$ from vibrationally averaged $B_0 = B_e + \Delta B_{\text{vib}}$ before comparing with Tennessee Tech CP-FTMW / GruLab SURF line frequencies.)*

### `B6` & `W14`–`W16` (Weeks 11–16) — `CoChem-SCRIBE` Figures, `FactLedger` Provenance & `PW-12` Grade-at-a-Glance (`60/30/10`)
Generate publication-grade figures (including CS-09 radial DVR panels) and SHA-256-verified `FactLedger.json` / `FactLedger.md` manifests for your capstone manuscript and FAIR SI release:
```bash
cochem-scribe --help
cochem-scribe render-geom \
  --input results/geom_vdw/comparison.json \
  --out-png results/vdw_geom.png \
  --out-pdf results/vdw_geom.pdf
python scripts/fact_ledger.py --verify results/FactLedger.json
```

---

## Appendix — Instructor Department-Computer ORCA 7.0.0 (`PZ81`) Handoff Reference (Run by Dr. Klaassen Only)

> **For Students:** High-level ORCA 7.0.0 (`PZ81`) calculations run on Cumberland University's department workstation (`AETHERDESK`, under `host-guard` lease) and Colab GPU (`PW-04`) via `cochem_workstation_job_runner` and **`JobEnvelopeV6@6.0.0`** (`auto_launch_colab=False`, `COCHEM_GCP_COMPUTE_FROZEN=1`). **`EXIT 408`** (`DLPNOExclusionFirewall`) bans `DLPNO-CCSD(T)` on VdW dimers; **`EXIT 409`** bans `r2SCAN-3c` and `wB97X-V` in ORCA GPU mode.

1. **Double-Hybrid Equilibrium Geometry (`revDSD-PBEP86-D4/2021`, ORCA 7.0.0 `PZ81`) + Minimum Verification (C21):**
   Use the explicit `/2021` suffix, diffuse functions (`def2-TZVPPD` with matched `def2-TZVPPD/C def2/J RIJCOSX`, or the Dunning alternative `jun-cc-pV(T+d)Z aug-cc-pVTZ/C def2/J` for noncovalent/VdW dimers and second-row sulfur atoms), and `VeryTightOpt VeryTightSCF DefGrid3`. **Mandatory minimum verification:** always verify `N_imag == 0` with a follow-up `NumFreq` (ORCA lacks analytic MP2 Hessians for double hybrids, so `revDSD-PBEP86-D4/2021` requires `NumFreq`):

```orca
# Deck 1a — Double-hybrid equilibrium geometry optimization (ORCA 7.0.0 PZ81, VdW dimers):
! revDSD-PBEP86-D4/2021 def2-TZVPPD def2-TZVPPD/C def2/J RIJCOSX VeryTightOpt VeryTightSCF DefGrid3
%pal nprocs 4 end
%maxcore 2000
* xyzfile 0 1 hcooh_ocs_start.xyz
```

```orca
# Deck 1b — Mandatory minimum verification (confirm N_imag == 0 at Deck 1a converged geometry):
! revDSD-PBEP86-D4/2021 def2-TZVPPD def2-TZVPPD/C def2/J RIJCOSX VeryTightSCF DefGrid3 NumFreq
%pal nprocs 4 end
%maxcore 2000
* xyzfile 0 1 deck1a_revdsd_opt.xyz
```

2. **Two-Step Hybrid-DFT `B3LYP-D4` Native `! VPT2` Anharmonic Corrections ($\Delta B_{\text{vib}}$, C22):**
   Because ORCA lacks analytic MP2 Hessians for double hybrids, native `! VPT2` cannot run directly on `revDSD-PBEP86-D4/2021`. For composite $B_0 = B_e(\text{revDSD}) + \Delta B_{\text{vib}}(\text{B3LYP-D4})$, ORCA requires space-separated `! B3LYP D4` (hyphenated `! B3LYP-D4` fails with `INPUT ERROR`), diffuse `def2-TZVPPD`, `VeryTightOpt VeryTightSCF DefGrid3`, and **two separate jobs** (combining `Opt` + `VPT2` on one line exits `0` and silently skips `VPT2`):
   - **Same-Minimum Verification Requirement:** Confirm Deck 1a (`revDSD-PBEP86-D4/2021`) and Deck 2a (`B3LYP D4`) converged to the **same conformational minimum** (`N_imag == 0`).
   - **Mandatory LAM Guard (`< 100–120 cm^-1`):** Restrict rectilinear `! VPT2` $\Delta B_{\text{vib}}$ strictly to **semi-rigid modes**. For floppy VdW intermolecular LAMs ($\omega < 100\text{–}120\text{ cm}^{-1}$), use adiabatic 1D–3D DVR (`scripts/dvr_6d_bridge.py`).

```orca
# Step 2a — Optimize at B3LYP D4 / def2-TZVPPD first (space-separated "B3LYP D4"; verify same minimum as Deck 1a):
! B3LYP D4 def2-TZVPPD RIJCOSX def2/J VeryTightOpt VeryTightSCF DefGrid3
%pal nprocs 4 end
%maxcore 2000
* xyzfile 0 1 deck1a_revdsd_opt.xyz
```

```orca
# Step 2b — Standalone native VPT2 on the Step 2a converged geometry (semi-rigid modes only; LAM guard < 100-120 cm^-1; do NOT combine Opt + VPT2):
! B3LYP D4 def2-TZVPPD RIJCOSX def2/J VeryTightSCF DefGrid3 VPT2
%pal nprocs 4 end
%maxcore 2000
* xyzfile 0 1 step2a_b3lyp_opt.xyz
```

---

## Troubleshooting Quick Reference

| Symptom | Cause & Fix |
| --- | --- |
| `EXIT 408` in `FAILURE_DIAGNOSIS.json` | `DLPNO-CCSD(T)` was requested on a noncovalent VdW dimer (`DLPNOExclusionFirewall`). Replace with canonical `CCSD(T)-F12/RI` or `revDSD-PBEP86-D4/2021`. |
| `EXIT 409` in `FAILURE_DIAGNOSIS.json` | `r2SCAN-3c` or `wB97X-V` was placed in an ORCA GPU deck. Route to CPU ORCA 7.0.0 or GPU4PySCF instead. |
| `WRONG_COMPOUND` / `leg_AB` scrape trap | Output Hill formula/charge/multiplicity mismatched `TargetCard.json`, or `leg_A` / ghost atoms (`:`) were parsed as the dimer. Verify `run_AB/leg_AB.out` has all real dimer atoms (`CH2OS` for `S01`, `C2H2O3S` for `S02`). |
| Upload failed on flaky Wi-Fi | `scripts/cochem_run_hook.py` automatically spooled the receipt + archive to `.cochem/upload_queue/`. Run `python scripts/cochem_drive_upload.py flush --staging-root ./staging` once back online. |
| CREST 3.0.2 hangs or misses `xtb` | Always pass `--legacy --xnam "$(which xtb)" --nocross`. |
| Imaginary Kraitchman coordinate (`r_s^2 < 0`) | Real physical Costain zero-point vibrational effect near a principal axis or symmetry plane. Report `null` / `IMAGINARY` honestly; never replace with `0.0`. |
