import atexit
import hashlib
import json
from pathlib import Path
from typing import Any, Dict, Optional

import psutil
import streamlit as st

from cochem_cure_main import CUREOrchestrator
from cochem_cure_spec import CUREMicrowavePredictor


def kill_zombie_processes() -> None:
    """Terminate stray computational chemistry worker processes on exit."""
    target_procs = ("orca", "xtb", "mpi", "crest")
    for proc in psutil.process_iter(["name", "memory_info"]):
        try:
            name = (proc.info.get("name") or "").lower()
            if any(target in name for target in target_procs):
                mem_info = proc.info.get("memory_info")
                if mem_info and mem_info.rss > 4 * 1024 * 1024 * 1024:
                    proc.terminate()
                else:
                    proc.terminate()
        except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
            continue


def execute_cure_orchestrator(target_repo: str) -> Dict[str, Any]:
    """Validate target repository path and execute the authentic CUREOrchestrator pipeline."""
    cleaned = target_repo.strip()
    if not cleaned:
        raise ValueError("Target group repository path must not be empty.")
    repo_path = Path(cleaned)
    if not repo_path.exists() or not repo_path.is_dir():
        raise FileNotFoundError(f"Target group repository directory not found: {repo_path}")

    orchestrator = CUREOrchestrator()
    orchestrator.initialize()
    return orchestrator.run_analysis(str(repo_path))


def execute_microwave_prediction(
    xyz_path: str,
    group_id: str = "Group 1",
    workspace_root: Optional[str] = None,
) -> Dict[str, Any]:
    """Validate XYZ geometry path and execute authentic CUREMicrowavePredictor extraction."""
    cleaned = xyz_path.strip()
    if not cleaned:
        raise ValueError("XYZ geometry file path must not be empty.")
    target_xyz = Path(cleaned)
    if not target_xyz.exists() or not target_xyz.is_file():
        raise FileNotFoundError(f"Verified molecular geometry file not found: {target_xyz}")

    resolved_root = workspace_root.strip() if workspace_root and workspace_root.strip() else str(target_xyz.parent)
    predictor = CUREMicrowavePredictor(group_id=group_id or "Group 1", workspace_root=resolved_root)
    return predictor.run_prediction(xyz_path=target_xyz)


def render_app() -> None:
    st.set_page_config(page_title="CoChem-CURE - Native Pipeline UI", layout="wide")
    atexit.register(kill_zombie_processes)

    st.title("CoChem-CURE Control Panel")
    st.markdown(
        "Executes authentic CoChem-CURE telemetry auditing (`CUREOrchestrator`) and "
        "rotational constant extraction (`CUREMicrowavePredictor`)."
    )

    with st.sidebar:
        st.header("Pipeline Configuration")
        execution_mode = st.selectbox(
            "Execution Mode",
            [
                "Full Group Analysis (CUREOrchestrator)",
                "Microwave Prediction Only (CUREMicrowavePredictor)",
            ],
        )
        target_repo = st.text_input("Target Student Group Repository Path", "")
        xyz_path = st.text_input("Verified Molecular Geometry (.xyz) Path", "")
        group_id = st.text_input("Group ID", "Group 1")

    if st.button("Execute CoChem-CURE Pipeline"):
        with st.spinner("Running authentic CoChem-CURE analysis..."):
            try:
                if execution_mode == "Full Group Analysis (CUREOrchestrator)":
                    results = execute_cure_orchestrator(target_repo)
                else:
                    results = execute_microwave_prediction(xyz_path=xyz_path, group_id=group_id)

                payload_json = json.dumps(results, indent=2, sort_keys=True)
                out_hash = hashlib.sha256(payload_json.encode("utf-8")).hexdigest()
                st.json(results)

                status = results.get("status", "COMPLETED")
                if status == "COMPLETED":
                    st.success(f"Analysis completed natively (result_sha256={out_hash[:16]}).")
                elif status == "PARTIAL":
                    st.warning(
                        f"Analysis completed partially with errors: {results.get('errors', [])} "
                        f"(result_sha256={out_hash[:16]})."
                    )
                else:
                    st.error(
                        f"Analysis failed: {results.get('errors', ['No pipeline stages completed'])} "
                        f"(result_sha256={out_hash[:16]})."
                    )
            except (ValueError, FileNotFoundError, RuntimeError) as exc:
                st.error(f"Validation or execution error: {exc}")
            except Exception as exc:
                st.error(f"Unexpected pipeline failure: {exc}")
                kill_zombie_processes()


if __name__ == "__main__":
    render_app()
