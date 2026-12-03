"""Pruebas de los casos de uso con dependencias en memoria."""

from datetime import datetime, timedelta

import pytest

from citas_api.aplicacion.citas import CancelarCita, ConsultarHistorial, ReservarCita
from citas_api.dominio.errores import (
    CitaNoEncontrada,
    DatosNoValidos,
    OperacionNoPermitida,
    SinDisponibilidad,
)
from citas_api.dominio.modelos import Cita
from tests.unit.dobles import NotificadorEspia, RelojFijo, RepositorioEnMemoria

AHORA = datetime(2026, 11, 23, 9)
INICIO = datetime(2026, 11, 30, 10)
TELEFONO = "600111222"
ESPECIALIDAD = "dermatologia"


@pytest.fixture
def repo():
    return RepositorioEnMemoria()


@pytest.fixture
def espia():
    return NotificadorEspia()


@pytest.fixture
def reservar(repo, espia):
    return ReservarCita(repo, espia, RelojFijo(AHORA))


@pytest.fixture
def cita_activa(repo):
    profesional = repo.profesionales_de(ESPECIALIDAD)[0]
    return repo.guardar(
        Cita(
            None,
            profesional,
            "Paciente Uno",
            TELEFONO,
            ESPECIALIDAD,
            INICIO,
            INICIO + timedelta(minutes=30),
        )
    )


def test_reserva_asigna_primer_profesional_libre_y_notifica(repo, espia, reservar):
    cita = reservar("Paciente Uno", "600 111 222", ESPECIALIDAD, INICIO.isoformat())

    assert cita.id == 1
    assert cita.profesional.nombre == "Dr. Pablo Santos"
    assert cita.fin == INICIO + timedelta(minutes=30)
    assert repo.obtener(cita.id) == cita
    assert espia.enviados == [
        (
            TELEFONO,
            "Cita confirmada",
            "ReservaSalud: cita de dermatologia el 30/11/2026 a las 10:00"
            " con Dr. Pablo Santos. Ref. 1",
        )
    ]


def test_segunda_reserva_al_mismo_inicio_va_al_siguiente_profesional(repo, reservar):
    primera = reservar("Paciente Uno", TELEFONO, ESPECIALIDAD, INICIO.isoformat())
    segunda = reservar("Paciente Dos", "600111333", ESPECIALIDAD, INICIO.isoformat())

    assert (primera.profesional.id, segunda.profesional.id) == (4, 5)
    assert repo.obtener(segunda.id) == segunda


def test_sin_profesionales_libres_no_persiste_ni_notifica(repo, espia, reservar):
    primera = reservar("Paciente Uno", TELEFONO, ESPECIALIDAD, INICIO.isoformat())
    segunda = reservar("Paciente Dos", "600111333", ESPECIALIDAD, INICIO.isoformat())
    avisos_antes = espia.enviados.copy()

    with pytest.raises(SinDisponibilidad, match="^No hay profesionales libres$"):
        reservar("Paciente Tres", "600111444", ESPECIALIDAD, INICIO.isoformat())

    assert repo.citas_activas_de(primera.profesional.id) == [primera]
    assert repo.citas_activas_de(segunda.profesional.id) == [segunda]
    assert repo.historial("600111444") == []
    assert espia.enviados == avisos_antes


def test_reserva_invalida_respeta_prioridad_y_no_notifica(repo, espia, reservar):
    with pytest.raises(DatosNoValidos, match="^Especialidad desconocida$"):
        reservar("", TELEFONO, "otra", INICIO.isoformat())

    assert repo.historial(TELEFONO) == []
    assert espia.enviados == []


def test_cancelar_cita_inexistente_no_notifica(repo, espia):
    cancelar = CancelarCita(repo, espia, RelojFijo(AHORA))

    with pytest.raises(CitaNoEncontrada, match="^La cita no existe$"):
        cancelar(321)

    assert espia.enviados == []


def test_cancelar_cita_pasada_conserva_su_estado(repo, espia, cita_activa):
    cancelar = CancelarCita(repo, espia, RelojFijo(INICIO + timedelta(minutes=1)))

    with pytest.raises(OperacionNoPermitida, match="^La cita ya ha pasado$"):
        cancelar(cita_activa.id)

    assert repo.obtener(cita_activa.id) == cita_activa
    assert espia.enviados == []


def test_cancelar_cita_ya_cancelada_no_notifica(repo, espia, cita_activa):
    repo.actualizar(cita_activa.cancelada())
    cancelar = CancelarCita(repo, espia, RelojFijo(AHORA))

    with pytest.raises(OperacionNoPermitida, match="^La cita ya estaba cancelada$"):
        cancelar(cita_activa.id)

    assert repo.obtener(cita_activa.id) == cita_activa.cancelada()
    assert espia.enviados == []


@pytest.mark.parametrize(
    "antelacion_minutos", [pytest.param(1441, id="24h01"), pytest.param(1440, id="24h00")]
)
def test_cancelar_con_al_menos_24_horas_persiste_y_notifica(
    repo, espia, cita_activa, antelacion_minutos
):
    ahora = INICIO - timedelta(minutes=antelacion_minutos)
    cancelar = CancelarCita(repo, espia, RelojFijo(ahora))

    cancelar(cita_activa.id)

    assert repo.obtener(cita_activa.id) == cita_activa.cancelada()
    assert espia.enviados == [
        (
            TELEFONO,
            "Cita cancelada",
            "ReservaSalud: se ha cancelado su cita de dermatologia del 30/11/2026"
            f" a las 10:00. Ref. {cita_activa.id}",
        )
    ]


def test_cancelar_con_23_horas_y_59_minutos_se_rechaza(repo, espia, cita_activa):
    ahora = INICIO - timedelta(hours=23, minutes=59)
    cancelar = CancelarCita(repo, espia, RelojFijo(ahora))

    with pytest.raises(
        OperacionNoPermitida, match="^Solo se puede cancelar con 24 horas de antelación$"
    ):
        cancelar(cita_activa.id)

    assert repo.obtener(cita_activa.id) == cita_activa
    assert espia.enviados == []


def test_historial_normaliza_ordena_y_conserva_estados(repo, reservar):
    tarde = reservar("Paciente Uno", TELEFONO, ESPECIALIDAD, INICIO.replace(hour=11).isoformat())
    temprano = reservar("Paciente Uno", TELEFONO, ESPECIALIDAD, INICIO.isoformat())
    reservar("Paciente Dos", "600111333", ESPECIALIDAD, INICIO.replace(hour=9).isoformat())
    repo.actualizar(temprano.cancelada())
    historial = ConsultarHistorial(repo)

    assert historial("600 111 222") == [temprano.cancelada(), tarde]
    assert historial("12 3") == []
