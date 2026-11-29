# QA por Turnos — Coordinador para el Equipo SIGPS

Sistema ligero en Python (sin dependencias externas) para coordinar los **88 turnos individuales cronológicos (`QA-01` a `QA-88`)** de Sprint 2 entre los 6 integrantes activos desde su propia PC, usando su propia cuenta de Git y su propio asistente IA (Antigravity, Codex, Claude Code o Junie).

## Regla Graphify First
Antes de explorar carpetas o buscar en múltiples archivos:
1. Lee [graphify-out/GRAPH_REPORT.md](graphify-out/GRAPH_REPORT.md) y consulta `graphify query "<pregunta>"` (o [graphify-out/graph.json](graphify-out/graph.json)).
2. Sigue las reglas comunes en [AGENTS.md](AGENTS.md) / [CLAUDE.md](CLAUDE.md) y el mapa de arquitectura y cronología en [CONTEXTO_PROYECTO.md](CONTEXTO_PROYECTO.md).

## Integrantes y carga en Taiga (88 turnos individuales)
- `walter` (Walter Bryan Romero Hernández): `QA-01`–`QA-15` (`QA-INT-01..15` en `sigps-app`) + 10 `SCRUM-00..09`
- `aparicio` (Cesar Aparicio): `QA-16`–`QA-30` (`QA-INT-16..30` en `sigps-app`) + 2 `TECH`
- `gerson` (Gerson Mauricio Alegria Caballero): `QA-31`–`QA-35`, `QA-48`–`QA-51`, `QA-67`–`QA-68` (11 casos) + 2 `DOC`
- `juan` (Juan Sandoval): `QA-36`–`QA-47` (`QA-COO-01..12` en `sigps-admin-portal`) + 6 `QA-COORD`
- `cesar` (cesar alexander Garay Ortez): `QA-52`–`QA-66` (`QA-ALU-01..15` en `sigps-student-portal`) + 2 `TECH`
- `pedro` (Pedro): `QA-69`–`QA-88` (`QA-INTG-01..08`, `QA-ACC-01..05`, `QA-NF-01..07`) + 5 `QA-PLAN`

## Configuración local por PC (sin subir credenciales)
1. **GitHub:** `gh auth login` y `git config --global user.name` / `user.email`.
2. **Google Drive / Docs / Sheets:** inicia sesión OAuth con tu cuenta de Google en el conector de tu IA sobre la carpeta compartida del equipo.
3. **Taiga:** inicia sesión en `https://taiga.mixgyt.com` en el navegador.
4. **Rutas locales (opcional):** copia `.env.example` como `.env.local` (ignorado por Git) y completa `SIGPS_APP_DIR`, `SIGPS_ADMIN_PORTAL_DIR` y `SIGPS_STUDENT_PORTAL_DIR`.

## Flujo de turnos en consola (`QA-01` a `QA-88`)
1. **Activar presencia (todos al iniciar):**
   ```powershell
   .\turno.ps1 activar --usuario walter --commit --push
   ```
2. **Abrir el panel interactivo en consola (funciona en PowerShell, CMD, Git Bash e IDE):**
   ```powershell
   .\turno.ps1 panel --usuario walter --repo-dir C:\ruta\a\sigps-app --sync --beep
   ```
   Escribe el comando (letra o palabra) y pulsa **Enter**:
   - **`i` / `iniciar`**: Inicia tu turno (o reenvía el prompt si ya está en progreso), prepara la rama QA, copia el prompt y lanza automáticamente `IA_CMD` o la IA local detectada (`codex`/`claude`/`gemini`).
   - **`f` / `forzar`**: Inicia tu turno **sin esperar** a que todos los compañeros estén activos (y envía a la IA local; si ya está activo, lo reenvía).
   - **`e` / `enviar` / `ia`**: Reenvía tu turno activo actual a tu IA local.
   - **`c` / `cerrar`**: Cierra el turno activo, consolida resultados y pasa al siguiente compañero.
   - **`a` / `activar`**: Activa y sube tu presencia (`[ON]`).
   - **`p` / `prompt`**: Copia de nuevo el prompt del turno al portapapeles.
   - **`r` / `Enter`**: Sincroniza con GitHub | **`q` / `salir`**: Sale del panel.
   *(Modo pasivo auto-refrescado: agrega `--monitor`. Para una sola impresión rápida: `.\turno.ps1 panel --una-vez`.)*
3. **Esperar turno automáticamente en consola:**
   ```powershell
   .\turno.ps1 esperar --usuario aparicio --sync --intervalo 15
   ```
4. **Iniciar el turno (asegura rama QA y genera prompt compacto para ese caso):**
   ```powershell
   .\turno.ps1 iniciar --usuario walter --repo-dir C:\ruta\a\sigps-app --sync --commit --push
   ```
5. **Ejecutar con tu IA local** usando `prompts/prompt_<TURNO>_<USUARIO>.md`, guardar evidencias en `evidencia/<CASO_ID>/` y registrar la fila con `version` (`v1`/`v2`) en `resultados/<usuario>.csv`.
6. **Cerrar turno, consolidar y pasar al siguiente compañero:**
   ```powershell
   .\turno.ps1 cerrar --usuario walter --repo-dir C:\ruta\a\sigps-app --estado completado --nota "Caso ejecutado" --commit --push
   ```

## Orden cronológico de los 88 turnos (`QA-01` a `QA-88`)
Ver detalle completo y dependencias en [CONTEXTO_PROYECTO.md](CONTEXTO_PROYECTO.md) y [estado/turnos.json](estado/turnos.json):
- `QA-01`–`QA-08` (`walter`, `sigps-app`): `QA-INT-01..08`
- `QA-09`–`QA-15` (`walter`, `sigps-app`): `QA-INT-09..15`
- `QA-16`–`QA-25` (`aparicio`, `sigps-app`): `QA-INT-16..25`
- `QA-26`–`QA-30` (`aparicio`, `sigps-app`): `QA-INT-26..30`
- `QA-31`–`QA-35` (`gerson`, `sigps-app`): `QA-INT-31..35`
- `QA-36`–`QA-47` (`juan`, `sigps-admin-portal`): `QA-COO-01..12`
- `QA-48`–`QA-51` (`gerson`, `sigps-admin-portal`): `QA-COO-13..16`
- `QA-52`–`QA-66` (`cesar`, `sigps-student-portal`): `QA-ALU-01..15`
- `QA-67`–`QA-68` (`gerson`, `sigps-student-portal`): `QA-ALU-16..17`
- `QA-69`–`QA-82` (`pedro`, `sigps-app`): `QA-INTG-01..04,06,08`, `QA-ACC-01..03`, `QA-NF-01..03,06..07`
- `QA-83`–`QA-84` (`pedro`, `sigps-admin-portal`): `QA-INTG-05`, `QA-ACC-04`
- `QA-85`–`QA-88` (`pedro`, `sigps-student-portal`): `QA-INTG-07`, `QA-ACC-05`, `QA-NF-04..05`
