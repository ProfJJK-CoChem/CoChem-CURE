"""Regression tests for Priority-1 CHEM 490 ORCA 6.1.1 VPT2 guide & TORQ CLI repairs."""
from __future__ import annotations

import json
from pathlib import Path
import re

from cochem_cure import provider

REPO_ROOT = Path(__file__).resolve().parent.parent


def test_chem490_guide_fixes_orca6_b3lyp_d4_syntax_and_two_step_vpt2() -> None:
    """FRIC-08 & FRIC-09: ORCA 6 input decks must use space-separated '! B3LYP D4' and separate TightOpt from VPT2."""
    pw = provider.get_course_pathway("CHEM490")
    guide = pw["guide_markdown"]

    orca_blocks = re.findall(r"```orca\s*\n(.*?)```", guide, flags=re.DOTALL)
    assert len(orca_blocks) >= 3, "Expected revDSD opt + two-step B3LYP D4 TightOpt & VPT2 decks"

    for block in orca_blocks:
        assert "! B3LYP-D4" not in block, f"Hyphenated '! B3LYP-D4' fails in ORCA 6.1.1:\n{block}"
        for line in block.splitlines():
            stripped = line.strip()
            if stripped.startswith("!"):
                has_opt = bool(re.search(r"\b(?:Tight|VeryTight)?Opt\b", stripped, re.IGNORECASE))
                has_vpt2 = bool(re.search(r"\bVPT2\b", stripped, re.IGNORECASE))
                assert not (has_opt and has_vpt2), (
                    f"Combining Opt and VPT2 on one ORCA 6.1.1 input line silently skips VPT2: {stripped}"
                )

    assert any("! B3LYP D4" in blk and "TightOpt" in blk for blk in orca_blocks)
    assert any("! B3LYP D4" in blk and "VPT2" in blk for blk in orca_blocks)
    assert "cochem-torq recipes" in guide
    assert "activate_cochem_wsl.sh" not in guide
    assert "CoChem_Workstation_Direct" not in guide

    p312 = provider.get_course_pathway("CHEM312")
    assert "activate_cochem_wsl.sh" not in p312["guide_markdown"]
    assert "CoChem_Workstation_Direct" not in p312["guide_markdown"]
    assert "GitHub Actions" in p312["guide_markdown"]
    assert "GitHub Codespaces" in p312["guide_markdown"]


