# CoChem-CURE (`cochem-cure 5.0.0`) — Canonical Course Profiles & Pathways Registry

**Author / PI:** Dr. Joshua John Klaassen (Cumberland University)  
**External Collaborator:** Tennessee Tech University (CP-FTMW Microwave Spectroscopy)  
**ORCiD:** [https://orcid.org/0009-0007-1506-4401](https://orcid.org/0009-0007-1506-4401)  
**Repository:** [https://github.com/ProfJJK-CoChem/CoChem-CURE](https://github.com/ProfJJK-CoChem/CoChem-CURE)  
**Provider Schema:** `cochem.course-provider/1`  
**Version Alignment:** `cochem-cure 5.0.0` (aligned with CoChem Pipeline `6.0.0`)

---

## Overview

`CoChem-CURE` (`cochem-cure 5.0.0`) is the canonical, pure-stdlib installable **Course Profiles, Milestones, and Pathways Registry** for the CoChem Pipeline 6.0.0 ecosystem.

Under the `CoChem-BASE` ↔ `CoChem-CURE` split:
- **`CoChem-BASE`** asks the user *"Is this a course?"*.
- If **No**, `CoChem-BASE` runs standalone for general research.
- If **Yes**, `CoChem-BASE` obtains **`ProfJJK-CoChem/CoChem-CURE`** and dynamically loads course selections, profiles, milestones, and step-by-step pathways via the `cochem.course_providers` entry point (`cure = "cochem_cure.provider:cure_provider"`).

## Registered Courses

| Canonical ID | Display Code | Course | Pathway Scope |
| --- | --- | --- | --- |
| `CHEM311` | CHEM 311 | Organic Chemistry I (`CoChem-QUEST`) | Modules `M0`–`M5` (GitHub Codespaces & Actions: RDKit ETKDGv3, GFN2-xTB 6.7.1, CREST 3.0.2 `--legacy`, PySCF `RHF/def2-SVP`, `IsotopologueSpectroscopyEngine`, `SPCAT`) |
| `CHEM312` | CHEM 312 / 312L | Organic Chemistry II Lab CURE | Milestones `M1`–`M4` (4-Fork Public GitHub Actions & `2-core` Codespaces default: xTB, multi-seed CREST 3.0.2 `--legacy`, PySCF `r2SCAN-D4`/`wB97M-V`, `kk_atr_correct.py`, `fermi_deperturb.py`, `vdw_titration_diff.py`, 12-shard `gvpt2_shard_runner.py`, `cochem-kinetic`, `cochem-scribe`, `kraitchman_rs.py`, `spcat_runner.py`, `fact_ledger.py`, sealed `cochem.student-handoff/2` ZIP) |
| `CHEM490` | CHEM 490 / 490CDR | Directed Research in Computational Chemistry | Weeks `W1`–`W16` (Student-owned Private Template solo slots `<your-github-username>/CoChem-H2-OCS` (`S01`) & `<your-github-username>/CoChem-HCOOH-OCS` (`S02`), inviting `ProfJJK`, zero GitHub Secrets: personal GitHub Codespaces & Actions quota for open-source `PySCF`/`xTB`/`CREST`/`TOPOS`/`TORQ`/`GEOM`/`SCRIBE`/`SPCAT`/`SPFIT` + Cumberland Chemistry Department Linux workstation for `ORCA 7.0.0` (`PZ81`), canonical `CCSD(T)-F12/RI`, `VPT2`, and `NBO 7.0`; `dvr_6d_bridge.py`, Pickett `SPFIT`/`SPCAT`, `SPYFY`/`SURF`, `FactLedger`, automatic finished/failed run-hook staging; canonical coupled-cluster requirement excluding DLPNO on weak VdW dimers) |
| `CHEM410` | CHEM 410 | Physical Chemistry I | Milestones `M1`–`M4` (GitHub Codespaces & Actions + `CoChem-LABS` thermodynamics/kinetics demonstrators) |
| `CHEM411` | CHEM 411 | Physical Chemistry II | Milestones `M1`–`M4` (GitHub Codespaces & Actions + `CoChem-LABS` quantum/spectroscopy demonstrators) |

## Installation

Pure Python standard-library runtime (zero mandatory third-party dependencies for the course provider):

```bash
pip install --no-deps .
```

## CLI Usage (`cochem-cure`)

```bash
cochem-cure info --json
cochem-cure list-courses --json
cochem-cure show-course CHEM312L --json
cochem-cure pathway CHEM490 --json
cochem-cure milestones CHEM311 --json
cochem-cure guide CHEM311
cochem-cure validate-course-id "CHEM 312L" --json
```

## Python Provider API (`cochem.course-provider/1`)

```python
from cochem_cure import provider

info = provider.cure_provider()
courses = provider.list_courses()
profile = provider.get_course_profile("CHEM312L")   # resolves -> "CHEM312"
pathway = provider.get_course_pathway("CHEM490")
milestones = provider.get_course_milestones("CHEM311")
allowed = provider.get_allowed_course_ids()
canonical = provider.validate_course_id("CHEM 312L")
```

## Legacy Phase-1 CURE Modules Preserved

All existing root `cochem_cure_*.py` modules (including $^{32}\text{S}$ exact mass `31.972071 amu` in `cochem_cure_spec.py` and fail-closed HMAC-SHA256 signing in `cochem_cure_lab_verifier.py`) remain preserved and packaged in `cochem-cure 5.0.0`.

## License

Apache License 2.0 (see `LICENSE`).
