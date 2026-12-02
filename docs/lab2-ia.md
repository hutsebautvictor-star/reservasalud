He leído la política de uso de IA de la asignatura.

# Declaración de uso de IA · Lab 2 · E028

## Entrada 1

**Prompt:**

> Soy Víctor y estoy haciendo el Lab 2 de Calidad de Software. Te adjunto la guía del estudiante y el ZIP inicial de ReservaSalud. Quiero que seas mi tutor técnico y que tomes la iniciativa al orientar el trabajo, dentro de la política de uso de IA de la sección 4.5.
>
> Lee los dos archivos y dime cómo empezarías tú. Decide qué mirar primero, por qué y qué resultado tendría que comprobar antes de avanzar. Si algún archivo no se puede abrir, dime cuál. Si necesitas información sobre mi entorno para orientar el primer paso, pídeme solo lo imprescindible. Basa tus afirmaciones sobre el repositorio en archivos que hayas leído. Yo ejecutaré las comprobaciones en mi entorno, redactaré los entregables evaluados y haré los commits.

**Respuesta de la IA:**

He leído la [guía del estudiante](<C:/Users/victo/Desktop/Calidad/Lab 2/CS-T2-03_LAB_Lab2_Diagnostico_Plan_ACS_Arquitectura_ESTUDIANTE.pdf>) y los archivos relevantes del [ZIP inicial](<C:/Users/victo/Desktop/Calidad/Lab 2/reservasalud-lab2.zip>). **Empezaría por comprobar Docker desde Ubuntu (WSL2)**. PostgreSQL y Mailpit son necesarios para verificar el recorrido completo de una reserva. Si Docker falla aquí, ya tienes un problema concreto que resolver antes de arrancar la API.

```lua
python3 --version
make --version | head -1
docker compose version
docker run --rm hello-world
```

**Avanza a la Parte A cuando** veas Python `3.12.x`, `make` disponible, Compose `2.x` o posterior y el mensaje `Hello from Docker!`. El punto de control de la Parte 0 también pide que `docker ps -a --filter name=oralab-26ai` muestre el contenedor de Bases de Datos. Si falla alguna comprobación, con el comando y su salida exacta basta para orientar el siguiente paso.

1. **Comprueba la versión de partida al extraer el ZIP.** En la carpeta `reservasalud`, ejecuta `git log --oneline -5` y `git rev-parse HEAD 'lab2-inicio^{commit}'`. En una copia recién extraída, los dos hashes del segundo comando deberían coincidir. En el `.git/packed-refs` del ZIP, `main` y la etiqueta `lab2-inicio` apuntan al mismo commit. Ese historial te hará falta para el diagnóstico de la Parte C.
2. **Para la primera prueba funcional, mira `Makefile` y `compose.yaml`.** Tras la Parte A, usa `make entorno`, `make arrancar` y `docker compose ps`. Hay una discrepancia concreta en B.2 y E3. La guía usa los puertos `8000` y `8025`, mientras que el ZIP publica **`18000` para la API y `18025` para Mailpit**, tal como indica también `README.md`. Usa `http://localhost:18000/docs` y `http://localhost:18025`.
3. **Antes de pasar al diagnóstico, comprueba una reserva completa.** Cuando PostgreSQL figure como `healthy`, haz un `POST /citas` con datos ficticios y una fecha laborable futura. Busca tres resultados de esa misma reserva: **HTTP `201` con un ID**, la cita en el historial y un mensaje de confirmación en Mailpit. Para seguir el recorrido en el código, empieza por `src/citas_api/main.py`, que delega en `ServicioCitas.reservar`, y sigue ese método hasta el guardado y el envío.

La sección 4.5 pide declarar también las consultas de tutoría. Registra esta consulta en `docs/lab2-ia.md` con el prompt literal y escribe «no aplica» en «Código recibido» y «Evidencia de ejecución».

## Entrada 2

**Prompt:**

> Vamos a cerrar la Parte 0. Coteja los comandos que me propusiste con el punto de control del PDF y dame un único bloque para ejecutar en Ubuntu (WSL2). Dime qué salidas quieres que te pegue para que luego decidas si puedo pasar a la Parte A.

**Respuesta de la IA:**

