---
schema: cochem-srs/5.0
repo: CoChem-CURE
status: ACTIVE_SECONDARY (Phase 1 32S mass, HMAC-SHA256 signing, and web anti-spoof fixes landed; DFT worker and QTI/LaTeX export pending)
pipeline_baseline: 5.0.0
source_commit: 52131ee6b24ca2360a9d72c1d40581a4abf9a887
decision_ref: swarm-1126-8efd
---

# Software Requirements Specification: CoChem-CURE (Pipeline 5.0.0)

## 1. Purpose, Scope & System Classification

`CoChem-CURE` (`ProfJJK-CoChem/CoChem-CURE`) is classified as an **`ACTIVE_SECONDARY`** (`wave2_secondary_10`) private course-based undergraduate research experience (CURE) repository in the CoChem Pipeline 5.0.0 ecosystem. Its scope is student research workflow staging, authentic rotational constant calculation (`A`, `B`, `C`, `kappa`), AST evasion and Git temporal-collusion auditing, Individual Contribution Index (ICI) metrics, and HMAC-authenticated lab submission verification.

Current production modules (19 `.py` files at repository root): `cochem_cure_main.py`, `cochem_cure_spec.py`, `cochem_cure_lab_verifier.py`, `cochem_cure_ast_auditor.py`, `cochem_cure_git_parser.py`, `cochem_cure_ici.py`, `cochem_cure_group_manager.py`, `cochem_cure_eval.py`, `cochem_cure_onboard.py`, `cochem_cure_intake.py`, `cochem_cure_opt.py`, `cochem_cure_dft.py`, `cochem_cure_pes.py`, `cochem_cure_laser.py`, `cochem_cure_photolysis.py`, `cochem_cure_reporter.py`, `cochem_cure_backup.py`, `cochem_cure_config.py`, and `cochem_cure_web.py`. `pyproject.toml` configures `ruff` and `mypy` only.

## 2. Pipeline 5.0.0 Architecture Alignment & Resolved Conflicts

`CoChem-CURE` aligns with signed Portal decision `swarm-1126-8efd`:
- **`CONTRA-01` (Compute Topology & `HC-1`):** Student quantum calculations run locally via WSL2 (`host-guard`) or approved Pipeline 5.0.0 compute lanes, never via GitHub Actions compute or spoofed `pytest` UI buttons. `.github/workflows/zero_mock_ci.yml` executes zero-cron lightweight validation only.
- **Landed Phase 1 P0 Remediations (Commit `52131ee6`, Opus 5.5 Verified — `23 passed`):**
  1. **Anti-Spoofing Fix:** Removed the `python -m pytest` subprocess disguise from `cochem_cure_web.py` (zero `pytest`/`subprocess` invocations remain in `*web*.py`).
  2. **Physics Mass Fix:** Corrected principal sulfur atomic mass in `cochem_cure_spec.py` (line 51) from erroneous `34.9690336` amu (`+9.37%` copy/paste from `35Cl`) to authentic `32S` exact mass `31.97207100` amu.
  3. **Cryptographic Signing Fix:** Replaced hardcoded default `"cochem_cure_secret_2026"` keyed SHA-256 in `cochem_cure_lab_verifier.py` with real `HMAC-SHA256` using constant-time `hmac.compare_digest` and environment-configured `COCHEM_CURE_SIGNING_KEY`.
- **`CONTRA-06` (Unified Contracts):** Signed student lab payloads interface with `CoChem-EVAL`, and future quantum jobs target `cochem-job-handoff/1` and `cochem-quantities/1` (`OWN-117`) DRAFT schemas in `CoChem-BASE`.

## 3. Authoritative Scientific Engines, Methods & Method Matrix Constraints

