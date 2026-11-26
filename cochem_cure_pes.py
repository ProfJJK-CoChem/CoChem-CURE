import logging
logger = logging.getLogger(__name__)
import hashlib  # SHA-256 artifact provenance tracking
# Copyright 2026 CoChem Project Family. All rights reserved.
# Apache License 2.0
# Stage 4.0 - CoChem-CURE PES Mapping & Counterpoise Correction

import os
import json
import time
import numpy as np
import ipywidgets as widgets
import plotly.graph_objects as go
from pathlib import Path
from typing import Any
from IPython.display import display, HTML, clear_output

# Safe imports for computational engines
try:
    from ase.io import read
    from pyscf import gto, scf
    HAS_QUANTUM = True
except ImportError as e:
    HAS_QUANTUM = False
    read = None
    gto = None
    scf = None
    logger.warning(f"⚠️ Critical Dependency Missing: {e}")

class CUREPESMapper:
    """
    Executes a 1D rigid scan along the intermolecular coordinate,
    applies Counterpoise correction, and plots the resulting PES.
    """
    def __init__(self, group_id: str = "Group 1", workspace_root: str = "/workspace") -> None:
        self.group_id = group_id.lower().replace(" ", "_")
        self.group_dir = Path(workspace_root) / self.group_id
        self.input_xyz = self.group_dir / "02_Isomer_Discovery" / "global_min.xyz"
        self.output_dir = self.group_dir / "04_PES_Mapping"
        self.output_dir.mkdir(parents=True, exist_ok=True)
        
        self.scan_distances = []
        self.uncorrected_energies = []
        self.cp_corrected_energies = []

    def _render_didactic_panel(self) -> widgets.HTML:
        """Interactive Concept-Mapping Pop-Up connecting to Orgo 1/2."""
        html = """
        <div style="border: 2px solid #0284c7; padding: 20px; border-radius: 10px; background-color: #f0f9ff; font-family: sans-serif; margin-bottom: 20px;">
            <h3 style="color: #0c4a6e; margin-top: 0; border-bottom: 1px solid #7dd3fc; padding-bottom: 10px;">
                🌊 CURE Concept Map: Intermolecular Forces & The Lennard-Jones Potential
            </h3>
            <p><b>In Organic Chemistry 1</b>, you learned that molecules attract each other via van der Waals forces but repel if pushed too close. This balance creates a <b>Potential Energy Well</b>.</p>
            <p><b>What we are doing now:</b> We will artificially pull your two monomers apart, calculating the energy at each step. This maps the exact depth of the potential well (the interaction energy).</p>
            <p><b>The Counterpoise (CP) Fix:</b> Quantum chemistry has a flaw called <i>Basis Set Superposition Error (BSSE)</i>. When molecules get close, they \"borrow\" each other's electron orbitals, artificially lowering the energy. The Counterpoise correction mathematically subtracts this fake energy, giving us the true physical binding strength.</p>
        </div>
        """
        return widgets.HTML(value=html)

    def _identify_fragments(self, atoms) -> Any:
        """
        Heuristic fragmentation based on connectivity.
        In a real deployment, this hooks into CoChem-TOPOS.
        For CURE lab simplicity, we assume atoms 0 to N/2 are Frag A.
        """
        n_atoms = len(atoms)
        frag_a_idx = list(range(n_atoms // 2))
        frag_b_idx = list(range(n_atoms // 2, n_atoms))
        return frag_a_idx, frag_b_idx

    def _calculate_cp_energy(self, atoms, frag_a_idx, frag_b_idx) -> Any:
        """
        Calculates the Counterpoise-corrected interaction energy.
        E_int^CP = E_complex - E_A(ghost_B) - E_B(ghost_A)
        """
        if not HAS_QUANTUM or gto is None or scf is None:
            raise RuntimeError(
                "[MISSING DEPENDENCY] PySCF and ASE are required for Counterpoise PES calculations; "
                "synthetic fallbacks are prohibited."
            )
        # 1. Complex Energy
        mol_ab = gto.M(atom=[(a.symbol, a.position) for a in atoms], basis='def2-svp')
        mf_ab = scf.RHF(mol_ab).run(verbose=0)
        if not mf_ab.converged:
            raise RuntimeError("PySCF RHF failed to converge for complex AB.")
        e_ab = float(mf_ab.e_tot)
        
        # 2. Fragment A with Ghost B
        ghost_b = [(f"ghost:{atoms[i].symbol}", atoms[i].position) for i in frag_b_idx]
        real_a = [(atoms[i].symbol, atoms[i].position) for i in frag_a_idx]
        mol_a_ghost = gto.M(atom=real_a + ghost_b, basis='def2-svp')
        mf_ag = scf.RHF(mol_a_ghost).run(verbose=0)
        if not mf_ag.converged:
            raise RuntimeError("PySCF RHF failed to converge for Fragment A with ghost B.")
        e_a_ghost = float(mf_ag.e_tot)
        
        # 3. Fragment B with Ghost A
        ghost_a = [(f"ghost:{atoms[i].symbol}", atoms[i].position) for i in frag_a_idx]
        real_b = [(atoms[i].symbol, atoms[i].position) for i in frag_b_idx]
        mol_b_ghost = gto.M(atom=real_b + ghost_a, basis='def2-svp')
        mf_bg = scf.RHF(mol_b_ghost).run(verbose=0)
        if not mf_bg.converged:
            raise RuntimeError("PySCF RHF failed to converge for Fragment B with ghost A.")
        e_b_ghost = float(mf_bg.e_tot)
        
        # 4. Isolated Monomers (for uncorrected comparison)
        mol_a = gto.M(atom=real_a, basis='def2-svp')
        mf_a = scf.RHF(mol_a).run(verbose=0)
        if not mf_a.converged:
            raise RuntimeError("PySCF RHF failed to converge for isolated Fragment A.")
        e_a = float(mf_a.e_tot)
        
        mol_b = gto.M(atom=real_b, basis='def2-svp')
        mf_b = scf.RHF(mol_b).run(verbose=0)
        if not mf_b.converged:
            raise RuntimeError("PySCF RHF failed to converge for isolated Fragment B.")
        e_b = float(mf_b.e_tot)
        
        uncorrected_int = e_ab - (e_a + e_b)
        cp_corrected_int = e_ab - (e_a_ghost + e_b_ghost)
        
        return uncorrected_int, cp_corrected_int

    def render_ui(self) -> Any:
        """Builds the PES execution and plotting UI."""
        didactic_panel = self._render_didactic_panel()
        
        self.run_btn = widgets.Button(description="Generate CP-Corrected PES", button_style="primary", icon="cogs", layout=widgets.Layout(width='300px'))
        self.out_console = widgets.Output(layout=widgets.Layout(border='1px solid #4B5563', padding='10px', min_height='200px'))
        
        # Reflection Block
        self.reflection_text = widgets.Textarea(
            placeholder="Analyze the resulting PES plot. How much did the Counterpoise correction change the binding energy (in kcal/mol)? Why does BSSE artificially make the complex look more stable than it physically is?",
            description="Reflection:",
            layout=widgets.Layout(width='100%', height='100px'),
            style={'description_width': '100px'},
            disabled=True
        )
        self.submit_reflection_btn = widgets.Button(description="Lock Reflection & Export Plot", button_style="success", icon="lock", disabled=True, layout=widgets.Layout(width='300px'))

        def on_run(b) -> Any:
            with self.out_console:
                clear_output()
                if not self.input_xyz.exists():
                    logger.error("❌ Error: Missing global_min.xyz from Stage 2/3.")
                    return
                
                logger.info("⏳ Loading geometry and establishing fragments...")
                base_atoms = read(str(self.input_xyz))
                frag_a, frag_b = self._identify_fragments(base_atoms)
                
                # Rigid Scan Parameters (Vectorized for CURE speed)
                displacement_vector = np.array([0.0, 0.0, 1.0]) # Pull along Z
                steps = np.linspace(-0.5, 3.0, 8) # 8 points for notebook speed
                
                self.scan_distances = []
                self.uncorrected_energies = []
                self.cp_corrected_energies = []
                
                logger.info("🚀 Initiating Counterpoise Corrected Scan...")
                # Note: In production, this loop offloads to cochem_task_queue
                for step in steps:
                    logger.info(f"   Calculating displacement: {step:+.2f} Å...")
                    temp_atoms = base_atoms.copy()
                    temp_atoms.positions[frag_b] += displacement_vector * step
                    
                    u_int, cp_int = self._calculate_cp_energy(temp_atoms, frag_a, frag_b)
                    
                    self.scan_distances.append(step)
                    self.uncorrected_energies.append(u_int * 627.509) # Hartree to kcal/mol
                    self.cp_corrected_energies.append(cp_int * 627.509)

                logger.info("✅ Scan Complete. Rendering Plotly Surface...")
                
                # Interactive Plotly UI
                fig = go.Figure()
                fig.add_trace(go.Scatter(x=self.scan_distances, y=self.uncorrected_energies, mode='lines+markers', name='Uncorrected E_int', line=dict(color='red', dash='dash')))
                fig.add_trace(go.Scatter(x=self.scan_distances, y=self.cp_corrected_energies, mode='lines+markers', name='CP-Corrected E_int', line=dict(color='blue')))
                fig.update_layout(title='Intermolecular Potential Energy Surface', xaxis_title='Displacement (Å)', yaxis_title='Interaction Energy (kcal/mol)', template='plotly_white')
                fig.show()
                
                # Save data for grading
                np.save(self.output_dir / "pes_data.npy", np.array([self.scan_distances, self.cp_corrected_energies]))
                
                self.reflection_text.disabled = False
                self.submit_reflection_btn.disabled = False
                logger.warning("\n⚠️ Action Required: Complete the BSSE Reflection block below to unlock Stage 5.0.")

        def on_submit_reflection(b) -> Any:
            with self.out_console:
                if len(self.reflection_text.value.split()) < 10:
                    logger.error("❌ Reflection too short. Explain the physical meaning of BSSE.")
                    return
                
                # Serialize Reflection & Artifacts
                reflection_data = {
                    "milestone": "Stage 4.0 PES Mapping",
                    "student_reflection": self.reflection_text.value,
                    "min_binding_energy_kcal": min(self.cp_corrected_energies),
                    "timestamp": time.time()
                }
                
                ref_path = self.output_dir / "student_reflection_stage4.json"
                with open(ref_path, "w") as f:
                    json.dump(reflection_data, f, indent=4)
                    
                logger.info(f"✅ Reflection strictly logged to {ref_path.name}")
                logger.info("🚀 Ready for Stage 5.0: Microwave Spectrum Predictions.")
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
    app = CUREPESMapper(workspace_root="./data")
    app.render_ui()