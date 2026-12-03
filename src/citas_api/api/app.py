"""Rutas HTTP y raíz de composición de citas-api."""

import os
from dataclasses import dataclass
from typing import Annotated

from fastapi import APIRouter, Depends, FastAPI, Request, Response
from fastapi.responses import JSONResponse
from pydantic import BaseModel

from citas_api.aplicacion.citas import CancelarCita, ConsultarHistorial, ReservarCita
from citas_api.dominio.errores import (
    CitaNoEncontrada,
    DatosNoValidos,
    ErrorDeDominio,
    OperacionNoPermitida,
    SinDisponibilidad,
)
from citas_api.dominio.modelos import DURACIONES, Cita
from citas_api.dominio.puertos import Notificador, Reloj, RepositorioCitas

ESTADOS_HTTP = {
    DatosNoValidos: 422,
    SinDisponibilidad: 409,
    OperacionNoPermitida: 409,
    CitaNoEncontrada: 404,
}


@dataclass
class Dependencias:
    repo: RepositorioCitas
    notificador: Notificador
    reloj: Reloj


class SolicitudCita(BaseModel):
    paciente: str
    telefono: str
    especialidad: str
    inicio: str


def dependencias_de_produccion() -> Dependencias:
    from sqlalchemy import URL, create_engine

    from citas_api.adaptadores.notificador_smtp import NotificadorSMTP
    from citas_api.adaptadores.reloj_sistema import RelojSistema
    from citas_api.adaptadores.repositorio_sql import RepositorioCitasSQL

    url: str | URL | None = os.environ.get("DATABASE_URL")
    if url is None:
        password = os.environ.get("PGPASSWORD")
        if not password:
            raise RuntimeError("Configura DATABASE_URL o PGPASSWORD para conectar PostgreSQL")
        url = URL.create(
            "postgresql+psycopg",
            username="reservasalud",
            password=password,
            host="localhost",
            port=15432,
            database="reservasalud",
        )
    notificador = NotificadorSMTP(
        os.environ.get("SMTP_HOST", "localhost"), int(os.environ.get("SMTP_PORT", "11025"))
    )
    repo = RepositorioCitasSQL(create_engine(url))
    repo.crear_esquema()
    return Dependencias(repo, notificador, RelojSistema())


def _cita_json(cita: Cita, *, con_estado: bool = False) -> dict[str, int | str | None]:
    datos = {
        "id": cita.id,
        "profesional": cita.profesional.nombre,
        "especialidad": cita.especialidad,
        "inicio": cita.inicio.isoformat(),
        "fin": cita.fin.isoformat(),
    }
    if con_estado:
        datos["estado"] = cita.estado
    return datos


def _error_de_dominio(_: Request, exc: Exception) -> JSONResponse:
    return JSONResponse(status_code=ESTADOS_HTTP.get(type(exc), 400), content={"detail": str(exc)})


def _deps(request: Request) -> Dependencias:
    return request.app.state.deps


Deps = Annotated[Dependencias, Depends(_deps)]


def reservar_cita(deps: Deps) -> ReservarCita:
    return ReservarCita(deps.repo, deps.notificador, deps.reloj)


def cancelar_cita(deps: Deps) -> CancelarCita:
    return CancelarCita(deps.repo, deps.notificador, deps.reloj)


def consultar_historial(deps: Deps) -> ConsultarHistorial:
    return ConsultarHistorial(deps.repo)


rutas = APIRouter()


@rutas.get("/salud")
def salud():
    return {"estado": "ok"}


@rutas.get("/especialidades")
def especialidades():
    return [{"especialidad": esp, "duracion_min": minutos} for esp, minutos in DURACIONES.items()]


@rutas.post("/citas", status_code=201)
def reservar(solicitud: SolicitudCita, caso: Annotated[ReservarCita, Depends(reservar_cita)]):
    return _cita_json(caso(**solicitud.model_dump()))


@rutas.delete("/citas/{cita_id}", status_code=204)
def cancelar(cita_id: int, caso: Annotated[CancelarCita, Depends(cancelar_cita)]) -> Response:
    caso(cita_id)
    return Response(status_code=204)


@rutas.get("/pacientes/{telefono}/citas")
def historial(telefono: str, caso: Annotated[ConsultarHistorial, Depends(consultar_historial)]):
    return [_cita_json(cita, con_estado=True) for cita in caso(telefono)]


def crear_app(deps: Dependencias) -> FastAPI:
    """Monta las rutas con las dependencias suministradas."""
    app = FastAPI(title="ReservaSalud · citas-api", version="1.0.0")
    app.state.deps = deps
    app.add_exception_handler(ErrorDeDominio, _error_de_dominio)
    app.include_router(rutas)
    return app
