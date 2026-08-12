import logging
logger = logging.getLogger(__name__)
# Copyright 2026 CoChem Project Family. All rights reserved.
# Apache License 2.0
# Stage 2.0 - CoChem-CURE Group Workspace Manager & Manifest Validator (Suggestion 25)

import json
from pathlib import Path
from typing import Dict, Any, List, Union, Optional

VALID_ROLES = {
    "Lead Computational Architect",
    "Spectroscopic Analyst",
    "Quantum Chemist",
    "Project Manager",
    "Peer Review Coordinator"
}

class CUREGroupManager:
    """
    Manages group project workspaces and validates group_manifest.json mapping
    student GitHub handles to project roles and micro-silos.
    """
    def __init__(self, group_id: str = "Group 1", group_dir: Optional[Union[str, Path]] = None) -> None:
        self.group_id = group_id
        self.group_dir = Path(group_dir) if group_dir else Path(f"/workspace/{group_id}")

    def create_manifest(self, members: List[Dict[str, str]], output_path: Optional[Union[str, Path]] = None) -> Path:
        """
        Creates a new group_manifest.json file given a list of member dicts:
        [{"student_id": "U12345", "github_handle": "user1", "role": "Lead Computational Architect"}]
        """
        target = Path(output_path) if output_path else self.group_dir / "group_manifest.json"
        target.parent.mkdir(parents=True, exist_ok=True)

        role_assignments = {}
        student_roles = {}
        for m in members:
            sid = m.get("student_id", "")
            gh = m.get("github_handle", sid)
            role = m.get("role", "Quantum Chemist")
            student_roles[gh] = role
            role_assignments[role] = gh

        data = {
            "group_id": self.group_id,
            "members": members,
            "role_assignments": role_assignments,
            "student_roles": student_roles
        }

        with open(target, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)

        return target

    def validate_manifest(self, manifest_path: Union[str, Path]) -> Dict[str, Any]:
        """
        Validates group_manifest.json schema and required role assignments.
        """
        path = Path(manifest_path)
        if not path.exists():
            return {"is_valid": False, "errors": [f"Manifest file {manifest_path} does not exist."]}

        try:
            with open(path, "r", encoding="utf-8") as f:
                data = json.loads(f.read())
        except Exception as e:
            return {"is_valid": False, "errors": [f"JSON parse error: {str(e)}"]}

        errors = []
        if "group_id" not in data:
            errors.append("Missing required field 'group_id'")

        roles = data.get("role_assignments", {})
        if not isinstance(roles, dict) or len(roles) == 0:
            errors.append("Missing or empty 'role_assignments'")

        if "Lead Computational Architect" not in roles:
            errors.append("Missing mandatory role assignment: 'Lead Computational Architect'")

        return {
            "is_valid": len(errors) == 0,
            "errors": errors,
            "manifest_data": data
        }
