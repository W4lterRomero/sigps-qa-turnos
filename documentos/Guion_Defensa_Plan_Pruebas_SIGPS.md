# Guión Oficial de Defensa — Plan de Pruebas y Presentación del Sistema
## Sistema Integrado de Gestión de Prácticas y Servicio Social (SIGPS)
### Diseño de Sistemas II — Universidad de El Salvador (UES) · FMO

---

## 1. Cronograma y Orden Oficial de Presentación

Conforme al documento oficial de la cátedra, el equipo **Proyección Social** defiende en el siguiente horario:

| Bloque / Modalidad | Horario | Integrante / Tema | Rol y Módulo Evaluado | Casos Clave |
|---|---|---|---|---|
| **GRUPAL** (10 min) | **12:30 – 12:40 p. m.** | **Todo el Equipo** (Lidera Walter) | Presentación del Sistema: Arquitectura, 3 subsistemas y funcionalidades completadas | Demo integral |
| **INDIVIDUAL 1** (10 min) | **12:40 – 12:50 p. m.** | **Gerson Mauricio Alegría Caballero** | Formatos Institucionales, Sidebars y Exportación MINED | `QA-INT-32`, `QA-INT-31` |
| **INDIVIDUAL 2** (10 min) | **12:50 – 1:00 p. m.** | **Pedro David Ramos García** | QA Lead, Integración Transversal E2E, Aceptación y Pruebas No Funcionales | `QA-INTG-02`, `QA-ACC-01` |
| **INDIVIDUAL 3** (10 min) | **1:00 – 1:10 p. m.** | **Walter Bryan Romero Hernández** | Scrum Master, Núcleo UPS, Roles y Ciclo de Vida de Memoria | `QA-INT-01`, `QA-INT-12` |
| **INDIVIDUAL 4** (10 min) | **1:10 – 1:20 p. m.** | **Cesar Alexander Garay Ortez** | Portal Estudiantil Autónomo, Catálogo F1–F8 y Checklist Interactivo | `QA-ALU-05`, `QA-ALU-10` |
| **INDIVIDUAL 5** (10 min) | **1:20 – 1:30 p. m.** | **Juan Antonio Sandoval Paiz** | Portal de Coordinadores y Tutores: Asignaciones y Flujo Multinivel | `QA-COO-12`, `QA-COO-09` |
| **INDIVIDUAL 6** (10 min) | **1:30 – 1:40 p. m.** | **César Enoc Aparicio Reyes** | Expedientes Documentales, Prórrogas, Estadísticas y Regresión Negativa | `QA-INT-17`, `QA-INT-26` |

---

## 2. Recomendaciones Generales para Alcanzar 100/100 en la Rúbrica

### Evaluación Grupal (40 Puntos)
1. **Aplicación de Scrum (8 pts):** Destacar que se planificaron 73 Story Points en 17 Historias de Usuario, respaldados por 186 tareas en Taiga, cerrando el sprint con un Burndown Chart al 100 %.
2. **Completitud del Sistema (8 pts):** Resaltar que los 3 subsistemas (`sigps-app`, `sigps-admin-portal`, `sigps-student-portal`) están integrados y funcionales.
3. **Calidad y Funcionamiento (10 pts):** Sistema levantado en Docker (`localhost:18080`, `18081`, `18082`) con base de datos PostgreSQL 16 aislada y datos sintéticos.
4. **Documentación Técnica (5 pts):** Portada, Sprint Backlog, Actas y Matriz de Trazabilidad entregados en PDF y DOCX.
5. **Plan de Pruebas y GitHub (9 pts):** Repositorio público (`sigps-qa-turnos`) con los 88 casos, scripts automatizados, evidencias de V1/V2 e incidencias cerradas.

