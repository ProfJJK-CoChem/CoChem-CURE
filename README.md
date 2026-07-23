# **CoChem-CURE: Course-Based Undergraduate Research**

## **Overview**

**CoChem-CURE** bridges the gap between standard lab environments and true primary literature research. It orchestrates group-based computational workflows, explicitly designed to identify and isolate inactive group members ("free-riders").

## **Features & Analytics**

* **AST-Weighted Git Telemetry:** CURE doesn't just count lines of code (which encourages students to pad their notebooks with empty comments). It merges Git commit logs with AST complexity analysis. If a student commits 500 lines of markdown, but their partner commits 50 lines of highly complex mathematical logic, CURE's Individual Contribution Index (ICI) accurately weights the workload.  
* **The FAIR Output Loop:** CURE enforces that all student data must be exportable. It wraps the raw group calculations (run on CoChem-TORQ or TOPOS) into an automated LaTeX compiler, generating a standardized Supporting Information (SI) document identical to JACS/JCTC requirements.

## **Installation & Execution**

This module operates passively over an active research project.

git clone \[https://github.com/CoChem/CoChem-CURE.git\](https://github.com/CoChem/CoChem-CURE.git)  
cd CoChem-CURE  
\# Run the Git Auditor against a student repository  
python cochem\_cure\_eval.py \--target\_repo ../Student\_Group\_4  
