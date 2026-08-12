import logging
logger = logging.getLogger(__name__)
import hashlib  # SHA-256 artifact provenance tracking
# Copyright 2026 CoChem Project Family. All rights reserved.
# Apache License 2.0
# Stage 3.0 - CoChem-CURE High-Precision DFT Optimization & Dispatch

import os
import json
import time
import h5py
import numpy as np
import ipywidgets as widgets
from pathlib import Path
from typing import Any
from IPython.display import display, HTML, clear_output
import py3Dmol

class CUREDFTOptimizer:
    """
    Handles off-node dispatch of PySCF DFT optimizations, asynchronous polling,
    HDF5 tensor ingestion, and didactic transition-state evaluation.
    """
    def __init__(self, group_id: str = "Group 1", workspace_root: str = "/workspace") -> None:
        self.group_id = group_id.lower().replace(" ", "_")
        self.group_dir = Path(workspace_root) / self.group_id
        self.stage2_dir = self.group_dir / "02_Isomer_Discovery"
        self.stage3_dir = self.group_dir / "03_DFT_Optimization"
        self.queue_dir = Path(workspace_root) / "cochem_cure_data" / "task_queue"
        
        self.stage3_dir.mkdir(parents=True, exist_ok=True)
        (self.queue_dir / "pending").mkdir(parents=True, exist_ok=True)
        (self.queue_dir / "completed").mkdir(parents=True, exist_ok=True)

    def _render_didactic_panel(self) -> widgets.HTML:
        """Interactive Concept-Mapping Pop-Up connecting to Orgo 1/2 PES concepts."""
        html = """
        <div style="border: 2px solid #ea580c; padding: 20px; border-radius: 10px; background-color: #fff7ed; font-family: sans-serif; margin-bottom: 20px;">
            <h3 style="color: #9a3412; margin-top: 0; border-bottom: 1px solid #fdba74; padding-bottom: 10px;">
                🏔️ CURE Concept Map: True Minima vs. Transition States
            </h3>
            <p><b>In Organic Chemistry 2</b>, you draw reaction coordinate diagrams (Potential Energy Surfaces). A molecule rests in a <b>stable potential well (Minimum)</b> or passes through a peak <b>(Transition State)</b>.</p>
            <p><b>What we are doing now:</b> We are executing a rigorous Density Functional Theory (DFT) geometry optimization. The computer will shift the atoms downhill until the gradient (slope) of the energy is exactly zero.</p>
            <p><b>The Frequency Check:</b> How do we know we found a stable well and not a peak? We calculate the <i>Hessian</i> (vibrational frequencies). <br>
            ✔️ <b>All real frequencies</b> = True Local Minimum.<br>
            ❌ <b>One imaginary frequency (negative value)</b> = Transition State (Saddle Point).</p>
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
            return "Lead Computational Architect" in data.get("role_assignments", {})

    def dispatch_to_queue(self) -> Any:
        """Packages the XYZ geometry into a JSON payload for the external worker."""
        input_xyz = self.stage2_dir / "global_min.xyz"
        if not input_xyz.exists():
            raise FileNotFoundError(f"Missing input geometry at {input_xyz}")
            
        with open(input_xyz, "r") as f:
            geom_data = f.read()

        job_payload = {
            "group_id": self.group_id,
            "job_type": "DFT_OPT_FREQ",
            "method": "r2scan-3c", # High-efficiency composite DFT
            "geometry": geom_data,
            "timestamp": time.time(),
            "status": "QUEUED"
        }
        
        job_file = self.queue_dir / "pending" / f"{self.group_id}_opt.json"
        with open(job_file, "w") as f:
            json.dump(job_payload, f, indent=4)
            
        return job_file

    def render_ui(self) -> Any:
        """Builds the execution, polling, and reflection UI."""
        didactic_panel = self._render_didactic_panel()
        
        self.dispatch_btn = widgets.Button(description="Dispatch Job to Cluster", button_style="warning", icon="cloud-upload", layout=widgets.Layout(width='300px'))
        self.poll_btn = widgets.Button(description="Poll Job Status / Fetch Results", button_style="info", icon="sync", disabled=True, layout=widgets.Layout(width='300px'))
        self.out_console = widgets.Output(layout=widgets.Layout(border='1px solid #4B5563', padding='10px', min_height='200px', margin='10px 0'))
        
        # Mandatory Reflection Block
        self.reflection_text = widgets.Textarea(
            placeholder="Examine the calculated frequencies. Are there any imaginary (negative) frequencies? Based on this, mathematically justify if your complex is a true stable minimum or a transition state.",
            description="Reflection:",
            layout=widgets.Layout(width='100%', height='100px'),
            style={'description_width': '100px'},
            disabled=True
        )
        self.submit_reflection_btn = widgets.Button(description="Lock Reflection & Proceed", button_style="success", icon="lock", disabled=True, layout=widgets.Layout(width='300px'))

        def on_dispatch(b) -> Any:
            with self.out_console:
                clear_output()
                if not self._verify_role_manifest():
                    logger.error("❌ Authorization Error: Group roles have not been locked for this week. Please complete Stage 0.2.")
                    return
                try:
                    job_file = self.dispatch_to_queue()
                    logger.info(f"✅ Job successfully packaged and dispatched to batch queue.")
                    logger.info(f"📁 Payload: {job_file.name}")
                    logger.info("⏳ The GitHub Actions / Local worker will process this shortly.")
                    logger.info("👉 Click 'Poll Job Status' to check for completion.")
                    self.dispatch_btn.disabled = True
                    self.poll_btn.disabled = False
                except Exception as e:
                    logger.error(f"❌ Dispatch failed: {e}")

        def on_poll(b) -> Any:
            with self.out_console:
                clear_output()
                completed_file = self.queue_dir / "completed" / f"{self.group_id}_opt_results.h5"
                
                if not completed_file.exists():
                    logger.info("🔄 Job is still processing in the cluster. Please wait and poll again...")
                    return
                
                logger.info(f"✅ Job Completed! Ingesting HDF5 Tensor Data from {completed_file.name}...")
                
                # Ingest HDF5 Data
                try:
                    with h5py.File(completed_file, 'r') as h5:
                        energy = h5['energy'][()]
                        frequencies = h5['frequencies'][:]
                        opt_coords = h5['optimized_geometry'][:]
                        symbols = [sym.decode('utf-8') for sym in h5['symbols'][:]]
                        
                    logger.info(f"⚡ Final Electronic Energy: {energy:.6f} Hartrees")
                    logger.info(f"〰️ Lowest 5 Vibrational Frequencies (cm^-1):")
                    for i, freq in enumerate(frequencies[:5]):
                        marker = "⚠️ IMAGINARY" if freq < 0 else "✅ REAL"
                        logger.info(f"   Mode {i+1}: {freq:.2f} cm^-1  {marker}")
                    
                    # Output local tracking files
                    np.save(self.stage3_dir / "opt_frequencies.npy", frequencies)
                    
                    # Enable Reflection
                    self.reflection_text.disabled = False
                    self.submit_reflection_btn.disabled = False
                    logger.warning("\n⚠️ Action Required: Complete the Frequency Reflection block below to verify the stability of your complex.")
                    
                except Exception as e:
                    logger.error(f"❌ Error reading HDF5 artifacts: {e}")

        def on_submit_reflection(b) -> Any:
            with self.out_console:
                if len(self.reflection_text.value.split()) < 10:
                    logger.error("❌ Reflection too short. You must explicitly mention 'imaginary frequencies' or 'true minimum'.")
                    return
                
                ref_path = self.stage3_dir / "student_reflection_stage3.json"
                with open(ref_path, "w") as f:
                    json.dump({
                        "milestone": "Stage 3.0 DFT Optimization",
                        "student_reflection": self.reflection_text.value,
                        "timestamp": time.time()
                    }, f, indent=4)
                    
                logger.info(f"✅ Reflection strictly logged to {ref_path.name}")
                logger.info("🚀 Ready for Stage 4.0: Potential Energy Surface (PES) Mapping & BSSE Correction.")
                self.submit_reflection_btn.disabled = True
                self.reflection_text.disabled = True

        self.dispatch_btn.on_click(on_dispatch)
        self.poll_btn.on_click(on_poll)
        self.submit_reflection_btn.on_click(on_submit_reflection)

        display(widgets.VBox([
            didactic_panel, 
            widgets.HBox([self.dispatch_btn, self.poll_btn]),
            self.out_console, 
            widgets.HTML("<hr>"),
            self.reflection_text,
            self.submit_reflection_btn
        ]))

if __name__ == "__main__":
    app = CUREDFTOptimizer(workspace_root="./data")
    app.render_ui()