### Evaluación Individual (60 Puntos por Integrante)
* **Puntualidad y Vestimenta (3 pts):** Ropa formal, cámara encendida, dicción clara.
* **Dominio Técnico de Pruebas (15 pts):** Explicar entradas, resultados esperados vs. observados y el porqué del caso.
* **Dominio del Sistema (10 pts):** Conocer la arquitectura (Laravel / Node / Blade / Vue / PostgreSQL).
* **Expresión Oral (5 pts):** Hablar con seguridad, sin leer diapositivas al pie de la letra.
* **Defensa de las Dos Pruebas (15 pts):** Mostrar la ejecución en vivo en terminal o navegador.

---

## 3. BLOQUE GRUPAL: Presentación del Sistema (12:30 – 12:40 p. m. | 10 Minutos)

### Minuto 0:00 – 2:00 | Introducción y Arquitectura (Walter Romero - Scrum Master)
> *"Buenas tardes ingeniera y compañeros. Somos el equipo de Proyección Social a cargo del sistema **SIGPS** (Sistema Integrado de Gestión de Prácticas y Servicio Social).*  
> *Para este Sprint 2, nuestro Sprint Goal fue **estabilizar el incremento, validar la interacción entre componentes y ejecutar el ciclo de pruebas V1 y V2**.*  
> *Arquitectónicamente el sistema se compone de 3 aplicaciones independientes sobre Docker:*
> 1. *`sigps-app` (Puerto 18080): Núcleo interno de la Unidad de Proyección Social (UPS) en Laravel 11 y PostgreSQL 16.*
> 2. *`sigps-admin-portal` (Puerto 18081): Portal administrativo para Coordinadores de Escuela y Tutores Docentes.*
> 3. *`sigps-student-portal` (Puerto 18082): Portal web autónomo para estudiantes, enfocado en consulta pública y formatos F1–F8 sin barreras de autenticación."*

### Minuto 2:00 – 5:00 | Demostración del Ecosistema Integrado (César Aparicio y Juan Sandoval)
* **Aparicio (UPS):** Muestra el inicio de sesión como Administrador en `http://localhost:18080`, mostrando la consulta de expedientes de estudiantes y los proyectos registrados.
* **Juan (Coordinadores):** Accede a `http://localhost:18081`, mostrando cómo el Coordinador visualiza las solicitudes asignadas a tutores docentes y el flujo de revisión.
* **César Garay (Estudiantes):** Muestra `http://localhost:18082`, navegando al catálogo descargable de formatos institucionales F1 a F8 y el checklist interactivo.

### Minuto 5:00 – 7:30 | Cumplimiento del Sprint Backlog y Métricas Scrum (Walter Romero)
> *"En Taiga gestionamos un total de **17 Historias de Usuario** equivalentes a **73 Story Points**.*  
> *Para su realización, el equipo desglosó **186 tareas en total**, compuestas por 71 tareas de desarrollo técnico, 27 tareas de gestión Scrum y **88 casos de prueba de catálogo**.*  
> *Hoy reportamos el **100 % de cumplimiento** en los tres tableros de Taiga, logrando una velocidad real coincidente con la velocidad comprometida."*

### Minuto 7:30 – 10:00 | Transición al Plan de Pruebas (Pedro Ramos - QA Lead)
> *"Para garantizar la calidad de este incremento, diseñamos y ejecutamos un **Plan de Pruebas formal basado en los 4 Cuadrantes de Pruebas Ágiles**: pruebas unitarias de modelos en Q1, 76 pruebas funcionales y de integración en Q2, 5 pruebas de aceptación en Q3 y 7 pruebas no funcionales en Q4.*  
> *Cada integrante ejecutó un paquete de pruebas en dos vueltas: **V1 (detección de defectos)** y **V2 (verificación de corrección y regresión)**, con trazabilidad completa en GitHub. A continuación, cada compañero defenderá individualmente su módulo y sus dos pruebas más representativas."*

---

## 4. GUIONES INDIVIDUALES (10 Minutos por Integrante)

---

### INDIVIDUAL 1: Gerson Mauricio Alegría Caballero (12:40 – 12:50 p. m.)
* **Módulo:** Integración MINED, Sidebars y Formatos Institucionales (`QA-INT-31..35`, `QA-COO-13..16`, `QA-ALU-16..17`).
* **Responsabilidad:** 11 casos de prueba QA y tareas `DOC-GERSON-01..02`.

