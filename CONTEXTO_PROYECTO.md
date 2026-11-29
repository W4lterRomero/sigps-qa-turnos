# Contexto completo del proyecto SIGPS — Sprint 2 (Diseño de Sistemas II)

## 1. Arquitectura y repositorios oficiales

| Sistema | Repositorio GitHub | Stack técnico | SHA `main` verificado (27/11/2026) | Puerto QA sugerido |
|---|---|---|---|---:|
| **Sistema 1 — SIGPS (UPS)** | `https://github.com/SIGPS-FMO-UES/sigps-app` | Laravel 13, PHP 8.4-FPM, PostgreSQL 16, Tailwind CSS, Docker Compose | `2e11aa74f75f1666f27a93bc5f00387bb139c47d` | `127.0.0.1:18080` |
| **Sistema 2 — Portal de Coordinadores** | `https://github.com/SIGPS-FMO-UES/sigps-admin-portal` | Laravel 13.38, PHP 8.4, PostgreSQL 16.15, Node 20 LTS, Vite 8.3.4 | `9b7f90cb7e68d46d2113524d83cb96c4bd128c74` | `127.0.0.1:18081` |
| **Sistema 3 — Portal Estudiantil** | `https://github.com/SIGPS-FMO-UES/sigps-student-portal` | Sitio público estático autónomo (HTML/CSS/JS sin login, sin BD, sin carga de archivos) + Node `npm test` | `898d03e83d03ef80ebc98c5053637537992632d7` | `127.0.0.1:18082` |

> **Nota sobre versiones V1 y V2:** Los 88 casos del catálogo exigen ejecución en **V1** y **V2** (dos filas separadas en la matriz, sin sobrescribir V1). Antes de iniciar la cola, el equipo debe acordar qué SHA real corresponde a V1 y cuál a V2 en cada repositorio; no se debe inferir ni inventar un commit como V1/V2.

---

## 2. Tableros Taiga — Sprint 2 (`2026-11-11` a `2026-11-25`, entrega `2026-11-29`)

| Proyecto Taiga | URL del tablero Sprint 2 | Puntos | Tareas abiertas | Casos QA catálogo |
|---|---|---:|---:|---:|
| **Proyección Social** | `https://taiga.mixgyt.com/project/proyeccion-social/taskboard/sprint-2-1` | 52 | 121 (49 QA + 27 coord/Scrum/Tech/Doc + 45 PBI) | 49 |
| **Portal de coordinadores** | `https://taiga.mixgyt.com/project/portal-de-coordinadores/taskboard/sprint-2-2` | 6 | 28 (18 QA + 10 subtareas) | 18 |
| **Portal estudiantil** | `https://taiga.mixgyt.com/project/portal-estudiantil/taskboard/sprint-2` | 15 | 37 (21 QA + 16 subtareas) | 21 |
| **Total** | | **73** | **186** | **88** |

---

## 3. Integrantes activos y carga asignada (88 casos QA + 27 coordinación)

| Usuario CLI | Nombre en Taiga | Username Taiga | Rol | Casos QA asignados | Tareas de coordinación |
|---|---|---|---|---:|---|
| `walter` | Walter Bryan Romero Hernández | `Walter` | Scrum Master | **15** (`QA-INT-01..15`) | `SCRUM-00` a `SCRUM-09` (10) |
| `aparicio` | Cesar Aparicio | `AparicioAp` | Back | **15** (`QA-INT-16..30`) | `TECH-APARICIO-01..02` (2) |
| `juan` | Juan Sandoval | `juansp` | Doc / Analista | **12** (`QA-COO-01..12`) | `QA-COORD-01` a `QA-COORD-06` (6) |
| `cesar` | cesar alexander Garay Ortez | `cesar` | Front | **15** (`QA-ALU-01..15`) | `TECH-CESAR-01..02` (2) |
| `gerson` | Gerson Mauricio Alegria Caballero | `Gerson` | Doc | **11** (`QA-INT-31..35`, `QA-COO-13..16`, `QA-ALU-16..17`) | `DOC-GERSON-01..02` (2) |
| `pedro` | Pedro | `Pedro` | QA | **20** (`QA-INTG-01..08`, `QA-ACC-01..05`, `QA-NF-01..07`) | `QA-PLAN-01` a `QA-PLAN-05` (5) |

---

## 4. Orden cronológico real de los 88 turnos individuales (`QA-01` a `QA-88`, agrupados en 12 bloques/etapas)

