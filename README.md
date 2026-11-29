# QA por Turnos — Coordinador para el Equipo SIGPS

Sistema ligero en Python (sin dependencias externas) para coordinar las pruebas QA entre todos los integrantes desde su propia PC, usando su propia cuenta de Git y su propia IA local.

## Qué resuelve
- **Sin archivos gigantes de contexto:** al iniciar un turno se genera un prompt compacto (`prompts/prompt_<TURNO>_<USUARIO>.md`) que contiene únicamente las reglas comunes ([AGENTS.md](AGENTS.md)) y los casos del turno actual desde `tareas/<usuario>.json`.
- **Cero conflictos en resultados y presencia:** cada integrante escribe únicamente en su archivo `estado/presencia/<usuario>.json` y `resultados/<usuario>.csv`.
- **Rama QA obligatoria en cada proyecto:** `iniciar` y `cerrar` validan que el repositorio de proyecto (`sigps-app`, `sigps-admin-portal`, `sigps-student-portal`) esté en su rama QA dedicada y bloquean cualquier operación sobre `main` o `master`.
- **Todos activos:** por defecto (`exigir_todos_activos: true` en [config.json](config.json)), exige que todos los integrantes del equipo hayan reportado presencia dentro del TTL configurado antes de iniciar un turno.

## Flujo paso a paso en cada PC

1. **Cada integrante configura su Git local (una vez):**
   ```bash
   git config user.name "Tu Nombre"
   git config user.email "tu-correo@ejemplo.com"
   ```

2. **Todos activan su presencia en consola:**
   ```powershell
   .\turno.ps1 activar --usuario walter --commit --push
   ```
   *(En Linux/macOS o Python directo: `python turno.py activar --usuario walter --commit --push`)*

3. **Revisar la cola o esperar turno:**
   ```powershell
   .\turno.ps1 status --sync
   .\turno.ps1 esperar --usuario juan --sync --intervalo 15
   ```

4. **Quien tiene el turno lo inicia (apuntando al repo del proyecto en su PC):**
   ```powershell
   .\turno.ps1 iniciar --usuario walter --repo-dir C:\ruta\a\sigps-app --sync --commit --push
   ```
   Esto:
   - Verifica que todos los compañeros estén activos.
   - Cambia o crea la rama QA (`qa/sprint-2-equipo`) en el repositorio del proyecto.
   - Genera el prompt compacto en `prompts/prompt_T-01_walter.md`.

5. **Ejecutar las pruebas con la IA local:**
   - Pasa el contenido de `prompts/prompt_T-01_walter.md` a tu IA local.
   - Guarda evidencias (JUnit, logs, capturas) en `evidencia/<CASO_ID>/`.
   - Registra tus resultados en `resultados/<usuario>.csv`.

6. **Cerrar turno, consolidar y pasar al siguiente compañero:**
   ```powershell
   .\turno.ps1 cerrar --usuario walter --repo-dir C:\ruta\a\sigps-app --estado completado --nota "Bloque 1 ejecutado" --commit --push
   ```
   Esto valida que sigues en la rama QA, registra el SHA real, actualiza `reportes/matriz_maestra.csv` y `reportes/resumen_equipo.md`, y libera el siguiente turno.

## Opciones útiles
- **Omitir validación de equipo completo (emergencias o pruebas):** agrega `--omitir-presencia` a `iniciar` o `esperar`.
- **Variables de entorno por proyecto:** en vez de pasar `--repo-dir` cada vez, puedes definir `SIGPS_APP_DIR`, `SIGPS_ADMIN_PORTAL_DIR` o `SIGPS_STUDENT_PORTAL_DIR`.
- **Consolidar manualmente en cualquier momento:** `python turno.py consolidar`.