#### 1. Contexto del Proyecto (1.5 min)
> *"Buenas tardes ingeniera. Mi responsabilidad en el aseguramiento de calidad se enfocó en tres frentes críticos:*  
> *1) La interoperabilidad y exportación institucional de datos hacia los requerimientos del **MINED** (`INT-HU-28`).*  
> *2) La navegación y control de acceso visual en el **Sidebar del módulo UPS** (`INT-HU-27`).*  
> *3) La consistencia de renderizado e impresión de formatos estudiantiles F1–F8 en múltiples navegadores."*

#### 2. Estrategia de Pruebas (1.5 min)
> *"Mi estrategia abarcó los Cuadrantes **Q2 (Funcional/Integración)** y **Q3 (Usabilidad/Aceptación)**.*  
> *Dado que la historia `INT-HU-28` estaba condicionada a la plantilla oficial del MINED, la estrategia consistió en validar la estructura de datos interna y persistencia de campos obligatorios mediante datos sintéticos, verificando que la exportación maneje caracteres especiales y campos nulos sin romper el archivo."*

#### 3. Diseño de Casos de Prueba (1 min)
> *"Diseñé 11 casos con técnica de clases de equivalencia y valores límite. Utilicé Laravel Feature Tests y verificaciones cruzadas en navegador (Chrome y Firefox). Comprobé permisos estrictos: un usuario sin rol de jefatura no debe poder disparar exportaciones masivas."*

#### 4. Demostración Práctica: Las 2 Pruebas Más Importantes (3.5 min)
* **Prueba 1: `QA-INT-32` — Exportación MINED con Datos Válidos**
  - **Propósito:** Validar que los datos de proyección social se exporten fielmente a la estructura requerida.
  - **Entrada:** Lote de 10 proyectos con estudiantes asignados y horas certificadas.
  - **Resultado Esperado:** Archivo generado con cabeceras correctas, codificación UTF-8 sin caracteres corruptos.
  - **Resultado Observado (V2):** Archivo descargado y validado campo por campo contra los registros de PostgreSQL. APROBADA.
* **Prueba 2: `QA-INT-31` — Sidebar y Navegación por Rol**
  - **Propósito:** Verificar que el menú lateral adapte sus opciones según el rol (Administrador vs. Auxiliar) y funcione en pantallas móviles.
  - **Entrada:** Sesión con rol Auxiliar en viewport móvil (375px).
  - **Resultado Esperado:** Rutas administrativas ocultas; menú hamburguesa desplegable y funcional.
  - **Resultado Observado (V2):** Elementos protegidos ocultos en UI; respuesta denegada si se intenta forzar la URI. APROBADA.

#### 5. Principales Hallazgos (1.5 min)
> *"En el ciclo V1 detectamos que nombres con tildes o caracteres especiales generaban corrupción en la descarga del CSV del MINED (`BUG-004`). El equipo corrigió el encoding a UTF-8 con BOM en Laravel, lo que permitió que en V2 el archivo abra perfectamente en Excel."*

#### 6. Reflexiones Finales (1 min)
> *"El principal reto fue diseñar pruebas para una exportación cuya plantilla oficial final aún dependía de una entidad externa. Aprendí la importancia de desacoplar la lógica de extracción de datos del formato de presentación."*

---

### INDIVIDUAL 2: Pedro David Ramos García (12:50 – 1:00 p. m.)
* **Módulo:** QA Lead, Integración Transversal E2E, Aceptación con Usuario y Pruebas No Funcionales (`QA-INTG-01..08`, `QA-ACC-01..05`, `QA-NF-01..07`).
* **Responsabilidad:** 20 casos de prueba QA y consolidación del Plan (`QA-PLAN-01..05`).

