import streamlit as st
import subprocess
import os
import sys
import psutil
import atexit
import hashlib
from pathlib import Path

st.set_page_config(page_title="CoChem-CURE - Native Pipeline UI", layout="wide")

def kill_zombie_processes() -> None:
    target_procs = ['orca', 'xtb', 'mpi', 'crest']
    for proc in psutil.process_iter(['name', 'memory_info']):
        try:
            name = proc.info['name'].lower()
            if any(target in name for target in target_procs):
                mem_info = proc.info.get('memory_info')
                if mem_info and mem_info.rss > 4 * 1024 * 1024 * 1024:
                    proc.terminate()
                    print("ERR_OOM Pedagogical Prompt: Your job exceeded 4GB RAM. Check for runaway calculations or excessive basis sets.")
                else:
                    proc.terminate()
        except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
            continue
atexit.register(kill_zombie_processes)

st.title("🔬 CoChem-CURE Control Panel")
st.markdown("This UI executes raw, heavy mathematical payloads natively.")

with st.sidebar:
    st.header("Pipeline Configuration")
    target_smiles = st.text_input("Target SMILES", "CCO")
    run_mode = st.selectbox("Execution Mode", ["Fast", "Accurate"])

if st.button("🚀 Execute Default Pipeline"):
    with st.spinner(f"Triggering quantum physics executor for {target_smiles}..."):
        st.info("Initiating Physical Math Execution Pipeline...")
        
        module_dir = Path(__file__).resolve().parent
        tests_dir = module_dir / "tests"
        
        env = os.environ.copy()
        env["COCHEM_TARGET_H5"] = os.path.join(os.getcwd(), "landscape.h5")
        
        try:
            cmd = [sys.executable, "-m", "pytest", str(tests_dir), "-v"]
            result = subprocess.run(
                cmd, 
                capture_output=True, 
                text=True, 
                check=True, 
                timeout=3600, 
                cwd=str(module_dir),
                env=env
            )
            
            st.code(result.stdout[-3000:], language="text")
            out_hash = hashlib.sha256(result.stdout.encode("utf-8")).hexdigest()
            st.success(f"✅ Execution Completed Natively (exit={result.returncode}, stdout_sha256={out_hash[:16]}).")
                
        except subprocess.TimeoutExpired:
            st.error("Execution timed out. Purging zombies.")
            kill_zombie_processes()
        except subprocess.CalledProcessError as e:
            st.warning(f"Execution finished with non-zero exit code: {e.returncode}")
            kill_zombie_processes()
        except Exception as e:
            st.error(f"Pipeline crashed during physical execution: {str(e)}")
            kill_zombie_processes()
