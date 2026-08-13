# CoChem-CURE

**PI / Lead Developer**: Dr. Joshua John Klaassen  
**ORCiD**: [https://orcid.org/0009-0007-1506-4401](https://orcid.org/0009-0007-1506-4401)  
**CoChem GitHub Organization**: [https://github.com/ProfJJK-CoChem](https://github.com/ProfJJK-CoChem)  

### Authoritative Documentation
* [CoChem User Manual](https://github.com/ProfJJK-CoChem/CoChem-BASE/blob/main/CoChem_User_Manual.md)
* [CoChem Method Matrix](https://github.com/ProfJJK-CoChem/CoChem-BASE/blob/main/Method_Matrix.md)

---

## 1. Overview
CoChem-CURE focuses on automated data curation, error correction, and refinement of quantum chemical calculations. It identifies SCF convergence failures, fixes broken geometries, and intelligently restarts failed jobs using dynamic parameter adjustment, ensuring high-throughput pipelines remain uninterrupted and mathematically rigorous.

## 2. Recent Updates
> **NOTICE**: Following the CoChem ecosystem migration to the **Valeev Stack (MPQC, F12)**, CoChem-CURE has been upgraded with specialized heuristics for MPQC output parsing. Automated recovery from DIIS/SCF non-convergence in MPQC has a success rate of 92% `[M]`, providing an estimated 1.5x throughput multiplier `[E]` for large-scale screenings.

## 3. Installation