#### 1. Contexto del Proyecto (1.5 min)
> *"Buenas tardes ingeniera. Como QA Lead, mi rol fue supervisar la matriz completa de 88 pruebas y evaluar la interacción integral entre los tres subsistemas: que una acción iniciada por el estudiante en el portal público fluya hacia el tutor en el portal administrativo y culmine en el sistema central de UPS."*

#### 2. Estrategia de Pruebas (1.5 min)
> *"Cubrí los Cuadrantes **Q2, Q3 y Q4**:*  
> *- **Q2 (Integración E2E):** Validar la máquina de estados completa del proyecto.*  
> *- **Q3 (Aceptación):** 5 casos formales (`QA-ACC`) simulando usuarios reales sin asistencia del programador.*  
> *- **Q4 (No Funcionales):** Evalué seguridad (RBAC), rendimiento de consultas pesadas en base de datos, resiliencia ante cortes y compatibilidad."*

#### 3. Diseño de Casos de Prueba (1 min)
> *"Utilicé pruebas de recorrido de estado (*State Transition Testing*) para el ciclo de vida y pruebas basadas en perfiles de usuario. Herramientas: PHPUnit, Postman, inspección de cabeceras HTTP y scripts en Bash/Python."*

#### 4. Demostración Práctica: Las 2 Pruebas Más Importantes (3.5 min)
* **Prueba 1: `QA-INTG-02` — Ciclo E2E: Anteproyecto $\rightarrow$ 50 % $\rightarrow$ Memoria $\rightarrow$ Certificación**
  - **Propósito:** Comprobar que el sistema impida saltos de fase indebidos y exija los requisitos de cada etapa.
  - **Entrada:** Proyecto sintético en fase Anteproyecto intentando saltar directamente a Certificación sin memoria aprobada.
  - **Resultado Esperado:** Bloqueo de transición con mensaje explicativo; no permite emitir constancia de horas.
  - **Resultado Observado (V2):** La máquina de estados deniega la operación con código de error controlado. Flujo validado etapa por etapa. APROBADA.
* **Prueba 2: `QA-ACC-01` — Auxiliar Completa Entrega y Aprobación de Memoria**
  - **Propósito:** Validación de aceptación: un usuario de negocio completa el flujo de revisión de memoria sin requerir soporte técnico.
  - **Entrada:** Expediente con memoria PDF subida; el auxiliar revisa observaciones y dictamina.
  - **Resultado Esperado:** Interfaz intuitiva, botones de acción claros, confirmación de guardado y registro en auditoría.
  - **Resultado Observado (V2):** Flujo completado en 3 clics, auditoría registrada en base de datos. APROBADA.

#### 5. Principales Hallazgos (1.5 min)
> *"En V1, el rendimiento en la consulta de expedientes con más de 300 registros superaba los 2.5 segundos debido al problema de consultas N+1 en Eloquent. Se propuso e implementó carga ansiosa (*Eager Loading* con `with('estudiantes')`), reduciendo el tiempo de respuesta a 0.4 segundos en V2 (`QA-NF-02`)."*

#### 6. Reflexiones Finales (1 min)
> *"Coordinar la calidad de 6 desarrolladores en 3 repositorios requiere rigor metodológico. El mayor aprendizaje fue implementar el ciclo V1/V2, demostrando con métricas cómo los defectos encontrados se tradujeron en mejoras tangibles del código."*

---

### INDIVIDUAL 3: Walter Bryan Romero Hernández (1:00 – 1:10 p. m.)
* **Módulo:** Scrum Master y Backend Core UPS (`QA-INT-01` a `QA-INT-15`).
* **Responsabilidad:** 15 casos de prueba QA y gestión Scrum (`SCRUM-00..09`).

#### 1. Contexto del Proyecto (1.5 min)
> *"Buenas tardes ingeniera. Mi responsabilidad técnica abarcó el núcleo transaccional del Sistema 1 (`sigps-app`): el control de acceso, gestión de usuarios por roles y el ciclo de vida documental desde la inscripción hasta la memoria final.*  
> *Como Scrum Master, coordiné la sincronización del equipo mediante la herramienta `sigps-qa-turnos` y la gestión del Sprint Backlog en Taiga."*

