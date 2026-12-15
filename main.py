import sys
from PySide6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QScrollArea, QLabel
)
from PySide6.QtCore import Slot
from tarjeta_tarea import TarjetaTarea

contador = 0

@Slot(str)
def mostrar_tarea_completada(titulo):
    lbl_mensaje.setText(f"Última tarea completada: {titulo}")
    global contador
    contador += 1
    lbl_contador.setText(f"Tareas completadas: {contador}")
    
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

contenedor = QWidget()
layout_tarjetas = QVBoxLayout(contenedor)


tarjetas = [tarea1, tarea2, tarea3, tarea4,
            tarea5, tarea6, tarea7, tarea8]
for tarjeta in tarjetas:
    tarjeta.tarea_completada.connect(
    mostrar_tarea_completada
)
    layout_tarjetas.addWidget(tarjeta)
    layout_tarjetas.addStretch()


scroll = QScrollArea()
scroll.setWidget(contenedor)
scroll.setWidgetResizable(True)

layout.addWidget(scroll)

lbl_contador = QLabel(f"Tareas compleadas: {contador}")
layout.addWidget(lbl_contador)

lbl_mensaje = QLabel("Todavía no se ha completado ninguna tarea")
layout.addWidget(lbl_mensaje)

ventana.resize(420, 350)
ventana.show()

sys.exit(app.exec())