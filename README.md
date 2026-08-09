# **CoChem-CURE: Course-Based Undergraduate Research Experience**

## **Overview**

**CoChem-CURE** bridges the gap between undergraduate laboratory coursework and open-ended scientific research. It coordinates group-based computational chemistry workflows, tracks student contribution metrics, and provides tools for instructors to identify free-riders and evaluate scientific efforts.

---

## **Key Pedagogical Features**

* **AST-Weighted Git Telemetry:** CURE parses Python scripts and notebooks using an Abstract Syntax Tree (AST) parser to count actual structural logic (such as loops, assignments, and math calls) added by each author. By coupling this with Git commit logs, the Individual Contribution Index (ICI) evaluates actual intellectual contribution rather than empty comments or line additions.
* **The Jupyter-Wasm Valency Guard:** Validates coordinates locally within the browser, intercepting impossible structural setups (e.g. pentavalent carbon) before dispatching to heavy calculations.

---

## **File Topology & Core Scripts**

CURE consists of the following key Python scripts:

1. **[cochem_cure_main.py](file:///d:/GitHub-Repo/CoChem-CURE/cochem_cure_main.py)** (Central System Orchestrator):
   * Central entry point managing local output structures, logs, and triggers.

2. **[cochem_cure_config.py](file:///d:/GitHub-Repo/CoChem-CURE/cochem_cure_config.py)** (Configuration manager):
   * Establishes default project paths, data silos, and analysis weights.

3. **[cochem_cure_eval.py](file:///d:/GitHub-Repo/CoChem-CURE/cochem_cure_eval.py)** (Git & AST Telemetry Auditor):
   * Interactive Jupyter widgets dashboard evaluating the ICI and flagging free-rider risks.

4. **[cochem_cure_onboard.py](file:///d:/GitHub-Repo/CoChem-CURE/cochem_cure_onboard.py)** & **[cochem_cure_intake.py](file:///d:/GitHub-Repo/CoChem-CURE/cochem_cure_intake.py)**:
   * Coordinates group creation and molecule ingestion.

5. **[cochem_cure_opt.py](file:///d:/GitHub-Repo/CoChem-CURE/cochem_cure_opt.py)**, **[cochem_cure_dft.py](file:///d:/GitHub-Repo/CoChem-CURE/cochem_cure_dft.py)**, **[cochem_cure_pes.py](file:///d:/GitHub-Repo/CoChem-CURE/cochem_cure_pes.py)**, and **[cochem_cure_spec.py](file:///d:/GitHub-Repo/CoChem-CURE/cochem_cure_spec.py)**:
   * Emulates localized geometry optimizations, DFT calculations, and spectroscopic analyses.

6. **[cochem_cure_laser.py](file:///d:/GitHub-Repo/CoChem-CURE/cochem_cure_laser.py)**:
   * Handles excited-state photolysis simulations.

---

## **Workflow & How to Run**

To configure the CURE module and perform audits:

1. **Launch the Central Orchestrator Loop**:
   Initialize directories and trace active runs:
   ```bash
   python cochem_cure_main.py
   ```

2. **Audit Student Git & AST History (Jupyter Notebook)**:
   In an active notebook, load and draw the telemetry auditor panel:
   ```python
   from cochem_cure_eval import CURETelemetryAuditor
   auditor = CURETelemetryAuditor(group_id="Group 1", workspace_root="./data")
   auditor.render_ui()
   ```
   Click the **Run AST & Git Telemetry Audit** button to parse the logs and output results to `free_rider_flags.csv`.
