# CHEM 312L Step-by-Step Student Guide (Cumberland University)

Welcome to **CHEM 312 / 312L Organic Chemistry II Laboratory** at **Cumberland University** (Dr. Joshua J. Klaassen), partnering with **Tennessee Tech University** (external CP-FTMW microwave spectroscopy collaborator).

This is your **single end-to-end guide** from Day 1 through Milestone 4 (`M1`–`M4`). Every workflow name, folder path, input field, and Codespace terminal command below matches the live `CoChem-BASE` repository and `CoChem-CURE` (`cochem.course-provider/1`) course registry verbatim.

> **Course Boundaries (Read First):**
> - **4-Fork Public Team Protocol Required:** Every teammate (**Seats `L`, `A`, `B`, `C`**) clicks **Fork** on [`ProfJJK-CoChem/CoChem-BASE`](https://github.com/ProfJJK-CoChem/CoChem-BASE), keeps visibility **Public**, and keeps the repository name **`CoChem-BASE`**. Public forks get unlimited free GitHub Actions minutes and are required by **M1 Rubric C4**. Do **not** create a private repo for CHEM 312L, and do **not** add collaborators or Personal Access Tokens (PATs).
> - **100% Browser GitHub Actions + GitHub Codespaces (Zero Local Installs, Zero Licenses):** CHEM 312L runs entirely in your personal GitHub account using **GitHub Actions** (4-thread CPU runners) and **GitHub Codespaces** (`2-core` default) with open-source engines only (`PySCF 2.14.0`, `xTB`, `CREST 3.0.2`, `CoChem-KINETIC` / `cochem-kinetic`, `CoChem-SCRIBE` / `cochem-scribe`, `calpgm spcat/spfit`). Student CPU Actions runs use **multi-seed randomized CREST (`crest_seeds=4`) with zero CPU PyTorch/MLFF** overhead. Students never install local Python, never touch external cloud GPU notebooks, never use licensed programs (`ORCA`/`CFOUR`), and never enter API tokens.
> - **Student Default DFT (`r2SCAN-D4`) & Professor GPU/Workstation Escalation:** Use **`r2SCAN-D4`** as the student default DFT method for geometry optimizations (`grids.level=4`), harmonic frequencies, and 12-shard variational Fermi-polyad GVPT2 + DVPT2 (workflow file `05_gvpt2_6shard_anharmonic.yml`, which runs 12 parallel shards; `step_size='0.04'`, `dq=0.04`, `grids.level=5`, `OMP_NUM_THREADS=4`, **never `STO-3G`**; `B3LYP-D3BJ` remains available as an optional secondary hybrid), with **exact monoisotopic masses** and **ZPE / $\Delta G$ Boltzmann weighting** (never raw electronic energies alone). Use **`wB97M-V`** / **`wB97X-V`** (range-separated hybrid DFT with VV10 nonlocal correlation; never `wB97X-D3`, and never double-count D3/D4 on top of VV10) for gas-only 5-leg ghost-atom counterpoise BSSE (`opt_basis=def2-TZVP`, `bsse_basis=def2-TZVPD`) and diffuse anionic/acid-shuttle NAS (`def2-TZVPP` / `def2-TZVPPD` + PCM). Higher-level **adaptive multi-MLFF GPU conformer refinement**, **`revDSD-PBEP86-D4/2021`**, **Track-A canonical `ORCA 7.0.0` `CCSD(T)-F12/RI`** (`DLPNO-CCSD(T)` is strictly **banned** on Track-A noncovalent van der Waals complexes), and **scoped Track-B covalent Week-10 NAS `ORCA 7.0.0` `DLPNO-CCSD(T1)` `TightPNO/2026` `aug-cc-pVTZ` + `CPS(6/7)` + SMD** run on **professor GPU and department workstations via Seat-L Biweekly Google Drive Intake (`TEAM_0X/W01..W15`, `scripts/lead_preflight_signoff.py --team-forks`) -> CoChem Pipeline 6.0.0** (never on student CPU runners).
> - **Canvas (Milestone PDFs) + Seat-L Biweekly Google Drive Intake (`W01`–`W15`, Zero-PII Calculation Bundles & Agent Coaching Cards):** Submit every Milestone PDF (`M1`–`M4`) to your **Canvas** assignment, and upload/download your zero-PII `cochem.student-handoff/2` `.zip` calculation bundles (`<= 16 MiB`) and `CoChem-ORACLE` verified return packages through **Seat-L Linked Google Drive Folder (`TEAM_0X/W01..W15`)**.
> - **Standardized Weekly/Biweekly Schedule:** **Seat PRs & staging due Friday 5:00 PM CT -> automated reminder Friday 8:00 PM CT -> biweekly Seat-L sign-off & `staging/` -> `checked/` promotion Saturday 11:59 PM CT -> Sunday 6:00 AM CT sweep; lab wipe-down 4:45 PM, CO quiz 4:30–4:55 PM CT.**
> - **Standardized Lab Conventions:** Nicolet iS50 diamond ATR-FTIR spectra are recorded at **`0.5 cm^-1` resolution** (`n_1 = 2.417`, `45.0 deg`). Your AI disclosure log is **`AI_Usage_Log.md`** (starter template already committed at the root of your fork—update it before every sign-off).

---

## 4-Fork Team Integration Protocol (`Seats L, A, B, C` — Zero Collaborator Invites, Zero PATs)

Every 4-person lab team uses the **4-Fork Team Integration Protocol**:

1. **Four Independent Public Forks (Per-Account Quotas & 90-Day Artifact Retention):** Each teammate (`Seat L`, `Seat A`, `Seat B`, `Seat C`) forks `ProfJJK-CoChem/CoChem-BASE` into their **own personal GitHub account** (`https://github.com/<your-handle>/CoChem-BASE`, visibility **Public**), and enables workflows on their own fork (`Actions` tab -> **`I understand my workflows, go ahead and enable them`**).
   - **Per-account & teamwide free capacity:** Each personal GitHub account carries its own free **`20`-concurrent-runner** GitHub Actions quota and **`120` Codespaces core-hours/month** (`4 × 20 = 80` concurrent GitHub Actions CPU runners and `480` free Codespaces core-hours/month across the 4 accounts)—with **zero** collaborator invites, **zero** Personal Access Tokens (PATs), and clean per-student commit authorship.
   - **Run `workflow_dispatch` (`student_conformers.yml` and `04`–`07`) in YOUR OWN fork:** Never run another teammate's workflow on Seat L's fork. Because **GitHub Actions artifacts expire after 90 days**, always download/verify and **commit your permanent outputs into `results/seat_<X>/`** on your own fork.
2. **Per-Seat Output Paths (Zero Merge Conflicts):** Each teammate commits outputs into their **dedicated per-seat folder**:
   - **Seat L (Project Lead):** `results/seat_L/`
   - **Seat A:** `results/seat_A/`
   - **Seat B:** `results/seat_B/`
   - **Seat C:** `results/seat_C/`
3. **Cross-Fork Pull Request into Seat L's Fork (`Seat PRs & staging due Friday 5:00 PM CT` -> reminder `Friday 8:00 PM CT`):**
   - Once your seat's files are committed and pushed to your own fork, open your fork's GitHub home page and follow this exact sequence (otherwise GitHub targets upstream `ProfJJK-CoChem/CoChem-BASE` by default!):
     1. Click **`Contribute`** → **`Open pull request`** → click **`compare across forks`**.
     2. Change **base repository** from `ProfJJK-CoChem/CoChem-BASE` to **`<SeatL-handle>/CoChem-BASE` (`base: main`)**, keeping **head repository** as your fork (`<SeatX-handle>/CoChem-BASE`, `compare: main`).
     3. *(Direct compare URL shortcut:* `https://github.com/<SeatL>/CoChem-BASE/compare/main...<SeatX>:CoChem-BASE:main`*)*
     4. Click **Create pull request**.
   - **Seat L Merge Rules (CRITICAL):**
     - If GitHub displays **`Approve and run`** on a first-time contributor's cross-fork PR, Seat L clicks **`Approve and run`** to allow checks to run.
     - Seat L merges every cross-fork PR strictly with **`Create a merge commit`** (**NEVER** use *Squash and merge* or *Rebase and merge*—squashing or rebasing rewrites commit hashes and breaks distinct per-seat commit-SHA verification!).
     - Seat L then runs `scripts/lead_preflight_signoff.py` **with `--team-forks`** and promotes `staging/` -> `checked/` by **Saturday 11:59 PM CT** for the **Sunday 6:00 AM CT sweep**.

---

## Plain-English Organic Chemistry 2 Professor Handoff Box (Seat-L Linked Biweekly Google Drive Folder (`TEAM_0X/W01..W15`))

- **What you submit:**
  1. Upload your Milestone PDF (with your clickable public-fork GitHub Actions Run URL, Commit SHA, `FactLedger` SHA-256, and `AI_Usage_Log.md`) to your **Canvas assignment**.
  2. **Schedule:** **Seat PRs & staging due Friday 5:00 PM CT -> automated reminder Friday 8:00 PM CT -> biweekly Seat-L sign-off & `staging/` -> `checked/` promotion Saturday 11:59 PM CT -> Sunday 6:00 AM CT sweep; lab wipe-down 4:45 PM, CO quiz 4:30–4:55 PM CT.** Your team's **Group Project Lead (`Seat L`)** merges the team's cross-fork PRs (`Create a merge commit`), seals the submission with `scripts/lead_preflight_signoff.py --team-forks`, and promotes your verified, zero-PII `cochem.student-handoff/2` `.zip` calculation bundle (`<= 16 MiB`) into `checked/` in your team's **Seat-L Linked Google Drive Folder (`TEAM_0X/W01..W15`)**. *(Never put student names, emails, or Canvas IDs inside the `.zip`—the 6-Gate Pre-Flight Validator `G0`–`G5` verifies SHA-256 integrity and scans for zero PII before routing to CoChem Pipeline 6.0.0.)*
- **What CoChem Pipeline 6.0.0 + your professor does with it (in Organic Chemistry 2 terms):** Automatically verifies your SHA-256 digest and scans the bundle in an isolated sandbox (`G0`–`G5`), then escalates passing bundles on compute-trigger weeks (`W03`, `W07`, `W09`, `W10`, `W11`, `W13`, `W14`) onto **professor GPU and Cumberland department workstations** (via CoChem Pipeline 6.0.0 and `cochem_workstation_job_runner`, never run by students). Those runs perform multi-MLFF conformer checks, double-hybrid `revDSD-PBEP86-D4/2021` benchmarks, opt-in GPU solvent-TS refinement, **Track-A canonical `ORCA 7.0.0` `CCSD(T)-F12/RI`** (`DLPNO-CCSD(T)` is strictly **banned** on Track-A noncovalent van der Waals complexes), and **scoped Track-B covalent Week-10 NAS `ORCA 7.0.0` `DLPNO-CCSD(T1)` `TightPNO/2026` `aug-cc-pVTZ` + `CPS(6/7)` + SMD** to pin down subtle hydrogen-bond energies, exact transition-state barrier heights, and microwave rotational constants too demanding for free classroom CPU runners.
- **What comes back to your team:** Graded Canvas rubric feedback, an automated weekly `TEAM_0X_W<NN>_FEEDBACK.md` Coaching Card (`G0`–`G5`), and your **`CoChem-ORACLE` verified return package** (`<handle>__VERIFIED_RETURN.zip`, `.sha256`, and HMAC receipt—ready to download directly from **Seat-L Linked Weekly Google Drive Folder (`TEAM_0X/W01..W15`)** by any member of your lab team), along with the unblinded Week 12 research-grade reference key and the Tennessee Tech University CP-FTMW spectroscopy collaborator's experimental rotational comparison for your M3/M4 report and poster.

---

## Stage 0 — Day-1 Setup (15–20 Minutes)

### Step 1: Fork `CoChem-BASE` as a Public Repository (Every Teammate)

1. Sign in to your personal [GitHub](https://github.com/) account.
2. Open [`ProfJJK-CoChem/CoChem-BASE`](https://github.com/ProfJJK-CoChem/CoChem-BASE).
3. Click **Fork** near the top right.
4. For **Owner** use your personal username. **Repository name** should stay as **`CoChem-BASE`**. Visibility should be **Public**. Click **Create fork**.
   - *NOTE: GitHub shows a "Public template" badge next to your fork name and possibly a commit-ahead banner (relative to upstream), both of which are absolutely normal for a valid, public fork of CoChem-BASE.*
5. **MANDATORY BEFORE WEEK 1 SMOKE TEST (Every Seat `L, A, B, C`):** On your personal fork, open the **Actions** tab → click **`"I understand my workflows, go ahead and enable them"`** (GitHub disables forked workflows until you click this button once).
6. **Bind Your Fork via the CU Chemistry Course & Feedback Portal:** Open the [CU Chemistry Course & Feedback Portal](https://script.google.com/a/macros/cumberland.edu/s/AKfycbxueV0iKb5PWU3sLlHa7lhBvlJSHMKgREvbdWx1JpUfrICXqXYdDjsJerCr0mm57jNI-A/exec) (`CompChem / CURE Research` → Tab 1), copy your zero-PII `cochem://bind/v1/...` URI, and bind it inside your Codespace with `python scripts/cochem_portal_link.py bind "cochem://bind/v1/..."` (verify via `python scripts/cochem_portal_link.py verify`; zero GitHub Secrets).

### Step 2: Run Your Day-1 Smoke Test on GitHub Actions

1. On your **own personal public fork** (after clicking `"I understand my workflows, go ahead and enable them"` in the Actions tab), click **Actions** → select **`Student conformers (Multi-Seed CREST 3.0.2, Stage-B Dedup, CPU PySCF)`** (`student_conformers.yml`) in the left sidebar.
2. Click **Run workflow** → verify these exact inputs (on `1280×800` laptops, **scroll inside the narrow popover** to check all fields and reach the green **Run workflow** button):
   - **`xyz`**: `ethanol.xyz` (default)
   - **`crest_seeds`**: `'4'` (multi-seed randomized CPU CREST; zero CPU PyTorch/MLFF on GitHub Actions)
   - **`method`**: `r2SCAN-D4` (default)
   - **`basis`**: `def2-SVP` (fast Day-1 smoke basis)
   - **`solvation`**: `gas` *(leave `solvent_name` / `pcm_variant` untouched—they are ignored when `solvation=gas`)*
   - **`frequencies`**: **`true`** (checked by default; computes exact-monoisotopic-mass harmonic ZPE, IR intensities, and $\Delta G_{298}$ Boltzmann weights at `grids.level=4`)
   - **`course_id`**: `CHEM312`, **`target_continuation`**: `workstation`
3. Click the green **Run workflow** button (**`~12–15 min`** measured wall time on GitHub's 4-core runner with `crest_seeds=4`).
   - *(Tip: Newly dispatched runs may stay on `Queued` for 10–15 seconds—refresh the page to confirm `In progress`. If you open the `Auto-refresh: 30s` menu on the Actions runs list, close it before clicking your run title.)*
   - *(Terminal monitoring rule: If you ever monitor workflows via GitHub CLI, **never run bare `gh run watch`** because its default 3-second polling can exhaust your GitHub API rate limit—always pass `--interval 60`, e.g., `gh run watch <run-id> --interval 60`, or check the browser Actions tab.)*
4. Wait for the green checkmark, open the completed run, and download the `CoChem-student-handoff-v2` artifact ZIP (contains your inner `.zip` and `.zip.sha256` sidecar, `boltzmann_summary.json`, `pyscf.json`, and `pyscf.log`).

*(Note: `student_project_setup.yml` in the Actions sidebar is an optional private-track setup diagnostic for CHEM 490 repositories and is skipped on public forks—use `student_conformers.yml` on `ethanol.xyz` for your CHEM 312L Day-1 smoke test.)*

### Step 3: Open Your Personal GitHub Codespace (for Local Analysis & Dashboard)

1. On your public fork's home page, click the green **Code** button → **Codespaces** tab → **Create codespace on main**.
   - *(Machine & container check: the default **`2-core`** machine type is hidden on the main popover—click `...` → **New with options...** if you want to confirm **`2-core`** and the **`CoChem-BASE dashboard`** dev container label so you stay within your free quota.)*
2. Wait **~10–15 minutes on a fresh Codespace (or ~30 seconds when Prebuilds are enabled; `< 5 seconds` on warm resume via `devcontainer-setup-sentinel.json`)** while `PySCF`, `xTB`, `CREST 3.0.2`, `TOPOS`, `TORQ`, `cochem-kinetic`, `cochem-scribe`, and `spcat`/`spfit` finish preparing (`< 14 GB` slimmed storage).
   - **Normal cold-build behavior:** Seeing **`0` forwarded ports**, `Opening Remote...`, a raw markdown toast (`[Building codespace...](command:...)`), or a bottom-right `Sign In` button during the **first 5–10 minutes** of a fresh build is completely normal—do **not** delete or recreate your Codespace while it builds.
3. **CRITICAL — VS Code Restricted Mode Prompt:** When VS Code Web finishes connecting and displays the Restricted Mode trust banner, **CLICK `Trust Folder & Continue` IMMEDIATELY!** Until you click **`Trust Folder & Continue`**, VS Code blocks both the integrated terminal and Port **`8866`** forwarding (`0 Ports Forwarded`).
4. Once Port **`8866`** (`CoChem Voilà dashboard`) opens (close any duplicate `Start_Here` tab if two auto-open), you will see four tabs: `1 · Setup`, `2 · Add your molecule`, `3 · Run assigned calculation`, and `4 · Read and save results`.
   - Under `1 · Setup`, answer **Yes — this is for a course**, click **`Obtain CoChem-CURE course profiles`**, and **wait `~30–40 seconds`** while the course profiles load (do not click repeatedly while it fetches). Once the course dropdown appears, select **`CHEM312`**.
5. Starter folders and templates are already committed in your fork on Day 1:
   - `AI_Usage_Log.md` — Update before every milestone and Friday sign-off.
   - `targets/TEAM_01..06_TargetCard.json` — **Authoritative** team guardrail file validated by `lead_preflight_signoff.py` (check **`bench_safety_and_gcms_locks`** here before M1/M2 wet-lab sessions!). `targets/team_card.yaml` is only an optional scratch notes file.
   - `data/` — Place your wet-lab Nicolet iS50 ATR-FTIR `.csv` files here.
   - `results/seat_L/`, `results/seat_A/`, `results/seat_B/`, `results/seat_C/` — Save your seat's local Codespace script outputs (`.csv`, `.json`, `.md`, `.xyz`, `FactLedger.*`) here.
6. Your Codespace terminal automatically puts `/home/vscode/CoChem_Artifacts/bin` and `/home/vscode/CoChem_Artifacts/ui-env/bin` first on `PATH`, so `python`, `python3`, `xtb`, `crest`, `spcat`, and `cochem-cli` are ready immediately with zero manual `venv` activation. Whenever invoking `crest` directly in your Codespace terminal, always pass `--legacy --xnam "$(which xtb)" --nocross`.
7. **Always commit, push, and stop your Codespace when finished (Auto-Delete Warning!):**
   - Run `git status`, commit, and `git push` your `results/seat_<X>/` and `data/` files **before** stopping.
   - Open [github.com/codespaces](https://github.com/codespaces), click **`...`** next to your Codespace, and choose **Stop codespace** (stopping displays a dismissible top banner rather than a persistent badge, and does **not** cancel running GitHub Actions jobs).
   - **Warning:** **`Auto-delete codespace`** is checked by default in the `...` menu—inactive Codespaces are automatically deleted after the retention window unless you uncheck it (and even if unchecked, never leave uncommitted lab data only inside a Codespace).

---

## Building Valid 3D `.xyz` Files (`scripts/build_student_xyz.py`) & Uploading to Your Fork

All GitHub Actions course workflows read your starting structures from **`examples/student_inputs/`** in your public fork. Before launching any heavy workflow, check your team's authoritative **`targets/TEAM_0X_TargetCard.json`** (formula, element counts, charge $Q$, multiplicity $2S+1$, and **`bench_safety_and_gcms_locks`** for wet-lab lacrymator/safety and GC-MS isomer/solvent rules).

### Zero-Install 3D Geometry Builder (Run in Codespace Terminal)

To avoid running the runner for minutes on data, run scripts/build_student_xyz.py from Codespace to generate non-conflicting 3D xyz files for the Week-10 data which ensures correct NAS atom ordering BEFORE you run the data:

```bash
# 1. Build a 3D monomer .xyz from your TargetCard canonical_smiles (RDKit ETKDGv3 + MMFF94s):
python scripts/build_student_xyz.py \
  --mode monomer \
  --smiles "C#CCOC=O" \
  --out examples/student_inputs/team01_propargyl_formate.xyz

# 2. Build a clash-free 1:1 van der Waals dimer (monomer A atoms ordered first; prints exact monomer_a_atoms):
python scripts/build_student_xyz.py \
  --mode dimer \
  --monomer-a examples/student_inputs/team01_propargyl_formate.xyz \
  --partner H2O \
  --out examples/student_inputs/team01_propargyl_formate_h2o_dimer.xyz
# (Repeat with --partner CO2 for your CO2 complex!)

# 3. Preflight a Week-10 NAS folder (checks R.xyz, Int_tet.xyz, P.xyz identical atom count, element order, and clashes):
python scripts/build_student_xyz.py \
  --mode check-nas \
  --input-dir examples/student_inputs/chem312_team1_nas_rxn
```

### Option A — GitHub Web UI Upload (Zero Terminal)

1. Open your public fork (`https://github.com/<your-username>/CoChem-BASE`) in your browser.
2. Click the **`examples`** folder, then click **`student_inputs`**. *(On `1280×800` laptops, collapse the left file-tree sidebar first so header buttons are not squeezed.)*
3. Click **Add file** → **Upload files** near the top right.
4. Drag and drop your `.xyz` file (for example, `ec_h2o_dimer.xyz` or `team01_propargyl_formate.xyz`) into the upload box.
   - For a Week 10 NAS reaction folder (e.g., `chem312_team1_nas_rxn/` containing `R.xyz`, `Int_tet.xyz`, and `P.xyz`, plus optional `TS1.xyz` / `TS2.xyz`), drag the entire folder into the upload box so it appears at `examples/student_inputs/chem312_team1_nas_rxn/`.
5. Scroll down, enter a short commit message, leave **Commit directly to the `main` branch** selected, and click **Commit changes**. *(GitHub redirects back to the repository root after committing—re-open `examples/student_inputs/` to visually confirm the exact filename before dispatching Actions.)*

### Option B — Codespace Terminal Upload

```bash
# Single monomer or dimer .xyz file:
git add examples/student_inputs/my_molecule.xyz
git commit -m "Add starting geometry"
git push

# Week 10 NAS reaction folder (R.xyz + Int_tet.xyz + P.xyz + optional TS1.xyz/TS2.xyz):
git add examples/student_inputs/my_rxn/
git commit -m "Add NAS reaction inputs"
git push
```

---

## Exact Canonical Course Workflows (GitHub Actions Tab)

All course workflows are strictly manual **`workflow_dispatch`** (zero automatic `push` triggers, zero scheduled crons) running on 4-thread CPU runners (`OMP_NUM_THREADS=4`) with **zero CPU PyTorch/MLFF** on student Actions conformer runners (multi-seed randomized CREST runs natively on CPU; professor GPU and department workstation benchmarks run via **Seat-L Linked Weekly Google Drive Folder (`TEAM_0X/W01..W15`) -> CoChem Pipeline 6.0.0**). Every workflow echoes your exact inputs into the Actions Job Summary. Open your fork's **Actions** tab, pick the exact workflow filename below, click **Run workflow**, scroll through the popover to check every field, and fill in these exact inputs:

| # | Milestone / Timing | Exact Workflow Filename | Exact `workflow_dispatch` Inputs to Fill In | Typical Wall Time (Measured Anchors) |
| --- | --- | --- | --- | --- |
| 1 | Day-1 Optional Diagnostic | `student_project_setup.yml` | Private-track / instructor setup check (`request_id`); **skipped on public forks**. CHEM 312L Day-1 smoke test uses `student_conformers.yml` with `xyz: ethanol.xyz`. | N/A on public fork |
| 2 | **M1** (Weeks 1–4) | `student_conformers.yml` | `xyz`: exact filename in `examples/student_inputs/`, `charge`: `'0'` (or `'-1'`), `multiplicity`: `'1'`, **`crest_seeds`: `'4'`** (options `1..6`; multi-seed randomized CPU CREST with reflection-safe Hungarian heavy-atom dedup & chiral `g=2` preservation; zero CPU PyTorch/MLFF), **`method`: `r2SCAN-D4`** (student default, `grids.level=4`; optional `B3LYP-D3BJ`, `wB97M-V`, `wB97X-V`), `basis`: `def2-SVP` (smoke) or **`def2-TZVP`** (production), `solvation`: `gas` *(ignore `solvent_name`/`pcm_variant` when `gas`)*, **`frequencies`: `true` (default)** (computes **exact monoisotopic masses**, IR intensities `ir_intensities_km_mol`, excludes imaginary-mode saddles, and computes **ZPE / $\Delta G$ Boltzmann weighting** at `298.15 K` / `2.0 K` plus $A_e, B_e, C_e$ & dipole), `energy_window_kcal`: `'4.0'`, `max_refine`: `'5'`, `course_id`: `CHEM312`, `target_continuation`: `workstation`. | **`~12–15 min`** (`ethanol.xyz`, `def2-SVP`, `crest_seeds=4`); **`~90–150 min`** for flexible 12-atom carbonyls at `def2-TZVP` with frequencies |
| 3 | **M3** (Weeks 10–11 Dimer NCI & BSSE — **C13**) | `04_crest_nci_dimer_bsse.yml` | `xyz`: dimer filename in `examples/student_inputs/` (example: **`ec_h2o_dimer.xyz`**), **`monomer_a_atoms`**: exact leading atom count for monomer A (printed by `build_student_xyz.py`), `charge`: `'0'`, `multiplicity`: `'1'`, `monomer_a_charge`: `'0'`, `monomer_b_charge`: `'0'`, `monomer_a_multiplicity` / `monomer_b_multiplicity`: `'1'`, **`opt_method`**: `r2SCAN-D4` (`grids.level=4`), **`opt_basis`**: **`def2-TZVP`** (fast analytical Hessian), **`method`**: **`wB97M-V`** (default; optional `wB97X-V`, never `wB97X-D3`), **`bsse_basis`**: **`def2-TZVPD`** (diffuse gas-only **5-leg counterpoise BSSE + monomer deformation energy $E_{\text{def}}$**, $D_e = E_{\text{int}}^{\text{CP}} + E_{\text{def,A}} + E_{\text{def,B}}$), **`partner_id`**: `auto` (supports **`H2O`, `CO2`, `D2O`, `EC_EMC_heterodimer`, and `EC_homodimer`**, recorded in `handoff_manifest.json`), **`masses_json`**: mandatory path to per-atom isotope masses JSON when `partner_id=D2O` or running a deuterated monomer such as `d4-EC`, **`max_refine_conformers`**: `'3'` (runs a **parallel `K=3` conformer matrix** with live stdout heartbeats and `if: always()` partial diagnostic uploads), `course_id`: `CHEM312`. | **`~85 min` wall** (parallel `K=3` matrix on 15-atom heterodimers at decoupled `def2-TZVP` opt + `wB97M-V/def2-TZVPD` 5-leg CP BSSE) |
| 4 | **M3** (Weeks 7–9 Anharmonic IR & $\Delta B_{\text{vib}}$ — **C12**) | `05_gvpt2_6shard_anharmonic.yml` *(runs **12 parallel shards**)* | `xyz`: already-optimized monomer filename in `examples/student_inputs/` (keeps `plan_eq_hessian` well inside its **`90-min` cap**!), `charge`: `'0'`, `multiplicity`: `'1'`, **`method`: `r2SCAN-D4`** (student default; optional `B3LYP-D3BJ`), **`basis`: `def2-TZVP`** default (or `def2-SVP` for quick tests; **NEVER `STO-3G`**), `solvation`: `gas`, **`pre_optimize`: `true`**, **`step_size`: `'0.04'`** (dropdown **`0.025`, `0.03`, `0.04`, `0.05`**; `dq=0.04` dimensionless normal-coordinate step, **`grids.level=5`**), **`masses_json`**: mandatory path to per-atom AME2020 isotope JSON (e.g., `examples/student_inputs/chem312_team6_d4_ethylene_carbonate_isotopes.json`) for deuterated runs, `course_id`: `CHEM312`. Runs **12 parallel shards (`0..11`, `max-parallel: 12`)** and aggregates **variational Fermi-polyad GVPT2 + deperturbed DVPT2** anharmonic frequencies, Mills/Barone $\Delta B_{\text{vib}}$, $A_0/B_0/C_0$, all 5 Watson A-reduction quartics (`DJ, DJK, DK, dJ, dK`), and **`lam_modes_below_120cm1` / `B_0_excluding_lam_mhz` LAM `< 120 cm^-1` diagnostics**. | **`~105 min` wall** at full `def2-TZVP` across **12 parallel shards** (`~1,142` total runner-min for 12-atom targets—why a **Public fork** is mandatory!) |
| 5 | **Week 10 NAS** (M3 draft → **M4** synthesis — **C14**) | `06_aimnet2_neb_pyscf_rxn_profile.yml` | `input_dir`: **bare folder name** under `examples/student_inputs/` (e.g., `chem312_team1_nas_rxn` containing **`R.xyz`, `Int_tet.xyz`, `P.xyz`** plus optional **`TS1.xyz`/`TS2.xyz`** initial saddle guesses), `input_name`: `auto`, **`charge`**: **`'0'`** default (explicitly set `'-1'` ONLY for anionic NAS teams!), **`multiplicity`**: `'1'`, `solvent_name`: `acetonitrile` (or `water`), `temp_k`: `'298.15'`, **`dft_basis`**: `def2-TZVPP` (`--auto-diffuse-anions` automatically upgrades `Q < 0` anions to **`def2-TZVPPD`**; `DF-wB97M-V` + VV10 + PCM via `cochem-kinetic`, applying the **`1 atm -> 1 M` standard-state concentration correction** $\Delta G^\circ_{1\text{ atm}\to 1\text{ M}} = +RT\ln(24.46) \approx +1.89\text{ kcal/mol}$ per $\Delta n$ at $298.15\text{ K}$), **`stage`: `'mlff'` default** (`~4 min` fast check gating **5-job parallel DFT** when you set `stage: 'all'`, supporting up to **`<= 30 atoms`**!), `course_id`: `CHEM312`. | **`~4 min`** (`stage=mlff` pre-check); **`~35 min` wall** (`stage=all`, 5-job parallel `DF-wB97M-V/def2-TZVPP(D)+PCM` across `R, TS1, Int_tet, TS2, P`) |
| 6 | **M3 (`W10/W11`, `B4/B5`)** — **"8–18 GHz Spectral Prediction"** *(before M3 `Thu Mar 25`; optional W12 re-run for M4/beamtime)* | `07_spcat_8_18ghz_prediction.yml` | `xyz`: matching monomer filename in `examples/student_inputs/`, `charge`: `'0'`, `multiplicity`: `'1'`, **`reduction`**: **`A`** (Watson A-reduction default; optional `S`), **Recommended JSON auto-import mode:** pass **`gvpt2_json`** + **`pyscf_json`** paths from W07 GVPT2 to import $A_0/B_0/C_0$, all 5 Watson A-reduction quartics (`DJ, DJK, DK, dJ, dK`), and dipoles automatically without hand-typing 11 floats (or enter `a_mhz`/`b_mhz`/`c_mhz`, `mu_a`/`mu_b`/`mu_c`, and Watson A-reduction **`delta_j_khz`/`delta_k_khz`** manually—an **ethanol default guard** fails closed if `xyz` is not `ethanol.xyz` while ethanol's default `a_mhz` is left unedited!), `t_rot_k`: `'2.0'`, `freq_min_ghz`: `'8.0'`, `freq_max_ghz`: `'18.0'`, `constant_type`: `B0`, `course_id`: `CHEM312`. Wraps `scripts/spcat_runner.py` with exact quantum asymmetric-top $Q_{\text{rot}}(T)$. | **`< 1 min`** |

### Locked Canonical `1a` Tiered G3 Saddle Rule & Week-10 NAS Troubleshooting Box (`06_aimnet2_neb_pyscf_rxn_profile.yml`)

- **Canonical `1a` Tiered G3 Saddle Rule (`N_imag = 1` required for ALL TS tiers):** Before spending DFT compute (and during biweekly `G3` validation), every transition state (`TS1`, `TS2`) MUST have **`N_imag = 1`** (`n_imag == 1`) and satisfy one of two strict tiers:
  1. **Primary Pass:** **`N_imag = 1`** (`n_imag == 1`) **AND** **`|ν_imag| >= 80 cm^-1`** (with converged saddle gradient), **OR**
  2. **Tiered Soft-Mode Pass (`50–80 cm^-1`):** **`N_imag = 1`** (`n_imag == 1`) **AND** `50 <= |ν_imag| < 80 cm^-1` **ONLY WHEN** **`irc_connected_strict == true`** (verified geometrically against adjacent minima) **AND** **active C–N, C–O, or H-transfer bond displacement** is verified along the imaginary mode / IRC endpoints (`active_bond_displacement_verified == true`, ruling out methyl rotors or conformational twists).
  - Any saddle with `N_imag != 1` (`n_imag != 1`), `|ν_imag| < 50 cm^-1`, failed saddle gradient, or disconnected IRC fails closed cleanly (never prints a false-green `Status: CONVERGED` and does not waste DFT CPU).
- **W10 Troubleshooting Box (Recovering from `G3 ACTION-REQUIRED`):**
  1. **Check atom mapping first (10 seconds):** Run `python scripts/build_student_xyz.py --mode check-nas --input-dir examples/student_inputs/<your_rxn>` to confirm `R.xyz`, `Int_tet.xyz`, and `P.xyz` have identical atom counts, identical element ordering, and zero steric clashes.
  2. **Iterate fast with `stage=mlff` (`~4 min`):** Never jump straight to `stage=all` while debugging a broken TS! Keep `stage=mlff` until `mlff_stage.json` reports `dft_gate_passed: true`, `n_imag == 0` on `R`/`Int_tet`/`P`, and valid first-order saddles on `TS1`/`TS2`.
  3. **Supply explicit `TS1.xyz` / `TS2.xyz` guesses:** If CI-NEB drifts into an unphysical dissociation or soft dihedral twist, place chemically reasonable initial `TS1.xyz` and/or `TS2.xyz` geometries (same atom order!) inside your reaction folder and re-run `stage=mlff`.
  4. **Check formal charge $Q$:** Neutral acid-shuttle esterification teams (`TEAM_01..03`) use `charge: '0'`; anionic NAS teams use `charge: '-1'` (`--auto-diffuse-anions` automatically applies `def2-TZVPPD`). Once `stage=mlff` passes `G3`, switch to `stage=all` for the 5-job parallel DFT run (`~35 min` wall).

*(Note about the GVPT2 LAM "< 120 cm^-1" diagnostic: If in the gvpt2_shard_manifest.json file, lam_modes_below_120cm1 is populated by low frequency large amplitude modes, the B_0_mhz vs B_0_excluding_lam_mhz from your M3/M4 discussion should be consulted to evaluate the size of the floppy methyl/ring torsion effect on DeltaBvib).*

---

## Codespace Terminal CLI Cheat-Sheet (All Analysis Scripts)

Save your outputs in the `results/seat_<X>/` folder. This is where outputs from cross-fork PRs should be merged cleanly. Run the following commands directly in your GitHub Codespace terminal: python already points to `/home/vscode/CoChem_Artifacts/ui-env/bin/python`.

### 1. M2 — Kramers–Kronig ATR-FTIR Correction (`scripts/kk_atr_correct.py`)

Use this to correct optical red-shifts that arise in single-bounce diamond ATR-FTIR spectra [0.5 cm^-1 resolution, n_1 = 2.417, 45.0 deg]. You must pass **`--input-mode auto`** so the script can auto-detect absorbance vs. reflectance from your CSV header/range. You also need to substitute **your assigned ester's refractive index `--n-inf`**. Use the following typical ester/carbonate lookup values: formic acid `1.3714`, methyl/ethyl/allyl/propargyl formates `1.39`–`1.42`, ethylene carbonate `1.416`, or the default `1.40`.

```bash
python scripts/kk_atr_correct.py \
  --input data/team01_propargyl_formate_atr.csv \
  --input-mode auto \
  --n-inf 1.410 \
  --angle-deg 45.0 \
  --n-crystal 2.417 \
  --output-csv results/seat_A/target_kk.csv \
  --output-json results/seat_A/target_kk.json
```

(Synonymous short-forms for the reverse-compatible options `--csv`, `--angle`, `--crystal diamond` (short for `diamond`/`znse`/`ge`), and `--out` are also supported, and result in the same exact pure-LF output.)

### 2. M3 — 2×2 Martin Fermi Resonance Deperturbation (`scripts/fermi_deperturb.py`)

Recovers unperturbed $\nu_1^0$, dark overtone $2\nu_2^0$, coupling $|W|$, and mixing angle $\theta$ from an observed Fermi doublet. Pass either `--intensity-ratio R` or **`--i-minus-plus <I_MINUS> <I_PLUS>`**, and add **`--isotopologue-nu <CM1>`** when comparing against a collapsed deuterated isotopologue (`DCOOR` / $d_4$-EC):

```bash
python scripts/fermi_deperturb.py \
  --nu-plus 1803.0 \
  --nu-minus 1774.0 \
  --i-minus-plus 0.65 1.00 \
  --isotopologue-nu 1792.0 \
  --label Team_CO_dyad \
  --output-json results/seat_B/fermi_dyad.json \
  --output-md results/seat_B/fermi_dyad.md
```

### 3. M3 — 1:1 Complexation Shift & Gas-Only Ghost-Atom CP BSSE Analyzer (`scripts/vdw_titration_diff.py`)

Combines monomer harmonic IR JSON (always hashed into `inputs_sha256`, with frequency-window fallback if IR intensities are absent), gas-only 5-leg ghost-atom `bsse_counterpoise.json` (`def2-TZVP` opt + `wB97M-V/def2-TZVPD` CP BSSE + monomer deformation $E_{\text{def}}$) from `04_crest_nci_dimer_bsse.yml`, and optional dimer harmonic IR JSON or experimental ATR CSVs (unmeasured slots are honestly marked `PENDING`):

```bash
python scripts/vdw_titration_diff.py \
  --complex-label "PropargylFormate...H2O" \
  --monomer-json results/seat_A/pyscf.json \
  --bsse-json results/seat_B/bsse_counterpoise.json \
  --output-csv results/seat_B/vdw_diff.csv \
  --output-md results/seat_B/vdw_diff.md \
  --output-json results/seat_B/vdw_diff.json
```

*(Note: `--dimer-json results/dimer_ir.json` is optional if you also run a separate dimer frequency calculation. Add `--exp-monomer-csv data/monomer_atr.csv --exp-complex-csv data/complex_atr.csv --kk-correct` once experimental titration spectra are collected.)*

### 4. M3 — 12-Shard Variational Fermi-Polyad GVPT2 + DVPT2 Runner (`scripts/gvpt2_shard_runner.py`, C12)

Used automatically by `05_gvpt2_6shard_anharmonic.yml` (which runs 12 parallel shards `0..11` at `r2SCAN-D4`/`def2-TZVP`, `step_size=0.04` in `[0.025, 0.05]`, `grids.level=5`, never `STO-3G`), or inside your Codespace terminal to inspect/aggregate downloaded shard JSONs:

```bash
# Plan K=12 displaced-geometry shards (dq=0.04 dimensionless normal-coordinate step, valid window 0.025..0.05):
python scripts/gvpt2_shard_runner.py plan \
  --xyz examples/student_inputs/ethanol.xyz \
  --output-dir results/seat_C/gvpt2_plan \
  --n-shards 12 \
  --step-size 0.04

# Run a single shard (shard_id in 0..11; r2SCAN-D4 with grids.level=5, never STO-3G):
python scripts/gvpt2_shard_runner.py run-shard \
  --plan results/seat_C/gvpt2_plan/gvpt2_plan.json \
  --shard-id 0 \
  --output-dir results/seat_C/gvpt2_shards \
  --method r2SCAN-D4 \
  --basis def2-TZVP

# Aggregate all 12 shards into gvpt2_shard_manifest.json (includes LAM < 120 cm^-1 diagnostic; fail-closed if any shard is missing):
python scripts/gvpt2_shard_runner.py aggregate \
  --plan results/seat_C/gvpt2_plan/gvpt2_plan.json \
  --shards-dir results/seat_C/gvpt2_shards \
  --output-dir results/seat_C/gvpt2_out
```

### 5. M4 — Kraitchman Single-Substitution $|r_s|$ Coordinates (`scripts/kraitchman_rs.py`) & Local `spcat_runner.py`

Computes 3D (**`--mode nonplanar`**, primary default for non-planar skew/chiral carbonyls—only use `--mode planar` for strictly planar $C_s$ skeletons, since `--mode planar` forces $c = 0.0$) rigid-rotor substitution coordinates $|a|, |b|, |c|$ from parent vs. **singly-substituted** isotopologue rotational constants ($A, B, C$ in MHz) using exact monoisotopic masses.
- **Single-Substitution Physics Guard (`d4-EC` Note):** **`d4-EC`** (4-atom deuterium substitution, $\Delta m \approx 4.025\text{ u}$) is a **Fermi-collapse and $r_0 / r_m$ mass-shift benchmark**—it is **NOT** a single-atom substitution! **Kraitchman $|r_s|$ requires singly substituted `DCOOR` (Teams 01–03) or natural-abundance $^{13}\text{C}$ / $^{18}\text{O}$ isotopologues** (and `scripts/kraitchman_rs.py` fails closed on multi-atom substitution).
- Costain imaginary coordinates ($r_s^2 < 0$) are duly identified (`abs_rs_angstrom: null`, `imaginary: true`). *(Note: 12 parallel shards will output the parent $B_0$ only, from `05_gvpt2_6shard_anharmonic.yml`; supply the isotopologue $B_0'$ either from a separate calculation, or from experimental microwave constants.) Alternatively, you can run `scripts/spcat_runner.py` in your own Codespace terminal (with auto-import of `--gvpt2-json`, `--pyscf-json`, and pass all 5 Watson A-reduction quartics `DJ, DJK, DK, dJ, dK` via `--reduction A`) for **8–18 GHz Spectral Prediction** locally (**W10/W11 (`B4/B5`) initial run** ahead of M3 `Thu Mar 25`, optional re-run in W12):

```bash
# Primary example — 3D nonplanar substitution coordinates from JSON files:
python scripts/kraitchman_rs.py \
  --parent results/seat_C/parent_rot.json \
  --iso results/seat_C/iso_rot.json \
  --parent-mass-amu 86.036779 \
  --delta-mass-amu 1.006277 \
  --mode nonplanar \
  --label Team_D1_substitution \
  --course-id CHEM312 \
  --output-json results/seat_C/kraitchman_rs.json \
  --output-md results/seat_C/kraitchman_rs.md

# Or directly from CLI rotational constants (A B C in MHz; use --mode nonplanar unless strictly planar):
python scripts/kraitchman_rs.py \
  --parent-abc 10124.50 2845.12 2310.44 \
  --iso-abc 9890.15 2798.33 2274.18 \
  --parent-mass-amu 86.036779 \
  --delta-mass-amu 1.006277 \
  --mode nonplanar \
  --output-json results/seat_C/kraitchman_rs.json \
  --output-md results/seat_C/kraitchman_rs.md
```

### 6. M4 — Cryptographic L1–L3 Provenance Ledger (`scripts/fact_ledger.py`) & Handoff Verification (`student/handoff.py`)

Generates a tamper-proof `FactLedger.json` + `FactLedger.md` (indexed by clean relative POSIX file path) hash of every direct (`L1`) and derived (`L2`) "artifact" then runs fail-closed "all tests" before uploading to Canvas:

```bash
# Build FactLedger.json and FactLedger.md:
python scripts/fact_ledger.py \
  --artifacts results/seat_A/target_kk.json results/seat_B/fermi_dyad.json results/seat_C/kraitchman_rs.json \
  --output-json results/FactLedger.json \
  --output-md results/FactLedger.md

# Verify fail-closed (must print "verified": true):
python scripts/fact_ledger.py --verify results/FactLedger.json

# Verify your downloaded GitHub Actions cochem.student-handoff/2 ZIP + .sha256 sidecar:
python student/handoff.py path/to/CoChem-bundle.zip \
  --sidecar path/to/CoChem-bundle.zip.sha256 \
  --stage ./received
# Verified files unpack into ./received/<64-hex>/ (named by the bundle's full 64-character SHA-256 digest)!
```

---

## Pre-Submission Checklist (Every Milestone `M1`–`M4`)

1. All four teammates' personal forks (`https://github.com/<handle>/CoChem-BASE`) are **Public** and clickable, and Seats `A`, `B`, `C` have merged their `results/seat_<X>/` cross-fork PRs into Seat L's fork.
2. GitHub Actions Run URL and Commit SHA are pasted into your Milestone PDF.
3. `python scripts/fact_ledger.py --verify results/FactLedger.json` prints `"verified": true`.
4. `python student/handoff.py bundle.zip --sidecar bundle.zip.sha256 --stage ./received` exits `0` (verified files appear inside `./received/<64-hex>/`).
5. `AI_Usage_Log.md` is updated (not the untouched starter template), committed, passed via `--ai-usage-log`, and included in your Milestone PDF.
6. Milestone PDF is uploaded to your **Canvas** assignment, and Seat L uploads your verified zero-PII `.zip` calculation bundle (`<= 16 MiB`) + `.sha256` to **Seat-L Linked Weekly Google Drive Folder (`TEAM_0X/W01..W15`)** (where any teammate can download the `CoChem-ORACLE` verified return package).
7. Your GitHub Codespace changes are committed/pushed and your Codespace is **stopped** at [github.com/codespaces](https://github.com/codespaces) (mind the `Auto-delete codespace` checkbox!).

---

## Seat-L Project Lead, Weekly 8-Pillar Role Rotation & Biweekly Google Drive Checkpoints (`W01`–`W15`)

1. **Group Project Lead (`Seat L` — Fixed All Semester):** Selected in Week 1 by merit application (`10%` Leadership/Cross-Pillar Integration rubric component; first-student co-author priority on Track-A Formates Paper A FTMW + anchor co-author seat on Track-B Battery Carbonates Paper B2). `Seat L` tutors rotating teammates, merges cross-fork PRs from Seats `A`/`B`/`C` strictly using **`Create a merge commit`** (never Squash or Rebase), verifies cross-pillar bridges ($\Delta\nu_{\text{C=O}} \leftrightarrow k_\sigma$ and `rxn_export_v1` `TS1`/`TS2` modes), and holds the **sole check-off and Google Drive `staging/` -> `checked/` promotion seat** (`scripts/lead_preflight_signoff.py --team-forks`). *(Backup Lead escalates to the instructor by Saturday 12:00 PM CT if `Seat L` is unresponsive, with zero penalty to compliant peers.)*
   - **Standardized Deadlines:** **Seat PRs & staging due Friday 5:00 PM CT -> automated reminder Friday 8:00 PM CT -> biweekly Seat-L sign-off & `staging/` -> `checked/` promotion Saturday 11:59 PM CT -> Sunday 6:00 AM CT sweep; lab wipe-down 4:45 PM, CO quiz 4:30–4:55 PM CT.**
2. **Weekly All-Hands 8-Pillar Rotation (Weeks 2–13):** Every student rotates across all 8 pillars (2 paired pillars per 2-week block): **(1)** Synthesis & Isotopologues, **(2)** Purification & `< 50 ppm` $\text{H}_2\text{O}$ Polishing, **(3)** Spectroscopy & Split GC-MS Metrology (CU or TTU contingency), **(4)** Literature & Benchmarks, **(5)** Computational Chemistry, **(6)** Scientific Writing, **(7)** Chemical Safety, Green E-Factor & Sample-Chain QA (`scripts/purity_efactor_card.py`), and **(8)** Data Provenance & Zenodo/Zotero Open-Data Packaging (`scripts/stage_si_archive_candidate.py`).
3. **Two-Tier Target Guardrails (`targets/TEAM_01..06_TargetCard.json`):** Check your assigned `TEAM_0X_TargetCard.json` (including **`bench_safety_and_gcms_locks`**) before wet-lab synthesis and before running workflows so your molecular formula, formal charge $Q$, multiplicity $2S+1$, isotopic site (`+1 Da` `DCOOR` on Teams 1–3; `+4 Da` `d4-EC` Fermi-collapse & $r_0/r_m$ benchmark on Team 6; `--card-variant d2o_control` on Teams 4–5), solvent lock, and Week-10 NAS reacting atom-pair indices match 100%.
4. **Coaching Weeks vs. Compute-Trigger Weeks:** Every biweekly promotion into `checked/` returns an automated zero-PII `TEAM_0X_W<NN>_FEEDBACK.md` Coaching Card (`G0`–`G5` pre-flight check) after the **Sunday 6:00 AM CT sweep**. Passing bundles on **`W03` (`M1`)**, **`W07` (`M2`/`GVPT2`)**, **`W09` (`M3` Pre-Launch: Workflow 06 Track-B NAS)**, **`W10` & `W11` (`M3` Dimer `H2O`/`CO2` + `rxn_export_v1` + initial `07` 8–18 GHz Spectral Prediction before M3 `Thu Mar 25`)**, and **`W13` & `W14` (`M4` optional SPCAT re-run + Zenodo SI Candidate)** automatically trigger CoChem Pipeline 6.0.0 professor GPU and department workstation benchmark calculations and gradebook scoring.
5. **ICMJE Co-Authorship & 7-Day Dual-Channel Revision SLA + Zenodo/Zotero Archival:** Optional post-semester journal co-authorship requires all 4 ICMJE criteria plus the Week-14 offline opt-in contract (personal non-`.edu` email + SMS cell phone + ORCID iD, **7-calendar-day** response SLA with a **10-day** Finals/Dec-holiday buffer; unresponsiveness converts credit to a named CRediT Acknowledgement prior to submission). Final audited datasets are compressed and archived to **Zenodo** (permanent `10.5281/zenodo.*` DOI) and synced into the **CoChem Zotero Group Library**.

```bash
# Pillar 7: Build Purity Card 1 (unlabeled parent) with --target-card validation:
python scripts/purity_efactor_card.py \
  --team-id TEAM_02 \
  --target-card targets/TEAM_02_TargetCard.json \
  --card-kind purity_card_1 \
  --product-mass-g 0.385 \
  --total-input-mass-g 1.420 \
  --gcms-purity-pct 98.7 \
  --gcms-site CU_or_TTU_Split_GCMS \
  --solvent-lock HPLC_MeOH \
  --water-ppm 38.0 \
  --parent-mz 110.0 \
  --output-json results/seat_B/PurityCard1_GCMS_ATR.json

# Pillar 7 (Teams 01-03 & 06): Build Purity Card 2 (isotopologue assay — --isotopologue-mz & --expected-delta-da MANDATORY, fails closed if omitted!):
python scripts/purity_efactor_card.py \
  --team-id TEAM_02 \
  --target-card targets/TEAM_02_TargetCard.json \
  --card-kind purity_card_2 \
  --product-mass-g 0.340 \
  --total-input-mass-g 1.380 \
  --gcms-purity-pct 98.4 \
  --gcms-site CU_or_TTU_Split_GCMS \
  --solvent-lock HPLC_MeOH \
  --water-ppm 35.0 \
  --parent-mz 110.0 \
  --isotopologue-mz 111.0 \
  --expected-delta-da 1 \
  --output-json results/seat_B/PurityCard2_Isotopologue_Assay.json

# Pillar 7 (Teams 04 & 05, deuterium_count=0): Build Purity Card 2 with --card-variant d2o_control:
python scripts/purity_efactor_card.py \
  --team-id TEAM_04 \
  --target-card targets/TEAM_04_TargetCard.json \
  --card-kind purity_card_2 \
  --card-variant d2o_control \
  --product-mass-g 0.410 \
  --total-input-mass-g 1.250 \
  --gcms-purity-pct 99.1 \
  --gcms-site CU_or_TTU_Split_GCMS \
  --solvent-lock HPLC_MeOH \
  --water-ppm 32.0 \
  --parent-mz 88.0 \
  --output-json results/seat_B/PurityCard2_D2O_Control.json

# Pillar 8 (Week 14): Stage Zenodo/Zotero SI Release Candidate
python scripts/stage_si_archive_candidate.py \
  --team-id TEAM_02 \
  --results-dir results \
  --fact-ledger results/FactLedger.json \
  --output-dir results/si_release_candidate_v1

# Seat L (Biweekly Saturday 11:59 PM CT staging -> checked/ promotion for Sunday 6:00 AM CT sweep; ALWAYS pass --team-forks!):
python scripts/lead_preflight_signoff.py \
  --team-id TEAM_02 \
  --week-id W11 \
  --target-card targets/TEAM_02_TargetCard.json \
  --bundle-zip results/seat_L/CoChem-bundle.zip \
  --partner-id H2O \
  --ai-usage-log AI_Usage_Log.md \
  --team-forks "L=leadhandle/CoChem-BASE,A=handleA/CoChem-BASE,B=handleB/CoChem-BASE,C=handleC/CoChem-BASE" \
  --pillar-commit PILLAR-5-COMPUTATIONAL=handleA/CoChem-BASE@0b2947a62f4dead2c2ccb1a3d90054d364291e37 \
  --pillar-commit PILLAR-8-PROVENANCE-ARCHIVAL=handleB/CoChem-BASE@356a34a20963e1df19bc3a37de699d71882afd27 \
  --output-dir results/weekly_drive_ready
```
