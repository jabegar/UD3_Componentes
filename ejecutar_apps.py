import subprocess
from pathlib import Path

carpeta = Path(__file__).resolve().parent
python_venv = carpeta / ".venv" / "Scripts" / "python.exe"

ventanas = {
    "main.py": "420x450+250+150",
    "ejemplo_reutilizacion.py": "420x450+750+150",
}

for archivo, geometria in ventanas.items():
    subprocess.Popen(
        [str(python_venv), archivo, "-qwindowgeometry", geometria],
        cwd=carpeta,
    )