#### 2. Estrategia de Pruebas (1.5 min)
> *"Estructuré mis pruebas bajo los Cuadrantes **Q1 (Unitarias)** y **Q2 (Integración/Feature)**.*  
> *Implementé pruebas automatizadas en Laravel utilizando `Tests\TestCase` con transacciones de base de datos (`DatabaseTransactions`) para asegurar pruebas independientes e idempotentes sobre una base PostgreSQL aislada en Docker."*

#### 3. Diseño de Casos de Prueba (1 min)
> *"Apliqué partición de equivalencia y análisis de valores límite, diseñando escenarios positivos (credenciales válidas, archivos permitidos) y casos negativos rigurosos (inyecciones, tokens vencidos, roles no autorizados). Cada test tiene aserciones sobre estados HTTP, registros en base de datos y eventos de auditoría."*

#### 4. Demostración Práctica: Las 2 Pruebas Más Importantes (3.5 min)
* **Prueba 1: `QA-INT-01` — Autenticación y Protección de Rutas Privadas**
  - **Propósito:** Validar que usuarios sin credenciales activas no accedan al dashboard y que los roles se apliquen desde el middleware.
  - **Entrada:** Solicitud GET a `/dashboard` sin sesión; POST a `/login` con contraseña incorrecta; login con credenciales válidas.
  - **Resultado Esperado:** Redirección 302 a `/login` para no autenticados; 422/error para contraseña inválida; 200 y sesión iniciada para credenciales válidas.
  - **Resultado Observado (V2):** Laravel Feature Test `test_qa_int_01_autenticacion` ejecutado en consola: 3 aserciones pasadas en 0.12 segundos. APROBADA.
* **Prueba 2: `QA-INT-12` — Recepción, Descarga y Aprobación de Memoria Final**
  - **Propósito:** Validar que la carga de memoria final persista el PDF sintético, genere hash de integridad y permita al auxiliar cambiar el estado del proyecto a 'Memoria Aprobada'.
  - **Entrada:** Carga de un archivo PDF sintético de 1.5 MB asociado al proyecto `P-001`.
  - **Resultado Esperado:** Archivo almacenado en `storage/app/private`, registro en tabla `documentos`, cambio de estado a aprobado.
  - **Resultado Observado (V2):** Test automatizado confirma almacenamiento, integridad de descarga y actualización en base de datos. APROBADA.

#### 5. Principales Hallazgos (1.5 min)
> *"En V1 detectamos que si un usuario desactivado tenía una sesión previa en caché, el sistema permitía ciertas acciones de lectura (`BUG-001`). Se implementó un middleware de verificación de estado activo en cada solicitud (`CheckUserStatus`), logrando aislamiento total en V2."*

#### 6. Reflexiones Finales (1 min)
> *"La combinación del rol de Scrum Master con la ejecución técnica de QA demostró que la automatización de pruebas reduce drásticamente el tiempo de regresión. Pasamos de revisiones manuales propensas a error a una suite reproducible en segundos."*

---

### INDIVIDUAL 4: Cesar Alexander Garay Ortez (1:10 – 1:20 p. m.)
* **Módulo:** Frontend Portal Estudiantil Autónomo (`QA-ALU-01` a `QA-ALU-15`).
* **Responsabilidad:** 15 casos de prueba QA y consistencia UX (`TECH-CESAR-01..02`).

#### 1. Contexto del Proyecto (1.5 min)
> *"Buenas tardes ingeniera. Mi trabajo se centró en el Sistema 3 (`sigps-student-portal`), un portal web público y ligero diseñado específicamente para que los estudiantes consulten los requisitos de su servicio social, descarguen la papelería oficial F1 a F8 y lleven el control de sus documentos sin necesidad de crear usuario ni contraseña."*