Ejecuta este bloque en **Ubuntu (WSL2)**. Incluye las comprobaciones del Lab 1 del paso 0.1 y las de Docker del paso 0.2. Añado `docker --version` porque la guía también pide esa salida para la bitácora. [Guía, Parte 0, pp. 17–18](<C:/Users/victo/Desktop/Calidad/Lab 2/CS-T2-03_LAB_Lab2_Diagnostico_Plan_ACS_Arquitectura_ESTUDIANTE.pdf>)

```lua
python3 --version
git --version
gh --version | head -1
gh auth status
code --version | head -1
make --version | head -1
docker --version
docker compose version
docker run --rm hello-world
docker ps -a --filter name=oralab-26ai
```

**Pégame estas salidas:**

- Las líneas de versión de Python, Git, `gh`, VS Code, `make`, Docker y Compose.
- De `gh auth status`, solo la línea que confirma la sesión en `github.com` o el error exacto.
- De `hello-world`, la línea `Hello from Docker!` o el error exacto.
- Del último comando, la cabecera y la fila de `oralab-26ai`. Si solo sale la cabecera, pégala tal cual.

Para dar paso a la Parte A comprobaré que tienes **Python 3.12.x**, las herramientas disponibles y sesión en GitHub. El punto de control de Docker pide que **`hello-world` funcione, Compose sea 2.x o posterior y `oralab-26ai` aparezca en la lista**. El contenedor de Oracle puede estar parado. La evidencia E1 se guarda más adelante, en A.7.

## Entrada 3

**Prompt:**

> Estas son mis salidas de la Parte 0 en Ubuntu 24.04 (WSL2):
>
> Python 3.12.3
> git version 2.43.0
> gh version 2.45.0
> ✓ Logged in to github.com
> VS Code 1.145.2
> GNU Make 4.3
>
> Los cuatro comandos de Docker devolvieron `docker: command not found`. Docker Desktop está arrancado en Windows y la integración con Ubuntu está desactivada. Al buscar `oralab-26ai` desde Windows solo salió la cabecera.
>
> ¿Qué comprobarías primero para cerrar la Parte 0?

**Respuesta de la IA:**

Primero comprobaría que **Ubuntu puede acceder al motor de Docker Desktop**. Las demás herramientas de la Parte 0 ya responden. En Docker Desktop, activa **Settings → Resources → WSL Integration → Ubuntu**, aplica el cambio y abre una terminal nueva de Ubuntu.

Ejecuta `docker version`. Si aparecen las secciones **Client** y **Server**, ejecuta el resto de las comprobaciones:

```lua
docker compose version
docker run --rm hello-world
docker ps -a --filter name=oralab-26ai
```

Para cerrar la Parte 0 según la guía, debes ver **Compose 2.x o posterior**, `Hello from Docker!` y una fila para `oralab-26ai`, aunque esté parado. Si vuelve a salir solo la cabecera, quedará pendiente localizar el contenedor de Bases de Datos. Activar la integración da acceso al motor desde Ubuntu, pero no crea el contenedor.

## Entrada 4

**Prompt:**

> No curso Administración de Bases de Datos y no tengo el contenedor oralab-26ai. Docker y Compose ya funcionan desde Ubuntu y hello-world devuelve «Hello from Docker!». Dejo la comprobación de Oracle pendiente de consultar con el profesor. Con ese estado, dime cuál es el primer paso de la Parte A y cómo compruebo que ha salido bien.

**Respuesta de la IA:**

El **paso A.1** es copiar el ZIP a tu carpeta personal de Ubuntu y descomprimirlo allí, conservando el historial de Git. Puedes hacerlo con Docker ya operativo y la consulta sobre Oracle pendiente. [Guía, paso A.1, p. 19](<C:/Users/victo/Desktop/Calidad/Lab 2/CS-T2-03_LAB_Lab2_Diagnostico_Plan_ACS_Arquitectura_ESTUDIANTE.pdf>)

Ejecuta este bloque en Ubuntu (WSL2):

```bash
cd ~ &&
cp '/mnt/c/Users/victo/Desktop/Calidad/Lab 2/reservasalud-lab2.zip' . &&
unzip -q reservasalud-lab2.zip &&
cd reservasalud &&
git log -5 --oneline &&
git tag &&
git rev-parse HEAD 'lab2-inicio^{commit}'
```

