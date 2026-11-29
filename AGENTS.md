# Reglas compartidas de QA por turnos (SIGPS)

## Regla Graphify First (obligatoria)

Antes de buscar archivos con `grep`/`rg` o leer múltiples archivos de código o documentación:
1. Lee primero `graphify-out/GRAPH_REPORT.md` para ubicarte en la arquitectura, nodos centrales y comunidades del repositorio.
2. Consulta el grafo existente antes de abrir archivos individuales (`graphify query "<pregunta>"` o consultando `graphify-out/graph.json`).
3. Abre archivos fuente únicamente cuando necesites editar código/CSV o leer el criterio literal de un caso asignado en `tareas/<usuario>.json`.
4. Si modificas scripts Python o documentación estructural, actualiza el grafo con Graphify antes de hacer `push`.

## Reglas operativas de QA

1. **Rama QA obligatoria:** nunca ejecutes pruebas, fixes ni commits sobre `main` o `master` en los repositorios del sistema (`sigps-app`, `sigps-admin-portal`, `sigps-student-portal`). Trabaja siempre en la rama QA asignada al turno (`qa/sprint-2-equipo`).
2. **Autoría y fechas reales:** ejecuta desde tu propia PC usando tu cuenta local de Git. Nunca manipules fechas de commits ni uses credenciales o tokens de otros compañeros.
3. **Aislamiento y datos sintéticos:** usa únicamente entornos locales aislados (Docker Compose de QA en `127.0.0.1`, bases temporales, cuentas y documentos sintéticos). Nunca pruebes contra producción ni guardes contraseñas o tokens en archivos o reportes.
4. **Contexto mínimo:** lee únicamente las instrucciones de tu turno (`prompts/prompt_<turno>_<usuario>.md`), `CONTEXTO_PROYECTO.md` y tu archivo en `tareas/<usuario>.json`. No modifiques archivos de resultados de otros integrantes.
5. **Evidencia por caso:** guarda logs, salidas JUnit o capturas en `evidencia/<CASO_ID>/` y registra exactamente una fila por caso y versión (`v1` o `v2`) en `resultados/<usuario>.csv` usando `APROBADA`, `FALLIDA`, `BLOQUEADA` o `PENDIENTE`.
6. **Cierre limpio:** al terminar tu bloque de casos, ejecuta `turno.py cerrar` (o `./turno.ps1 cerrar`) para actualizar el estado, consolidar la matriz y liberar el turno para el siguiente compañero.
