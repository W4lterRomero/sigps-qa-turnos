# Plan de Pruebas de Software — Sprint 2
## Sistema Integrado de Gestión de Prácticas y Servicio Social (SIGPS)

---

### Control del Documento
- **Asignatura:** Diseño de Sistemas II (DSI2) — Universidad de El Salvador (UES)
- **Ciclo Académico:** II-2026
- **Período de Ejecución:** 10 de noviembre de 2026 al 29 de noviembre de 2026
- **Versión del Plan:** 2.0 (Consolidado Oficial de Sprint 2)
- **Líder de QA / Responsable del Plan:** Pedro (`QA-PLAN-01`, `QA-PLAN-02`, `QA-PLAN-05`)
- **Coordinador Scrum:** Walter Romero (`SCRUM-00` a `SCRUM-09`)
- **Equipo de Desarrollo y Pruebas:**
  - Walter Romero (`walter` / Backend Core UPS)
  - Carlos Aparicio (`aparicio` / Backend Expedientes y Estadísticas)
  - Juan Antonio (`juan` / Frontend & Coordinadores)
  - César Garay (`cesar` / Frontend Portal Estudiantes)
  - Gerson Alegría (`gerson` / Documentación, MINED & Sidebars)
  - Pedro (`pedro` / QA Lead, Integración, Aceptación y Pruebas No Funcionales)
