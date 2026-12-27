"""Zero-mock regression tests for CoChem-CURE v13 profile, Voilà, 4-fork, and guide remediations."""

from __future__ import annotations

import json
from pathlib import Path

from cochem_cure import provider

REPO_ROOT = Path(__file__).resolve().parent.parent


def test_chem410_and_all_profiles_have_balanced_parentheses_ux46() -> None:
    """UX-46: CHEM410 title must close its parenthesis cleanly and all profiles must have balanced parens."""
    p410 = provider.get_course_profile("CHEM410")
    assert (
        p410["title"]
        == "Physical Chemistry I (Thermodynamics, Statistical Mechanics & Kinetics)"
    )
    assert p410["title"].endswith("Kinetics)")

    for cid in provider.get_allowed_course_ids():
        profile = provider.get_course_profile(cid)
        for field in ("title", "subtitle"):
            text = str(profile.get(field, ""))
            assert text.count("(") == text.count(")"), (
                f"{cid}.{field} has unbalanced parentheses: {text!r}"
            )


def test_chem312_profile_scrubs_internal_jargon_and_sets_compute_triggers_ux47_ux07() -> None:
    """UX-47 & UX-07: CHEM312.json must be jargon-free and list all 6 compute trigger weeks."""
    profile = provider.get_course_profile("CHEM312")
    raw_json = json.dumps(profile, ensure_ascii=False)

    forbidden_jargon = (
        "PW-04",
        "PW-05",
        "PW-06",
        "PW-12",
        "WoL AETHERDESK",
        "AETHERDESK",
        "Ruling 3b",
        "Ruling 4c",
        "Ruling 6a",
        "CELL-11",
        "gcp_spot",
        "GCP Spot",
        "Method Matrix v4",
        "DEC-02",
        "mlff=none",
    )
    for token in forbidden_jargon:
        assert token not in raw_json, f"Internal jargon {token!r} leaked into CHEM312.json"

    expected_weeks = ["W03", "W07", "W09", "W10", "W11", "W13", "W14"]
    assert profile["compute_trigger_weeks"] == expected_weeks
    assert profile["weekly_checkpoint_schedule"]["compute_trigger_weeks"] == expected_weeks
    assert "W09" not in profile["weekly_checkpoint_schedule"]["coaching_only_weeks"]
    assert "Friday 5:00 PM CT" in raw_json
    assert "Friday 8:00 PM CT" in raw_json
    assert "Friday 11:59 PM CT" not in raw_json
    assert "Paper B1" not in raw_json
    assert "gcp_spot" not in profile["handoff_contract"]["allowed_target_continuations"]
    assert "scripts/build_student_xyz.py" in profile["tools_and_scripts"]
    assert profile["handoff_contract"]["dlpno_allowed"] is False


