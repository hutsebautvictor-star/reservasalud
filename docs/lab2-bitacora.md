# Bitácora del Lab 2 · ReservaSalud

Una entrada por sesión: qué hice, qué medí, qué me bloqueó y cómo lo resolví.
Las cifras que pide la guía se copian aquí; el anexo de evidencias las referencia.

## Sesión 1 (Partes 0 a C)

- B.2. La reserva ficticia de cardiología del 9 de diciembre, de 10:00 a 10:45, devolvió HTTP 201 e ID `1`. El historial devolvió HTTP 200 y mostró la misma cita como activa. Mailpit capturó «Cita confirmada» con la misma referencia. [E3](evidencias/lab2/E3_20261202T092615Z.txt)

### B.3 · Reglas del dominio

`SolicitudCita` en [main.py](../src/citas_api/main.py) exige cuatro campos de texto: paciente, teléfono, especialidad e inicio. Una solicitud que incumple ese esquema recibe HTTP 422 con los errores de validación de FastAPI. Los mensajes siguientes corresponden a las reglas de [ServicioCitas](../src/citas_api/servicio_citas.py).

**Reserva**

| Regla | HTTP | Mensaje o resultado |
|---|---:|---|
| La especialidad debe ser `cardiologia`, `dermatologia` o `medicina_general`. | 422 | Especialidad desconocida |
| El nombre del paciente y el teléfono deben tener valor. | 422 | Faltan datos del paciente |
| El servicio quita los espacios del teléfono. Para validarlo, retira los signos `+` iniciales y exige al menos nueve dígitos. | 422 | Teléfono no válido |
| El inicio debe poder convertirse con `datetime.fromisoformat`. | 422 | Fecha no válida |
| El inicio debe ser igual o posterior a la hora que lee del reloj. | 422 | No se puede reservar en el pasado |
| La consulta abre de lunes a viernes. | 422 | La consulta no abre en fin de semana |
| El inicio debe caer en un múltiplo de 15 minutos y tener los segundos a cero. | 422 | Las citas empiezan cada 15 minutos |
| El inicio debe estar entre las 08:00 y las 19:30, incluidos ambos extremos. | 422 | Fuera del horario de consulta |
| El servicio busca profesionales de la especialidad por orden de ID. Considera ocupado a quien tenga una cita activa con el mismo inicio. | 409 si ninguno está libre | No hay profesionales libres |
| La cita dura 45 minutos en cardiología y 30 minutos en las otras especialidades. La reserva guarda la cita activa y envía el aviso de confirmación. | 201 | ID, profesional, especialidad, inicio y fin |

**Cancelación**

| Regla | HTTP | Mensaje o resultado |
|---|---:|---|
| La cita debe existir. | 404 | La cita no existe |
| La cita debe estar activa. | 409 | La cita ya estaba cancelada |
| El inicio de la cita debe ser igual o posterior a la hora que lee del reloj. | 409 | La cita ya ha pasado |
| Deben faltar al menos 24 horas para el inicio. | 409 | Solo se puede cancelar con 24 horas de antelación |
| Si se cumplen las condiciones, la cita pasa a cancelada y se envía el aviso. | 204 | Respuesta sin cuerpo |

**Tres rechazos observados**

| Cambio respecto de E3 | HTTP | `detail` |
|---|---:|---|
| Especialidad `odontologia`. | 422 | Especialidad desconocida |
| Inicio el sábado 12 de diciembre de 2026 a las 10:00. | 422 | La consulta no abre en fin de semana |
| Inicio el miércoles 9 de diciembre de 2026 a las 07:45. | 422 | Fuera del horario de consulta |

Tras los tres intentos, el historial conservaba la cita activa con ID 1 y Mailpit seguía mostrando un solo aviso para ese paciente ficticio.

### B.4 · Mapa de componentes

```mermaid
flowchart LR
    cliente["Navegador o curl"] -->|POST /citas| api["main.py · FastAPI"]
    api -->|reserva| servicio["ServicioCitas"]
    servicio -->|SQLAlchemy| postgres["PostgreSQL"]
    servicio -->|SMTP| mailpit["Mailpit"]
    servicio -->|datetime.now| reloj["Reloj del sistema"]
    linkStyle 2 stroke:#b42318,stroke-width:3px;
    linkStyle 3 stroke:#b42318,stroke-width:3px;
    linkStyle 4 stroke:#b42318,stroke-width:3px;
```

