"""Reloj de producción basado en la hora local del equipo."""

from datetime import datetime


class RelojSistema:
    def ahora(self) -> datetime:
        return datetime.now()
