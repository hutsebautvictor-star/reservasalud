# Plan de ACS · ReservaSalud · v0.1

<!--
Estructura de las diapositivas 3.8.3 (contenido mínimo de cada sección) y 3.8.4
(extracto del plan v3.2 de ReservaSalud) del Tema 3.
Este documento explica el QUÉ y el PORQUÉ. El CÓMO ejecutable vive en el repositorio:
.github/workflows/, .pre-commit-config.yaml, pyproject.toml, sonar-project.properties...
Cada cambio de este plan se hace por Pull Request, como el código.
-->

| Versión | Fecha | Autor | Cambios |
|---|---|---|---|
| 0.0 | — | — | Plantilla vacía |
| 0.1 | 2026-12-02 | E028, con asistencia de IA | Línea base, requisitos, puertas de calidad y riesgos del Lab 2. |
| 0.1 · cierre | 2026-12-11 | E028, con asistencia de IA | G0–G3 implantados y mediciones para citas-api v1.0.0. |

## 1. Propósito, alcance y contexto  ·  Lab 2
<!-- Producto, usuarios, características críticas ISO/IEC 25010 y requisitos de calidad medibles. -->

citas-api es el servicio de ReservaSalud que permite a pacientes reservar y cancelar citas y consultar su historial. El personal del centro usa las citas asignadas a su especialidad. El alcance del Lab 2 comprende la API de citas, su persistencia en PostgreSQL y el envío de avisos por SMTP, capturados en Mailpit en el entorno de pruebas.

La línea base de `main` tiene **431 líneas, mantenibilidad A, 18 incidencias de mantenibilidad, 36 minutos de deuda técnica, 0,3 % de ratio, 7 vulnerabilidades, 0 hotspots de seguridad y 0 % de duplicación**. [Línea base E4](../evidencias/lab2/E4_20261202T094039Z.txt)

