import logging
logger = logging.getLogger(__name__)
# Copyright 2026 CoChem Project Family. All rights reserved.
# Apache License 2.0
# Stage 2.0 - CoChem-CURE AST Evasion Auditor

import ast
import json
from pathlib import Path
from typing import Dict, Any, List, Union

FORBIDDEN_FUNCTIONS = {
    "eval", "exec", "__import__", "getattr", "setattr", "globals", "locals"
}

FORBIDDEN_MODULES = {
    "importlib", "builtins", "ctypes", "subprocess", "os"
}

QUANTUM_PATTERNS = {
    "Mole", "gto", "scf", "RHF", "UHF", "pyscf", "ase", "read", "Atoms"
}

class ASTEvasionAuditor(ast.NodeVisitor):
    """
    AST tree parser inspecting student scripts for obfuscated imports,
    dynamic execution, anti-tamper overrides, and verifying genuine quantum engine calls.
    """
    def __init__(self) -> None:
        self.flags: List[str] = []
        self.quantum_calls_found: List[str] = []
        self.node_count: int = 0
        self.has_evasion: bool = False

    def visit(self, node) -> Any:
        self.node_count += 1
        super().visit(node)

    def visit_Name(self, node: ast.Name) -> Any:
        if node.id == "__builtins__":
            self.flags.append("Forbidden access to __builtins__")
            self.has_evasion = True
        self.generic_visit(node)

    def visit_Call(self, node: ast.Call) -> Any:
        func_name = ""
        if isinstance(node.func, ast.Name):
            func_name = node.func.id
        elif isinstance(node.func, ast.Attribute):
            func_name = node.func.attr

        if func_name in FORBIDDEN_FUNCTIONS:
            self.flags.append(f"Forbidden dynamic call detected: '{func_name}'")
            self.has_evasion = True

        if func_name in QUANTUM_PATTERNS:
            self.quantum_calls_found.append(func_name)

        self.generic_visit(node)

    def visit_Import(self, node: ast.Import) -> Any:
        for alias in node.names:
            if alias.name in FORBIDDEN_MODULES:
                self.flags.append(f"Forbidden module import: '{alias.name}'")
                self.has_evasion = True
            if any(q in alias.name for q in ["pyscf", "ase", "rdkit"]):
                self.quantum_calls_found.append(alias.name)
        self.generic_visit(node)

    def visit_ImportFrom(self, node: ast.ImportFrom) -> Any:
        if node.module in FORBIDDEN_MODULES:
            self.flags.append(f"Forbidden module import: '{node.module}'")
            self.has_evasion = True
        if node.module and any(q in node.module for q in ["pyscf", "ase", "rdkit"]):
            self.quantum_calls_found.append(node.module)
        self.generic_visit(node)

    def visit_Attribute(self, node: ast.Attribute) -> Any:
        if node.attr in QUANTUM_PATTERNS:
            self.quantum_calls_found.append(node.attr)
        self.generic_visit(node)

def audit_source(source_code: str) -> Dict[str, Any]:
    """
    Audits Python source code string for AST evasion patterns and quantum engine usage.
    """
    try:
        tree = ast.parse(source_code)
    except SyntaxError as e:
        return {
            "is_evasive": True,
            "flags": [f"SyntaxError: {str(e)}"],
            "quantum_calls_verified": False,
            "ast_node_count": 0,
            "quantum_calls_found": []
        }

    auditor = ASTEvasionAuditor()
    auditor.visit(tree)
    quantum_verified = len(auditor.quantum_calls_found) > 0

    return {
        "is_evasive": auditor.has_evasion,
        "flags": auditor.flags,
        "quantum_calls_verified": quantum_verified,
        "ast_node_count": auditor.node_count,
        "quantum_calls_found": list(set(auditor.quantum_calls_found))
    }

def audit_file(file_path: Union[str, Path]) -> Dict[str, Any]:
    """
    Reads and audits a Python script or Jupyter Notebook (.ipynb) file.
    """
    path = Path(file_path)
    if not path.exists():
        return {
            "is_evasive": False,
            "flags": [f"File not found: {file_path}"],
            "quantum_calls_verified": False,
            "ast_node_count": 0,
            "quantum_calls_found": []
        }

    if path.suffix == ".ipynb":
        try:
            with open(path, "r", encoding="utf-8") as f:
                data = json.loads(f.read())
            code_lines = []
            for cell in data.get("cells", []):
                if cell.get("cell_type") == "code":
                    src = cell.get("source", [])
                    code_lines.append("".join(src) if isinstance(src, list) else src)
            source_code = "\n".join(code_lines)
        except Exception as e:
            return {
                "is_evasive": True,
                "flags": [f"Failed to parse notebook JSON: {str(e)}"],
                "quantum_calls_verified": False,
                "ast_node_count": 0,
                "quantum_calls_found": []
            }
    else:
        with open(path, "r", encoding="utf-8") as f:
            source_code = f.read()

    return audit_source(source_code)
