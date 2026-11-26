import logging
logger = logging.getLogger(__name__)
import os
import json
import subprocess
import pytest
from pathlib import Path

from cochem_cure_main import CUREOrchestrator
from cochem_cure_eval import CURETelemetryAuditor
from cochem_cure_spec import CUREMicrowavePredictor
from cochem_cure_config import get_cure_config


def _init_authentic_group_repo(group_dir: Path) -> None:
    """Create a real git repository with an authentic commit, manifest, and water XYZ geometry."""
    group_dir.mkdir(parents=True, exist_ok=True)
    iso_dir = group_dir / "02_Isomer_Discovery"
    iso_dir.mkdir(parents=True, exist_ok=True)
    xyz_file = iso_dir / "global_min.xyz"
    xyz_file.write_text(
        "3\nWater\nO 0.0 0.0 0.0\nH 0.0 0.757 0.586\nH 0.0 -0.757 0.586\n",
        encoding="utf-8",
    )
    manifest = group_dir / "group_manifest.json"
    manifest.write_text(
        json.dumps(
            {
                "role_assignments": {
                    "Lead Computational Architect": "Contributor_One",
                    "Spectroscopic Analyst": "Contributor_Two",
                }
            }
        ),
        encoding="utf-8",
    )
    subprocess.run(["git", "init"], cwd=group_dir, check=True, capture_output=True, text=True)
    subprocess.run(["git", "config", "user.name", "Contributor_One"], cwd=group_dir, check=True, capture_output=True, text=True)
    subprocess.run(["git", "config", "user.email", "contrib1@example.edu"], cwd=group_dir, check=True, capture_output=True, text=True)
    subprocess.run(["git", "add", "group_manifest.json", "02_Isomer_Discovery/global_min.xyz"], cwd=group_dir, check=True, capture_output=True, text=True)
    subprocess.run(["git", "commit", "-m", "Initial verified geometry and manifest"], cwd=group_dir, check=True, capture_output=True, text=True)


def test_cure_orchestrator_init() -> None:
    orchestrator = CUREOrchestrator()
    orchestrator.initialize()
    assert orchestrator.is_initialized is True

def test_cure_orchestrator_analysis(tmp_path) -> None:
    orchestrator = CUREOrchestrator()
    orchestrator.initialize()
    target_repo = tmp_path / "student_group_1"
    _init_authentic_group_repo(target_repo)

    res = orchestrator.run_analysis(str(target_repo))
    assert res["status"] == "COMPLETED"
    assert "07_Telemetry_Audit" in res["stages_completed"]
    assert "05_Microwave_Prediction" in res["stages_completed"]
    mw = res["microwave_prediction"]
    assert mw is not None
    assert mw["A_MHz"] > mw["B_MHz"] > mw["C_MHz"] > 0.0

def test_cure_orchestrator_report(tmp_path) -> None:
    orchestrator = CUREOrchestrator()
    orchestrator.initialize()
    rep_file = orchestrator.generate_report(str(tmp_path))
    assert Path(rep_file).exists()

def test_cure_telemetry_auditor(tmp_path) -> None:
    group_dir = tmp_path / "group_1"
    _init_authentic_group_repo(group_dir)
    auditor = CURETelemetryAuditor(group_id="Group 1", workspace_root=str(tmp_path))
    auditor._parse_git_history()
    auditor._analyze_ast_complexity()
    auditor._calculate_ici()
    assert "Contributor_One" in auditor.telemetry_data
    assert auditor.telemetry_data["Contributor_One"]["commits"] == 1


def test_cure_telemetry_auditor_fails_closed_without_git(tmp_path) -> None:
    auditor = CURETelemetryAuditor(group_id="Group Missing", workspace_root=str(tmp_path))
    assert auditor.members == []
    with pytest.raises(RuntimeError, match="not a valid git repository"):
        auditor._parse_git_history()


def test_cure_microwave_predictor(tmp_path) -> None:
    group_dir = tmp_path / "group_1"
    iso_dir = group_dir / "02_Isomer_Discovery"
    iso_dir.mkdir(parents=True)
    xyz_file = iso_dir / "global_min.xyz"
    xyz_file.write_text("3\nWater\nO 0.0 0.0 0.0\nH 0.0 0.757 0.586\nH 0.0 -0.757 0.586\n", encoding="utf-8")

    manifest = group_dir / "group_manifest.json"
    manifest.write_text(json.dumps({"role_assignments": {"Spectroscopic Analyst": "Contributor_Two"}}), encoding="utf-8")

    predictor = CUREMicrowavePredictor(group_id="Group 1", workspace_root=str(tmp_path))
    assert predictor.input_xyz.exists()
    assert predictor._verify_role_manifest() is True
    pred = predictor.run_prediction()
    assert pred["A_MHz"] > pred["B_MHz"] > pred["C_MHz"] > 0.0


