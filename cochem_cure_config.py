import logging
logger = logging.getLogger(__name__)
# cochem_canvas_target: cochem_cure_config.py
"""
Configuration module for CoChem-CURE.
Handles all configuration settings for the CURE system.
"""

import json
import os
from pathlib import Path
from typing import Any

class CUREConfig:
    """
    Configuration class for CoChem-CURE system.
    """
    
    def __init__(self, config_file: str = "cochem_cure_config.json") -> None:
        """Initialize configuration."""
        self.config_file = config_file
        self.config = self._load_config()
        
    def _get_artifact_dir(self) -> Path:
        """Get the artifact directory from environment or default to home for research reproducibility."""
        env_target = os.environ.get("COCHEM_ARTIFACT_DIR")
        if env_target:
            return Path(env_target)
        else:
            return Path.home() / "CoChem_Artifacts"
            
    def _load_config(self) -> dict:
        """Load configuration from file."""
        try:
            with open(self.config_file, 'r') as f:
                return json.loads(f.read())
        except FileNotFoundError:
            # Return default configuration
            return self._get_default_config()
        except json.JSONDecodeError as e:
            logger.error(f"❌ Error loading config: {e}")
            return self._get_default_config()
            
    def _get_default_config(self) -> dict:
        """Get default configuration values with scientific reproducibility in mind."""
        artifact_dir = self._get_artifact_dir()
        return {
            "project_name": "CoChem-CURE",
            "version": "0.1.0",
            "data_dir": str(artifact_dir / "CURE" / "data"),
            "analysis": {
                "max_commit_history": 100,
                "min_complexity_score": 0.5,
                "weighting": {
                    "lines_of_code": 0.3,
                    "ast_complexity": 0.4,
                    "commit_frequency": 0.3
                }
            },
            "reporting": {
                "output_format": "pdf",
                "include_visualizations": True,
                "generate_summary": True
            },
            "telemetry": {
                "enable_git_auditing": True,
                "enable_ast_analysis": True,
                "log_level": "INFO"
            }
        }
        
    def get(self, key: str, default=None) -> Any:
        """Get configuration value by key."""
        return self.config.get(key, default)
        
    def set(self, key: str, value) -> Any:
        """Set configuration value."""
        self.config[key] = value
        self._save_config()
        
    def _save_config(self) -> Any:
        """Save current configuration to file."""
        with open(self.config_file, 'w') as f:
            json.dump(self.config, f, indent=2)
            
    def update_from_dict(self, updates: dict) -> Any:
        """Update configuration from dictionary."""
        self.config.update(updates)
        self._save_config()

def get_cure_config(config_file: str = "cochem_cure_config.json") -> CUREConfig:
    """Helper method for downstream modules to fetch the active CURE config."""
    return CUREConfig(config_file)

def main() -> Any:
    """Main entry point for configuration module."""
    logger.info("Initializing CoChem-CURE Configuration")
    
    config = CUREConfig()
    logger.info("Current configuration:", config.config)

if __name__ == "__main__":
    main()