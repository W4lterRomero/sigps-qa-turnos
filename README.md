# QA por Turnos — Coordinador para el Equipo SIGPS

Sistema ligero en Python (sin dependencias externas) para coordinar las **88 pruebas QA de Sprint 2** entre los 6 integrantes activos desde su propia PC, usando su propia cuenta de Git y su propio asistente IA (Antigravity, Codex, Claude Code o Junie).

## Regla Graphify First
Antes de explorar carpetas o buscar en múltiples archivos:
1. Lee [graphify-out/GRAPH_REPORT.md](graphify-out/GRAPH_REPORT.md) y consulta `graphify query "<pregunta>"` (o [graphify-out/graph.json](graphify-out/graph.json)).
2. Sigue las reglas comunes en [AGENTS.md](AGENTS.md) / [CLAUDE.md](CLAUDE.md) y el mapa de arquitectura y cronología en [CONTEXTO_PROYECTO.md](CONTEXTO_PROYECTO.md).

## Integrantes y carga en Taiga (88 casos)
- `walter` (Walter Bryan Romero Hernández): 15 casos (`QA-INT-01..15` en `sigps-app`) + 10 `SCRUM-00..09`
- `aparicio` (Cesar Aparicio): 15 casos (`QA-INT-16..30` en `sigps-app`) + 2 `TECH`
- `juan` (Juan Sandoval): 12 casos (`QA-COO-01..12` en `sigps-admin-portal`) + 6 `QA-COORD`
- `cesar` (cesar alexander Garay Ortez): 15 casos (`QA-ALU-01..15` en `sigps-student-portal`) + 2 `TECH`
- `gerson` (Gerson Mauricio Alegria Caballero): 11 casos (`QA-INT-31..35`, `QA-COO-13..16`, `QA-ALU-16..17`) + 2 `DOC`
- `pedro` (Pedro): 20 casos (`QA-INTG-01..08`, `QA-ACC-01..05`, `QA-NF-01..07`) + 5 `QA-PLAN`

## Configuración local por PC (sin subir credenciales)
1. **GitHub:** `gh auth login` y `git config --global user.name` / `user.email`.
2. **Google Drive / Docs / Sheets:** inicia sesión OAuth con tu cuenta de Google en el conector de tu IA sobre la carpeta compartida del equipo.
3. **Taiga:** inicia sesión en `https://taiga.mixgyt.com` en el navegador.
4. **Rutas locales (opcional):** copia `.env.example` como `.env.local` (ignorado por Git) y completa `SIGPS_APP_DIR`, `SIGPS_ADMIN_PORTAL_DIR` y `SIGPS_STUDENT_PORTAL_DIR`.

## Flujo de turnos en consola (`QA-01` a `QA-12`)
1. **Activar presencia (todos al iniciar):**
   ```powershell
   .\turno.ps1 activar --usuario walter --commit --push
   ```
2. **Ver estado o esperar turno:**
   ```powershell
   .\turno.ps1 status --sync
   .\turno.ps1 esperar --usuario aparicio --sync --intervalo 15
   ```
3. **Iniciar el turno (asegura rama QA y genera prompt compacto):**
   ```powershell
   .\turno.ps1 iniciar --usuario walter --repo-dir C:\ruta\a\sigps-app --sync --commit --push
   ```
4. **Ejecutar con tu IA local** usando `prompts/prompt_<TURNO>_<USUARIO>.md`, guardar evidencias en `evidencia/<CASO_ID>/` y registrar filas con `version` (`v1`/`v2`) en `resultados/<usuario>.csv`.
5. **Cerrar turno, consolidar y pasar al siguiente compañero:**
   ```powershell
   .\turno.ps1 cerrar --usuario walter --repo-dir C:\ruta\a\sigps-app --estado completado --nota "Bloque ejecutado" --commit --push
   ```

## Orden cronológico de los 12 turnos
Ver detalle completo y dependencias en [CONTEXTO_PROYECTO.md](CONTEXTO_PROYECTO.md) y [estado/turnos.json](estado/turnos.json):
- `QA-01` (`walter`, `sigps-app`): `QA-INT-01..08`
- `QA-02` (`walter`, `sigps-app`): `QA-INT-09..15`
- `QA-03` (`aparicio`, `sigps-app`): `QA-INT-16..25`
- `QA-04` (`aparicio`, `sigps-app`): `QA-INT-26..30`
- `QA-05` (`gerson`, `sigps-app`): `QA-INT-31..35`
- `QA-06` (`juan`, `sigps-admin-portal`): `QA-COO-01..12`
- `QA-07` (`gerson`, `sigps-admin-portal`): `QA-COO-13..16`
- `QA-08` (`cesar`, `sigps-student-portal`): `QA-ALU-01..15`
- `QA-09` (`gerson`, `sigps-student-portal`): `QA-ALU-16..17`
- `QA-10` (`pedro`, `sigps-app`): `QA-INTG-01..04,06,08`, `QA-ACC-01..03`, `QA-NF-01..03,06..07`
- `QA-11` (`pedro`, `sigps-admin-portal`): `QA-INTG-05`, `QA-ACC-04`
- `QA-12` (`pedro`, `sigps-student-portal`): `QA-INTG-07`, `QA-ACC-05`, `QA-NF-04..05`
