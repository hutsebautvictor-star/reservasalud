"""Dobles de los puertos de persistencia, notificación y reloj."""

from dataclasses import replace
from datetime import datetime

from citas_api.dominio.modelos import Cita, Profesional

PROFESIONALES = (
    Profesional(1, "Dra. Lucía Ferrer", "cardiologia"),
    Profesional(2, "Dr. Andrés Molina", "cardiologia"),
    Profesional(4, "Dr. Pablo Santos", "dermatologia"),
    Profesional(5, "Dra. Elena Vidal", "dermatologia"),
)


class RepositorioEnMemoria:
    def __init__(self, profesionales: list[Profesional] | None = None):
        self._profesionales = PROFESIONALES if profesionales is None else tuple(profesionales)
        self._citas: dict[int, Cita] = {}

    def profesionales_de(self, especialidad: str) -> list[Profesional]:
        return sorted(
            (
                profesional
                for profesional in self._profesionales
                if profesional.especialidad == especialidad
            ),
            key=lambda profesional: profesional.id,
        )

    def citas_activas_de(self, profesional_id: int) -> list[Cita]:
        return sorted(
            (
                cita
                for cita in self._citas.values()
                if cita.profesional.id == profesional_id and cita.estado == "activa"
            ),
            key=lambda cita: cita.inicio,
        )

    def guardar(self, cita: Cita) -> Cita:
        cita_id = len(self._citas) + 1
        guardada = replace(cita, id=cita_id)
        self._citas[cita_id] = guardada
        return guardada

    def obtener(self, cita_id: int) -> Cita | None:
        return self._citas.get(cita_id)

    def actualizar(self, cita: Cita) -> None:
        cita_id = cita.id
        if cita_id is not None and cita_id in self._citas:
            self._citas[cita_id] = replace(self._citas[cita_id], estado=cita.estado)

    def historial(self, telefono: str) -> list[Cita]:
        return sorted(
            (cita for cita in self._citas.values() if cita.telefono == telefono),
            key=lambda cita: cita.inicio,
        )


class NotificadorEspia:
    def __init__(self) -> None:
        self.enviados: list[tuple[str, str, str]] = []

    def enviar(self, telefono: str, asunto: str, texto: str) -> None:
        self.enviados.append((telefono, asunto, texto))


class RelojFijo:
    def __init__(self, momento: datetime):
        self._momento = momento

    def ahora(self) -> datetime:
        return self._momento