def test_cure_microwave_predictor_fails_closed_without_xyz(tmp_path) -> None:
    predictor = CUREMicrowavePredictor(group_id="Group Empty", workspace_root=str(tmp_path))
    with pytest.raises(FileNotFoundError):
        predictor.run_prediction()

def test_cure_ast_auditor() -> None:
    from cochem_cure_ast_auditor import audit_source
    clean_code = "import pyscf\nfrom pyscf import gto\nmol = gto.Mole()\n"
    evasive_code = "import pyscf\neval('print(123)')\n"
    
    clean_res = audit_source(clean_code)
    assert clean_res["is_evasive"] is False
    assert clean_res["quantum_calls_verified"] is True

    evasive_res = audit_source(evasive_code)
    assert evasive_res["is_evasive"] is True
    assert len(evasive_res["flags"]) > 0

def test_cure_git_parser_and_ici(tmp_path) -> None:
    from cochem_cure_git_parser import GitCollusionParser
    from cochem_cure_ici import ICICalculator
    
    parser = GitCollusionParser()
    res = parser.parse_repository(tmp_path)
    assert res["status"] in ["success", "warning"]

    ici_calc = ICICalculator()
    git_commits = {"Student_A": 10, "Student_B": 1}
    ast_nodes = {"Student_A": 100, "Student_B": 5}
    scores = ici_calc.calculate_ici_scores(git_commits, ast_nodes)
    assert scores["Student_A"]["ici_score"] > scores["Student_B"]["ici_score"]
    assert scores["Student_B"]["is_free_rider"] is True

    csv_path = ici_calc.export_ici_report(scores, tmp_path)
    assert csv_path.exists()

def test_cure_photolysis() -> None:
    from cochem_cure_photolysis import PhotolysisSimulator, HAS_QUANTUM
    sim = PhotolysisSimulator()
    if not HAS_QUANTUM:
        with pytest.raises(RuntimeError, match="PySCF and ASE are required"):
            sim.evaluate_radical_spin(None)
        return
    with pytest.raises(ValueError):
        sim.evaluate_radical_spin(None)

def test_cure_group_manager_and_verifier(tmp_path) -> None:
    from cochem_cure_group_manager import CUREGroupManager
    from cochem_cure_lab_verifier import LabSubmissionVerifier

    mgr = CUREGroupManager(group_id="Group 1", group_dir=tmp_path)
    members = [{"student_id": "U123", "github_handle": "stu1", "role": "Lead Computational Architect"}]
    man_path = mgr.create_manifest(members)
    val = mgr.validate_manifest(man_path)
    assert val["is_valid"] is True

    verifier = LabSubmissionVerifier(secret_key="test-cure-hmac-signing-key-2026")
    artifact = tmp_path / "art.txt"
    artifact.write_text("test data", encoding="utf-8")
    payload = verifier.generate_submission_payload("U123", artifact, {"score": 95})
    sub_file = tmp_path / "sub.json"
    sub_file.write_text(json.dumps(payload), encoding="utf-8")
    v_res = verifier.verify_submission(sub_file)
    assert v_res["is_valid"] is True

def test_cure_reporter(tmp_path) -> None:
    from cochem_cure_reporter import CUREReporter
    reporter = CUREReporter(group_id="Group Test")
    report_paths = reporter.generate_dashboard_report(
        ast_audit_results={"is_evasive": False},
        git_collusion_results={"collusion_flags": []},
        ici_results={},
        lab_verifier_results={"is_valid": True},
        output_dir=tmp_path
    )
    assert report_paths["json"].exists()
    assert report_paths["html"].exists()