def test_wave1_zero_wsl2_and_methodology_remediations() -> None:
    """Wave 1 C01/C03/C12/C13/C14/C18/C21/C22/C23 regressions across CHEM311, CHEM312, CHEM490."""
    # Zero retired WSL2 strings in CHEM311, CHEM312, CHEM490 guides & profiles
    for cid in ("CHEM311", "CHEM312", "CHEM490"):
        pw = provider.get_course_pathway(cid)
        guide = pw["guide_markdown"]
        profile_blob = str(pw["profile"])
        for forbidden in (
            "WSL2",
            "WSL",
            "activate_cochem_wsl.sh",
            "CoChem_Workstation_Direct",
            "/mnt/d/__CoChem",
            "Shared Course Folder",
        ):
            assert forbidden not in guide, f"Retired string {forbidden!r} found in {cid} guide"
            assert forbidden not in profile_blob, f"Retired string {forbidden!r} found in {cid} profile"

    # CHEM311: C01/C02/C03/C04/C05
    g311 = provider.get_course_pathway("CHEM311")["guide_markdown"]
    assert "GitHub Codespaces" in g311
    assert "GitHub Actions" in g311
    assert "--ohess" in g311 and "tight" in g311
    assert "--opt\", \"tight\"" in g311
    assert "enantiomer-deduplication" in g311.lower() or "enantiomer deduplication" in g311.lower()
    assert "if len(unique_confs) == 2:" in g311
    assert "if len(unique_confs) >= 2:" not in g311
    assert "elif len(unique_confs) == 3:" in g311
    assert "lowdin_charge_sum_e" in g311
    assert "Rigid-Rotor Equilibrium ($B_e$) Simulation — Not for Experimental Line Assignment" in g311

    # CHEM312: r2SCAN-D4 default, C12, C13, C14
    g312 = provider.get_course_pathway("CHEM312")["guide_markdown"]
    assert "r2SCAN-D4" in g312
    assert "grids.level=4" in g312
    assert "grids.level=5" in g312
    assert "dq=0.04" in g312
    assert "def2-TZVPD" in g312
    assert "def2-TZVPPD" in g312
    assert "1 atm -> 1 M" in g312
    assert "Seat-L" in g312 and "Google Drive" in g312
    assert "CoChem Pipeline 6.0.0" in g312
    assert "Zenodo" in g312 and "Zotero" in g312
    assert "CoChem-ORACLE" in g312
    assert "DLPNO-CCSD(T)" in g312 and "banned" in g312
    assert "zero CPU PyTorch/MLFF" in g312

    # CHEM490: r2SCAN-D4 student default, Portal naming, exact H2···OCS DVR/SPCAT constants, zero internal leaks
    p490 = provider.get_course_pathway("CHEM490")
    g490 = p490["guide_markdown"]
    profile_490_raw = (REPO_ROOT / "cochem_cure" / "profiles" / "CHEM490.json").read_text(encoding="utf-8")
    profile_490_json = json.dumps(p490["profile"], ensure_ascii=False)
    assert "CHEM 490CDR — Directed Research in Computational Chemistry: Step-by-Step Student Guide (Cumberland University)" in g490
    assert "CU Chemistry Course & Research Portal" in g490
    assert "CU FERPA Grading Portal" not in g490
    assert "CoChem-ORACLE" in g490
    assert "DLPNO-CCSD(T)" in g490 and "banned" in g490
    assert "r2SCAN-D4" in g490
    assert "def2-TZVPPD def2-TZVPPD/C def2/J RIJCOSX VeryTightOpt VeryTightSCF DefGrid3" in g490
    assert "jun-cc-pV(T+d)Z aug-cc-pVTZ/C def2/J" in g490
    assert "N_imag == 0" in g490
    assert "B3LYP D4 def2-TZVPPD RIJCOSX def2/J VeryTightOpt VeryTightSCF DefGrid3" in g490
    assert "B3LYP D4 def2-TZVPPD RIJCOSX def2/J VeryTightSCF DefGrid3 VPT2" in g490
    assert "LAM guard" in g490 and "100" in g490 and "120" in g490
    assert "frozen-core" in g490.lower()
    assert "(2,3)" in g490 and "non-benchmark" in g490
    assert "--mass-amu 1.950102" in g490
    assert "1.9519" not in g490
    assert "--a-mhz 22550.01 --b-mhz 6038.21 --c-mhz 4762.86" in g490
    assert "--mu-a 0.719" in g490
    assert "24510" not in g490
    assert "60%" in g490 and "30%" in g490 and "10%" in g490
    assert "SAPT" in g490 and "QTAIM" in g490 and "NBO7" in g490
    for leaked in (
        "2026.12.21-v6.0.0-plus-invariant",
        "COCHEM_GCP_COMPUTE_FROZEN",
        "gcp_compute_frozen",
        "Oracle MCP",
        "cochem-cloud-500",
        "routing_matrix",
        "PW-03",
        "PW-04",
        "PW-06",
        "PW-12",
        "HC-1",
        "HC-4",
        "AETHERDESK",
        "host-guard",
        "Waterfall",
        "JobEnvelopeV6",
        "auto_launch_colab",
        "DLPNOExclusionFirewall",
        "apiStudentCureUploadRunReceipt",
        "(C18)",
        "(C21)",
        "(C22)",
        "(C23)",
    ):
        assert leaked not in g490, f"Internal leak {leaked!r} found in CHEM490 guide"
        assert leaked not in profile_490_raw, f"Internal leak {leaked!r} found in cochem_cure/profiles/CHEM490.json"
        assert leaked not in profile_490_json, f"Internal leak {leaked!r} found in loaded CHEM490 profile"


def test_chem490_guide_spring2027_cu_calendar_and_cutoff() -> None:
    """Spring 2027 CU calendar sync: no Colloquium/Apr 13 refs; permanent Apr 29 cutoff & May 3 instructor-only note."""
    guide_path = REPO_ROOT / "cochem_cure" / "guides" / "CHEM490_STEP_BY_STEP_GUIDE.md"
    raw_bytes = guide_path.read_bytes()
    assert b"\r" not in raw_bytes, "CR byte detected in CHEM490_STEP_BY_STEP_GUIDE.md"
    guide = raw_bytes.decode("utf-8")

    for forbidden in ("Colloquium", "Apr 13", "April 13"):
        assert forbidden.lower() not in guide.lower(), (
            f"Forbidden Spring 2027 CU Colloquium reference {forbidden!r} found in CHEM490_STEP_BY_STEP_GUIDE.md"
        )

    assert "Thursday, April 29, 2027, 11:59 PM CT" in guide
    assert "close permanently" in guide
    assert "Monday, May 3, 2027 (Final Grades Due)" in guide
    assert "strictly the professor's grading deadline, NOT a student submission deadline" in guide
    assert guide.count("Thursday, April 29, 2027, 11:59 PM CT") >= 2
    assert guide.count("Monday, May 3, 2027 (Final Grades Due)") >= 2

    profile_path = REPO_ROOT / "cochem_cure" / "profiles" / "CHEM490.json"
    profile_bytes = profile_path.read_bytes()
    assert b"\r" not in profile_bytes, "CR byte detected in cochem_cure/profiles/CHEM490.json"
    profile_text = profile_bytes.decode("utf-8")
    json.loads(profile_text)

    for forbidden in ("Colloquium", "Apr 13", "April 13"):
        assert forbidden.lower() not in profile_text.lower(), (
            f"Forbidden Spring 2027 CU Colloquium reference {forbidden!r} found in cochem_cure/profiles/CHEM490.json"
        )

    assert "Thursday, April 29, 2027, 11:59 PM CT" in profile_text
    assert "Monday, May 3, 2027" in profile_text
    assert "strictly the professor's grading deadline, NOT a student submission deadline" in profile_text

