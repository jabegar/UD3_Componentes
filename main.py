import sys
from PySide6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout
)
from tarjeta_tarea import TarjetaTarea

app = QApplication(sys.argv)

ventana = QWidget()
ventana.setWindowTitle("Mis tareas")

layout = QVBoxLayout(ventana)

tarea1 = TarjetaTarea(
    "Preparar presentación",
    "Crear las diapositivas del proyecto."
)

tarea2 = TarjetaTarea(
    "Revisar documentación",
    "Comprobar los documentos antes de entregar.",
    "Completada"
)

tarea3 = TarjetaTarea(
    "Preparar examen",
    "Resolver los ejercicios de repaso.",
    "En progreso"
)

tarea4 = TarjetaTarea(
    "Formatear el ordenador",
    "Formatear el ordenador y reinstalar windows"
)

tarea5 = TarjetaTarea(
    "Limpiar el suelo",
    "Barrer y fregar todo el suelo",
    "Completada"
)

tarea6 = TarjetaTarea(
    "Tarea de prueba 6",
    "Esta es la tarea de prueba numero 6",
    "En progreso"
)

tarea7 = TarjetaTarea(
    "Sacar a pasear al ornitorrinco",
    "Poner collar al ornitorrinco y dar un paseo con el"
)

tarea8 = TarjetaTarea(
    "Acicalar al hipogrifo",
    "Coger un cepillo y peinar al hipogrifo del establo",
    "Completada"
)

tarea1.set_titulo("Presentación de la UD3")
tarea1.set_descripcion("Preparar cinco diapositivas.")
tarea2.set_estado("En progreso")
tarea3.set_texto_boton("Revisar tarea")

layout.addWidget(tarea1)
layout.addWidget(tarea2)
layout.addWidget(tarea3)
layout.addWidget(tarea4)
layout.addWidget(tarea5)
layout.addWidget(tarea6)
layout.addWidget(tarea7)
layout.addWidget(tarea8)

ventana.resize(420, 350)
ventana.show()

sys.exit(app.exec())