# CHEM 490CDR — Directed Research in Computational Chemistry: Step-by-Step Student Guide (Cumberland University)

Welcome to **CHEM 490CDR: Directed Research in Computational Chemistry — Van der Waals Complexes** at **Cumberland University** (Dr. Joshua J. Klaassen), partnering with **Tennessee Tech University** (external CP-FTMW / GruLab SURF microwave spectroscopy collaborator).

This is your **single end-to-end student workflow guide** for Weeks 1–16 of Spring 2027 CHEM 490CDR (`CDR` = Computational Directed Research section of Cumberland University `CHEM 490`, 1–3 credits per semester, repeatable up to 4 credits total).

> **Course Structure, Grading & Computing Boundaries (Read First):**
> - **CU Chemistry Course & Research Portal (Hybrid Portal):**
>   - **Main Portal URL:** `https://script.google.com/a/macros/cumberland.edu/s/AKfycbxueV0iKb5PWU3sLlHa7lhBvlJSHMKgREvbdWx1JpUfrICXqXYdDjsJerCr0mm57jNI-A/exec`
>   - **Spring 2027 Binding Deep Link:** `https://script.google.com/a/macros/cumberland.edu/s/AKfycbxueV0iKb5PWU3sLlHa7lhBvlJSHMKgREvbdWx1JpUfrICXqXYdDjsJerCr0mm57jNI-A/exec?view=learner&wizard=bind&term=2027SP&course=CHEM490CDR`
> - **Five Participant-Agnostic VdW Research Projects (Lane A Continuing & Lane B New), Browser IDE & Actions Quota:**
>   - **Lane A (Continuing VdW Projects):**
>     - **`VDW01_HCOOH_HSH`** (aliases `VDW01`, `SR3`): `HCOOH···H2S` (`CH4O2S`, 6D intermolecular VdW PES) — Private personal repo **`<your-github-username>/CoChem-HCOOH-HSH`**; Drive staging `staging/VDW01_HCOOH_HSH/runs/` + `verified_returns/`.
>     - **`VDW02_HCOOH_NNO`** (aliases `VDW02`, `SR4`): `HCOOH···N2O` (`CH2N2O3`, 5D rigid intermolecular VdW PES, `14N` nuclear quadrupole hyperfine coupling) — Private personal repo **`<your-github-username>/CoChem-HCOOH-NNO`**; Drive staging `staging/VDW02_HCOOH_NNO/runs/` + `verified_returns/`.
>     - **`VDW03_H2_SO2`** (aliases `VDW03`, `CS09`): `H2···SO2` (`H2O2S`, 4D/5D light-rotor Jacobi PES, `CS-09` radial DVR benchmark) — Private personal repo **`<your-github-username>/CoChem-H2-SO2`**; Drive staging `staging/VDW03_H2_SO2/runs/` + `verified_returns/`.
>   - **Lane B (New Spring 2027 Solo Projects):**
>     - **`S01_H2_OCS`** (alias `S01`, `SOLO` seat): `H2···OCS` (`CH2OS`, 4D rigid Jacobi PES, monoisotopic reduced mass **`1.950102 amu`**) — Private personal repo **`<your-github-username>/CoChem-H2-OCS`**; Drive staging `staging/S01_H2_OCS/runs/` + `verified_returns/`.
>     - **`S02_HCOOH_OCS`** (alias `S02`, `SOLO` seat): `HCOOH···OCS` (`C2H2O3S`, 5D rigid / 6D OH-torsion PES, monoisotopic reduced mass **`26.033 amu`**, zero `14N` hyperfine) — Private personal repo **`<your-github-username>/CoChem-HCOOH-OCS`**; Drive staging `staging/S02_HCOOH_OCS/runs/` + `verified_returns/`.
>   - **Canonical 5-Project Google Drive Folder Bindings (`CHEM490CDR`, `2027SP`):**
>
> | Project / Slot ID | Lane | Repo | `project_folder_id` | `staging_slot_id` | `staging_runs_id` | `verified_returns_id` |
> | --- | --- | --- | --- | --- | --- | --- |
> | `VDW01_HCOOH_HSH` | Lane A | `CoChem-HCOOH-HSH` | `1wemsjb2g82z-PK0u5CNkD19_PGpJcaxJ` | `1PAR_LhMrCQ0rZVbCqaAqKqAq02HknFUH` | `1giEt-HTgiaPRc3eENNpkLInY1NXA_vVx` | `1OmGI6-dYKRcoiJQq7zHspUd2LUBtIPAw` |
> | `VDW02_HCOOH_NNO` | Lane A | `CoChem-HCOOH-NNO` | `16JiS1E4hIGlEj9Vv_og6VOS9Sv5oduxN` | `15wIqZiLplLqkIemByHwD9TMzjsjiAqP5` | `1eknKrGHWAFF8L2U-SnUYOoL8DneMkAD1` | `1aMCdrrjRHeZ7-fqpdvXJBtKytimSYgoV` |
> | `VDW03_H2_SO2` | Lane A | `CoChem-H2-SO2` | `17ha-KI9ftv6kipbT5vhu64N_pvcugRtA` | `1r-HZ5oCgk6NBfkvz4yB4JW0yASDqEylo` | `1CRy7fsLLjvAnnRFl8Vhj5INnfa3F-74V` | `15BbAfupuGK_heNmbj_lcMBaWcrN6JS92` |
> | `S01` (`S01_H2_OCS`) | Lane B | `CoChem-H2-OCS` | `1xkQgjxm6VCRG8UJAaFELx9Y0Gw_zJd0u` | `1f94X-2NKF7XkcapIsheegB6CVgpxgJOp` | `1MREOvl5uRYLPRrsiYHhLQRv85ogsz8Ap` | `17Z4IeFqEiedSJuvS6hKEfoU67Vw2taeR` |
> | `S02` (`S02_HCOOH_OCS`) | Lane B | `CoChem-HCOOH-OCS` | `1EZSQ6EmsNvqZuO3m14bvcUWCWzi372l-` | `1P5mtwz-RLn5pbNr9duwwUDIgY3SB6GMm` | `1gSGvydjb9aOJmKthnMmzcd_xYx8E93Uq` | `1dlsrpjXLnC2yaQGjcLvC0zdoMPlDvfbs` |
>   - Each project's locked metadata lives in `00_guidance_and_dossier/TargetCard.json` inside its Google Drive project folder (reference copies in `CoChem-BASE` under `targets/`).
>   - Click **Use this template → Create a new repository** on [`ProfJJK-CoChem/CoChem-BASE`](https://github.com/ProfJJK-CoChem/CoChem-BASE) into **your OWN personal GitHub account** (never the instructor's `ProfJJK-CoChem` organization), set visibility strictly to **Private**, invite **`ProfJJK`** as a collaborator, open a **private GitHub Codespace** as your standard browser IDE, and run `CoChem-BASE` **GitHub Actions** workflows for open-source tooling (**`PySCF`**, **`xTB`**, **`CREST`**, **`TOPOS`**, **`TORQ`**, **`GEOM`**, **`SCRIBE`**, **`SPCAT`**, **`SPFIT`**, **`cochem-spycfit`**) using **your own personal GitHub / GitHub Education Student Developer Pack quota** (never the instructor's `ProfJJK-CoChem` org quota). Keep at most **1 active Codespace** and stay within the **15 GB** storage cap (stop/delete idle Codespaces at [github.com/codespaces](https://github.com/codespaces) to avoid **`HTTP 402`** pauses). Bind with `python scripts/cochem_portal_link.py bind "<cochem://bind/v1/...>"` (zero GitHub Secrets, zero public cross-fork PRs, zero `drive.google.com` URLs in binding URIs).
>   - **Personal Quota vs. CU Department Research Workstation:** Open-source calculations (`PySCF`, `xTB`, `CREST`, `TOPOS`, `TORQ`, `GEOM`, `SCRIBE`, `SPCAT`, `SPFIT`, `cochem-spycfit`) run on **your own personal GitHub Codespaces & GitHub Actions quota**; licensed / high-accuracy jobs (**`ORCA 7.0.0`**, canonical **`CCSD(T)-F12/RI`**, **`VPT2`**, and **`NBO 7.0`**) run on **Dr. Klaassen's Cumberland University department research workstation** (and managed GPU compute) after PI pre-flight approval.
>   - **Script Origin Note:** Scripts invoked below (`scripts/cochem_portal_link.py`, `scripts/cochem_run_hook.py`, `scripts/g0_g5_490cdr_validator.py`, `scripts/dvr_6d_bridge.py`, `scripts/kraitchman_rs.py`, `scripts/spcat_runner.py`, `scripts/run_spcat_spfit_with_hook.py`, `scripts/fact_ledger.py`) come from the `CoChem-BASE` template repository (or the course starter bundle linked in your Drive project folder), while your locked target metadata lives at `00_guidance_and_dossier/TargetCard.json`.
> - **Retired Legacy Workflows:** Direct student Google Colab notebooks, Classroom50, personal student ORCA/CFOUR Forum licenses, legacy `CoChem-Project-Access` GitHub Issue dispatch, retired `scripts/cochem_drive_upload.py --portal-url` / `flush` CLI uploads, and **legacy ORCA 6.1.1 / VWN5 mixing** are **permanently retired**. *(Private **GitHub Codespaces** and **GitHub Actions** on your own personal private template repository remain fully supported under your own personal GitHub / Student Developer Pack quota.)*
> - **Student Default DFT (`r2SCAN-D4`) vs. Instructor ORCA 7.0.0 (`PZ81`) Escalation:** Use **`r2SCAN-D4`** as your open-source DFT default (`grids.level=4` for optimization/frequencies, `grids.level=5` for tight anharmonic differentiation; exact monoisotopic masses). High-precision 4D/5D/6D PES and FTMW escalation jobs (**`Tier-R1`** = PI-approved high-level department-workstation / managed GPU coupled-cluster and double-hybrid benchmark tier) are executed by Dr. Klaassen on Cumberland University's department workstation and managed GPU compute (including approved instructor Colab GPU overflow) running **ORCA 7.0.0 (`PZ81`)** with **`revDSD-PBEP86-D4/2021`** (+ semi-rigid VPT2 where valid, or adiabatic 1D–3D DVR via `scripts/dvr_6d_bridge.py` for floppy VdW modes) and **canonical `CCSD` / `CCSD(T)` / `CCSD(T)-F12/RI`** (`DLPNO-CCSD(T)` is **banned** on noncovalent VdW dimers under **`EXIT 408`**; `r2SCAN-3c` and `wB97X-V` are **banned** in ORCA GPU mode under **`EXIT 409`**).
> - **Automatic Finished + Failed Run Staging Hook & Dual-Channel Submission:** Run every `orca`, `xtb`, `crest`, `mlff`/`pyscf`, and `spcat`/`spfit` job through `scripts/cochem_run_hook.py` (or `scripts/run_spcat_spfit_with_hook.py`). Both **finished (`exit == 0`) AND failed/timed-out (`exit != 0`)** runs undergo deterministic `CoChem-ORACLE` VdW preflight validation (Hill formula, charge, multiplicity, `PZ81`, `leg_AB` dimer output vs. `leg_A` bare-monomer output trap, zero-PII scrubber, binary stripping, `<= 16 MiB` cap), emit `run_receipt.json` (`cochem.run-receipt/1`) and `FAILURE_DIAGNOSIS.json` (`cochem.failure-diagnosis/1`), and write append-only bundles into `staging/<PROJECT>/runs/` + `LATEST_STAGED.json`. Submit staged packets to Drive through the **Dual-Channel Submission** flow: **(i) Step-4 Voilà `<a download>` -> CU Chemistry Feedback Portal (`Upload Run Escalation Packet`, `<= 8 MiB` inline RPC or `8–16 MiB` direct Drive + receipt metadata)**, AND **(ii) GitHub Actions `CoChem-*-handoff-v2-*` private-repo mirroring (read-only GitHub App -> Oracle `/v6/cure/drive-stage`)**. Verified instructor returns arrive in your project's `verified_returns/` folder and the **CU Chemistry Course & Research Portal**.
> - **Key Technical Terms (Quick Glossary):**
>   - **`Tier-R1`:** PI-approved high-accuracy escalation tier executed on department workstation / managed GPU compute (ORCA 7.0.0 `PZ81` `revDSD-PBEP86-D4/2021`, `NumFreq`, and canonical `CCSD(T)-F12/RI`).
>   - **`CS-09`:** Benchmark intermolecular radial-DVR validation case study (starting from the `H2···SO2` / `H2···OCS` coupled-cluster radial cut protocol) used as the template for adiabatic 1D radial eigenstate checks and 300-DPI radial PES figures.
>   - **`leg_A` (vs. `leg_AB`):** In a 5-leg counterpoise BSSE archive (`out.tar`), `run_A/leg_A.out` is the bare Monomer A single-point output (alphabetically first), whereas `run_AB/leg_AB.out` is the full dimer output. Blindly scraping the first `.out` file traps you with monomer energies and monomer rotational constants!
> - **Course Grading Weights (`60% / 30% / 10%`):**
>   - **60%** — Biweekly Research Checkpoints (`B1–B6`, `6 × 10%`)
>   - **30%** — Publication-Ready Manuscript & FAIR Zenodo Supporting Information (SI) Lock (Week 16)
>   - **10%** — External Conference Abstract & Poster/Dissemination Milestone (staged Fri, Apr 23, 2027; regional Spring 2027 venues include **TAS Middle TN** [Sat, Apr 10, 2027, Vol State CC — Confirmed 2027; abstract deadline TBA] and **TAS Eastern** [Thu, Apr 8, 2027, 2–5 PM, Walters State CC — Confirmed 2027; abstract deadline TBA]; approved summer/fall venues such as ISMS, ACS Fall, or SERMACS are also accepted without late penalties)
>   - *(All official course grades are recorded exclusively in Canvas LMS; shared Google Docs and Sheets store zero numerical grades or personal identifiers.)*

---

## Plain-English CHEM 490CDR Student ↔ Professor Handoff (`CU Chemistry Course & Research Portal`)

- **What you stage and submit after every run (Dual-Channel Submission):** `scripts/cochem_run_hook.py` validates every finished or failed calculation locally, strips `.gbw`/`.chk`/`.exe` binaries, enforces `<= 16 MiB`, and writes append-only bundles to `staging/<PROJECT>/runs/<run_id>/` (`VDW01_HCOOH_HSH`, `VDW02_HCOOH_NNO`, `VDW03_H2_SO2`, `S01_H2_OCS`, or `S02_HCOOH_OCS`) + `LATEST_STAGED.json`. Deliver staged packets via either channel: **(i) Step-4 Voilà `<a download>` -> CU Chemistry Feedback Portal (`Upload Run Escalation Packet`, `<= 8 MiB` inline RPC or `8–16 MiB` direct Drive + receipt metadata)**, OR **(ii) GitHub Actions `CoChem-*-handoff-v2-*` private-repo mirroring (read-only GitHub App -> Oracle `/v6/cure/drive-stage`)**. *(Never include student names, emails, A-numbers, or credentials anywhere in your repository or staging bundles.)*
- **What Dr. Klaassen's department compute executes:** After automated SHA-256 verification and deterministic `CoChem-ORACLE` validation (`EXIT 408` DLPNO ban on VdW dimers, `EXIT 409` GPU keyword ban, `00_guidance_and_dossier/TargetCard.json` stoichiometry check), and **PI pre-flight approval**, Dr. Klaassen runs your queued high-level jobs via `cochem_workstation_job_runner` on Cumberland's department workstation and managed GPU compute (including approved Colab GPU overflow) using **ORCA 7.0.0 (`PZ81`)**: `revDSD-PBEP86-D4/2021` + `NumFreq` minimum verification + semi-rigid VPT2 and canonical `CCSD` / `CCSD(T)` / `CCSD(T)-F12/RI` CBS benchmarks.
- **What comes back to you:** Download your **`CoChem-ORACLE` verified return package** (`<handle>__VERIFIED_RETURN.zip`, `.sha256`, and HMAC receipt containing converged canonical ORCA 7.0.0 `.out`/`.xyz` files and `CoChem-SCRIBE` tables) from your project's **`verified_returns/`** Drive folder or the **CU Chemistry Course & Research Portal** for local parsing, two-point Helgaker CBS extrapolation with `cochem-bench`, adiabatic 1D–3D DVR with `scripts/dvr_6d_bridge.py`, and rotational assignment alongside experimental **Tennessee Tech University** CP-FTMW spectra.

---

## Week 1 Onboarding — Private Repository Setup, Codespace, Zero-Secret Binding & TargetCard Lock (Jan 11–15)

### Step 1: Create Your Personal Private `CoChem-[target]` Repository
1. Open [`ProfJJK-CoChem/CoChem-BASE`](https://github.com/ProfJJK-CoChem/CoChem-BASE) and click **Use this template → Create a new repository**.
2. Set the owner to **your own personal GitHub account** (never the instructor's `ProfJJK-CoChem` organization), set visibility to **Private**, name it for your assigned project (**`<your-github-username>/CoChem-HCOOH-HSH`** [`VDW01_HCOOH_HSH`], **`<your-github-username>/CoChem-HCOOH-NNO`** [`VDW02_HCOOH_NNO`], **`<your-github-username>/CoChem-H2-SO2`** [`VDW03_H2_SO2`], **`<your-github-username>/CoChem-H2-OCS`** [`S01_H2_OCS`], or **`<your-github-username>/CoChem-HCOOH-OCS`** [`S02_HCOOH_OCS`]), and invite **`ProfJJK`** as a collaborator.
3. Run `CoChem-BASE` **GitHub Codespaces** and **GitHub Actions** workflows for open-source tooling (`PySCF`, `xTB`, `CREST`, `TOPOS`, `TORQ`, `GEOM`, `SCRIBE`, `SPCAT`, `SPFIT`) using **your own personal GitHub / GitHub Education Student Developer Pack quota** (apply for the free Student Developer Pack if you have not already). Keep at most **1 active Codespace** within the **15 GB** storage cap to prevent **`HTTP 402`** pauses. Do **not** add GitHub Secrets, do **not** open public cross-fork PRs, and do **not** file legacy `CoChem-Project-Access` GitHub Issues (permanently retired).

### Step 1b: Open Your Private Codespace & Verify Tools
1. Inside your new private repository, click **Code → Codespaces → Create codespace on main**. *(Private GitHub Codespaces is your standard interactive browser IDE; stop your Codespace at [github.com/codespaces](https://github.com/codespaces) when finished so you preserve monthly core-hours.)*
2. Confirm your Drive project folder's `00_guidance_and_dossier/TargetCard.json` is copied into `00_guidance_and_dossier/TargetCard.json` inside your repository (or keep the path pointed directly to your mounted/downloaded copy), and verify core tools load cleanly:
```bash
python --version
which xtb crest spcat spfit || true
topos capabilities && topos doctor
cochem-torq recipes
cochem-bench --help
cochem-geom --help
cochem-spycfit --help
python scripts/spcat_runner.py --help
# Optional: cochem-spyfy (only if installed in your environment)
cochem-scribe --help
```

### Step 2: Bind Your Repository with Your Personal `cochem://bind/v1/` URI (Portal Tab 1)
Open the **Spring 2027 Binding Deep Link**:
`https://script.google.com/a/macros/cumberland.edu/s/AKfycbxueV0iKb5PWU3sLlHa7lhBvlJSHMKgREvbdWx1JpUfrICXqXYdDjsJerCr0mm57jNI-A/exec?view=learner&wizard=bind&term=2027SP&course=CHEM490CDR`

```bash
# Replace <PROJECT> with your assigned project ID:
#   Lane A (continuing): VDW01_HCOOH_HSH | VDW02_HCOOH_NNO | VDW03_H2_SO2
#   Lane B (new):        S01_H2_OCS      | S02_HCOOH_OCS
python scripts/cochem_portal_link.py bind "cochem://bind/v1/2027SP/CHEM490CDR/<PROJECT>/SOLO/<PRJ_CODE>/<HMAC8>"
python scripts/cochem_portal_link.py status --json
python scripts/cochem_portal_link.py verify --json
```
*(All `cochem_portal_link.py` subcommands: `bind`, `status`, `verify`, and `stage` — append-only run ZIP + `.sha256` + `LATEST_STAGED.json` writer.)*
- Confirm `repo_visibility` is `"private"`, `slot_id` matches your assigned project (`VDW01_HCOOH_HSH`, `VDW02_HCOOH_NNO`, `VDW03_H2_SO2`, `S01_H2_OCS`, or `S02_HCOOH_OCS`), and your `00_guidance_and_dossier/TargetCard.json` loads with zero errors.
- Complete the **Target & Credit-Tier Lock Form** linked from the **CU Chemistry Course & Research Portal**.

### Step 3: Verify the Auto-Upload Run Hook (Finished + Failed) & Slot Validator
This lightweight smoke test checks that `scripts/cochem_run_hook.py` wraps a real CLI binary (`xtb --version`), captures a schema-valid `cochem.run-receipt/1` JSON, writes to `staging/<SLOT_DIR>/runs/` + `LATEST_STAGED.json`, and passes the fail-closed `G0–G5` validator:
```bash
# Slot S01 (H2···OCS) smoke test & G0-G5 check
python scripts/cochem_run_hook.py \
  --slot-id S01_H2_OCS \
  --target-id h2-ocs \
  --run-id b1_smoke_001 \
  --engine xtb \
  --target-card 00_guidance_and_dossier/TargetCard.json \
  --staging-root ./staging \
  -- xtb --version

python scripts/g0_g5_490cdr_validator.py \
  --staging-slot-dir staging/S01_H2_OCS \
  --target-card 00_guidance_and_dossier/TargetCard.json \
  --week-id B1

# Slot S02 (HCOOH···OCS) smoke test & G0-G5 check
python scripts/cochem_run_hook.py \
  --slot-id S02_HCOOH_OCS \
  --target-id hcooh-ocs \
  --run-id b1_smoke_001 \
  --engine xtb \
  --target-card 00_guidance_and_dossier/TargetCard.json \
  --staging-root ./staging \
  -- xtb --version

python scripts/g0_g5_490cdr_validator.py \
  --staging-slot-dir staging/S02_HCOOH_OCS \
  --target-card 00_guidance_and_dossier/TargetCard.json \
  --week-id B1

# Submit your staged ZIP packet via Dual-Channel Submission:
#   (i) Step-4 Voilà <a download> -> CU Chemistry Feedback Portal (Upload Run Escalation Packet:
#       <= 8 MiB inline RPC or 8-16 MiB direct Drive + receipt metadata), OR
#   (ii) GitHub Actions CoChem-*-handoff-v2-* artifact mirroring (read-only GitHub App -> Oracle /v6/cure/drive-stage)
```
*(Also intentionally test one failing command—e.g. a nonexistent input filename—to confirm `FAILURE_DIAGNOSIS.json` is emitted and staged cleanly.)*

---

## Required Input File Origins (Where Each Command Input Comes From)

| Input File | Generating Step / Template Origin |
| --- | --- |
| `00_guidance_and_dossier/TargetCard.json` | Provided in your private Google Drive project folder (`00_guidance_and_dossier/`); reference templates also exist in `CoChem-BASE` under `targets/`. |
| `h2_ocs_dimer.xyz` (`S01`) / `hcooh_ocs_dimer.xyz` (`S02`) | Initial starting dimer geometry exported from the B1 monomer optimizations (`r2SCAN-D4`) / `CoChem-BASE` `structures/` starter file (or built in `B2` with `rigid_6d_dimer_sampler.py`). |
| `request.json` | Generated from your `CoChem-TORQ` recipe template (`cochem-torq recipes` → save/edit your slot's request payload in `02_computational/03_tier_r1_handoff/request.json`). |
| `results/pes_radial_slice.json` | Extracted from your instructor-returned ORCA 7.0.0 (`PZ81`) canonical single-point radial scan (`out.tar`) or `CoChem-SCAN` radial slice JSON. |
| `results/pickett/*.int`, `.var`, `.par`, `.lin` | Starter Pickett input decks generated by `scripts/spcat_runner.py` / template decks in `03_spectroscopy/pickett/` using verified rotational constants (`B_e`/`B_0`) and dipole components. |
| `results/geom_vdw/comparison.json` | Written by `cochem-geom` when comparing calculated equilibrium ($r_e$/$B_e$), weighted $r_0$, and Kraitchman $|r_s|$ structures against experimental rotational constants. |
| `results/FactLedger.json` | Created in `B1` from your repository template (`scripts/fact_ledger.py --init` or starter skeleton in `05_manuscript_and_conferences/`) and updated incrementally from unmodified raw logs at each checkpoint (`B1–B6`, `W16`). |

---

## 16-Week Biweekly Research Workflow (`B1`–`B6`, Spring Break Wk 8, `W15` Closure & `W16` Lock)

> **Due-Date Rhythm:** Recommended target Saturday; hard Canvas lock **Sunday, 11:59 PM CT** (`B1` Jan 31, `B2` Feb 14, `B3` Feb 28, `B4` Mar 21, `B5` Apr 4, `B6` Apr 18). Week 15 Closure and External Conference Milestone (10%) lock **Friday, Apr 23, 2027, 11:59 PM CT**; Final Manuscript & FAIR SI Lock (30%) is due **Thursday, Apr 29, 2027, 5:00 PM CT** with an explicit **7-hour technical grace window** until the permanent coursework cutoff. **All learner coursework submissions close permanently Thursday night of Finals Week (Thursday, April 29, 2027, 11:59 PM CT)** — no coursework submissions are accepted after that time. **Monday, May 3, 2027 (Final Grades Due)** is strictly the professor's grading deadline, NOT a student submission deadline.

### `B1` (Weeks 2–3, Jan 19–31) — Literature Matrix, Monomers & Private Repo Binding
- Compile your peer-reviewed literature matrix (`01_literature/literature_matrix.csv` + `references.bib`: prior experimental rotational constants, dipole moments, dissociation energies, and benchmark theory for `H2···OCS` or `HCOOH···OCS`).
- **Mandatory Monomer Optimization & Frequency Check (`N_imag == 0`):** Optimize isolated monomers (`H2` and `OCS` for `S01`; `trans`-/`cis`-`HCOOH` and `OCS` for `S02`) with local `r2SCAN-D4` (`grids.level=4`) via `scripts/cochem_run_hook.py`, confirm every monomer converges with **`N_imag == 0`**, initialize `results/FactLedger.json`, and validate your staged slot with `scripts/g0_g5_490cdr_validator.py --week-id B1` before Sunday, Jan 31.

### `B2` (Weeks 4–5, Feb 1–14) — Conformational PES, 6D Sampler & `Tier-R1` Escalation (`CoChem-TOPOS`, `xTB`, `CREST 3.0.2`)
Always pass **`--legacy --xnam "$(which xtb)" --nocross`** when running CREST 3.0.2, wrapped by `scripts/cochem_run_hook.py`:
```bash
# Slot S01 — H2···OCS (4D rigid Jacobi PES; input h2_ocs_dimer.xyz from B1/starter)
topos capabilities && topos doctor
python scripts/cochem_run_hook.py --slot-id S01_H2_OCS --target-id h2-ocs --run-id b2_xtb --engine xtb \
  --target-card 00_guidance_and_dossier/TargetCard.json -- xtb h2_ocs_dimer.xyz --opt tight --gfn 2
python scripts/cochem_run_hook.py --slot-id S01_H2_OCS --target-id h2-ocs --run-id b2_crest --engine crest \
  --target-card 00_guidance_and_dossier/TargetCard.json -- crest h2_ocs_dimer.xyz --gfn2 --nci --legacy --xnam "$(which xtb)" --nocross -T 2

# Slot S02 — HCOOH···OCS (5D rigid / 6D OH-torsion PES; zero 14N hyperfine; input hcooh_ocs_dimer.xyz from B1/starter)
python scripts/cochem_run_hook.py --slot-id S02_HCOOH_OCS --target-id hcooh-ocs --run-id b2_xtb --engine xtb \
  --target-card 00_guidance_and_dossier/TargetCard.json -- xtb hcooh_ocs_dimer.xyz --opt tight --gfn 2
python scripts/cochem_run_hook.py --slot-id S02_HCOOH_OCS --target-id hcooh-ocs --run-id b2_crest --engine crest \
  --target-card 00_guidance_and_dossier/TargetCard.json -- crest hcooh_ocs_dimer.xyz --gfn2 --nci --legacy --xnam "$(which xtb)" --nocross -T 2
```
- Screen candidate minima with `r2SCAN-D4` (`N_imag == 0`; flag intermolecular soft modes `< 50 cm⁻¹` for DVR treatment) and stage your 4D (`H2···OCS`) or 5D/6D (`HCOOH···OCS`) Jacobi PES grid for Dr. Klaassen's `Tier-R1` ORCA 7.0.0 (`PZ81`) escalation.

### `B3` (Weeks 6–7, Feb 15–28) — Multilevel Benchmarks, CBS Extrapolation & External Conference Abstract Draft (`CoChem-BENCH`, `CoChem-TORQ`)
- **Timing & PI Pre-Flight Approval Gate:** Stage your `request.json` early in Week 6 (target Wed Feb 17). All `Tier-R1` ORCA 7.0.0 / canonical `CCSD(T)-F12/RI` queue dispatches require **Dr. Klaassen's PI pre-flight approval** before entering department workstation, managed GPU, or approved Colab GPU execution.
- **ORCA 7.0.0 `PZ81` Parity:** ORCA 7.0.0 switched the LDA correlation default from `VWN5` (ORCA 6.1.1) to `PZ81`. Never mix ORCA 6.1.1 and ORCA 7.0.0 single points on the same PES.
- **Non-Benchmark `(2,3)` DZ/TZ Flag:** `cochem-bench` explicitly flags two-point **`(2,3)` DZ/TZ CBS extrapolations as non-benchmark** (publication-grade CBS requires at least `(3,4)` TZ/QZ or `(4,5)` QZ/5Z basis pairs).
- **Inspect Qualified Recipes (`CoChem-TORQ`) & Validate `request.json`:**
```bash
cochem-torq recipes
cochem-torq matrix | head -n 20
cochem-torq validate --request request.json --execution local_validation
cochem-torq execute --request request.json --output-dir results/torq_run
cochem-bench --help
```
- Draft your **External Conference Abstract** (targeting ISMS, ACS Fall, SERMACS, or another approved scientific venue as a standalone 10% research dissemination milestone).

### Week 8 (Mar 1–5) — Spring Break (No Classes or Checkpoints Due)
- No required deadlines during Spring Break; any long-running instructor ORCA 7.0.0 escalation jobs return in time for Week 9 (`B4`).

### `B4` (Weeks 9–10, Mar 8–21) — Adiabatic 1D–3D DVR, Weighted $r_0$, Kraitchman $|r_s|$ & 8–18 GHz CP-FTMW Simulation (`CoChem-GEOM`, `SPCAT`, `CoChem-SPYFY` / GruLab `SURF`)
Because van der Waals dimers possess floppy intermolecular large-amplitude motions (active VdW soft-mode DVR flag **`ω < 50 cm⁻¹`**; general rectilinear VPT2 soft-mode regime warning **`ω < 100–120 cm⁻¹`**), compute bound vibrational eigenstates and **`CS-09`** radial cuts with **`scripts/dvr_6d_bridge.py`**, perform weighted $r_0$ fitting with `cochem-geom`, compute Kraitchman single-substitution $|r_s|$ coordinates with `scripts/kraitchman_rs.py --course-id CHEM490`, and simulate your 8–18 GHz CP-FTMW spectrum:

- **`S01` (`H2···OCS`) Verified CP5 Seed Provenance:** Equilibrium constants below trace directly to the instructor-verified ORCA 7.0.0 `PZ81` 5-leg counterpoise benchmark **`job_h2ocss3cp5v601`** (`revDSD-PBEP86-D4/2021 aug-cc-pVTZ`, cuEST FP64, dimer output **`run_AB/leg_AB.out`**: `E_AB = -512.271080542251 Eh`, `A = 22550.01 MHz`, `B = 6038.21 MHz`, `C = 4762.86 MHz`, `mu_a = 0.719 D`, planar inertial defect $\Delta_e = 0.00\text{ u \AA}^2$, `BSSE = 0.0976 kcal/mol` / `32.56%` of raw binding `-0.2999 kcal/mol`; exact monoisotopic reduced mass **`1.950102 amu`**). Never scrape `run_A/leg_A.out` (bare linear `OCS`, `A = 0.00 MHz`).
- **`S02` (`HCOOH···OCS`) Parameters:** Zero `14N` nuclear quadrupole hyperfine splitting; exact monoisotopic reduced mass $\mu = (46.005479 \times 59.966986)/(46.005479 + 59.966986) =$ **`26.033 amu`**. Replace `<A_BE>`, `<B_BE>`, `<C_BE>`, `<MU_A>`, `<MU_B>` below with your verified `run_AB/leg_AB.out` equilibrium values from your returned `Tier-R1` package.

> **Methodological Note on PySCF `CCSD/cc-pVDZ` Comparisons:**
> - **All-Electron Default in PySCF vs. Frozen-Core in ORCA:** PySCF **`cc.CCSD(mf, frozen=None)` correlates all electrons by default** (unlike ORCA, which uses the **frozen-core approximation** by default). Students comparing PySCF `CCSD` energies or geometries against ORCA frozen-core results **must pass `frozen=<n_core>` explicitly** (matching the number of core orbitals in the complex) so electron-correlation spaces agree apples-to-apples!
> - **Canonical `CCSD` vs. `CCSD(T)` Structural Bias:** Canonical `CCSD` without perturbative triples `(T)` systematically **underestimates covalent bond lengths** (and therefore **overestimates equilibrium rotational constants $B_e$**). Treat local `CCSD/cc-pVDZ` structures as screening baselines only; benchmark $r_e$/$B_e$ comparisons require **canonical `CCSD(T)`** / `CCSD(T)-F12/RI` or `revDSD-PBEP86-D4/2021` returned from Dr. Klaassen's department compute.

```bash
# --- Slot S01 (H2···OCS, mu = 1.950102 amu, 4D rigid Jacobi) ---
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
  --slot-id S01_H2_OCS \
  --output-receipt results/pickett/run_receipt.json

# --- Slot S02 (HCOOH···OCS, mu = 26.033 amu, 5D rigid / 6D OH-torsion, zero 14N hyperfine) ---
python scripts/dvr_6d_bridge.py --input results/pes_radial_slice.json --mode radial_1d --mass-amu 26.033 --output results/dvr_radial_s02.json
python scripts/spcat_runner.py \
  --a-mhz <A_BE> --b-mhz <B_BE> --c-mhz <C_BE> \
  --mu-a <MU_A> --mu-b <MU_B> --temperature-k 2.0 \
  --freq-min-ghz 8.0 --freq-max-ghz 18.0 \
  --constant-type Be --allow-unvibrated-be \
  --output-json results/hcooh_ocs_8_18ghz.json \
  --output-csv results/hcooh_ocs_8_18ghz.csv

python scripts/run_spcat_spfit_with_hook.py \
  --tool spcat \
  --work-dir results/pickett \
  --target-id hcooh-ocs \
  --run-id b4_spcat_001 \
  --slot-id S02_HCOOH_OCS \
  --output-receipt results/pickett/run_receipt.json

cochem-spycfit --help
# Optional: cochem-spyfy (only if installed; primary SPCAT/SPFIT driver is scripts/spcat_runner.py + cochem-spycfit)
```
*(Distinguish equilibrium $B_e$ from vibrationally averaged $B_0 = B_e + \Delta B_{\text{vib}}$ before comparing with Tennessee Tech CP-FTMW / GruLab SURF line frequencies.)*

### `B5` (Weeks 11–12, Mar 22–Apr 4) — SAPT / QTAIM / NBO7 Bonding Analysis, SPFIT Refinement & Methods–Results Draft
- **Intermolecular Energy Decomposition (`Psi4`):** Run **`SAPT2+(3)dMP2/aug-cc-pVTZ`** (gold-standard total-energy decomposition; also report `SAPT2+(3)/aug-cc-pVTZ` when evaluating individual electrostatics / exchange / induction / dispersion component accuracy) on your verified global and secondary minima via `Psi4` (staged through the Klaassen Lab computational queue if exceeding Codespace RAM).
- **Topological Electron-Density Analysis (`Multiwfn`):** Generate **QTAIM** bond critical points ($\rho_{\text{BCP}}$, $\nabla^2\rho$, $H(r)$, $V/G$ ratio) and **IGMH** ($\delta g^{\text{inter}}$) isosurfaces in `Multiwfn` using `.wfn`/`.fchk`/`.molden` wavefunctions exported from your verified `Tier-R1` geometry.
- **Natural Bond Orbital Analysis (`NBO7`):** Run **`NBO7`** second-order perturbation ($E^{(2)}$) donor–acceptor analysis on Cumberland's licensed department workstation (students do not need a personal `NBO7` license). Do not equate $E^{(2)}$ directly to SAPT induction.
- **Pickett `SPFIT` Refinement:** Refine Watson A-reduction Pickett `spfit` predictions with isotopic shifts (`13C`, `34S`, `18O`, `D2`/`HD` for `S01`; `13C`, `34S`, `18O`, `DCOOH`/`HCOOD` for `S02` — zero `14N` hyperfine for either slot) for Tennessee Tech Gru Lab measurement planning:
```bash
# Slot S01
python scripts/run_spcat_spfit_with_hook.py --tool spfit --work-dir results/pickett --target-id h2-ocs --run-id b5_spfit_001 --slot-id S01_H2_OCS --output-receipt results/pickett/run_receipt.json
# Slot S02
python scripts/run_spcat_spfit_with_hook.py --tool spfit --work-dir results/pickett --target-id hcooh-ocs --run-id b5_spfit_001 --slot-id S02_HCOOH_OCS --output-receipt results/pickett/run_receipt.json
```
*(Ensure your Pickett `.par`, `.var`, `.int`, and `.lin` decks exist in `results/pickett/` — generated from your `B4` `spcat_runner.py` outputs or starter templates — before invoking `spfit`.)*
- Draft the **Computational Methods** and **Results** sections in your **Draft Manuscript Outline** Google Doc.

### `B6` (Weeks 13–14, Apr 5–18) — Full Manuscript Draft, `CoChem-SCRIBE` Figures & `FactLedger` Provenance Audit
Generate publication-grade 300-DPI figures (including `CS-09` radial DVR panels) and SHA-256-verified `FactLedger.json` / `FactLedger.md` manifests:
```bash
cochem-scribe --help
cochem-scribe render-geom \
  --input results/geom_vdw/comparison.json \
  --out-png results/vdw_geom.png \
  --out-pdf results/vdw_geom.pdf
python scripts/fact_ledger.py --verify results/FactLedger.json
```
*(Optional & Strictly Voluntary — **0% grade impact**: You may optionally complete the private **Week-14 ICMJE Signoff Form** on Portal Tab 4 if you plan to participate as a co-author on an external journal manuscript.)*

### Week 15 Closure (Apr 19–23) & Week 16 Final Lock (Apr 26–29)
- **Week 15 Closure (Fri, Apr 23, 2027, 11:59 PM CT):** Complete FAIR Supporting Information (SI) pre-flight (`README_DATA_DICTIONARY.md`, optimized `.xyz` geometries, Pickett `.var`/`.int`/`.cat` decks, figure source CSVs, `SHA256SUMS.txt`, zero personal identifiers) and stage your **External Conference Abstract & Poster/Dissemination Milestone (10%)** packet (regional Spring 2027 venues: **TAS Middle TN** [Sat, Apr 10, 2027, Vol State CC — Confirmed 2027; abstract deadline TBA] and **TAS Eastern** [Thu, Apr 8, 2027, 2–5 PM, Walters State CC — Confirmed 2027; abstract deadline TBA]; approved summer/fall venues such as ISMS, ACS Fall, or SERMACS are also accepted without late penalties).
- **Week 16 Final Lock (Thu, Apr 29, 2027, 5:00 PM CT) + 7-Hour Technical Grace Window:** Submit your **Publication-Ready Manuscript & FAIR Zenodo SI Lock (30%)** bundle with verified `FactLedger.json` traceability by **Thu, Apr 29, 2027, 5:00 PM CT**. An explicit **7-hour technical grace window** covers final upload retries until the permanent cutoff. **All learner coursework submissions close permanently Thursday night of Finals Week (Thursday, April 29, 2027, 11:59 PM CT).** **Monday, May 3, 2027 (Final Grades Due)** is strictly the professor's grading deadline, NOT a student submission deadline.

---

## Appendix — Instructor Department-Computer ORCA 7.0.0 (`PZ81`) Handoff Reference (Run by Dr. Klaassen Only)

> **For Students:** High-level ORCA 7.0.0 (`PZ81`) calculations run on Cumberland University's department workstation and managed GPU compute (including approved Colab GPU overflow) via `cochem_workstation_job_runner` after PI pre-flight approval. **`EXIT 408`** bans `DLPNO-CCSD(T)` on VdW dimers; **`EXIT 409`** bans `r2SCAN-3c` and `wB97X-V` in ORCA GPU mode.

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
   - **Mandatory LAM Guard (`< 50 cm^-1` active VdW soft-mode DVR flag; `< 100–120 cm^-1` general rectilinear VPT2 regime):** Restrict rectilinear `! VPT2` $\Delta B_{\text{vib}}$ strictly to **semi-rigid modes**. Flag intermolecular VdW modes with $\omega < 50\text{ cm}^{-1}$ for mandatory adiabatic 1D–3D DVR (`scripts/dvr_6d_bridge.py`), and apply caution across the broader `< 100–120 cm^-1` soft-mode regime.

```orca
# Step 2a — Optimize at B3LYP D4 / def2-TZVPPD first (space-separated "B3LYP D4"; verify same minimum as Deck 1a):
! B3LYP D4 def2-TZVPPD RIJCOSX def2/J VeryTightOpt VeryTightSCF DefGrid3
%pal nprocs 4 end
%maxcore 2000
* xyzfile 0 1 deck1a_revdsd_opt.xyz
```

```orca
# Step 2b — Standalone native VPT2 on the Step 2a converged geometry (semi-rigid modes only; LAM guard < 50 cm^-1 flag / < 100-120 cm^-1 regime; do NOT combine Opt + VPT2):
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
| `WRONG_COMPOUND` / `leg_AB` scrape trap | Output Hill formula, charge, or multiplicity mismatched `00_guidance_and_dossier/TargetCard.json`, or `leg_A` / ghost atoms (`:`) were parsed as the dimer. Verify `run_AB/leg_AB.out` has all real dimer atoms (`CH2OS` for `S01`, `C2H2O3S` for `S02`). |
| Upload / staging delivery needed | Submit the validated ZIP from `staging/<PROJECT>/runs/` via **Dual-Channel Submission**: (i) Step-4 Voilà `<a download>` -> **CU Chemistry Feedback Portal (`Upload Run Escalation Packet`, `<= 8 MiB` inline RPC or `8–16 MiB` direct Drive + receipt metadata)**, or (ii) GitHub Actions `CoChem-*-handoff-v2-*` private-repo mirroring (read-only GitHub App -> Oracle `/v6/cure/drive-stage`). |
| CREST 3.0.2 hangs or misses `xtb` | Always pass `--legacy --xnam "$(which xtb)" --nocross`. |
| Imaginary Kraitchman coordinate (`r_s^2 < 0`) | Real physical Costain zero-point vibrational effect near a principal axis or symmetry plane. Report `null` / `IMAGINARY` honestly; never replace with `0.0`. |
