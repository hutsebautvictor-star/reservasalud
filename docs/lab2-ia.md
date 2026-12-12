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

## Entrada 14

**Prompt:**

> La Parte B está completa. El PR #7 se fusionó, E3 está enlazada desde el índice y main está sincronizada. ¿Cómo harías C.1 para obtener la línea base de main en SonarQube Cloud? Dime qué datos de la cuenta o del proyecto necesitas y cómo comprobarías que E4 corresponde al primer análisis de ReservaSalud.

**Respuesta de la IA:**

Haría C.1 con **el análisis automático del `main` que acabas de sincronizar tras el PR #7**. Para empezar necesitas la **organización de SonarQube Cloud del Lab 1**. El repositorio ya está identificado como `hutsebautvictor-star/reservasalud`. Una vez importado, copia la **Project Key** exacta que aparece en **Overview → Information**. Esa es la clave que usarás en E4. [Guía, C.1, pp. 27–28](<C:/Users/victo/Desktop/Calidad/Lab 2/CS-T2-03_LAB_Lab2_Diagnostico_Plan_ACS_Arquitectura_ESTUDIANTE.pdf>)

1. Entra en SonarQube Cloud con GitHub y selecciona **«+» → Analyze new project → tu organización del Lab 1 → `reservasalud` → Set Up**. Elige **Previous version** como definición de código nuevo y deja activo **Automatic analysis**. Si el repositorio no aparece, comprueba que la aplicación de SonarQube Cloud en GitHub tenga acceso a `reservasalud`. [Configuración con GitHub](https://docs.sonarsource.com/sonarqube-cloud/getting-started/github)
2. Cuando termine, confirma en **Overview** que estás viendo `main` y en **Activity** que aparece su primer análisis. Comprueba también que el proyecto de SonarQube Cloud sea **público**, para que la consulta de E4 funcione sin credenciales. [Primer análisis](https://docs.sonarsource.com/sonarqube-cloud/getting-started/first-analysis) · [Visibilidad del proyecto](https://docs.sonarsource.com/sonarqube-cloud/managing-your-projects/administering-your-projects/setting-permissions)

**Para vincular E4 con ese primer análisis**, añadiría a las siete métricas que pide la guía el SHA de `origin/main` y la consulta al historial de análisis. Sustituye `PROJECT_KEY_REAL` antes de ejecutar el bloque en Ubuntu, desde la raíz del repositorio y antes de fusionar otro PR. [API de SonarQube Cloud](https://docs.sonarsource.com/sonarqube-cloud/appendices/web-api)
```bash
CLAVE='PROJECT_KEY_REAL'
bash scripts/evidencia.sh E4 "Línea base de SonarQube Cloud en main" \
  bash -o pipefail -c '
    git rev-parse origin/main &&
    curl -fsS "https://sonarcloud.io/api/project_analyses/search?project=$1&branch=main&ps=1" |
      python3 -m json.tool &&
    curl -fsS "https://sonarcloud.io/api/measures/component?component=$1&branch=main&metricKeys=ncloc,sqale_index,sqale_debt_ratio,sqale_rating,vulnerabilities,security_hotspots,duplicated_lines_density" |
      python3 -m json.tool
  ' bash "$CLAVE"
```

En el archivo **`E4_*.txt`**, comprobaría que **`paging.total` es `1`** y que **`analyses[0].revision` coincide con el SHA de `origin/main`**. Después verificaría la clave del proyecto, las siete medidas, el código de salida `0` y la fila de E4 en `INDICE.md`. Si ya aparecen varios análisis, revisa **Activity** antes de dar por buena la evidencia: la consulta de medidas devuelve los valores actuales. Para completar tu tabla de C.1, toma el recuento de issues de mantenibilidad de **Overview**.

## Entrada 15

**Prompt:**

> C.1 está completado y E4 está guardada. El proyecto correcto es hutsebautvictor-star_reservasalud2. La línea base de Sonar tiene 431 líneas de código, 36 minutos de deuda técnica y un ratio de 0,3 %. ¿Cómo harías C.2 a C.4 para medir complejidad, hotspots y bus factor, y comprobar el ratio con los datos del repositorio? Indícame qué salidas guardarías en E5.

**Respuesta de la IA:**

Haría C.2–C.4 sobre el **mismo código que analizó SonarQube en E4**. Usa el SHA registrado allí para consultar el historial y comprueba que `src/` y `pyproject.toml` siguen como en esa revisión. [Guía, C.2–C.4 y E5, pp. 28–32](<C:/Users/victo/Desktop/Calidad/Lab 2/CS-T2-03_LAB_Lab2_Diagnostico_Plan_ACS_Arquitectura_ESTUDIANTE.pdf>)

- **C.2 · Complejidad.** Con `.venv` activa, ejecuta primero `ruff check src` para ver los hallazgos de la configuración habitual. En `ServicioCitas.cancelar`, cuenta a mano los puntos de decisión y suma uno. Contrasta tu resultado con C901 y lee también el valor de `reservar`. Con el umbral `1`, Ruff solo lista funciones con `V(G) > 1`. Para sumar la complejidad por archivo, incluye también las funciones de valor `1`. [Configuración de McCabe en Ruff](https://docs.astral.sh/ruff/settings/#lint_mccabe_max-complexity)
- **C.3 · Hotspots y bus factor.** Para `servicio_citas.py` y `main.py`, multiplica **commits que tocan el archivo × suma de V(G) de sus funciones**. En el archivo con mayor puntuación, divide los commits del autor más frecuente entre el total de commits de ese archivo y multiplica por 100. Usa esa concentración para argumentar el riesgo de bus factor. Para revisar los 15 mensajes originales de Conventional Commits, usa `git log --format='%s' lab2-inicio`.
- **C.4 · Ratio de deuda.** Con tus datos de E4, el coste estimado de desarrollo es `431 × 30 = 12 930 min`. El cociente `36 ÷ 12 930 × 100` da **0,2784 %**, que redondeado a un decimal coincide con el **0,3 %** de SonarQube. [Definición del ratio de deuda técnica](https://docs.sonarsource.com/sonarqube-server/user-guide/code-metrics/metrics-definition)

**En E5 guardaría** los ocho archivos más modificados, el recuento explícito de los dos archivos comparados, los commits por autor y el historial de `servicio_citas.py`, y la salida de C901. Añadiría los recuentos explícitos al bloque de la guía para poder completar la tabla aunque uno de los dos archivos quede fuera de los ocho primeros.
```vbnet
BASE_E4='SHA_ANALIZADO_EN_E4'

bash scripts/evidencia.sh E5 "Hotspots y bus factor del historial; V(G) con Ruff" \
  bash -o pipefail -c '
    git log "$1" --format= --name-only |
      sed "/^$/d" | sort | uniq -c | sort -rn | sed -n "1,8p" &&
    git log "$1" --format= --name-only -- src/citas_api/servicio_citas.py src/citas_api/main.py |
      sed "/^$/d" | sort | uniq -c &&
    git shortlog -sn "$1" -- src/citas_api/servicio_citas.py &&
    git log "$1" --date=short --format="%ad %an %s" -- src/citas_api/servicio_citas.py &&
    ruff check src --select C901 --config "lint.mccabe.max-complexity=1" --output-format concise
  ' bash "$BASE_E4"
```

En el archivo de E5, un **código de salida `1` acompañado de los hallazgos `C901`** es esperable con ese umbral. Comprueba que se guardaron todos los bloques y que E5 figura en `INDICE.md`. En tu bitácora van la tabla de hotspots, tu interpretación del historial y el cálculo contrastado con E4. [Códigos de salida de Ruff](https://docs.astral.sh/ruff/linter/#exit-codes)

## Entrada 16

**Prompt:**

> C.2 a C.4 están completados y E5 está guardada. Para C.5, revisa por lectura del código cómo se construye la consulta del historial. Justifica el impacto y la severidad con el flujo de datos y dime cómo comprobarías si Sonar señaló ese mismo hallazgo. Limita la respuesta al diagnóstico estático y a la mitigación que se aplicaría en la Parte E.

**Respuesta de la IA:**

**Asignaría severidad alta al hallazgo de C.5.** El flujo permite que un dato de la petición cambie el filtro SQL que delimita qué citas devuelve el historial. El impacto principal es de **confidencialidad**. Según el plan que cita la guía, una severidad alta tiene un plazo de corrección de **7 días**. [Guía, C.5, pp. 32–33](<C:/Users/victo/Desktop/Calidad/Lab 2/CS-T2-03_LAB_Lab2_Diagnostico_Plan_ACS_Arquitectura_ESTUDIANTE.pdf>)

[Detalle del diagnóstico de seguridad conservado en el registro local.]

[Detalle de comprobación de ese hallazgo conservado en el registro local.]

**Mitigación en E.5.** Usa una sentencia fija con `WHERE telefono = :telefono` y pasa `{"telefono": tel}` como segundo argumento de `execute()`. Sigue el patrón que ya usa el mismo método al buscar el nombre del profesional con `:id`. Con el parámetro enlazado, el teléfono se procesa como valor y la estructura de la consulta queda fija. [Parámetros enlazados en SQLAlchemy](https://docs.sqlalchemy.org/en/20/tutorial/dbapi_transactions.html#sending-parameters)

## Entrada 17

**Prompt:**

> El diagnóstico está documentado. E4 y E5 recogen la línea base, y C.5 quedó registrado en un borrador privado. Para D.1, ¿qué requisitos de calidad medibles añadirías a RC-1 y RC-2? Justifica cada umbral con los datos del diagnóstico e indica cómo se comprobaría. Incluye un requisito de capacidad para ser probado y otro cuya medición quede para el Lab 5.

**Respuesta de la IA:**

Mantendría **RC-1 y RC-2** como los ejemplos de la guía y añadiría tres requisitos. En D.1, usa estas propuestas para redactar tu propio plan y deja explícito qué puedes comprobar ya y qué se medirá en el Lab 5. [Guía, D.1, pp. 33–34](<C:/Users/victo/Desktop/Calidad/Lab 2/CS-T2-03_LAB_Lab2_Diagnostico_Plan_ACS_Arquitectura_ESTUDIANTE.pdf>)

- **RC-3 · Mantenibilidad · Capacidad para ser probado.** Pondría como umbral que **pasen todas las pruebas unitarias de reserva y cancelación con PostgreSQL y Mailpit detenidos**, incluyendo al menos un caso de límite temporal con reloj fijo. En B.4 viste que el servicio heredado depende de la base de datos, el SMTP y la hora del sistema. El umbral comprueba que la refactorización permite probar esas reglas de forma aislada y determinista. Lo verificaría en **E10b** con la lista de contenedores y la salida de `pytest -m "not caracterizacion" -v`, comprobando que se ejecutaron casos de ambas operaciones.
- **RC-4 · Mantenibilidad · Deuda técnica.** Propondría un **ratio global en `main` ≤ 0,5 %**. E4 da **0,3 %**, así que el objetivo conserva una deuda baja y deja **0,2 puntos porcentuales** de margen durante la refactorización. Ese margen es una decisión inicial del plan. Lo comprobaría leyendo `sqale_debt_ratio` en SonarQube Cloud tras cada análisis de `main` y comparándolo con E4.
- **RC-5 · Fiabilidad · Disponibilidad de la reserva.** Dejaría para el Lab 5 un **SLO provisional de al menos el 99 % de intentos elegibles de reserva completados con HTTP `201` en una ventana móvil de 30 días**. E3 acredita una reserva completa y justifica escoger ese flujo, pero el porcentaje es un objetivo inicial: equivale a un presupuesto de un fallo por cada cien intentos elegibles. En el Lab 5 lo comprobaría en un panel que divida las reservas completadas entre los intentos elegibles, cuente los errores del servicio y los timeouts como fallos, y excluya los rechazos de negocio esperados.

## Entrada 18

**Prompt:**

> D.1 está completado. El borrador del plan tiene RC-1 a RC-5, con E3, E4 y E5 como línea base. Para D.2, ¿qué pondrías en las secciones que corresponden al Lab 2? Indica cómo definirías los gates G0–G3 y qué supuestos habría que comprobar para redactar el marco normativo.

**Respuesta de la IA:**

En D.2 actualizaría el título de `docs/quality/PLAN-ACS.md` a **v0.1**, añadiría la fila del historial y usaría E3, E4 y E5 para justificar las decisiones del plan. En §7, **G0–G3 quedan «en implantación» y G4–G6 «planificados»**. E2 acredita la protección inicial de `main`. La aprobación obligatoria y los checks requeridos llegan en I.5. [Guía, D.2 e I.5](<C:/Users/victo/Desktop/Calidad/Lab 2/CS-T2-03_LAB_Lab2_Diagnostico_Plan_ACS_Arquitectura_ESTUDIANTE.pdf>)

### Qué pondría en las secciones del Lab 2

| Sección | Qué concretaría al redactarla |
|---|---|
| **§1 · Alcance** | Qué cubre `citas-api`, quién utiliza la reserva, la cancelación y el historial, y cómo encajan RC-1 a RC-5. Referencia E3 para el flujo funcional y E4–E5 para el diagnóstico. |
| **§3 · Roles** | Una RACI breve por decisión. El autor prepara el cambio y aporta evidencias, el revisor comprueba el PR y el profesor actúa como Tech Lead en las decisiones que requieran su intervención. |
| **§5 · Definition of Done** | Issue enlazado, Conventional Commits, revisión resuelta, caracterización y gates aplicables en verde, evidencias enlazadas y uso de IA declarado conforme a §4.5. |
| **§6 · Pruebas** | Unitarias de reglas y casos de uso con dobles, caracterización con PostgreSQL y Mailpit para preservar el comportamiento y una comprobación de extremo a extremo para el flujo crítico de E3. Vincula la independencia de la suite unitaria con tu requisito de capacidad para ser probado. |
| **§8 · Seguridad** | Controles previstos de secretos, SAST y SCA. Define quién registra, corrige y verifica cada hallazgo y desde qué momento se cuenta el plazo. La guía cita **48 horas para críticas y 7 días para altas**. |
| **§12 · Métricas** | Conserva las **431 líneas, 36 minutos y 0,3 %** de E4, junto con las mediciones de complejidad e historial de E5. Deja preparada la columna de **v1.0.0** para la Parte J. |
| **§13 · Riesgos** | Tres candidatos trazables son la concentración de cambios en un autor, la exposición del historial identificada en C.5 y la dificultad de probar reglas acopladas al reloj y a servicios externos. Para cada uno, estima probabilidad e impacto y asigna una mitigación. |
| **§14 · Revisión** | Propondría revisar el plan al cierre de cada laboratorio y cuando cambie un gate o un requisito. Identifica quién revisa y aprueba el cambio y conserva la decisión en el PR y la tabla de versiones. |

### Cómo definiría G0–G3 en §7

Para cada gate, deja visibles **criterio, umbral, acción, responsable y evidencia**. Estos son los valores que contrastaría con las plantillas y la Parte I. [Plantillas del ZIP](<C:/Users/victo/Desktop/Calidad/Lab 2/reservasalud-lab2.zip>)

| Gate | Criterio y umbral | Acción, responsable y evidencia |
|---|---|---|
| **G0 · Antes del commit** | Todos los hooks aplicables pasan. Incluye Ruff, validación de configuración, Gitleaks e import-linter. | `pre-commit` bloquea el commit si falla un hook. El autor corrige. Evidencias **E12a–E12b**. |
| **G1 · CI** | Pasan los tres checks de G1: build, estilo, arquitectura y pruebas, SAST con Semgrep y SCA con Trivy. En la plantilla, Trivy bloquea vulnerabilidades **altas o críticas con corrección disponible** en `requirements.txt`. | GitHub Actions marca el fallo y el ruleset definitivo impide fusionar. El autor corrige. Evidencias **E13a–E13b y E14a**. |
| **G2 · SonarQube Cloud** | **Sonar way** aprobado con la cobertura de G1. En código nuevo, comprueba los criterios de issues o ratings del proyecto, hotspots revisados, cobertura **≥ 80 %** y duplicación **≤ 3 %** cuando se evalúen esas métricas. | El check requerido bloquea la fusión si falla. El autor corrige y verifica el veredicto en el PR. Evidencia **E13b**. |
| **G3 · Revisión y fusión** | **Una aprobación válida de un code owner distinto del autor**, aprobación del último cambio revisable, conversaciones resueltas, rama actualizada y los **cuatro checks** de G1 y G2 en verde. | El ruleset bloquea la fusión. El revisor aprueba y el autor resuelve los bloqueos. Evidencias **E14b–E14c**. |

En I.2 comprueba el ajuste de Sonar para cambios pequeños. Si está activo, cobertura y duplicación se omiten cuando hay menos de 20 líneas nuevas. En §8, conserva el seguimiento de vulnerabilidades aunque todavía carezcan de corrección disponible. [Sonar way](https://docs.sonarsource.com/sonarqube-cloud/standards/managing-quality-gates/introduction-to-quality-gates) · [Filtrado de Trivy](https://trivy.dev/docs/dev/guide/configuration/filtering/)

### Supuestos que comprobaría para §2

- **RGPD.** Qué datos identifican al paciente o revelan información de salud, quién decide la finalidad del tratamiento y quién actúa por encargo. En un despliegue real, verifica la base jurídica y la condición aplicable a datos de salud. Para el lab, concreta el uso de datos sintéticos en pruebas, registros, evidencias y prompts. [RGPD, arts. 5, 6, 9 y 28](https://eur-lex.europa.eu/legal-content/ES/TXT/?uri=CELEX%3A32016R0679)
- **CRA.** Comprueba si se comercializaría en la UE un **producto con elementos digitales** y si el servicio remoto resulta necesario para que ese producto cumpla alguna función. Usa la forma de oferta y distribución para justificar el encaje del SaaS y enlaza tu Práctica 2. [CRA, arts. 2 y 3](https://eur-lex.europa.eu/legal-content/es/ALL/?uri=CELEX%3A32024R2847)
- **NIS2 y ENS.** Para NIS2, verifica la actividad, el tamaño y las posibles excepciones de cada entidad. Comprueba también si las clínicas sujetas trasladarían requisitos de cadena de suministro al proveedor. Para ENS, comprueba si existe un contrato para prestar el servicio a una entidad pública en el ejercicio de sus competencias. El caso de partida describe clínicas privadas. [NIS2, arts. 2 y 21 y anexo I](https://eur-lex.europa.eu/legal-content/ES/ALL/?uri=CELEX%3A32022L2555) · [ENS, art. 2](https://www.boe.es/eli/es/rd/2022/05/03/311/con)
- **AI Act.** Identifica la finalidad prevista de la sugerencia de huecos, quién la ofrece y quién la usa. Comprueba si solo propone horarios o si influye en el acceso a la asistencia o en un triaje. Trata el **riesgo mínimo** que recoge la guía como hipótesis que se revisará en el Lab 3. [Reglamento de IA, art. 6 y anexo III](https://eur-lex.europa.eu/eli/reg/2024/1689/oj?locale=es)

## Entrada 19

**Prompt:**

> D.2 está completado. El plan de ACS v0.1 recoge RC-1 a RC-5, la línea base de E4 y E5 y los gates G0–G6. Para D.3, ¿cómo justificarías la arquitectura de puertos y adaptadores en ADR-0001? Compárala con capas clásicas y con mantener el servicio actual cubierto por pruebas de extremo a extremo. Indica qué coste aceptarías y qué indicador medible usarías para revisar la decisión.

**Respuesta de la IA:**

Justificaría **puertos y adaptadores** por un resultado concreto: poder probar las reglas de reserva y cancelación con un reloj controlado y con PostgreSQL y Mailpit detenidos. Usaría la plantilla `docs/adr/0000-plantilla.md` para redactar `docs/adr/0001-arquitectura-hexagonal.md` y apoyaría la decisión en tus mediciones. [Guía, D.3, pp. 34–35](<C:/Users/victo/Desktop/Calidad/Lab 2/CS-T2-03_LAB_Lab2_Diagnostico_Plan_ACS_Arquitectura_ESTUDIANTE.pdf>)



**Contexto.** E4 sitúa el tamaño y la deuda de partida en 431 líneas, 36 minutos y 0,3 %. De E5 tomaría tus cifras de complejidad, frecuencia de cambios y concentración por autor para explicar dónde cuesta cambiar el código. Conéctalas con lo observado en el ZIP: `ServicioCitas` crea el motor SQL, abre la conexión SMTP y consulta `datetime.now()` dentro de las reglas. El límite de 24 horas para cancelar muestra por qué interesa controlar el reloj. [ZIP inicial](<C:/Users/victo/Desktop/Calidad/Lab 2/reservasalud-lab2.zip>)

| Alternativa                                          | Qué aporta y qué coste tiene                                                                                                                                                                                                           |
| ---------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Capas clásicas sin inversión de dependencias**     | Ordenan HTTP, negocio y persistencia con una estructura conocida. Si la capa de negocio sigue llamando a implementaciones concretas, probar una regla en aislamiento exige sustituir esas dependencias en la prueba.                   |
| **Servicio actual con pruebas de extremo a extremo** | Requiere poco cambio inicial y comprueba el recorrido que ya viste en E3. Cada escenario pasa por el entorno completo, y los límites temporales siguen ligados al reloj real.                                                          |
| **Puertos y adaptadores**                            | Los casos de uso reciben un repositorio, un notificador y un reloj mediante puertos. La raíz de composición conecta los adaptadores reales, y las pruebas pueden usar un repositorio en memoria, un notificador espía y un reloj fijo. |

**Coste que aceptaría.** Introducir esos tres contratos, sus adaptadores y la raíz de composición añade archivos y trabajo de migración. Haría el cambio por pasos y mantendría las pruebas de caracterización para comprobar que la reserva y sus efectos observables se preservan. **E9** respalda esa parte de la decisión.



**Indicador para revisarla.** Al terminar G.8, exigiría que **el 100 % de las unitarias de reserva y cancelación pasen con PostgreSQL y Mailpit detenidos**, incluidos los casos de límite de 24 horas con reloj fijo. **E10b** debe mostrar tanto el estado de los servicios como las pruebas ejecutadas. Si algún caso de negocio sigue necesitando un adaptador real o depende de la hora de ejecución, revisaría dónde se construye e inyecta esa dependencia antes de dar por cumplido el objetivo de la ADR.

## Entrada 20

**Prompt:**

> D.3 está completado. El plan de ACS v0.1 y ADR-0001 están en docs/plan-acs-v0.1. ¿Cómo prepararías el PR de D.4, qué archivos incluirías y cómo comprobarías que la revisión quedó registrada? Ten en cuenta que el registro literal contiene detalles de un hallazgo todavía en un borrador privado. ¿Qué trabajo de la Parte E se puede adelantar mientras esperamos al revisor?

**Respuesta de la IA:**

Abriría el PR de **`docs/plan-acs-v0.1` hacia `main`** con el plan y la ADR. El registro literal del hallazgo debe quedarse fuera de los commits que se suban al repositorio público. [Guía, D.4, p. 35](<C:/Users/victo/Desktop/Calidad/Lab 2/CS-T2-03_LAB_Lab2_Diagnostico_Plan_ACS_Arquitectura_ESTUDIANTE.pdf>)

### Qué incluiría en el PR

Prepara por ruta **`docs/quality/PLAN-ACS.md`** y **`docs/adr/0001-arquitectura-hexagonal.md`**. Si E4 y E5 ya están accesibles desde el repositorio, enlázalas. Si faltan, añade únicamente los archivos de evidencia revisados y sus filas del índice.
```sql
git add -- docs/quality/PLAN-ACS.md docs/adr/0001-arquitectura-hexagonal.md
git diff --cached --name-status
git diff --cached
```

**Conserva el registro íntegro en privado** y consulta al profesor por qué canal entregarlo para cumplir el requisito del prompt literal de §4.5. Antes del push, revisa también los commits salientes con `git log -p origin/main..HEAD`. Si alguno contiene el literal, prepara una rama limpia desde `origin/main` con los documentos revisados. Borrar el detalle en un commit posterior dejaría la versión inicial en el historial.



Crea el issue **«Plan de ACS v0.1 de citas-api»**, usa el mensaje `docs(calidad): plan de ACS v0.1 y ADR-0001` y rellena la plantilla del PR con `Closes #N`. En **Reviewers**, solicita la revisión a `pedromedinaps4-del`. Mantén el issue y la descripción centrados en el plan y la ADR. [Cómo solicitar una revisión en GitHub](https://docs.github.com/en/pull-requests/how-tos/create-pull-requests/requesting-a-pull-request-review)

### Cómo comprobaría la revisión

En **Conversation** o **Files changed**, comprueba que aparece **al menos un comentario publicado por tu revisor** con una etiqueta como `suggestion:`, `issue:` o `question:`, seguido de **tu respuesta**. Resuelve los hilos tras atenderlos. Antes de fusionar, ejecuta `bash scripts/verificar_lab2.sh` y confirma los dos `OK` de D.4: **Plan de ACS en versión 0.1** y **Requisitos de calidad medibles (RC-n)**. [Cómo consultar una revisión en GitHub](https://docs.github.com/en/pull-requests/how-tos/review-pull-requests/viewing-a-pull-request-review)

### Qué adelantaría de la Parte E

En **`test/caracterizacion`**, partiendo de `main`, puedes avanzar **E.1–E.4** mientras esperas. Empieza por `make servicios` y `pytest -m caracterizacion -v` con `.venv` activa. La fixture vacía la tabla de citas y el buzón antes de cada prueba, así que úsala con los servicios locales de pruebas.



Una vez que pase el ejemplo, trabaja en la caracterización de la reserva, los límites del horario y los casos ordinarios de cancelación e historial con datos ficticios. El límite exacto de 24 horas queda para cuando puedas controlar el reloj en la Parte G. Con la caracterización en verde, E.5 seguirá en su propia rama con la corrección por consulta parametrizada. [Guía, E.1–E.5, pp. 36–40](<C:/Users/victo/Desktop/Calidad/Lab 2/CS-T2-03_LAB_Lab2_Diagnostico_Plan_ACS_Arquitectura_ESTUDIANTE.pdf>)

## Entrada 21

**Prompt:**

> D.4 está en revisión y la prueba de ejemplo de E.1 ya pasa. Estoy en `test/caracterizacion` con PostgreSQL y Mailpit aislados. Ayúdame a diseñar las pruebas de caracterización de E.2 a E.4 a partir de la guía y del código inicial. Para cada caso, indica qué datos ficticios preparar, qué petición hacer y qué resultado observable comprobar, incluidos los SMS cuando corresponda. En E.2, explica cómo documentar lo que ocurre con las reservas de cardiología a las 10:00 y a las 10:15. En E.3, propón la tabla de equivalencias y límites. En E.4, dime qué casos son deterministas con las utilidades actuales y cómo dejar constancia del límite de 24 horas para la Parte G. Mantén el alcance en E.2–E.4 y conserva el comportamiento actual de la API.

**Respuesta de la IA:**

Usaría `solicitud()` como base y `dia_laborable()` para generar un día futuro **D**. Envía `inicio` en ISO con `.isoformat()`. Los pacientes ficticios pueden ser **A** (`600111222`), **B** (`600111333`) y **C** (`600111444`). Cada caso empieza con citas y buzón vacíos gracias a `cliente`. Si un caso necesita varias reservas, créalas dentro de ese mismo caso. Los resultados de abajo son los que predice el ZIP inicial y que debes contrastar al ejecutar. [Guía, E.2–E.4, pp. 37–39](<C:/Users/victo/Desktop/Calidad/Lab 2/CS-T2-03_LAB_Lab2_Diagnostico_Plan_ACS_Arquitectura_ESTUDIANTE.pdf>) · [Código inicial](<C:/Users/victo/Desktop/Calidad/Lab 2/reservasalud-lab2.zip>)

### E.2 · Reserva — `tests/caracterizacion/test_reservar.py`

En cada `POST /citas` aceptado, comprueba el `201`, los datos relevantes de la cita y **un SMS nuevo** con asunto `Cita confirmada`, enviado al teléfono normalizado y con `Ref. <id>` igual al ID de la respuesta.

| Caso | Datos y petición | Resultado observable |
|---|---|---|
| Duración de cardiología | A, `cardiologia`, D a las 09:00. Un `POST`. | `201`, **Dra. Lucía Ferrer**, fin a las **09:45** y una confirmación para A. |
| Primer profesional libre | A y B, ambos en `dermatologia`, D a las 10:00. Dos `POST`. | Ambos `201`, con IDs distintos. Primero **Dr. Pablo Santos**, luego **Dra. Elena Vidal**. Una confirmación por reserva, al destinatario correspondiente. |
| Sin disponibilidad | A, B y C, todos en `dermatologia`, D a las 10:00. Tres `POST`. | Los dos primeros devuelven `201`. El tercero devuelve `409` con `No hay profesionales libres`. Quedan dos SMS en total, ninguno para C. |
| Teléfono con espacios | A con `+34 600 111 222`, `dermatologia`, D a las 10:00. Un `POST`. | `201` y un SMS a `34600111222@sms.reservasalud.test`. |
| Texto exacto del SMS | A, `dermatologia`, D a las 10:00. Un `POST`. | `201` y un único mensaje. Comprueba el destinatario, el asunto y el cuerpo completo: `ReservaSalud: cita de dermatologia el <DD/MM/AAAA> a las 10:00 con Dr. Pablo Santos. Ref. <id>`. Obtén la fecha de D y el ID de la respuesta. |
| Cardiología con inicios distintos | A a las 10:00 y B a las 10:15 del mismo D. Dos `POST` de `cardiologia`. | Ambos `201`, ambos con **Dra. Lucía Ferrer**. Los intervalos son **10:00–10:45** y **10:15–11:00**. Hay dos confirmaciones con IDs y destinatarios distintos. |

Para el último caso, deja constancia de **quién recibe cada cita y de los 30 minutos de solapamiento**. La consulta de disponibilidad busca una cita activa con el **mismo instante de inicio**, por eso ambas reservas pueden asignarse a la misma profesional. Fija ese resultado en la prueba, explica el motivo en un comentario y abre el issue que pide la guía con lo que hayas observado al ejecutarla.

Parametriza los seis datos inválidos. En cada fila cambia **solo el campo indicado**, haz un `POST /citas` y comprueba `422`, el `detail` exacto y el buzón vacío.

| Cambio en `solicitud()` | `detail` esperado |
|---|---|
| `especialidad="traumatologia"` | `Especialidad desconocida` |
| `paciente=""` | `Faltan datos del paciente` |
| `telefono="12345"` | `Teléfono no válido` |
| `telefono="600-111-222"` | `Teléfono no válido` |
| `inicio="fecha-invalida"` | `Fecha no válida` |
| `inicio=dia_laborable(dias_vista=-7).isoformat()` | `No se puede reservar en el pasado` |

### E.3 · Horario — `tests/caracterizacion/test_horario.py`

Usa a A en `dermatologia` como caso base. Haz un `POST /citas` por fila, con **un SMS si devuelve `201` y ninguno si devuelve `422`**. Para el sábado futuro, parte de `dia_laborable(dias_vista=14)` a las 10:00 y suma `5 - d.weekday()` días.

| Clase de equivalencia | Representante | Resultado esperado |
|---|---|---|
| Antes de abrir, alineado al cuarto de hora | Laborable, 07:45 | `422` · `Fuera del horario de consulta` |
| Dentro del horario, alineado | Laborable, 10:00 | `201` · fin 10:30 |
| Después del último inicio permitido, alineado | Laborable, 19:45 | `422` · `Fuera del horario de consulta` |
| Dentro del horario, fuera de la cuadrícula | Laborable, 10:07 | `422` · `Las citas empiezan cada 15 minutos` |
| Fin de semana | Sábado futuro, 10:00 | `422` · `La consulta no abre en fin de semana` |

| Límite | Justo debajo | En el límite | Justo encima |
|---|---|---|---|
| Apertura | 07:45 → `422` | 08:00 → `201` | 08:15 → `201` |
| Último inicio | 19:15 → `201` | 19:30 → `201` | 19:45 → `422` |

Usa IDs legibles como `07:45` y `19:30` y reutiliza las filas que ya cubren una clase y un límite. Deja el fin de semana como caso separado. Añade el caso específico de **cardiología a las 19:30**: devuelve `201`, termina a las **20:15** y genera una confirmación. El límite se aplica a la hora de **inicio**.

### E.4 · Cancelación e historial — `tests/caracterizacion/test_cancelar_historial.py`

Estos casos son deterministas con las utilidades actuales porque puedes preparar las citas con `dia_laborable()`, que las sitúa al menos siete días en el futuro. Usa los IDs devueltos por los `POST` de preparación.

| Caso | Qué preparar y pedir | Qué comprobar |
|---|---|---|
| Cancelar con antelación | Reserva a A en dermatología para D a las 10:00. Haz `DELETE /citas/{id}`. | `204` con cuerpo vacío. Al consultar el historial de A, la cita figura como `cancelada`. Hay dos SMS en total: confirmación y `Cita cancelada`, con destinatario de A y la misma referencia. |
| Cancelar dos veces | Reserva a A y ejecuta dos `DELETE` sobre el mismo ID. | Primero `204`, luego `409` con `La cita ya estaba cancelada`. Sigue habiendo una sola notificación de cancelación. |
| Cancelar una cita inexistente | Con la tabla vacía, haz `DELETE /citas/999999`. | `404` con `La cita no existe` y buzón vacío. |
| La cancelación libera el hueco | Reserva a A en dermatología para D a las 10:00, cancélala y reserva a B en la misma especialidad y hora. | `201`, `204`, `201`. La segunda reserva recibe **el mismo profesional** que la primera y un ID distinto. Dos confirmaciones y una cancelación, cada una con su destinatario e ID. |
| Historial ordenado y con estados | Reserva para A primero a las 11:00 y luego a las 10:00. Cancela la de las 10:00. Haz `GET /pacientes/600111222/citas`. | `200`, con los IDs en orden **10:00, 11:00**, y estados **`cancelada`, `activa`**. El `GET` deja el buzón con los tres mensajes de preparación. |
| Paciente sin citas | Reserva para A y haz `GET /pacientes/600111333/citas` para B. | `200` con `[]`. El buzón conserva únicamente la confirmación de A. |
| Catálogo de especialidades | Con la fixture limpia, haz `GET /especialidades`. | `200` con `cardiologia` → 45, `dermatologia` → 30 y `medicina_general` → 30, en minutos. Buzón vacío. |

**Dejaría pendiente el límite de 24 horas con una nota en la bitácora.** La preparación ordinaria garantiza más de 24 horas y el servicio consulta el reloj real al cancelar, de modo que un caso justo en el límite podría cambiar de resultado mientras se ejecuta. Anota para G los tres casos con reloj fijo: **24 h 01 min → acepta**, **24 h exactas → acepta** y **23 h 59 min → rechaza**. Es la expectativa que se desprende de la comparación estricta `< 24 h` del código inicial.

## Entrada 22

**Prompt:**

> Los 30 casos de caracterización ya pasan y están en `main`. Para E.5, revisa `ServicioCitas.historial` y propón el cambio mínimo para que el teléfono se trate como un parámetro de la consulta. Diseña una prueba de regresión con dos pacientes ficticios y teléfonos ordinarios que compruebe que cada historial contiene únicamente sus propias citas. Indica cómo verificar la parametrización mediante revisión del diff y ejecutar la suite completa en el entorno aislado para generar E6. Distingue lo que demuestra cada comprobación. Mantén la corrección en un PR separado.

**Respuesta de la IA:**

Partiría de `main` actualizada y abriría **`fix/inyeccion-historial`** para el PR de E.5. En `ServicioCitas.historial`, limitaría el cambio a la primera llamada a `conn.execute()`. La consulta se vuelve fija y `tel`, ya normalizado, se pasa como parámetro enlazado. [Guía, E.5, pp. 39–40](<C:/Users/victo/Desktop/Calidad/Lab 2/CS-T2-03_LAB_Lab2_Diagnostico_Plan_ACS_Arquitectura_ESTUDIANTE.pdf>) · [Parámetros enlazados en SQLAlchemy](https://docs.sqlalchemy.org/en/20/tutorial/dbapi_transactions.html#sending-parameters)
```lua
filas = conn.execute(
    text(
        "SELECT id, profesional_id, especialidad, inicio, fin, estado FROM citas"
        " WHERE telefono = :telefono ORDER BY inicio"
    ),
    {"telefono": tel},
).all()
```

### Prueba de regresión

En `tests/caracterizacion/test_cancelar_historial.py`, añadiría un caso que prepare **las dos citas dentro de la misma prueba**:

1. Con `solicitud()` y `dia_laborable()`, reserva dermatología para **Paciente A** (`600111222`) a las 10:00 y **Paciente B** (`600111333`) a las 11:00 del mismo día. Comprueba los dos `201` y guarda ambos IDs.
2. Haz `GET /pacientes/600111222/citas` y `GET /pacientes/600111333/citas`. Comprueba `200` en ambos y compara las **listas completas de IDs** con `[id_a]` y `[id_b]`, respectivamente. Así detectas tanto una cita ajena como una cita propia ausente.

### Qué demuestra cada comprobación

- **Regresión funcional.** La prueba demuestra que cada teléfono ordinario recupera exactamente su cita. Puede pasar también antes de la corrección.
- **Revisión del diff.** Comprueba que el SQL contiene `:telefono` sin comillas, que el valor llega en `{"telefono": tel}` como segundo argumento de `execute()` y que la consulta ya no interpola `tel`. Esta revisión verifica que la estructura SQL y el valor se pasan por separado.
- **E6.** La suite completa comprueba que la corrección conserva los comportamientos ya caracterizados. Si añades un solo caso a los 30 actuales, espera **31 pruebas aprobadas**.

Después de hacer tu commit con la corrección y la prueba, genera E6 desde la raíz del repositorio con los mismos servicios aislados de E.1:
```bash
source .venv/bin/activate &&
make servicios &&
bash scripts/evidencia.sh E6 "Suite de caracterización completa en verde" \
  pytest -m caracterizacion -v
```

En el archivo E6 comprueba que figura la prueba nueva, que la cabecera apunta al commit de la corrección y que el pie dice `== CÓDIGO DE SALIDA: 0`. Añade el archivo y su fila en `INDICE.md` al mismo PR, junto con el cambio de `historial` y la prueba.

## Entrada 23

**Prompt:**

> Actúa como revisor senior de código Python. Revisa este archivo como si fuera un Pull Request. Para cada problema indica la línea, el principio o regla que incumple, la gravedad y una propuesta concreta de cambio. Incluye diseño, seguridad, pruebas y estilo.
>
> Usa la revisión `0f37434` indicada abajo, que ya incorpora la corrección del historial. Dame al menos ocho observaciones verificables para que pueda auditarlas en F.3. Identifica cuáles son afirmaciones sobre el comportamiento y cuáles son recomendaciones de diseño. Para seguridad, céntrate en la revisión estática del código. Si no puedes abrir el enlace, pídeme el archivo para revisar las líneas de esa versión. [Archivo que debes revisar](https://github.com/hutsebautvictor-star/reservasalud/blob/0f37434acd51eb33f1fc639c3704456bb2a68f6b/src/citas_api/servicio_citas.py)

**Respuesta de la IA:**

Revisé el archivo en **`0f37434acd51eb33f1fc639c3704456bb2a68f6b`**. El diff de `servicio_citas.py` parametriza correctamente el historial: SQL fijo con `:telefono` y el valor en `{"telefono": tel}`. Las observaciones cubren el archivo completo en esa revisión. La revisión fue estática. [Diff del commit](https://github.com/hutsebautvictor-star/reservasalud/commit/0f37434acd51eb33f1fc639c3704456bb2a68f6b) · [Consulta corregida, líneas 179–185](https://github.com/hutsebautvictor-star/reservasalud/blob/0f37434acd51eb33f1fc639c3704456bb2a68f6b/src/citas_api/servicio_citas.py#L179-L185)

1. **Alta · Comportamiento inferido · Autorización a nivel de objeto.** La ruta de historial entrega al servicio el teléfono de la petición y la de cancelación entrega el ID. En el código revisado, ninguna vincula esa operación con la identidad del solicitante. Si la aplicación se expone directamente, la consulta o cancelación de citas carece de ese control de propiedad. **Cambio:** autenticar al solicitante y restringir la lectura y la cancelación a citas de su paciente, con una política explícita para el personal autorizado. [Rutas, líneas 34–42](https://github.com/hutsebautvictor-star/reservasalud/blob/0f37434acd51eb33f1fc639c3704456bb2a68f6b/src/citas_api/main.py#L34-L42) · [Consulta, líneas 176–185](https://github.com/hutsebautvictor-star/reservasalud/blob/0f37434acd51eb33f1fc639c3704456bb2a68f6b/src/citas_api/servicio_citas.py#L176-L185)

2. **Alta · Comportamiento inferido · Integridad bajo concurrencia.** La reserva comprueba disponibilidad y después inserta. Con el aislamiento predeterminado de PostgreSQL, dos transacciones pueden ver libre el mismo profesional para el mismo inicio. El esquema permite guardar ambas citas activas. **Cambio:** imponer en la base de datos la unicidad de `(profesional_id, inicio)` para citas activas y manejar el conflicto intentando otro profesional o devolviendo `409` si se agotan. [Reserva, líneas 93–119](https://github.com/hutsebautvictor-star/reservasalud/blob/0f37434acd51eb33f1fc639c3704456bb2a68f6b/src/citas_api/servicio_citas.py#L93-L119) · [Esquema, líneas 49–57](https://github.com/hutsebautvictor-star/reservasalud/blob/0f37434acd51eb33f1fc639c3704456bb2a68f6b/src/citas_api/servicio_citas.py#L49-L57) · [Aislamiento de PostgreSQL](https://www.postgresql.org/docs/17/transaction-iso.html#XACT-READ-COMMITTED)

3. **Media · Comportamiento caracterizado · Invariante de agenda.** La ocupación se decide por igualdad de `inicio`. La prueba existente fija que las citas de cardiología de las 10:00 y 10:15 se asignan a la misma profesional y se solapan 30 minutos. **Cambio:** tramitarlo como cambio funcional independiente y comprobar el cruce de intervalos completos. Incluye ahí un caso de citas contiguas para preservar que una pueda empezar justo cuando termina la otra. [Criterio de ocupación, líneas 99–106](https://github.com/hutsebautvictor-star/reservasalud/blob/0f37434acd51eb33f1fc639c3704456bb2a68f6b/src/citas_api/servicio_citas.py#L99-L106) · [Prueba del solapamiento](https://github.com/hutsebautvictor-star/reservasalud/blob/0f37434acd51eb33f1fc639c3704456bb2a68f6b/tests/caracterizacion/test_reservar.py#L112-L136)

4. **Media · Comportamiento inferido · Consistencia ante fallos parciales.** La escritura en PostgreSQL termina antes del envío SMTP. Si falla el envío, la cita puede quedar reservada o cancelada aunque el cliente reciba un error. **Cambio:** guardar el aviso pendiente en la misma transacción que el cambio de la cita y entregarlo mediante un proceso con reintentos e idempotencia. [Reserva y aviso, líneas 112–133](https://github.com/hutsebautvictor-star/reservasalud/blob/0f37434acd51eb33f1fc639c3704456bb2a68f6b/src/citas_api/servicio_citas.py#L112-L133) · [Cancelación y aviso, líneas 159–174](https://github.com/hutsebautvictor-star/reservasalud/blob/0f37434acd51eb33f1fc639c3704456bb2a68f6b/src/citas_api/servicio_citas.py#L159-L174)

5. **Media · Comportamiento inferido · Validación de fechas.** `fromisoformat()` acepta fechas con desplazamiento UTC. Si recibe una, la comparación posterior con `datetime.now()` mezcla una fecha con zona y otra sin zona, lo que levanta `TypeError` fuera del `except`. **Cambio:** si el contrato actual es hora local sin zona, rechazar explícitamente las fechas con desplazamiento con `422` antes de compararlas. [Parseo y comparación, líneas 76–81](https://github.com/hutsebautvictor-star/reservasalud/blob/0f37434acd51eb33f1fc639c3704456bb2a68f6b/src/citas_api/servicio_citas.py#L76-L81) · [Comparaciones de `datetime` en Python](https://docs.python.org/3.12/library/datetime.html#datetime.datetime)

6. **Media · Comportamiento inferido · Transición atómica de estado.** `cancelar` comprueba que la cita está activa, pero el `UPDATE` posterior filtra solo por ID. Dos cancelaciones concurrentes podrían superar la comprobación y emitir dos avisos. **Cambio:** condicionar el `UPDATE` a `estado = 'activa'`, comprobar con `RETURNING` si hubo transición y emitir el aviso solo cuando se actualizó la fila. [Lectura y actualización, líneas 143–174](https://github.com/hutsebautvictor-star/reservasalud/blob/0f37434acd51eb33f1fc639c3704456bb2a68f6b/src/citas_api/servicio_citas.py#L143-L174)

7. **Media · Recomendación de diseño · Inversión de dependencias y testabilidad.** Construir `ServicioCitas` crea el motor y ejecuta la preparación del esquema. Las reglas temporales consultan directamente el reloj del sistema. **Cambio:** trasladar el arranque a la raíz de composición, inyectar repositorio, notificador y reloj, y capturar un único `ahora` por operación. Eso permite probar el límite de cancelación con un reloj fijo. [Constructor, líneas 29–41](https://github.com/hutsebautvictor-star/reservasalud/blob/0f37434acd51eb33f1fc639c3704456bb2a68f6b/src/citas_api/servicio_citas.py#L29-L41) · [Lecturas del reloj, líneas 153–158](https://github.com/hutsebautvictor-star/reservasalud/blob/0f37434acd51eb33f1fc639c3704456bb2a68f6b/src/citas_api/servicio_citas.py#L153-L158)

8. **Media · Recomendación de pruebas · Cobertura del contrato de parametrización.** La prueba nueva verifica que dos teléfonos ordinarios devuelven sus respectivas citas. Una regresión que volviera a interpolar el número podría seguir pasando ese caso. **Cambio:** añadir una prueba con un doble que capture `execute()` y compruebe que, para dos teléfonos ordinarios, se emite la misma sentencia con `:telefono` y solo cambia el valor del diccionario de parámetros. [Consulta, líneas 179–185](https://github.com/hutsebautvictor-star/reservasalud/blob/0f37434acd51eb33f1fc639c3704456bb2a68f6b/src/citas_api/servicio_citas.py#L179-L185) · [Prueba existente, líneas 105–122](https://github.com/hutsebautvictor-star/reservasalud/blob/0f37434acd51eb33f1fc639c3704456bb2a68f6b/tests/caracterizacion/test_cancelar_historial.py#L105-L122)

9. **Baja · Comportamiento verificable · Consultas N+1.** El historial hace una consulta de citas y otra por cada fila para recuperar el nombre del profesional. **Cambio:** recuperar el nombre en la misma consulta mediante un `JOIN`, conservando el filtro parametrizado y el orden por inicio. [Historial, líneas 179–191](https://github.com/hutsebautvictor-star/reservasalud/blob/0f37434acd51eb33f1fc639c3704456bb2a68f6b/src/citas_api/servicio_citas.py#L179-L191)

10. **Baja · Recomendación de diseño · Fuente única para las duraciones.** `DURACIONES` define los minutos por especialidad y `reservar` vuelve a codificar los valores `45` y `30`. **Cambio:** tras validar la especialidad, calcular `fin` con `timedelta(minutes=DURACIONES[esp])` para que el catálogo y la reserva usen el mismo dato. [Catálogo, línea 15](https://github.com/hutsebautvictor-star/reservasalud/blob/0f37434acd51eb33f1fc639c3704456bb2a68f6b/src/citas_api/servicio_citas.py#L15) · [Cálculo, líneas 88–91](https://github.com/hutsebautvictor-star/reservasalud/blob/0f37434acd51eb33f1fc639c3704456bb2a68f6b/src/citas_api/servicio_citas.py#L88-L91)

11. **Baja · Recomendación de estilo · Ruff B904.** El `except ValueError` lanza una `HTTPException` sin indicar el encadenamiento de la excepción. **Cambio:** capturar `ValueError as exc` y usar `raise HTTPException(...) from exc` para hacer explícita la causa y conservar el contrato HTTP `422`. [Manejador, líneas 76–79](https://github.com/hutsebautvictor-star/reservasalud/blob/0f37434acd51eb33f1fc639c3704456bb2a68f6b/src/citas_api/servicio_citas.py#L76-L79) · [Regla B904](https://docs.astral.sh/ruff/rules/raise-without-from-inside-except/)

Para tu auditoría de F.3, el **solapamiento** tiene una prueba explícita y **N+1** se comprueba contando las llamadas en el código. Los problemas de **concurrencia** son inferencias condicionadas por el aislamiento y el orden de las transacciones. Mantendría esas diferencias visibles al valorar cada observación.

## Entrada 24

**Prompt:**

> Las 31 pruebas de caracterización pasan y la revisión estructural está auditada. Lee G.1 y G.2 de la guía y propón cómo empezar la refactorización a puertos y adaptadores desde `main`. Dime qué archivos de dominio crear primero, qué reglas y errores deben conservarse, qué contratos hacen falta para persistencia, notificación y reloj, y cómo verificar el primer commit. Ten en cuenta el orden de validación, el límite de 24 horas y los comportamientos ya fijados por las pruebas. Limita la propuesta al dominio y sus puertos.

**Respuesta de la IA:**

Desde `main` sincronizada, crea **`refactor/puertos-adaptadores`**. Haría el primer commit con los tres archivos nuevos de G.2, en orden de dependencia: `errores.py`, `modelos.py` y `puertos.py`, todos en `src/citas_api/dominio/`. La API seguirá usando `ServicioCitas` durante este paso, así que puedes comprobar el dominio nuevo antes de conectarlo. [Guía, G.1–G.2, pp. 43–47](<C:/Users/victo/Desktop/Calidad/Lab 2/CS-T2-03_LAB_Lab2_Diagnostico_Plan_ACS_Arquitectura_ESTUDIANTE.pdf>)

### Qué extraería primero

- **`errores.py`.** Define `ErrorDeDominio` y sus cuatro tipos. `DatosNoValidos` conserva los motivos de `422`, `SinDisponibilidad` conserva «No hay profesionales libres» (`409`), `CitaNoEncontrada` conserva «La cita no existe» (`404`) y `OperacionNoPermitida` conserva los rechazos de cancelación (`409`). La traducción a HTTP llegará al conectar la API.
- **`modelos.py`.** Define `Profesional` y `Cita` como dataclasses inmutables. Una `Cita` nueva puede tener `id=None`, empieza `activa` y `cancelada()` devuelve una copia con el estado `cancelada`. Extrae `normalizar_telefono`, `validar_solicitud` y `comprobar_cancelable` como funciones puras. Las reglas temporales reciben `ahora` como argumento.
- **`puertos.py`.** Declara los contratos con `typing.Protocol`. Conserva el `agenda.py` del ZIP: `solapa()` compara profesional e instante de inicio. Eso preserva el caso ya caracterizado en el que las dos reservas de cardiología de las 10:00 y las 10:15 se asignan a la misma profesional. [Código inicial](<C:/Users/victo/Desktop/Calidad/Lab 2/reservasalud-lab2.zip>)

### Reglas que conservaría

En **reserva**, conserva el primer error que recibe el cliente cuando coinciden varios problemas. El orden es **especialidad → datos obligatorios → teléfono → parseo de fecha → fecha pasada → fin de semana → múltiplo de 15 minutos y segundos a cero → horario**. Mantén los mensajes actuales y quita los espacios del teléfono como hace el heredado. Calcula el fin desde `DURACIONES`: 45 minutos en cardiología y 30 en las otras especialidades. **08:00 y 19:30 son inicios válidos**. Una cita de cardiología a las 19:30 termina a las 20:15. [Validación heredada, líneas 67–91](https://github.com/hutsebautvictor-star/reservasalud/blob/0f37434acd51eb33f1fc639c3704456bb2a68f6b/src/citas_api/servicio_citas.py#L67-L91)



En **cancelación**, una cita inexistente se identifica al buscarla. Para una cita existente, `comprobar_cancelable` comprueba en orden **estado → cita pasada → antelación**. Usa la comparación estricta `< timedelta(hours=24)` con el `ahora` recibido. Para una cita activa con reloj fijo, **24 h 01 min y 24 h exactas se permiten**, y **23 h 59 min se rechaza**. [Cancelación heredada, líneas 143–161](https://github.com/hutsebautvictor-star/reservasalud/blob/0f37434acd51eb33f1fc639c3704456bb2a68f6b/src/citas_api/servicio_citas.py#L143-L161)

### Contratos de los puertos

| Puerto             | Operaciones y garantías que documentaría                                                                                                                                                                                                                                                                                                                                               |
| ------------------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `RepositorioCitas` | `profesionales_de(especialidad)` devuelve profesionales por ID ascendente. `citas_activas_de(profesional_id)` devuelve solo citas activas. `guardar(cita)` devuelve la cita con ID asignado. `obtener(cita_id)` devuelve `Cita` o `None`. `actualizar(cita)` devuelve `None`. `historial(telefono)` devuelve las citas de ese teléfono ordenadas por inicio, incluidas las canceladas. |
| `Notificador`      | `enviar(telefono, asunto, texto) -> None`. El puerto recibe el teléfono y el contenido del aviso para poder conservar las confirmaciones y cancelaciones ya caracterizadas.                                                                                                                                                                                                            |
| `Reloj`            | `ahora() -> datetime`. Permite obtener una hora real en ejecución y una fija en pruebas.                                                                                                                                                                                                                                                                                               |

### Cómo verificaría el primer commit

Con `.venv` activa, ejecuta `python -c "import citas_api.dominio.puertos"`, la comprobación que pide G.2. Haría además dos comprobaciones directas de las funciones puras con un `ahora` fijo: una solicitud con **especialidad desconocida y paciente vacío** debe dar primero «Especialidad desconocida», y la cancelación debe respetar los **tres valores límite** anteriores.



Después ejecuta `make servicios` y `pytest -m caracterizacion -q` en el entorno aislado. Espera **31 pruebas aprobadas**. Esa suite comprueba que la API heredada sigue funcionando durante este paso. Las comprobaciones directas son las que ejercitan las reglas nuevas. Antes de hacer tu commit, revisa que el diff preparado contenga únicamente `errores.py`, `modelos.py` y `puertos.py`.

## Entrada 25

**Prompt:**

> G.2 ya está en el commit local `87d9424` de `refactor/puertos-adaptadores`. Lee G.3 y propón cómo implementar `ReservarCita`, `CancelarCita` y `ConsultarHistorial` usando los puertos del dominio. Para cada caso de uso, indica el orden de las operaciones y qué comprobar con dobles. Conserva la selección del primer profesional disponible, los mensajes de error, los textos de los SMS y la normalización del historial, que solo quita espacios del teléfono. Limita la propuesta a la capa de aplicación para que pueda revisarla en un commit separado.

**Respuesta de la IA:**

Sobre `87d9424`, añadiría solo `src/citas_api/aplicacion/__init__.py` y `src/citas_api/aplicacion/citas.py`. Los casos de uso reciben sus dependencias por constructor y reutilizan las reglas de G.2. [Guía, G.3, pp. 47–48](<C:/Users/victo/Desktop/Calidad/Lab 2/CS-T2-03_LAB_Lab2_Diagnostico_Plan_ACS_Arquitectura_ESTUDIANTE.pdf>)

### `ReservarCita(repo, notificador, reloj) → Cita`

1. Lee `reloj.ahora()` una vez y pásalo a `validar_solicitud`. Así conservas el orden de validación y los mensajes de `DatosNoValidos` antes de consultar disponibilidad.
2. Recorre `repo.profesionales_de(especialidad)` en el orden por ID que entrega el repositorio. Para cada profesional, compara la nueva `Franja` con sus citas activas mediante el `solapa()` existente.
3. En cuanto encuentres al primero libre, guarda una `Cita` con `id=None`. Usa la cita devuelta por `repo.guardar()` para obtener el **ID asignado**, envía una confirmación al teléfono normalizado y devuelve esa cita. Si se agotan los profesionales, lanza `SinDisponibilidad("No hay profesionales libres")`.

El asunto es `Cita confirmada` y el texto es `ReservaSalud: cita de {especialidad} el {fecha} a las {hora} con {profesional}. Ref. {id}`, con fecha `DD/MM/AAAA` y hora `HH:MM`.



**Con dobles**, comprueba que se elige al primero si está libre y al siguiente si el primero tiene una cita activa con el mismo inicio. Conserva el caso de cardiología a las 10:00 y 10:15 con la misma profesional. Si todos están ocupados o la solicitud es inválida, comprueba el error, que el repositorio no ganó ninguna cita y que el espía no recibió avisos. En el caso válido, compara el destinatario, asunto y cuerpo del único aviso, incluida la referencia asignada al guardar.

### `CancelarCita(repo, notificador, reloj) → None`

1. Busca la cita con `repo.obtener(cita_id)`. Si devuelve `None`, lanza `CitaNoEncontrada("La cita no existe")`.
2. Lee el reloj una vez y llama a `comprobar_cancelable(cita, ahora)`. Deja que se propague su `OperacionNoPermitida` con el mensaje original.
3. Persiste `cita.cancelada()` mediante `repo.actualizar()` y después envía el aviso al teléfono guardado en la cita.

El asunto es `Cita cancelada` y el texto es `ReservaSalud: se ha cancelado su cita de {especialidad} del {fecha} a las {hora}. Ref. {id}`. [Texto heredado de cancelación, líneas 163–171](https://github.com/hutsebautvictor-star/reservasalud/blob/0f37434acd51eb33f1fc639c3704456bb2a68f6b/src/citas_api/servicio_citas.py#L163-L171)



**Con dobles**, comprueba que una cancelación válida deja la cita en estado `cancelada` y emite un único aviso. Con reloj fijo, deben aceptarse **24 h 01 min** y **24 h exactas**. A **23 h 59 min** debe conservarse `Solo se puede cancelar con 24 horas de antelación`. Para una cita inexistente, pasada o ya cancelada, comprueba el error correspondiente, el estado del repositorio y el espía vacío.

### `ConsultarHistorial(repo) → list[Cita]`

Quita los espacios con `telefono.replace(" ", "")`, llama a `repo.historial()` con ese valor y devuelve la lista en el orden recibido, con citas activas y canceladas. Esa transformación conserva el `+` y admite cadenas cortas como parte del comportamiento actual de la consulta. [Normalización heredada, líneas 176–184](https://github.com/hutsebautvictor-star/reservasalud/blob/0f37434acd51eb33f1fc639c3704456bb2a68f6b/src/citas_api/servicio_citas.py#L176-L184)



**Con un repositorio doble**, comprueba que `+34 600 111 222` llega como `+34600111222` y devuelve las citas preparadas. Usa también `12 3` para verificar que llega como `123` y que se propaga `[]` si no hay coincidencias. Ese segundo caso detecta si por error aplicas la validación del teléfono de una reserva al historial.



Para cerrar el commit, comprueba que se pueden importar las tres clases desde `citas_api.aplicacion.citas` y que el diff toca únicamente los dos archivos de aplicación. Las 31 pruebas de caracterización seguirán pasando por la API heredada hasta el cambio de composición. Los dobles son los que ejercitan estos casos de uso directamente.

## Entrada 26

**Prompt:**

> Los tres casos de uso ya están en el commit local `e8cd0a3`. Lee G.4 y propón cómo completar el repositorio PostgreSQL, el notificador SMTP y el reloj del sistema. Indica cómo conservar el esquema y el orden de los datos existentes, enlazar los parámetros SQL y mantener los destinatarios y el contenido de los avisos. Dime qué comprobar directamente con PostgreSQL y Mailpit aislados antes de conectar los adaptadores a la API. Limita la propuesta al commit de adaptadores.

**Respuesta de la IA:**

Sobre `e8cd0a3`, haría un commit con cuatro archivos en `src/citas_api/adaptadores/` — `__init__.py`, `repositorio_sql.py`, `notificador_smtp.py` y `reloj_sistema.py`. Los probaría instanciándolos directamente, antes de conectarlos a la API. [Guía, G.4, pp. 48–50](<C:/Users/victo/Desktop/Calidad/Lab 2/CS-T2-03_LAB_Lab2_Diagnostico_Plan_ACS_Arquitectura_ESTUDIANTE.pdf>)

### PostgreSQL

`RepositorioCitasSQL` recibe un `Engine`. En `crear_esquema()`, copia el DDL de `crear_tablas()` del heredado con `CREATE TABLE IF NOT EXISTS`, las mismas columnas, tipos, claves y estado por defecto. Si el catálogo está vacío, inserta los profesionales en el orden original. Si ya tiene filas, conserva sus IDs y las citas existentes. Usa `engine.begin()` para crear el esquema y escribir, y `engine.connect()` para las lecturas. [ZIP inicial](<C:/Users/victo/Desktop/Calidad/Lab 2/reservasalud-lab2.zip>) · [Transacciones en SQLAlchemy](https://docs.sqlalchemy.org/en/21/core/connections.html#using-transactions)

| Método                   | Qué conservaría                                                                                                                                                      |
| ------------------------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `profesionales_de`       | Filtro por especialidad y `ORDER BY id`. Ese orden determina a quién se ofrece primero una cita.                                                                     |
| `citas_activas_de`       | Filtro por profesional y `estado = 'activa'`. Usa el `JOIN` y el orden `inicio, id` del fragmento de G.4.                                                            |
| `guardar`                | `INSERT … RETURNING id`. Devuelve `replace(cita, id=nuevo_id)` para conservar la inmutabilidad de `Cita`.                                                            |
| `obtener` y `actualizar` | `obtener` reconstruye la `Cita` con su `Profesional` o devuelve `None`. `actualizar` persiste el nuevo estado de la cita por ID, como hacía la cancelación heredada. |
| `historial`              | Filtra por el teléfono recibido y devuelve citas activas y canceladas en `ORDER BY inicio`. G.4 mantiene aquí la consulta por cita para recuperar el profesional.    |

En cada `execute()`, pasa una **sentencia fija** y un **diccionario de parámetros separado**. Por ejemplo, `WHERE telefono = :t` con `{"t": telefono}`. Aplica el mismo patrón a IDs, especialidad y valores de inserción y actualización. [Parámetros enlazados en SQLAlchemy](https://docs.sqlalchemy.org/en/21/core/sqlelement.html#sqlalchemy.sql.expression.text)

### SMTP y reloj

`NotificadorSMTP(host, puerto)` construye un `EmailMessage` con remitente `avisos@reservasalud.test` y destinatario `telefono.lstrip("+") + "@sms.reservasalud.test"`. Copia el `asunto` que recibe y pasa `texto` a `set_content()`. Así el adaptador conserva la confirmación y la cancelación que ya construye G.3. Envía con `send_message()` dentro de `with smtplib.SMTP(host, puerto, timeout=10)`. `RelojSistema.ahora()` devuelve `datetime.now()`, con la misma hora local sin zona que usa el heredado. [Gestión de la conexión SMTP en Python](https://docs.python.org/3.12/library/smtplib.html)

### Comprobaciones antes de conectar la API

Arranca solo los servicios con `make servicios`. El Compose del ZIP publica PostgreSQL en `15432`, SMTP en `11025` y la web de Mailpit en `18025`.

1. **Esquema y datos.** Ejecuta `crear_esquema()` en la base aislada. Guarda citas ficticias y ejecútalo otra vez. Comprueba que se conservan los IDs, el orden del catálogo y las citas, sin duplicar profesionales.
2. **Lectura y escritura.** Guarda dos citas del mismo teléfono en orden inverso de inicio y otra de un segundo teléfono. Comprueba que los IDs se asignan y se pueden recuperar desde otra conexión. Cancela una mediante `actualizar()`. Debe desaparecer de `citas_activas_de()` y seguir en el historial correcto como `cancelada`, en orden cronológico. Un ID inexistente debe devolver `None`.
3. **Entrega SMTP.** Llama directamente a `enviar()` con `+34600111222` y los textos de confirmación y cancelación de una cita ficticia. En Mailpit busca exactamente dos mensajes a `34600111222@sms.reservasalud.test` y coteja remitente, asunto, cuerpo y referencia.
4. **Reloj e imports.** Importa las tres clases y comprueba que `ahora()` devuelve un `datetime` sin zona entre dos lecturas del reloj local tomadas inmediatamente antes y después.

Antes del commit, revisa los parámetros en el diff y comprueba que los cambios se limitan a `adaptadores/`. Las comprobaciones directas ejercitan los adaptadores nuevos desde este paso.

## Entrada 27

**Prompt:**

> Los adaptadores de PostgreSQL, SMTP y reloj ya están implementados y verificados en el commit local `946be5f`. Lee G.5 y propón cómo conectar los tres casos de uso a FastAPI mediante `crear_app` y `dependencias_de_produccion`. Indica qué rutas, cuerpos de respuesta, códigos y mensajes deben conservarse, y cómo mantener `citas_api.main:app` como punto de entrada. Dime cómo comprobar la inyección con dobles y ejecutar las 31 pruebas de caracterización contra la API nueva usando PostgreSQL y Mailpit aislados. Limita la propuesta al commit de composición de G.5.

**Respuesta de la IA:**

Sobre `946be5f`, limitaría G.5 a **`src/citas_api/api/__init__.py`**, **`src/citas_api/api/app.py`** y **`src/citas_api/main.py`**. La composición pasa a la API en este commit. La retirada de `servicio_citas.py` corresponde a G.6. [Guía, G.5, pp. 50–52](<C:/Users/victo/Desktop/Calidad/Lab 2/CS-T2-03_LAB_Lab2_Diagnostico_Plan_ACS_Arquitectura_ESTUDIANTE.pdf>)

### Cómo conectaría los casos de uso

- **`crear_app(deps: Dependencias)`** recibe `repo`, `notificador` y `reloj`, los guarda en `app.state.deps`, registra el manejador de `ErrorDeDominio` y monta el `APIRouter`. Los proveedores `Depends` leen esas dependencias desde `request.app.state`. Construyen `ReservarCita` y `CancelarCita` con los tres puertos, y `ConsultarHistorial` solo con el repositorio.
- **`dependencias_de_produccion()`** importa los adaptadores concretos dentro de la función. Lee `DATABASE_URL`, `SMTP_HOST` y `SMTP_PORT`, crea el motor y `RepositorioCitasSQL`, ejecuta `crear_esquema()` y devuelve las dependencias con `NotificadorSMTP` y `RelojSistema`. Para los valores por defecto en WSL, conservaría **PostgreSQL `15432` y SMTP `11025`** del heredado y del ZIP. El fragmento de G.5 usa `5432` y `1025`, que son los puertos internos que Compose ya pasa por variables al contenedor. [ZIP inicial](<C:/Users/victo/Desktop/Calidad/Lab 2/reservasalud-lab2.zip>)

En `main.py` basta con exportar la aplicación compuesta. Así Uvicorn y la fixture siguen usando **`citas_api.main:app`**.
```python
from citas_api.api.app import crear_app, dependencias_de_produccion

app = crear_app(dependencias_de_produccion())
```

### Contrato HTTP que conservaría

| Ruta                              | Respuesta esperada                                                                                                                                                  |
| --------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `GET /salud`                      | `200` con `{"estado": "ok"}`.                                                                                                                                       |
| `GET /especialidades`             | `200` con la lista de objetos `especialidad` y `duracion_min`, en el orden de `DURACIONES`.                                                                         |
| `POST /citas`                     | Recibe `paciente`, `telefono`, `especialidad` e `inicio` como cadenas. Devuelve `201` con `id`, `profesional` como nombre, `especialidad`, `inicio` y `fin` en ISO. |
| `DELETE /citas/{cita_id}`         | Recibe un ID entero y devuelve `204` con **cuerpo vacío**.                                                                                                          |
| `GET /pacientes/{telefono}/citas` | `200` con una lista ordenada por inicio. Cada elemento lleva los campos de reserva más `estado`. Sin coincidencias, devuelve `[]`.                                  |

Usa un único manejador de dominio que devuelva `{"detail": str(exc)}`. `DatosNoValidos` va a **422**, `CitaNoEncontrada` a **404**, y `SinDisponibilidad` y `OperacionNoPermitida` a **409**. Conserva literalmente los mensajes de G.2 y G.3, incluido el primer error de validación que aparezca. Comprueba en particular `Especialidad desconocida`, `No hay profesionales libres`, `La cita no existe`, `La cita ya estaba cancelada`, `La cita ya ha pasado` y `Solo se puede cancelar con 24 horas de antelación`. Los errores de forma del JSON siguen pasando por la validación de FastAPI.

### Cómo comprobaría G.5

1. **Con dobles.** Importa `crear_app` desde `citas_api.api.app` y monta un `TestClient` con un repositorio en memoria, un notificador espía y un reloj fijo. Haz una reserva válida cuyo ID asigne el repositorio doble, búscala por historial y cancélala. Comprueba el JSON, el `204` vacío, el estado `cancelada` y los dos avisos capturados por el espía. Añade una cancelación inexistente (`404`) y una especialidad desconocida (`422`) para verificar la traducción de errores. Puedes hacer esta comprobación local sin PostgreSQL ni Mailpit.
2. **Con los servicios aislados.** Desde la raíz en Ubuntu, verifica que `DATABASE_URL`, `SMTP_HOST`, `SMTP_PORT` y `MAILPIT_API` apuntan a tu entorno de pruebas. La fixture importa la **nueva** `app` desde `citas_api.main` y usa `TestClient` en el mismo proceso. Ejecuta:
   ```bash
   source .venv/bin/activate &&
   make servicios &&
   pytest -m caracterizacion -q
   ```

El punto de control son **31 pruebas aprobadas sin cambiar sus expectativas**. Los dobles comprueban que la API usa las dependencias que le entregas. La suite completa comprueba que la composición de producción conserva el comportamiento observable con PostgreSQL y Mailpit reales.

## Entrada 28

**Prompt:**

> FastAPI ya usa los casos de uso nuevos en el commit local `1585639` y las 31 pruebas de caracterización pasan. Lee G.6 y G.7 y propón el trabajo en dos commits. Para G.6, indica cómo comprobar las referencias antes de retirar `servicio_citas.py` y cómo generar E9. Para G.7, define los dobles y los casos mínimos de reserva, cancelación e historial, incluidos los tres límites de 24 horas y la traducción HTTP a 404 y 422. Dime cómo demostrar que las unitarias pasan con PostgreSQL y Mailpit detenidos sin afectar al entorno de E3.

**Respuesta de la IA:**

Haría **un commit de retirada del servicio heredado** para G.6 y **un commit de pruebas con dobles** para G.7. Generaría E9 entre ambos, para que su cabecera identifique el commit que retira `ServicioCitas`. [Guía, G.6–G.8, pp. 53–57](<C:/Users/victo/Desktop/Calidad/Lab 2/CS-T2-03_LAB_Lab2_Diagnostico_Plan_ACS_Arquitectura_ESTUDIANTE.pdf>)

### Commit 1 · G.6 y E9

Desde la raíz, busca referencias fuera del archivo que vas a retirar:
```lua
git grep -nE 'servicio_citas|ServicioCitas' -- \
  src tests Dockerfile Makefile compose.yaml ':(exclude)src/citas_api/servicio_citas.py'
```

Revisa cualquier coincidencia para confirmar si es un import o un uso activo. Cuando puedas retirar el archivo, ejecuta `git rm src/citas_api/servicio_citas.py`, vuelve a correr las **31 pruebas de caracterización** y revisa `ruff check .` y `ruff format --check .`. Usa la base y el buzón aislados de caracterización, porque las fixtures vacían ambos durante la suite. Haz entonces tu commit de G.6.



Con `.venv` activa y los servicios de caracterización levantados, guarda E9:
```bash
bash scripts/evidencia.sh E9 "Refactorización por pasos y caracterización en verde sin el servicio heredado" \
  bash -c '
    git log --oneline main..HEAD
    ls src/citas_api/servicio_citas.py 2>&1
    pytest -m caracterizacion -q
  '
```

Comprueba que E9 muestra los commits de G.2 a G.6, el `No such file or directory` esperado de `ls`, **`31 passed`** y **código de salida `0`**. El aviso de `ls` acredita la retirada y el código final corresponde a pytest.

### Commit 2 · G.7

En `tests/unit/dobles.py`, usa un **`RepositorioEnMemoria`** que asigne IDs y respete los filtros y el orden del puerto, un **`NotificadorEspia`** que guarde las tuplas `(telefono, asunto, texto)` y un **`RelojFijo`** que devuelva el instante que le pases. Crea dobles nuevos por prueba para aislar el estado.

| Caso                      | Qué comprobaría                                                                                                                                                                                                                                                                                                                                             |
| ------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Reserva**               | Se asigna el primer profesional libre, se guarda la cita y se emite una confirmación con el ID asignado. Una segunda reserva al mismo inicio pasa al siguiente profesional. Con todos ocupados, se obtiene `SinDisponibilidad("No hay profesionales libres")`, sin cita ni aviso adicionales.                                                               |
| **Cancelación**           | Un ID inexistente produce `CitaNoEncontrada("La cita no existe")`. Una cita pasada produce `OperacionNoPermitida("La cita ya ha pasado")`. Ambos casos dejan vacío el espía.                                                                                                                                                                                |
| **Límite de cancelación** | Prepara la misma cita activa en el fake y mueve solo el reloj. **24 h 01 min** y **24 h exactas** deben dejarla `cancelada` y emitir un aviso. A **23 h 59 min** debe seguir `activa` y aparecer `Solo se puede cancelar con 24 horas de antelación`, con el espía vacío. Así puedes probar el límite con una cita que empieza en un cuarto de hora válido. |
| **Historial**             | Guarda dos citas del mismo teléfono en orden inverso y una de otro paciente. Consulta con espacios en el teléfono y comprueba los IDs propios en orden de inicio, incluidos los estados `activa` y `cancelada`. Para un teléfono sin citas, espera `[]`.                                                                                                    |
| **Traducción HTTP**       | En `tests/unit/test_api.py`, monta `TestClient(crear_app(Dependencias(...)))` con los dobles. Un `DELETE` de una cita inexistente debe dar `404` con `{"detail": "La cita no existe"}`. Un `POST` con los cuatro campos válidos en forma y una especialidad desconocida debe dar `422` con `{"detail": "Especialidad desconocida"}`.                        |

### Cómo demostraría la independencia de PostgreSQL y Mailpit

**Si las pruebas tienen su propio proyecto Compose**, identifica su nombre y ejecuta `docker compose -p "$PROYECTO_PRUEBAS" stop postgres mailpit` solo sobre ese proyecto. Para E10b, captura `docker compose -p "$PROYECTO_PRUEBAS" ps -a postgres mailpit` y `pytest -m "not caracterizacion" -v`. Debes ver los dos servicios detenidos y las unitarias en verde. Evita `make parar`: en este ZIP ejecuta `down --volumes`. [Docker Compose `stop`](https://docs.docker.com/reference/cli/docker/compose/stop/)



**Si comparten proyecto con E3 y quieres mantenerlo disponible**, ejecuta pytest en un espacio de red propio de WSL. Esta variante de E10b demuestra el aislamiento de la ejecución y deja intacto el proyecto de E3:
```bash
bash scripts/evidencia.sh E10b "Unitarias en un espacio de red aislado" \
  sudo unshare --net -- runuser -u "$(id -un)" -- bash -c '
    ip -brief link &&
    .venv/bin/python -m pytest -m "not caracterizacion" -v
  '
```

En esa variante, la evidencia debe mostrar **solo la interfaz `lo`**, un número positivo de pruebas aprobadas y **código de salida `0`**. El `TestClient` usa la aplicación con dobles en el mismo proceso. [Espacios de nombres de Linux](https://man7.org/linux/man-pages/man1/unshare.1.html)

## Entrada 29

**Prompt:**

> La refactorización y las pruebas con dobles ya están en `main`. Lee H.1–H.3 y propón los tres contratos de import-linter para la estructura real del repositorio. Indica cómo comprobar el resultado inicial, qué imports temporales usar para demostrar que los contratos fallan, cómo retirarlos antes de guardar la versión final y qué debe quedar en E11 y en la ADR-0002.

**Respuesta de la IA:**

En `main` (`2fc28eb`) confirmé que existen los cuatro paquetes de H.1. `main.py` importa `api.app`, la API compone los adaptadores y los casos de uso importan el dominio. Desde `main` sincronizada, crea `build/import-linter` y añade los contratos al final de `pyproject.toml`. [Árbol revisado](https://github.com/hutsebautvictor-star/reservasalud/tree/2fc28eb72a2ca535fcb76bf3357ff592b6e5f137/src/citas_api) · [Guía, H.1–H.3, pp. 58–60](<C:/Users/victo/Desktop/Calidad/Lab 2/CS-T2-03_LAB_Lab2_Diagnostico_Plan_ACS_Arquitectura_ESTUDIANTE.pdf>)
```ini
[tool.importlinter]
root_packages = ["citas_api"]
include_external_packages = true

[[tool.importlinter.contracts]]
name = "Capas: api > adaptadores > aplicacion > dominio"
type = "layers"
layers = [
    "citas_api.api",
    "citas_api.adaptadores",
    "citas_api.aplicacion",
    "citas_api.dominio",
]

[[tool.importlinter.contracts]]
name = "El dominio no conoce frameworks ni infraestructura"
type = "forbidden"
source_modules = ["citas_api.dominio"]
forbidden_modules = [
    "fastapi", "starlette", "pydantic", "sqlalchemy",
    "psycopg", "smtplib", "httpx", "httpx2",
]

[[tool.importlinter.contracts]]
name = "Los casos de uso solo hablan con puertos, no con tecnología"
type = "forbidden"
source_modules = ["citas_api.aplicacion"]
forbidden_modules = ["fastapi", "starlette", "sqlalchemy", "psycopg", "smtplib"]
```

Añadí `httpx2` al contrato de dominio porque figura en las dependencias de desarrollo de tu `main`. `include_external_packages` permite comprobar imports como `sqlalchemy` y `smtplib`. Los contratos `forbidden` comprueban también las dependencias indirectas. [Dependencias del repositorio](https://github.com/hutsebautvictor-star/reservasalud/blob/2fc28eb72a2ca535fcb76bf3357ff592b6e5f137/requirements-dev.txt) · [Import Linter](https://import-linter.readthedocs.io/en/latest/contract_types/forbidden/)

### Comprobación inicial y E11

1. **Verde inicial.** Con `.venv` activa, ejecuta `lint-imports`. Espera **`Contracts: 3 kept, 0 broken`**. Antes de editar `src/citas_api/dominio/modelos.py`, comprueba que ese archivo esté limpio con `git status --short -- src/citas_api/dominio/modelos.py`.
2. **E11a en rojo.** Justo debajo del docstring de `modelos.py`, añade temporalmente:
   ```python
   import smtplib  # prueba de fuego
   from sqlalchemy import text  # prueba de fuego
   ```
   Guarda la ejecución mientras estén presentes:
   ```bash
   bash scripts/evidencia.sh E11a "Prueba de fuego: dos contratos rotos" lint-imports
   ```
   El archivo debe registrar **un contrato cumplido, dos rotos y código `1`**. El dominio importa directamente los módulos prohibidos. Aplicación también incumple por la ruta `aplicacion.citas → dominio.modelos → smtplib` o `sqlalchemy`. El contrato de capas sigue en verde porque esos imports salen hacia módulos externos.
3. **E11b en verde.** Retira las dos líneas. Si `modelos.py` estaba limpio antes de la prueba, puedes restaurarlo y comprobarlo en el mismo bloque:
   ```bash
   git restore -- src/citas_api/dominio/modelos.py &&
   git diff --exit-code HEAD -- src/citas_api/dominio/modelos.py &&
   bash scripts/evidencia.sh E11b "Tres contratos de arquitectura cumplidos" lint-imports
   ```
   En **E11b** busca `Contracts: 3 kept, 0 broken` y **código `0`**. Lee el código de salida **dentro de cada archivo de evidencia** y confirma las dos filas en `INDICE.md`.

### ADR-0002

En `docs/adr/0002-arquitectura-como-prueba.md`, enlaza **ADR-0001** con la decisión de hacer sus límites comprobables. Compara la revisión manual, una comprobación propia con `ast` y el uso de import-linter. Usa la cadena transitiva de **E11a** para justificar el grafo de imports y **E11b** para mostrar que la configuración final pasa. Identifica el riesgo de acumular excepciones mediante `ignore_imports` y cómo justificarías cada una.



En el PR de H incluiría `pyproject.toml`, la ADR, **E11a**, **E11b** y el índice actualizado. El diff de `modelos.py` debe quedar vacío.

## Entrada 30

**Prompt:**

> La Parte H ya está en `main` y los tres contratos de import-linter pasan. Lee I.1 e I.2 y propón cómo activar los hooks de pre-commit y preparar SonarQube Cloud para recibir la cobertura desde GitHub Actions. Indica qué verificar en cada paso, cómo registrar E12a y E12b con un fallo temporal de arquitectura, y qué datos del proyecto y configuración del secreto hacen falta para el pipeline. Basa la propuesta en las plantillas y en el proyecto SonarQube Cloud ya asociado al repositorio.

**Respuesta de la IA:**

Activaría **G0 en `ci/gates-g0-g2`** y prepararía **G2 en el proyecto SonarQube Cloud que ya usaste para E4**. Verifiqué la organización `hutsebautvictor-star`, la clave de proyecto `hutsebautvictor-star_reservasalud2` y la rama principal `main`. El sufijo `2` forma parte de la clave. [Proyecto SonarQube Cloud](https://sonarcloud.io/summary/overall?id=hutsebautvictor-star_reservasalud2) · [Guía, I.1–I.2 e I.6](<C:/Users/victo/Desktop/Calidad/Lab 2/CS-T2-03_LAB_Lab2_Diagnostico_Plan_ACS_Arquitectura_ESTUDIANTE.pdf>)

### I.1 · Activar pre-commit

Desde `main` sincronizada, en Ubuntu:

```bash
git switch -c ci/gates-g0-g2 &&
source .venv/bin/activate &&
cp plantillas/pre-commit-config.yaml .pre-commit-config.yaml &&
pre-commit install &&
pre-commit run --all-files
```

Comprueba que se instaló el hook de Git y que pasan Ruff, Gitleaks y **Contratos de arquitectura (import-linter)**. El hook de import-linter usa el ejecutable de tu entorno, así que mantén `.venv` activa al hacer commits. Si Ruff modifica archivos en la primera pasada, revisa el diff y repite hasta obtener una ejecución en verde. Conserva los SHA fijados por la plantilla. [Plantilla de pre-commit de `main`](https://github.com/hutsebautvictor-star/reservasalud/blob/f258de7b095992e0716b6ca0398eb8a7a3d1f2a8/plantillas/pre-commit-config.yaml)

**E12a y E12b corresponden a dos intentos de commit distintos.** Hazlos en una rama local de prueba, con G0 ya operativo y el índice limpio antes de preparar cada caso.

- **E12a · Gitleaks.** Usa el generador de I.6 para crear `src/citas_api/token_prueba.py` con un token sintético (`ghp_` y 36 caracteres aleatorios). Prepara solo ese archivo y ejecuta `bash scripts/evidencia.sh E12a "G0: Gitleaks bloquea un secreto" git commit -m "test: prueba G0 Gitleaks"`. Busca el fallo de **Gitleaks**, el hallazgo `github-pat` y el código `1` dentro de la evidencia. La versión fijada ejecuta el detector con `--redact`. Después, retira el archivo del índice y bórralo. [Hook de Gitleaks fijado en la plantilla](https://github.com/gitleaks/gitleaks/blob/83d9cd684c87d95d656c1458ef04895a7f1cbd8e/.pre-commit-hooks.yaml)
- **E12b · Import-linter.** En `src/citas_api/dominio/modelos.py`, añade `from sqlalchemy import text` en el bloque de terceros y, después de los imports, `_PRUEBA_G0 = text`. La asignación temporal hace que Ruff conserve el import para que llegue a import-linter. Prepara solo `modelos.py` y ejecuta `bash scripts/evidencia.sh E12b "G0: import-linter bloquea un import prohibido" git commit -m "test: import prohibido"`. Busca el fallo de **Contratos de arquitectura**, los dos contratos rotos y el código `1`. Si `modelos.py` estaba limpio antes, restaura el índice y el archivo con `git restore --staged --worktree -- src/citas_api/dominio/modelos.py`. [Regla F401 de Ruff](https://docs.astral.sh/ruff/rules/unused-import/)

Confirma que **`HEAD` no avanzó** en ninguno de los intentos. Tras retirar los cambios temporales, repite `pre-commit run --all-files` y comprueba que las dos evidencias aparecen en `INDICE.md`.

### I.2 · Preparar SonarQube Cloud

1. En el proyecto existente, entra en **Administration → Analysis Method** y desactiva **Automatic Analysis**. Verifica el estado en esa pantalla antes del primer análisis desde CI. [Cambio a análisis desde CI](https://docs.sonarsource.com/sonarqube-cloud/getting-started/github)
2. Copia `plantillas/sonar-project.properties` a la raíz como `sonar-project.properties`. Sustituye solo los dos marcadores por `sonar.organization=hutsebautvictor-star` y `sonar.projectKey` con el identificador público `hutsebautvictor-star_reservasalud2`. Comprueba en el diff que siguen `sonar.sources=src`, `sonar.tests=tests` y `sonar.python.coverage.reportPaths=coverage.xml`. [Plantilla de Sonar del repositorio](https://github.com/hutsebautvictor-star/reservasalud/blob/f258de7b095992e0716b6ca0398eb8a7a3d1f2a8/plantillas/sonar-project.properties)
3. En **My Account → Security**, genera un token nuevo llamado `reservasalud-ci` con una cuenta que pueda ejecutar análisis en el proyecto. Introdúcelo en el prompt de `gh secret set SONAR_TOKEN --repo hutsebautvictor-star/reservasalud`. Comprueba con `gh secret list --repo hutsebautvictor-star/reservasalud` que aparece el **nombre** `SONAR_TOKEN`. El valor se guarda como secreto de Actions. [Tokens de SonarQube Cloud](https://docs.sonarsource.com/sonarqube-cloud/managing-your-account/managing-tokens) · [GitHub CLI](https://cli.github.com/manual/gh_secret_set)

El **primer check de cobertura** llega al activar el workflow en I.3. Verifica que `pruebas` genera `coverage.xml` y lo publica como artefacto `cobertura`, que `sonarqube` lo descarga y que el log del scanner confirma su importación en el proyecto correcto. El workflow ya pasa `${{ secrets.SONAR_TOKEN }}` al scanner y espera el veredicto de **Sonar way**. Que el artefacto exista confirma la generación del informe. Que el scanner lo importe confirma que G2 recibió la cobertura. [Plantilla del workflow](https://github.com/hutsebautvictor-star/reservasalud/blob/f258de7b095992e0716b6ca0398eb8a7a3d1f2a8/plantillas/calidad.yml)

## Entrada 31

**Prompt:**

> G0 ya está comprobado, `SONAR_TOKEN` está guardado en GitHub y el análisis automático de Sonar está desactivado. Lee I.3 y revisa `plantillas/calidad.yml`. Propón cómo activar el workflow y la regla propia de Semgrep en `ci/gates-g0-g2`. Indica qué jobs y permisos necesita, cómo verificar que la regla acepta el SQL fijo con parámetros enlazados y cómo confirmar que Sonar importa `coverage.xml` en el proyecto `hutsebautvictor-star_reservasalud2`.

**Respuesta de la IA:**

En la rama **`ci/gates-g0-g2`**, copia `plantillas/calidad.yml` a `.github/workflows/calidad.yml` y crea `.semgrep/reservasalud.yml`. Mantén los SHA de las acciones y abre el PR hacia `main` desde esa rama del propio repositorio. La plantilla dispara el workflow en PR hacia `main`, en push a `main` y por ejecución manual. [Guía, I.3, pp. 62–63](<C:/Users/victo/Desktop/Calidad/Lab 2/CS-T2-03_LAB_Lab2_Diagnostico_Plan_ACS_Arquitectura_ESTUDIANTE.pdf>) · [Plantilla revisada en `main`](https://github.com/hutsebautvictor-star/reservasalud/blob/f258de7b095992e0716b6ca0398eb8a7a3d1f2a8/plantillas/calidad.yml)

| Job              | Qué necesita y qué comprueba                                                                                                                                                     |
| ---------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `pruebas` · G1   | PostgreSQL y Mailpit junto al runner. Ejecuta Ruff, import-linter y toda la suite con cobertura de ramas. Publica `coverage.xml` como artefacto `cobertura`.                     |
| `sast` · G1      | Semgrep `1.186.0`. Analiza `src` con `p/python` y `.semgrep/`. El flag `--error` hace fallar el job ante hallazgos.                                                              |
| `sca` · G1       | Trivy `0.76.2`. Analiza `requirements.txt` y falla por vulnerabilidades altas o críticas con corrección disponible.                                                              |
| `sonarqube` · G2 | `needs: pruebas`, checkout con `fetch-depth: 0`, descarga de `cobertura` y `${{ secrets.SONAR_TOKEN }}` en el paso de análisis. El scanner espera el veredicto de **Sonar way**. |

Mantendría **`permissions: contents: read`** para el `GITHUB_TOKEN`. Los dos jobs intercambian el artefacto dentro de la misma ejecución. Sonar se autentica con su propio secreto. [Artefactos entre jobs](https://docs.github.com/en/actions/tutorials/store-and-share-data) · [SonarQube Cloud con GitHub Actions](https://docs.sonarsource.com/sonarqube-cloud/analyzing-source-code/ci-based-analysis/github-actions-for-sonarcloud)

### Regla propia y comprobación positiva

En `.semgrep/reservasalud.yml`, usaría el patrón de I.3. La primera expresión selecciona las llamadas a `sqlalchemy.text`, incluso cuando se importa como `text`. La segunda excluye las cadenas fijas. [Sintaxis de patrones de Semgrep](https://docs.semgrep.dev/writing-rules/pattern-syntax)
```yaml
rules:
  - id: sql-construida-con-cadenas
    languages: [python]
    severity: ERROR
    message: Usa SQL fijo y pasa los valores como parámetros enlazados.
    metadata:
      cwe: "CWE-89"
      plan_acs: "§8 Seguridad"
    patterns:
      - pattern: sqlalchemy.text($CONSULTA, ...)
      - pattern-not: sqlalchemy.text("...", ...)
```
```bash
semgrep scan --config .semgrep/reservasalud.yml --validate --metrics=off &&
semgrep scan --config .semgrep/reservasalud.yml --error --metrics=off \
  src/citas_api/adaptadores/repositorio_sql.py
```

Comprueba que se analizó el adaptador con tu regla y hubo **cero hallazgos y código `0`**. Después, revisa el enlace de valores en el código. En el `historial` actual, el SQL contiene `WHERE telefono = :telefono` y `execute()` recibe `{"telefono": telefono}` por separado. El escaneo confirma que la regla acepta la sentencia fija. La revisión de `execute()` confirma cómo se enlaza el valor. [Adaptador revisado](https://github.com/hutsebautvictor-star/reservasalud/blob/f258de7b095992e0716b6ca0398eb8a7a3d1f2a8/src/citas_api/adaptadores/repositorio_sql.py)

### Cómo confirmaría la cobertura en Sonar

1. En `sonar-project.properties`, comprueba `sonar.organization=hutsebautvictor-star`, `sonar.projectKey` con el identificador público `hutsebautvictor-star_reservasalud2` y `sonar.python.coverage.reportPaths=coverage.xml`.
2. En la ejecución del PR, comprueba que `pruebas` publica **`cobertura` con `coverage.xml`** y que `sonarqube` lo descarga. En el log del scanner, busca la lectura de `coverage.xml` por el sensor de cobertura Python y comprueba que resuelve las rutas de `src/`.
3. Abre el análisis del **mismo PR** en `hutsebautvictor-star_reservasalud2` y revisa **Coverage**. Contrasta al menos un archivo de `src/` con el informe. El artefacto acredita que pytest generó el XML. El log y la medida del análisis acreditan que Sonar lo importó. [Cobertura Python en SonarQube Cloud](https://docs.sonarsource.com/sonarqube-cloud/analyzing-source-code/test-coverage/python-test-coverage)

Si ocurre el fallo inicial de Trivy que prevé la guía, guarda el estado de los checks y el log de `sca` en **E13a**. Ese job es independiente de `sonarqube`, así que puedes verificar la importación de cobertura en esa misma ejecución.

## Entrada 32

**Prompt:**

> El PR #17 tiene tres jobs en verde y Trivy en rojo por cuatro vulnerabilidades altas en `python-multipart 0.0.17`. E13a ya está guardada. Lee I.4 y propón cómo comprobar si la dependencia se usa directa o transitivamente. Compara actualizarla, eliminarla y aceptar el riesgo. Indica qué cambios harías en el lockfile y la ADR-0003, cómo comprobarías la corrección en el mismo PR y qué harías con el PR #5 de Dependabot.

**Respuesta de la IA:**

**Eliminaría `python-multipart` en el mismo PR #17.** En su revisión `2ca4a78`, el paquete está declarado directamente en `requirements.in` y el lockfile lo atribuye solo a ese manifiesto. El commit `af6ec61` lo añadió para la subida de justificantes, que quedó aplazada. Revisé `src/` y `tests/` de ese SHA y no encontré imports del paquete ni uso de formularios o subidas de archivos. Las versiones fijadas de FastAPI y Starlette declaran `python-multipart` mediante extras opcionales. [Manifiesto del PR](https://github.com/hutsebautvictor-star/reservasalud/blob/2ca4a78e2f76bd2fa318c8e80535f9ac317b3538/requirements.in) · [Commit de origen](https://github.com/hutsebautvictor-star/reservasalud/commit/af6ec61) · [FastAPI en PyPI](https://pypi.org/pypi/fastapi/0.165.0/json) · [Starlette en PyPI](https://pypi.org/pypi/starlette/1.10.0/json)

### Cómo comprobar el uso en tu entorno

Con `.venv` activa y desde `ci/gates-g0-g2`, ejecuta:
```lua
git grep -nE 'multipart|UploadFile|OAuth2PasswordRequestForm|(Form|File)[[:space:]]*\(|\.form[[:space:]]*\(' -- src tests
git log -p -- requirements.in
python -m pip show python-multipart
```

La búsqueda comprueba el uso en el código. `Required-by` orienta sobre qué paquetes instalados declaran la dependencia. La comprobación decisiva es **volver a resolver el lockfile sin la declaración directa**. Si `python-multipart` reaparece, revisa su nuevo `# via` y qué extra o paquete lo exige. [Guía, I.4, pp. 63–65](<C:/Users/victo/Desktop/Calidad/Lab 2/CS-T2-03_LAB_Lab2_Diagnostico_Plan_ACS_Arquitectura_ESTUDIANTE.pdf>)

| Opción                                     | Cuándo la elegiría                                                                                                                                                                |
| ------------------------------------------ | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Actualizar a `0.0.31`**, como propone #5 | Si encuentras una función que necesita multipart. Comprobaría con Trivy que la versión resuelve los cuatro hallazgos y probaría esa función.                                      |
| **Eliminarla**                             | Es mi elección con la evidencia actual. Retira una dependencia de una función aplazada y evita mantenerla hasta que exista un uso real.                                           |
| **Aceptar el riesgo**                      | Solo si retirar o actualizar impidiera una función necesaria. Requeriría una excepción aprobada con justificación, responsable, medidas compensatorias y caducidad acorde con §8. |

### Qué cambiaría y cómo cerraría I.4

1. **Manifiesto y lockfile.** Borra el pin y su comentario de `requirements.in`. Regenera `requirements.txt` con `pip-compile --strip-extras requirements.in -o requirements.txt`. Revisa que desaparecen la entrada y su `# via`, y que el diff conserva los demás pins. Desinstala `python-multipart` de `.venv`, reinstala desde el lockfile, confirma con `pip show` que el paquete ya no está y ejecuta `python -m pip check` y `pytest -q` con PostgreSQL y Mailpit aislados. [pip-tools](https://pip-tools.pypa.io/en/latest/) · [pip check](https://pip.pypa.io/en/stable/cli/pip_check/)
2. **ADR-0003.** En `docs/adr/0003-eliminar-python-multipart.md`, recoge el bloqueo de E13a, el motivo original de la dependencia, tus comprobaciones de uso y resolución, y las tres alternativas. Como criterio de revisión, usaría **paquete ausente del lockfile, suite en verde y Trivy aprobado**. Si se retoma la subida de justificantes, habrá que evaluar de nuevo qué dependencia necesita.
3. **Mismo PR.** Sube la corrección y la ADR a `ci/gates-g0-g2`. En la ejecución del **nuevo SHA de #17**, verifica los cuatro jobs en verde y el análisis del PR en SonarQube Cloud. Guarda **E13b** con `bash scripts/evidencia.sh E13b "G1 y G2 en verde: cuatro checks superados" gh pr checks 17` y enlaza esa ejecución en `INDICE.md`. [PR #17](https://github.com/hutsebautvictor-star/reservasalud/pull/17)

El **PR #5** sigue abierto y cambia a `0.0.31` tanto el manifiesto como el lockfile. Cuando la eliminación llegue a `main`, ciérralo **sin fusionar** con un comentario que enlace #17 y la ADR-0003. Comprueba después si Dependabot ha cerrado las alertas al detectar la retirada. [PR #5 de Dependabot](https://github.com/hutsebautvictor-star/reservasalud/pull/5)

## Entrada 33

**Prompt:**

> El PR #17 ya tiene los cuatro jobs en verde y E13b está publicada. Lee I.5 y dime cómo añadir `CODEOWNERS` en el mismo PR con `hutsebautvictor-star` y `pedromedinaps4-del`. Indica cómo pedir y comprobar la aprobación de mi compañero y qué reglas y checks exactos activar en `main protegida` después de la fusión. Explica también cómo verificar qué ocurrió con el PR #5 y las alertas de Dependabot tras retirar `python-multipart` de `main`.

**Respuesta de la IA:**

Añade **`.github/CODEOWNERS` al PR #17** desde `ci/gates-g0-g2`. En la revisión pública, los cuatro checks están en verde para el commit `1e738e8` y el PR sigue abierto, aún sin el archivo ni una aprobación publicada. [PR #17](https://github.com/hutsebautvictor-star/reservasalud/pull/17) · [Guía, I.5, p. 65](<C:/Users/victo/Desktop/Calidad/Lab 2/CS-T2-03_LAB_Lab2_Diagnostico_Plan_ACS_Arquitectura_ESTUDIANTE.pdf>)

### CODEOWNERS y aprobación

Copia `plantillas/CODEOWNERS` a `.github/CODEOWNERS` y sustituye los usuarios de la plantilla:
```less
*                   @hutsebautvictor-star @pedromedinaps4-del
/docs/quality/      @hutsebautvictor-star @pedromedinaps4-del
/.github/           @hutsebautvictor-star @pedromedinaps4-del
/pyproject.toml     @hutsebautvictor-star @pedromedinaps4-del
```

Haz el commit y súbelo a la misma rama. Después solicita la revisión con `gh pr edit 17 --add-reviewer pedromedinaps4-del` o desde **Reviewers** en el PR. Pídela manualmente porque GitHub usa el `CODEOWNERS` de la rama base, que recibirá el archivo al fusionar. Comprueba en **Conversation** que tu compañero publicó **Approved** sobre el último cambio, que los hilos están resueltos y que los cuatro jobs del nuevo commit están en verde. Entonces fusiona el PR. [CODEOWNERS y rama base](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-code-owners) · [Solicitud de revisión por CLI](https://cli.github.com/manual/gh_pr_edit)

### Ruleset definitivo después de fusionar

Confirma que `.github/CODEOWNERS` está en `main`. Abre **Settings → Rules → Rulesets → main protegida**. El resultado debe quedar **Active**, dirigido a la rama por defecto, con bypass vacío y con **Restrict deletions**, **Block force pushes** y **Require a pull request before merging** activados.



Dentro de la regla de PR, configura **Required approvals = `1`** y marca:

- **Dismiss stale pull request approvals when new commits are pushed**
- **Require review from Code Owners**
- **Require approval of the most recent reviewable push**
- **Require conversation resolution before merging**

Marca también **Require status checks to pass** y **Require branches to be up to date before merging**. Añade estos cuatro checks, que en #17 publica **GitHub Actions**. [Ejecución verificada](https://github.com/hutsebautvictor-star/reservasalud/actions/runs/47388426292) · [Reglas de GitHub](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/available-rules-for-rulesets)

- `G1 · Build, estilo, arquitectura y pruebas`
- `G1 · SAST (Semgrep)`
- `G1 · SCA (Trivy)`
- `G2 · SonarQube Cloud (Sonar way)`

### Dependabot tras la fusión

En la consulta pública, **#5 sigue abierto** y `main` aún contiene `python-multipart==0.0.17`. Tras fusionar #17, sincroniza `main` y verifica que el paquete ha desaparecido de `requirements.in` y `requirements.txt`. En **Conversation** de #5, comprueba si Dependabot lo cerró y qué motivo registró. Si sigue abierto, ciérralo **sin fusionar** con un comentario que enlace #17 y la ADR-0003. [PR #5](https://github.com/hutsebautvictor-star/reservasalud/pull/5)



Las alertas requieren acceso al repositorio con permisos. En **Security and quality → Dependabot → Vulnerabilities**, filtra por `python-multipart` y comprueba que las alertas correspondientes están en **Closed** como resueltas y que no quedan abiertas para ese paquete. El cierre del PR del bot y la resolución de las alertas se verifican por separado. [Consulta de alertas de Dependabot](https://docs.github.com/en/code-security/how-tos/manage-security-alerts/manage-dependabot-alerts/view-dependabot-alerts)

## Entrada 34

**Prompt:**

> El PR #17 ya está fusionado y `main protegida` exige los cuatro checks y una aprobación de un propietario del código. E12a y E12b ya están guardadas. Lee I.6 y propón cómo obtener E14a, E14b y E14c. Para Semgrep, usa una muestra estática aislada con datos constantes. Para G3, usa un PR inocuo y explica cómo comprobar que GitHub bloquea la fusión por falta de aprobación.

**Respuesta de la IA:**

Para I.6 abriría **dos PR desechables e independientes**, ambos desde `main` actualizada. El primero debe dejar Semgrep en rojo. El segundo debe tener los cuatro checks en verde y quedar bloqueado por la revisión pendiente. E12a y E12b ya cubren G0. [Guía del Lab 2, I.6, pp. 66–67](<C:/Users/victo/Desktop/Calidad/Lab 2/CS-T2-03_LAB_Lab2_Diagnostico_Plan_ACS_Arquitectura_ESTUDIANTE.pdf>)

### E14a · Semgrep bloquea la muestra estática

En `test/g1-semgrep`, añade únicamente `src/prueba_estatica_semgrep.py` y abre un PR hacia `main`. El workflow escanea `src`. La muestra usa datos constantes, queda fuera del paquete `citas_api` y ninguna parte de la aplicación la importa ni ejecuta. [Workflow Calidad](https://github.com/hutsebautvictor-star/reservasalud/blob/daf57f1201faf0bf274e7110c728d4cf4f11dc84/.github/workflows/calidad.yml) · [Regla de Semgrep](https://github.com/hutsebautvictor-star/reservasalud/blob/daf57f1201faf0bf274e7110c728d4cf4f11dc84/.semgrep/reservasalud.yml)
```python
import sqlalchemy


def _literal_constante() -> str:
    return "1"


def _muestra_estatica() -> None:
    sqlalchemy.text("SELECT " + _literal_constante())
```

Cuando termine **Calidad**, toma el ID de la ejecución del último commit del PR (`RUN`) y el número del PR (`PR_G1`). Desde la rama donde guardarás las evidencias, ejecuta:
```bash
bash scripts/evidencia.sh E14a "G1 bloquea la muestra estática" \
  bash -c 'gh run view "$1" --log-failed && gh pr checks "$2"' \
  bash "$RUN" "$PR_G1"
```

Comprueba que el log señala **`sql-construida-con-cadenas`** en `src/prueba_estatica_semgrep.py`, que el check **G1 · SAST (Semgrep)** figura como fallido y que el código de salida registrado es distinto de `0`. Esas tres señales vinculan el bloqueo a tu regla. [Manual de `gh run view`](https://cli.github.com/manual/gh_run_view) · [Manual de `gh pr checks`](https://cli.github.com/manual/gh_pr_checks)

### E14b · GitHub rechaza la fusión

En `test/g3-sin-aprobacion`, cambia una sola línea de `docs/lab2-bitacora.md` y abre un PR listo para revisión (`PR_G3`). Pide a tu compañero que deje la aprobación pendiente durante la prueba. Antes del intento, comprueba que los **cuatro checks requeridos están en verde**, que la rama está al día y sin conflictos, y que GitHub muestra **Review required** como único bloqueo. `CODEOWNERS` cubre esa ruta con su regla `*`. [CODEOWNERS del repositorio](https://github.com/hutsebautvictor-star/reservasalud/blob/daf57f1201faf0bf274e7110c728d4cf4f11dc84/.github/CODEOWNERS)



Solo con ese estado, ejecuta:
```bash
bash scripts/evidencia.sh E14b "G3 rechaza la fusión sin aprobación" \
  gh pr merge "$PR_G3" --squash
```

El comando debe terminar con código distinto de `0` y GitHub debe indicar que la política de la rama base impide la fusión.

### E14c · El estado del PR confirma el motivo

Consulta el mismo PR mientras sigue abierto y pendiente de aprobación:
```bash
bash scripts/evidencia.sh E14c "G3 muestra la revisión pendiente" \
  gh pr view "$PR_G3" --json url,mergeStateStatus,reviewDecision
```

E14c debe registrar código `0` y `"reviewDecision": "REVIEW_REQUIRED"`. **E14b demuestra el rechazo efectivo y E14c identifica la revisión pendiente.** Puedes añadir la captura opcional del botón bloqueado en `capturas/E14_boton.png`.



Revisa el código de salida **dentro de cada archivo**, porque `evidencia.sh` devuelve `0` al guardar la evidencia. En `docs/evidencias/lab2/INDICE.md`, enlaza E14a con la ejecución de Actions y E14b–E14c con el PR inocuo. Después, cierra ambos PR sin fusionarlos y borra sus ramas de prueba. [Script de evidencias](https://github.com/hutsebautvictor-star/reservasalud/blob/daf57f1201faf0bf274e7110c728d4cf4f11dc84/scripts/evidencia.sh)

## Entrada 35

**Prompt:**

> E14a, E14b y E14c ya están guardadas en `docs/plan-acs-cierre-lab2`. El PR #9 contiene el plan v0.1, la ADR-0001 y E4–E5, y sigue pendiente de aprobación. Lee J.1 y dime qué mediciones puedo preparar ya para la columna v1.0.0, cómo actualizar G0–G3 con evidencias verificadas y qué pasos dependen de fusionar el PR #9. El verificador da 28 OK y 4 FALTA. Limita la propuesta al cierre del plan y sus evidencias.

**Respuesta de la IA:**

Puedes preparar ya las mediciones de §12 y comprobar las referencias de G0–G3. **La fusión del PR #9 es el paso previo para cerrar el plan en `docs/plan-acs-cierre-lab2`**. El PR sigue abierto, tiene los checks en verde y la revisión anterior figura como descartada. Necesita una aprobación válida del último cambio. [Guía del Lab 2, J.1, p. 67](<C:/Users/victo/Desktop/Calidad/Lab 2/CS-T2-03_LAB_Lab2_Diagnostico_Plan_ACS_Arquitectura_ESTUDIANTE.pdf>) · [PR #9](https://github.com/hutsebautvictor-star/reservasalud/pull/9)

## Mediciones que puedes preparar ya

| Métrica de §12       | Qué medir y qué guardar                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
| -------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **V(G) máxima**      | Ejecuta `ruff check src --select C901 --config 'lint.mccabe.max-complexity=1' --output-format concise`, el mismo barrido global de E5. Guarda el máximo, la función, la ruta, la versión de Ruff y el SHA. Para la fila de reserva y cancelación, toma los valores de sus casos de uso actuales.                                                                                                                                                                                                                                   |
| **Pruebas**          | E10a acredita **44 casos** en su commit, con 31 de caracterización y 13 unitarios. Usa ese recuento como referencia y confirma el total y los resultados en el paso de pytest del run de cierre. [E10a](https://github.com/hutsebautvictor-star/reservasalud/blob/daf57f1201faf0bf274e7110c728d4cf4f11dc84/docs/evidencias/lab2/E10a_20261203T094404Z.txt)                                                                                                                                                                         |
| **Vulnerabilidades** | Sonar informa **0 vulnerabilidades** en el código de `main`. Registra aparte el resultado de Trivy y su alcance. El check verde acredita **0 altas o críticas con corrección disponible** en `requirements.txt` bajo la configuración actual. [Medidas de Sonar](https://sonarcloud.io/api/measures/component?component=hutsebautvictor-star_reservasalud2\&branch=main\&metricKeys=vulnerabilities) · [Job Trivy](https://github.com/hutsebautvictor-star/reservasalud/actions/runs/48776416777/job/149953328715)                 |
| **Ratio de deuda**   | El análisis de `main` para `daf57f1` informa **0,0 %**, con **0 min** de deuda y **411 líneas**. Puedes preparar esos valores y confirmarlos al cerrar. Conserva el **0,3 %** de E4 en la columna de línea base. [Análisis de `main`](https://sonarcloud.io/api/project_analyses/search?project=hutsebautvictor-star_reservasalud2\&branch=main\&ps=3) · [Medidas de deuda](https://sonarcloud.io/api/measures/component?component=hutsebautvictor-star_reservasalud2\&branch=main\&metricKeys=ncloc,sqale_index,sqale_debt_ratio) |

## G0–G3 en §7

Cambia los cuatro estados a **Implantado** y actualiza las frases que todavía describen la Parte I en futuro. En cada fila, enlaza el control activo y la evidencia que acredita su resultado.

- **G0:** `.pre-commit-config.yaml` y **E12a–E12b**. Comprobé código `1` en ambos registros, por Gitleaks e import-linter respectivamente. [Índice de evidencias](https://github.com/hutsebautvictor-star/reservasalud/blob/daf57f1201faf0bf274e7110c728d4cf4f11dc84/docs/evidencias/lab2/INDICE.md)
- **G1:** nombra los tres checks de Build, Semgrep y Trivy. Enlaza **E13a–E13b** para el bloqueo y la corrección de Trivy, y **E14a** para Semgrep. En la ejecución de prueba, el único job fallido fue SAST. [Ejecución de E14a](https://github.com/hutsebautvictor-star/reservasalud/actions/runs/48778310571)
- **G2:** enlaza **E13b** y `G2 · SonarQube Cloud (Sonar way)`. Usa el log del job para acreditar la importación de `coverage.xml` y el veredicto de Sonar para acreditar el gate. [Job de Sonar en `main`](https://github.com/hutsebautvictor-star/reservasalud/actions/runs/48776416777/job/149953682522)
- **G3:** enlaza el ruleset de `main` y **E14b–E14c**. Los cuatro checks del PR de prueba estaban en verde. Tus archivos deben mostrar el rechazo de la fusión y `REVIEW_REQUIRED`. [Reglas activas de `main`](https://api.github.com/repos/hutsebautvictor-star/reservasalud/rules/branches/main) · [PR de prueba #19](https://github.com/hutsebautvictor-star/reservasalud/pull/19)

## Qué desbloquea el PR #9 y cómo leer los cuatro avisos

El **28 OK / 4 FALTA** encaja con lo que vi en `main`: la plantilla aún carece de `v0.1` y `RC-1`, solo hay dos ADR contabilizables y el verificador agrupa las evidencias ausentes en una sola línea. La fusión del #9 aporta el plan, ADR-0001 y E4–E5. **E7 no aparece en `main`**. Comprueba si conservas E7a–E7b en local y enlaza los registros disponibles. **E15 corresponde al punto de control de la release**, aunque el verificador ya la exige. [Verificador](https://github.com/hutsebautvictor-star/reservasalud/blob/daf57f1201faf0bf274e7110c728d4cf4f11dc84/scripts/verificar_lab2.sh)



Tras fusionar el #9, integra `origin/main` en `docs/plan-acs-cierre-lab2` y comprueba que el índice conserva tanto **E4–E5** como **E14a–E14c**. Completa §7 y §12, pon `version = "1.0.0"` en `pyproject.toml` como pide J.1 y vuelve a ejecutar `bash scripts/verificar_lab2.sh`. Revisa las líneas `FALTA` concretas: si solo queda E15, registra que pertenece al punto de control posterior. El PR de cierre necesita sus propios cuatro checks en verde y su propia aprobación.
