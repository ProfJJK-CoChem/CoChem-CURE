# CHEM 490CDR — Directed Research in Computational Chemistry: Step-by-Step Student Guide (Cumberland University)

Welcome to **CHEM 490CDR: Directed Research in Computational Chemistry — Van der Waals Complexes** at **Cumberland University** (Dr. Joshua J. Klaassen), partnering with **Tennessee Tech University** (external CP-FTMW / GruLab SURF microwave spectroscopy collaborator).

This is your **single end-to-end student workflow guide** for Weeks 1–16 of Spring 2027 CHEM 490CDR (`CDR` = Computational Directed Research section of Cumberland University `CHEM 490`, 1–3 credits per semester, repeatable up to 4 credits total).

> **Course Structure, Grading & Computing Boundaries (Read First):**
> - **Solo Private Template Repositories (`S01` & `S02`):**
>   - **Slot `S01` (`SOLO` seat):** `H2···OCS` (`CH2OS`, 4D rigid Jacobi PES) — Private repository **`CoChem-H2-OCS`** (`targets/S01_H2_OCS_TargetCard.json`).
>   - **Slot `S02` (`SOLO` seat):** `HCOOH···OCS` (`C2H2O3S`, 5D rigid / 6D OH-torsion PES; zero `14N` hyperfine) — Private repository **`CoChem-HCOOH-OCS`** (`targets/S02_HCOOH_OCS_TargetCard.json`).
>   - Click **Use this template → Create a new repository** on [`ProfJJK-CoChem/CoChem-BASE`](https://github.com/ProfJJK-CoChem/CoChem-BASE), set visibility strictly to **Private**, and bind with `python scripts/cochem_portal_link.py bind "<cochem://bind/v1/...>"` (zero GitHub Secrets, zero public cross-fork PRs, zero `drive.google.com` URLs in binding URIs).
> - **Retired Legacy Workflows:** Legacy `CoChem-Project-Access` GitHub Issue dispatch, ORCA 6.1.1, Classroom50, and GitHub Actions CI compute triggers are **permanently retired**.
> - **Student Default DFT (`r2SCAN-D4`) vs. Instructor ORCA 7.0.0 (`PZ81`) Escalation:** Use **`r2SCAN-D4`** as your local open-source DFT default (`grids.level=4` for optimization/frequencies, `grids.level=5` for tight anharmonic differentiation; exact monoisotopic masses). High-precision 4D/5D/6D PES and FTMW escalation jobs are executed by Dr. Klaassen on Cumberland University's department workstation and managed GPU compute running **ORCA 7.0.0 (`PZ81`)** with **`revDSD-PBEP86-D4/2021`** (+ semi-rigid VPT2 where valid, or adiabatic 1D–3D DVR via `scripts/dvr_6d_bridge.py` for floppy VdW modes) and **canonical `CCSD` / `CCSD(T)` / `CCSD(T)-F12/RI`** (`DLPNO-CCSD(T)` is **banned** on noncovalent VdW dimers under **`EXIT 408`**; `r2SCAN-3c` and `wB97X-V` are **banned** in ORCA GPU mode under **`EXIT 409`**).
> - **Automatic Finished + Failed Run Staging Hook:** Run every `orca`, `xtb`, `crest`, `mlff`/`pyscf`, and `spcat`/`spfit` job through `scripts/cochem_run_hook.py` (or `scripts/run_spcat_spfit_with_hook.py`). Both **finished (`exit == 0`) AND failed/timed-out (`exit != 0`)** runs undergo deterministic `CoChem-ORACLE` validation (`vdw_p600.py`: Hill formula, charge, multiplicity, `PZ81`, `leg_AB` vs `leg_A` monomer-scrape trap, zero-PII scrubber, binary stripping, `<= 16 MiB` cap), emit `run_receipt.json` (`cochem.run-receipt/1`) and `FAILURE_DIAGNOSIS.json` (`cochem.failure-diagnosis/1`), and stage to Google Drive + the **CU Chemistry Course & Research Portal** with an automatic **`.cochem/upload_queue/` offline retry spool** (`scripts/cochem_drive_upload.py flush`).
> - **Course Grading Weights (`60% / 30% / 10%`):**
>   - **60%** — Biweekly Research Checkpoints (`B1–B6`, `6 × 10%`)
>   - **30%** — Publication-Ready Manuscript & FAIR Zenodo Supporting Information (SI) Lock (Week 16)
>   - **10%** — External Conference Abstract & Dissemination Milestone (standalone research dissemination requirement; approved summer/fall venues such as ISMS, ACS Fall, or SERMACS are accepted without late penalties)
>   - *(All official course grades are recorded exclusively in Canvas LMS; shared Google Docs and Sheets store zero numerical grades or personal identifiers.)*

---

## Plain-English CHEM 490CDR Student ↔ Professor Handoff (`CU Chemistry Course & Research Portal`)

- **What you stage automatically after every run:** `scripts/cochem_run_hook.py` validates every finished or failed calculation locally, strips `.gbw`/`.chk`/`.exe` binaries, enforces `<= 16 MiB`, and writes append-only bundles to `staging/<SLOT>/runs/<run_id>/` + `LATEST_STAGED.json` (or spools to `.cochem/upload_queue/` when offline) plus relays run receipts to the **CU Chemistry Course & Research Portal**. *(Never include student names, emails, A-numbers, or credentials anywhere in your repository or staging bundles.)*
- **What Dr. Klaassen's department compute executes:** After automated SHA-256 verification and `CoChem-ORACLE` gating (`EXIT 408` DLPNO ban on VdW dimers, `EXIT 409` GPU keyword ban, `TargetCard.json` stoichiometry check), Dr. Klaassen runs your queued high-level jobs via `cochem_workstation_job_runner` on Cumberland's department workstation and managed GPU compute using **ORCA 7.0.0 (`PZ81`)**: `revDSD-PBEP86-D4/2021` + `NumFreq` minimum verification + semi-rigid VPT2 and canonical `CCSD` / `CCSD(T)` / `CCSD(T)-F12/RI` CBS benchmarks.
- **What comes back to you:** Download your **`CoChem-ORACLE` verified return package** (`<handle>__VERIFIED_RETURN.zip`, `.sha256`, and HMAC receipt containing converged canonical ORCA 7.0.0 `.out`/`.xyz` files and `CoChem-SCRIBE` tables) directly from the **CU Chemistry Course & Research Portal** for local parsing, two-point Helgaker CBS extrapolation with `cochem-bench`, adiabatic 1D–3D DVR with `scripts/dvr_6d_bridge.py`, and rotational assignment alongside experimental **Tennessee Tech University** CP-FTMW spectra.

---

## Week 1 Onboarding — Private Repository Setup, Zero-Secret Binding & TargetCard Lock (Jan 11–15)

### Step 1: Create Your Private `CoChem-[target]` Repository
1. Open [`ProfJJK-CoChem/CoChem-BASE`](https://github.com/ProfJJK-CoChem/CoChem-BASE) and click **Use this template → Create a new repository**.
2. Set visibility to **Private** and name it **`CoChem-H2-OCS`** (`S01`) or **`CoChem-HCOOH-OCS`** (`S02`).
3. Do **not** add GitHub Secrets, do **not** open public cross-fork PRs, and do **not** file legacy `CoChem-Project-Access` GitHub Issues (permanently retired).

### Step 2: Bind Your Repository with Your Personal `cochem://bind/v1/` URI (Portal Tab 1)
```bash
python scripts/cochem_portal_link.py bind "cochem://bind/v1/2027SP/CHEM490CDR/S01/SOLO/PRJ-H2OCS/<HMAC8>"
python scripts/cochem_portal_link.py verify --json
python scripts/cochem_portal_link.py target-card --json
```
- Confirm `repo_visibility` is `"private"`, `slot_id` matches your assigned slot (`S01` or `S02`), and your `TargetCard.json` (`targets/S01_H2_OCS_TargetCard.json` or `targets/S02_HCOOH_OCS_TargetCard.json`) loads with zero errors.
- Complete the **Target & Credit-Tier Lock Form** linked from the **CU Chemistry Course & Research Portal**.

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

## 16-Week Biweekly Research Workflow (`B1`–`B6`, Spring Break Wk 8, `W15` Closure & `W16` Lock)

> **Due-Date Rhythm:** Recommended target Saturday; hard Canvas lock **Sunday, 11:59 PM CT** (`B1` Jan 31, `B2` Feb 14, `B3` Feb 28, `B4` Mar 21, `B5` Apr 4, `B6` Apr 18). Week 15 Closure and External Conference Milestone lock **Friday, Apr 23, 11:59 PM CT**; Final Manuscript & FAIR SI Lock closes **Thursday, Apr 29, 5:00 PM CT**. **All learner coursework submissions close permanently Thursday night of Finals Week (Thursday, April 29, 2027, 11:59 PM CT)** — no coursework submissions are accepted after that time. **Monday, May 3, 2027 (Final Grades Due)** is strictly the professor's grading deadline, NOT a student submission deadline.

### `B1` (Weeks 2–3, Jan 19–31) — Literature Matrix, Monomers & Private Repo Binding
- Compile your peer-reviewed literature matrix (prior experimental rotational constants, dipole moments, dissociation energies, and benchmark theory for `H2···OCS` or `HCOOH···OCS`).
- Optimize isolated monomers (`H2`, `OCS`, `HCOOH`) with local `r2SCAN-D4` (`grids.level=4`) via `scripts/cochem_run_hook.py`, verify `N_imag == 0`, and validate your staged slot before Sunday, Jan 31.

### `B2` (Weeks 4–5, Feb 1–14) — Conformational PES, 6D Sampler & Tier-R1 Escalation (`CoChem-TOPOS`, `xTB`, `CREST 3.0.2`)
Always pass **`--legacy --xnam "$(which xtb)" --nocross`** when running CREST 3.0.2, wrapped by `scripts/cochem_run_hook.py`:
```bash
topos capabilities && topos doctor
python scripts/cochem_run_hook.py --slot-id S01 --target-id h2-ocs --run-id b2_xtb --engine xtb -- \
  xtb h2_ocs_dimer.xyz --opt tight --gfn 2
python scripts/cochem_run_hook.py --slot-id S01 --target-id h2-ocs --run-id b2_crest --engine crest -- \
  crest h2_ocs_dimer.xyz --gfn2 --nci --legacy --xnam "$(which xtb)" --nocross -T 2
```
- Screen candidate minima with `r2SCAN-D4` and stage your 4D (`H2···OCS`) or 5D/6D (`HCOOH···OCS`) Jacobi PES grid for Dr. Klaassen's ORCA 7.0.0 (`PZ81`) escalation.

### `B3` (Weeks 6–7, Feb 15–28) — Multilevel Benchmarks, CBS Extrapolation & External Conference Abstract Draft (`CoChem-BENCH`, `CoChem-TORQ`)
- **ORCA 7.0.0 `PZ81` Parity:** ORCA 7.0.0 switched the LDA correlation default from `VWN5` (ORCA 6.1.1) to `PZ81`. Never mix ORCA 6.1.1 and ORCA 7.0.0 single points on the same PES.
- **Non-Benchmark `(2,3)` DZ/TZ Flag:** `cochem-bench` explicitly flags two-point **`(2,3)` DZ/TZ CBS extrapolations as non-benchmark** (publication-grade CBS requires at least `(3,4)` TZ/QZ or `(4,5)` QZ/5Z basis pairs).
- **Inspect Qualified Recipes (`CoChem-TORQ`):**
```bash
cochem-torq recipes
cochem-torq matrix | head -n 20
cochem-torq validate --request request.json --execution local_validation
cochem-torq execute --request request.json --output-dir results/torq_run
cochem-bench --help
```
- Draft your **External Conference Abstract** (targeting ISMS, ACS Fall, SERMACS, or another approved scientific venue as a standalone research dissemination milestone).

### Week 8 (Mar 1–5) — Spring Break (No Classes or Checkpoints Due)
- No required deadlines during Spring Break; any long-running instructor ORCA 7.0.0 escalation jobs return in time for Week 9 (`B4`).

### `B4` (Weeks 9–10, Mar 8–21) — Adiabatic 1D–3D DVR, Weighted $r_0$, Kraitchman $|r_s|$ & 8–18 GHz CP-FTMW Simulation (`CoChem-GEOM`, `SPCAT`, `CoChem-SPYFY` / GruLab `SURF`)
Because van der Waals dimers possess floppy intermolecular large-amplitude motions (LAMs, $\omega < 100\text{–}120\text{ cm}^{-1}$), compute bound vibrational eigenstates and CS-09 radial cuts with **`scripts/dvr_6d_bridge.py`** (exact monoisotopic reduced mass **`1.950102 amu`** for `H2···OCS`), perform weighted $r_0$ fitting with `cochem-geom`, compute Kraitchman single-substitution $|r_s|$ coordinates with `scripts/kraitchman_rs.py --course-id CHEM490`, and simulate your 8–18 GHz CP-FTMW spectrum with verified `H2···OCS` equilibrium constants (`A = 22550.01 MHz`, `B = 6038.21 MHz`, `C = 4762.86 MHz`, `mu_a = 0.719 D`, planar inertial defect $\Delta_e = 0.00\text{ u \AA}^2$):

> **Methodological Note on PySCF `CCSD/cc-pVDZ` Comparisons:**
> - **Frozen-Core Default:** PySCF `CCSD/cc-pVDZ` uses the **frozen-core approximation** by default (correlating valence electrons only; core-valence correlation requires explicit all-electron / `cc-pCVXZ` calculations on department compute).
> - **Canonical `CCSD` vs. `CCSD(T)` Structural Bias:** Canonical `CCSD` without perturbative triples `(T)` systematically **underestimates covalent bond lengths** (and therefore **overestimates equilibrium rotational constants $B_e$**). Treat local `CCSD/cc-pVDZ` structures as screening baselines only; benchmark $r_e$/$B_e$ comparisons require **canonical `CCSD(T)`** / `CCSD(T)-F12/RI` or `revDSD-PBEP86-D4/2021` returned from Dr. Klaassen's department compute.

```bash
python scripts/dvr_6d_bridge.py --input results/pes_radial_slice.json --mode radial_1d --mass-amu 1.950102 --output results/dvr_radial_cs09.json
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

python scripts/spcat_runner.py \
  --a-mhz 22550.01 --b-mhz 6038.21 --c-mhz 4762.86 \
  --mu-a 0.719 --temperature-k 2.0 \
  --freq-min-ghz 8.0 --freq-max-ghz 18.0 \
  --constant-type Be --allow-unvibrated-be \
  --output-json results/h2_ocs_8_18ghz.json \
  --output-csv results/h2_ocs_8_18ghz.csv

python scripts/run_spcat_spfit_with_hook.py \
  --tool spcat \
  --work-dir results/pickett \
  --target-id h2-ocs \
  --run-id b4_spcat_001 \
  --slot-id S01 \
  --output-receipt results/pickett/run_receipt.json

cochem-spyfy info
```
*(Distinguish equilibrium $B_e$ from vibrationally averaged $B_0 = B_e + \Delta B_{\text{vib}}$ before comparing with Tennessee Tech CP-FTMW / GruLab SURF line frequencies.)*

### `B5` (Weeks 11–12, Mar 22–Apr 4) — SAPT / QTAIM / NBO7 Bonding Analysis, SPFIT Refinement & Methods–Results Draft
- Run intermolecular energy decomposition (**SAPT2+(3)dMP2 / jun-cc-pVTZ**), topological electron-density analysis (**QTAIM / IGMH** via Multiwfn), and **NBO7** donor–acceptor interaction analysis ($E^{(2)}$) on your verified global and secondary minima.
- Refine Watson A-reduction Pickett `spfit` predictions with isotopic shifts (`13C`, `34S`, `18O`, `D2`/`HD`) for Tennessee Tech Gru Lab measurement planning, and draft the **Computational Methods** and **Results** sections in your **Draft Manuscript Outline** Google Doc.

### `B6` (Weeks 13–14, Apr 5–18) — Full Manuscript Draft, `CoChem-SCRIBE` Figures, `FactLedger` Provenance Audit & Week-14 ICMJE Signoff
Generate publication-grade 300-DPI figures (including CS-09 radial DVR panels) and SHA-256-verified `FactLedger.json` / `FactLedger.md` manifests, and complete the private voluntary **Week-14 ICMJE Signoff Form** (Portal Tab 4; 0% grade impact):
```bash
cochem-scribe --help
cochem-scribe render-geom \
  --input results/geom_vdw/comparison.json \
  --out-png results/vdw_geom.png \
  --out-pdf results/vdw_geom.pdf
python scripts/fact_ledger.py --verify results/FactLedger.json
```

### Week 15 Closure (Apr 19–23) & Week 16 Final Lock (Apr 26–29)
- **Week 15 Closure (Fri, Apr 23, 11:59 PM CT):** Complete FAIR Supporting Information (SI) pre-flight (`README_DATA_DICTIONARY.md`, optimized `.xyz` geometries, Pickett `.var`/`.int`/`.cat` decks, figure source CSVs, `SHA256SUMS.txt`, zero personal identifiers) and submit your **External Conference Milestone (10%)** packet (approved summer/fall venues such as ISMS, ACS Fall, or SERMACS accepted without late penalties).
- **Week 16 Final Lock (Thu, Apr 29, 5:00 PM CT) & Permanent Coursework Cutoff:** Submit your **Publication-Ready Manuscript & FAIR Zenodo SI Lock (30%)** bundle with verified `FactLedger.json` traceability by **Thu, Apr 29, 5:00 PM CT**. **All learner coursework submissions close permanently Thursday night of Finals Week (Thursday, April 29, 2027, 11:59 PM CT).** **Monday, May 3, 2027 (Final Grades Due)** is strictly the professor's grading deadline, NOT a student submission deadline.

---

## Appendix — Instructor Department-Computer ORCA 7.0.0 (`PZ81`) Handoff Reference (Run by Dr. Klaassen Only)

> **For Students:** High-level ORCA 7.0.0 (`PZ81`) calculations run on Cumberland University's department workstation and managed GPU compute via `cochem_workstation_job_runner`. **`EXIT 408`** bans `DLPNO-CCSD(T)` on VdW dimers; **`EXIT 409`** bans `r2SCAN-3c` and `wB97X-V` in ORCA GPU mode.

1. **Double-Hybrid Equilibrium Geometry (`revDSD-PBEP86-D4/2021`, ORCA 7.0.0 `PZ81`) + Minimum Verification:**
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

2. **Two-Step Hybrid-DFT `B3LYP-D4` Native `! VPT2` Anharmonic Corrections ($\Delta B_{\text{vib}}$):**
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

## Student Tool Diagnostics & Troubleshooting Quick Reference

| Symptom / Exit Code | Cause & Student Fix |
| --- | --- |
| `EXIT 408` in `FAILURE_DIAGNOSIS.json` | `DLPNO-CCSD(T)` was requested on a noncovalent VdW dimer (local correlation introduces unphysical truncation errors on weakly bound complexes). Replace with canonical `CCSD(T)-F12/RI` or `revDSD-PBEP86-D4/2021`. |
| `EXIT 409` in `FAILURE_DIAGNOSIS.json` | `r2SCAN-3c` or `wB97X-V` was placed in an ORCA GPU deck. Route to CPU ORCA 7.0.0 or GPU4PySCF instead. |
| `WRONG_COMPOUND` / `leg_AB` scrape trap | Output Hill formula, charge, or multiplicity mismatched `TargetCard.json`, or `leg_A` / ghost atoms (`:`) were parsed as the dimer. Verify `run_AB/leg_AB.out` has all real dimer atoms (`CH2OS` for `S01`, `C2H2O3S` for `S02`). |
| Upload failed on flaky Wi-Fi | `scripts/cochem_run_hook.py` automatically spooled the receipt + archive to `.cochem/upload_queue/`. Run `python scripts/cochem_drive_upload.py flush --staging-root ./staging` once back online. |
| CREST 3.0.2 hangs or misses `xtb` | Always pass `--legacy --xnam "$(which xtb)" --nocross`. |
| Imaginary Kraitchman coordinate (`r_s^2 < 0`) | Real physical Costain zero-point vibrational effect near a principal axis or symmetry plane. Report `null` / `IMAGINARY` honestly; never replace with `0.0`. |
