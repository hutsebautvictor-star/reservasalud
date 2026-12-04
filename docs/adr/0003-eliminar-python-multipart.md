# ADR-0003 · Eliminar python-multipart del servicio de citas

- **Estado** · Aceptada al integrarse en `main`
- **Fecha** · 2026-12-04
- **Decisores** · Equipo de desarrollo de citas-api

## Contexto

El commit [`af6ec61`](https://github.com/hutsebautvictor-star/reservasalud/commit/af6ec61) añadió `python-multipart` para la subida de justificantes, que quedó aplazada. El lockfile fijaba la versión `0.0.17`. Trivy bloqueó G1 por cuatro hallazgos de severidad alta con corrección disponible. [E13a](../evidencias/lab2/E13a_20261204T155032Z.txt) · [Primera ejecución de Calidad](https://github.com/hutsebautvictor-star/reservasalud/actions/runs/47368845428)

La búsqueda de imports, formularios y subidas de archivos en `src/` y `tests/` no encontró usos. Los metadatos de las versiones instaladas de FastAPI y Starlette solo declaran el paquete mediante extras que el servicio no selecciona. Al recompilar `requirements.txt` sin la declaración directa con `pip-compile --strip-extras`, el paquete desapareció y se conservaron los demás pins.

## Opciones consideradas

1. **Actualizar a `0.0.31`.** La [propuesta de Dependabot](https://github.com/hutsebautvictor-star/reservasalud/pull/5) mantiene la capacidad de procesar multipart y habría que verificar la versión con Trivy. Mantener el paquete ampliaría el inventario que hay que actualizar para una función aplazada.
2. **Eliminar el paquete.** Retira la dependencia directa y los hallazgos asociados de este lockfile. Las rutas probadas de citas usan JSON y no requieren formularios.
3. **Aceptar el riesgo.** Sería una opción temporal si una función necesaria impidiera actualizar o retirar el paquete. Requeriría una excepción aprobada, con responsable, medidas compensatorias y fecha de revisión conforme al Plan de ACS.

## Decisión

Eliminamos la declaración de `requirements.in` y regeneramos el lockfile. La corrección entra en el mismo [PR #17](https://github.com/hutsebautvictor-star/reservasalud/pull/17) que activa el pipeline. Trivy evalúa el lockfile del PR y Dependabot sigue vigilando las dependencias de la rama por defecto conforme se publican nuevos avisos.

## Consecuencias

- El entorno de ejecución contiene un paquete directo menos. El resto de versiones del lockfile se conserva.
- El criterio de comprobación es que el paquete esté ausente del lockfile, la suite completa pase tras desinstalarlo y Trivy apruebe el nuevo commit.
- Si se retoma la subida de justificantes, se revisarán los requisitos de esa función y sus pruebas antes de elegir una dependencia.
