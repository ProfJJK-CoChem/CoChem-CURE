import logging
logger = logging.getLogger(__name__)
# Copyright 2026 CoChem Project Family. All rights reserved.
# Apache License 2.0
# Stage 2.0 - CoChem-CURE Cryptographic Lab Submission Verifier (Suggestion 26)

import hashlib
import hmac
import json
import os
from pathlib import Path
from typing import Any, Dict, Optional, Union


class LabSubmissionVerifier:
    """
    Verifies HMAC-SHA256 cryptographic signatures and SHA-256 hashes of student lab submissions
    against local execution logs and expected artifacts.
    """

    ENV_KEY_NAME = "COCHEM_CURE_SIGNING_KEY"

    def __init__(self, secret_key: Optional[str] = None) -> None:
        resolved_key = secret_key if secret_key is not None else os.environ.get(self.ENV_KEY_NAME)
        if not isinstance(resolved_key, str) or not resolved_key.strip():
            raise ValueError(
                f"Signing key is required: pass secret_key explicitly or set {self.ENV_KEY_NAME}."
            )
        self._key_bytes = resolved_key.encode("utf-8")

    def _sign_payload_body(self, payload_body: Dict[str, Any]) -> str:
        """Computes canonical HMAC-SHA256 hex digest for the submission payload body."""
        canonical_payload_bytes = json.dumps(
            payload_body, sort_keys=True, separators=(",", ":")
        ).encode("utf-8")
        return hmac.new(self._key_bytes, canonical_payload_bytes, hashlib.sha256).hexdigest()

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

    def generate_submission_payload(
        self, student_id: str, artifact_path: Union[str, Path], metadata: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Generates an HMAC-SHA256 signed submission payload."""
        art_hash = self.compute_file_hash(artifact_path)
        payload_body: Dict[str, Any] = {
            "student_id": student_id,
            "artifact_hash": art_hash,
            "metadata": metadata,
        }
        sig = self._sign_payload_body(payload_body)
        return {**payload_body, "signature": sig}

    def verify_submission(self, submission_file: Union[str, Path]) -> Dict[str, Any]:
        """
        Verifies submission JSON payload HMAC-SHA256 signature and format.
        Fails closed when file is missing, malformed, unsigned, or signature does not match.
        """
        path = Path(submission_file)
        if not path.exists():
            return {"is_valid": False, "reason": f"File {submission_file} does not exist"}

        try:
            with open(path, "r", encoding="utf-8") as f:
                data = json.loads(f.read())
        except Exception as e:
            return {"is_valid": False, "reason": f"Invalid JSON format: {str(e)}"}

        if not isinstance(data, dict):
            return {"is_valid": False, "reason": "Submission payload must be a JSON object"}

        sig = data.get("signature")
        if not isinstance(sig, str) or not sig.strip():
            return {"is_valid": False, "reason": "Missing cryptographic signature in submission payload"}

        payload_body = {
            "student_id": data.get("student_id"),
            "artifact_hash": data.get("artifact_hash"),
            "metadata": data.get("metadata", {}),
        }
        expected_sig = self._sign_payload_body(payload_body)

        if not hmac.compare_digest(sig, expected_sig):
            return {"is_valid": False, "reason": "Cryptographic signature mismatch - potential tampering detected"}

        return {
            "is_valid": True,
            "student_id": data.get("student_id"),
            "artifact_hash": data.get("artifact_hash"),
        }
