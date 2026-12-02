from datetime import timedelta

import pytest

from tests.caracterizacion.conftest import dia_laborable, solicitud


@pytest.mark.parametrize(
    ("hora", "minuto", "detalle"),
    [
        pytest.param(7, 45, "Fuera del horario de consulta", id="07:45"),
        pytest.param(8, 0, None, id="08:00"),
        pytest.param(8, 15, None, id="08:15"),
        pytest.param(10, 0, None, id="10:00"),
        pytest.param(10, 7, "Las citas empiezan cada 15 minutos", id="10:07"),
        pytest.param(19, 15, None, id="19:15"),
        pytest.param(19, 30, None, id="19:30"),
        pytest.param(19, 45, "Fuera del horario de consulta", id="19:45"),
    ],
)
def test_particiones_y_limites_del_horario(cliente, buzon_sms, hora, minuto, detalle):
    inicio = dia_laborable(hora=hora, minuto=minuto)

    respuesta = cliente.post("/citas", json=solicitud(inicio=inicio.isoformat()))

    if detalle is None:
        assert respuesta.status_code == 201
        cita = respuesta.json()
        assert cita["inicio"] == inicio.isoformat()
        assert cita["fin"] == (inicio + timedelta(minutes=30)).isoformat()
        mensajes = buzon_sms.mensajes()
        assert len(mensajes) == 1
        assert mensajes[0]["asunto"] == "Cita confirmada"
    else:
        assert respuesta.status_code == 422
        assert respuesta.json() == {"detail": detalle}
        assert buzon_sms.mensajes() == []


def test_el_fin_de_semana_no_admite_reservas(cliente, buzon_sms):
    laborable = dia_laborable(dias_vista=14)
    sabado = laborable + timedelta(days=5 - laborable.weekday())

    respuesta = cliente.post("/citas", json=solicitud(inicio=sabado.isoformat()))

    assert respuesta.status_code == 422
    assert respuesta.json() == {"detail": "La consulta no abre en fin de semana"}
    assert buzon_sms.mensajes() == []


def test_cardiologia_a_las_1930_termina_a_las_2015(cliente, buzon_sms):
    inicio = dia_laborable(hora=19, minuto=30)

    respuesta = cliente.post(
        "/citas", json=solicitud(especialidad="cardiologia", inicio=inicio.isoformat())
    )

    assert respuesta.status_code == 201
    assert respuesta.json()["fin"] == inicio.replace(hour=20, minute=15).isoformat()
    mensajes = buzon_sms.mensajes()
    assert len(mensajes) == 1
    assert mensajes[0]["asunto"] == "Cita confirmada"