1. **`QA-01`–`QA-08` (`walter` | `sigps-app` | `1-nucleo-ups`) — `QA-INT-01`..`08`:** Autenticación, roles, consulta/filtros de estudiantes (`INT-HU-03`, ref. 18/11), alta/asociación/edición de proyectos y vencimientos. Prerrequisito funcional de todo el flujo.
2. **`QA-09`–`QA-15` (`walter` | `sigps-app` | `2-ciclo-vida-memoria`) — `QA-INT-09`..`15`:** Inscripción → Anteproyecto → 50 % → Memoria final (`INT-HU-12`, ref. 12/11) → Historial, retiro y cancelación.
3. **`QA-16`–`QA-25` (`aparicio` | `sigps-app` | `3-plazos-expediente-estadisticas`) — `QA-INT-16`..`25`:** Ampliación de plazo (`INT-HU-16`, 16/11), prórrogas (`INT-HU-17`, 16/11), expediente y memoria (`INT-HU-19`, 17/11), áreas, certificaciones, estadísticas (`INT-HU-24`, 20/11) y plantillas.
4. **`QA-26`–`QA-30` (`aparicio` | `sigps-app` | `4-regresion-casos-negativos`) — `QA-INT-26`..`30`:** Archivos inválidos/reintentos de memoria, aislamiento entre expedientes, pantallas simplificadas (`INT-HU-26`, 17/11) y permisos excepcionales.
5. **`QA-31`–`QA-35` (`gerson` | `sigps-app` | `5-sidebar-mined-api`) — `QA-INT-31`..`35`:** Sidebar UPS (`INT-HU-27`, 12/11), exportación MINED (`INT-HU-28`, 20/11) y contratos API (`INT-HT-02`, 20/11).
6. **`QA-36`–`QA-47` (`juan` | `sigps-admin-portal` | `6-portal-coordinadores`) — `QA-COO-01`..`12`:** Login, roles, asignación/reasignación de tutor, bandejas y flujo de aprobación multinivel tutor → coordinador → UPS (`#94`, ref. 23/11).
7. **`QA-48`–`QA-51` (`gerson` | `sigps-admin-portal` | `6-portal-coordinadores-ext`) — `QA-COO-13`..`16`:** Rechazos con observación, reasignación en revisión, seguridad por URL directa y checklist/capturas (`#93`, ref. 18/11).
8. **`QA-52`–`QA-66` (`cesar` | `sigps-student-portal` | `7-portal-estudiantil`) — `QA-ALU-01`..`15`:** Acceso público sin login, navegación por anclas, catálogo F1–F8 (`ALU-HU-03`, 19/11), checklist local, números/comunicaciones (`ALU-HU-12`, 16/11), conexión condicional UPS (`ALU-HU-13`, 20/11) y responsive 360px.
9. **`QA-67`–`QA-68` (`gerson` | `sigps-student-portal` | `7-portal-estudiantil-ext`) — `QA-ALU-16`..`17`:** Impresión/PDF de formatos y checklist, y documentación de interfaces (`ALU-HT-01`, 19/11).
10. **`QA-69`–`QA-82` (`pedro` | `sigps-app` | `8-integracion-aceptacion-nf-ups`) — `QA-INTG-01..04, 06, 08`, `QA-ACC-01..03`, `QA-NF-01..03, 06..07`:** Integración E2E del ciclo completo, aceptación de negocio y seguridad/rendimiento/concurrencia/resiliencia/despliegue en UPS.
11. **`QA-83`–`QA-84` (`pedro` | `sigps-admin-portal` | `9-integracion-aceptacion-coo`) — `QA-INTG-05`, `QA-ACC-04`:** Flujo integrado y aceptación tutor → coordinador → UPS.
12. **`QA-85`–`QA-88` (`pedro` | `sigps-student-portal` | `10-integracion-aceptacion-nf-alu`) — `QA-INTG-07`, `QA-ACC-05`, `QA-NF-04..05`:** Conexión condicional portal público, prueba de aceptación de estudiante, compatibilidad entre navegadores y accesibilidad (zoom 200 %, teclado).

### Condiciones explícitas registradas en Taiga
- **`INT-HU-28` (`QA-INT-32`, `QA-INT-33`, `QA-INT-34`, `QA-INTG-08`, `QA-ACC-03`):** aceptación condicionada a recibir la plantilla oficial del MINED.
- **`ALU-HU-12` (`QA-ALU-13`):** historia marcada como bloqueada hasta aclarar con el equipo el significado exacto de "números y comunicaciones".
- **`ALU-HU-13` (`QA-ALU-14`, `QA-INTG-07`):** conexión del portal público estudiantil con UPS condicionada a aprobación explícita del Product Owner.

---

## 5. Configuración local por integrante (sin subir credenciales a GitHub)

Cada compañero configura sus sesiones únicamente en su propia computadora:
1. **GitHub:** `gh auth login` y `git config --global user.name` / `user.email`.
2. **Google Drive / Docs / Sheets:** iniciar sesión OAuth con su propia cuenta de Google en su asistente IA sobre la carpeta compartida del equipo.
3. **Taiga:** iniciar sesión con su cuenta en `https://taiga.mixgyt.com`.
4. **Rutas locales (opcional):** copiar `.env.example` como `.env.local` (ignorado por Git) y definir `QA_USUARIO`, `SIGPS_APP_DIR`, `SIGPS_ADMIN_PORTAL_DIR` y `SIGPS_STUDENT_PORTAL_DIR`.