#### 2. Estrategia de Pruebas (1.5 min)
> *"Mi enfoque combinó **Q2 (Funcional/Navegación)** y **Q3 (Usabilidad/UX)**.*  
> *La premisa clave era la autonomía del portal: debía funcionar incluso en condiciones de baja conectividad, garantizar que ningún botón descargara un archivo erróneo y asegurar que el checklist persistiera en la sesión del navegador del alumno."*

#### 3. Diseño de Casos de Prueba (1 min)
> *"Utilicé pruebas de interfaz en navegador, pruebas de diseño adaptativo (responsive design desde 360px) y pruebas de persistencia en `localStorage`. Evalué accesibilidad por teclado y compatibilidad en Chrome, Firefox y navegadores móviles."*

#### 4. Demostración Práctica: Las 2 Pruebas Más Importantes (3.5 min)
* **Prueba 1: `QA-ALU-05` — Formato Autocontenido Editable sin Conexión**
  - **Propósito:** Validar que los formatos descargados sean editables localmente y permitan generar el PDF sin requerir un servidor backend.
  - **Entrada:** Abrir el formato F1 en navegador en modo avión / sin conexión y completar los campos del estudiante.
  - **Resultado Esperado:** Validaciones locales operativas, botón de imprimir/guardar PDF genera el documento maquetado correctamente.
  - **Resultado Observado (V2):** Formato opera 100 % en el cliente, respetando la maquetación oficial de la FMO-UES. APROBADA.
* **Prueba 2: `QA-ALU-10` — Persistencia y Conservación del Checklist**
  - **Propósito:** Verificar que los ítems marcados por el estudiante en su lista de requisitos se mantengan al navegar entre pestañas o recargar la página.
  - **Entrada:** Marcar 4 de 7 requisitos del checklist, cerrar la pestaña y volver a abrir la URL en la misma sesión.
  - **Resultado Esperado:** El estado de los checkboxes se recupera intacto; la barra de progreso refleja el avance guardado.
  - **Resultado Observado (V2):** El estado se mantiene fielmente mediante `sessionStorage`/`localStorage`. APROBADA.

#### 5. Principales Hallazgos (1.5 min)
> *"En V1, al imprimir el checklist en Firefox, se generaba un salto de página que cortaba la tabla a la mitad (`BUG-007`). Se corrigieron las directivas CSS `@media print` con `page-break-inside: avoid`, garantizando una impresión limpia en una sola página."*

#### 6. Reflexiones Finales (1 min)
> *"Diseñar pensando en el usuario final universitario enseña que la simplicidad técnica es una virtud: un portal público sin login ahorra fricción y costos de infraestructura, cumpliendo el 100 % del objetivo pedagógico."*

---

### INDIVIDUAL 5: Juan Antonio Sandoval Paiz (1:20 – 1:30 p. m.)
* **Módulo:** Portal de Coordinadores y Tutores Docentes (`QA-COO-01` a `QA-COO-12`).
* **Responsabilidad:** 12 casos de prueba QA y apoyo de coordinación (`QA-COORD-01..06`).

#### 1. Contexto del Proyecto (1.5 min)
> *"Buenas tardes ingeniera. Mi responsabilidad fue asegurar la calidad del Sistema 2 (`sigps-admin-portal`), el entorno donde los Coordinadores de Carrera asignan tutores docentes y donde se ejecuta el flujo multinivel de aprobación documental antes de remitir el expediente a Proyección Social."*

#### 2. Estrategia de Pruebas (1.5 min)
> *"Me concentré en el Cuadrante **Q2 (Integración de Procesos y Roles)**.*  
> *El punto neurálgico de este sistema son las reglas de negocio de no-bypass: un coordinador no debe saltarse la revisión del tutor a menos que exista una reasignación formal, y ningún documento puede enviarse a UPS sin el visto bueno de ambos roles."*

#### 3. Diseño de Casos de Prueba (1 min)
> *"Diseñé pruebas de control de acceso basado en roles (RBAC) y pruebas de flujo secuencial. Utilicé las suites automatizadas de Laravel Feature Tests creadas en `tests/Feature/` para simular las interacciones sucesivas de tutor y coordinador."*

