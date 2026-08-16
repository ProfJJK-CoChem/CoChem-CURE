# Copyright 2026 CoChem Project Family. All rights reserved.
# Apache License 2.0
# Stage 2.0 - CoChem-CURE Photolysis Radical Cleavage Simulator
"""
Simulates laser-induced homolytic radical bond cleavage, running genuine PySCF open-shell UHF
calculations and evaluating spin contamination <S^2> metrics according to Method Matrix v4.
Zero fake/mocked energy or spin contamination returns.
"""

import logging
from pathlib import Path
from typing import Dict, Any, Optional, Tuple
import numpy as np

logger = logging.getLogger(__name__)

try:
    from ase import Atoms
    from pyscf import gto, scf
    HAS_QUANTUM = True
except ImportError:
    HAS_QUANTUM = False

class PhotolysisSimulator:
    """
    Simulates laser-induced homolytic radical bond cleavage, executing PySCF open-shell UHF
    calculations and strictly evaluating spin contamination <S^2> metrics.
    """
    def __init__(self, ideal_s2: float = 2.0, max_s2_threshold: float = 2.2) -> None:
        self.ideal_s2 = ideal_s2
        self.max_s2_threshold = max_s2_threshold

    def cleave_bond(self, atoms: Any, bond_indices: Tuple[int, int], separation: float = 3.0) -> Any:
        """
        Pulls specified atoms apart along their bond vector to simulate photolytic cleavage.
        """
        if not hasattr(atoms, "positions") or not hasattr(atoms, "copy"):
            raise ValueError("Invalid atoms object provided; must have positions and copy() method.")

        cleaved = atoms.copy()
        idx1, idx2 = bond_indices
        pos1 = cleaved.positions[idx1]
        pos2 = cleaved.positions[idx2]
        vec = pos2 - pos1
        dist = float(np.linalg.norm(vec))
        if dist > 0:
            unit_vec = vec / dist
            cleaved.positions[idx2] = pos1 + unit_vec * separation
        return cleaved

    def evaluate_radical_spin(self, atoms: Any, spin_multiplicity: int = 3, basis: str = "sto-3g") -> Dict[str, Any]:
        """
        Executes open-shell UHF calculation using PySCF and calculates <S^2> spin contamination.
        Raises RuntimeError if PySCF or ASE is not installed, in compliance with the Zero-Mock mandate.
        """
        if not HAS_QUANTUM:
            raise RuntimeError(
                "[MISSING DEPENDENCY] PySCF and ASE are required for quantum open-shell radical calculations. "
                "Synthetic fallbacks are prohibited by Council Anti-Spoofing Directives."
            )

        if not hasattr(atoms, "get_chemical_symbols") or not hasattr(atoms, "positions"):
            raise ValueError("Invalid atoms object provided; must support get_chemical_symbols() and positions.")

        symbols = atoms.get_chemical_symbols()
        positions = atoms.positions
        atom_str = "; ".join(f"{s} {p[0]:.4f} {p[1]:.4f} {p[2]:.4f}" for s, p in zip(symbols, positions))

        try:
            mol = gto.Mole()
            mol.atom = atom_str
            mol.basis = basis
            mol.spin = spin_multiplicity - 1  # 2S = multiplicity - 1
            mol.build(verbose=0)

            mf = scf.UHF(mol)
            mf.verbose = 0
            energy = mf.kernel()

            if not mf.converged:
                raise RuntimeError("PySCF UHF calculation failed to achieve SCF convergence.")

            # Spin contamination <S^2> calculation
            s2_val, _ = mf.spin_square()
            s2_val = float(s2_val)

            warning = s2_val > self.max_s2_threshold

            return {
                "energy_hartree": float(energy),
                "s2_value": round(s2_val, 4),
                "ideal_s2": self.ideal_s2,
                "spin_contamination_warning": warning,
                "status": "pyscf_uhf_success"
            }
        except Exception as e:
            logger.error(f"PySCF calculation error: {e}")
            raise
