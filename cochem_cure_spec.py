import logging
logger = logging.getLogger(__name__)
import hashlib  # SHA-256 artifact provenance tracking
# Copyright 2026 CoChem Project Family. All rights reserved.
# Apache License 2.0
# Stage 5.0 - CoChem-CURE Rotational Constant Extraction (Prediction Only)

import json
import time
import numpy as np
import ipywidgets as widgets
from pathlib import Path
from typing import Any, Dict, Optional, Union
from IPython.display import display, HTML, clear_output

# Safe imports
try:
    from ase.io import read
    from ase.data import atomic_masses, atomic_numbers
    HAS_ASE = True
except ImportError as e:
    HAS_ASE = False
    read = None
    atomic_masses = None
    atomic_numbers = None
    logger.warning(f"⚠️ Critical Dependency Missing: {e}")

class CUREMicrowavePredictor:
    """
    Extracts the Principal Axes of Inertia, applies exact isotopic masses,
    and computes Rotational Constants (A, B, C) in MHz for pure prediction.
    """
    def __init__(self, group_id: str = "Group 1", workspace_root: str = "/workspace") -> None:
        self.group_id = group_id.lower().replace(" ", "_")
        self.group_dir = Path(workspace_root) / self.group_id

        stage3_xyz = self.group_dir / "03_DFT_Optimization" / "opt_geometry.xyz"
        stage2_xyz = self.group_dir / "02_Isomer_Discovery" / "global_min.xyz"
        self.input_xyz = stage3_xyz if stage3_xyz.exists() else stage2_xyz
        self.output_dir = self.group_dir / "05_Microwave_Prediction"
        self.output_dir.mkdir(parents=True, exist_ok=True)
        
        # High-Precision Isotopic Masses (amu) - Critical for kHz accuracy in MW
        self.exact_masses = {
            'H': 1.0078250322,
            'C': 12.0000000000,
            'N': 14.0030740044,
            'O': 15.9949146196,
            'F': 18.9984031627,
            'Cl': 34.968852682,
            'S': 31.97207100
        }
        
        # Conversion factor: amu * Angstrom^2 to MHz (derived from h / 8*pi^2*c*I)
        self.I_TO_MHZ = 505379.009

    def _render_didactic_panel(self) -> widgets.HTML:
        """Interactive Concept-Mapping Pop-Up connecting to Orgo 2 Spectroscopy."""
        html = """
        <div style="border: 2px solid #8b5cf6; padding: 20px; border-radius: 10px; background-color: #f5f3ff; font-family: sans-serif; margin-bottom: 20px;">
            <h3 style="color: #4c1d95; margin-top: 0; border-bottom: 1px solid #a78bfa; padding-bottom: 10px;">
                📡 CURE Concept Map: Mass Distribution & Molecular Rotors
            </h3>
            <p><b>In Organic Chemistry 2</b>, you use IR and NMR to look at vibrating bonds and shielded nuclei. <b>Microwave (Rotational) Spectroscopy</b> looks at the molecule spinning end-over-end in a vacuum.</p>
            <p><b>The Physics:</b> A molecule's rotation is quantized based on its <i>Moments of Inertia</i> (how its mass is distributed across 3D space). Heavy, spread-out molecules spin slowly; small, compact molecules spin rapidly.</p>
            <p><b>What we are doing now:</b> We are converting your 3D coordinates into a 3x3 Inertia Tensor. Diagonalizing this matrix gives the Principal Axes ($I_a, I_b, I_c$). We then invert these to find the <b>Rotational Constants ($A, B, C$) in MHz</b>.</p>
        </div>
        """
        return widgets.HTML(value=html)

    def _verify_role_manifest(self) -> bool:
        """Enforces the Role-Rotation Micro-Silo protocol."""
        manifest_path = self.group_dir / "group_manifest.json"
        if not manifest_path.exists():
            return False
        with open(manifest_path, "r", encoding="utf-8") as f:
            data = json.loads(f.read())
            roles = data.get("role_assignments", {})
            return "Spectroscopic Analyst" in roles or "Spectroscopic Analyst" in roles.values()

    def _resolve_atomic_mass(self, symbol: str) -> float:
        """Returns exact principal isotopic mass or IUPAC atomic mass; fails closed on unknown symbols."""
        if symbol in self.exact_masses:
            return self.exact_masses[symbol]
        if HAS_ASE and atomic_numbers is not None and atomic_masses is not None and symbol in atomic_numbers:
            return float(atomic_masses[atomic_numbers[symbol]])
        raise ValueError(f"Unsupported or unknown atomic symbol for inertia tensor calculation: {symbol!r}")

    def _calculate_tensors(self, atoms) -> Any:
        """Computes Center of Mass and Principal Axes of Inertia."""
        positions = atoms.positions
        symbols = atoms.get_chemical_symbols()
        if len(symbols) == 0:
            raise ValueError("Cannot compute inertia tensor for an empty molecular geometry.")

        # 1. Map Exact Masses
        masses = np.array([self._resolve_atomic_mass(sym) for sym in symbols], dtype=float)
        total_mass = np.sum(masses)
        
        # 2. Shift to Center of Mass
        com = np.sum(positions * masses[:, np.newaxis], axis=0) / total_mass
        shifted_coords = positions - com
        
        # 3. Construct Inertia Tensor (3x3)
        I = np.zeros((3, 3))
        x, y, z = shifted_coords[:, 0], shifted_coords[:, 1], shifted_coords[:, 2]
        
        I[0, 0] = np.sum(masses * (y**2 + z**2))
        I[1, 1] = np.sum(masses * (x**2 + z**2))
        I[2, 2] = np.sum(masses * (x**2 + y**2))
        I[0, 1] = I[1, 0] = -np.sum(masses * (x * y))
        I[0, 2] = I[2, 0] = -np.sum(masses * (x * z))
        I[1, 2] = I[2, 1] = -np.sum(masses * (y * z))
        
        # 4. Diagonalize to find Principal Moments (Ia <= Ib <= Ic)
        eigenvalues, eigenvectors = np.linalg.eigh(I)
        principal_moments = np.sort(eigenvalues)
        
        return principal_moments

    def run_prediction(self, xyz_path: Optional[Union[str, Path]] = None) -> Dict[str, Any]:
        """Computes authentic principal moments of inertia and rotational constants (A, B, C in MHz)."""
        if not HAS_ASE or read is None:
            raise RuntimeError(
                "ASE is required for authentic geometry ingestion and rotational constant extraction."
            )

        target_xyz = Path(xyz_path) if xyz_path is not None else self.input_xyz
        if not target_xyz.exists():
            raise FileNotFoundError(
                f"Verified molecular geometry file not found at {target_xyz}; synthetic predictions are prohibited."
            )

        atoms = read(str(target_xyz))
        moments = self._calculate_tensors(atoms)
        constants = [0.0 if moment < 1e-4 else float(self.I_TO_MHZ / moment) for moment in moments]
        A, B, C = constants
        kappa = float((2 * B - A - C) / (A - C)) if (A - C) != 0 else 0.0

        out_data: Dict[str, Any] = {
            "A_MHz": A,
            "B_MHz": B,
            "C_MHz": C,
            "kappa": kappa,
            "moments_amu_A2": [float(m) for m in moments],
            "source_xyz": str(target_xyz),
        }
        with open(self.output_dir / "predicted_constants.json", "w", encoding="utf-8") as f:
            json.dump(out_data, f, indent=4)
        return out_data

    def render_ui(self) -> Any:
        """Builds the execution and reflection UI."""
        didactic_panel = self._render_didactic_panel()
        
        self.run_btn = widgets.Button(description="Extract Tensors & Predict Spectrum", button_style="primary", icon="bolt", layout=widgets.Layout(width='350px'))
        self.out_console = widgets.Output(layout=widgets.Layout(border='1px solid #4B5563', padding='10px', min_height='200px', margin='10px 0'))
        
        # Mandatory Reflection Block
        self.reflection_text = widgets.Textarea(
            placeholder="Review the A, B, C rotational constants. If you replaced a Hydrogen atom with a heavier Deuterium atom, what would happen to the moments of inertia and the A, B, C constants? Explain why.",
            description="Reflection:",
            layout=widgets.Layout(width='100%', height='100px'),
            style={'description_width': '100px'},
            disabled=True
        )
        self.submit_reflection_btn = widgets.Button(description="Lock Reflection & Export Data", button_style="success", icon="lock", disabled=True, layout=widgets.Layout(width='300px'))

        def on_run(b) -> Any:
            with self.out_console:
                clear_output()
                if not self._verify_role_manifest():
                    logger.error("❌ Authorization Error: The 'Spectroscopic Analyst' role must be assigned in the manifest.")
                    return
                
                if not self.input_xyz.exists():
                    logger.error("❌ Error: Missing optimized geometry. Please ensure Stage 3.0 completed successfully.")
                    return
                    
                logger.info("⏳ Loading high-precision geometry...")
                atoms = read(str(self.input_xyz))
                
                logger.info("🧮 Constructing Mass-Weighted Inertia Tensor...")
                try:
                    moments = self._calculate_tensors(atoms)
                except Exception as e:
                    logger.error(f"❌ Tensor calculation failed: {e}")
                    return
                    
                logger.info("🛡️ Applying Cartesian Protections (Linearity Check)...")
                # Prevent divide-by-zero for linear molecules (where Ia approaches 0)
                constants = []
                for idx, I in enumerate(moments):
                    if I < 1e-4:
                        logger.warning(f"   ⚠️ Near-zero moment detected (I_{['a','b','c'][idx]}). Setting constant to 0.0 MHz.")
                        constants.append(0.0)
                    else:
                        constants.append(self.I_TO_MHZ / I)
                
                A, B, C = constants
                kappa = (2*B - A - C) / (A - C) if (A - C) != 0 else 0
                
                logger.info("\n✅ Theoretical Rotational Constants Extracted:")
                logger.info(f"   A = {A:12.4f} MHz")
                logger.info(f"   B = {B:12.4f} MHz")
                logger.info(f"   C = {C:12.4f} MHz")
                logger.info(f"   Ray's Asymmetry Parameter (\u03BA) = {kappa:.4f}")
                
                # Save Data
                out_data = {
                    "A_MHz": A, "B_MHz": B, "C_MHz": C, "kappa": kappa,
                    "moments_amu_A2": moments.tolist()
                }
                with open(self.output_dir / "predicted_constants.json", "w") as f:
                    json.dump(out_data, f, indent=4)
                
                self.reflection_text.disabled = False
                self.submit_reflection_btn.disabled = False
                logger.warning("\n⚠️ Action Required: Complete the Isotopic Mass Reflection block below to unlock Stage 6.0.")

        def on_submit_reflection(b) -> Any:
            with self.out_console:
                if len(self.reflection_text.value.split()) < 10:
                    logger.error("❌ Reflection too short. Discuss mass distribution and moment of inertia.")
                    return
                
                ref_path = self.output_dir / "student_reflection_stage5.json"
                with open(ref_path, "w") as f:
                    json.dump({
                        "milestone": "Stage 5.0 Rotational Prediction",
                        "student_reflection": self.reflection_text.value,
                        "timestamp": time.time()
                    }, f, indent=4)
                    
                logger.info(f"✅ Reflection strictly logged to {ref_path.name}")
                logger.info("🚀 Ready for Stage 6.0: High-Energy Laser-Initiated Reaction Simulation.")
                self.submit_reflection_btn.disabled = True
                self.reflection_text.disabled = True

        self.run_btn.on_click(on_run)
        self.submit_reflection_btn.on_click(on_submit_reflection)

        display(widgets.VBox([
            didactic_panel, 
            self.run_btn, 
            self.out_console, 
            widgets.HTML("<hr>"),
            self.reflection_text,
            self.submit_reflection_btn
        ]))

if __name__ == "__main__":
    app = CUREMicrowavePredictor(workspace_root="./data")
    app.render_ui()