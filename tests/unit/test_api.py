"""Traducción a HTTP de los errores del dominio mediante la app con dobles."""

from datetime import datetime

import pytest
from fastapi.testclient import TestClient

from citas_api.api.app import Dependencias, crear_app
from tests.unit.dobles import NotificadorEspia, RelojFijo, RepositorioEnMemoria


@pytest.fixture
def cliente():
    dependencias = Dependencias(
        RepositorioEnMemoria(), NotificadorEspia(), RelojFijo(datetime(2026, 11, 23, 9))
    )
    with TestClient(crear_app(dependencias)) as cliente:
        yield cliente


def test_cancelar_cita_inexistente_devuelve_404(cliente):
    respuesta = cliente.delete("/citas/99999")

    assert respuesta.status_code == 404
    assert respuesta.json() == {"detail": "La cita no existe"}


def test_especialidad_desconocida_devuelve_422(cliente):
    respuesta = cliente.post(
        "/citas",
        json={
            "paciente": "Paciente Uno",
            "telefono": "600111222",
            "especialidad": "otra",
            "inicio": "2026-11-30T10:00:00",
        },
    )

    assert respuesta.status_code == 422
    assert respuesta.json() == {"detail": "Especialidad desconocida"}