- **Rotational Spectroscopy Predictor (`cochem_cure_spec.py`):** Computes principal inertia tensors, rotational constants (`A`, `B`, `C`), and Ray's asymmetry parameter (`kappa`) using exact principal-isotope masses (`32S = 31.97207100` amu).
- **Student Integrity & Telemetry (`cochem_cure_ast_auditor.py`, `cochem_cure_git_parser.py`, `cochem_cure_ici.py`, `cochem_cure_group_manager.py`, `cochem_cure_eval.py`):** Implements AST evasion detection, `< 15 s` Git commit temporal-collusion checks, ICI scoring, and fail-closed repository validation.
- **Quantum Workflow Stages (`cochem_cure_opt.py`, `cochem_cure_dft.py`, `cochem_cure_pes.py`, `cochem_cure_laser.py`):** Provides introductory PySCF `RHF`/`UHF` `def2-SVP` routines and JSON DFT queue staging.
- **Cryptographic Verifier (`cochem_cure_lab_verifier.py`):** Enforces `HMAC-SHA256` verification keyed from `COCHEM_CURE_SIGNING_KEY` (`hmac.compare_digest`).

## 4. Cross-Repo Interfaces, Contracts & Canonical Schemas

- **Downstream Grading:** Produces HMAC-SHA256 authenticated lab bundles consumed by `CoChem-EVAL`.
- **Planned Pathway Integration:** `CoChem-CURE` does not yet import `CoChem-BASE`, `CoChem-LUMOS`, or `CoChem-SCAN` in production code (only `tests/conftest.py` and `tests/test_zero_mock_and_no_sim_gate.py` import the zero-mock gate from `CoChem-BASE`). Stage 3 DFT job staging targets `cochem_workstation_job_runner` / Pipeline 5.0.0 `cochem-job-handoff/1`.

## 5. Verification, Zero-Mock CI Gates & Acceptance Criteria

- **Zero-Mock CI Gate:** `tests/test_zero_mock_and_no_sim_gate.py` enforces AST scanning across `.py` and `.ipynb` files (`.anti_spoof_amnesty.json` strictly `[]`), passing `zero-mock-gate` on PR #1 via `.github/workflows/zero_mock_ci.yml` (`main` branch-protected requiring `zero-mock-gate`).
- **Domain Test Suite (23 Tests Passing Locally):** `tests/test_cure.py` validates `32S` rotational constants, `HMAC-SHA256` verification with `COCHEM_CURE_SIGNING_KEY`, AST/Git/ICI integrity modules, PySCF fail-closed checks, and zero-pytest web UI invariants.

## 6. Verified Implementation Gaps, Known Holds & Non-Goals

Following Phase 1 P0 fixes (`52131ee6`), the following verified gaps remain open:
1. **Stage 3 DFT Worker Daemon Missing (`P1`):** `cochem_cure_dft.py` writes JSON jobs to `task_queue/pending/`, but no worker daemon exists to compute them or write `completed/{group}_opt_results.h5` / `03_DFT_Optimization/opt_geometry.xyz`.
2. **Stage 7.1 LaTeX & Canvas QTI 1.2 Export Absent (`P1`):** Automated LaTeX lab report synthesis and Canvas QTI 1.2 export referenced in `cochem_cure_eval.py` (line 221) are not implemented.
3. **Physics & Workflow Limitations (`P2`):** `cochem_cure_pes.py` uses a naive `N/2` atom split and scans strictly along `+Z`; `cochem_cure_opt.py` uses bare `RHF`/`UHF` `def2-SVP` without dispersion DFT or `CoChem-LUMOS`/`CoChem-SCAN` wiring; `cochem_cure_onboard.py` sets `auth_status='Verified'` without verifying the GitHub token; `cochem_cure_photolysis.py` duplicates `cochem_cure_laser.py`; `cochem_cure_main.py` and `cochem_cure_backup.py` retain hardcoded relative/Linux paths.
4. **Packaging & CLI (`P1`):** `pyproject.toml` is linter-only (no `[build-system]` or `[project.scripts]` `cochem-cure` CLI).
5. **Non-Goals:** `CoChem-CURE` MUST NEVER disguise `pytest` execution as quantum physics or embed hardcoded default signing secrets in source code.

## 7. Legacy Specification Disposition (Non-Normative Archive)

Prior to `swarm-1126-8efd`, `CoChem-CURE` had zero formal SRS, zero `MethodMatrixPlan`, and zero `docs/USER_GUIDE.md`.
- `README.md` claims regarding `cochem-cure --fetch Catalyst_Screening_2026`, `PESStore HDF5`, and `Valeev stack / ORCA 6.1.0 / CFOUR 2.1` plus `.ollama_short.md` are non-normative legacy notes superseded by this `docs/SRS.md`.
