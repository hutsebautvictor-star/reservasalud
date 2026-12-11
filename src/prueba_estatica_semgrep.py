import sqlalchemy


def _literal_constante() -> str:
    return "1"


def _muestra_estatica() -> None:
    sqlalchemy.text("SELECT " + _literal_constante())
