# Graph Report - C:\Users\RYZEN 7\Desktop\DSI2\qa-turnos  (2026-11-29)

## Corpus Check
- Corpus is ~13,092 words - fits in a single context window. You may not need a graph.

## Summary
- 109 nodes · 277 edges · 7 communities
- Extraction: 98% EXTRACTED · 2% INFERRED · 0% AMBIGUOUS · INFERRED: 6 edges (avg confidence: 0.93)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- [[_COMMUNITY_Comandos y Orquestacion de Turnos|Comandos y Orquestacion de Turnos]]
- [[_COMMUNITY_Operaciones Git y Proteccion de Ramas|Operaciones Git y Proteccion de Ramas]]
- [[_COMMUNITY_Contexto SIGPS Sprint 2 y Reglas|Contexto SIGPS Sprint 2 y Reglas]]
- [[_COMMUNITY_Configuracion CLI y Estado|Configuracion CLI y Estado]]
- [[_COMMUNITY_Suite de Pruebas Automatizadas|Suite de Pruebas Automatizadas]]
- [[_COMMUNITY_Control de Presencia y Fechas|Control de Presencia y Fechas]]

## God Nodes (most connected - your core abstractions)
1. `cmd_iniciar()` - 19 edges
2. `cmd_cerrar()` - 18 edges
3. `TurnoError` - 14 edges
4. `run_git()` - 13 edges
5. `sync_repo()` - 12 edges
6. `load_config()` - 12 edges
7. `update_presence()` - 12 edges
8. `commit_and_push()` - 11 edges
9. `read_team_presence()` - 11 edges
10. `consolidate_results()` - 11 edges

## Surprising Connections (you probably didn't know these)
- `load_env_local()` --implements--> `Credenciales locales sin subir a GitHub`  [INFERRED]
  turno.py → CONTEXTO_PROYECTO.md
- `prepare_project_branch()` --implements--> `Proteccion de rama main y master`  [INFERRED]
  turno.py → AGENTS.md
- `build_compact_prompt()` --references--> `Regla Graphify First`  [INFERRED]
  turno.py → AGENTS.md
- `consolidate_results()` --conceptually_related_to--> `Consolidacion matriz_maestra.csv y resumen_equipo.md`  [INFERRED]
  turno.py → reportes/resumen_equipo.md
- `Proteccion de rama main y master` --conceptually_related_to--> `Repositorio SIGPS-FMO-UES/sigps-app`  [INFERRED]
  AGENTS.md → CONTEXTO_PROYECTO.md

## Import Cycles
- 1-file cycle: `turno.py -> turno.py`

## Hyperedges (group relationships)
- **Ecosistema de ejecucion QA por turnos Sprint 2** — contexto_proyecto_taiga_sprint2, contexto_proyecto_orden_cronologico_turnos, readme_flujo_cli_turnos, reportes_resumen_equipo_matriz_consolidada [EXTRACTED 1.00]
- **Tres repositorios objetivo SIGPS** — contexto_proyecto_sigps_app, contexto_proyecto_sigps_admin_portal, contexto_proyecto_sigps_student_portal [EXTRACTED 1.00]

## Communities (7 total, 0 thin omitted)

### Community 0 - "Comandos y Orquestacion de Turnos"
Cohesion: 0.15
Nodes (27): Any, Namespace, build_compact_prompt(), cmd_activar(), cmd_cerrar(), cmd_consolidar(), cmd_esperar(), cmd_iniciar() (+19 more)

### Community 1 - "Operaciones Git y Proteccion de Ramas"
Cohesion: 0.14
Nodes (24): CompletedProcess, RuntimeError, commit_and_push(), current_branch(), current_sha(), git_actor_identity(), has_origin_remote(), is_git_repo() (+16 more)

### Community 2 - "Contexto SIGPS Sprint 2 y Reglas"
Cohesion: 0.12
Nodes (17): Aislamiento Docker y datos sinteticos, Proteccion de rama main y master, Regla Graphify First, Guia para Antigravity Codex Claude y Junie, Bloqueo aclaracion ALU-HU-12, Condicion aprobacion PO ALU-HU-13, Condicion plantilla oficial MINED (INT-HU-28), Orden cronologico QA-01 a QA-12 (+9 more)

### Community 3 - "Configuracion CLI y Estado"
Cohesion: 0.20
Nodes (14): ArgumentParser, build_parser(), cmd_status(), configure_stdio(), load_env_local(), load_turnos(), main(), print_status() (+6 more)

### Community 4 - "Suite de Pruebas Automatizadas"
Cohesion: 0.26
Nodes (3): _git(), Path, TurnoCliTests

### Community 5 - "Control de Presencia y Fechas"
Cohesion: 0.27
Nodes (11): datetime, missing_active_members(), now_local(), parse_iso(), presence_path(), Devuelve la ruta del archivo de presencia individual de un integrante., Evalúa la presencia actual de cada integrante contra presencia_ttl_minutos., Devuelve los integrantes que no están activos dentro del TTL. (+3 more)

## Knowledge Gaps
- **4 isolated node(s):** `CompletedProcess`, `ArgumentParser`, `Aislamiento Docker y datos sinteticos`, `Repositorio SIGPS-FMO-UES/sigps-admin-portal`
  These have ≤1 connection - possible missing edges or undocumented components.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Path` connect `Configuracion CLI y Estado` to `Comandos y Orquestacion de Turnos`, `Operaciones Git y Proteccion de Ramas`, `Contexto SIGPS Sprint 2 y Reglas`, `Control de Presencia y Fechas`?**
  _High betweenness centrality (0.134) - this node is a cross-community bridge._
- **Why does `prepare_project_branch()` connect `Operaciones Git y Proteccion de Ramas` to `Comandos y Orquestacion de Turnos`, `Contexto SIGPS Sprint 2 y Reglas`, `Configuracion CLI y Estado`, `Control de Presencia y Fechas`?**
  _High betweenness centrality (0.100) - this node is a cross-community bridge._
- **Why does `consolidate_results()` connect `Contexto SIGPS Sprint 2 y Reglas` to `Comandos y Orquestacion de Turnos`, `Operaciones Git y Proteccion de Ramas`, `Configuracion CLI y Estado`, `Control de Presencia y Fechas`?**
  _High betweenness centrality (0.078) - this node is a cross-community bridge._
- **What connects `CompletedProcess`, `ArgumentParser`, `Carga variables locales desde .env.local sin sobrescribir ni imprimir valores.` to the rest of the system?**
  _38 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Operaciones Git y Proteccion de Ramas` be split into smaller, more focused modules?**
  _Cohesion score 0.14130434782608695 - nodes in this community are weakly interconnected._
- **Should `Contexto SIGPS Sprint 2 y Reglas` be split into smaller, more focused modules?**
  _Cohesion score 0.125 - nodes in this community are weakly interconnected._