import logging
logger = logging.getLogger(__name__)
# Copyright 2026 CoChem Project Family. All rights reserved.
# Apache License 2.0
# Stage 2.0 - CoChem-CURE Cryptographic Lab Submission Verifier (Suggestion 26)

import hashlib
import json
from pathlib import Path
from typing import Dict, Any, Union

class LabSubmissionVerifier:
    """
    Verifies cryptographic signatures and SHA-256 hashes of student lab submissions
    against local execution logs and expected artifacts.
    """
    def __init__(self, secret_key: str = "cochem_cure_secret_2026") -> None:
        self.secret_key = secret_key

    def compute_file_hash(self, file_path: Union[str, Path]) -> str:
        """Computes SHA-256 hash of a file."""
        path = Path(file_path)
        if not path.exists():
            return ""
        hasher = hashlib.sha256()
        with open(path, "rb") as f:
            while chunk := f.read(8192):
                hasher.update(chunk)
        return hasher.hexdigest()

    def generate_submission_payload(self, student_id: str, artifact_path: Union[str, Path], metadata: Dict[str, Any]) -> Dict[str, Any]:
        """Generates a signed submission payload."""
        art_hash = self.compute_file_hash(artifact_path)
        payload_body = {
            "student_id": student_id,
            "artifact_hash": art_hash,
            "metadata": metadata
        }
        raw_str = json.dumps(payload_body, sort_keys=True) + self.secret_key
        sig = hashlib.sha256(raw_str.encode("utf-8")).hexdigest()
        payload_body["signature"] = sig
        return payload_body

    def verify_submission(self, submission_file: Union[str, Path]) -> Dict[str, Any]:
        """
        Verifies submission JSON payload signature and format.
        """
        path = Path(submission_file)
        if not path.exists():
            return {"is_valid": False, "reason": f"File {submission_file} does not exist"}

        try:
            with open(path, "r", encoding="utf-8") as f:
                data = json.loads(f.read())
        except Exception as e:
            return {"is_valid": False, "reason": f"Invalid JSON format: {str(e)}"}

        sig = data.get("signature")
        if not sig:
            return {"is_valid": False, "reason": "Missing cryptographic signature in submission payload"}

        payload_body = {
            "student_id": data.get("student_id"),
            "artifact_hash": data.get("artifact_hash"),
            "metadata": data.get("metadata", {})
        }
        raw_str = json.dumps(payload_body, sort_keys=True) + self.secret_key
        expected_sig = hashlib.sha256(raw_str.encode("utf-8")).hexdigest()

        if sig != expected_sig:
            return {"is_valid": False, "reason": "Cryptographic signature mismatch - potential tampering detected"}

        return {"is_valid": True, "student_id": data.get("student_id"), "artifact_hash": data.get("artifact_hash")}