def test_cure_sulfur_exact_mass_and_h2s_rotational_constants(tmp_path) -> None:
    import math

    predictor = CUREMicrowavePredictor(group_id="Group H2S", workspace_root=str(tmp_path))
    assert predictor.exact_masses["S"] == pytest.approx(31.97207100, rel=0.0, abs=1e-8)

    # Exact H2S equilibrium geometry: r(S-H) = 1.3356 A, angle(H-S-H) = 92.12 deg
    r_sh = 1.3356
    half_angle_rad = math.radians(92.12 / 2.0)
    y_h = r_sh * math.sin(half_angle_rad)
    z_h = r_sh * math.cos(half_angle_rad)

    xyz_path = tmp_path / "h2s.xyz"
    xyz_path.write_text(
        f"3\nHydrogen Sulfide\n"
        f"S 0.00000000 0.00000000 0.00000000\n"
        f"H 0.00000000 {y_h:.10f} {z_h:.10f}\n"
        f"H 0.00000000 {-y_h:.10f} {z_h:.10f}\n",
        encoding="utf-8",
    )

    pred = predictor.run_prediction(xyz_path=xyz_path)

    m_s = 31.97207100
    m_h = 1.0078250322
    i_z = 2.0 * m_h * (y_h ** 2)
    i_y = (2.0 * m_h * m_s / (m_s + 2.0 * m_h)) * (z_h ** 2)
    i_x = i_y + i_z
    expected_moments = sorted([i_x, i_y, i_z])
    expected_a, expected_b, expected_c = [505379.009 / m for m in expected_moments]

    assert pred["moments_amu_A2"] == pytest.approx(expected_moments, rel=1e-9, abs=1e-9)
    assert pred["A_MHz"] == pytest.approx(expected_a, rel=1e-7, abs=1e-4)
    assert pred["B_MHz"] == pytest.approx(expected_b, rel=1e-7, abs=1e-4)
    assert pred["C_MHz"] == pytest.approx(expected_c, rel=1e-7, abs=1e-4)


def test_cure_lab_verifier_hmac_and_fail_closed(tmp_path) -> None:
    import hashlib
    import hmac
    from cochem_cure_lab_verifier import LabSubmissionVerifier

    env_key = LabSubmissionVerifier.ENV_KEY_NAME
    prior_val = os.environ.pop(env_key, None)
    try:
        with pytest.raises(ValueError, match="Signing key is required"):
            LabSubmissionVerifier()
        with pytest.raises(ValueError, match="Signing key is required"):
            LabSubmissionVerifier(secret_key="   ")

        os.environ[env_key] = "env-configured-hmac-key-2026"
        env_verifier = LabSubmissionVerifier()
        artifact = tmp_path / "sample.dat"
        artifact.write_text("authentic-quantum-output", encoding="utf-8")
        payload = env_verifier.generate_submission_payload("U999", artifact, {"stage": 5})

        canonical = json.dumps(
            {
                "student_id": payload["student_id"],
                "artifact_hash": payload["artifact_hash"],
                "metadata": payload["metadata"],
            },
            sort_keys=True,
            separators=(",", ":"),
        ).encode("utf-8")
        expected_hmac = hmac.new(
            b"env-configured-hmac-key-2026", canonical, hashlib.sha256
        ).hexdigest()
        assert payload["signature"] == expected_hmac

        # Missing signature must fail closed
        unsigned_file = tmp_path / "unsigned.json"
        unsigned_payload = {k: v for k, v in payload.items() if k != "signature"}
        unsigned_file.write_text(json.dumps(unsigned_payload), encoding="utf-8")
        assert env_verifier.verify_submission(unsigned_file)["is_valid"] is False

        # Wrong signature must fail closed
        wrong_sig_file = tmp_path / "wrong_sig.json"
        wrong_sig_file.write_text(
            json.dumps({**payload, "signature": "0" * 64}), encoding="utf-8"
        )
        assert env_verifier.verify_submission(wrong_sig_file)["is_valid"] is False

        # Different verification key must fail closed
        valid_file = tmp_path / "valid.json"
        valid_file.write_text(json.dumps(payload), encoding="utf-8")
        other_verifier = LabSubmissionVerifier(secret_key="different-signing-key-2026")
        assert other_verifier.verify_submission(valid_file)["is_valid"] is False
    finally:
        if prior_val is None:
            os.environ.pop(env_key, None)
        else:
            os.environ[env_key] = prior_val


def test_cure_web_does_not_shell_out_to_pytest() -> None:
    web_path = Path(__file__).resolve().parent.parent / "cochem_cure_web.py"
    source = web_path.read_text(encoding="utf-8")
    assert "pytest" not in source
    assert "subprocess" not in source
    assert "CUREOrchestrator" in source
    assert "CUREMicrowavePredictor" in source

