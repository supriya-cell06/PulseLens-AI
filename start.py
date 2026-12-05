import os
import sys
import subprocess
import threading
import time
import webbrowser
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent
VENV_DIR = ROOT_DIR / "venv"
REQ_FILE = ROOT_DIR / "backend" / "requirements.txt"
IS_WINDOWS = os.name == "nt"

VENV_PYTHON = VENV_DIR / ("Scripts/python.exe" if IS_WINDOWS else "bin/python")


def run_cmd(cmd):
    subprocess.check_call(cmd, cwd=str(ROOT_DIR))


def ensure_venv():
    if not VENV_PYTHON.exists():
        print("[PulseLens AI] Creating virtual environment...")
        run_cmd([sys.executable, "-m", "venv", str(VENV_DIR)])

    print("[PulseLens AI] Checking/installing dependencies...")
    run_cmd([str(VENV_PYTHON), "-m", "pip", "install", "--quiet", "-r", str(REQ_FILE)])


def open_browser_later():
    time.sleep(2.0)
    webbrowser.open("http://127.0.0.1:8000")


def main():
    os.chdir(str(ROOT_DIR))
    ensure_venv()
    print("\n[PulseLens AI] Starting Precision Pro server at http://127.0.0.1:8000")
    print("[PulseLens AI] Press Ctrl+C to stop.\n")
    threading.Thread(target=open_browser_later, daemon=True).start()
    run_cmd([
        str(VENV_PYTHON), "-m", "uvicorn",
        "backend.main:app",
        "--host", "127.0.0.1",
        "--port", "8000",
        "--reload",
    ])


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n[PulseLens AI] Server stopped.")
