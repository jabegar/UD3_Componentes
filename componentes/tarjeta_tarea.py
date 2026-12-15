from PySide6.QtWidgets import (
    QWidget, QLabel, QPushButton,
    QVBoxLayout, QHBoxLayout
)
from PySide6.QtCore import Qt, Signal

class TarjetaTarea(QWidget):
    """
    Componente visual para mostrar y gestionar una tarea.

    Muestra un título, una descripción, un estado y un botón
    para marcar la tarea como completada.

    Señales:
        tarea_completada(str): Se emite al completar la tarea
        y envía su título.
    """

    tarea_completada = Signal(str)

    def __init__(self, titulo, descripcion, estado="Pendiente"):
        """
        Inicializa una tarjeta con los datos de una tarea.

        Args:
            titulo (str): Título de la tarea.
            descripcion (str): Descripción de la tarea.
            estado (str): Estado inicial. Por defecto, "Pendiente".
        """
        super().__init__()

        self.lbl_titulo = QLabel(titulo)
        self.lbl_descripcion = QLabel(descripcion        )
        self.lbl_descripcion.setWordWrap(True)
        
        self.lbl_estado = QLabel(estado)
        self.btn_completar = QPushButton("Completar tarea")

        layout_inferior = QHBoxLayout()
        layout_inferior.addWidget(self.lbl_estado)
        layout_inferior.addStretch()
        layout_inferior.addWidget(self.btn_completar)

        self.btn_completar.clicked.connect(self.marcar_completada)
        self.set_estado(estado)

        self.setObjectName("tarjetaTarea")
        
        self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)

        self.lbl_titulo.setObjectName("titulo")
        self.lbl_descripcion.setObjectName("descripcion")
        self.lbl_estado.setObjectName("estado")
        self.btn_completar.setObjectName("botonCompletar")

        layout_principal = QVBoxLayout()
        
        layout_principal.setContentsMargins(20, 20, 20, 20)
        layout_principal.setSpacing(10)

        layout_principal.addWidget(self.lbl_titulo)
        layout_principal.addWidget(self.lbl_descripcion)
        layout_principal.addLayout(layout_inferior)

        self.setLayout(layout_principal)

        self.setStyleSheet("""
                            QWidget#tarjetaTarea {
                                background-color: white;
                                border: 1px solid #cccccc;
                                border-radius: 15px;
                            }
                            QLabel#titulo {
                                font-size: 18px;
                                font-weight: bold;
                                color: #222222;
                            }

                            QLabel#descripcion {
                                font-size: 13px;
                                color: #555555;
                            }

                            QLabel#estado {
                                font-size: 12px;
                                color: #b45309;
                            }
                            QPushButton#botonCompletar {
                                background-color: #7c3aed;
                                color: white;
                                padding: 8px;
                                border: none;
                                border-radius: 5px;
                            }

                            QPushButton#botonCompletar:hover {
                                background-color: #5b21b6;
                            }

                            QPushButton#botonCompletar:disabled {
                                background-color: #cccccc;
                                color: #666666;
                            }
                        """)

    def set_titulo(self, titulo):
        """
        Cambia el título de la tarea.

        Args:
            titulo (str): Nuevo título de la tarea.
        """
        self.lbl_titulo.setText(titulo)

    def set_descripcion(self, descripcion):
        """
        Cambia la descripción de la tarea.

        Args:
            descripcion (str): Nueva descripción de la tarea.
        """
        self.lbl_descripcion.setText(descripcion)

    def set_estado(self, estado):
        """
        Actualiza el estado de la tarea.

        El botón se desactiva si el estado es "Completada".

        Args:
            estado (str): Nuevo estado de la tarea.
        """
        self.lbl_estado.setText(estado)

        self.btn_completar.setEnabled(
            estado != "Completada"
        )
        
    def marcar_completada(self):
        """
        Marca la tarea como completada y emite la señal
        tarea_completada con el título de la tarea.
        """
        self.set_estado("Completada")

        self.tarea_completada.emit(self.lbl_titulo.text())
    
    def set_texto_boton(self, texto):
        """
        Modifica el texto del botón de la tarjeta.

        Args:
            texto (str): Nuevo texto del botón.
        """
        self.btn_completar.setText(texto)