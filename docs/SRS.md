---
schema: cochem-srs/5.0
repo: CoChem-CURE
status: ACTIVE_COURSE_PROVIDER (cochem-cure 5.0.0 course provider, profiles/guides, CLI, and Phase 1 fixes landed; 52/52 pytest)
pipeline_baseline: 5.0.0
source_commit: 7432611286dc6e5e3e9159e55da5900c1ad36fc1
decision_ref: swarm-1126-8efd
---

# Software Requirements Specification: CoChem-CURE (Pipeline 5.0.0)

## 1. Purpose, Scope & System Classification

`CoChem-CURE` (`ProfJJK-CoChem/CoChem-CURE`, Python distribution `cochem-cure` v5.0.0) is classified as **`ACTIVE_COURSE_PROVIDER`** in the CoChem Pipeline 5.0.0 ecosystem. It is the authoritative course registry and didactic CURE provider exposing schema `cochem.course-provider/1` via the `cochem.course_providers:cure` entry point (`cochem_cure.provider:cure_provider`) and CLI `cochem-cure = "cochem_cure.cli:main"`. It supplies authoritative course profiles, milestones, and step-by-step pathways for `CHEM311`, `CHEM312`/`312L`, `CHEM490`, `CHEM410`, and `CHEM411`—obtained dynamically by `CoChem-BASE` when the user answers *"Yes"* to *"Is this a course?"*—alongside authentic rotational constant calculation (`A`, `B`, `C`, `kappa`), AST evasion and Git temporal-collusion auditing, Individual Contribution Index (ICI) metrics, and HMAC-authenticated lab submission verification. Legacy `cochem-didactic-cure-428` is consolidated here; `classroom50`, GitHub Codespaces, and GitHub Actions compute workflows are deprecated.

Current production packages & modules (`pyproject.toml` `[build-system]` setuptools package `cochem-cure 5.0.0`):
- **Canonical Course Provider Package (`cochem_cure/`):** `cochem_cure/__init__.py`, `cochem_cure/provider.py` (`cochem.course-provider/1`, entry point `cochem.course_providers:cure`), `cochem_cure/cli.py` (`cochem-cure` CLI), bundled course profiles (`cochem_cure/profiles/{CHEM311,CHEM312,CHEM410,CHEM411,CHEM490}.json`), and step-by-step course guides (`cochem_cure/guides/{CHEM311,CHEM312L,CHEM410,CHEM411,CHEM490}_STEP_BY_STEP_GUIDE.md`).
- **Root CURE Workflow & Integrity Modules (19 `.py` files):** `cochem_cure_main.py`, `cochem_cure_spec.py`, `cochem_cure_lab_verifier.py`, `cochem_cure_ast_auditor.py`, `cochem_cure_git_parser.py`, `cochem_cure_ici.py`, `cochem_cure_group_manager.py`, `cochem_cure_eval.py`, `cochem_cure_onboard.py`, `cochem_cure_intake.py`, `cochem_cure_opt.py`, `cochem_cure_dft.py`, `cochem_cure_pes.py`, `cochem_cure_laser.py`, `cochem_cure_photolysis.py`, `cochem_cure_reporter.py`, `cochem_cure_backup.py`, `cochem_cure_config.py`, and `cochem_cure_web.py`.

## 2. Pipeline 5.0.0 Architecture Alignment & Resolved Conflicts

