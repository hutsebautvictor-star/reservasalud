# ADR-0001: Separar citas-api en puertos y adaptadores

- **Estado:** aceptada. La arquitectura se incorporó en el [PR #14](https://github.com/hutsebautvictor-star/reservasalud/pull/14).
- **Fecha:** 2026-12-02
- **Decisores:** autor, revisor asignado y profesor como Tech Lead.

## Contexto

citas-api reserva y cancela citas, conserva su historial y envía avisos. La línea base registra **431 líneas, 36 minutos de deuda técnica y un ratio del 0,3 %**. Ese ratio mide el esfuerzo estimado de remediación. Para decidir dónde intervenir también importan la complejidad y el historial de cambios. [E4](../evidencias/lab2/E4_20261202T094039Z.txt)

`reservar` tiene V(G) **13** y `cancelar`, V(G) **5**. `servicio_citas.py` acumuló **10 cambios** y 240 puntos de hotspot frente a 15 de `main.py`. Un solo autor realizó **8 de esos 10 cambios**. [E5](../evidencias/lab2/E5_20261202T094817Z.txt)

El servicio crea el motor de SQLAlchemy, abre la conexión SMTP y consulta el reloj del sistema dentro de sus reglas. Una prueba de cancelación en el límite de **24 horas** necesita controlar esa última dependencia. La reserva completa de E3 depende además de PostgreSQL y Mailpit. [Mapa de dependencias](../lab2-bitacora.md#b4--mapa-de-componentes) · [E3](../evidencias/lab2/E3_20261202T092615Z.txt)

## Opciones consideradas

| Opción | Beneficio | Coste o límite |
|---|---|---|
| Mantener el servicio heredado y cubrirlo de extremo a extremo | Reutiliza el recorrido de E3 y permite empezar con cambios pequeños en las pruebas. | Los casos completos requieren PostgreSQL y SMTP. Los umbrales de tiempo siguen usando el reloj real. |
| Dividir en capas clásicas sin inversión de dependencias | Agrupa HTTP, negocio y persistencia por responsabilidad y facilita localizar cambios. | Si negocio sigue llamando a implementaciones concretas, las pruebas aisladas tienen que interceptar esas llamadas y quedan acopladas a la implementación. |
| Separar casos de uso con puertos y adaptadores | Permite inyectar dobles y fijar la hora en los casos temporales. Facilita aplicar RC-2 y RC-3. | Añade interfaces, adaptadores, composición y trabajo de migración que se debe revisar. |

## Decisión

Refactorizar reserva y cancelación a puertos y adaptadores. Los casos de uso recibirán `RepositorioCitas`, `Notificador` y `Reloj`. La raíz de composición conectará los adaptadores de PostgreSQL, SMTP y reloj del sistema. Las pruebas unitarias podrán sustituirlos por un repositorio en memoria, un notificador espía y un reloj fijo. [Plan de ACS, RC-2 y RC-3](../quality/PLAN-ACS.md#requisitos-de-calidad)

## Consecuencias

### Beneficios esperados

Podremos probar decisiones temporales de forma repetible y revisar las reglas del servicio sin tener que arrancar la infraestructura. Los contratos de imports de la Parte H ayudarán a mantener esa separación.

### Coste aceptado

Habrá más archivos y trabajo para trasladar cada dependencia a su adaptador. La migración se dividirá en cambios revisables. La caracterización comprobará tras cada paso que las respuestas HTTP y los efectos sobre las citas y los avisos se conservan. E9 aportará esa evidencia.

### Indicador y umbral de revisión

Al cerrar G.8, **el 100 % de las unitarias de reserva y cancelación deberá pasar con PostgreSQL y Mailpit detenidos**. La suite deberá ejecutar casos de ambas operaciones y al menos un caso en el límite de 24 horas con reloj fijo. E10b mostrará la lista de contenedores y la salida de pytest. Si un caso de negocio necesita un adaptador real o su resultado cambia con la hora de ejecución, revisaremos la composición y el puerto correspondiente antes de dar RC-3 por cumplido.
