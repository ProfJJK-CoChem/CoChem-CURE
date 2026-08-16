import logging
logger = logging.getLogger(__name__)
# Copyright 2026 CoChem Project Family. All rights reserved.
# Apache License 2.0
# Stage 2.0 - CoChem-CURE Integrity & Telemetry Reporter (Suggestion 24)

import json
from pathlib import Path
from typing import Dict, Any, List, Union
from pydantic import BaseModel, Field

class CERForm(BaseModel):
    claim: str = Field(min_length=10)
    evidence: str = Field(min_length=10)
    reasoning: str = Field(min_length=10)

class CUREReporter:
    """
    Aggregates AST evasion flags, git collusion alerts, peer evaluation matrices,
    and ICI metrics into instructor dashboard reports.
    """
    def __init__(self, group_id: str = "Group 1") -> None:
        self.group_id = group_id

    def validate_cer_gateway(self, cer_json: str) -> bool:
        """CER (Claim, Evidence, Reasoning) Gateway validation before PDF export."""
        try:
            form = CERForm.model_validate_json(cer_json)
            logger.info("CER Gateway passed. PDF export permitted.")
            return True
        except Exception as e:
            logger.error(f"CER Gateway failed validation: {e}")
            raise ValueError("Student must pass CER Gateway before PDF export.")

    def generate_dashboard_report(
        self,
        ast_audit_results: dict = None,
        git_collusion_results: dict = None,
        ici_results: dict = None,
        lab_verifier_results: Dict[str, Any] = None,
        output_dir: Union[str, Path] = "."
    ) -> Dict[str, Path]:
        """
        Combines audit findings into JSON and HTML instructor reports.
        """
        if ast_audit_results is None:
            ast_audit_results = {}
        if git_collusion_results is None:
            git_collusion_results = {}
        if ici_results is None:
            ici_results = {}
        if lab_verifier_results is None:
            lab_verifier_results = {}

        out_dir = Path(output_dir)
        out_dir.mkdir(parents=True, exist_ok=True)

        report_data = {
            "group_id": self.group_id,
            "ast_audit": ast_audit_results,
            "git_collusion": git_collusion_results,
            "ici_scores": ici_results,
            "lab_verifier": lab_verifier_results,
            "integrity_summary": {
                "evasion_detected": ast_audit_results.get("is_evasive", False),
                "collusion_detected": len(git_collusion_results.get("collusion_flags", [])) > 0,
                "free_riders_detected": any(v.get("is_free_rider", False) for v in ici_results.values()) if isinstance(ici_results, dict) else False,
                "submission_verified": lab_verifier_results.get("is_valid", False)
            }
        }

        # Write JSON report
        json_path = out_dir / f"integrity_report_{self.group_id}.json"
        with open(json_path, "w", encoding="utf-8") as f:
            json.dump(report_data, f, indent=2)

        # Write HTML dashboard report
        html_path = out_dir / f"integrity_dashboard_{self.group_id}.html"
        html_content = f"""<!DOCTYPE html>
<html>
<head>
    <meta charset="utf-8"/>
    <title>CURE Integrity Dashboard - {self.group_id}</title>
    <style>
        body {{ font-family: sans-serif; margin: 20px; background-color: #f8fafc; color: #1e293b; }}
        .card {{ background: white; padding: 20px; border-radius: 8px; box-shadow: 0 1px 3px rgba(0,0,0,0.1); margin-bottom: 20px; }}
        h1 {{ color: #0f172a; }}
        h2 {{ color: #334155; border-bottom: 2px solid #e2e8f0; padding-bottom: 8px; }}
        .flag {{ color: #dc2626; font-weight: bold; }}
        .pass {{ color: #16a34a; font-weight: bold; }}
        table {{ width: 100%; border-collapse: collapse; margin-top: 10px; }}
        th, td {{ padding: 8px 12px; border: 1px solid #cbd5e1; text-align: left; }}
        th {{ background-color: #f1f5f9; }}
    </style>
</head>
<body>
    <h1>🛡️ CURE Academic Integrity & Telemetry Dashboard</h1>
    <div class="card">
        <h2>Group: {self.group_id}</h2>
        <p><b>AST Evasion Status:</b> <span class="{ 'flag' if report_data['integrity_summary']['evasion_detected'] else 'pass' }">{ 'EVASION DETECTED' if report_data['integrity_summary']['evasion_detected'] else 'CLEAN' }</span></p>
        <p><b>Git Collusion Status:</b> <span class="{ 'flag' if report_data['integrity_summary']['collusion_detected'] else 'pass' }">{ 'COLLUSION DETECTED' if report_data['integrity_summary']['collusion_detected'] else 'CLEAN' }</span></p>
        <p><b>Free Riders Status:</b> <span class="{ 'flag' if report_data['integrity_summary']['free_riders_detected'] else 'pass' }">{ 'FREE RIDERS FLAGGED' if report_data['integrity_summary']['free_riders_detected'] else 'ALL ICI SCORES NORMAL' }</span></p>
        <p><b>Submission Verification:</b> <span class="{ 'pass' if report_data['integrity_summary']['submission_verified'] else 'flag' }">{ 'VERIFIED' if report_data['integrity_summary']['submission_verified'] else 'UNVERIFIED / SHA MISMATCH' }</span></p>
    </div>
</body>
</html>
"""
        with open(html_path, "w", encoding="utf-8") as f:
            f.write(html_content)

        return {"json": json_path, "html": html_path}