#### 4. Demostración Práctica: Las 2 Pruebas Más Importantes (3.5 min)
* **Prueba 1: `QA-COO-12` — Flujo Completo de Aprobación Multinivel (Tutor $\rightarrow$ Coordinador $\rightarrow$ UPS)**
  - **Propósito:** Demostrar que la secuencia de aprobación documental se respeta estrictamente sin pérdida de estados ni saltos indebidos.
  - **Entrada:** Documento `D-001` sometido a revisión; el tutor `T-001` lo revisa y aprueba; pasa a bandeja del coordinador `C-001`; este emite dictamen favorable y remite a UPS.
  - **Resultado Esperado:** Cada transición cambia el estado del documento, registra la marca de tiempo, usuario y comentario en auditoría, habilitando la acción al siguiente rol.
  - **Resultado Observado (V2):** Test automatizado `FlujoAprobacionMultinivelTest` pasa al 100 % con 8 aserciones consecutivas. APROBADA.
* **Prueba 2: `QA-COO-09` — Validación de Aprobación/Rechazo del Coordinador y Prevención de Bypass**
  - **Propósito:** Verificar que el sistema impida al coordinador aprobar un documento si el tutor no ha emitido su dictamen previo, y que el rechazo exija justificación obligatoria.
  - **Entrada:** Intento de aprobación directa por coordinador sobre un documento en estado 'Pendiente de Tutor'; intento de rechazo sin ingresar motivo.
  - **Resultado Esperado:** HTTP 403 / 422; mensaje de error requiriendo el dictamen previo del tutor y motivo no vacío.
  - **Resultado Observado (V2):** Regla de negocio blindada. El sistema rechaza la solicitud y no altera el expediente. APROBADA.

#### 5. Principales Hallazgos (1.5 min)
> *"En V1 encontramos que si se reasignaba un tutor mientras un documento estaba en revisión, el tutor anterior seguía viendo el documento en su bandeja (`BUG-003`). Corregimos las consultas con filtros dinámicos basados en la asignación activa (`ReasignacionTutorTest`), garantizando aislamiento estricto."*

#### 6. Reflexiones Finales (1 min)
> *"Probar flujos con múltiples actores exige pensar en todos los casos de borde. Este sprint nos enseñó a blindar las reglas de negocio en la capa de modelo y middleware, no solo en la interfaz visual."*

---

### INDIVIDUAL 6: César Enoc Aparicio Reyes (1:30 – 1:40 p. m.)
* **Módulo:** Backend Expedientes, Prórrogas, Estadísticas y Regresión Negativa (`QA-INT-16` a `QA-INT-30`).
* **Responsabilidad:** 15 casos de prueba QA y soporte técnico (`TECH-APARICIO-01..02`).

#### 1. Contexto del Proyecto (1.5 min)
> *"Buenas tardes ingeniera. Mi responsabilidad técnica en `sigps-app` abarcó los procesos extraordinarios: registro y validación de prórrogas (`INT-HU-17`), ampliaciones de plazo (`INT-HU-16`), control del expediente documental, módulo de estadísticas de certificaciones (`INT-HU-24`) y las pruebas de regresión de casos negativos."*

#### 2. Estrategia de Pruebas (1.5 min)
> *"Mi estrategia cubrió **Q1 (Cálculo y Validación)** y **Q2 (Integración Robusta)**.*  
> *El foco central fue la **resiliencia del sistema**: asegurar que intentos de carga de archivos inválidos, fechas incongruentes o intentos de acceso cruzado entre expedientes sean manejados limpiamente sin comprometer la base de datos ni generar pantallas de error no controladas."*

#### 3. Diseño de Casos de Prueba (1 min)
> *"Apliqué análisis de valores límite para las fechas de vencimiento y cálculo de días, así como pruebas de inyección de archivos no compatibles (archivos ejecutables renombrados a PDF o con tamaño excedido). Utilicé PHPUnit y factories de Laravel para simular expedientes complejos."*

