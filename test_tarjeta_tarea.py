from componentes.tarjeta_tarea import TarjetaTarea


def test_titulo_inicial(qtbot):
    tarjeta = TarjetaTarea(
        "Estudiar Python",
        "Repasar las clases y los objetos"
    )
    qtbot.addWidget(tarjeta)

    assert tarjeta.lbl_titulo.text() == "Estudiar Python"


def test_estado_por_defecto(qtbot):
    tarjeta = TarjetaTarea(
        "Preparar examen",
        "Resolver los ejercicios de repaso"
    )
    qtbot.addWidget(tarjeta)

    assert tarjeta.lbl_estado.text() == "Pendiente"
    assert tarjeta.btn_iniciar.isEnabled()
    assert tarjeta.btn_completar.isEnabled()


def test_cambiar_estado(qtbot):
    tarjeta = TarjetaTarea(
        "Preparar presentación",
        "Crear las diapositivas"
    )
    qtbot.addWidget(tarjeta)

    tarjeta.set_estado("Completada")

    assert tarjeta.lbl_estado.text() == "Completada"
    assert not tarjeta.btn_iniciar.isEnabled()
    assert not tarjeta.btn_completar.isEnabled()


def test_senal_tarea_completada(qtbot):
    tarjeta = TarjetaTarea(
        "Estudiar Python",
        "Repasar las clases"
    )
    qtbot.addWidget(tarjeta)

    with qtbot.waitSignal(
        tarjeta.tarea_completada,
        timeout=1000
    ) as senal:
        tarjeta.btn_completar.click()

    assert senal.args == ["Estudiar Python"]
    assert tarjeta.lbl_estado.text() == "Completada"


def test_cambiar_titulo(qtbot):
    tarjeta = TarjetaTarea(
        "Estudiar Python",
        "Repasar las clases"
    )
    qtbot.addWidget(tarjeta)

    tarjeta.set_titulo("Estudiar PySide6")

    assert tarjeta.lbl_titulo.text() == "Estudiar PySide6"


def test_boton_desactivado(qtbot):
    tarjeta = TarjetaTarea(
        "Entregar la práctica",
        "Subir los archivos a la plataforma",
        "Completada"
    )
    qtbot.addWidget(tarjeta)

    assert tarjeta.lbl_estado.text() == "Completada"
    assert not tarjeta.btn_iniciar.isEnabled()
    assert not tarjeta.btn_completar.isEnabled()


def test_iniciar_tarea(qtbot):
    tarjeta = TarjetaTarea(
        "Diseñar la base de datos",
        "Crear el modelo entidad-relación"
    )
    qtbot.addWidget(tarjeta)

    tarjeta.btn_iniciar.click()

    assert tarjeta.lbl_estado.text() == "En progreso"
    assert not tarjeta.btn_iniciar.isEnabled()
    assert tarjeta.btn_completar.isEnabled()


def test_completar_tarea_iniciada(qtbot):
    tarjeta = TarjetaTarea(
        "Diseñar la base de datos",
        "Crear el modelo entidad-relación"
    )
    qtbot.addWidget(tarjeta)

    tarjeta.btn_iniciar.click()

    with qtbot.waitSignal(
        tarjeta.tarea_completada,
        timeout=1000
    ):
        tarjeta.btn_completar.click()

    assert tarjeta.lbl_estado.text() == "Completada"
    assert not tarjeta.btn_iniciar.isEnabled()
    assert not tarjeta.btn_completar.isEnabled()