**A.1 ha salido bien** si `git log` muestra cinco commits, `git tag` incluye `lab2-inicio` y los dos hashes finales coinciden. En el ZIP que revisé, ambos corresponden al commit que empieza por `245e606`. Con eso puedes pasar a A.2, donde publicarás el repositorio en GitHub.

## Entrada 5

**Prompt:**

> He completado A.1 en Ubuntu. El repositorio está en /home/victo/reservasalud.
>
> git log -5 --oneline:
> 245e606 chore: punto de partida del Lab 2
> 17f99b0 feat(dominio): módulo agenda para la refactorización
> 98ac8bc hotfix horario hasta 19:30
> 159bcb1 docs: README
> 22b61df quitar espacios del teléfono también en el historial
>
> git tag: lab2-inicio
> HEAD y lab2-inicio: 245e60646c4359e9aac535f232dd6651e126fb47
>
> ¿Qué comprobarías antes de publicar el repositorio en A.2?

**Respuesta de la IA:**

A.1 está bien. Antes de publicar en A.2, comprobaría que vas a subir **el historial inicial intacto a tu propia cuenta de GitHub**.

Desde `/home/victo/reservasalud`, ejecuta:

```css
git status --short --branch
git rev-list --count main
git remote -v
gh auth status
```

- **Estado local.** `git status` debería mostrar solo `## main`. Si lista archivos, revisa qué son antes de publicar. El repositorio será público y, si añades algún cambio, conviene comprobar que queda libre de datos personales y credenciales.
- **Historial.** El recuento esperado es `15`, según el punto de control de A.2. Ya comprobaste que `HEAD` coincide con `lab2-inicio`.
- **Destino.** `git remote -v` debería salir vacío. El `.git/config` del ZIP viene sin remotos y A.2 configurará `origin`. En `gh auth status`, confirma que la cuenta activa es la tuya y comprueba en GitHub que el nombre `reservasalud` está disponible en esa cuenta.

Si todo cuadra, puedes ejecutar A.2. [Guía, paso A.2, pp. 19–20](<C:/Users/victo/Desktop/Calidad/Lab 2/CS-T2-03_LAB_Lab2_Diagnostico_Plan_ACS_Arquitectura_ESTUDIANTE.pdf>)

## Entrada 6

**Prompt:**

> He completado A.2. El repositorio es público en https://github.com/hutsebautvictor-star/reservasalud. Verifiqué que main tiene 15 commits y que lab2-inicio apunta al commit 245e606.
>
> Tengo docs/lab2-ia.md en local con el registro del experimento. Según la guía, ¿qué harías ahora en A.3? Indícame qué archivo hay que preparar, qué incluirías en ese cambio y cómo comprobarías que funciona.

**Respuesta de la IA:**

En **A.3 activaría la plantilla de Pull Request**. Crea el issue «Activar la plantilla de Pull Request» y, desde `main`, prepara el cambio en la rama que indica la guía. [Guía, paso A.3, p. 20](<C:/Users/victo/Desktop/Calidad/Lab 2/CS-T2-03_LAB_Lab2_Diagnostico_Plan_ACS_Arquitectura_ESTUDIANTE.pdf>)
```bash
git switch -c chore/plantilla-pr
mkdir -p .github
git mv plantillas/pull_request_template.md .github/pull_request_template.md
git diff --cached --name-status -M
```

**Qué incluiría.** El único cambio preparado para el commit debe ser el renombrado (`R100`). Usa la plantilla del ZIP tal cual. Ya incluye el enlace al issue, las casillas de los gates G0–G3 y el apartado de impacto en la arquitectura, con espacio para enlazar una ADR. Conserva tu `docs/lab2-ia.md` para A.7. Cuando llegues ahí, adapta el archivo que ya tienes, porque la redirección `>` de la guía sobrescribiría tu registro.



**Cómo lo comprobaría.** Abre el PR hacia `main` con `Closes #N`, usando el número real del issue. Revisa que **Files changed** muestre únicamente el movimiento. Tras **Squash and merge**, comprueba que el issue se cerró y que `.github/pull_request_template.md` está en `main`.



La prueba funcional es abrir el formulario web del siguiente PR y ver que la descripción se rellena automáticamente con **Quality gates** y **Architecture impact**. GitHub carga la plantilla una vez incorporada a la rama por defecto, así que ese es el momento de comprobarlo. [Documentación de GitHub](https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests/creating-a-pull-request-template-for-your-repository)

