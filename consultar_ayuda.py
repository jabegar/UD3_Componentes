import subprocess
from pathlib import Path

carpeta = Path(__file__).resolve().parent
python_venv = carpeta / ".venv" / "Scripts" / "python.exe"

codigo = """
import pydoc
pydoc.pager = lambda texto, titulo='': print(pydoc.plain(texto))
from componentes.tarjeta_tarea import TarjetaTarea
print(TarjetaTarea.__doc__)
help(TarjetaTarea.__init__)
help(TarjetaTarea.set_estado)
"""

subprocess.run([str(python_venv), "-c", codigo], cwd=carpeta)