#### 4. Demostración Práctica: Las 2 Pruebas Más Importantes (3.5 min)
* **Prueba 1: `QA-INT-17` — Registro y Validación de Prórrogas Extraordinarias**
  - **Propósito:** Validar que una prórroga solo modifique la fecha de vencimiento si cuenta con número de resolución oficial y fecha posterior a la actual.
  - **Entrada:** Intento de prórroga con fecha anterior a la vigente; intento sin resolución; prórroga válida con resolución de Junta Directiva.
  - **Resultado Esperado:** Rechazo con mensajes específicos en los primeros dos casos; actualización de fecha e inserción en historial en el caso válido.
  - **Resultado Observado (V2):** Validaciones de `FormRequest` aprobadas, historial persistido correctamente en tabla `historial_proyectos`. APROBADA.
* **Prueba 2: `QA-INT-26` — Rechazo de Archivo Inválido de Memoria sin Alterar Expediente**
  - **Propósito:** Comprobar que al cargar un archivo corrupto o no permitido (ej. archivo `.exe` con extensión cambiada a `.pdf` o mayor a 10 MB), el sistema lo rechace sin alterar el estado del expediente.
  - **Entrada:** Envío multipart con un archivo binario no PDF simulando memoria final.
  - **Resultado Esperado:** Respuesta de validación informando formato incompatible; el estado del proyecto se mantiene idéntico y no se crean archivos basura en disco.
  - **Resultado Observado (V2):** La validación MIME type de Laravel detiene la subida de forma segura; el expediente queda intacto. APROBADA.

#### 5. Principales Hallazgos (1.5 min)
> *"En V1, al consultar estadísticas con filtros por fechas vacías, el sistema generaba una excepción de SQL por ordenamiento nulo (`BUG-005`). Se agregaron cláusulas `when()` en el Query Builder de Laravel, logrando que el módulo de estadísticas maneje escenarios de cero resultados con total estabilidad."*

#### 6. Reflexiones Finales (1 min)
> *"Las pruebas negativas son tan o más importantes que las pruebas de camino feliz. Probar que el software sabe fallar de manera elegante y segura es lo que distingue a un sistema en fase de prototipo de un sistema listo para producción."*

---

## 5. Preguntas Clave que Puede Hacer la Docente y Cómo Responderlas

| Pregunta Típica de la Ingeniera | Respuesta Recomendada del Equipo |
|---|---|
| *¿Por qué dicen que cubrieron los 4 Cuadrantes si en Taiga la mayoría se llaman QA-INT?* | *"Porque la arquitectura tiene 3 portales integrados, por lo que el 86 % de las pruebas son de integración (Feature Tests). Sin embargo, cubrimos Q1 con pruebas unitarias de modelos en PHPUnit, Q3 con 5 pruebas de aceptación con usuario (`QA-ACC`) y Q4 con 7 pruebas no funcionales (`QA-NF`) de seguridad RBAC, rendimiento de consultas, resiliencia y accesibilidad."* |
| *¿Qué diferencia hubo entre la versión V1 y la versión V2?* | *"En V1 ejecutamos la línea base y detectamos fallos reales: problemas de encoding en el MINED, bypass en bandejas de tutores reasignados, lentitud de consultas N+1 y manejo de archivos corruptos. En V2, tras los commits de solución, reejecutamos las pruebas confirmando el cierre de los defectos y la ausencia de regresión."* |
| *¿Cómo garantizaron que las pruebas no alteraran datos reales de la universidad?* | *"Trabajamos con una política estricta de datos 100 % sintéticos generados por seeders de Laravel sobre una base de datos PostgreSQL aislada en Docker, sin acceso a servidores institucionales de producción."* |
| *¿Por qué el Portal Estudiantil no tiene autenticación ni base de datos?* | *"Porque la especificación original de PBIs.pdf define el portal estudiantil como un sitio público autónomo para eliminar barreras burocráticas a los alumnos. La integración directa mediante API con UPS es un requerimiento condicionado que quedó formalizado para la siguiente fase."* |
