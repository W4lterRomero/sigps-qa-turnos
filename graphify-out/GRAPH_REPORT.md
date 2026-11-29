# Graph Report - C:\Users\RYZEN 7\Desktop\DSI2\qa-turnos  (2026-11-29)

## Corpus Check
- Corpus is ~18,561 words - fits in a single context window. You may not need a graph.

## Summary
- 115 nodes · 305 edges · 7 communities
- Extraction: 98% EXTRACTED · 2% INFERRED · 0% AMBIGUOUS · INFERRED: 7 edges (avg confidence: 0.94)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- [[_COMMUNITY_Comandos y Orquestacion de Turnos|Comandos y Orquestacion de Turnos]]
- [[_COMMUNITY_Operaciones Git y Proteccion de Ramas|Operaciones Git y Proteccion de Ramas]]
- [[_COMMUNITY_Comunidad 2|Comunidad 2]]
- [[_COMMUNITY_Panel en Vivo y Estado CLI|Panel en Vivo y Estado CLI]]
- [[_COMMUNITY_Contexto SIGPS Sprint 2 y Reglas|Contexto SIGPS Sprint 2 y Reglas]]
- [[_COMMUNITY_Suite de Pruebas Automatizadas|Suite de Pruebas Automatizadas]]

## God Nodes (most connected - your core abstractions)
1. `cmd_iniciar()` - 19 edges
2. `cmd_cerrar()` - 18 edges
3. `TurnoError` - 14 edges
4. `run_git()` - 13 edges
5. `sync_repo()` - 13 edges
6. `load_config()` - 13 edges
7. `update_presence()` - 13 edges
8. `read_team_presence()` - 12 edges
9. `load_turnos()` - 12 edges
10. `render_panel()` - 12 edges

## Surprising Connections (you probably didn't know these)
- `load_env_local()` --implements--> `Credenciales locales sin subir a GitHub`  [INFERRED]
  turno.py → CONTEXTO_PROYECTO.md
- `consolidate_results()` --conceptually_related_to--> `Consolidacion matriz_maestra.csv y resumen_equipo.md`  [INFERRED]
  turno.py → reportes/resumen_equipo.md
- `prepare_project_branch()` --implements--> `Proteccion de rama main y master`  [INFERRED]
  turno.py → AGENTS.md
- `build_compact_prompt()` --references--> `Regla Graphify First`  [INFERRED]
  turno.py → AGENTS.md
- `cmd_panel()` --implements--> `Flujo operativo CLI turno.py panel y turno.ps1`  [INFERRED]
  turno.py → README.md

## Import Cycles
- 1-file cycle: `turno.py -> turno.py`

## Hyperedges (group relationships)
- **Ecosistema de ejecucion QA por turnos Sprint 2** — contexto_proyecto_taiga_sprint2, contexto_proyecto_orden_cronologico_turnos, readme_flujo_cli_turnos, reportes_resumen_equipo_matriz_consolidada [EXTRACTED 1.00]
- **Tres repositorios objetivo SIGPS** — contexto_proyecto_sigps_app, contexto_proyecto_sigps_admin_portal, contexto_proyecto_sigps_student_portal [EXTRACTED 1.00]

## Communities (7 total, 0 thin omitted)

### Community 0 - "Comandos y Orquestacion de Turnos"
Cohesion: 0.17
Nodes (28): Namespace, cmd_activar(), cmd_cerrar(), cmd_consolidar(), cmd_esperar(), cmd_iniciar(), cmd_status(), commit_and_push() (+20 more)

### Community 1 - "Operaciones Git y Proteccion de Ramas"
Cohesion: 0.16
Nodes (20): CompletedProcess, RuntimeError, current_branch(), current_sha(), has_origin_remote(), is_git_repo(), prepare_project_branch(), Ejecuta un comando git dentro de repo_dir. (+12 more)

### Community 2 - "Comunidad 2"
Cohesion: 0.16
Nodes (18): ArgumentParser, datetime, build_parser(), configure_stdio(), load_env_local(), main(), missing_active_members(), now_local() (+10 more)

### Community 3 - "Panel en Vivo y Estado CLI"
Cohesion: 0.21
Nodes (17): Any, build_compact_prompt(), cmd_panel(), find_active_turn(), find_next_pending_turn(), load_turnos(), print_status(), Carga estado/turnos.json. (+9 more)

### Community 4 - "Contexto SIGPS Sprint 2 y Reglas"
Cohesion: 0.14
Nodes (15): Aislamiento Docker y datos sinteticos, Proteccion de rama main y master, Regla Graphify First, Guia para Antigravity Codex Claude y Junie, Bloqueo aclaracion ALU-HU-12, Condicion aprobacion PO ALU-HU-13, Condicion plantilla oficial MINED (INT-HU-28), Orden cronologico QA-01 a QA-88 (+7 more)

### Community 5 - "Suite de Pruebas Automatizadas"
Cohesion: 0.24
Nodes (3): _git(), Path, TurnoCliTests

## Knowledge Gaps
- **4 isolated node(s):** `CompletedProcess`, `ArgumentParser`, `Aislamiento Docker y datos sinteticos`, `Repositorio SIGPS-FMO-UES/sigps-admin-portal`
  These have ≤1 connection - possible missing edges or undocumented components.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Path` connect `Comandos y Orquestacion de Turnos` to `Operaciones Git y Proteccion de Ramas`, `Comunidad 2`, `Panel en Vivo y Estado CLI`?**
  _High betweenness centrality (0.129) - this node is a cross-community bridge._
- **Why does `prepare_project_branch()` connect `Operaciones Git y Proteccion de Ramas` to `Comandos y Orquestacion de Turnos`, `Comunidad 2`, `Contexto SIGPS Sprint 2 y Reglas`?**
  _High betweenness centrality (0.086) - this node is a cross-community bridge._
- **What connects `CompletedProcess`, `ArgumentParser`, `Carga variables locales desde .env.local sin sobrescribir ni imprimir valores.` to the rest of the system?**
  _40 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Contexto SIGPS Sprint 2 y Reglas` be split into smaller, more focused modules?**
  _Cohesion score 0.14285714285714285 - nodes in this community are weakly interconnected._