`reservar` tiene complejidad 13. El archivo `servicio_citas.py` obtuvo 240 puntos de hotspot frente a 15 de `main.py`, y el autor con más cambios hizo 8 de sus 10 commits. El servicio accede directamente a PostgreSQL, SMTP y al reloj. [Diagnóstico E5](../evidencias/lab2/E5_20261202T094817Z.txt) · [Mapa B.4](../lab2-bitacora.md#b4--mapa-de-componentes)

### Requisitos de calidad

Cada requisito sigue GQM. Se describe el objetivo, se plantea una pregunta verificable y se establece una métrica con un umbral de aceptación. Las subcaracterísticas se toman del modelo de calidad de producto. [ISO/IEC 25010:2023](https://www.iso.org/standard/78176.html)

| ID | Característica y subcaracterística | Objetivo y pregunta | Métrica y umbral | Comprobación |
|---|---|---|---|---|
| RC-1 | Seguridad · Confidencialidad | Proteger los datos de las citas. ¿Cuántas vulnerabilidades permanecen abiertas después de su plazo? | **0 vulnerabilidades altas o críticas abiertas fuera del plazo de §8.** | En el Lab 2 se contrastarán los hallazgos de Semgrep, Trivy y SonarQube con las fechas de detección y cierre del registro de hallazgos. G1 y G2 aportarán las salidas de análisis. |
| RC-2 | Mantenibilidad · Modularidad | Proteger los límites de la arquitectura. ¿Cuántos contratos de imports se incumplen en `main`? | **0 contratos incumplidos** con `lint-imports`. | En el Lab 2 se comprobará con los contratos de la Parte H, su evidencia y las ejecuciones en G0 y G1. |
| RC-3 | Mantenibilidad · Capacidad para ser probado | Aislar las reglas de reserva y cancelación. ¿Pasan sus pruebas unitarias con los servicios externos detenidos y un reloj controlado en el caso temporal? | **100 %** de las pruebas unitarias de ambas operaciones en verde, con al menos un caso de límite temporal con reloj fijo, y **0 contenedores activos** de PostgreSQL y Mailpit para este proyecto. | En el Lab 2, E10b guardará el estado de los servicios y la salida de `pytest -m "not caracterizacion" -v`. El listado deberá mostrar casos de ambas operaciones y el caso temporal. |
| RC-4 | Mantenibilidad · Modificabilidad | Limitar el esfuerzo estimado de corregir la deuda mientras cambia el diseño. ¿Qué proporción del coste de desarrollo representa la deuda? | **Ratio global en `main` ≤ 0,5 %**, según `sqale_debt_ratio`. | Se comprobará tras cada análisis de `main` y se comparará con E4. G2 aplica sus condiciones al código nuevo de cada PR. |
| RC-5 | Fiabilidad · Disponibilidad | Mantener utilizable la reserva. ¿Qué proporción de intentos elegibles obtiene una confirmación HTTP `201`? | **SLO provisional ≥ 99 %** en una ventana móvil de **30 días**. Numerador: respuestas `201`. Denominador: intentos elegibles observados en la entrada del servicio. | Se medirá en el Lab 5. El panel contará los errores del servicio y los timeouts como fallos, y excluirá los rechazos de negocio identificados, como validaciones previstas o falta de hueco. Una ventana sin intentos elegibles quedará sin medición. |

RC-1 y RC-2 fijan un mínimo de confidencialidad y separación de componentes a partir del diagnóstico. RC-3 responde a las tres dependencias del servicio heredado y quedará verificable cuando haya pruebas aisladas. Para RC-4, el límite de 0,5 % deja **0,2 puntos porcentuales** sobre el 0,3 % publicado en la línea base durante el primer ciclo de refactorización. El ratio global permite seguir la deuda heredada durante ese ciclo. Si se supera el umbral, se revisarán el alcance del análisis y los archivos con hallazgos antes de atribuir la variación a los cambios del servicio. En RC-5, el 99 % es un objetivo provisional y admite hasta un 1 % de fallos. [E3](../evidencias/lab2/E3_20261202T092615Z.txt) acredita el recorrido de una reserva y sirve para elegir el flujo que instrumentará el Lab 5.

## 2. Marco normativo  ·  Lab 2

**RGPD.** En una explotación real, la especialidad y los datos de una cita asociados a una persona pueden revelar información de salud. La clínica que decide las finalidades documentará la base del artículo 6 y la condición aplicable del artículo 9. Si ReservaSalud presta el servicio siguiendo sus instrucciones, habrá que formalizar el encargo de tratamiento del artículo 28. En el laboratorio se usan pacientes y teléfonos sintéticos, PostgreSQL local y Mailpit. Las pruebas, registros, evidencias y prompts utilizan esos datos ficticios. [RGPD, arts. 5, 6, 9 y 28](https://www.boe.es/buscar/doc.php?id=DOUE-L-2016-80807)

**NIS2 y CRA.** Para el caso de clínicas privadas, NIS2 es la primera comprobación de ámbito. Su anexo I incluye a los prestadores de asistencia sanitaria. La aplicación a cada entidad depende de su actividad, tamaño, posibles excepciones y norma nacional. Una clínica sujeta a NIS2 puede trasladar requisitos de seguridad de la cadena de suministro a ReservaSalud. La posible inclusión directa del proveedor se evaluará según su actividad. [NIS2, arts. 2 y 21 y anexo I](https://www.boe.es/buscar/doc.php?id=DOUE-L-2022-81963)

La hipótesis del laboratorio es que ReservaSalud se presta como SaaS independiente desde el navegador. Si se comercializa un producto con elementos digitales en la UE y el tratamiento remoto diseñado por el fabricante o bajo su responsabilidad resulta necesario para alguna función del producto, se reevaluará su encaje en la CRA. Este criterio aplica la respuesta sobre SaaS de la Práctica 2 de Calidad de Software, parte A, pregunta 6, y el caso B12.d. [CRA, arts. 2 y 3](https://www.boe.es/buscar/doc.php?id=DOUE-L-2024-81720) · [Orientaciones de la Comisión](https://www.boe.es/buscar/doc.php?id=DOUE-Z-2026-70068)

**ENS.** El caso describe clínicas privadas. El supuesto se revisará si un contrato incorpora servicios o soluciones para una entidad pública en el ejercicio de sus competencias. [Real Decreto 311/2022, art. 2](https://www.boe.es/eli/es/rd/2022/05/03/311/con#a2)

**Reglamento de IA.** Para la futura sugerencia de huecos, la hipótesis del Tema 3 es riesgo mínimo cuando la función se limita a proponer horas disponibles. En el Lab 3 se documentarán finalidad, proveedor, usuarios y efecto sobre la decisión. Si la función incorpora priorización clínica, triaje de urgencias o decisiones sobre el acceso a servicios sanitarios públicos, se revisará la clasificación con el artículo 6 y el anexo III. [Reglamento de IA, art. 6 y anexo III](https://boe.es/doue/2024/1689/L00001-00144.pdf)

## 3. Organización y roles  ·  Lab 2

El autor prepara cambios y evidencias. El revisor asignado comprueba el PR y la reproducibilidad. El profesor actúa como Tech Lead en decisiones de arquitectura, umbrales y excepciones. En la tabla, R ejecuta, A responde de la decisión, C participa en la consulta e I recibe el resultado.

| Decisión o trabajo | Autor | Revisor asignado | Profesor · Tech Lead |
|---|---|---|---|
| Preparar el cambio, las pruebas y las evidencias del PR | R/A | C | I |
| Revisar el PR y comprobar que se resolvieron los bloqueos | C | R/A | I |
| Cambiar umbrales, aprobar un ADR o aceptar una excepción | R | C | A |
| Clasificar un hallazgo y verificar su corrección | R | R | A |

El revisor tiene acceso como colaborador. En la Parte I se declararán los propietarios de las rutas en `CODEOWNERS` y se exigirá su revisión en el ruleset.

## 4. Objetivos de calidad (SLI, SLO y presupuesto de error)  ·  Lab 5
<!-- Se completa en el Lab 5. -->

## 5. Estándares y Definition of Done  ·  Lab 2

- El cambio entra por PR y enlaza su issue. El título y los commits siguen Conventional Commits. El PR completa el resumen, alcance, evidencia e impacto de arquitectura con la [plantilla del repositorio](../../.github/pull_request_template.md).
- El autor enlaza pruebas y salidas reproducibles en el [índice de evidencias](../evidencias/lab2/INDICE.md). Si usó IA, documenta su intervención conforme a la política del laboratorio y verifica el resultado incorporado.
- La caracterización pasa cuando el cambio afecta al código o a su comportamiento. Todos los gates implantados que apliquen al cambio deben pasar. Las evidencias de un rechazo deliberado se identifican como pruebas del control.
- El revisor comprueba el diff y las evidencias. El autor responde y resuelve las conversaciones que bloquean la fusión. Los cambios de arquitectura enlazan un ADR.

## 6. Estrategia de pruebas  ·  Lab 2 (inicio) y Lab 3

1. **Base unitaria.** Verificar reglas de reserva y cancelación, asignación y duración. Usar dobles del repositorio, el notificador y el reloj para ejecutar los casos de RC-3 con PostgreSQL y Mailpit detenidos. E10b dejará constancia del entorno y de los casos ejecutados.
2. **Caracterización.** Fijar primero las respuestas HTTP y los efectos del servicio heredado con PostgreSQL y Mailpit. Usar particiones de equivalencia y valores límite para reserva, cancelación e historial. E6 comprobará que la suite conserva el comportamiento que se pretende mantener.
3. **Extremo a extremo.** Mantener una comprobación corta del recorrido crítico de E3, desde el POST de reserva hasta la cita activa del historial y el aviso capturado por Mailpit. El Lab 3 ampliará los escenarios críticos, la cobertura de contratos y la evaluación por mutación.

## 7. Quality Gates  ·  Lab 2 (G0–G3), Lab 3 (G5), Lab 4 (G4), Lab 5 (G6)

[E2 y E2b](../evidencias/lab2/INDICE.md) acreditan la protección inicial de `main` con PR obligatorio y 0 aprobaciones requeridas. La Parte I implantó los cuatro checks requeridos y la aprobación obligatoria para fusionar en `main`. Los criterios de G4–G6 son propuestas de planificación que se afinarán con los datos de sus laboratorios.

| Gate y estado | Criterio | Umbral | Acción | Responsable | Evidencia |
|---|---|---|---|---|---|
| G0 · Antes del commit · Implantado | Hooks de configuración, estilo, secretos y arquitectura con pre-commit, Ruff, Gitleaks e import-linter. | Todos los hooks aplicables pasan. Cero secretos detectados y cero contratos rotos. | Bloquea el commit si falla un hook. | Autor | [Configuración activa](../../.pre-commit-config.yaml) · [E12a](../evidencias/lab2/E12a_20261203T141212Z.txt) · [E12b](../evidencias/lab2/E12b_20261203T141213Z.txt) |
| G1 · CI · Implantado | «G1 · Build, estilo, arquitectura y pruebas», «G1 · SAST (Semgrep)» y «G1 · SCA (Trivy)». | Build, Ruff, arquitectura y pytest pasan. Semgrep registra cero hallazgos bloqueantes. Trivy registra cero vulnerabilidades altas o críticas con corrección disponible en `requirements.txt`. | Actions marca el fallo y el ruleset impide fusionar. | Autor | [Workflow activo](../../.github/workflows/calidad.yml) · [E13a](../evidencias/lab2/E13a_20261204T155032Z.txt) · [E13b](../evidencias/lab2/E13b_20261204T173411Z.txt) · [E14a](../evidencias/lab2/E14a_20261211T120222Z.txt) |
| G2 · Código nuevo · Implantado | «G2 · SonarQube Cloud (Sonar way)» evalúa el código nuevo e importa `coverage.xml` de G1. | Sonar way aprobado. En código nuevo, calificación A en fiabilidad, seguridad y mantenibilidad, 100 % de hotspots revisados, cobertura ≥ 80 % y duplicación ≤ 3 % cuando se evalúan. | El check requerido impide fusionar si Sonar devuelve un fallo. | Autor | [E13b](../evidencias/lab2/E13b_20261204T173411Z.txt) · [Importación de cobertura y veredicto de Sonar](https://github.com/hutsebautvictor-star/reservasalud/actions/runs/48781883027/job/149972461827) |
| G3 · Revisión y fusión · Implantado | Aprobación de un code owner distinto del autor y comprobación de las condiciones de fusión. | Una aprobación válida del code owner, aprobación del último cambio revisable, invalidación de aprobaciones obsoletas, conversaciones resueltas, rama actualizada y los cuatro checks de G1 y G2 en verde. | El ruleset impide fusionar hasta que se cumplan las condiciones. | Revisor valida. Autor corrige. | [Ruleset activo](https://github.com/hutsebautvictor-star/reservasalud/rules/28496068) · [CODEOWNERS](../../.github/CODEOWNERS) · [E14b](../evidencias/lab2/E14b_20261211T120310Z.txt) · [E14c](../evidencias/lab2/E14c_20261211T120313Z.txt) |
| G4 · Publicación · Planificado, Lab 4 | Comprobar la procedencia e integridad del artefacto de release. | Propuesta: cada artefacto lleva SBOM y suma verificable, y pasan los controles de publicación que se definan en Lab 4. | Bloquear la publicación si falla la verificación. | Autor y Tech Lead | Informes de verificación y artefactos de la release. |
| G5 · Eficacia de pruebas · Planificado, Lab 3 | Verificar casos críticos con contratos y detectar regresiones con la suite ampliada y la mutación. | Propuesta: cero fallos en la suite obligatoria. Fijar el umbral de mutación tras medir la línea base del Lab 3. | Bloquear ante fallos de la suite y revisar inicialmente la puntuación de mutación. | Autor y revisor | Informes de pruebas, contratos y mutación. |
| G6 · Operación · Planificado, Lab 5 | Comparar el SLI de reserva con el SLO RC-5 y su presupuesto de error. | Propuesta: ≥ 99 % de intentos elegibles con HTTP 201 en 30 días. | Avisar y revisar el despliegue y los cambios de riesgo si se agota el presupuesto. | Tech Lead | Panel y registro del presupuesto de error. |

En el análisis de referencia, Sonar evaluó las condiciones de cambios nuevos y registró 96,9 % de cobertura y 0,0 % de duplicación. E4 conserva el análisis automático de línea base. [Job de Sonar en main](https://github.com/hutsebautvictor-star/reservasalud/actions/runs/48781883027/job/149972461827)

## 8. Seguridad y cadena de suministro  ·  Lab 2 y Lab 4

El Lab 2 combina Gitleaks para secretos, Semgrep para análisis estático, Trivy para dependencias, SonarQube Cloud para calidad y seguridad del código y Dependabot para avisos y actualizaciones. Dependabot ya está activado en [su configuración](../../.github/dependabot.yml). El workflow de Calidad y los hooks de la Parte I usan referencias fijadas. El autor revisará las actualizaciones y sus resultados antes de fusionarlas.

El autor registra el hallazgo confirmado, su severidad, revisión, responsable, fecha de detección y evidencia. El plazo del plan empieza al confirmar el hallazgo. Las vulnerabilidades **críticas se corrigen en 48 horas** y las **altas en 7 días**. Las demás se priorizan en el triaje. El revisor comprueba el resultado de la corrección y el Tech Lead decide sobre excepciones, dejando responsable, plazo y evidencia. Los detalles de información sensible y de vulnerabilidades sin corregir se registran en borradores privados.

Trivy en G1 aplica el filtro del workflow activo a vulnerabilidades altas y críticas con corrección disponible. El registro de RC-1 conserva también los hallazgos pendientes de parche y su mitigación. [Configuración de filtros en Trivy](https://trivy.dev/docs/latest/guide/configuration/filtering/)

## 9. Despliegue y gestión de cambios  ·  Lab 4

## 10. Observabilidad e incidentes  ·  Lab 5

## 11. Fiabilidad y resiliencia  ·  Lab 5

## 12. Métricas e informes  ·  Lab 2 (línea base) y Lab 5

La columna v1.0.0 recoge las mediciones de `main` para `40daf46af12663e6db94b93deba745c5a0c738df`, tras fusionar el plan de partida. [CI del análisis de referencia](https://github.com/hutsebautvictor-star/reservasalud/actions/runs/48781883027) · [Mediciones de SonarQube Cloud](https://sonarcloud.io/summary/overall?id=hutsebautvictor-star_reservasalud2)

| Métrica | Línea base 0.9 | v1.0.0 | Evidencia |
|---|---:|---|---|
| Líneas de código | 431 | 411 | E4 y Sonar |
| Mantenibilidad | A | A | E4 y Sonar |
| Incidencias de mantenibilidad | 18 | 0 | E4 y Sonar |
| Deuda técnica | 36 min | 0 min | E4 y Sonar |
| Ratio de deuda técnica | 0,3 % | 0,0 % | E4 y Sonar |
| Vulnerabilidades informadas por Sonar | 7 en total. El hallazgo de C.5 se clasificó como BLOCKER. | 0 | E4, [diagnóstico C.5](../lab2-bitacora.md) y Sonar |
| Hotspots de seguridad | 0 | 0 | E4 y Sonar |
| Duplicación | 0,0 % | 0,0 % | E4 y Sonar |
| V(G) máxima en `src/` | 13 en `ServicioCitas.reservar` | 8 en [validar_solicitud](../../src/citas_api/dominio/modelos.py#L45) | E5 y Ruff |
| V(G) de reserva y cancelación | 13 y 5 | 3 y 2 en los casos de uso. La regla de cancelación extraída tiene V(G) 4. | E5 y [casos de uso](../../src/citas_api/aplicacion/citas.py) |
| Pruebas | — | 44 aprobadas. E10a desglosa 31 de caracterización y 13 unitarias. | [E10a](../evidencias/lab2/E10a_20261203T094404Z.txt) · [Pruebas en CI](https://github.com/hutsebautvictor-star/reservasalud/actions/runs/48781883027/job/149972140197) |
| Cobertura global en Sonar | — | 97,0 % global y 98,1 % de líneas | Sonar |
| Vulnerabilidades de dependencias en Trivy | — | 0 altas o críticas con corrección disponible en `requirements.txt` | [Job de Trivy](https://github.com/hutsebautvictor-star/reservasalud/actions/runs/48781883027/job/149972140660) |
| Hotspot del servicio y de la capa HTTP | 240 y 15 | Medición histórica del servicio heredado y su capa HTTP | E5 |
| Concentración de cambios del autor principal del servicio | 8 de 10 (80 %) | Medición histórica del servicio heredado | E5 |
| Títulos Conventional Commits del historial original | 4 de 15 | 4 de 15 en `lab2-inicio` | E5 |

[E4](../evidencias/lab2/E4_20261202T094039Z.txt) y [E5](../evidencias/lab2/E5_20261202T094817Z.txt) registran la línea base. La complejidad de cierre se midió con Ruff 0.17.6 y `ruff check src --select C901 --config 'lint.mccabe.max-complexity=1' --output-format concise`. Los SLI y el SLO de operación se instrumentarán en el Lab 5.

## 13. Riesgos  ·  Lab 2

| Riesgo | Probabilidad | Impacto | Evidencia o señal | Mitigación y responsable |
|---|---|---|---|---|
| Pérdida de conocimiento del servicio si falta su autor principal | Alta | Alto | Un autor hizo el 80 % de los cambios en el hotspot del servicio. E5 | Dividir el refactor en PR pequeños, documentar decisiones en ADR e involucrar al revisor. Autor y revisor. |
| Exposición de datos del historial al desplegar la versión heredada | Media | Alto | Hallazgo de confidencialidad registrado en C.5. | Mantener el aviso en el borrador privado, aplicar la corrección en la Parte E y verificar la consulta con datos ficticios. Autor y revisor. |
| Regresiones en reserva o cancelación durante el refactor | Alta | Alto | Dependencias directas de PostgreSQL, SMTP y reloj en B.4, y V(G) 13 en reserva según E5. | Fijar el comportamiento con caracterización y usar dobles y reloj fijo en unitarias. Autor. |

## 14. Mejora continua y revisión  ·  Lab 2

Al cierre de cada laboratorio y cuando cambie un umbral, un gate o el alcance del producto, el autor propone la revisión del plan en un PR. El revisor contrasta las evidencias. El profesor, como Tech Lead, decide los cambios de criterio y las excepciones. La tabla de versiones y el PR registran la fecha, la decisión y las evidencias utilizadas. La comparación de cierre de v1.0.0 con E4 y E5 queda registrada en §12.
