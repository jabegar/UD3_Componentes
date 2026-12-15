import sys
from PySide6.QtWidgets import QApplication, QWidget, QVBoxLayout
from componentes.tarjeta_tarea import TarjetaTarea

app = QApplication(sys.argv)

ventana = QWidget()
ventana.setWindowTitle("Plan de estudio")

layout = QVBoxLayout(ventana)

tarea1 = TarjetaTarea(
    "Estudiar Python",
    "Repasar clases y objetos"
)

tarea2 = TarjetaTarea(
    "Practicar PySide6",
    "Crear una interfaz con widgets"
)

tarea3 = TarjetaTarea(
    "Documentar el componente",
    "Añadir docstrings a la clase y a sus métodos públicos"
)
tarea3.set_texto_boton("Marcar como documentado")

layout.addWidget(tarea1)
layout.addWidget(tarea2)
layout.addWidget(tarea3)

ventana.resize(420, 300)
ventana.show()

sys.exit(app.exec())
