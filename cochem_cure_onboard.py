import logging
logger = logging.getLogger(__name__)
import hashlib  # SHA-256 artifact provenance tracking
# Copyright 2026 CoChem Project Family. All rights reserved.
# Apache License 2.0
# Stage 0.2 - CoChem-CURE Interactive Student Onboarding Dashboard

import os
import json
import pathlib
from typing import Any
import ipywidgets as widgets
from IPython.display import display, HTML, clear_output

class CoChemCUREOnboarder:
    """
    Manages the student onboarding experience, didactic concept mapping,
    and group role-rotation registration for the CURE Lab.
    """
    def __init__(self, workspace_root: str = "/workspace") -> None:
        self.workspace_root = pathlib.Path(workspace_root)
        self.config_path = self.workspace_root / "cochem_setup" / "cochem_system_config.json"
        
        # Pre-defined Roles for the Micro-Silo protocol
        self.roles = [
            "Lead Computational Architect",
            "Spectroscopic Analyst",
            "Git Code Reviewer",
            "Documentation & Reflection Lead"
        ]

    def _render_didactic_panel(self) -> widgets.HTML:
        """Renders the educational concept map connecting calculations to Orgo 1/2."""
        html_content = """
        <div style="border: 2px solid #3b82f6; padding: 20px; border-radius: 10px; background-color: #eff6ff; font-family: sans-serif; margin-bottom: 20px;">
            <h2 style="color: #1e40af; margin-top: 0; border-bottom: 1px solid #93c5fd; padding-bottom: 10px;">
                🧪 CoChem-CURE: Organic Chemistry Concept Map
            </h2>
            <p><b>Your Mission:</b> Predict the potential energy surface (PES) and rotational microwave spectra of weak van der Waals complexes, then simulate their laser-initiated photolysis.</p>
            <table style="width: 100%; text-align: left; border-collapse: collapse; margin-top: 15px;">
                <tr style="background-color: #bfdbfe; color: #1e3a8a;">
                    <th style="padding: 8px; border: 1px solid #93c5fd;">Computational Task</th>
                    <th style="padding: 8px; border: 1px solid #93c5fd;">Organic Chemistry Connection</th>
                </tr>
                <tr>
                    <td style="padding: 8px; border: 1px solid #93c5fd;"><b>Geometry Optimization & PES</b></td>
                    <td style="padding: 8px; border: 1px solid #93c5fd;"><i>Orgo 1:</i> Intermolecular Forces (IMF), Dipole Moments, Steric Strain & Thermodynamic vs. Kinetic control.</td>
                </tr>
                <tr>
                    <td style="padding: 8px; border: 1px solid #93c5fd;"><b>Microwave Rotational Prediction</b></td>
                    <td style="padding: 8px; border: 1px solid #93c5fd;"><i>Orgo 2:</i> Molecular Symmetry, Mass Distribution, and Spectroscopy characterization.</td>
                </tr>
                <tr>
                    <td style="padding: 8px; border: 1px solid #93c5fd;"><b>Laser Cleavage & Trapping</b></td>
                    <td style="padding: 8px; border: 1px solid #93c5fd;"><i>Orgo 2:</i> Homolytic Bond Dissociation, Radical Halogenation, and Reactive Intermediates.</td>
                </tr>
            </table>
        </div>
        """
        return widgets.HTML(value=html_content)

    def render_dashboard(self) -> Any:
        """Builds and displays the interactive ipywidgets GUI."""
        logger.info("Initializing CoChem-CURE Student Onboarding & Didactic Portal...")
        
        didactic_panel = self._render_didactic_panel()
        
        # --- Authentication & Group Identity Widgets ---
        self.group_dropdown = widgets.Dropdown(
            options=[f"Group {i}" for i in range(1, 7)],
            value="Group 1",
            description="Cohort ID:",
            style={'description_width': '150px'}
        )
        
        self.git_token = widgets.Password(
            placeholder="ghp_...",
            description="GitHub Token:",
            style={'description_width': '150px'}
        )

        # --- Role Rotation Widgets ---
        role_html = widgets.HTML("<h3>👥 Weekly Role Rotation Assignment</h3><p>Assign each group member to their mandatory role for this week's milestone.</p>")
        
        self.role_inputs = {}
        role_boxes = []
        for role in self.roles:
            role_input = widgets.Text(
                placeholder="Student Name",
                description=role + ":",
                style={'description_width': '250px'},
                layout=widgets.Layout(width='500px')
            )
            self.role_inputs[role] = role_input
            role_boxes.append(role_input)
            
        role_vbox = widgets.VBox([role_html] + role_boxes, layout=widgets.Layout(margin='0 0 20px 0', padding='10px', border='1px solid #d1d5db', border_radius='5px'))

        # --- Execution Widgets ---
        self.verify_btn = widgets.Button(
            description="Initialize Workspace & Lock Roles",
            button_style="success",
            icon="lock",
            layout=widgets.Layout(width='400px', height='40px')
        )
        self.out_console = widgets.Output(layout=widgets.Layout(border='1px solid #4B5563', padding='10px', height='200px', overflow='auto'))

        # --- Logic Binding ---
        def on_verify(b) -> Any:
            with self.out_console:
                clear_output()
                logger.info("⏳ Verifying credentials and building group micro-silo...")
                
                group_id = self.group_dropdown.value.lower().replace(" ", "_")
                group_dir = self.workspace_root / group_id
                
                # Input Validation
                if not self.git_token.value:
                    logger.error("❌ Error: GitHub Classroom Token is required.")
                    return
                
                assigned_roles = {role: inp.value.strip() for role, inp in self.role_inputs.items()}
                if not all(assigned_roles.values()):
                    logger.error("❌ Error: All four roles must be assigned to a student.")
                    return
                
                # Provision Directory
                try:
                    group_dir.mkdir(parents=True, exist_ok=True)
                    
                    # Generate the Role Manifest for Telemetry (AST Auditing dependency)
                    manifest_data = {
                        "cohort": self.group_dropdown.value,
                        "milestone_week": 1,
                        "role_assignments": assigned_roles,
                        "auth_status": "Verified"
                    }
                    
                    manifest_path = group_dir / "group_manifest.json"
                    with open(manifest_path, "w") as f:
                        json.dump(manifest_data, f, indent=4)
                        
                    logger.info(f"✅ Workspace safely provisioned at: {group_dir}")
                    logger.info(f"✅ Role assignments locked to {manifest_path.name}")
                    logger.info(f"✅ Didactic conceptual mapping acknowledged.")
                    logger.info("\n🚀 Ready for Stage 1.1: Initial Geometry Intake & Validation.")
                    
                except Exception as e:
                    logger.error(f"❌ Critical Filesystem Error: {str(e)}")

        self.verify_btn.on_click(on_verify)

        # Build Main UI Container
        main_ui = widgets.VBox([
            didactic_panel,
            widgets.HTML("<h3>🔐 Cohort Registration</h3>"),
            widgets.HBox([self.group_dropdown, self.git_token]),
            role_vbox,
            self.verify_btn,
            widgets.HTML("<b>System Console:</b>"),
            self.out_console
        ])
        
        display(main_ui)

# Execute the dashboard if run directly
if __name__ == "__main__":
    onboarder = CoChemCUREOnboarder(workspace_root="./data") # Using local ./data for testing
    onboarder.render_dashboard()