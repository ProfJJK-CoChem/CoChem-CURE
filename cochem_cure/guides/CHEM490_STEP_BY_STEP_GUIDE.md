# CHEM 490 Directed Research — Step-by-Step Student Guide (Cumberland University)

Welcome to **CHEM 490 Directed Research in Computational Chemistry** at **Cumberland University** (Dr. Joshua J. Klaassen), partnering with **Tennessee Tech University** (external CP-FTMW / GruLab SURF microwave spectroscopy collaborator).

This is your **single end-to-end guide** for Weeks 1–16 of CHEM 490. Every repository step, browser button label, workflow name, and Codespace terminal command below matches the live `CoChem-BASE` repository, `CoChem-CURE` (`cochem.course-provider/1`) course registry, and your GitHub Codespace environment verbatim.

> **Course Boundaries (Read First):**
> - **Private Template Repository:** Click **Use this template → Create a new repository** on [`ProfJJK-CoChem/CoChem-BASE`](https://github.com/ProfJJK-CoChem/CoChem-BASE), set visibility to **Private**, and name your project **`CoChem-[target]`** (for example, `CoChem-h2o-hf`).
> - **Browser-Only GitHub Codespaces & GitHub Actions (Zero Local Installs Required):** Everything you run as a student executes in your browser via **GitHub Codespaces** (`~10–15 minutes` on a fresh Codespace, `~30 seconds` when Prebuilds are enabled, `< 5 seconds` warm resume via `devcontainer-setup-sentinel.json`; slimmed `< 14 GB` storage footprint) and **GitHub Actions**. No local Linux virtual machine, local Python installation, root/admin permissions, or Google Drive Desktop client is required.
> - **Student Default DFT (`r2SCAN-D4`) vs. FTMW Professor Escalation (`revDSD-PBEP86-D4/2021` & Canonical `CCSD`/`CCSD(T)`):** In your Codespace and GitHub Actions workflows, use **`r2SCAN-D4`** as the student default DFT method (`grids.level=4` for optimization/frequencies, `grids.level=5` for tight anharmonic differentiation; exact monoisotopic masses). High-precision FTMW microwave escalation remains at **`revDSD-PBEP86-D4/2021`** (+ VPT2 where valid for semi-rigid modes) and **canonical `CCSD` / `CCSD(T)`** (`DLPNO-CCSD(T)` is banned under Pipeline 5.0.0 `DLPNOExclusionFirewall`) on Dr. Klaassen's department compute (Workstations / Colab GPU / GCP via **CU FERPA Grading Portal -> Tab `5. CompChem Lab`** -> Cloud Pipeline 5.0.0).
> - **Zero Direct Google Colab, Zero Classroom50, Zero Personal ORCA/CFOUR Licenses:** CHEM 490 students **NEVER install ORCA 6.1.1 or CFOUR in Codespaces or GitHub Actions**, do **not** use Google Colab directly, do **not** join Classroom50, and do **not** register on the ORCA Forum. All open-source engines (`PySCF 2.14.0`, `xTB`, `CREST 3.0.2`, `TOPOS`, `BENCH`, `TORQ`, `GEOM`, `SCRIBE`, `spfit`/`spcat`, plus the optional `CoChem-SPYFY` add-on via `bash scripts/install_optional_spyfy.sh`) run in your Codespace.

---

## Plain-English CHEM 490 Student ↔ Professor Research Handoff (CU FERPA Grading Portal -> Tab `5. CompChem Lab`)

- **What you submit to Dr. Klaassen:** Commit your verified structures, scripts, and `FactLedger` outputs to your private `CoChem-[target]` repository, export your verified zero-PII `cochem.student-handoff/2` calculation bundle (`.zip` `<= 16 MiB`, verified via `student/handoff.py` or the Voilà dashboard `4 · Read and save results → Download calculation files (.zip)`), then sign in to the **CU FERPA Grading Portal** (CU SSO, Access Key, or Magic-QR), open **Tab `5. CompChem Lab`**, and upload the `.zip` under your assigned CHEM 490 team. *(Never include student names, emails, or Canvas IDs inside the `.zip`.)*
- **What Cloud Pipeline 5.0.0 + Dr. Klaassen runs on Cumberland's department/cloud compute:** After automated SHA-256 verification, isolated sandbox scanning, and zero-PII Model Council / Live Jev gating, Cloud Pipeline 5.0.0 executes high-level licensed calculations (`ORCA 6.1.1 revDSD-PBEP86-D4/2021` + `NumFreq` minimum verification + semi-rigid VPT2 and canonical `CCSD` / `CCSD(T)` CBS benchmarks — never `DLPNO-CCSD(T)`, enforced by `DLPNOExclusionFirewall`) on professor Colab GPU / GCP / Cumberland department Workstations.
- **What comes back to you:** Download your **`CoChem-ORACLE` verified return package** (`<handle>__VERIFIED_RETURN.zip`, `.sha256`, and HMAC receipt containing converged canonical ORCA `.out`/`.xyz` files and `CoChem-SCRIBE` tables) directly from **CU FERPA Grading Portal -> Tab `5. CompChem Lab`** for local parsing and two-point Helgaker CBS extrapolation with `cochem-bench` inside your Codespace, alongside experimental rotational spectroscopy data from our **Tennessee Tech University** CP-FTMW collaborators for Kraitchman $r_s$, weighted $r_0$, and Pickett `spfit`/`spcat` analysis.

---

## Stage 1 — Private Template Creation & Codespace Launch

### Step 1: Create Your Private `CoChem-[target]` Repository
1. Sign in to [GitHub](https://github.com/).
2. Open [`ProfJJK-CoChem/CoChem-BASE`](https://github.com/ProfJJK-CoChem/CoChem-BASE).
3. Click the green **Use this template** button → **Create a new repository**.
4. Set **Owner** to your personal GitHub username, **Repository name** to **`CoChem-[target]`**, and visibility to **Private**.
5. Click **Create repository**.

### Step 2: Optional Actions Self-Check (`student_project_setup.yml`)
If you open your repository's **Actions** tab and run **`CoChem project setup check`** (`student_project_setup.yml`):
- Leave `request_id` at its default **`self-check`** and click **Run workflow**.
- On a personal open-engine template repository without ORCA/CFOUR secrets, the workflow exits **green (`0`)** confirming your open-source Codespace research stack is ready and noting that optional ORCA/CFOUR jobs route through Dr. Klaassen's Student ↔ Professor Handoff.

### Step 3: Launch Your GitHub Codespace
1. On your private `CoChem-[target]` repository page, click **Code** → **Codespaces** → **Create codespace on main**.
2. Wait **`~10–15 minutes` on a fresh Codespace (or `~30 seconds` when Prebuilds are enabled; `< 5 seconds` on warm resume via `devcontainer-setup-sentinel.json`)** while automatic setup provisions `PySCF 2.14.0`, `xTB`, `CREST 3.0.2`, `spfit`, `spcat`, `TOPOS`, `BENCH`, `TORQ`, `GEOM`, `SCRIBE`, and the 11-phase Stage 0 verification.
3. Port **8866 (`CoChem Voilà dashboard`)** displays an auto-refreshing setup progress page and switches automatically to the live CoChem dashboard as soon as setup finishes. (If needed, open VS Code's **Ports** panel and click the globe icon next to **8866**.)
4. **Always stop your Codespace when finished:** open [github.com/codespaces](https://github.com/codespaces), click **`...`** next to your Codespace, and choose **Stop codespace**.

---

## Stage 2 — Live Voilà Browser Dashboard Walkthrough (`port 8866`)

Use the four numbered buttons across the top of the dashboard:

1. **`1 · Setup`**
   - Confirm **Where will calculations run?** is set to **Local computer (Linux)** (your Codespace, where `PySCF`, `xTB`, `CREST`, `TOPOS`, and `TORQ` run inside your cloud container).
   - Expand **Installation details and software versions** to verify **TOPOS**, **TORQ**, **XTB**, **CREST**, and **PySCF** in the `CoChem components` table.
   - Ignore optional ORCA/CFOUR notices when running open-source engines in your Codespace — students NEVER install ORCA 6.1.1 in Codespaces/Actions; use the Student ↔ Professor Handoff whenever a milestone requires ORCA or canonical `CCSD(T)`.
2. **`2 · Add your molecule`**
   - Click **Upload scientific inputs** and upload your `.xyz` structure (for example, `h2o_start.xyz`).
   - Inspect the interactive **3D Structure preview** directly on **2 · Add your molecule** (drag to rotate, scroll to zoom).
   - Select your file and frame, click **Use selected starting geometry**, then click **Continue to calculation settings**.
3. **`3 · Run assigned calculation`**
   - Confirm your molecule summary, **Total charge**, and **Spin multiplicity**.
   - **To run an `xTB` geometry optimization:** Select **Engine: `xTB`** (`GFN2-xTB`), choose **Optimize the geometry**, and click **Optimize geometry**.
   - **To run a `PySCF` calculation:** Select **Engine: `PySCF`** using the student Codespace default **`r2SCAN-D4`** (`grids.level=4`; or Method Matrix v4 `B3LYP-D3BJ` / `wB97M-V` / `wB97X-V`, or a quick `RHF/STO-3G` connectivity sanity check on water where `E ≈ -74.96 Ha` — never use `STO-3G` for production spectroscopy), verify `Current settings` shows `program PYSCF`, and run.
4. **`4 · Read and save results`**
   - Review the converged energy, units, and provenance details.
   - Click **Prepare calculation download**, wait for the link, and click **Download calculation files (.zip)** to save your verified bundle locally.

---

## Stage 3 — Week-by-Week CHEM 490 Codespace CLI Reference

Your Codespace terminal automatically puts `/home/vscode/CoChem_Artifacts/bin` and `/home/vscode/CoChem_Artifacts/ui-env/bin` first on `PATH`. In the default Codespace terminal:
- **Direct Python imports (`python`):** `cochem_base`, `pyscf`, `cochem_bench`, `cochem_scribe` (plus `cochem_spyfy` after installing the optional `CoChem-SPYFY` add-on)
- **Direct binaries & module CLIs on `PATH`:** `cochem-cli`, `xtb`, `crest`, `spfit`, `spcat`, `topos` (`cochem-topos`), `cochem-bench`, `cochem-torq`, `cochem-geom`, `cochem-scribe` (plus `cochem-spyfy` after installing the optional `CoChem-SPYFY` add-on)

### Week 4 — Environment Health Check (`CoChem-BASE` & `CoChem-TOPOS`)
```bash
cochem-cli status --json
cochem-cli audit
cochem-cli addons
topos capabilities
topos doctor
python -c "import cochem_base, pyscf, cochem_bench, cochem_scribe; print('PySCF', pyscf.__version__)"
which xtb crest spfit spcat topos cochem-bench cochem-torq cochem-geom cochem-scribe
```

### Week 5 — Conformer Discovery (`CoChem-TOPOS`, `xTB`, `CREST 3.0.2`)
Always pass **`--legacy --xnam "$(which xtb)" --nocross`** when running CREST 3.0.2:
```bash
topos --help
xtb h2o_hf_dimer.xyz --opt tight --gfn 2
crest h2o_hf_dimer.xyz --gfn2 --nci --legacy --xnam "$(which xtb)" --nocross -T 2
```

### Week 6 — ORCA Output Parsing & CBS Extrapolation (`CoChem-BENCH`, C18)
**Students NEVER install ORCA 6.1.1 in Codespaces or GitHub Actions.** Instead, `cochem-bench` parses **professor-returned canonical ORCA outputs** (such as `professor_orca_return_h2o_ccsd.out`) inside your Codespace and performs two-point Helgaker CBS extrapolation:
- **Non-Benchmark `(2,3)` DZ/TZ Flag (C18):** `cochem-bench` explicitly flags two-point **`(2,3)` DZ/TZ CBS extrapolations as non-benchmark** (useful only for pedagogical demonstration or coarse screening; publication-grade benchmark CBS requires at least `(3,4)` TZ/QZ or `(4,5)` QZ/5Z basis pairs).

```bash
cochem-bench --help
```

### Week 7 — Qualified Recipes, Matrix Inspection & Request Validation (`CoChem-TORQ`)
Inspect qualified `CoChem-TORQ` recipes and Method Matrix v4 identities (student Codespace default DFT: `r2SCAN-D4`), validate a calculation request JSON, and execute bounded local validations inside your Codespace:
```bash
cochem-torq recipes
cochem-torq matrix | head -n 20
cochem-torq validate --request request.json --execution local_validation
cochem-torq execute --request request.json --output-dir results/torq_run
```

### Weeks 9–10 — Weighted $r_0$, Kraitchman $r_s$ & PySCF `CCSD` Structural Caveats (`CoChem-GEOM`, `scripts/kraitchman_rs.py`, C23)
Use `cochem-geom` (isolated from BASE's internal constraint broker) for weighted $r_0$ fitting, and `scripts/kraitchman_rs.py --course-id CHEM490` for exact rigid-rotor Kraitchman single-substitution $|r_s|$ coordinates (honestly flagging Costain imaginary coordinates where $r_s^2 < 0$):

> **Methodological Note on PySCF `CCSD/cc-pVDZ` Comparisons (C23):**
> - **Frozen-Core Default:** PySCF `CCSD/cc-pVDZ` uses the **frozen-core approximation** by default (correlating valence electrons only; core-valence correlation requires explicit all-electron / `cc-pCVXZ` calculations on professor compute).
> - **Canonical `CCSD` vs. `CCSD(T)` Structural Bias:** Canonical `CCSD` without perturbative triples `(T)` systematically **underestimates covalent bond lengths** (and therefore **overestimates equilibrium rotational constants $B_e$**). Treat local Codespace `CCSD/cc-pVDZ` structures as pedagogical/screening baselines only; benchmark $r_e$/$B_e$ comparisons require **canonical `CCSD(T)`** (or `revDSD-PBEP86-D4/2021`) returned from Dr. Klaassen's department compute.

```bash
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

### Week 10 — 8–18 GHz CP-FTMW Prediction & Pickett Fitting (`spfit`, `spcat`, `scripts/spcat_runner.py`, & Optional `CoChem-SPYFY` Add-On)
Generate Watson A-reduction Pickett `.var`/`.int` decks (with exact quantum asymmetric-top $Q_{\text{rot}}(T)$) and execute compiled JPL `calpgm` `spcat` for 8–18 GHz CP-FTMW predictions at $T_{\text{rot}} = 2.0\text{ K}$. If your project uses the optional **`CoChem-SPYFY`** rotational-fitting / GruLab SURF add-on (not installed by default), install it once with `bash scripts/install_optional_spyfy.sh`:
```bash
python scripts/spcat_runner.py \
  --a-mhz 410000 --b-mhz 7260 --c-mhz 7140 \
  --mu-a 4.07 --temperature-k 2.0 \
  --freq-min-ghz 8.0 --freq-max-ghz 18.0 \
  --constant-type Be --allow-unvibrated-be \
  --output-json results/h2o_hf_8_18ghz.json \
  --output-csv results/h2o_hf_8_18ghz.csv

# Optional CoChem-SPYFY add-on (install on demand for Pickett/GruLab SURF workflows):
bash scripts/install_optional_spyfy.sh
cochem-spyfy info
```
*(Remember Method Matrix §3.0: distinguish equilibrium $B_e$ from vibrationally corrected ground-state $B_0 = B_e + \Delta B_{\text{vib}}$ before comparing with Tennessee Tech CP-FTMW line frequencies.)*

### Weeks 11–16 — Publication Figures, Provenance & FactLedger (`CoChem-SCRIBE` & `scripts/fact_ledger.py`)
Generate publication-grade figures (note: `cochem-scribe render-geom` gracefully renders uncomputed `PENDING` columns as hatched slots unless `--strict` is passed) and SHA-256-verified provenance manifests for your *J. Phys. Chem. A* Dual-Path Capstone manuscript:
```bash
cochem-scribe --help
cochem-scribe render-geom \
  --input results/geom_h2o/h2o_t_geom_01_comparison.json \
  --out-png results/h2o_geom.png \
  --out-pdf results/h2o_geom.pdf
python scripts/fact_ledger.py --help
```

---

## Appendix — Instructor Department-Computer ORCA 6.1.1 Handoff Reference (Run by Dr. Klaassen Only)

> **For Students:** You **NEVER** install ORCA 6.1.1 or run these decks in your Codespace or GitHub Actions. This reference documents the exact validated ORCA 6.1.1 syntax Dr. Klaassen runs via `cochem_workstation_job_runner` on Cumberland University's department research computers after receiving your verified `cochem.student-handoff/2` bundle (`DLPNOExclusionFirewall` enforces canonical `CCSD` / `CCSD(T)` and double-hybrid `revDSD-PBEP86-D4/2021` only; `DLPNO-CCSD(T)` is banned).

1. **Double-Hybrid Equilibrium Geometry (`revDSD-PBEP86-D4/2021`) + Minimum Verification (C21):**
   ORCA 6.1.1 requires the explicit `/2021` suffix, diffuse functions (`def2-TZVPPD` with matched `def2-TZVPPD/C def2/J RIJCOSX`, or the equivalent Dunning alternative `jun-cc-pV(T+d)Z aug-cc-pVTZ/C def2/J` for noncovalent/VdW dimers and second-row atoms), and `VeryTightOpt VeryTightSCF DefGrid3`. **Mandatory minimum verification:** always verify `N_imag == 0` with a follow-up `NumFreq` (or `Freq` where analytic Hessians exist; ORCA 6.1.1 removed analytic MP2 Hessians, so double-hybrid `revDSD-PBEP86-D4/2021` requires `NumFreq`):

```orca
# Deck 1a — Double-hybrid equilibrium geometry optimization (noncovalent/VdW dimers & FTMW targets):
! revDSD-PBEP86-D4/2021 def2-TZVPPD def2-TZVPPD/C def2/J RIJCOSX VeryTightOpt VeryTightSCF DefGrid3
%pal nprocs 4 end
%maxcore 2000
* xyzfile 0 1 hcooh_start.xyz
```

```orca
# Deck 1b — Mandatory minimum verification (confirm N_imag == 0 at Deck 1a converged geometry):
! revDSD-PBEP86-D4/2021 def2-TZVPPD def2-TZVPPD/C def2/J RIJCOSX VeryTightSCF DefGrid3 NumFreq
%pal nprocs 4 end
%maxcore 2000
* xyzfile 0 1 deck1a_revdsd_opt.xyz
```

2. **Two-Step Hybrid-DFT `B3LYP-D4` Native `! VPT2` Anharmonic Corrections ($\Delta B_{\text{vib}}$, C22):**
   Because ORCA 6.1.1 removed analytic MP2 Hessians, native `! VPT2` cannot run directly on double-hybrid `revDSD-PBEP86-D4/2021` (pure double-hybrid anharmonic constants require external displaced-`NumFreq` VPT2). For composite $B_0 = B_e(\text{revDSD}) + \Delta B_{\text{vib}}(\text{B3LYP-D4})$, ORCA 6.1.1 requires space-separated `! B3LYP D4` (hyphenated `! B3LYP-D4` fails with `INPUT ERROR`), diffuse `def2-TZVPPD`, `VeryTightOpt VeryTightSCF DefGrid3`, and **two separate jobs** (combining `Opt` + `VPT2` on one line exits `0` and silently skips `VPT2`):
   - **Same-Minimum Verification Requirement:** Before combining $B_e(\text{revDSD})$ with $\Delta B_{\text{vib}}(\text{B3LYP-D4})$, explicitly verify that Deck 1a (`revDSD-PBEP86-D4/2021`) and Deck 2a (`B3LYP D4`) converged to the **same conformational minimum** (matching heavy-atom geometry/RMSD, consistent rotational constants, and `N_imag == 0`).
   - **Mandatory LAM Guard (`< 100–120 cm^-1`):** Restrict rectilinear `! VPT2` $\Delta B_{\text{vib}}$ corrections strictly to **semi-rigid modes and semi-rigid species**. **Never** apply rectilinear VPT2 to floppy van der Waals intermolecular large-amplitude motions (LAMs, $\omega < 100\text{–}120\text{ cm}^{-1}$), where rectilinear normal-coordinate perturbation theory breaks down and produces unphysical $\Delta B_{\text{vib}}$.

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
| Codespace still starting on port `8866` | Cold setup takes `~10–15 minutes` (or `~30 seconds` with Prebuilds; `< 5 seconds` warm resume). Wait for the auto-refreshing progress page to switch to the Voilà dashboard. |
| ORCA/CFOUR listed as optional/unavailable | Expected in student Codespaces (students NEVER install ORCA 6.1.1 in Codespaces/Actions). Use open-source engines (`PySCF` with default `r2SCAN-D4`, `xTB`, `CREST 3.0.2`, `TOPOS`, `TORQ`) in your Codespace and upload your verified zero-PII `.zip` bundle (`<= 16 MiB`) via **CU FERPA Grading Portal -> Tab `5. CompChem Lab`** for Cloud Pipeline 5.0.0 ORCA / canonical `CCSD(T)` / VPT2 runs (and download your verified return `.zip` from the same tab). |
| CREST 3.0.2 cannot locate `xtb` or hangs in GC | Pass `--legacy --xnam "$(which xtb)" --nocross` on every CREST 3.0.2 command. |
| `scripts/spcat_runner.py` reports `"status": "PENDING"` | `spcat` binary is not on `PATH` (for example, outside Codespaces). Inside your Codespace, `/home/vscode/CoChem_Artifacts/bin/spcat` is automatically compiled and placed on `PATH`. |
| Imaginary Kraitchman coordinate (`r_s^2 < 0`) | Real physical Costain zero-point vibrational effect near a principal axis or symmetry plane (for example, $c$-axis of planar $\text{H}_2\text{O}$). Report `null` / `IMAGINARY` honestly; never replace with `0.0`. |
