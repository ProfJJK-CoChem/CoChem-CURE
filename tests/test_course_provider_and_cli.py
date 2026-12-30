"""Zero-mock tests for the cochem_cure course provider, profiles, guides, and CLI."""

from __future__ import annotations

import json
from pathlib import Path

import pytest
import tomllib

import cochem_cure
from cochem_cure import cli, provider

REPO_ROOT = Path(__file__).resolve().parent.parent


def test_provider_descriptor_and_allowed_course_ids() -> None:
    assert provider.SCHEMA_VERSION == "cochem.course-provider/1"
    assert cochem_cure.SCHEMA_VERSION == "cochem.course-provider/1"
    assert cochem_cure.__version__ == "5.0.0"

    allowed = provider.get_allowed_course_ids()
    assert allowed == ("CHEM311", "CHEM312", "CHEM490", "CHEM410", "CHEM411")

    descriptor = provider.cure_provider()
    assert descriptor["schema"] == "cochem.course-provider/1"
    assert descriptor["schema_version"] == "cochem.course-provider/1"
    assert descriptor["distribution"] == "cochem-cure"
    assert descriptor["version"] == "5.0.0"
    assert descriptor["repository"] == "ProfJJK-CoChem/CoChem-CURE"
    assert descriptor["operations"] == [
        "list_courses",
        "get_course_profile",
        "get_course_pathway",
        "get_course_milestones",
        "validate_course_id",
    ]
    assert descriptor["allowed_course_ids"] == list(allowed)
    assert [c["course_id"] for c in descriptor["courses"]] == list(allowed)


def test_list_courses_returns_isolated_copies() -> None:
    first = provider.list_courses()
    assert len(first) == 5
    first[0]["title"] = "MUTATED_TITLE"
    first[0]["milestones"].append({"milestone_id": "BAD"})

    second = provider.list_courses()
    assert second[0]["title"] != "MUTATED_TITLE"
    assert all(m["milestone_id"] != "BAD" for m in second[0]["milestones"])


@pytest.mark.parametrize(
    ("raw_id", "expected"),
    [
        ("CHEM311", "CHEM311"),
        ("chem 311", "CHEM311"),
        ("CHEM-311", "CHEM311"),
        ("CoChem-QUEST", "CHEM311"),
        ("CHEM312", "CHEM312"),
        ("CHEM312L", "CHEM312"),
        ("CHEM 312L", "CHEM312"),
        ("chem-312l", "CHEM312"),
        ("CHEM 312 / 312L", "CHEM312"),
        ("CHEM490", "CHEM490"),
        ("chem 490", "CHEM490"),
        ("CHEM-490", "CHEM490"),
        ("CHEM410", "CHEM410"),
        ("CHEM 410", "CHEM410"),
        ("PCHEM1", "CHEM410"),
        ("CHEM411", "CHEM411"),
        ("CHEM 411", "CHEM411"),
        ("PCHEM2", "CHEM411"),
    ],
)
def test_alias_normalization_and_validation(raw_id: str, expected: str) -> None:
    assert provider.validate_course_id(raw_id) == expected
    profile = provider.get_course_profile(raw_id)
    assert profile["course_id"] == expected


@pytest.mark.parametrize("bad_id", ["", "   ", "CHEM999", "BIO101", "DLPNO"])
def test_unknown_course_fails_closed(bad_id: str) -> None:
    with pytest.raises(ValueError, match="Unknown or unsupported"):
        provider.validate_course_id(bad_id)
    with pytest.raises(KeyError):
        provider.get_course_profile(bad_id)
    with pytest.raises(KeyError):
        provider.get_course_pathway(bad_id)
    with pytest.raises(KeyError):
        provider.get_course_milestones(bad_id)