Hay **tres flechas rojas**. [compose.yaml](../compose.yaml) conecta la API a PostgreSQL mediante `DATABASE_URL` y a Mailpit mediante `SMTP_HOST` y `SMTP_PORT`. La API espera a que PostgreSQL esté sano y a que Mailpit haya arrancado. La consulta del reloj ocurre en el proceso de Python.

Con Docker parado en este entorno, la instancia del servicio ya falla al intentar crear las tablas en PostgreSQL. Una reserva completa necesita PostgreSQL para guardar la cita y Mailpit para capturar el aviso. Los rechazos tempranos que devuelve `reservar` ocurren antes de consultar la base de datos, una vez que la instancia ha arrancado.

## Sesión 2 (Partes D a F)

### E.1–E.4 · Caracterización del servicio heredado

Ejecuté la prueba de ejemplo y añadí 29 casos sobre reserva, horario, cancelación, historial y catálogo. Los 30 casos pasaron con PostgreSQL y Mailpit aislados del entorno de E3. Las pruebas comprueban tanto las respuestas HTTP como los efectos en el buzón.

| Clase de horario | Caso | Resultado |
|---|---|---|
| Antes de abrir | Laborable a las 07:45 | 422 |
| En horario y en un cuarto de hora | Laborable a las 10:00 | 201 |
| Después del último inicio | Laborable a las 19:45 | 422 |
| Minuto fuera de la cuadrícula | Laborable a las 10:07 | 422 |
| Fin de semana | Sábado a las 10:00 | 422 |

| Límite | Justo debajo | En el límite | Justo encima |
|---|---|---|---|
| Apertura | 07:45 → 422 | 08:00 → 201 | 08:15 → 201 |
| Último inicio | 19:15 → 201 | 19:30 → 201 | 19:45 → 422 |

Cardiología acepta un inicio a las 19:30 y termina a las 20:15. Las citas de cardiología de 10:00–10:45 y 10:15–11:00 se asignaron a la misma profesional y se solaparon 30 minutos. La prueba fija ese comportamiento y el hallazgo se registra en el [issue #10](https://github.com/hutsebautvictor-star/reservasalud/issues/10).

Para la cancelación, las pruebas crean citas con al menos siete días de antelación. El límite de 24 horas usa el reloj del proceso. En la Parte G, con un reloj fijo, comprobaré 24 h 01 min y 24 h exactas como admitidas y 23 h 59 min como rechazada.

## Sesión 3 (Partes G y H)

### G.8 · Tiempo y determinismo

Hice cinco ejecuciones por suite con la caché de pytest desactivada. La duración acumulada por caso sale de los informes JUnit. [E10a](evidencias/lab2/E10a_20261203T094404Z.txt)

| Suite | Casos | Media por ejecución | Media por prueba |
|---|---:|---:|---:|
| Caracterización con PostgreSQL y Mailpit | 31 | 3,488 s | 112,5 ms |
| Unitarias con dobles | 13 | 0,022 s | 1,7 ms |

Proyección para 400 pruebas usando las medias por caso:

- Solo caracterización: `400 × 112,5 ms = 45 s`.
- Pirámide con 90 % unitarias: `360 × 1,7 ms + 40 × 112,5 ms = 5,112 s`.
- Cociente estimado: `45 ÷ 5,112 ≈ 8,8`. La proyección usa tiempos por caso y el arranque de pytest queda fuera de esa cuenta.

Las 13 unitarias pasaron con PostgreSQL y Mailpit de pruebas detenidos. Esto verifica el requisito RC-3 de capacidad para ser probado del Plan de ACS. Las pruebas de cancelación mantienen fija la cita y cambian el instante del reloj: 24 h 01 min y 24 h exactas permiten cancelar, y 23 h 59 min conserva la cita activa. [E10b](evidencias/lab2/E10b_20261203T094432Z.txt)

## Sesión 4 (Partes I y J)
- Prueba desechable de G3 para comprobar el requisito de aprobación.