- **Rama Oficial de QA en Repositorios:** `qa/sprint-2-equipo`
- **Herramienta de Orquestación y Control de Turnos:** `sigps-qa-turnos` ([repositorio GitHub](https://github.com/W4lterRomero/sigps-qa-turnos))
- **Plataforma de Gestión Ágil:** Taiga ([tablero oficial](https://taiga.mixgyt.com))

---

## 1. Introducción y Propósito

El presente **Plan de Pruebas de Software** establece la estrategia, alcance, ambiente, metodología, responsabilidades y criterios de aceptación para las actividades de Aseguramiento de Calidad (QA) correspondientes al **Sprint 2** del proyecto **SIGPS**.

Este plan responde formalmente a las directrices de la cátedra de **Diseño de Sistemas II**, integrando las mejores prácticas de la norma **IEEE 829 / ISO/IEC/IEEE 29119** adaptadas al marco de trabajo **Ágil / Scrum**, estructurando la totalidad de las pruebas bajo el modelo de los **4 Cuadrantes de Pruebas Ágiles (Agile Testing Quadrants)** propuesto por Brian Marick, Lisa Crispin y Janet Gregory.

### 1.1 Objetivos de Calidad
1. **Verificación Funcional Integral:** Validar el cumplimiento de los criterios de aceptación de las Historias de Usuario desarrolladas en el Sprint 2 a lo largo de los 3 subsistemas.
2. **Ciclo de Dos Vueltas (V1 vs. V2):**
   - **Ciclo V1 (Detección de Defectos):** Ejecutar los 88 casos de prueba planificados sobre la línea base (commit inicial de cada repositorio) para levantar incidencias con evidencias verificables.
   - **Ciclo V2 (Pruebas de Regresión):** Reejecutar los casos corregidos en los commits de solución para certificar el cierre de defectos sin impacto colateral en el código existente.
3. **Aseguramiento de No Funcionales:** Evaluar la seguridad en el control de acceso basado en roles (RBAC), el rendimiento en consultas masivas de expedientes, la resiliencia y la accesibilidad según los estándares requeridos.
4. **Trazabilidad Completa:** Garantizar un enlace bidireccional entre cada Historia de Usuario en Taiga, su caso de prueba en el catálogo, su script de ejecución, la evidencia obtenida y su estado final.

---

## 2. Alcance de las Pruebas

### 2.1 Subsistemas Evaluados
El ecosistema SIGPS se compone de tres aplicaciones independientes que interactúan mediante APIs REST y una base de datos relacional compartida en ambiente aislado:

| Identificador | Subsistema / Aplicación | Audiencia Objetivo | Stack Tecnológico | Puerto en Ambiente QA |
|---|---|---|---|---|
| **SISTEMA 1** | `sigps-app` | Unidad de Proyección Social (UPS) | Laravel 11 / PHP 8.2 / Blade | `http://localhost:18080` |
| **SISTEMA 2** | `sigps-admin-portal` | Coordinadores de Escuela / Facultad | Laravel 11 / Tailwind / Blade | `http://localhost:18081` |
| **SISTEMA 3** | `sigps-student-portal` | Estudiantes activos y egresados | Node.js / Vue / Express | `http://localhost:18082` |
| **BD QA** | `sigps-db-qa` | Base de datos relacional aislada | PostgreSQL 16 | Interno (red Docker `sigps-net`) |

### 2.2 Cobertura de Pruebas en el Sprint
- **Total de Casos de Prueba de Catálogo:** **88 pruebas individuales** (`QA-01` a `QA-88`).
- **Total de Tareas de Coordinación Scrum y QA en Taiga:** **27 tareas** (`SCRUM-00..09`, `QA-COORD-01..06`, `QA-PLAN-01..05`, `TECH-APARICIO-01..02`, `TECH-CESAR-01..02`, `DOC-GERSON-01..02`).
- **Módulos Cubiertos:**
  - Núcleo UPS: Autenticación, roles, filtros de estudiantes, proyectos y vencimientos.
  - Ciclo de vida y memorias: Inscripción, anteproyecto, avance 50%, memoria final, historial y cancelaciones.
  - Plazos y expedientes: Ampliaciones de plazo, prórrogas, expedientes acumulativos y estadísticas.
  - Casos negativos y resiliencia: Carga de archivos corruptos/inválidos, validación de formatos, control de excepciones.
  - Portal Coordinadores: Gestión de convocatorias, revisión de solicitudes, filtros y aprobaciones cruzadas.
  - Portal Estudiantil: Perfil del estudiante, postulación a proyectos, seguimiento de horas y carga de memorias.
  - Integración E2E: Flujos transversales completos entre Estudiante, Coordinador y UPS.
  - Pruebas No Funcionales: Seguridad (RBAC), concurrencia, rendimiento, resiliencia, navegadores y accesibilidad.

### 2.3 Fuera de Alcance
- Despliegue en servidores de producción institucional o uso de bases de datos productivas.
- Módulos programados para Sprint 3 (ej. firma electrónica avanzada o pasarelas de pago institucional).
- Funcionalidades dependientes de dependencias externas no entregadas (MINED oficial y aclaraciones de historias bloqueadas).

---

## 3. Estrategia de Pruebas: Los 4 Cuadrantes de Pruebas Ágiles

Para dar cumplimiento riguroso a la rúbrica de evaluación académica, la estrategia de pruebas se estructura explícitamente en los **4 Cuadrantes de Pruebas Ágiles**:

```
                              ORIENTADO AL NEGOCIO
                                       ▲
                                       │
                 CUADRANTE Q2          │          CUADRANTE Q3
             (Apoyo al Equipo)         │      (Crítica al Producto)
       ─────────────────────────────── │ ───────────────────────────────
       • 76 Casos Funcionales          │ • 5 Casos de Aceptación (QA-ACC)
         (QA-INT, QA-COO, QA-ALU,      │ • Pruebas de Usabilidad (UX/UI)
          QA-INTG)                     │ • Validación con Usuario Final
       • Criterios de Aceptación (PBI) │ • Flujos Guiados y Formularios
       • Pruebas de Integración E2E    │ • Pruebas Exploratorias
                                       │
APOYO AL ──────────────────────────────┼────────────────────────────── CRÍTICA AL
EQUIPO                                 │                                PRODUCTO
                                       │
                 CUADRANTE Q1          │          CUADRANTE Q4
             (Apoyo al Equipo)         │      (Crítica al Producto)
       ─────────────────────────────── │ ───────────────────────────────
       • Pruebas Unitarias de Modelos  │ • 7 Casos No Funcionales (QA-NF)
       • Validadores y FormRequests    │ • Seguridad y RBAC (QA-NF-01)
       • Cálculos de Horas y Estados   │ • Rendimiento en BD (QA-NF-02)
       • PHPUnit (tests/Unit/)         │ • Concurrencia de Carga (QA-NF-03)
       • Jest / Vitest en Frontend     │ • Resiliencia y Fallos (QA-NF-04)
                                       │ • Cross-Browser y A11y (QA-NF-05/06)
                                       ▼
                            ORIENTADO A LA TECNOLOGÍA
```

---

### 3.1 Cuadrante Q1: Orientado a la Tecnología / Apoyo al Equipo (Pruebas Unitarias)
* **Objetivo:** Garantizar que la lógica interna, algoritmos, métodos de dominio y transformaciones de datos funcionen de forma aislada sin fallos a nivel de código fuente.
* **Nivel:** Código fuente y componentes aislados.
* **Herramientas:** PHPUnit 10 (`tests/Unit/` en Laravel), Jest / Vitest en Node.js.
* **Componentes Evaluados:**
  1. *Modelos Eloquent y Relaciones:* `Proyecto::estudiantes()`, `Expediente::calcularHorasAcumuladas()`, `Memoria::esAprobable()`.
  2. *Validadores de Formulario (FormRequests):* Validación de formatos de archivos (PDF/Word), rangos de fechas de prórroga, validación de DUI/Carnet.
  3. *Reglas de Negocio Aisladas:* Algoritmo de cálculo de porcentaje de avance (0% -> 50% -> 100%), transiciones de máquina de estados del expediente.
  4. *Políticas de Autorización (Gates/Policies):* `ExpedientePolicy::view()`, `ProyectoPolicy::update()`.
* **Automatización:** Ejecución continua en terminal y pre-commit hooks. Tiempo de ejecución < 5 segundos.

---

### 3.2 Cuadrante Q2: Orientado al Negocio / Apoyo al Equipo (Pruebas Funcionales e Integración)
* **Objetivo:** Verificar que el sistema implementa con exactitud los requisitos funcionales y flujos de negocio especificados en las Historias de Usuario de Taiga.
* **Nivel:** Integración de APIs, controladores HTTP y flujos de historias de usuario.
* **Volumen:** **76 casos de prueba:**
  - `QA-INT-01` a `QA-INT-35` (35 casos — Backend Core UPS `sigps-app`).
  - `QA-COO-01` a `QA-COO-16` (16 casos — Portal de Coordinadores `sigps-admin-portal`).
  - `QA-ALU-01` a `QA-ALU-17` (17 casos — Portal de Estudiantes `sigps-student-portal`).
  - `QA-INTG-01` a `QA-INTG-08` (8 casos — Integración de extremo a extremo entre los tres subsistemas).
* **Herramientas:** Laravel HTTP Tests (`tests/Feature/`), Postman / Newman, Requests HTTP automatizados vía scripts Python/Bash.
* **Técnica:** Diseño basado en Historias de Usuario con sintaxis Gherkin (Dado que / Cuando / Entonces) y comprobación de aserciones en base de datos.

---

### 3.3 Cuadrante Q3: Orientado al Negocio / Crítica al Producto (Pruebas de Aceptación y Usabilidad)
* **Objetivo:** Evaluar el sistema desde la perspectiva del usuario final y del Product Owner para asegurar que el software resuelva las necesidades reales con ergonomía, claridad y fluidez.
* **Nivel:** Interfaz de usuario (UI), interacción humana y flujos guiados.
* **Volumen:** **5 casos formales de catálogo + revisiones de usabilidad:**
  - `QA-ACC-01`: Validación de flujo completo de aprobación de expediente por el Coordinador de Carrera.
  - `QA-ACC-02`: Revisión de experiencia de postulación del estudiante y claridad en mensajes de confirmación.
  - `QA-ACC-03`: Validación de utilidad operativa y formato de exportaciones de datos (condicionado a MINED).
  - `QA-ACC-04`: Ergonomía del panel administrativo de UPS para revisión masiva de solicitudes.
  - `QA-ACC-05`: Verificación de retroalimentación visual al usuario en situaciones de rechazo o solicitudes observadas.
* **Herramientas:** Navegación guiada manual, Playwright / Laravel Dusk para recorridos visuales grabados, listas de chequeo heurístico de Nielsen.

---

### 3.4 Cuadrante Q4: Orientado a la Tecnología / Crítica al Producto (Pruebas No Funcionales)
* **Objetivo:** Evaluar los atributos de calidad del sistema: seguridad, rendimiento bajo carga, estabilidad operativa, accesibilidad universal y portabilidad de despliegue.
* **Nivel:** Infraestructura, arquitectura, red y límites del sistema.
* **Volumen:** **7 casos de prueba especializados (`QA-NF-01` a `QA-NF-07`):**
  - **`QA-NF-01` (Seguridad y RBAC):** Verificación de matrices de autorización. Intento de acceso a endpoints de UPS con token de estudiante (debe responder `403 Forbidden`).
  - **`QA-NF-02` (Rendimiento en Base de Datos):** Medición de tiempos de respuesta en consultas de expedientes con más de 500 registros sintéticos (umbral: < 1.2 segundos).
  - **`QA-NF-03` (Concurrencia y Carga):** Simulación de carga concurrente con 30 usuarios simultáneos subiendo memorias y consultando estados (sin bloqueos de tabla ni errores `500`).
  - **`QA-NF-04` (Resiliencia y Recuperación):** Simulación de desconexión temporal de la base de datos o reinicio de contenedor durante una transacción; verificar integridad y mensajes informativos limpios.
  - **`QA-NF-05` (Compatibilidad Cross-Browser):** Renderizado y funcionamiento consistente en Google Chrome, Mozilla Firefox y Microsoft Edge.
  - **`QA-NF-06` (Accesibilidad Web WCAG 2.1 AA):** Verificación con zoom al 200%, contraste de colores en botones y navegación por teclado en formularios.
  - **`QA-NF-07` (Automatización de Despliegue y Configuración):** Validación de reproducibilidad del entorno con `docker compose up --build` y variables de entorno documentadas en `.env.example`.

---

## 4. Catálogo Oficial de los 88 Casos de Prueba con Resultados Esperados

El catálogo ejecutable de pruebas se define formalmente en correspondencia directa con la **Sección 4 de la especificación oficial del Sprint 2 (`PBIs.pdf`)**, estructurado en 6 grupos de pruebas:

### 4.1 SIGPS / Sistema Interno (UPS) — 35 Casos (`QA-INT-01` a `QA-INT-35`)

| Caso QA | PBI Fuente | Escenario de Prueba | Dato / Condición de Entrada | Resultado Esperado Oficial | Tester Responsable |
|---|---|---|---|---|---|
| `QA-INT-01` | `INT-HU-01` | Validar Autenticación: credenciales válidas/erróneas | Administrador válido; contraseña inválida | Acceso correcto sólo con credenciales válidas; ruta privada protegida | `walter` (`QA-01`) |
| `QA-INT-02` | `INT-HU-02` | Validar CRUD y roles de usuario | Auxiliar activo; usuario desactivado | Sólo administrador gestiona usuarios y desactivados no inician sesión | `walter` (`QA-02`) |
| `QA-INT-03` | `INT-HU-03` | Validar Consulta de estudiantes | Estudiante sintético E-001 | Detalle y listado coinciden; estado vacío claro; UI actualizada | `walter` (`QA-03`) |
| `QA-INT-04` | `INT-HU-04` | Validar Buscar y combinar filtros | Carnet E-001; nombre; fecha; área | Resultados correctos para cada filtro y combinación | `walter` (`QA-04`) |
| `QA-INT-05` | `INT-HU-05` | Validar Registro de proyecto | Proyecto de prueba completo e incompleto | Acepta datos válidos; exige campos obligatorios; guarda una vez | `walter` (`QA-05`) |
| `QA-INT-06` | `INT-HU-06` | Validar Asociación estudiante-proyecto | E-001 a P-001 dos veces | Una asociación válida; duplicación bloqueada | `walter` (`QA-06`) |
| `QA-INT-07` | `INT-HU-07` | Validar Edición de proyecto | Cambio permitido y campo restringido | Actualiza lo permitido, protege lo restringido y registra cambios | `walter` (`QA-07`) |
| `QA-INT-08` | `INT-HU-08` | Validar Proyectos próximos a vencer | Vencido, hoy, dentro/fuera de umbral | Indicador conforme a regla configurada sin confundir fechas | `walter` (`QA-08`) |
| `QA-INT-09` | `INT-HU-09` | Validar Etapa de inscripción | Documentación completa/incompleta | No aprueba sin requisitos; registra estado y fecha | `walter` (`QA-09`) |
| `QA-INT-10` | `INT-HU-10` | Validar Revisión de anteproyecto | Aprobado, rechazado con observación | Estados y observaciones correctas; flujo controlado | `walter` (`QA-10`) |
| `QA-INT-11` | `INT-HU-11` | Validar Avance del 50 % | Avance válido sin/con documentos | Sólo cambia etapa con condiciones completas | `walter` (`QA-11`) |
| `QA-INT-12` | `INT-HU-12` | Validar Memoria final: archivo válido | PDF permitido de prueba | Recepción, visualización, descarga y aprobación funcionales | `walter` (`QA-12`) |
| `QA-INT-13` | `INT-HU-13` | Validar Historial de proyecto | Cambio de estado por auxiliar | Fecha, usuario y transición aparecen en historial | `walter` (`QA-13`) |
| `QA-INT-14` | `INT-HU-14` | Validar Retiro de estudiante | Retiro con motivo/without motivo | Se conserva historial y se exige motivo | `walter` (`QA-14`) |
| `QA-INT-15` | `INT-HU-15` | Validar Cancelación de proyecto | Proyecto activo, motivo, rol no autorizado | Cancelación autorizada registra motivo; rechazo de acceso indebido | `walter` (`QA-15`) |
| `QA-INT-16` | `INT-HU-16` | Validar Ampliación de plazo | Fecha nueva posterior; fecha inválida | Vencimiento e historial correctos; validación clara | `aparicio` (`QA-16`) |
| `QA-INT-17` | `INT-HU-17` | Validar Registro de prórroga | Resolución autorizada, fecha nueva | Cambio de fecha sólo con respaldo y permiso | `aparicio` (`QA-17`) |
| `QA-INT-18` | `INT-HU-18` | Validar Expediente documental | Carga/descarga de archivo proyecto P-001 | Listado y archivos corresponden al mismo proyecto | `aparicio` (`QA-18`) |
| `QA-INT-19` | `INT-HU-19` | Validar Memoria incorporada al expediente | Archivo válido/archivo inexistente | Asociación recuperable, sin duplicados ni enlaces rotos | `aparicio` (`QA-19`) |
| `QA-INT-20` | `INT-HU-20` | Validar Administración de áreas | Activar/desactivar área | Sólo rol autorizado administra; formularios reflejan áreas vigentes | `aparicio` (`QA-20`) |
| `QA-INT-21` | `INT-HU-21` | Validar Versionado de áreas | Renombrar área, con/sin aplicar al histórico | Mantiene integridad de proyectos históricos según opción | `aparicio` (`QA-21`) |
| `QA-INT-22` | `INT-HU-22` | Validar Certificación de horas | Estudiante elegible/no elegible | Emite sólo si cumple requisitos, código y archivo válidos | `aparicio` (`QA-22`) |
| `QA-INT-23` | `INT-HU-23` | Validar Entrega de certificación | Fecha y responsable válidos | Registra entrega e historial sin repetir estado indebidamente | `aparicio` (`QA-23`) |
| `QA-INT-24` | `INT-HU-24` | Validar Estadísticas por filtros | Mes, año, día, rango y área | Conteos correctos y cero resultados manejado | `aparicio` (`QA-24`) |
| `QA-INT-25` | `INT-HU-25` | Validar Plantillas institucionales | Carga, versión y desactivación | Sólo versión vigente disponible; cambios y permisos correctos | `aparicio` (`QA-25`) |
| `QA-INT-26` | `INT-HU-12` | Archivo inválido de memoria | Archivo incompatible, tamaño fuera de límite | Rechaza sin modificar el estado; mensaje entendible | `aparicio` (`QA-26`) |
| `QA-INT-27` | `INT-HU-12` | Fallo de entrega y reintento | Simular respuesta inválida/corte de servicio | No muestra entrega exitosa si falló; permite reintento seguro | `aparicio` (`QA-27`) |
| `QA-INT-28` | `INT-HU-12/19` | Relación memoria-expediente | Memoria de P-001 consultada desde P-002 | No expone documento cruzado; respeta permisos | `aparicio` (`QA-28`) |
| `QA-INT-29` | `INT-HU-03/26` | Pantallas simplificadas | Recorrido estudiantes y proceso habitual | Tareas completables sin perder acciones, validaciones o contexto | `aparicio` (`QA-29`) |
| `QA-INT-30` | `INT-HU-16/17` | Permisos y fechas excepcionales | Usuario no autorizado, fecha anterior | No permite operaciones prohibidas; informa error | `aparicio` (`QA-30`) |
| `QA-INT-31` | `INT-HU-27` | Sidebar y navegación por rol | Administrador/auxiliar y teléfono | Rutas correctas; ítem activo y menú móvil operativo | `gerson` (`QA-31`) |
| `QA-INT-32` | `INT-HU-28` | Exportación MINED con datos válidos | Registro sintético según plantilla aprobada | Archivo abre, respeta campos y valores origen | `gerson` (`QA-32`) |
| `QA-INT-33` | `INT-HU-28` | Exportación MINED con faltantes | Registro incompleto/carácter especial | Comportamiento definido, sin corrupción de archivo | `gerson` (`QA-33`) |
| `QA-INT-34` | `INT-HU-28` | Control de exportación | Usuario sin permiso; lote de registros | Bloquea acceso indebido y maneja volumen definido | `gerson` (`QA-34`) |
| `QA-INT-35` | `INT-HT-02` | Contratos de la API | Payload válido e inválido, token sin permiso | HTTP, validación y estructura de respuesta según contrato | `gerson` (`QA-35`) |

### 4.2 Coordinadores y Tutores (`sigps-admin-portal`) — 16 Casos (`QA-COO-01` a `QA-COO-16`)

| Caso QA | PBI Fuente | Escenario de Prueba | Dato / Condición de Entrada | Resultado Esperado Oficial | Tester Responsable |
|---|---|---|---|---|---|
| `QA-COO-01` | `COO-HU-01` | Validar Login por tutor/coordinador | Ambas credenciales y sesión caducada | Acceso y rutas según rol | `juan` (`QA-36`) |
| `QA-COO-02` | `COO-HU-02` | Validar Menús y rutas según rol | Intentar URI protegida ajena | Frontend y backend impiden acceso | `juan` (`QA-37`) |
| `QA-COO-03` | `COO-HU-03` | Validar Asignación de tutor | Estudiante P-001, tutor T-001 | Asignación y responsable registrados | `juan` (`QA-38`) |
| `QA-COO-04` | `COO-HU-04` | Validar Reasignación de tutor | Reemplazo T-001 $\rightarrow$ T-002 | Tutor previo conserva historial | `juan` (`QA-39`) |
| `QA-COO-05` | `COO-HU-05` | Validar Consulta de asignados | T-001/T-002 con proyectos | Cada tutor ve sólo sus asignaciones | `juan` (`QA-40`) |
| `QA-COO-06` | `COO-HU-06` | Validar Bandeja documental del tutor | Documento pendiente D-001 | Puede consultar documento y estado | `juan` (`QA-41`) |
| `QA-COO-07` | `COO-HU-07` | Validar Aprobar/rechazar como tutor | Observación en rechazo | Actualiza estado, auditoría y mensajes | `juan` (`QA-42`) |
| `QA-COO-08` | `COO-HU-08` | Validar Revisión posterior del coordinador | Doc con/sin aprobación tutor | Sólo habilita revisión si cumple prerequisito | `juan` (`QA-43`) |
| `QA-COO-09` | `COO-HU-09` | Validar Aprobar/rechazar como coordinador | Rechazo con observación | Guarda decisión y evita bypass de rol | `juan` (`QA-44`) |
| `QA-COO-10` | `COO-HU-10` | Validar Enviar a Proyección Social | Aprobación tutor + coordinador | No envía si falta aprobación; evento histórico correcto | `juan` (`QA-45`) |
| `QA-COO-11` | `COO-HU-11` | Validar Consultar historial documental | Dos aprobaciones y un rechazo | Trazabilidad correcta de usuario y fechas | `juan` (`QA-46`) |
| `QA-COO-12` | `COO-HU-06..10` | Flujo completo aprobación multinivel | Doc D-001, tutor T-001 y coordinador C-001 | Secuencia tutor $\rightarrow$ coordinador $\rightarrow$ UPS sin saltos ni pérdida de estado | `juan` (`QA-47`) |
| `QA-COO-13` | `COO-HU-07/09` | Rechazos y observaciones | Rechazar sin comentario, y luego con comentario | Campos requeridos y estados correctos | `gerson` (`QA-48`) |
| `QA-COO-14` | `COO-HU-03..05` | Reasignación en medio de revisión | Cambio tutor tras documento asignado | Asignaciones y visibilidad coherentes | `gerson` (`QA-49`) |
| `QA-COO-15` | `COO-HU-01/02` | Seguridad por URL directa | Pegar URL de documento ajeno | Respuesta denegada sin filtración de datos | `gerson` (`QA-50`) |
| `QA-COO-16` | `COO-HT-01/02` | Revisión grupal y documentación | Capturas por rol, checklist de la demo | Evidencias coinciden con V2 y observaciones se registran | `gerson` (`QA-51`) |

### 4.3 Portal Estudiantil (`sigps-student-portal`) — 17 Casos (`QA-ALU-01` a `QA-ALU-17`)

| Caso QA | PBI Fuente | Escenario de Prueba | Dato / Condición de Entrada | Resultado Esperado Oficial | Tester Responsable |
|---|---|---|---|---|---|
| `QA-ALU-01` | `ALU-HU-01` | Validar Acceso público | Navegador sin sesión | Landing accesible sin login | `cesar` (`QA-52`) |
| `QA-ALU-02` | `ALU-HU-02` | Validar Navegación por anclas | Formato, Información, Guía, Checklist | Cada menú llega a sección correcta y regresa | `cesar` (`QA-53`) |
| `QA-ALU-03` | `ALU-HU-03` | Validar Listado de F1–F8 | Catálogo completo y vigencia | Muestra código, nombre, descripción, versión y fecha | `cesar` (`QA-54`) |
| `QA-ALU-04` | `ALU-HU-04` | Validar Descarga de formato | Seleccionar cada F1–F8 | Archivo correcto asociado al botón | `cesar` (`QA-55`) |
| `QA-ALU-05` | `ALU-HU-05` | Validar Formato autocontenido | Abrir HTML sin Internet | Editable, validación local, impresión/PDF funcional | `cesar` (`QA-56`) |
| `QA-ALU-06` | `ALU-HU-06` | Validar Información de requisitos | Etapas y plazos públicos | Información presentada coherente y fecha de actualización | `cesar` (`QA-57`) |
| `QA-ALU-07` | `ALU-HU-07` | Validar Guía del proceso | Inscripción, ejecución, memoria | Pasos completos y navegables | `cesar` (`QA-58`) |
| `QA-ALU-08` | `ALU-HU-08` | Validar FAQ y contacto | Vínculos/correos y datos oficiales | Información verificable sin links rotos | `cesar` (`QA-59`) |
| `QA-ALU-09` | `ALU-HU-09` | Validar Checklist | Marcar/desmarcar/limpiar | Estado coherente de selección | `cesar` (`QA-60`) |
| `QA-ALU-10` | `ALU-HU-10` | Validar Conservación de checklist | Navegar y abrir nueva sesión | Persiste dentro de sesión y respeta duración definida | `cesar` (`QA-61`) |
| `QA-ALU-11` | `ALU-HU-11` | Validar Impresión/descarga checklist | Imprimir y descargar HTML | Resultado legible y funciona sin conexión | `cesar` (`QA-62`) |
| `QA-ALU-12` | `ALU-HU-03/04` | Catálogo consolidado | F1–F8, un archivo faltante o desactualizado | Informa indisponibilidad sin descargas incorrectas | `cesar` (`QA-63`) |
| `QA-ALU-13` | `ALU-HU-12` | Números y comunicaciones | Contactos/valores oficiales aprobados | Información coincide con fuente institucional y enlaces funcionan | `cesar` (`QA-64`) |
| `QA-ALU-14` | `ALU-HU-13` | Conexión UPS — sólo si se aprueba | Ruta pública o contrato API autorizado | Cumple opción aprobada y maneja fallos | `cesar` (`QA-65`) |
| `QA-ALU-15` | `ALU-HU-01/02` | Responsive y teclado | Móvil 360px y uso sin ratón | Contenido y focos accesibles sin desbordes | `cesar` (`QA-66`) |
| `QA-ALU-16` | `ALU-HU-05/11` | Impresión y PDF en navegadores | Chrome/Firefox, formato F1 y checklist | Campos y saltos de página legibles | `gerson` (`QA-67`) |
| `QA-ALU-17` | `ALU-HT-01` | Documentación de interfaces | Capturas landing, formatos, guía, FAQ, checklist | Capturas corresponden a V2 y se referencian | `gerson` (`QA-68`) |

### 4.4 Integración entre Componentes (Cross-System E2E) — 8 Casos (`QA-INTG-01` a `QA-INTG-08`)

| Caso QA | PBI Fuente | Escenario de Prueba | Dato / Condición de Entrada | Resultado Esperado Oficial | Tester Responsable |
|---|---|---|---|---|---|
| `QA-INTG-01` | `INT-HU-05/06/09` | Registro proyecto $\rightarrow$ asociación $\rightarrow$ inscripción | Proyecto P-001, estudiante E-001 | Estados, participantes y trazas consistentes | `pedro` (`QA-69`) |
| `QA-INTG-02` | `INT-HU-10/11/12/22` | Ciclo anteproyecto $\rightarrow$ 50 % $\rightarrow$ memoria $\rightarrow$ certificación | Proyecto con requisitos progresivos | No avanza si incumple etapa anterior | `pedro` (`QA-70`) |
| `QA-INTG-03` | `INT-HU-12/18/19` | Memoria final y expediente | Memoria PDF en P-001 | Archivo recuperable sólo desde expediente correcto | `pedro` (`QA-71`) |
| `QA-INTG-04` | `INT-HU-16/17/08` | Cambio de plazo y lista de próximos a vencer | Prórroga válida modifica fecha | Indicadores vencimiento reflejan nueva fecha | `pedro` (`QA-72`) |
| `QA-INTG-05` | `COO-HU-03/06..10` | Tutor $\rightarrow$ coordinador $\rightarrow$ proyección social | Documento aprobado en ambos niveles | Estado final y auditoría corresponden al flujo | `pedro` (`QA-73`) |
| `QA-INTG-06` | `INT-HT-02` | API roles, validaciones y error handling | Credenciales inválidas, datos incompletos | Errores correctos, sin datos sensibles ni corrupción | `pedro` (`QA-74`) |
| `QA-INTG-07` | `ALU-HU-13` | Portal público $\leftrightarrow$ UPS (condicional) | Enlace o endpoint aprobado | Integración se valida sólo tras aprobación | `pedro` (`QA-75`) |
| `QA-INTG-08` | `INT-HU-28` | Datos internos $\rightarrow$ exportación MINED | Registro y plantilla acordados | Campos de salida equivalentes a registros fuente | `pedro` (`QA-76`) |

### 4.5 Aceptación con Usuario — 5 Casos (`QA-ACC-01` a `QA-ACC-05`)

| Caso QA | PBI Fuente | Escenario de Prueba | Dato / Condición de Entrada | Resultado Esperado Oficial | Tester Responsable |
|---|---|---|---|---|---|
| `QA-ACC-01` | `INT-HU-12/19` | Auxiliar completa entrega de memoria | Usuario de negocio con expediente sintético | Se completa flujo sin ayuda del desarrollador | `pedro` (`QA-77`) |
| `QA-ACC-02` | `INT-HU-16/17` | Auxiliar registra prórroga/plazo | Fecha autorizada y respaldo | Usuario identifica estado y confirma resultado | `pedro` (`QA-78`) |
| `QA-ACC-03` | `INT-HU-28` | Usuario verifica exportación MINED | Plantilla oficial + datos de ejemplo | Usuario confirma correspondencia y utilidad | `pedro` (`QA-79`) |
| `QA-ACC-04` | `COO-HU-03/10` | Tutor y coordinador validan flujo | Asignación y aprobación con dos roles | Usuario valida reglas y decisiones documentadas | `pedro` (`QA-80`) |
| `QA-ACC-05` | `ALU-HU-03/04/09` | Estudiante encuentra formato y checklist | Participante sin explicación previa | Encuentra, descarga y usa recursos correctamente | `pedro` (`QA-81`) |

### 4.6 Pruebas No Funcionales — 7 Casos (`QA-NF-01` a `QA-NF-07`)

| Caso QA | PBI Fuente | Escenario de Prueba | Dato / Condición de Entrada | Resultado Esperado Oficial | Tester Responsable |
|---|---|---|---|---|---|
| `QA-NF-01` | `Todos` | Seguridad: accesos por rol | Rutas internas sin token/rol distinto | Respuestas denegadas; sin datos filtrados | `pedro` (`QA-82`) |
| `QA-NF-02` | `SIGPS` | Rendimiento de consultas y exportación | Volumen de prueba y umbral acordados | Mediciones dentro del umbral que apruebe equipo | `pedro` (`QA-83`) |
| `QA-NF-03` | `SIGPS/COO` | Carga concurrente básica | Sesiones simultáneas acordadas | Sin corrupción de transacciones ni errores críticos | `pedro` (`QA-84`) |
| `QA-NF-04` | `ALU` | Compatibilidad de navegadores | Chrome, Firefox y móvil | Funcionalidad principal equivalente | `pedro` (`QA-85`) |
| `QA-NF-05` | `Todos` | Accesibilidad/teclado/contraste | Tabulación, foco, zoom 200% | Elementos navegables y texto legible | `pedro` (`QA-86`) |
| `QA-NF-06` | `Todos` | Resiliencia ante errores | API caída o archivo faltante | Mensajes controlados, sin datos sensibles | `pedro` (`QA-87`) |
| `QA-NF-07` | `Todos` | Despliegue y enlaces | URL real del host y assets | Carga estable, HTTPS si aplica, rutas válidas | `pedro` (`QA-88`) |

---

## 5. Ambiente de Pruebas y Gestión de Configuración

Para garantizar la reproducibilidad y prevenir el típico problema *"en mi máquina sí funciona"*, se estableció un ambiente estandarizado basado en contenedores Docker y aislamiento riguroso:

### 5.1 Aislamiento de Red y Puertos
- Los tres subsistemas conviven dentro de una red virtual Docker interna denominada `sigps-net`.
- **Base de Datos PostgreSQL 16:** No expone su puerto `5432` a la red pública del host para evitar conflictos con instancias locales del equipo; se conecta de forma privada mediante el nombre de host `sigps-db-qa`.
- **Variables de Entorno:** Centralizadas y parametrizadas según se especifica en [`.env.example`](file:///c:/Users/RYZEN%207/Desktop/DSI2/qa-turnos/.env.example).

### 5.2 Política Estricta de Datos de Prueba (Datos Sintéticos)
1. **Cero Datos Reales:** Queda estrictamente prohibido utilizar datos reales de estudiantes, docentes o expedientes oficiales de la UES.
2. **Generación por Seeders:** Todos los registros de prueba (estudiantes ficticios, proyectos muestra, expedientes simulados y memorias en PDF dummy) son generados programáticamente a través de los Seeders y Factories de Laravel.
3. **Idempotencia:** Cada ejecución de prueba debe limpiar los registros transaccionales creados o ejecutarse dentro de transacciones de base de datos (`DatabaseTransactions` en Laravel).

---

## 6. Metodología de Ejecución: Ciclo de Dos Vueltas (V1 vs. V2)

La consigna de evaluación exige evidenciar el proceso real de mejora continua del software mediante dos ejecuciones completas:

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                       CICLO V1 (Detección de Defectos)                      │
│                  Período: 10 de noviembre al 22 de noviembre                │
├─────────────────────────────────────────────────────────────────────────────┤
│ • Se configuran los repositorios en sus commits de línea base (V1).         │
│ • Cada integrante ejecuta sus turnos asignados con 'sigps-qa-turnos'.       │
│ • Se recopilan evidencias en 'resultados/<responsable>.csv'.                │
│ • Los fallos encontrados se registran como Incidencias en Taiga.            │
└──────────────────────────────────────┬──────────────────────────────────────┘
                                       │
                                       ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│                     CICLO DE DESARROLLO Y CORRECCIÓN                        │
│                  Período: 21 de noviembre al 24 de noviembre                │
├─────────────────────────────────────────────────────────────────────────────┤
│ • El equipo de desarrollo corrige los bugs en la rama 'qa/sprint-2-equipo'. │
│ • Se documentan los commits de solución vinculados al ID del defecto.      │
│ • Tareas técnicas de soporte: TECH-APARICIO-01/02, TECH-CESAR-01/02.        │
└──────────────────────────────────────┬──────────────────────────────────────┘
                                       │
                                       ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│                    CICLO V2 (Pruebas de Regresión y Cierre)                 │
│                  Período: 23 de noviembre al 27 de noviembre                │
├─────────────────────────────────────────────────────────────────────────────┤
│ • Se actualiza el entorno a los nuevos commits corregidos (V2).             │
│ • Se reejecutan los casos que fallaron en V1 para verificar la solución.    │
│ • Se realiza regresión sobre casos conexos para descartar efectos secundarios│
│ • Se consolidan resultados finales en 'reportes/resumen_equipo.md'.         │
└─────────────────────────────────────────────────────────────────────────────┘
```

---

## 7. Condiciones Especiales y Dependencias de Negocio

Durante la fase de análisis de Taiga se identificaron tres historias con condicionamientos o dependencias externas que requieren un tratamiento específico en el plan:

| Código HU | Título de la Historia | Casos QA Asociados | Condición / Dependencia Registrada | Estrategia de Prueba en el Plan |
|---|---|---|---|---|
| **`INT-HU-28`** | Exportación MINED | `QA-INT-32`, `QA-INT-33`, `QA-INT-34`, `QA-INTG-08`, `QA-ACC-03` | **Condicionada a la entrega de la plantilla oficial del MINED.** | Se prueba la estructura de datos interna y generación CSV con plantilla provisional de desarrollo. La aceptación final de formato oficial queda documentada como "Condicionada". |
| **`ALU-HU-12`** | Consulta de Comunicaciones | `QA-ALU-13` | **Bloqueada en Taiga.** Pendiente de clarificar con el equipo el significado de "números y comunicaciones". | Se mantiene aislada. Si no se desbloquea antes del ciclo V2, se registra formalmente como caso bloqueado sin imputar falla al software. |
| **`ALU-HU-13`** | Enlace Portal Estudiantil - UPS | `QA-ALU-14`, `QA-INTG-07` | **Condicionada a aprobación explícita del Product Owner.** | Se valida el endpoint técnico simulado (Mock). La integración en vivo se activa únicamente con autorización formal. |

---

## 8. Gestión de Defectos e Incidencias

### 8.1 Niveles de Severidad de Defectos
- **Crítica (Bloqueante):** Caída del sistema, pérdida de datos de base de datos, error `500` generalizado o fallo total en autenticación que impide ejecutar otras pruebas.
- **Alta (Mayor):** Regla de negocio rota sin alternativa de trabajo (ej. el cálculo de horas omite prórrogas aprobadas o permite avanzar sin documento obligatorio).
- **Media (Menor):** Funcionalidad operativa pero con defectos en validaciones no críticas, mensajes confusos o inconsistencias leves en la interfaz.
- **Baja (Trivial):** Errores ortográficos, alineaciones CSS menores o detalles cosméticos que no afectan la funcionalidad.

### 8.2 Flujo de Vida del Defecto
1. **Identificado:** El tester detecta la no conformidad en V1 y la anota en su archivo de resultados y en Taiga.
2. **Asignado:** Se asigna al desarrollador responsable del componente correspondiente.
3. **Corregido:** El desarrollador realiza el commit correctivo en la rama `qa/sprint-2-equipo` indicando el SHA.
4. **Verificado en V2:** El tester reejecuta la prueba en V2. Si pasa, se marca `CERRADO (PASSED)`; si reincide, se mantiene `ABIERTO`.

---

## 9. Cronograma de Ejecución y Distribución por Integrante

La ejecución se calendarizó del **10/11/2026 al 29/11/2026** distribuyendo los 88 casos de manera cronológica y balanceada entre los 6 integrantes, conforme se detalla en el documento [`CRONOGRAMA_88_PRUEBAS_SPRINT2.md`](file:///c:/Users/RYZEN%207/Desktop/DSI2/qa-turnos/CRONOGRAMA_88_PRUEBAS_SPRINT2.md):

| Integrante | Rol Primario | Cuadrantes Principales | Casos QA Asignados | Rango de Turnos | Fechas Clave de Ejecución |
|---|---|---|---|---|---|
| **Walter Romero** | Coordinador Scrum / Backend UPS | Q1, Q2 | **15 casos** (`QA-INT-01..15`) | `QA-01` a `QA-15` | 10/11 al 14/11 (V1) · 23/11 al 24/11 (V2) |
| **Carlos Aparicio** | Backend Expedientes / BD | Q1, Q2 | **15 casos** (`QA-INT-16..30`) | `QA-16` a `QA-30` | 13/11 al 17/11 (V1) · 24/11 al 25/11 (V2) |
| **Gerson Alegría** | Integración MINED & Formatos | Q2, Q3 | **11 casos** (`QA-INT-31..35`, `QA-COO-13..16`, `QA-ALU-16..17`) | `QA-31` a `QA-46` (parcial) | 16/11 al 19/11 (V1) · 24/11 al 25/11 (V2) |
| **Juan Antonio** | Portal Coordinadores | Q2, Q3 | **12 casos** (`QA-COO-01..12`) | `QA-47` a `QA-58` | 17/11 al 20/11 (V1) · 25/11 al 26/11 (V2) |
| **César Garay** | Portal Estudiantil & Frontend | Q2, Q3 | **15 casos** (`QA-ALU-01..15`) | `QA-59` a `QA-66` | 18/11 al 21/11 (V1) · 25/11 al 26/11 (V2) |
| **Pedro** | QA Lead / Integración y NF | Q2, Q3, Q4 | **20 casos** (`QA-INTG-01..08`, `QA-ACC-01..05`, `QA-NF-01..07`) | `QA-69` a `QA-88` | 21/11 al 22/11 (V1) · 26/11 al 27/11 (V2) |

---

## 10. Criterios de Suspensión, Reanudación y Aceptación Final

### 10.1 Criterios de Suspensión
- Imposibilidad de levantar el entorno Docker por fallo de dependencias externas o red institucional.
- Corrupción irrecuperable de la base de datos de pruebas sintéticas.
- Bloqueo total de autenticación que imposibilite la sesión de los usuarios de prueba.

### 10.2 Criterios de Reanudación
- Despliegue de un contenedor Docker limpio y ejecución exitosa de `php artisan migrate:fresh --seed`.
- Verificación de salud de los endpoints principales (`/health` o login operativo).

### 10.3 Criterios de Aceptación y Salida del Sprint (Definition of Done - DoD)
1. **100 % de los casos de prueba ejecutados** en el ciclo V1.
2. **100 % de los defectos críticos y altos corregidos y verificados** en el ciclo V2.
3. **Tasa de éxito superior al 95 %** en las pruebas de regresión V2 (permitiendo únicamente exclusiones justificadas por bloqueos formales de Taiga como `ALU-HU-12` o `INT-HU-28`).
4. **Matriz de trazabilidad completa** vinculada en el informe de entrega.
5. **Aprobación formal del QA Lead (Pedro)** y **Coordinador Scrum (Walter)**.

---

## 11. Entregables Asociados al Plan de Pruebas
1. **Documento del Plan de Pruebas** (el presente documento formal).
2. **Catálogo y Cronograma de 88 Pruebas** (`CRONOGRAMA_88_PRUEBAS_SPRINT2.md`).
3. **Matriz de Ejecución y Trazabilidad** (`resultados/walter.csv`, `resultados/aparicio.csv`, etc.).
4. **Consolidado de Incidencias y Defectos V1/V2**.
5. **Informe Resumen de Calidad del Equipo** (`reportes/resumen_equipo.md`).
6. **Anexo de Transparencia de Uso de Herramientas de IA** (describiendo prompts y validaciones humanas conforme a la normativa docente).