def test_all_five_profiles_pathways_milestones_and_guides() -> None:
    for cid in provider.get_allowed_course_ids():
        profile = provider.get_course_profile(cid)
        pathway = provider.get_course_pathway(cid)
        milestones = provider.get_course_milestones(cid)

        assert profile["course_id"] == cid
        assert profile["institution"] == "Cumberland University"
        assert profile["handoff_contract"]["course_id"] == cid
        assert profile["handoff_contract"]["dlpno_allowed"] is False

        assert pathway["course_id"] == cid
        assert pathway["schema_version"] == "cochem.course-provider/1"
        assert pathway["profile"]["course_id"] == cid
        assert len(pathway["modules"]) >= 4
        assert pathway["modules"] == pathway["steps"]
        assert len(milestones) >= 4
        assert isinstance(pathway["guide_markdown"], str)
        assert len(pathway["guide_markdown"].strip()) > 300


def test_chem311_chem312_chem490_chem410_chem411_authoritative_content() -> None:
    # CHEM311 (Modules M0-M5)
    p311 = provider.get_course_pathway("CHEM311")
    m311_ids = [m["id"] for m in p311["modules"]]
    assert m311_ids == ["M0", "M1", "M2", "M3", "M4", "M5"]
    g311 = p311["guide_markdown"]
    for token in (
        "ETKDGv3",
        "GFN2-xTB",
        'CREST 3.0.2',
        '--legacy --xnam "$(which xtb)" --nocross',
        "RHF/def2-svp",
        "IsotopologueSpectroscopyEngine",
        "A_e_MHz",
        "inertial_defect_amu_A2",
        "cartesian_hessian",
        "spcat_runner.py",
        "classroom50",
    ):
        assert token in g311, f"CHEM311 guide missing required token: {token}"

    # CHEM312 (Milestones M1-M4)
    p312 = provider.get_course_pathway("CHEM312L")
    assert p312["course_id"] == "CHEM312"
    assert [m["milestone_id"] for m in p312["milestones"]] == ["M1", "M2", "M3", "M4"]
    g312 = p312["guide_markdown"]
    for token in (
        "kk_atr_correct.py",
        "fermi_deperturb.py",
        "vdw_titration_diff.py",
        "gvpt2_shard_runner.py",
        "cochem-kinetic",
        "cochem-scribe",
        "kraitchman_rs.py",
        "spcat_runner.py",
        "fact_ledger.py",
        "student/handoff.py",
        "cochem_workstation_job_runner",
        '--legacy --xnam "$(which xtb)" --nocross',
    ):
        assert token in g312, f"CHEM312 guide missing required token: {token}"

    # CHEM490 (Weeks W1-W16, ORCA 7.0.0 PZ81 revDSD-PBEP86-D4/2021 + VPT2/DVR & canonical CCSD(T))
    p490 = provider.get_course_pathway("CHEM 490")
    assert p490["course_id"] == "CHEM490"
    assert p490["profile"]["handoff_contract"]["dlpno_allowed"] is False
    assert p490["profile"]["handoff_contract"]["pi_preflight_approval_required"] is True
    assert "DLPNO local approximations excluded" in (
        p490["profile"]["handoff_contract"]["canonical_coupled_cluster_policy"]
    )
    assert "DLPNOExclusionFirewall" not in json.dumps(p490["profile"])
    g490 = p490["guide_markdown"]
    for token in (
        "revDSD-PBEP86-D4/2021",
        "B3LYP-D4",
        "VPT2",
        "NumFreq",
        "analytic MP2 Hessians",
        "cochem_workstation_job_runner",
        "CCSD(T)",
        "EXIT 408",
        "TOPOS",
        "TORQ",
        "BENCH",
        "GEOM",
        "SPYFY",
        "SURF",
        "SCRIBE",
        "FactLedger",
    ):
        assert token in g490, f"CHEM490 guide missing required token: {token}"

    # CHEM410 & CHEM411 (CoChem-LABS demonstrators on local WSL2)
    for cid in ("CHEM410", "CHEM411"):
        pw = provider.get_course_pathway(cid)
        assert "CoChem-LABS" in pw["profile"]["engines"]
        assert "CoChem-LABS" in pw["guide_markdown"]