## Entrada 7

**Prompt:**

> A.3 está completado. El PR #2 se fusionó por squash en main, el issue #1 se cerró y la plantilla original está en .github/pull_request_template.md. La copia local está sincronizada. ¿Qué harías a continuación según la guía y qué información necesitas para dar ese paso?

**Respuesta de la IA:**

El siguiente paso es **A.4, invitar al compañero asignado para revisar tu repositorio**. El dato imprescindible es su **`@usuario` exacto de GitHub**. Consulta la asignación del profesor en el aula virtual y, si allí solo figura su nombre, confirma el usuario con el compañero. [Guía, paso A.4, p. 20](<C:/Users/victo/Desktop/Calidad/Lab 2/CS-T2-03_LAB_Lab2_Diagnostico_Plan_ACS_Arquitectura_ESTUDIANTE.pdf>)

En `reservasalud`, ve a **Settings → Collaborators → Add people**, selecciona ese usuario y envía la invitación. **A.4 queda confirmado cuando el compañero la acepta y aparece con acceso en Collaborators**, donde podrás distinguirlo de una invitación pendiente.

Para la revisión que te toca hacer a ti, necesitarás el enlace al repositorio que te haya asignado el profesor y aceptar la invitación correspondiente.

## Entrada 8

**Prompt:**

> GitHub confirma que mi revisor asignado aceptó la invitación y ya tiene acceso como colaborador. Según la guía, ¿qué harías ahora? Dame los valores exactos que configurarías y dime cómo comprobarías que el paso quedó bien.

**Respuesta de la IA:**

Ahora toca **A.5, proteger `main`**. En GitHub, abre **Settings → Rules → Rulesets → New ruleset → New branch ruleset** y configura estos valores. [Guía, paso A.5, p. 21](<C:/Users/victo/Desktop/Calidad/Lab 2/CS-T2-03_LAB_Lab2_Diagnostico_Plan_ACS_Arquitectura_ESTUDIANTE.pdf>) · [Documentación de GitHub](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/creating-rulesets-for-a-repository)

| Campo                                 | Valor                                            |
| ------------------------------------- | ------------------------------------------------ |
| Ruleset name                          | `main protegida`                                 |
| Enforcement status                    | `Active`                                         |
| Bypass list                           | Vacía, incluida tu cuenta                        |
| Target branches                       | **Add target → Include default branch** (`main`) |
| Restrict deletions                    | Marcado                                          |
| Block force pushes                    | Marcado                                          |
| Require a pull request before merging | Marcado                                          |
| Required approvals                    | `0`                                              |

Pulsa **Create**. Vuelve a **Rulesets**, abre `main protegida` y confirma que sigue en **Active**, que apunta a `main`, que el bypass está vacío y que las tres reglas quedaron marcadas. El PR se exige desde ahora. La aprobación obligatoria se incorpora en la Parte I.



La **prueba funcional** se guarda en A.7. En **E2**, GitHub debe rechazar el push directo a `main` con `GH013` y código de salida `1`. En **E2b**, la API debe devolver `"name": "main protegida"` y `"enforcement": "active"`. [Guía, paso A.7, p. 23](<C:/Users/victo/Desktop/Calidad/Lab 2/CS-T2-03_LAB_Lab2_Diagnostico_Plan_ACS_Arquitectura_ESTUDIANTE.pdf>)

## Entrada 9

**Prompt:**

> A.5 está completado. GitHub confirma que main protegida está activa, con PR obligatorio, cero aprobaciones, bloqueo del borrado y de force pushes, y sin bypass. La prueba E2 queda para A.7. ¿Qué harías ahora en A.6 y cómo verificarías que quedó bien?

**Respuesta de la IA:**

En **A.6 activaría Dependabot mediante un PR**, siguiendo el mismo flujo que en A.3. [Guía, paso A.6, pp. 21–22](<C:/Users/victo/Desktop/Calidad/Lab 2/CS-T2-03_LAB_Lab2_Diagnostico_Plan_ACS_Arquitectura_ESTUDIANTE.pdf>)