`CoChem-CURE` aligns with signed Portal decision `swarm-1126-8efd`:
- **`CONTRA-01` (Compute Topology & `HC-1`):** Student quantum calculations run locally via WSL2 (`host-guard`) or approved Pipeline 5.0.0 compute lanes; legacy `classroom50`, GitHub Codespaces, and GitHub Actions compute workflows are deprecated and never used for quantum runs or spoofed `pytest` UI buttons. `.github/workflows/zero_mock_ci.yml` executes zero-cron lightweight validation only.
- **Course Provider Consolidation (`7432611` — `52/52` pytest):** Consolidated legacy `cochem-didactic-cure-428` into installable `cochem-cure 5.0.0` (`cochem.course-provider/1`), registering entry point `cochem.course_providers:cure` and shipping authoritative `CHEM311`, `CHEM312`/`312L`, `CHEM490`, `CHEM410`, and `CHEM411` profiles, milestones, and step-by-step guides discovered dynamically by `CoChem-BASE` and `cochem_workstation_job_runner`.
- **Landed Phase 1 P0 Remediations (Commit `52131ee6`, Opus 5.5 Verified):**
  1. **Anti-Spoofing Fix:** Removed the `python -m pytest` subprocess disguise from `cochem_cure_web.py` (zero `pytest`/`subprocess` invocations remain in `*web*.py`).
  2. **Physics Mass Fix:** Corrected principal sulfur atomic mass in `cochem_cure_spec.py` (line 51) from erroneous `34.9690336` amu (`+9.37%` copy/paste from `35Cl`) to authentic `32S` exact mass `31.97207100` amu.
  3. **Cryptographic Signing Fix:** Replaced hardcoded default `"cochem_cure_secret_2026"` keyed SHA-256 in `cochem_cure_lab_verifier.py` with real `HMAC-SHA256` using constant-time `hmac.compare_digest` and environment-configured `COCHEM_CURE_SIGNING_KEY`.
- **`CONTRA-06` (Unified Contracts):** Exposes `cochem.course-provider/1` to `CoChem-BASE` and `cochem_workstation_job_runner`; signed student lab payloads interface with `CoChem-EVAL`, and future quantum jobs target `cochem-job-handoff/1` and `cochem-quantities/1` (`OWN-117`) DRAFT schemas in `CoChem-BASE`.

## 3. Authoritative Scientific Engines, Methods & Method Matrix Constraints

- **Course Profile & Pathway Provider (`cochem_cure/provider.py`, `cochem_cure/cli.py`):** Serves authoritative structured course profiles, milestones, and step-by-step pathways for `CHEM311`, `CHEM312`/`312L`, `CHEM490`, `CHEM410`, and `CHEM411` under schema `cochem.course-provider/1` with zero external runtime dependencies.
- **Rotational Spectroscopy Predictor (`cochem_cure_spec.py`):** Computes principal inertia tensors, rotational constants (`A`, `B`, `C`), and Ray's asymmetry parameter (`kappa`) using exact principal-isotope masses (`32S = 31.97207100` amu).
- **Student Integrity & Telemetry (`cochem_cure_ast_auditor.py`, `cochem_cure_git_parser.py`, `cochem_cure_ici.py`, `cochem_cure_group_manager.py`, `cochem_cure_eval.py`):** Implements AST evasion detection, `< 15 s` Git commit temporal-collusion checks, ICI scoring, and fail-closed repository validation.
- **Quantum Workflow Stages (`cochem_cure_opt.py`, `cochem_cure_dft.py`, `cochem_cure_pes.py`, `cochem_cure_laser.py`):** Provides introductory PySCF `RHF`/`UHF` `def2-SVP` routines and JSON DFT queue staging.
- **Cryptographic Verifier (`cochem_cure_lab_verifier.py`):** Enforces `HMAC-SHA256` verification keyed from `COCHEM_CURE_SIGNING_KEY` (`hmac.compare_digest`).

## 4. Cross-Repo Interfaces, Contracts & Canonical Schemas

- **Dynamic `CoChem-BASE` Course Discovery (`cochem.course-provider/1`):** Registered via `[project.entry-points."cochem.course_providers"]` `cure = "cochem_cure.provider:cure_provider"`. When a student or instructor answers *"Yes"* to *"Is this a course?"* in `CoChem-BASE`, `CoChem-BASE` dynamically queries `cochem.course_providers:cure` to obtain the authoritative course profiles, milestones, and pathways for `CHEM311`, `CHEM312`/`312L`, `CHEM490`, `CHEM410`, and `CHEM411`. `cochem_workstation_job_runner` likewise discovers authoritative course IDs from this provider.
- **Downstream Grading:** Produces HMAC-SHA256 authenticated lab bundles consumed by `CoChem-EVAL`.
- **Stage 3 DFT Staging:** Stage 3 DFT job staging targets `cochem_workstation_job_runner` / Pipeline 5.0.0 `cochem-job-handoff/1`.

