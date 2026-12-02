from tests.caracterizacion.conftest import dia_laborable, solicitud


def reservar_cita(cliente, **cambios):
    respuesta = cliente.post("/citas", json=solicitud(**cambios))
    assert respuesta.status_code == 201
    return respuesta.json()


def test_cancelar_con_antelacion_actualiza_historial_y_envia_sms(cliente, buzon_sms):
    inicio = dia_laborable(hora=10)
    cita = reservar_cita(cliente, telefono="600111222", inicio=inicio.isoformat())
    cita_id = cita["id"]

    respuesta = cliente.delete(f"/citas/{cita_id}")
    historial = cliente.get("/pacientes/600111222/citas")

    assert respuesta.status_code == 204
    assert respuesta.content == b""
    assert historial.status_code == 200
    assert historial.json() == [{**cita, "estado": "cancelada"}]
    mensajes = buzon_sms.mensajes()
    assert len(mensajes) == 2
    assert all(mensaje["para"] == "600111222@sms.reservasalud.test" for mensaje in mensajes)
    assert all(mensaje["texto"].endswith(f". Ref. {cita_id}") for mensaje in mensajes)
    assert {mensaje["asunto"] for mensaje in mensajes} == {"Cita confirmada", "Cita cancelada"}


def test_cancelar_dos_veces_devuelve_409_y_envia_un_solo_sms_de_cancelacion(cliente, buzon_sms):
    cita = reservar_cita(cliente)
    ruta = f"/citas/{cita['id']}"

    primera = cliente.delete(ruta)
    segunda = cliente.delete(ruta)

    assert primera.status_code == 204
    assert segunda.status_code == 409
    assert segunda.json() == {"detail": "La cita ya estaba cancelada"}
    assert sorted(mensaje["asunto"] for mensaje in buzon_sms.mensajes()) == [
        "Cita cancelada",
        "Cita confirmada",
    ]


def test_cancelar_cita_inexistente_devuelve_404_sin_sms(cliente, buzon_sms):
    respuesta = cliente.delete("/citas/999999")

    assert respuesta.status_code == 404
    assert respuesta.json() == {"detail": "La cita no existe"}
    assert buzon_sms.mensajes() == []


def test_cancelar_libera_el_hueco(cliente, buzon_sms):
    inicio = dia_laborable().isoformat()
    a = reservar_cita(cliente, telefono="600111222", inicio=inicio)

    cancelacion = cliente.delete(f"/citas/{a['id']}")
    b = reservar_cita(cliente, telefono="600111333", inicio=inicio)

    assert cancelacion.status_code == 204
    assert b["profesional"] == a["profesional"]
    assert b["inicio"] == a["inicio"] == inicio
    assert b["id"] != a["id"]
    mensajes = buzon_sms.mensajes()
    assert len(mensajes) == 3
    assert {
        (mensaje["para"], mensaje["asunto"], mensaje["texto"].rsplit(". Ref. ", 1)[-1])
        for mensaje in mensajes
    } == {
        ("600111222@sms.reservasalud.test", "Cita confirmada", str(a["id"])),
        ("600111222@sms.reservasalud.test", "Cita cancelada", str(a["id"])),
        ("600111333@sms.reservasalud.test", "Cita confirmada", str(b["id"])),
    }


def test_historial_ordena_por_inicio_e_incluye_estados(cliente, buzon_sms):
    inicio = dia_laborable(hora=10)
    tarde = reservar_cita(cliente, telefono="600111222", inicio=inicio.replace(hour=11).isoformat())
    temprano = reservar_cita(cliente, telefono="600111222", inicio=inicio.isoformat())
    assert cliente.delete(f"/citas/{temprano['id']}").status_code == 204

    respuesta = cliente.get("/pacientes/600111222/citas")

    assert respuesta.status_code == 200
    assert respuesta.json() == [
        {**temprano, "estado": "cancelada"},
        {**tarde, "estado": "activa"},
    ]
    assert len(buzon_sms.mensajes()) == 3


def test_historial_de_otro_telefono_devuelve_lista_vacia(cliente, buzon_sms):
    reservar_cita(cliente, telefono="600111222")

    respuesta = cliente.get("/pacientes/600111333/citas")

    assert respuesta.status_code == 200
    assert respuesta.json() == []
    mensajes = buzon_sms.mensajes()
    assert len(mensajes) == 1
    assert mensajes[0]["para"] == "600111222@sms.reservasalud.test"
    assert mensajes[0]["asunto"] == "Cita confirmada"


def test_historial_devuelve_solo_las_citas_de_cada_telefono(cliente):
    inicio = dia_laborable(hora=10)
    cita_a = reservar_cita(
        cliente, paciente="Paciente A", telefono="600111222", inicio=inicio.isoformat()
    )
    cita_b = reservar_cita(
        cliente,
        paciente="Paciente B",
        telefono="600111333",
        inicio=inicio.replace(hour=11).isoformat(),
    )

    historial_a = cliente.get("/pacientes/600111222/citas")
    historial_b = cliente.get("/pacientes/600111333/citas")

    assert historial_a.status_code == historial_b.status_code == 200
    assert [cita["id"] for cita in historial_a.json()] == [cita_a["id"]]
    assert [cita["id"] for cita in historial_b.json()] == [cita_b["id"]]


def test_catalogo_de_especialidades_y_duraciones(cliente, buzon_sms):
    respuesta = cliente.get("/especialidades")

    assert respuesta.status_code == 200
    especialidades = respuesta.json()
    assert len(especialidades) == 3
    assert {fila["especialidad"]: fila["duracion_min"] for fila in especialidades} == {
        "cardiologia": 45,
        "dermatologia": 30,
        "medicina_general": 30,
    }
    assert buzon_sms.mensajes() == []
