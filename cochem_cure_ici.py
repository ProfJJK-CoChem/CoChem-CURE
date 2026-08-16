import logging
logger = logging.getLogger(__name__)
# Copyright 2026 CoChem Project Family. All rights reserved.
# Apache License 2.0
# Stage 2.0 - CoChem-CURE Individual Contribution Index (ICI) Engine (Suggestion 22)

import csv
from pathlib import Path
from typing import Dict, Any, List, Union

class ICICalculator:
    """
    Calculates student Individual Contribution Index (ICI) scores (0–100 scale)
    combining commit frequency/additions (40%) and AST code complexity (60%).
    Outputs free_rider_flags.csv for ICI < 30.0.
    """
    def __init__(self, git_weight: float = 0.40, ast_weight: float = 0.60, threshold: float = 30.0) -> None:
        self.git_weight = git_weight
        self.ast_weight = ast_weight
        self.threshold = threshold

    def calculate_ici_scores(self, git_author_commits: Dict[str, int], ast_author_nodes: Dict[str, int], error_recoveries: Dict[str, int] = None) -> Dict[str, Dict[str, float]]:
        """
        Calculates normalized ICI scores for all authors present in git or AST records.
        """
        if error_recoveries is None:
            error_recoveries = {}

        all_authors = set(git_author_commits.keys()).union(set(ast_author_nodes.keys())).union(set(error_recoveries.keys()))
        if not all_authors:
            return {}

        max_commits = max(git_author_commits.values()) if git_author_commits else 1
        max_nodes = max(ast_author_nodes.values()) if ast_author_nodes else 1

        if max_commits <= 0:
            max_commits = 1
        if max_nodes <= 0:
            max_nodes = 1

        results = {}
        for author in all_authors:
            commits = git_author_commits.get(author, 0)
            nodes = ast_author_nodes.get(author, 0)
            recoveries = error_recoveries.get(author, 0)

            git_norm = min(1.0, commits / max_commits)
            ast_norm = min(1.0, nodes / max_nodes)

            # ICI Error Resilience: generate a hidden resilience score from ERR_SCF_NONCONV recoveries
            resilience_bonus = min(20.0, recoveries * 5.0)

            ici_score = round((git_norm * self.git_weight + ast_norm * self.ast_weight) * 100.0 + resilience_bonus, 2)
            is_free_rider = ici_score < self.threshold

            results[author] = {
                "commits": commits,
                "ast_nodes": nodes,
                "error_recoveries": recoveries,
                "git_normalized": round(git_norm, 4),
                "ast_normalized": round(ast_norm, 4),
                "ici_score": ici_score,
                "is_free_rider": is_free_rider
            }

        return results

    def export_ici_report(self, ici_results: Dict[str, Dict[str, float]], output_dir: Union[str, Path]) -> Path:
        """
        Exports free_rider_flags.csv for students with ICI < threshold.
        """
        out_dir = Path(output_dir)
        out_dir.mkdir(parents=True, exist_ok=True)
        csv_path = out_dir / "free_rider_flags.csv"

        with open(csv_path, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["author", "commits", "ast_nodes", "ici_score", "free_rider_flag"])
            for author, metrics in ici_results.items():
                writer.writerow([
                    author,
                    metrics["commits"],
                    metrics["ast_nodes"],
                    metrics["ici_score"],
                    "FLAGGED" if metrics["is_free_rider"] else "OK"
                ])

        return csv_path