## 5. Verification, Zero-Mock CI Gates & Acceptance Criteria

- **Zero-Mock CI Gate:** `tests/test_zero_mock_and_no_sim_gate.py` enforces AST scanning across `.py` and `.ipynb` files (`.anti_spoof_amnesty.json` strictly `[]`), passing `zero-mock-gate` on PR #1 via `.github/workflows/zero_mock_ci.yml` (`main` branch-protected requiring `zero-mock-gate`).
- **Domain & Course Provider Test Suite (`52/52` pytest passing):** `tests/test_cure.py` and `tests/test_course_provider_and_cli.py` validate `cochem.course-provider/1` discovery, all 5 authoritative course profiles (`CHEM311`, `CHEM312`/`312L`, `CHEM490`, `CHEM410`, `CHEM411`) and guides, the `cochem-cure` CLI, `32S` rotational constants, `HMAC-SHA256` verification with `COCHEM_CURE_SIGNING_KEY`, AST/Git/ICI integrity modules, PySCF fail-closed checks, and zero-pytest web UI invariants.

## 6. Verified Implementation Gaps, Known Holds & Non-Goals

Following Phase 1 P0 fixes (`52131ee6`) and `cochem-cure 5.0.0` course-provider consolidation (`7432611`), the following verified gaps remain open:
1. **Stage 3 DFT Worker Daemon Missing (`P1`):** `cochem_cure_dft.py` writes JSON jobs to `task_queue/pending/`, but no standalone daemon inside `CoChem-CURE` computes them (workstation execution is delegated to `cochem_workstation_job_runner`).
2. **Stage 7.1 LaTeX & Canvas QTI 1.2 Export Absent (`P1`):** Automated LaTeX lab report synthesis and Canvas QTI 1.2 export referenced in `cochem_cure_eval.py` (line 221) are not implemented.
3. **Physics & Workflow Limitations (`P2`):** `cochem_cure_pes.py` uses a naive `N/2` atom split and scans strictly along `+Z`; `cochem_cure_opt.py` uses bare `RHF`/`UHF` `def2-SVP` without dispersion DFT or `CoChem-LUMOS`/`CoChem-SCAN` wiring; `cochem_cure_onboard.py` sets `auth_status='Verified'` without verifying the GitHub token; `cochem_cure_photolysis.py` duplicates `cochem_cure_laser.py`; `cochem_cure_main.py` and `cochem_cure_backup.py` retain hardcoded relative/Linux paths.
4. **Non-Goals:** `CoChem-CURE` MUST NEVER disguise `pytest` execution as quantum physics, embed hardcoded default signing secrets in source code, or re-introduce deprecated `classroom50`/Codespaces/GitHub Actions compute lanes.

## 7. Legacy Specification Disposition (Non-Normative Archive)

Prior to `swarm-1126-8efd`, `CoChem-CURE` had zero formal SRS, zero `MethodMatrixPlan`, and zero `docs/USER_GUIDE.md`. Legacy `cochem-didactic-cure-428` is consolidated into `cochem_cure/` (`cochem-cure 5.0.0`), and legacy `classroom50`/Codespaces/Actions directives are deprecated.
- Historical `README.md` claims regarding `cochem-cure --fetch Catalyst_Screening_2026`, `PESStore HDF5`, and `Valeev stack / ORCA 6.1.0 / CFOUR 2.1` plus `.ollama_short.md` are non-normative legacy notes superseded by this `docs/SRS.md`.