def test_cli_all_subcommands_json_and_text(capsys: pytest.CaptureFixture[str]) -> None:
    # info --json
    assert cli.main(["info", "--json"]) == 0
    info_data = json.loads(capsys.readouterr().out)
    assert info_data["distribution"] == "cochem-cure"
    assert info_data["version"] == "5.0.0"

    # info (human-readable)
    assert cli.main(["info"]) == 0
    assert "cochem-cure 5.0.0" in capsys.readouterr().out

    # list-courses --json
    assert cli.main(["list-courses", "--json"]) == 0
    listed = json.loads(capsys.readouterr().out)
    assert [c["course_id"] for c in listed] == [
        "CHEM311",
        "CHEM312",
        "CHEM490",
        "CHEM410",
        "CHEM411",
    ]

    # list-courses (human-readable)
    assert cli.main(["list-courses"]) == 0
    assert "CHEM311" in capsys.readouterr().out

    # show-course (alias CHEM312L -> CHEM312)
    assert cli.main(["show-course", "CHEM312L", "--json"]) == 0
    shown = json.loads(capsys.readouterr().out)
    assert shown["course_id"] == "CHEM312"

    # pathway --json
    assert cli.main(["pathway", "CHEM490", "--json"]) == 0
    pw_data = json.loads(capsys.readouterr().out)
    assert pw_data["course_id"] == "CHEM490"
    assert "revDSD-PBEP86-D4/2021" in pw_data["guide_markdown"]

    # milestones --json
    assert cli.main(["milestones", "CHEM 311", "--json"]) == 0
    ms_data = json.loads(capsys.readouterr().out)
    assert [m["milestone_id"] for m in ms_data] == ["M0", "M1", "M2", "M3", "M4", "M5"]

    # guide --json & plain text
    assert cli.main(["guide", "CHEM311", "--json"]) == 0
    guide_json = json.loads(capsys.readouterr().out)
    assert guide_json["guide_filename"] == "CHEM311_STEP_BY_STEP_GUIDE.md"
    assert "CoChem-QUEST" in guide_json["guide_markdown"]

    assert cli.main(["guide", "CHEM311"]) == 0
    assert "CHEM 311" in capsys.readouterr().out

    # validate-course-id valid & invalid
    assert cli.main(["validate-course-id", "CHEM 312L", "--json"]) == 0
    val_ok = json.loads(capsys.readouterr().out)
    assert val_ok == {"valid": True, "input": "CHEM 312L", "course_id": "CHEM312"}

    assert cli.main(["validate-course-id", "CHEM 312L"]) == 0
    assert capsys.readouterr().out.strip() == "CHEM312"

    assert cli.main(["validate-course-id", "CHEM999", "--json"]) == 1
    val_bad = json.loads(capsys.readouterr().out)
    assert val_bad["valid"] is False
    assert val_bad["course_id"] is None

    # Unknown course fails closed for show-course, pathway, milestones, guide
    for subcmd in ("show-course", "pathway", "milestones", "guide"):
        assert cli.main([subcmd, "UNKNOWN_COURSE"]) == 1
        err_out = capsys.readouterr().err
        assert "Unknown CoChem-CURE course_id" in err_out


def test_pyproject_metadata_pure_stdlib_and_entry_points() -> None:
    pyproject_path = REPO_ROOT / "pyproject.toml"
    data = tomllib.loads(pyproject_path.read_text(encoding="utf-8"))

    assert data["build-system"]["build-backend"] == "setuptools.build_meta"
    project = data["project"]
    assert project["name"] == "cochem-cure"
    assert project["version"] == "5.0.0"
    assert project["requires-python"] == ">=3.10"
    assert project["dependencies"] == []
    assert project["scripts"]["cochem-cure"] == "cochem_cure.cli:main"
    assert (
        project["entry-points"]["cochem.course_providers"]["cure"]
        == "cochem_cure.provider:cure_provider"
    )
    assert "cochem_cure" in data["tool"]["setuptools"]["packages"]
    pkg_data = data["tool"]["setuptools"]["package-data"]["cochem_cure"]
    assert "profiles/*.json" in pkg_data
    assert "guides/*.md" in pkg_data
