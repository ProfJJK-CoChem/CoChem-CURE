import logging
logger = logging.getLogger(__name__)
import hashlib  # SHA-256 artifact provenance tracking
# Copyright 2026 CoChem Project Family. All rights reserved.
# Apache License 2.0
# Stage 1.1 - CoChem-CURE Initial Geometry Intake & Pydantic Validation

import json
import numpy as np
import ipywidgets as widgets
from pathlib import Path
from pydantic import BaseModel, Field, ValidationError
from typing import Any, List, Tuple
import py3Dmol
from IPython.display import display, HTML, clear_output
from ase.io import read
from io import StringIO

# --- Strict Pydantic Schema for ML Cataloging ---
class CoChemMLRecord(BaseModel):
    cohort_id: str = Field(..., description="Student group identifier")
    molecule_name: str = Field(..., description="Target complex identifier")
    elements: List[str] = Field(..., description="List of atomic symbols")
    coordinates: List[Tuple[float, float, float]] = Field(..., description="Cartesian coordinates in Angstroms")
    is_valid_topology: bool = Field(default=True, description="Passed pre-flight distance checks")

class CUREIntakeGatekeeper:
    """
    Manages student geometry ingestion, 3D visualization, unphysical overlap 
    interception, and Pydantic schema serialization.
    """
    def __init__(self, group_id: str = "Group 1", workspace_root: str = "/workspace") -> None:
        self.group_id = group_id.lower().replace(" ", "_")
        self.group_dir = Path(workspace_root) / self.group_id
        self.intake_dir = self.group_dir / "01_Input_Geometries"
        self.intake_dir.mkdir(parents=True, exist_ok=True)

    def _render_didactic_panel(self) -> widgets.HTML:
        """Renders the educational concept map connecting coordinates to Orgo principles."""
        html_content = """
        <div style="border: 2px solid #10b981; padding: 20px; border-radius: 10px; background-color: #ecfdf5; font-family: sans-serif; margin-bottom: 20px;">
            <h3 style="color: #047857; margin-top: 0; border-bottom: 1px solid #6ee7b7; padding-bottom: 10px;">
                📐 CURE Didactic Bridge: From VSEPR to 3D Cartesian Space
            </h3>
            <p><b>What you are doing:</b> Inputting raw 3D Cartesian coordinates ($X, Y, Z$ in Angstroms) for your assigned van der Waals complex.</p>
            <p><b>Why it matters:</b> Unlike 2D Lewis structures or simple VSEPR models, real molecules experience <b>steric repulsion</b> and <b>London dispersion forces</b>. If atoms are placed too close (under 0.8 &Aring;), the nuclear repulsion approaches infinity, crashing the quantum calculation.</p>
            <p><b>Your Task:</b> Visually inspect your 3D model below to ensure the monomers are interacting at a reasonable distance before launching PySCF optimizations.</p>
        </div>
        """
        return widgets.HTML(value=html_content)

    def _check_unphysical_overlap(self, coords: np.ndarray, threshold: float = 0.8) -> bool:
        """Vectorized distance check for overlapping nuclear coordinates."""
        n_atoms = coords.shape[0]
        if n_atoms < 2:
            return False
            
        # Compute pairwise distance matrix
        diff = coords[:, np.newaxis, :] - coords[np.newaxis, :, :]
        dist_matrix = np.sqrt(np.sum(diff**2, axis=-1))
        
        # Fill diagonal with high value to ignore self-distance
        np.fill_diagonal(dist_matrix, 999.9)
        
        # Check if any distance is below the threshold
        if np.min(dist_matrix) < threshold:
            return True
        return False

    def render_ui(self) -> Any:
        """Builds and displays the interactive geometry ingestion GUI."""
        didactic_panel = self._render_didactic_panel()
        
        self.mol_name_input = widgets.Text(
            placeholder="e.g., Water_Dimer",
            description="Complex Name:",
            style={'description_width': '120px'}
        )
        
        self.xyz_input = widgets.Textarea(
            value="6\nWater Dimer Initial\nO  0.0000  0.0000  0.0000\nH  0.7586  0.5860  0.0000\nH -0.7586  0.5860  0.0000\nO  0.0000 -2.9000  0.0000\nH  0.0000 -3.4860  0.7586\nH  0.0000 -3.4860 -0.7586",
            placeholder="Paste standard .xyz block here...",
            description="XYZ Coordinates:",
            layout=widgets.Layout(width='600px', height='250px'),
            style={'description_width': '120px'}
        )
        
        self.process_btn = widgets.Button(
            description="Validate Geometry & Render 3D Model",
            button_style="primary",
            icon="cube",
            layout=widgets.Layout(width='400px', height='40px')
        )
        
        self.out_console = widgets.Output(layout=widgets.Layout(border='1px solid #4B5563', padding='10px', height='400px', overflow='auto'))

        def on_process(b) -> Any:
            with self.out_console:
                clear_output()
                logger.info("⏳ Parsing XYZ Input...")
                raw_xyz = self.xyz_input.value.strip()
                
                try:
                    # 1. Parse using ASE
                    atoms = read(StringIO(raw_xyz), format="xyz")
                    positions = atoms.get_positions()
                    symbols = atoms.get_chemical_symbols()
                    
                    logger.info(f"✅ Parsed {len(symbols)} atoms.")
                    
                    # 2. Pre-Flight Sieve: Intercept unphysical overlaps
                    if self._check_unphysical_overlap(positions):
                        logger.error("❌ ERROR: Unphysical atomic overlap detected (< 0.8 Å).")
                        logger.info("👉 Didactic Hint: Atoms are experiencing infinite nuclear repulsion. Adjust your coordinates.")
                        return

                    # 3. Render 3D Verification Checkpoint
                    logger.info("🎨 Rendering Interactive 3D Visualizer Checkpoint...")
                    viewer = py3Dmol.view(width=500, height=300)
                    viewer.addModel(raw_xyz, "xyz")
                    viewer.setStyle({'sphere': {'radius': 0.4}, 'stick': {'radius': 0.15}})
                    viewer.zoomTo()
                    viewer.show()

                    # 4. Strict Pydantic Schema Enforcement
                    record = CoChemMLRecord(
                        cohort_id=self.group_id,
                        molecule_name=self.mol_name_input.value or "Unknown_Complex",
                        elements=symbols,
                        coordinates=[tuple(c) for c in positions]
                    )
                    
                    # 5. Commit to Workspace
                    geom_file = self.intake_dir / f"{record.molecule_name}.xyz"
                    json_file = self.intake_dir / f"{record.molecule_name}_schema.json"
                    
                    with open(geom_file, "w") as f:
                        f.write(raw_xyz)
                        
                    with open(json_file, "w") as f:
                        f.write(record.model_dump_json(indent=4))
                        
                    logger.info(f"✅ Schema Validated. Serialized to ML Catalog format.")
                    logger.info(f"✅ Geometry locked to: {geom_file}")
                    logger.info("\n🚀 Ready for Stage 2.0: Stable Isomer Discovery & PySCF Energy Screening.")
                    
                except ValidationError as ve:
                    logger.error("❌ Pydantic Schema Validation Failed:")
                    logger.info(ve.json())
                except Exception as e:
                    logger.error(f"❌ Ingestion Error: Ensure format is standard .xyz. Details: {e}")

        self.process_btn.on_click(on_process)

        main_ui = widgets.VBox([
            didactic_panel,
            self.mol_name_input,
            self.xyz_input,
            self.process_btn,
            widgets.HTML("<b>Diagnostic Console & Visualizer:</b>"),
            self.out_console
        ])
        
        display(main_ui)

if __name__ == "__main__":
    gatekeeper = CUREIntakeGatekeeper(workspace_root="./data")
    gatekeeper.render_ui()