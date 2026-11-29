"""Regression tests for Priority-1 CHEM 490 ORCA 6.1.1 VPT2 guide & TORQ CLI repairs."""
from __future__ import annotations

import re

from cochem_cure import provider


def test_chem490_guide_fixes_orca6_b3lyp_d4_syntax_and_two_step_vpt2() -> None:
    """FRIC-08 & FRIC-09: ORCA 6 input decks must use space-separated '! B3LYP D4' and separate TightOpt from VPT2."""
    pw = provider.get_course_pathway("CHEM490")
    guide = pw["guide_markdown"]

    orca_blocks = re.findall(r"```orca\s*\n(.*?)```", guide, flags=re.DOTALL)
    assert len(orca_blocks) >= 3, "Expected revDSD opt + two-step B3LYP D4 TightOpt & VPT2 decks"

    for block in orca_blocks:
        assert "! B3LYP-D4" not in block, f"Hyphenated '! B3LYP-D4' fails in ORCA 6.1.1:\n{block}"
        for line in block.splitlines():
            stripped = line.strip()
            if stripped.startswith("!"):
                has_opt = bool(re.search(r"\b(?:Tight|VeryTight)?Opt\b", stripped, re.IGNORECASE))
                has_vpt2 = bool(re.search(r"\bVPT2\b", stripped, re.IGNORECASE))
                assert not (has_opt and has_vpt2), (
                    f"Combining Opt and VPT2 on one ORCA 6.1.1 input line silently skips VPT2: {stripped}"
                )

    assert any("! B3LYP D4" in blk and "TightOpt" in blk for blk in orca_blocks)
    assert any("! B3LYP D4" in blk and "VPT2" in blk for blk in orca_blocks)
    assert "cochem-torq recipes" in guide
    assert "activate_cochem_wsl.sh" not in guide
    assert "CoChem_Workstation_Direct" not in guide

    p312 = provider.get_course_pathway("CHEM312")
    assert "activate_cochem_wsl.sh" not in p312["guide_markdown"]
    assert "CoChem_Workstation_Direct" not in p312["guide_markdown"]
    assert "GitHub Actions" in p312["guide_markdown"]
    assert "GitHub Codespaces" in p312["guide_markdown"]
