"""Casos de uso de reserva, cancelación y consulta de citas."""

from citas_api.dominio.agenda import Franja, solapa
from citas_api.dominio.errores import CitaNoEncontrada, SinDisponibilidad
from citas_api.dominio.modelos import Cita, comprobar_cancelable, validar_solicitud
from citas_api.dominio.puertos import Notificador, Reloj, RepositorioCitas


class ReservarCita:
    def __init__(self, repo: RepositorioCitas, notificador: Notificador, reloj: Reloj):
        self._repo = repo
        self._notificador = notificador
        self._reloj = reloj

    def __call__(self, paciente: str, telefono: str, especialidad: str, inicio: str) -> Cita:
        ahora = self._reloj.ahora()
        tel, ini, fin = validar_solicitud(paciente, telefono, especialidad, inicio, ahora)
        for profesional in self._repo.profesionales_de(especialidad):
            nueva = Franja(profesional.id, ini, fin)
            franjas_ocupadas = (
                Franja(profesional.id, cita.inicio, cita.fin)
                for cita in self._repo.citas_activas_de(profesional.id)
            )
            if any(solapa(nueva, ocupada) for ocupada in franjas_ocupadas):
                continue
            cita_nueva = Cita(None, profesional, paciente, tel, especialidad, ini, fin)
            cita = self._repo.guardar(cita_nueva)
            self._notificador.enviar(
                tel,
                "Cita confirmada",
                f"ReservaSalud: cita de {especialidad} el {ini:%d/%m/%Y} a las {ini:%H:%M}"
                f" con {profesional.nombre}. Ref. {cita.id}",
            )
            return cita
        raise SinDisponibilidad("No hay profesionales libres")


class CancelarCita:
    def __init__(self, repo: RepositorioCitas, notificador: Notificador, reloj: Reloj):
        self._repo = repo
        self._notificador = notificador
        self._reloj = reloj

    def __call__(self, cita_id: int) -> None:
        cita = self._repo.obtener(cita_id)
        if cita is None:
            raise CitaNoEncontrada("La cita no existe")
        comprobar_cancelable(cita, self._reloj.ahora())
        self._repo.actualizar(cita.cancelada())
        self._notificador.enviar(
            cita.telefono,
            "Cita cancelada",
            f"ReservaSalud: se ha cancelado su cita de {cita.especialidad} del "
            f"{cita.inicio:%d/%m/%Y} a las {cita.inicio:%H:%M}. Ref. {cita_id}",
        )


class ConsultarHistorial:
    def __init__(self, repo: RepositorioCitas):
        self._repo = repo

    def __call__(self, telefono: str) -> list[Cita]:
        return self._repo.historial(telefono.replace(" ", ""))
