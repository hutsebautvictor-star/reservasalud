from datetime import timedelta

import pytest

from tests.caracterizacion.conftest import dia_laborable, solicitud


def comprobar_confirmaciones(buzon_sms, *reservas):
    mensajes = buzon_sms.mensajes()
    assert len(mensajes) == len(reservas)
    for telefono, cita_id in reservas:
        assert any(
            mensaje["para"] == f"{telefono}@sms.reservasalud.test"
            and mensaje["asunto"] == "Cita confirmada"
            and mensaje["texto"].endswith(f". Ref. {cita_id}")
            for mensaje in mensajes
        )


def test_cardiologia_dura_45_minutos(cliente, buzon_sms):
    inicio = dia_laborable(hora=9)

    respuesta = cliente.post(
        "/citas", json=solicitud(especialidad="cardiologia", inicio=inicio.isoformat())
    )

    assert respuesta.status_code == 201
    cita = respuesta.json()
    assert cita["profesional"] == "Dra. Lucía Ferrer"
    assert cita["especialidad"] == "cardiologia"
    assert cita["inicio"] == inicio.isoformat()
    assert cita["fin"] == (inicio + timedelta(minutes=45)).isoformat()
    comprobar_confirmaciones(buzon_sms, ("34600111222", cita["id"]))


def test_un_inicio_ocupado_asigna_el_siguiente_profesional(cliente, buzon_sms):
    inicio = dia_laborable().isoformat()

    primera = cliente.post("/citas", json=solicitud(telefono="600111222", inicio=inicio))
    segunda = cliente.post("/citas", json=solicitud(telefono="600111333", inicio=inicio))

    assert primera.status_code == segunda.status_code == 201
    a, b = primera.json(), segunda.json()
    assert a["profesional"] == "Dr. Pablo Santos"
    assert b["profesional"] == "Dra. Elena Vidal"
    assert a["inicio"] == b["inicio"] == inicio
    assert a["id"] != b["id"]
    comprobar_confirmaciones(buzon_sms, ("600111222", a["id"]), ("600111333", b["id"]))


def test_sin_profesionales_libres_devuelve_409_y_no_envia_sms(cliente, buzon_sms):
    inicio = dia_laborable().isoformat()
    primera = cliente.post("/citas", json=solicitud(telefono="600111222", inicio=inicio))
    segunda = cliente.post("/citas", json=solicitud(telefono="600111333", inicio=inicio))
    assert primera.status_code == segunda.status_code == 201

    tercera = cliente.post("/citas", json=solicitud(telefono="600111444", inicio=inicio))

    assert tercera.status_code == 409
    assert tercera.json() == {"detail": "No hay profesionales libres"}
    comprobar_confirmaciones(
        buzon_sms, ("600111222", primera.json()["id"]), ("600111333", segunda.json()["id"])
    )


def test_telefono_con_espacios_se_normaliza_para_el_sms(cliente, buzon_sms):
    respuesta = cliente.post("/citas", json=solicitud(telefono="+34 600 111 222"))

    assert respuesta.status_code == 201
    comprobar_confirmaciones(buzon_sms, ("34600111222", respuesta.json()["id"]))


def test_confirmacion_incluye_el_texto_completo(cliente, buzon_sms):
    inicio = dia_laborable(hora=10)

    respuesta = cliente.post("/citas", json=solicitud(inicio=inicio.isoformat()))

    assert respuesta.status_code == 201
    cita_id = respuesta.json()["id"]
    assert buzon_sms.mensajes() == [
        {
            "para": "34600111222@sms.reservasalud.test",
            "asunto": "Cita confirmada",
            "texto": (
                f"ReservaSalud: cita de dermatologia el {inicio:%d/%m/%Y} a las 10:00 "
                f"con Dr. Pablo Santos. Ref. {cita_id}"
            ),
        }
    ]


@pytest.mark.parametrize(
    ("cambios", "detalle"),
    [
        ({"especialidad": "traumatologia"}, "Especialidad desconocida"),
        ({"paciente": ""}, "Faltan datos del paciente"),
        ({"telefono": "12345"}, "Teléfono no válido"),
        ({"telefono": "600-111-222"}, "Teléfono no válido"),
        ({"inicio": "fecha-invalida"}, "Fecha no válida"),
        ({"inicio": "2000-01-03T10:00:00"}, "No se puede reservar en el pasado"),
    ],
    ids=["especialidad", "paciente-vacio", "telefono-corto", "guiones", "fecha-ilegible", "pasado"],
)
def test_datos_no_validos_devuelven_422_sin_sms(cliente, buzon_sms, cambios, detalle):
    respuesta = cliente.post("/citas", json=solicitud(**cambios))

    assert respuesta.status_code == 422
    assert respuesta.json() == {"detail": detalle}
    assert buzon_sms.mensajes() == []


def test_inicios_distintos_permiten_solapamiento_en_cardiologia(cliente, buzon_sms):
    inicio = dia_laborable(hora=10)
    inicio_segunda = inicio + timedelta(minutes=15)

    primera = cliente.post(
        "/citas",
        json=solicitud(telefono="600111222", especialidad="cardiologia", inicio=inicio.isoformat()),
    )
    segunda = cliente.post(
        "/citas",
        json=solicitud(
            telefono="600111333", especialidad="cardiologia", inicio=inicio_segunda.isoformat()
        ),
    )

    assert primera.status_code == segunda.status_code == 201
    a, b = primera.json(), segunda.json()
    # La disponibilidad compara el inicio de la cita y permite 30 min de solapamiento.
    assert a["profesional"] == b["profesional"] == "Dra. Lucía Ferrer"
    assert a["inicio"] == inicio.isoformat()
    assert a["fin"] == (inicio + timedelta(minutes=45)).isoformat()
    assert b["inicio"] == inicio_segunda.isoformat()
    assert b["fin"] == (inicio_segunda + timedelta(minutes=45)).isoformat()
    assert a["id"] != b["id"]
    comprobar_confirmaciones(buzon_sms, ("600111222", a["id"]), ("600111333", b["id"]))
