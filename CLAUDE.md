# Instrucciones del proyecto para asistentes IA (Antigravity, Codex, Claude Code, Junie)

## Regla Graphify First (obligatoria)

Cuando `graphify-out/graph.json` exista en este repositorio, toda pregunta o exploración sobre la estructura, scripts, flujo de turnos o relación entre casos **debe consultarse primero en Graphify**:
1. Lee `graphify-out/GRAPH_REPORT.md` y ejecuta `graphify query "<pregunta>"` (o consulta `graphify-out/graph.json` con DFS/BFS) antes de recorrer archivos con `grep` o `read_file`.
2. Abre archivos individuales solo para editar o para leer el detalle literal de un turno en `tareas/<usuario>.json`.
3. Tras cambios en `turno.py`, `tests/` o documentación estructural, reconstruye/actualiza `graphify-out/` antes de hacer `push`.

## Referencias principales

- Reglas operativas del equipo: `AGENTS.md`
- Contexto completo de repositorios, Taiga y cronología de Sprint 2: `CONTEXTO_PROYECTO.md`
- Configuración y enlaces oficiales: `config.json`
- Cola de turnos cronológica (88 casos): `estado/turnos.json`
