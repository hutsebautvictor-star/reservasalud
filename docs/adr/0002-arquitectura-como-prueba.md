# ADR-0002 · Verificar la arquitectura mediante contratos de imports

- **Estado** · Aceptada
- **Fecha** · 2026-12-03
- **Decisores** · Equipo de desarrollo de citas-api

## Contexto

La [ADR-0001](https://github.com/hutsebautvictor-star/reservasalud/blob/db146ddfe405b1583f31bd9a569736a108990094/docs/adr/0001-arquitectura-hexagonal.md) propone puertos y adaptadores para probar las reglas de reserva y cancelación con dobles. La aplicación ya se migró en el PR #14. Un import de infraestructura en el dominio podría volver a acoplar esas reglas a servicios externos. La dependencia puede llegar a los casos de uso a través de un módulo intermedio del dominio.

## Opciones consideradas

1. **Revisión manual.** Permite entender el motivo de un import y valorar excepciones. En cada PR habría que recorrer los módulos que ya existen para detectar dependencias indirectas.
2. **Comprobación propia con `ast`.** Puede localizar imports directos y adaptarse al proyecto. Resolver imports relativos, recorrer las dependencias transitivas y producir un informe requeriría mantener un analizador.
3. **Contratos con import-linter.** Calcula el grafo de módulos y comprueba la dirección de las dependencias y las prohibiciones directas e indirectas desde `pyproject.toml`.

## Decisión

Usamos import-linter 2.17 con tres contratos. El primero fija la dirección `api → adaptadores → aplicacion → dominio`. El segundo mantiene el dominio libre de frameworks e infraestructura, incluidos los clientes HTTP `httpx` y `httpx2`. El tercero impide que los casos de uso dependan de FastAPI, Starlette, SQLAlchemy, psycopg y SMTP. La composición de los adaptadores concretos permanece en la capa HTTP.

[E11a](../evidencias/lab2/E11a_20261203T101659Z.txt) muestra la cadena `aplicacion.citas → dominio.modelos → smtplib` y la equivalente hacia SQLAlchemy. Los dos contratos de prohibición detectaron las dependencias y el de capas se mantuvo verde. Tras retirar los imports temporales, [E11b](../evidencias/lab2/E11b_20261203T101659Z.txt) registró tres contratos cumplidos y código 0.

## Consecuencias

- El informe identifica los módulos y la cadena que hay que revisar cuando aparece una dependencia prohibida. La Parte I integrará la misma comprobación en el hook local y en CI.
- El analizador y la configuración requieren mantenimiento cuando se reorganizan los paquetes. La comprobación estática cubre los imports que reconoce el grafo.
- El principal riesgo es acumular entradas en `ignore_imports`. Si surge una excepción, registraremos en el PR el import exacto, su motivo, la forma de comprobarlo y la condición para retirarlo. La configuración inicial tiene cero excepciones.
- El indicador es `Contracts: 3 kept, 0 broken` en la versión que se propone integrar. Cualquier excepción nueva debe estar asociada a una justificación revisada.
