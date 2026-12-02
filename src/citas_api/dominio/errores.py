"""Errores de las reglas y operaciones de citas."""


class ErrorDeDominio(Exception):
    """Base de los errores de negocio."""


class DatosNoValidos(ErrorDeDominio):
    """La solicitud incumple una regla de validación."""


class SinDisponibilidad(ErrorDeDominio):
    """No queda ningún profesional libre en la franja solicitada."""


class CitaNoEncontrada(ErrorDeDominio):
    """La cita solicitada no existe."""


class OperacionNoPermitida(ErrorDeDominio):
    """La operación choca con el estado o el horario de la cita."""
