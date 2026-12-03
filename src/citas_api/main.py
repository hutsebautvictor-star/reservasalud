"""Punto de entrada para Uvicorn y la suite de caracterización."""

from citas_api.api.app import crear_app, dependencias_de_produccion

app = crear_app(dependencias_de_produccion())
