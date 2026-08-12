import logging
logger = logging.getLogger(__name__)
# Copyright 2026 CoChem Project Family. All rights reserved.
# Apache License 2.0
# Stage 0.3 - CoChem-CURE Automated Volume Checkpointing Daemon

import os
import time
import glob
import tarfile
import threading
import datetime
from pathlib import Path
from typing import Any

class CoChemCUREBackupDaemon:
    """
    An asynchronous daemon that creates periodic compressed snapshots 
    of student workspaces to protect against kernel or container crashes.
    """
    def __init__(self, target_dirs=None, backup_dest="/workspace/backups", interval_sec=1800, keep_last=5) -> None:
        # Default to the 6 student cohort directories and the shared data registry
        if target_dirs is None:
            self.target_dirs = [Path(f"/workspace/group_{i}") for i in range(1, 7)] + [Path("/workspace/cochem_cure_data")]
        else:
            self.target_dirs = [Path(p) for p in target_dirs]
            
        self.backup_dest = Path(backup_dest)
        self.interval_sec = interval_sec
        self.keep_last = keep_last
        self.is_running = False
        self.thread = None

    def _prune_old_backups(self) -> Any:
        """Maintains disk space by deleting checkpoints older than the keep_last limit."""
        search_pattern = str(self.backup_dest / "checkpoint_*.tar.gz")
        backups = sorted(glob.glob(search_pattern), key=os.path.getmtime)
        
        while len(backups) > self.keep_last:
            oldest = backups.pop(0)
            try:
                os.remove(oldest)
            except Exception as e:
                logger.error(f"❌ [Backup Daemon] Failed to prune {oldest}: {e}")

    def _backup_routine(self) -> Any:
        """The core backup loop running safely outside the main notebook thread."""
        self.backup_dest.mkdir(parents=True, exist_ok=True)
        logger.info(f"🛡️ [Backup Daemon] Active. Snapshotting active silos every {self.interval_sec // 60} minutes.")
        
        while self.is_running:
            timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
            backup_filename = self.backup_dest / f"checkpoint_{timestamp}.tar.gz"
            
            try:
                # Execute non-blocking tar compression
                with tarfile.open(backup_filename, "w:gz") as tar:
                    for target in self.target_dirs:
                        if target.exists():
                            # arcname prevents preserving the absolute '/workspace/' path in the zip
                            tar.add(target, arcname=target.name)
                            
                # Prune to avoid GitHub Action/Host node storage exhaustion
                self._prune_old_backups()
                
            except Exception as e:
                logger.error(f"❌ [Backup Daemon] Snapshot failed: {e}")
            
            # Sleep in 1-second ticks so the thread can be gracefully stopped mid-interval
            for _ in range(self.interval_sec):
                if not self.is_running:
                    break
                time.sleep(1)

    def start(self) -> Any:
        """Launches the daemon thread."""
        if not self.is_running:
            self.is_running = True
            # daemon=True ensures this thread doesn't block container shutdown
            self.thread = threading.Thread(target=self._backup_routine, daemon=True)
            self.thread.start()
            return True
        return False

    def stop(self) -> Any:
        """Gracefully halts the daemon thread."""
        if self.is_running:
            logger.info("🛑 [Backup Daemon] Gracefully shutting down...")
            self.is_running = False
            if self.thread:
                self.thread.join(timeout=2)
            return True
        return False

# --- UI Integration Wrapper ---
def launch_checkpointing(interval_minutes=30) -> Any:
    """
    Helper function to be called in the Jupyter Notebook to start the protection layer.
    """
    daemon = CoChemCUREBackupDaemon(interval_sec=interval_minutes * 60)
    daemon.start()
    return daemon

if __name__ == "__main__":
    # Test block
    logger.info("Initiating test sequence for CoChem CURE Checkpointing...")
    test_daemon = launch_checkpointing(interval_minutes=0.1)  # 6 second interval for test
    time.sleep(15)
    test_daemon.stop()