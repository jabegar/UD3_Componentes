import subprocess
from pathlib import Path

carpeta = Path(__file__).resolve().parent
python_venv = carpeta / ".venv" / "Scripts" / "python.exe"

subprocess.run(
    [str(python_venv), "-m", "pytest", "-v", "-p", "no:cacheprovider"],
    cwd=carpeta,
)
