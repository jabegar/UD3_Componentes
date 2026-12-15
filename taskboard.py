import sys
from PySide6.QtWidgets import (
    QApplication, QWidget, QLabel, QVBoxLayout, QScrollArea
)
from componentes.tarjeta_tarea import TarjetaTarea


class TaskBoard(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("TaskBoard – Gestor de tareas")

        self.total_completadas = 0

        datos_tareas = [
            ("Revisar el correo de clientes",
             "Responder las consultas pendientes del buzón de soporte."),
            ("Preparar la reunión semanal",
             "Redactar el orden del día y enviarlo al equipo."),
            ("Actualizar el inventario",
             "Registrar las entradas y salidas de material del almacén."),
            ("Diseñar la nueva portada web",
             "Crear una propuesta de diseño para la página principal."),
            ("Corregir errores del formulario",
             "Solucionar los fallos de validación del formulario de contacto."),
            ("Hacer copia de seguridad",
             "Guardar una copia de los documentos del servidor."),
            ("Formar al nuevo compañero",
             "Explicar el funcionamiento de las herramientas internas."),
            ("Enviar el informe mensual",
             "Resumir las tareas realizadas durante el mes."),
        ]

        self.tarjetas = []

        lbl_titulo = QLabel("TaskBoard – Gestor de tareas")
        lbl_titulo.setObjectName("tituloTaskBoard")

        contenedor = QWidget()
        layout_tarjetas = QVBoxLayout(contenedor)

        for titulo, descripcion in datos_tareas:
            tarjeta = TarjetaTarea(titulo, descripcion)
            tarjeta.tarea_completada.connect(self.mostrar_tarea_completada)
            layout_tarjetas.addWidget(tarjeta)
            self.tarjetas.append(tarjeta)

        layout_tarjetas.addStretch()

        scroll = QScrollArea()
        scroll.setWidget(contenedor)
        scroll.setWidgetResizable(True)

        self.lbl_contador = QLabel()
        self.lbl_ultima = QLabel("Última tarea completada: ninguna")
        self.actualizar_contador()

        layout = QVBoxLayout(self)
        layout.addWidget(lbl_titulo)
        layout.addWidget(scroll)
        layout.addWidget(self.lbl_contador)
        layout.addWidget(self.lbl_ultima)

        self.setStyleSheet("""
            QLabel#tituloTaskBoard {
                font-size: 20px;
                font-weight: bold;
                color: #8b5cf6;
            }
        """)

        self.resize(450, 500)

    def actualizar_contador(self):
        self.lbl_contador.setText(
            f"Tareas completadas: {self.total_completadas} "
            f"de {len(self.tarjetas)}"
        )

    def mostrar_tarea_completada(self, titulo):
        self.total_completadas += 1
        self.actualizar_contador()
        self.lbl_ultima.setText(f"Última tarea completada: {titulo}")


if __name__ == "__main__":
    app = QApplication(sys.argv)

    ventana = TaskBoard()
    ventana.show()

    sys.exit(app.exec())
