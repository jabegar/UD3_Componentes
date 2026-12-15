import subprocess
from pathlib import Path

carpeta = Path(__file__).resolve().parent
python_venv = carpeta / ".venv" / "Scripts" / "python.exe"

subprocess.Popen(
    [str(python_venv), "taskboard.py", "-qwindowgeometry", "450x500+500+120"],
    cwd=carpeta,
)
