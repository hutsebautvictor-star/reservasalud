"""Contratos del dominio con la persistencia, la notificación y el reloj."""

from datetime import datetime
from typing import Protocol

from citas_api.dominio.modelos import Cita, Profesional


class RepositorioCitas(Protocol):
    def profesionales_de(self, especialidad: str) -> list[Profesional]:
        """Devuelve los profesionales de la especialidad en orden ascendente de ID."""
        ...

    def citas_activas_de(self, profesional_id: int) -> list[Cita]:
        """Devuelve las citas activas del profesional."""
        ...

    def guardar(self, cita: Cita) -> Cita:
        """Persiste la cita nueva y devuelve una copia con el ID asignado."""
        ...

    def obtener(self, cita_id: int) -> Cita | None:
        """Busca la cita por ID y devuelve None cuando no existe."""
        ...

    def actualizar(self, cita: Cita) -> None: ...

    def historial(self, telefono: str) -> list[Cita]:
        """Devuelve las citas del teléfono por inicio, incluidas las canceladas."""
        ...


class Notificador(Protocol):
    def enviar(self, telefono: str, asunto: str, texto: str) -> None: ...


class Reloj(Protocol):
    def ahora(self) -> datetime: ...
