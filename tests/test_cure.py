import logging
logger = logging.getLogger(__name__)
import os
import json
import pytest
from pathlib import Path

from cochem_cure_main import CUREOrchestrator
from cochem_cure_eval import CURETelemetryAuditor
from cochem_cure_spec import CUREMicrowavePredictor
from cochem_cure_config import get_cure_config

def test_cure_orchestrator_init() -> None:
    orchestrator = CUREOrchestrator()
    orchestrator.initialize()
    assert orchestrator.is_initialized is True

def test_cure_orchestrator_analysis(tmp_path) -> None:
    orchestrator = CUREOrchestrator()
    orchestrator.initialize()
    target_repo = tmp_path / "Student_Group_1"
    target_repo.mkdir()
    
    res = orchestrator.run_analysis(str(target_repo))
    assert res["status"] == "COMPLETED"
    assert "stages_completed" in res

def test_cure_orchestrator_report(tmp_path) -> None:
    orchestrator = CUREOrchestrator()
    orchestrator.initialize()
    rep_file = orchestrator.generate_report(str(tmp_path))
    assert Path(rep_file).exists()

def test_cure_telemetry_auditor(tmp_path) -> None:
    auditor = CURETelemetryAuditor(group_id="Group 1", workspace_root=str(tmp_path))
    auditor._parse_git_history()
    auditor._analyze_ast_complexity()
    auditor._calculate_ici()
    assert len(auditor.telemetry_data) > 0

def test_cure_microwave_predictor(tmp_path) -> None:
    group_dir = tmp_path / "group_1"
    iso_dir = group_dir / "02_Isomer_Discovery"
    iso_dir.mkdir(parents=True)
    xyz_file = iso_dir / "global_min.xyz"
    xyz_file.write_text("3\nWater\nO 0.0 0.0 0.0\nH 0.0 0.757 0.586\nH 0.0 -0.757 0.586\n")
    
    manifest = group_dir / "group_manifest.json"
    manifest.write_text(json.dumps({"role_assignments": {"Student_A": "Spectroscopic Analyst"}}))
    
    predictor = CUREMicrowavePredictor(group_id="Group 1", workspace_root=str(tmp_path))
    assert predictor.input_xyz.exists()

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
    if not HAS_QUANTUM:
        pytest.skip("PySCF and ASE required for quantum radical calculations")
    sim = PhotolysisSimulator()
    try:
        res = sim.evaluate_radical_spin(None)
        assert "s2_value" in res
        assert "spin_contamination_warning" in res
    except ValueError:
        pass

def test_cure_group_manager_and_verifier(tmp_path) -> None:
    from cochem_cure_group_manager import CUREGroupManager
    from cochem_cure_lab_verifier import LabSubmissionVerifier

    mgr = CUREGroupManager(group_id="Group 1", group_dir=tmp_path)
    members = [{"student_id": "U123", "github_handle": "stu1", "role": "Lead Computational Architect"}]
    man_path = mgr.create_manifest(members)
    val = mgr.validate_manifest(man_path)
    assert val["is_valid"] is True

    verifier = LabSubmissionVerifier()
    artifact = tmp_path / "art.txt"
    artifact.write_text("test data")
    payload = verifier.generate_submission_payload("U123", artifact, {"score": 95})
    sub_file = tmp_path / "sub.json"
    sub_file.write_text(json.dumps(payload))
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