def test_chem312_guide_scrubs_jargon_and_syncs_4fork_1a_and_ux_remediations() -> None:
    """Verify CHEM312L_STEP_BY_STEP_GUIDE.md covers 2a 4-fork, 1a tiered G3, and UX-01..85 anchors."""
    pathway = provider.get_course_pathway("CHEM312")
    guide = pathway["guide_markdown"]

    for forbidden in (
        "PW-04",
        "PW-05",
        "PW-06",
        "PW-12",
        "WoL AETHERDESK",
        "AETHERDESK",
        "Ruling 3b",
        "Ruling 4c",
        "Ruling 6a",
        "CELL-11",
        "gcp_spot",
        "GCP Spot",
        "ec_water_dimer.xyz",
        "mlff: none",
        "mlff: auto",
        "Method Matrix v4",
        "DEC-02",
    ):
        assert forbidden not in guide, f"Stale/internal token {forbidden!r} found in CHEM312 guide"

    required_tokens = (
        # 2a 4-Fork Team Integration Protocol
        "4-Fork Team Integration Protocol",
        "4 × 20 = 80",
        "480",
        "results/seat_L/",
        "results/seat_A/",
        "results/seat_B/",
        "results/seat_C/",
        "Open pull request",
        "--team-forks",
        # Stage 0 UI & Codespace callouts (UX-13, 17, 18, 19, 27, 43, 45, 49)
        "Public template",
        "~12–15 min",
        "CoChem-BASE dashboard",
        "2-core",
        "`0` forwarded ports",
        "Trust Folder & Continue",
        "Obtain CoChem-CURE course profiles",
        "Auto-delete codespace",
        # M1 & 3D builder + TargetCard (UX-02, 09..12, 14, 16, 21, 50)
        "crest_seeds",
        "scripts/build_student_xyz.py",
        "targets/TEAM_01..06_TargetCard.json",
        "bench_safety_and_gcms_locks",
        # M2/CLIs (UX-36, 37, 39, 40, 41)
        "--input-mode auto",
        "--i-minus-plus",
        "--isotopologue-nu",
        "--mode nonplanar",
        "--target-card",
        "--isotopologue-mz",
        "--expected-delta-da",
        "purity_card_2",
        # 04 Dimer BSSE (UX-03, 04, 15, 63, 66, 74)
        "ec_h2o_dimer.xyz",
        "wB97M-V",
        "5-leg counterpoise BSSE",
        "opt_basis",
        "bsse_basis",
        "def2-TZVP",
        "def2-TZVPD",
        "parallel `K=3`",
        "~85 min",
        "partner_id",
        "H2O",
        "CO2",
        # 05 GVPT2 (UX-05, 38, 56, 77)
        "12 parallel shards",
        "max-parallel: 12",
        "~105 min",
        "0.025",
        "0.05",
        "plan_eq_hessian",
        "90-min",
        "lam_modes_below_120cm1",
        "B_0_excluding_lam_mhz",
        "< 120 cm^-1",
        # 06 NAS + locked 1a tiered G3 (UX-06, 32, 33, 58..60, 62)
        "R.xyz",
        "Int_tet.xyz",
        "P.xyz",
        "TS1.xyz",
        "TS2.xyz",
        "bare folder name",
        "~4 min",
        "5-job parallel",
        "~35 min",
        "<= 30 atoms",
        "|ν_imag| >= 80 cm^-1",
        "50–80 cm^-1",
        "n_imag == 1",
        "irc_connected_strict == true",
        "active_bond_displacement_verified == true",
        "W10 Troubleshooting Box",
        # 07 SPCAT (UX-69, 72)
        "delta_j_khz",
        "delta_k_khz",
        "gvpt2_json",
        "pyscf_json",
        "ethanol default guard",
        # Seat-L Signoff & operational hygiene (UX-08, 82, 85)
        "--ai-usage-log",
        "--partner-id",
        "<64-hex>/",
        "gh run watch",
        "--interval 60",
        # Wave D Phase C (PC-02-GITHUB-CURE): POD4-01/02/03/06/24, POD1-08/09/10/19, POD2-01/02/14
        'I understand my workflows, go ahead and enable them',
        "120",
        "expire after 90 days",
        "compare across forks",
        "https://github.com/<SeatL>/CoChem-BASE/compare/main...<SeatX>:CoChem-BASE:main",
        "Create a merge commit",
        "Approve and run",
        "Seat PRs & staging due Friday 5:00 PM CT -> automated reminder Friday 8:00 PM CT",
        "Saturday 11:59 PM CT",
        "Sunday 6:00 AM CT sweep",
        "W09",
        "EC_EMC_heterodimer",
        "EC_homodimer",
        "masses_json",
        "chem312_team1_nas_rxn",
        "lab wipe-down 4:45 PM, CO quiz 4:30–4:55 PM CT",
        "W10/W11",
        "B4/B5",
        "Thu Mar 25",
        "8–18 GHz Spectral Prediction",
        "05_gvpt2_6shard_anharmonic.yml",
        "runs 12 parallel shards",
        "d4-EC",
        "Fermi-collapse",
        "--card-variant d2o_control",
        "N_imag = 1",
    )
    for token in required_tokens:
        assert token in guide, f"CHEM312 guide missing required v13 token: {token!r}"

    # Verify zero stale Friday 17:00 CT, Friday 11:59 PM CT, or Paper B1 strings remain
    for stale in ("17:00 CT", "Friday 11:59 PM CT", "Paper B1"):
        assert stale not in guide, f"Stale token {stale!r} found in CHEM312 guide"
        assert stale not in json.dumps(pathway["profile"], ensure_ascii=False), (
            f"Stale token {stale!r} found in CHEM312.json"
        )


def test_modified_v13_files_use_pure_lf_endings() -> None:
    """Enforce pure LF (\\n) line endings on all v13-updated profile, guide, and test files."""
    checked = [
        REPO_ROOT / "cochem_cure" / "profiles" / "CHEM312.json",
        REPO_ROOT / "cochem_cure" / "guides" / "CHEM312L_STEP_BY_STEP_GUIDE.md",
        REPO_ROOT / "tests" / "test_chem312_remediation_v13.py",
    ]
    for path in checked:
        raw = path.read_bytes()
        assert b"\r\n" not in raw, f"CRLF line endings found in {path.name}"
        assert b"\r" not in raw, f"CR byte found in {path.name}"
