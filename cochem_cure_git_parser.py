# Copyright 2026 CoChem Project Family. All rights reserved.
# Apache License 2.0
# Stage 2.0 - CoChem-CURE Git Temporal Collusion Parser (Suggestion 21)

import subprocess
from pathlib import Path
from typing import Dict, Any, List, Union, Optional

class GitCollusionParser:
    """
    Parses git commit history to detect temporal collusion between student authors
    (commits pushed by different authors within <15 seconds of each other).
    """
    def __init__(self, collusion_threshold_s: float = 15.0):
        self.collusion_threshold_s = collusion_threshold_s

    def parse_repository(self, repo_path: Union[str, Path]) -> Dict[str, Any]:
        """
        Parses git log for commits, timestamps, and authors.
        Returns detailed commit statistics and any detected temporal collusion flags.
        """
        path = Path(repo_path)
        if not path.exists():
            return {"status": "error", "message": f"Path {repo_path} does not exist", "commits": [], "collusion_flags": []}

        try:
            res = subprocess.run(
                ["git", "log", "--pretty=format:%H|%an|%at"],
                cwd=path,
                capture_output=True,
                text=True,
                check=True
            )
            raw_logs = res.stdout.strip().split("\n") if res.stdout.strip() else []
        except Exception:
            # Not a git repo or git command failed
            return {
                "status": "warning",
                "message": "Git log unavailable or not a git repository",
                "total_commits": 0,
                "authors": {},
                "commits": [],
                "collusion_flags": []
            }

        commits = []
        author_counts: Dict[str, int] = {}

        for line in raw_logs:
            if not line.strip():
                continue
            parts = line.split("|")
            if len(parts) >= 3:
                commit_hash, author, ts_str = parts[0], parts[1], parts[2]
                try:
                    ts = float(ts_str)
                except ValueError:
                    ts = 0.0
                commits.append({"hash": commit_hash, "author": author, "timestamp": ts})
                author_counts[author] = author_counts.get(author, 0) + 1

        # Sort commits chronologically by timestamp
        commits.sort(key=lambda c: c["timestamp"])

        collusion_flags = []
        for i in range(len(commits) - 1):
            c1 = commits[i]
            c2 = commits[i + 1]
            if c1["author"] != c2["author"]:
                dt = abs(c2["timestamp"] - c1["timestamp"])
                if dt < self.collusion_threshold_s:
                    collusion_flags.append({
                        "type": "TEMPORAL_COLLUSION",
                        "author_1": c1["author"],
                        "author_2": c2["author"],
                        "commit_1": c1["hash"],
                        "commit_2": c2["hash"],
                        "time_delta_seconds": dt
                    })

        return {
            "status": "success",
            "total_commits": len(commits),
            "authors": author_counts,
            "commits": commits,
            "collusion_flags": collusion_flags
        }
