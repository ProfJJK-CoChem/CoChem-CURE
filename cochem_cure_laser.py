import logging
logger = logging.getLogger(__name__)
import hashlib  # SHA-256 artifact provenance tracking
# Copyright 2026 CoChem Project Family. All rights reserved.
# Apache License 2.0
# Stage 6.0 - CoChem-CURE High-Energy Laser Reaction Simulation

import os
import json
import time
import numpy as np
import ipywidgets as widgets
from pathlib import Path
from typing import Any
from IPython.display import display, HTML, clear_output
import py3Dmol

# Safe imports for computational engines
try:
    from ase.io import read, write
    from pyscf import gto, scf
    HAS_QUANTUM = True
except ImportError as e:
    HAS_QUANTUM = False
    read = None
    write = None
    gto = None
    scf = None
    logger.warning(f"⚠️ Critical Dependency Missing: {e}")

class CURELaserSimulator:
    """
    Simulates homolytic bond cleavage via laser photolysis, executes open-shell 
    quantum evaluations, and assesses radical spin contamination.
    """
    def __init__(self, group_id: str = "Group 1", workspace_root: str = "/workspace") -> None:
        self.group_id = group_id.lower().replace(" ", "_")
        self.group_dir = Path(workspace_root) / self.group_id
        self.input_xyz = self.group_dir / "02_Isomer_Discovery" / "global_min.xyz"
        self.output_dir = self.group_dir / "06_Laser_Dynamics"
        self.output_dir.mkdir(parents=True, exist_ok=True)
        
        self.cleaved_atoms = None
        self.s2_value = 0.0
        self.ideal_s2 = 2.0  # Triplet ideal S(S+1) = 1(2) = 2.0

    def _render_didactic_panel(self) -> widgets.HTML:
        """Interactive Concept-Mapping Pop-Up connecting to Orgo 2 Radical Chemistry."""
        html = r"""
        <div style="border: 2px solid #ef4444; padding: 20px; border-radius: 10px; background-color: #fef2f2; font-family: sans-serif; margin-bottom: 20px;">
            <h3 style="color: #991b1b; margin-top: 0; border-bottom: 1px solid #fca5a5; padding-bottom: 10px;">
                ⚡ CURE Concept Map: Radical Cleavage & Spin Contamination
            </h3>
            <p><b>In Organic Chemistry 2</b>, you learned about <b>Homolytic Bond Cleavage</b> (e.g., in radical halogenation via UV light). When a bond breaks evenly, it leaves unpaired single electrons (radicals) on both fragments.</p>
            <p><b>What we are doing now:</b> We are simulating a high-energy laser pulse that snaps a specific bond in your molecule. We will calculate the energy of the resulting open-shell biradical using Unrestricted Hartree-Fock (UHF) theory.</p>
            <p><b>The Spin Contamination Trap:</b> Electrons have spin. A pure triplet biradical has an $\langle S^2 \rangle$ value of exactly 2.0. If the quantum calculation mixes in higher energy states (quartic, quintet), this value deviates. A deviation $>10\%$ ($\langle S^2 \rangle > 2.2$) means the standard model fails, and the radical fragments are highly unstable and require advanced multi-reference physics!</p>
        </div>
        """
        return widgets.HTML(value=html)

    def _verify_role_manifest(self) -> bool:
        """Enforces the Role-Rotation Micro-Silo protocol."""
        manifest_path = self.group_dir / "group_manifest.json"
        if not manifest_path.exists():
            return False
        with open(manifest_path, "r") as f:
            data = json.loads(f.read())
            # The architect or the whole group leads this execution
            return "Lead Computational Architect" in data.get("role_assignments", {})

    def _simulate_cleavage(self, atoms, bond_idx_1: int, bond_idx_2: int, separation: float = 4.0) -> Any:
        """Mechanically separates two atoms to simulate homolytic bond cleavage."""
        new_atoms = atoms.copy()
        
        # Calculate the vector between the two atoms
        p1 = new_atoms.positions[bond_idx_1]
        p2 = new_atoms.positions[bond_idx_2]
        vector = p2 - p1
        direction = vector / np.linalg.norm(vector)
        
        # We will simply translate atom 2 and atoms mathematically bound to it
        # For CURE lab simplicity, we translate just the second atom and anything closer to it than atom 1
        dists_to_1 = np.linalg.norm(new_atoms.positions - p1, axis=1)
        dists_to_2 = np.linalg.norm(new_atoms.positions - p2, axis=1)
        
        frag_b_mask = dists_to_2 < dists_to_1
        new_atoms.positions[frag_b_mask] += direction * separation
        
        return new_atoms

    def _evaluate_open_shell(self, atoms) -> Any:
        """Executes an Unrestricted Hartree-Fock (UHF) calculation to find <S^2>."""
        if not HAS_QUANTUM or gto is None or scf is None:
            raise RuntimeError(
                "[MISSING DEPENDENCY] PySCF and ASE are required for open-shell UHF calculations; "
                "synthetic fallbacks are prohibited."
            )
        mol = gto.Mole()
        mol.atom = [(atom.symbol, atom.position) for atom in atoms]
        mol.basis = 'def2-svp'
        mol.spin = 2  # Set to 2 unpaired electrons (Triplet state)
        mol.charge = 0
        mol.build()
        
        mf = scf.UHF(mol)
        mf.verbose = 0
        energy = mf.kernel()
        if not mf.converged:
            raise RuntimeError("PySCF UHF calculation failed to achieve SCF convergence.")
        
        # Extract Spin-Square expectation value
        s2, multiplicity = mf.spin_square()
        return float(energy), float(s2)

    def render_ui(self) -> Any:
        """Builds the execution, cleavage, and reflection UI."""
        didactic_panel = self._render_didactic_panel()
        
        self.bond_input = widgets.Text(placeholder="e.g., 0,1", description="Atoms to Cleave (Idx):", style={'description_width': '150px'})
        self.wavelength_dropdown = widgets.Dropdown(options=["193 nm (ArF Excimer)", "248 nm (KrF Excimer)", "355 nm (Nd:YAG)"], value="193 nm (ArF Excimer)", description="Laser Source:", style={'description_width': '150px'})
        
        self.fire_btn = widgets.Button(description="FIRE LASER & Calculate Biradical", button_style="danger", icon="fire", layout=widgets.Layout(width='350px'))
        self.out_console = widgets.Output(layout=widgets.Layout(border='1px solid #4B5563', padding='10px', min_height='200px', margin='10px 0'))
        
        # Mandatory Reflection Block
        self.reflection_text = widgets.Textarea(
            placeholder="Review the <S^2> value. Did it exceed 2.2? Based on Organic Chemistry principles of radical stability (e.g., resonance, hyperconjugation), explain why this specific bond cleavage yielded these results.",
            description="Reflection:",
            layout=widgets.Layout(width='100%', height='100px'),
            style={'description_width': '100px'},
            disabled=True
        )
        self.submit_reflection_btn = widgets.Button(description="Lock Reflection & Export Artifacts", button_style="success", icon="lock", disabled=True, layout=widgets.Layout(width='300px'))

        def on_fire(b) -> Any:
            with self.out_console:
                clear_output()
                if not self._verify_role_manifest():
                    logger.error("❌ Authorization Error: Role Manifest not found or missing Lead Architect.")
                    return
                
                try:
                    idx1, idx2 = map(int, self.bond_input.value.split(','))
                except ValueError:
                    logger.error("❌ Input Error: Please enter two atom indices separated by a comma (e.g., 0,1).")
                    return
                    
                if not self.input_xyz.exists():
                    logger.error("❌ Error: Missing optimized geometry (global_min.xyz).")
                    return
                    
                logger.info(f"⚡ Firing {self.wavelength_dropdown.value} laser at Bond {idx1}-{idx2}...")
                base_atoms = read(str(self.input_xyz))
                
                if max(idx1, idx2) >= len(base_atoms):
                    logger.error(f"❌ Error: Atom index out of range. Molecule only has {len(base_atoms)} atoms.")
                    return
                
                logger.info("💥 Cleaving bond and generating photoproducts...")
                self.cleaved_atoms = self._simulate_cleavage(base_atoms, idx1, idx2)
                
                logger.info("🧮 Running Unrestricted Open-Shell SCF Calculation...")
                energy, self.s2_value = self._evaluate_open_shell(self.cleaved_atoms)
                
                logger.info("\n📊 Photolysis Results:")
                logger.info(f"   Biradical Energy: {energy:.6f} Hartrees")
                logger.info(f"   Spin Expectation <S^2>: {self.s2_value:.4f} (Ideal = 2.0000)")
                
                # Check 10% tolerance (2.2)
                if self.s2_value > 2.2:
                    logger.warning("   ⚠️ WARNING: SEVERE SPIN CONTAMINATION DETECTED (>10% deviation).")
                    logger.warning("   ⚠️ The radical fragments are highly uncoupled. Multi-reference dynamics required for true accuracy.")
                else:
                    logger.info("   ✅ Spin contamination within acceptable limits. Radical state is well-described.")

                # Render 3D Products
                logger.info("\n🎨 Interactive 3D Checkpoint: Photolysis Products")
                viewer = py3Dmol.view(width=600, height=300)
                xyz_str = "\n".join([f"{a.symbol} {a.position[0]} {a.position[1]} {a.position[2]}" for a in self.cleaved_atoms])
                xyz_str = f"{len(self.cleaved_atoms)}\nCleaved\n" + xyz_str
                viewer.addModel(xyz_str, "xyz")
                viewer.setStyle({'sphere': {'radius': 0.3}, 'stick': {'radius': 0.1}})
                viewer.zoomTo()
                viewer.show()
                
                self.reflection_text.disabled = False
                self.submit_reflection_btn.disabled = False
                logger.warning("\n⚠️ Action Required: Complete the Radical Stability Reflection block below to unlock Stage 7.0.")

        def on_submit_reflection(b) -> Any:
            with self.out_console:
                if len(self.reflection_text.value.split()) < 10:
                    logger.error("❌ Reflection too short. Discuss radical stability and spin contamination.")
                    return
                
                # Serialize Output
                out_path = self.output_dir / "photolysis_products.json"
                out_xyz = self.output_dir / "photoproducts.xyz"
                
                write(str(out_xyz), self.cleaved_atoms)
                
                with open(out_path, "w") as f:
                    json.dump({
                        "milestone": "Stage 6.0 Laser Photolysis",
                        "cleaved_bond": self.bond_input.value,
                        "laser_source": self.wavelength_dropdown.value,
                        "s2_expectation": float(self.s2_value),
                        "spin_contaminated": bool(self.s2_value > 2.2),
                        "student_reflection": self.reflection_text.value,
                        "timestamp": time.time()
                    }, f, indent=4)
                    
                logger.info(f"✅ Reflection strictly logged to {out_path.name}")
                logger.info("🚀 Ready for Stage 7.0: Telemetry Audit & Canvas Grade Synchronization.")
                self.submit_reflection_btn.disabled = True
                self.reflection_text.disabled = True

        self.fire_btn.on_click(on_fire)
        self.submit_reflection_btn.on_click(on_submit_reflection)

        display(widgets.VBox([
            didactic_panel,
            widgets.HBox([self.bond_input, self.wavelength_dropdown]),
            self.fire_btn, 
            self.out_console, 
            widgets.HTML("<hr>"),
            self.reflection_text,
            self.submit_reflection_btn
        ]))

if __name__ == "__main__":
    app = CURELaserSimulator(workspace_root="./data")
    app.render_ui()