1. Crea el issue **Activar Dependabot**. Desde `main`, crea la rama `ci/dependabot` y ejecuta `git mv plantillas/dependabot.yml .github/dependabot.yml`. El PR debería contener solo ese movimiento. La plantilla ya configura `pip` para recibir parches de seguridad agrupados y `github-actions` para buscar actualizaciones semanales. [Configuración de Dependabot](https://docs.github.com/en/code-security/how-tos/secure-your-supply-chain/manage-your-dependency-security/customizing-dependabot-security-prs)
2. Abre el PR hacia `main` con `Closes #N`, usando el número del issue. Fusiónalo y sincroniza tu copia con `git switch main && git pull`.
3. En **Settings → Advanced Security** (o **Code security**, según tu interfaz), comprueba que estén activadas **Dependency graph**, **Dependabot alerts**, **Dependabot security updates** y **Grouped security updates**. [Opciones de seguridad de Dependabot](https://docs.github.com/en/code-security/how-tos/secure-your-supply-chain/secure-your-dependencies/configure-security-updates)

**Daría A.6 por completado** cuando el PR figure como fusionado, el issue esté cerrado, `git show main:.github/dependabot.yml` muestre la plantilla y las cuatro opciones estén activadas. La guía reserva la revisión de las alertas y su comparación con Trivy para la **Parte I**.

## Entrada 10

**Prompt:**

> A.6 está completado. El PR #4 se fusionó, el issue #3 se cerró y los cuatro ajustes de Dependabot están activos. Mi código de clase es E028 y ya tengo docs/lab2-ia.md con el registro del experimento. ¿Cómo harías A.7 conservando ese archivo y qué comprobarías para guardar E1, E2 y E2b?

**Respuesta de la IA:**

En **A.7 conservaría tu `docs/lab2-ia.md` y lo revisaría en el editor**. El comando de la guía que redirige la plantilla a ese archivo sobrescribiría tu registro. Comprueba que conserva la primera línea obligatoria, que el título indica **Lab 2 · E028** y que cada entrada tiene los siete campos. Para las consultas de tutoría, la guía indica «no aplica» en «Código recibido» y «Evidencia de ejecución». [Guía, §4.5 y paso A.7, pp. 22–23](<C:/Users/victo/Desktop/Calidad/Lab 2/CS-T2-03_LAB_Lab2_Diagnostico_Plan_ACS_Arquitectura_ESTUDIANTE.pdf>)



Desde `/home/victo/reservasalud`, parte de `main` sincronizada y crea la rama `docs/ia-y-evidencias`. Crea `docs/evidencias/estudiante.env` con `ESTUDIANTE=E028` y `LAB=2`. Deja la declaración y las evidencias **sin preparar para el commit** hasta terminar E2b.

### E1 · Versiones del equipo

En `docs/ia-y-evidencias`, ejecuta:
```bash
bash scripts/evidencia.sh E1 "Versiones del equipo" \
  bash -o pipefail -c 'python3 --version && git --version && docker --version && docker compose version && make --version | head -1'
```

Comprueba que el archivo contiene las **cinco versiones** y termina con `== CÓDIGO DE SALIDA: 0`.

### E2 · Rechazo del push directo

Ejecuta este bloque. Las comprobaciones previas hacen que el commit de prueba solo se cree si `main` coincide con `origin/main` y el área de preparación está vacía.
```bash
git switch main &&
test "$(git rev-parse HEAD)" = "$(git rev-parse origin/main)" &&
git diff --cached --quiet &&
git commit --allow-empty -m "prueba: push directo a main" &&
bash scripts/evidencia.sh E2 "Push directo a main rechazado por el ruleset" git push origin main
```

Abre el archivo **E2** y busca **`GH013` para `refs/heads/main`** y **`== CÓDIGO DE SALIDA: 1`**. El script devuelve `0` cuando consigue guardar la evidencia, así que para saber qué pasó con el push debes leer el código que quedó **dentro del archivo**. Si el push devuelve `0` o falla por otro motivo, revisa la causa antes de seguir.

### E2b · Ruleset activo

Cuando hayas confirmado el rechazo, usa `git reset --soft HEAD^` para retirar el commit local de prueba conservando tus archivos. Después consulta el ruleset y vuelve a tu rama:
```bash
git reset --soft HEAD^ &&
bash scripts/evidencia.sh E2b "Ruleset activo en el repositorio" \
  gh api 'repos/{owner}/{repo}/rulesets' &&
git switch docs/ia-y-evidencias
```

En **E2b**, busca `"name": "main protegida"`, `"enforcement": "active"` y código `0`. Antes de hacer tu commit, comprueba que las tres evidencias llevan `alumno=E028` y el repositorio correcto, que `docs/evidencias/lab2/INDICE.md` contiene **E1, E2 y E2b**, y que `bash scripts/verificar_lab2.sh` da `OK` para la declaración y `estudiante.env`. Los avisos de partes posteriores son esperables. Con eso, sube tu declaración y las evidencias juntas en el PR de A.7.

## Entrada 11

**Prompt:**

> A.7 está completado. El PR #6 se fusionó, main está sincronizada y las evidencias E1, E2 y E2b están en el índice. ¿Cómo empezarías la Parte B? Comprueba los puertos contra el ZIP y dime qué resultado verificarías antes de intentar la primera reserva.

**Respuesta de la IA:**

Empezaría por **B.1, arrancar el entorno en Ubuntu (WSL2)**. Desde `/home/victo/reservasalud`, ejecuta:
```bash
make entorno &&
source .venv/bin/activate &&
make arrancar &&
docker compose ps
```

Cotejé `compose.yaml` y `README.md` del ZIP. **Desde tu equipo, usa `18000` para la API y `18025` para Mailpit.** Los puertos `8000` y `8025` que aparecen en B.2 y E3 son los internos de los contenedores. [ZIP inicial](<C:/Users/victo/Desktop/Calidad/Lab 2/reservasalud-lab2.zip>) · [Guía, pp. 24–26](<C:/Users/victo/Desktop/Calidad/Lab 2/CS-T2-03_LAB_Lab2_Diagnostico_Plan_ACS_Arquitectura_ESTUDIANTE.pdf>)

| Servicio     | Puerto en tu equipo | Puerto en el contenedor |
| ------------ | ------------------- | ----------------------- |
| API          | `18000`             | `8000`                  |
| Mailpit web  | `18025`             | `8025`                  |
| Mailpit SMTP | `11025`             | `1025`                  |
| PostgreSQL   | `15432`             | `5432`                  |

**Antes de la primera reserva**, comprobaría que `docker compose ps` muestra los tres servicios en marcha, con `postgres` en **`healthy`**. Después verificaría que [Mailpit abre](http://localhost:18025) y que la API responde:
```rust
curl -fsS -w '\nHTTP %{http_code}\n' http://localhost:18000/salud
```

El resultado esperado es `{"estado":"ok"}` y `HTTP 200`. Con esas comprobaciones hechas, puedes abrir la [documentación interactiva de la API](http://localhost:18000/docs) y pasar a B.2.

## Entrada 12

**Prompt:**

> B.1 está completado. PostgreSQL está healthy, la API responde en el puerto 18000 y Mailpit abre en el 18025. ¿Cómo harías B.2 con una cita ficticia y qué salidas guardarías en E3 para demostrar que la reserva quedó registrada y que llegó el SMS?

**Respuesta de la IA:**

Haría la primera reserva **dentro de la captura de E3**. Así queda un solo `POST` y puedes relacionar su respuesta con la cita del historial y el aviso de Mailpit. Uso el paciente ficticio de la guía, el **9 de diciembre de 2026 a las 10:00**, y los puertos del ZIP. Si ejecutas el paso después de esa fecha, elige otro día laborable futuro. [Guía, B.2 y E3, pp. 25–26](<C:/Users/victo/Desktop/Calidad/Lab 2/CS-T2-03_LAB_Lab2_Diagnostico_Plan_ACS_Arquitectura_ESTUDIANTE.pdf>)



Desde `/home/victo/reservasalud`, ejecuta:
```swift
git switch -c docs/bitacora-sesion-1 &&
bash scripts/evidencia.sh E3 "Reserva creada, historial y SMS en Mailpit" \
  bash -o pipefail -c '
    curl -fsS -w "\nHTTP %{http_code}\n" -X POST \
      -H "Content-Type: application/json" --data "$1" \
      http://localhost:18000/citas &&
    curl -fsS -w "\nHTTP %{http_code}\n" \
      http://localhost:18000/pacientes/600111444/citas &&
    curl -fsS http://localhost:18025/api/v1/messages | python3 -m json.tool
  ' bash '{"paciente":"Paciente Prueba Tres","telefono":"600 111 444","especialidad":"cardiologia","inicio":"2026-12-09T10:00:00"}'
```

En el archivo **`E3_*.txt`** buscaría estas tres salidas:

| Salida                           | Qué debe demostrar                                                                                                                                                                        |
| -------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `POST /citas`                    | **HTTP 201**, un `id` y un profesional asignado. La cita de cardiología empieza a las `10:00` y termina a las `10:45`.                                                                    |
| `GET /pacientes/600111444/citas` | **HTTP 200** y una cita `activa` con **el mismo `id`**, especialidad y horario.                                                                                                           |
| Mailpit                          | Un mensaje para `600111444@sms.reservasalud.test`, con asunto **`Cita confirmada`** y la fecha y hora de esa cita en `Snippet`. Si aparece `Ref.`, coteja también ese número con el `id`. |

Abre el archivo completo en `docs/evidencias/lab2/`. Comprueba que la cabecera lleva `alumno=E028`, que el pie dice `== CÓDIGO DE SALIDA: 0` y que `INDICE.md` contiene la fila de E3. Referencia esa evidencia en tu bitácora y súbela con el PR al terminar la Parte B.

## Entrada 13

**Prompt:**

> B.2 está comprobado. E3 contiene la reserva con HTTP 201 e ID 1, el historial con HTTP 200 y la misma cita activa, y el mensaje de Mailpit con Ref. 1. ¿Cómo abordarías B.3 y B.4? Dime qué archivos y funciones consultarías para identificar las reglas del dominio y las dependencias externas del servicio.

**Respuesta de la IA:**

Empezaría por `src/citas_api/servicio_citas.py`. **Para B.3, sigue las decisiones que toma el servicio. Para B.4, sigue las llamadas que hace para completar la reserva.** [Guía, B.3 y B.4, pp. 26–27](<C:/Users/victo/Desktop/Calidad/Lab 2/CS-T2-03_LAB_Lab2_Diagnostico_Plan_ACS_Arquitectura_ESTUDIANTE.pdf>)

### B.3 · Reglas del dominio

- **`ServicioCitas.reservar` (línea 67).** Lee las validaciones en orden y busca los `HTTPException`. Luego sigue el cálculo de `fin` y la consulta que decide si un profesional está disponible. Esas dos partes también expresan reglas, aunque la reserva termine con éxito.
- **`ServicioCitas.cancelar` (línea 143).** Sigue el orden de las comprobaciones sobre la cita recuperada, su estado y el tiempo que falta para que empiece.
- **`src/citas_api/main.py`.** Consulta `SolicitudCita` y el endpoint `reservar` para distinguir qué valida FastAPI al recibir el JSON y qué decide después `ServicioCitas`.

Usa la solicitud válida de E3 como referencia. En `/docs`, cambia **un dato por intento** y provoca tres rechazos por motivos distintos. Puedes explorar especialidad, día y hora. En cada intento, compara el HTTP y `detail` observados con la condición del código que esperabas activar.

### B.4 · Dependencias externas

Sigue `POST /citas` desde `main.py` hasta `servicio.reservar(...)`. Luego localiza estas llamadas en `servicio_citas.py` y usa el recurso que hay detrás de cada una para dibujar tus flechas:

| Llamada que buscaría                                                     | Qué seguir en el mapa                                                                                  |
| ------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------ |
| `create_engine(...)` en `__init__` y `self.engine.begin()` en `reservar` | La conexión con **PostgreSQL**. `crear_tablas()` también te muestra cuándo se usa durante el arranque. |
| `smtplib.SMTP(...)` y `send_message(...)`                                | La entrega del aviso al servidor SMTP de **Mailpit**.                                                  |
| `datetime.now()`                                                         | La lectura del **reloj del sistema** para decidir si el inicio está en el pasado.                      |

Contrasta `DATABASE_URL`, `SMTP_HOST`, `SMTP_PORT` y `depends_on` con `compose.yaml`. Una vez dibujado el mapa, comprueba qué flechas dependen de contenedores y cuáles se ejecutan en el propio proceso. Esa distinción te servirá para explicar qué pasa si intentas probar `reservar` con Docker parado.
