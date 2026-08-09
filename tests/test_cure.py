import os
import json
import pytest
from pathlib import Path

from cochem_cure_main import CUREOrchestrator
from cochem_cure_eval import CURETelemetryAuditor
from cochem_cure_spec import CUREMicrowavePredictor
from cochem_cure_config import get_cure_config

def test_cure_orchestrator_init():
    orchestrator = CUREOrchestrator()
    orchestrator.initialize()
    assert orchestrator.is_initialized is True

def test_cure_orchestrator_analysis(tmp_path):
    orchestrator = CUREOrchestrator()
    orchestrator.initialize()
    target_repo = tmp_path / "Student_Group_1"
    target_repo.mkdir()
    
    res = orchestrator.run_analysis(str(target_repo))
    assert res["status"] == "COMPLETED"
    assert "stages_completed" in res

def test_cure_orchestrator_report(tmp_path):
    orchestrator = CUREOrchestrator()
    orchestrator.initialize()
    rep_file = orchestrator.generate_report(str(tmp_path))
    assert Path(rep_file).exists()

def test_cure_telemetry_auditor(tmp_path):
    auditor = CURETelemetryAuditor(group_id="Group 1", workspace_root=str(tmp_path))
    auditor._parse_git_history()
    auditor._analyze_ast_complexity()
    auditor._calculate_ici()
    assert len(auditor.telemetry_data) > 0

def test_cure_microwave_predictor(tmp_path):
    group_dir = tmp_path / "group_1"
    iso_dir = group_dir / "02_Isomer_Discovery"
    iso_dir.mkdir(parents=True)
    xyz_file = iso_dir / "global_min.xyz"
    xyz_file.write_text("3\nWater\nO 0.0 0.0 0.0\nH 0.0 0.757 0.586\nH 0.0 -0.757 0.586\n")
    
    manifest = group_dir / "group_manifest.json"
    manifest.write_text(json.dumps({"role_assignments": {"Student_A": "Spectroscopic Analyst"}}))
    
    predictor = CUREMicrowavePredictor(group_id="Group 1", workspace_root=str(tmp_path))
    assert predictor.input_xyz.exists()
