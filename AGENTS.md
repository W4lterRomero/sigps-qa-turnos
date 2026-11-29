# Reglas compartidas de QA por turnos (SIGPS)

1. **Rama QA obligatoria:** nunca ejecutes pruebas, fixes ni commits sobre `main` o `master`. Trabaja siempre en la rama QA asignada al turno (por ejemplo `qa/sprint-2-equipo`).
2. **Autoría y fechas reales:** ejecuta desde tu propia PC usando tu cuenta local de Git. Nunca manipules fechas de commits ni uses credenciales o tokens de otros compañeros.
3. **Aislamiento y datos sintéticos:** usa únicamente entornos locales aislados (Docker Compose de QA, bases temporales, cuentas y documentos sintéticos). Nunca pruebes contra producción ni guardes contraseñas o tokens en archivos o reportes.
4. **Contexto mínimo:** lee únicamente las instrucciones de tu turno (`prompts/prompt_<turno>_<usuario>.md`) y tu archivo en `tareas/<usuario>.json`. No cargues ni modifiques archivos de resultados de otros integrantes.
5. **Evidencia por caso:** guarda logs, salidas JUnit o capturas en `evidencia/<CASO_ID>/` y registra exactamente una fila por caso en `resultados/<usuario>.csv` usando los estados `APROBADA`, `FALLIDA`, `BLOQUEADA` o `PENDIENTE`.
6. **Cierre limpio:** al terminar tu bloque de casos, ejecuta `turno.py cerrar` (o `./turno.ps1 cerrar`) para actualizar el estado, consolidar la matriz y liberar el turno para el siguiente compañero.
