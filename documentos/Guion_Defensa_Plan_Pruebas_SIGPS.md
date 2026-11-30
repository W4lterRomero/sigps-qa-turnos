# Guión Oficial de Defensa — Plan de Pruebas y Presentación del Sistema
## Sistema Integrado de Gestión de Prácticas y Servicio Social (SIGPS)
### Diseño de Sistemas II — Universidad de El Salvador (UES · FMO)
**Ponderación:** 30 % de la asignatura • **Valor:** 100 Puntos (40 Grupales + 60 Individuales)  
**Equipo:** Proyección Social  
**Repositorios Oficiales:** `sigps-app` · `sigps-admin-portal` · `sigps-student-portal` · `sigps-app`

---

## 1. Cronograma y Orden Oficial de Defensa

Conforme a las indicaciones oficiales de la cátedra para la jornada de evaluación, el equipo **Proyección Social** defiende en el siguiente bloque de horarios:

| Modalidad / Bloque | Horario | Integrante / Rol Evaluado | Módulo y Foco de Defensa | Casos Clave Seleccionados |
|---|---|---|---|---|
| **GRUPAL** (10 min) | **12:30 – 12:40 p. m.** | **Todo el Equipo** (Lidera Walter Romero) | Presentación del Sistema: Arquitectura contenerizada, 3 subsistemas y demostración en vivo | Demostración integral E2E |
| **INDIVIDUAL 1** (10 min) | **12:40 – 12:50 p. m.** | **Gerson Mauricio Alegría Caballero** | Formatos Institucionales, Sidebars y Exportación MINED | `QA-INT-32` y `QA-INT-31` |
| **INDIVIDUAL 2** (10 min) | **12:50 – 1:00 p. m.** | **Pedro David Ramos García** | QA Lead, Integración Transversal E2E, Aceptación y Pruebas No Funcionales | `QA-INTG-02` y `QA-ACC-01` |
| **INDIVIDUAL 3** (10 min) | **1:00 – 1:10 p. m.** | **Walter Bryan Romero Hernández** | Scrum Master, Núcleo UPS, Roles y Ciclo de Vida de Memoria | `QA-INT-01` y `QA-INT-12` |
| **INDIVIDUAL 4** (10 min) | **1:10 – 1:20 p. m.** | **Cesar Alexander Garay Ortez** | Portal Estudiantil Autónomo, Catálogo F1–F8 y Checklist Interactivo | `QA-ALU-05` y `QA-ALU-10` |
| **INDIVIDUAL 5** (10 min) | **1:20 – 1:30 p. m.** | **Juan Antonio Sandoval Paiz** | Portal de Coordinadores y Tutores: Asignaciones y Flujo Multinivel | `QA-COO-12` y `QA-COO-09` |
| **INDIVIDUAL 6** (10 min) | **1:30 – 1:40 p. m.** | **César Enoc Aparicio Reyes** | Expedientes Documentales, Prórrogas, Estadísticas y Regresión Negativa | `QA-INT-17` y `QA-INT-26` |

---

## 2. Pautas Estratégicas para Alcanzar 100/100 en la Rúbrica

### Evaluación Grupal (40 Puntos)
1. **Aplicación de Scrum (8 pts):** Destacar que se planificaron 73 Story Points en 17 Historias de Usuario, respaldadas por 186 tareas en Taiga, cerrando el sprint con un Burndown Chart al 100 %.
2. **Completitud del Sistema (8 pts):** Resaltar que los 3 subsistemas (`sigps-app`, `sigps-admin-portal`, `sigps-student-portal`) están integrados y funcionales.
3. **Calidad y Funcionamiento (10 pts):** Sistema levantado en Docker (`localhost:18080`, `18081`, `18082`) con base de datos PostgreSQL 16 aislada y datos sintéticos representativos (`E-001`, `P-001`).
4. **Documentación del Segundo Sprint (5 pts):** Portadas, actas, bitácoras y anexos organizados coherentemente en `SYS-01`, `SYS-02` y `SYS-03`.
5. **Plan de Pruebas y GitHub (9 pts):** Repositorio público (`sigps-app`) con los 88 casos de catálogo, scripts automatizados, evidencias de V1/V2 e incidencias documentadas.

### Evaluación Individual (60 Puntos por Integrante)
* **Desempeño como Tester (15 pts):** Demostrar el diseño y ejecución de los casos asignados, evidenciando el ciclo V1 (detección de defectos), incidencias reportadas y V2 (verificación de corrección).
* **Dominio Técnico y Defensa de Pruebas (15 pts):** Explicar con precisión propósito, procedimiento, datos de entrada, resultados esperados vs. observados de las **dos pruebas clave**.
* **Dominio Técnico del Sistema (10 pts):** Conocer la arquitectura (Laravel 11, Node, Blade/Vue, PostgreSQL), capas de software y reglas de negocio.
* **Argumentación y Respuesta (8 pts):** Responder con autonomía, vocabulario técnico y justificaciones fundamentadas.
* **Expresión Oral y Comunicación (5 pts):** Fluidez, claridad, seguridad, evitando la lectura pasiva de diapositivas.
* **Presentación Personal y Profesionalismo (3 pts):** Vestimenta formal ejecutiva y actitud respetuosa.
* **Participación y Responsabilidad (4 pts):** Defensa activa de su rol original en el equipo.

> **Nota Oficial de la Rúbrica:** *"Las pruebas no funcionales y el cuarto cuadrante son opcionales"*. Nuestro equipo ha implementado y verificado pruebas en los 4 cuadrantes (Q1 a Q4), lo cual posiciona la defensa en el rango de excelencia metodológica.

---

## 3. BLOQUE GRUPAL: Presentación del Sistema (12:30 – 12:40 p. m. | 10 Minutos)

### Minuto 0:00 – 2:30 | Introducción, Alcance y Arquitectura (Walter Romero - Scrum Master)
> *"Buenas tardes ingeniera y compañeros. Somos el equipo de **Proyección Social** a cargo del sistema **SIGPS** (Sistema Integrado de Gestión de Prácticas y Servicio Social).*  
> *Para este Sprint 2, nuestro Sprint Goal fue **estabilizar el incremento, validar la interacción transversal entre componentes y ejecutar el ciclo formal de pruebas V1 y V2**.*  
> *Arquitectónicamente, el sistema opera sobre una infraestructura contenerizada en Docker compuesta por tres subsistemas independientes:*
> 1. *`sigps-app` (Puerto 18080): Núcleo transaccional de la Unidad de Proyección Social (UPS) desarrollado en Laravel 11 y PostgreSQL 16.*
> 2. *`sigps-admin-portal` (Puerto 18081): Portal administrativo para Coordinadores de Carrera y Tutores Docentes.*
> 3. *`sigps-student-portal` (Puerto 18082): Portal web autónomo y responsivo para estudiantes, enfocado en consulta pública y formatos F1–F8 sin barreras burocráticas.*  
> *En Taiga planificamos 73 Story Points en 17 Historias de Usuario, respaldadas por 186 tareas técnicas y de control de calidad cerradas al 100 %."*

### Minuto 2:30 – 6:30 | Demostración en Vivo del Ecosistema Integrado (César Aparicio, Juan Sandoval, Cesar Garay)
* **César Aparicio (Núcleo UPS - `http://localhost:18080`):** Inicia sesión como Administrador UPS. Muestra el expediente del estudiante sintético `E-001`, su anteproyecto aprobado y el panel de seguimiento de horas certificadas.
* **Juan Sandoval (Portal Coordinador/Tutor - `http://localhost:18081`):** Inicia sesión como Coordinador de Escuela. Muestra la asignación de tutor docente para el proyecto `P-001` y el flujo de visto bueno multinivel sin saltos jerárquicos.
* **Cesar Garay (Portal Estudiantil - `http://localhost:18082`):** Muestra cómo el estudiante consulta su avance en tiempo real con carnet `E-001` y accede al catálogo oficial de formatos F1–F8.

### Minuto 6:30 – 10:00 | Estrategia de Pruebas y Cierre Grupal (Pedro Ramos - QA Lead)
> *"Para garantizar la confiabilidad del sistema, estructuramos un Plan de Pruebas bajo el modelo de los **4 Cuadrantes de Pruebas Ágiles**:*  
> *- **Q1 (Tecnología / Apoyo al Equipo):** Pruebas unitarias de modelos, políticas y cálculo de horas en PHPUnit.*  
> *- **Q2 (Negocio / Apoyo al Equipo):** 88 pruebas de integración funcional de historias de usuario (módulos INT, COO, ALU).*  
> *- **Q3 (Negocio / Crítica al Producto):** Pruebas de aceptación con usuarios finales (`QA-ACC`) simulando flujos reales.*  
> *- **Q4 (Tecnología / Crítica al Producto):** Pruebas no funcionales de seguridad RBAC, rendimiento de consultas pesadas y resiliencia.*  
> *Todo el plan se ejecutó en dos ciclos: **V1 (detección de defectos)** y **V2 (verificación de corrección y regresión)**, con trazabilidad completa en GitHub. A continuación, cada integrante defenderá su módulo y sus dos pruebas más representativas."*

---

## 4. GUIONES INDIVIDUALES (10 Minutos por Integrante)

---

### INDIVIDUAL 1: Gerson Mauricio Alegría Caballero (12:40 – 12:50 p. m.)
* **Módulo Evaluado:** Formatos Institucionales, Sidebars y Exportación MINED (`QA-INT-31..35`, `QA-COO-13..16`, `QA-ALU-16..17`).
* **Responsabilidad:** 11 casos de prueba QA y tareas de documentación `DOC-GERSON-01..02`.

#### 1. Contexto del Proyecto (1.5 min)
> *"Buenas tardes ingeniera. Mi responsabilidad técnica en el aseguramiento de calidad se enfocó en tres frentes críticos:*  
> *1) La interoperabilidad y exportación institucional de datos hacia los requerimientos del **MINED** (`INT-HU-28`).*  
> *2) La navegación y control de acceso visual en el **Sidebar del módulo UPS** (`INT-HU-27`).*  
> *3) La consistencia de renderizado e impresión de formatos estudiantiles F1–F8 en múltiples navegadores."*

#### 2. Estrategia de Pruebas (1.5 min)
> *"Mi estrategia abarcó los Cuadrantes **Q2 (Funcional/Integración)** y **Q3 (Usabilidad/Aceptación)**.*  
> *Dado que la exportación `INT-HU-28` dependía de especificaciones externas del MINED, la estrategia consistió en validar la estructura interna de datos y persistencia mediante registros sintéticos, verificando que la exportación maneje campos nulos y caracteres especiales sin romper el archivo."*

#### 3. Diseño de Casos de Prueba (1 min)
> *"Diseñé 11 casos aplicando partición de equivalencia y análisis de valores límite. Utilicé Laravel Feature Tests y comprobaciones manuales en navegadores. Validé permisos estrictos: un usuario sin rol de jefatura no debe tener habilitada la exportación masiva."*

#### 4. Demostración Práctica: Las 2 Pruebas Clave (3.5 min)
* **Prueba 1: `QA-INT-32` — Exportación MINED con Datos Válidos**
  - **Propósito:** Validar que los datos de servicio social se exporten fielmente a la estructura requerida.
  - **Entrada:** Lote de 10 proyectos con estudiantes asignados y horas certificadas.
  - **Resultado Esperado:** Archivo generado con cabeceras correctas, codificación UTF-8 sin caracteres corruptos.
  - **Resultado Observado (V2):** Archivo descargado y validado campo por campo contra los registros de PostgreSQL. Aprobada.
* **Prueba 2: `QA-INT-31` — Sidebar y Navegación Adaptativa por Rol**
  - **Propósito:** Verificar que el menú lateral adapte sus opciones según el rol (Administrador vs. Auxiliar) y funcione en pantallas móviles.
  - **Entrada:** Sesión con rol Auxiliar en viewport móvil (375px).
  - **Resultado Esperado:** Rutas administrativas ocultas; menú hamburguesa desplegable y funcional.
  - **Resultado Observado (V2):** Elementos protegidos ocultos en UI; respuesta HTTP 403 si se intenta forzar la URI directa. Aprobada.

#### 5. Principales Hallazgos (1.5 min)
> *"En el ciclo V1 detectamos que nombres con tildes o caracteres especiales generaban corrupción en la descarga del CSV del MINED (`BUG-004`). El equipo corrigió el encoding a UTF-8 con BOM en Laravel, lo que permitió que en V2 el archivo abra perfectamente en Excel sin caracteres extraños."*

#### 6. Reflexiones Finales (1 min)
> *"El principal reto fue diseñar pruebas para una exportación cuya plantilla oficial dependía de una entidad externa. Aprendí la importancia de desacoplar la lógica de extracción de datos del formato de presentación."*

---

### INDIVIDUAL 2: Pedro David Ramos García (12:50 – 1:00 p. m.)
* **Módulo Evaluado:** QA Lead, Integración Transversal E2E, Aceptación con Usuario y Pruebas No Funcionales (`QA-INTG-01..08`, `QA-ACC-01..05`, `QA-NF-01..07`).
* **Responsabilidad:** 20 casos de prueba QA y consolidación del Plan Maestro (`QA-PLAN-01..05`).

#### 1. Contexto del Proyecto (1.5 min)
> *"Buenas tardes ingeniera. Como QA Lead, mi responsabilidad fue coordinar la matriz completa de 88 pruebas y evaluar la interacción integral entre los tres subsistemas: que una acción iniciada por el estudiante en el portal público fluya hacia el tutor docente y culmine en el sistema central de UPS."*

#### 2. Estrategia de Pruebas (1.5 min)
> *"Cubrí los Cuadrantes **Q2, Q3 y Q4**:*  
> *- **Q2 (Integración E2E):** Validar la máquina de estados completa del proyecto.*  
> *- **Q3 (Aceptación):** 5 casos formales (`QA-ACC`) simulando usuarios reales sin intervención técnica.*  
> *- **Q4 (No Funcionales):** Evalué seguridad RBAC, rendimiento de consultas pesadas y resiliencia ante cortes."*

#### 3. Diseño de Casos de Prueba (1 min)
> *"Utilicé pruebas de transición de estados (*State Transition Testing*) y perfiles de usuario. Herramientas: PHPUnit, Postman, inspección de cabeceras HTTP y scripts en Bash/Python."*

#### 4. Demostración Práctica: Las 2 Pruebas Clave (3.5 min)
* **Prueba 1: `QA-INTG-02` — Ciclo E2E: Anteproyecto $\rightarrow$ 50 % $\rightarrow$ Memoria $\rightarrow$ Certificación**
  - **Propósito:** Comprobar que el sistema impida saltos de fase indebidos y exija los requisitos de cada etapa.
  - **Entrada:** Proyecto sintético en fase Anteproyecto intentando saltar a Certificación sin memoria aprobada ni horas requeridas.
  - **Resultado Esperado:** Bloqueo de transición con mensaje explicativo; no permite emitir constancia de horas.
  - **Resultado Observado (V2):** La máquina de estados deniega la operación con código controlado. Flujo validado etapa por etapa. Aprobada.
* **Prueba 2: `QA-ACC-01` — Auxiliar Completa Entrega y Aprobación de Memoria**
  - **Propósito:** Validación de aceptación: un usuario de negocio completa el flujo de revisión de memoria sin asistencia técnica.
  - **Entrada:** Expediente con memoria PDF subida; el auxiliar revisa observaciones y dictamina.
  - **Resultado Esperado:** Interfaz intuitiva, botones claros, confirmación de guardado y registro en auditoría.
  - **Resultado Observado (V2):** Flujo completado en 3 clics, auditoría registrada en base de datos. Aprobada.

#### 5. Principales Hallazgos (1.5 min)
> *"En V1, el rendimiento en la consulta de expedientes con más de 300 registros superaba los 2.5 segundos debido al problema de consultas N+1 en Eloquent. Se propuso e implementó carga ansiosa (*Eager Loading* con `with('estudiantes')`), reduciendo el tiempo de respuesta a 0.4 segundos en V2 (`QA-NF-02`)."*

#### 6. Reflexiones Finales (1 min)
> *"Coordinar la calidad de 6 desarrolladores en 3 repositorios exige rigor metodológico. El mayor aprendizaje fue implementar el ciclo V1/V2, demostrando con métricas cómo los defectos encontrados se tradujeron en mejoras tangibles del código."*

---

### INDIVIDUAL 3: Walter Bryan Romero Hernández (1:00 – 1:10 p. m.)
* **Módulo Evaluado:** Scrum Master y Backend Core UPS (`QA-INT-01` a `QA-INT-15`).
* **Responsabilidad:** 15 casos de prueba QA y gestión Scrum (`SCRUM-00..09`).

#### 1. Contexto del Proyecto (1.5 min)
> *"Buenas tardes ingeniera. Mi responsabilidad técnica abarcó el núcleo transaccional del Sistema 1 (`sigps-app`): el control de acceso, gestión de usuarios por roles y el ciclo de vida documental desde la inscripción hasta la memoria final.*  
> *Como Scrum Master, coordiné la sincronización del equipo mediante la herramienta `sigps-app` y la gestión del Sprint Backlog en Taiga."*

#### 2. Estrategia de Pruebas (1.5 min)
> *"Estructuré mis pruebas bajo los Cuadrantes **Q1 (Unitarias)** y **Q2 (Integración/Feature)**.*  
> *Implementé pruebas automatizadas en Laravel utilizando `Tests\TestCase` con transacciones de base de datos (`DatabaseTransactions`) para asegurar pruebas independientes e idempotentes sobre una base PostgreSQL aislada en Docker."*

#### 3. Diseño de Casos de Prueba (1 min)
> *"Apliqué partición de equivalencia y análisis de valores límite, diseñando escenarios positivos y casos negativos rigurosos (tokens vencidos, roles no autorizados). Cada test tiene aserciones sobre estados HTTP, registros en base de datos y eventos de auditoría."*

#### 4. Demostración Práctica: Las 2 Pruebas Clave (3.5 min)
* **Prueba 1: `QA-INT-01` — Autenticación y Protección de Rutas Privadas**
  - **Propósito:** Validar que usuarios sin credenciales activas no accedan al dashboard y que los roles se apliquen desde el middleware.
  - **Entrada:** Solicitud GET a `/dashboard` sin sesión; POST a `/login` con contraseña incorrecta; login con credenciales válidas.
  - **Resultado Esperado:** Redirección 302 a `/login` para no autenticados; error para contraseña inválida; 200 y sesión iniciada para credenciales válidas.
  - **Resultado Observado (V2):** Laravel Feature Test `test_qa_int_01_autenticacion` ejecutado en consola: 3 aserciones pasadas en 0.12 segundos. Aprobada.
* **Prueba 2: `QA-INT-12` — Recepción, Descarga y Aprobación de Memoria Final**
  - **Propósito:** Validar que la carga de memoria final persista el PDF sintético, genere hash de integridad y permita al auxiliar cambiar el estado del proyecto a 'Memoria Aprobada'.
  - **Entrada:** Proyecto `P-001` en estado '50 % Aprobado'; subida de `memoria_sintetica.pdf`; dictamen de aprobación por auxiliar.
  - **Resultado Esperado:** Archivo almacenado en disco privado; estado actualizado en base de datos; fecha de resolución registrada.
  - **Resultado Observado (V2):** Verificación de base de datos y UI coinciden al 100 %. Aprobada.

#### 5. Principales Hallazgos (1.5 min)
> *"En V1 detectamos que la sesión no invalidaba tokens anteriores al cerrar sesión en múltiples pestañas (`BUG-001`). Se implementó la revocación forzosa de sesión en el middleware de autenticación, resolviéndolo en V2."*

#### 6. Reflexiones Finales (1 min)
> *"Balancear el rol de Scrum Master y desarrollador backend me enseñó a valorar las pruebas automatizadas como salvaguarda: poder correr `php artisan test` antes de cada merge evitó regresiones costosas."*

---

### INDIVIDUAL 4: Cesar Alexander Garay Ortez (1:10 – 1:20 p. m.)
* **Módulo Evaluado:** Portal Estudiantil Autónomo (`QA-ALU-01` a `QA-ALU-15`).
* **Responsabilidad:** 15 casos de prueba QA y tareas de frontend estudiantil (`PORTAL-ALU-01..05`).

#### 1. Contexto del Proyecto (1.5 min)
> *"Buenas tardes ingeniera. Mi responsabilidad técnica se centró en el Sistema 3 (`sigps-student-portal`), el portal público y responsivo diseñado para que los estudiantes consulten el estado de su servicio social y accedan a los formatos F1–F8."*

#### 2. Estrategia de Pruebas (1.5 min)
> *"Mi estrategia abarcó **Q2 (Funcional)** y **Q3 (Usabilidad)**.*  
> *Al ser un portal de consulta pública sin login pesado, la estrategia priorizó la privacidad de datos (que un estudiante no acceda a datos sensibles de otro carnet) y la compatibilidad multidispositivo."*

#### 3. Diseño de Casos de Prueba (1 min)
> *"Diseñé pruebas de validación de entradas (expresiones regulares de carnet institucional), pruebas de enlace roto en la descarga de formatos y pruebas de renderizado responsive (360px a 1920px)."*

#### 4. Demostración Práctica: Las 2 Pruebas Clave (3.5 min)
* **Prueba 1: `QA-ALU-05` — Consulta de Estado con Carnet Válido vs. Inexistente**
  - **Propósito:** Verificar que el portal muestre información veraz ante un carnet registrado y un mensaje amigable y seguro ante un carnet no encontrado.
  - **Entrada:** Consulta 1: `E-001` (existente). Consulta 2: `XX00000` (inexistente).
  - **Resultado Esperado:** Consulta 1 muestra avance de horas y proyecto actual; Consulta 2 muestra alerta 'Carnet no registrado' sin filtrar errores SQL.
  - **Resultado Observado (V2):** Pantallas verificadas; tiempos de respuesta inferiores a 200 ms. Aprobada.
* **Prueba 2: `QA-ALU-10` — Descarga Íntegra de Formatos F1 a F8**
  - **Propósito:** Validar que los 8 formatos institucionales descarguen con sus tipos MIME correctos (`application/pdf`) y no devuelvan errores 404.
  - **Entrada:** Clic secuencial en los 8 botones de descarga del catálogo F1–F8.
  - **Resultado Esperado:** 8 descargas exitosas; archivos íntegros y legibles.
  - **Resultado Observado (V2):** Los 8 documentos se descargan con código HTTP 200 y tamaño correcto. Aprobada.

#### 5. Principales Hallazgos (1.5 min)
> *"En V1, cuando el estudiante realizaba una búsqueda con espacios al inicio o final del carnet, el sistema devolvía 'No encontrado' (`BUG-002`). Implementamos un sanitizador automático con `trim()` y conversión a mayúsculas, haciendo la búsqueda tolerante a errores de escritura."*

#### 6. Reflexiones Finales (1 min)
> *"Aprendí que la experiencia del usuario estudiantil depende de la claridad: no basta con que el backend responda, la interfaz debe comunicar claramente el estado del trámite en lenguaje sencillo."*

---

### INDIVIDUAL 5: Juan Antonio Sandoval Paiz (1:20 – 1:30 p. m.)
* **Módulo Evaluado:** Portal de Coordinadores y Tutores Docentes (`QA-COO-01` a `QA-COO-12`).
* **Responsabilidad:** 12 casos de prueba QA y apoyo de coordinación (`QA-COORD-01..06`).

#### 1. Contexto del Proyecto (1.5 min)
> *"Buenas tardes ingeniera. Mi responsabilidad fue asegurar la calidad del Sistema 2 (`sigps-admin-portal`), el entorno donde los Coordinadores de Carrera asignan tutores docentes y donde se ejecuta el flujo multinivel de aprobación documental."*

#### 2. Estrategia de Pruebas (1.5 min)
> *"Me concentré en el Cuadrante **Q2 (Integración de Procesos y Roles)**.*  
> *El punto neurálgico son las reglas de negocio de no-bypass: un coordinador no debe saltarse la revisión del tutor a menos que exista reasignación formal, y ningún documento puede enviarse a UPS sin el visto bueno de ambos roles."*

#### 3. Diseño de Casos de Prueba (1 min)
> *"Diseñé pruebas de control de acceso basado en roles (RBAC) y pruebas de flujo secuencial. Utilicé las suites automatizadas de Laravel Feature Tests en `tests/Feature/` para simular las interacciones sucesivas de tutor y coordinador."*

#### 4. Demostración Práctica: Las 2 Pruebas Clave (3.5 min)
* **Prueba 1: `QA-COO-12` — Flujo Completo de Aprobación Multinivel (Tutor $\rightarrow$ Coordinador $\rightarrow$ UPS)**
  - **Propósito:** Demostrar que la secuencia de aprobación documental se respeta estrictamente sin pérdida de estados ni saltos indebidos.
  - **Entrada:** Documento `D-001` en revisión; tutor `T-001` revisa y aprueba; pasa a bandeja del coordinador `C-001`; este emite dictamen favorable y remite a UPS.
  - **Resultado Esperado:** Cada transición cambia el estado del documento, registra la marca de tiempo, usuario y comentario en auditoría.
  - **Resultado Observado (V2):** Test automatizado `FlujoAprobacionMultinivelTest` pasa al 100 % con 8 aserciones consecutivas. Aprobada.
* **Prueba 2: `QA-COO-09` — Validación de Aprobación/Rechazo del Coordinador y Prevención de Bypass**
  - **Propósito:** Verificar que el sistema impida al coordinador aprobar un documento si el tutor no ha emitido su dictamen previo, y que el rechazo exija justificación obligatoria.
  - **Entrada:** Intento de aprobación directa por coordinador sobre un documento en estado 'Pendiente de Tutor'; intento de rechazo sin motivo.
  - **Resultado Esperado:** HTTP 403 / 422; mensaje de error requiriendo el dictamen previo del tutor y motivo no vacío.
  - **Resultado Observado (V2):** Regla de negocio blindada. El sistema rechaza la solicitud y no altera el expediente. Aprobada.

#### 5. Principales Hallazgos (1.5 min)
> *"En V1 encontramos que si se reasignaba un tutor mientras un documento estaba en revisión, el tutor anterior seguía viendo el documento en su bandeja (`BUG-003`). Corregimos las consultas con filtros dinámicos basados en la asignación activa (`ReasignacionTutorTest`), garantizando aislamiento estricto."*

#### 6. Reflexiones Finales (1 min)
> *"Probar flujos con múltiples actores exige pensar en todos los casos de borde. Este sprint nos enseñó a blindar las reglas de negocio en la capa de modelo y middleware, no solo en la interfaz visual."*

---

### INDIVIDUAL 6: César Enoc Aparicio Reyes (1:30 – 1:40 p. m.)
* **Módulo Evaluado:** Backend Expedientes, Prórrogas, Estadísticas y Regresión Negativa (`QA-INT-16` a `QA-INT-30`).
* **Responsabilidad:** 15 casos de prueba QA y soporte técnico (`TECH-APARICIO-01..02`).

#### 1. Contexto del Proyecto (1.5 min)
> *"Buenas tardes ingeniera. Mi responsabilidad técnica en `sigps-app` abarcó los procesos extraordinarios: registro y validación de prórrogas (`INT-HU-17`), ampliaciones de plazo (`INT-HU-16`), control del expediente documental, módulo de estadísticas de certificaciones (`INT-HU-24`) y las pruebas de regresión de casos negativos."*

#### 2. Estrategia de Pruebas (1.5 min)
> *"Mi estrategia cubrió **Q1 (Cálculo y Validación)** y **Q2 (Integración Robusta)**.*  
> *El foco central fue la **resiliencia del sistema**: asegurar que intentos de carga de archivos inválidos, fechas incongruentes o intentos de acceso cruzado entre expedientes sean manejados limpiamente sin comprometer la base de datos ni generar pantallas de error no controladas."*

#### 3. Diseño de Casos de Prueba (1 min)
> *"Apliqué análisis de valores límite para las fechas de vencimiento y cálculo de días, así como pruebas de inyección de archivos no compatibles (archivos ejecutables renombrados a PDF o con tamaño excedido). Utilicé PHPUnit y factories de Laravel para simular expedientes complejos."*

#### 4. Demostración Práctica: Las 2 Pruebas Clave (3.5 min)
* **Prueba 1: `QA-INT-17` — Registro y Validación de Prórrogas Extraordinarias**
  - **Propósito:** Validar que una prórroga solo modifique la fecha de vencimiento si cuenta con número de resolución oficial y fecha posterior a la actual.
  - **Entrada:** Intento de prórroga con fecha anterior a la vigente; intento sin resolución; prórroga válida con resolución de Junta Directiva.
  - **Resultado Esperado:** Rechazo con mensajes específicos en los primeros dos casos; actualización de fecha e inserción en historial en el caso válido.
  - **Resultado Observado (V2):** Validaciones de `FormRequest` aprobadas, historial persistido correctamente en tabla `historial_proyectos`. Aprobada.
* **Prueba 2: `QA-INT-26` — Rechazo de Archivo Inválido de Memoria sin Alterar Expediente**
  - **Propósito:** Comprobar que al cargar un archivo corrupto o no permitido (ej. archivo `.exe` con extensión cambiada a `.pdf` o mayor a 10 MB), el sistema lo rechace sin alterar el estado del expediente.
  - **Entrada:** Envío multipart con un archivo binario no PDF simulando memoria final.
  - **Resultado Esperado:** Respuesta de validación informando formato incompatible; el estado del proyecto se mantiene idéntico y no se crean archivos basura en disco.
  - **Resultado Observado (V2):** La validación MIME type de Laravel detiene la subida de forma segura; el expediente queda intacto. Aprobada.

#### 5. Principales Hallazgos (1.5 min)
> *"En V1, al consultar estadísticas con filtros por fechas vacías, el sistema generaba una excepción de SQL por ordenamiento nulo (`BUG-005`). Se agregaron cláusulas `when()` en el Query Builder de Laravel, logrando que el módulo de estadísticas maneje escenarios de cero resultados con total estabilidad."*

#### 6. Reflexiones Finales (1 min)
> *"Las pruebas negativas son tan o más importantes que las pruebas de camino feliz. Probar que el software sabe fallar de manera elegante y segura es lo que distingue a un sistema en fase de prototipo de un sistema listo para producción."*

---

## 5. SECCIÓN DE PREGUNTAS FRECUENTES (FAQ) Y RESPUESTAS TÉCNICAS

A continuación se consolidan las 12 preguntas más probables y exigentes por parte de la docente y el jurado evaluador, junto con la justificación técnica exacta que garantiza la máxima calificación en el criterio de **Argumentación y Respuesta (8 pts)**.

---

### FAQ 1: ¿Por qué el proyecto cuenta con 3 repositorios independientes y no un solo repositorio monolítico?
**Respuesta:**  
La separación en tres repositorios (`sigps-app`, `sigps-admin-portal` y `sigps-student-portal`) responde al principio arquitectónico de **Separación de Responsabilidades (*SoC*)** y aislamiento de dominios de seguridad:
1. `sigps-app` es el núcleo interno confidencial de Proyección Social, alojado en red interna con acceso exclusivo de personal administrativo y datos sensibles de auditoría.
2. `sigps-admin-portal` atiende a usuarios departamentales (coordinadores y tutores docentes) cuya lógica de aprobación y carga académica es independiente de la operativa de UPS.
3. `sigps-student-portal` es una aplicación de alta concurrencia y consulta pública orientada al alumno, que no debe tener acceso directo a la base de datos de administración ni compartir el mismo ciclo de despliegue.  
Esta arquitectura desacoplada permite escalar y mantener cada subsistema de manera independiente sin riesgo de caída global.

---

### FAQ 2: ¿Cómo se aplicó Scrum en el Sprint 2 y cómo se refleja en Taiga?
**Respuesta:**  
El Sprint 2 se planificó y gestionó de forma integral en Taiga con una capacidad de **73 Story Points distribuidos en 17 Historias de Usuario**:
- **Desglose de tareas:** Para dar cobertura a las US, se crearon **186 tareas técnicas**, divididas en:
  - 88 tareas de casos de prueba QA de catálogo (`QA-INT`, `QA-COO`, `QA-ALU`, `QA-INTG`, `QA-ACC`, `QA-NF`).
  - 71 tareas de desarrollo e ingeniería técnica (`-T01` a `-T05`).
  - 27 tareas de gestión Scrum, actas y documentación de calidad.
- **Seguimiento:** Se realizaron reuniones diarias (Daily Standups), se mantuvo el Burndown Chart actualizado y se cerraron el 100 % de las tareas (`Closed`) y el 100 % de las historias de usuario (`Done`), cumpliendo a cabalidad con el Sprint Goal.

---

### FAQ 3: ¿Por qué algunas tareas en Taiga registran fecha de cierre el 28 de noviembre si el sprint académico culminaba antes?
**Respuesta:**  
El desarrollo activo de las funcionalidades culminó según el cronograma previsto; sin embargo, en apego a las buenas prácticas de ingeniería de software y control de calidad, el equipo reservó la ventana del 26 al 28 de noviembre para:
1. La ejecución rigurosa del **Ciclo V2 de Pruebas**, verificando que los parches aplicados a los bugs de V1 estuvieran resueltos sin generar regresiones.
2. La validación en el entorno contenerizado de Docker de las pruebas no funcionales de concurrencia y resiliencia.
3. El congelamiento final de la versión (*Release Candidate*).  
Por tanto, las fechas de cierre documentan la culminación formal del ciclo de aseguramiento de calidad previo a la defensa.

---

### FAQ 4: En la rúbrica dice que el cuarto cuadrante y las no funcionales son opcionales. ¿Por qué decidieron implementarlas?
**Respuesta:**  
Aunque la rúbrica cataloga el cuarto cuadrante como opcional, como futuros ingenieros de sistemas consideramos indispensable validar la calidad integral del producto. Un sistema puede cumplir con todas sus reglas funcionales pero ser vulnerable a inyecciones, lento en consultas masivas o fallar ante la desconexión de servicios.  
Por ello implementamos las pruebas `QA-NF-01` a `QA-NF-07`, evaluando:
- Seguridad de roles y middleware (RBAC).
- Rendimiento y optimización de consultas SQL con carga ansiosa (*Eager Loading*).
- Resiliencia del contenedor ante caídas abruptas y persistencia de volúmenes de base de datos.
- Responsividad y accesibilidad móvil.  
Esto demuestra que el sistema está preparado para un entorno de producción real.

---

### FAQ 5: ¿Cuál es la diferencia exacta entre el ciclo de pruebas V1 y el ciclo V2?
**Respuesta:**  
- **Ciclo V1 (Detección de Defectos y Línea Base):** Se ejecutó la matriz completa de 88 pruebas sobre el incremento inicial del sprint. Este ciclo permitió descubrir 5 defectos críticos: problemas de codificación de caracteres en la exportación del MINED (`BUG-004`), concurrencia de sesiones (`BUG-001`), sensibilidad a espacios en la búsqueda de carnets (`BUG-002`), visibilidad residual en reasignación de tutores (`BUG-003`) y excepciones por ordenamiento nulo en estadísticas (`BUG-005`).
- **Ciclo V2 (Verificación de Corrección y No Regresión):** Tras la aplicación de los parches en el código fuente, se reejecutaron las pruebas directamente afectadas (pruebas de confirmación) y se corrió la suite automatizada sobre los módulos adyacentes (pruebas de regresión), certificando que todos los casos pasaron a estado **Aprobado** sin introducir nuevos defectos.

---

### FAQ 6: ¿Cómo garantizaron que las pruebas no alteraran ni expusieran datos reales de estudiantes?
**Respuesta:**  
El equipo aplicó una política estricta de **Protección de Datos y Privacidad**:
1. No se utilizó ningún dato real de estudiantes de la universidad.
2. Se construyeron seeders y fábricas de datos sintéticos controlados (`E-001`, `P-001`, etc.) que simulan expedientes completos pero sin correspondencia con personas reales.
3. Las pruebas automatizadas en Laravel utilizan el trait `DatabaseTransactions`, lo que significa que cada prueba corre dentro de una transacción que realiza un `rollback` inmediato al terminar, dejando la base de datos limpia e inalterada.

---

### FAQ 7: ¿Por qué el Portal Estudiantil permite consultar con carnet y no requiere usuario y contraseña?
**Respuesta:**  
El diseño del Portal Estudiantil responde estrictamente a la especificación funcional acordada en los PBIs originales:
- El objetivo fue brindar al estudiante una herramienta de **consulta pública inmediata y autoservicio** para verificar el avance de sus horas sociales y descargar formatos oficiales (F1–F8) desde cualquier dispositivo sin enfrentar bloqueos por contraseñas olvidadas o fallos de autenticación central.
- Para proteger la privacidad, el portal no expone datos personales sensibles (como números de teléfono, direcciones o notas académicas); únicamente muestra el progreso de horas y el estado del proyecto asociado al carnet consultado. La integración con autenticación institucional centralizada queda proyectada para una fase posterior.

---

### FAQ 8: ¿Cómo detectaron y resolvieron el problema de rendimiento en las consultas de expedientes?
**Respuesta:**  
Durante la prueba no funcional `QA-NF-02` (Rendimiento), al simular la carga del listado con más de 300 expedientes de estudiantes, el tiempo de respuesta superaba los 2.5 segundos.  
Al inspeccionar las consultas con Laravel Telescope y los registros de PostgreSQL, descubrimos el clásico problema de **Consultas N+1**: por cada expediente consultado, Eloquent realizaba una consulta adicional para obtener los datos del estudiante asociado (`300 + 1 consultas SQL`).  
**Solución:** Se implementó carga ansiosa (*Eager Loading*) utilizando `Expediente::with('estudiante')->paginate(15);`. Esto redujo la carga a exactamente **2 consultas SQL fijas**, bajando el tiempo de respuesta a menos de 0.4 segundos (una mejora de más del 80 % en eficiencia).

---

### FAQ 9: ¿Cómo se previene el bypass de aprobaciones en el Portal de Coordinadores y Tutores?
**Respuesta:**  
El sistema implementa **Políticas de Autorización de Laravel (*Policies*)** y verificación en capas:
1. En la base de datos, el documento cuenta con una máquina de estados finita: `Pendiente_Tutor` $\rightarrow$ `VistoBueno_Tutor` $\rightarrow$ `Aprobado_Coordinador` $\rightarrow$ `Enviado_UPS`.
2. El controlador valida que la acción solicitada coincida con el estado actual del registro. Si un coordinador intenta aprobar un documento que aún está en `Pendiente_Tutor`, el backend lanza una excepción HTTP 403 (Prohibido), impidiendo que cualquier manipulación en la interfaz web o mediante herramientas como Postman pueda saltarse el orden jerárquico.
3. Toda acción registra obligatoriamente en la tabla de auditoría el ID del usuario, fecha, hora, estado anterior y estado resultante.

---

### FAQ 10: ¿Qué herramientas se utilizaron para la automatización de pruebas y cómo se pueden reproducir?
**Respuesta:**  
- **Backend (PHP/Laravel):** Se utilizó **PHPUnit** y el entorno de pruebas integrado de Laravel (`Tests\Feature` y `Tests\Unit`), ejecutables mediante el comando `php artisan test`.
- **Integración y API:** Pruebas automatizadas de endpoints HTTP con assertions sobre códigos de estado, estructura JSON y mutaciones en base de datos.
- **Herramienta de Sincronización:** Las suites de pruebas automatizadas en PHPUnit y Node.js se ejecutan de forma nativa en cada repositorio mediante `php artisan test` y `npm test`, permitiendo a cualquier evaluador reproducir los resultados con un solo comando.  
Cualquier evaluador puede clonar el repositorio, configurar el archivo `.env.local` y correr la suite con un solo comando.

---

### FAQ 11: Si un estudiante sube un archivo con extensión `.pdf` que en realidad es un ejecutable o virus, ¿el sistema lo detecta?
**Respuesta:**  
Sí, esto fue validado en la prueba negativa `QA-INT-26`:
- El sistema no confía en la extensión del nombre del archivo proporcionada por el cliente.
- En el backend se implementó una regla de validación en el `FormRequest`: `'archivo' => 'required|file|mimes:pdf|max:10240'`.
- Laravel inspecciona el archivo mediante la extensión `fileinfo` de PHP, leyendo los primeros bytes del archivo (*Magic Bytes*) para determinar el verdadero tipo MIME. Si un archivo `.exe` fue renombrado como `memoria.pdf`, el validador detecta que su tipo MIME real es `application/x-dosexec` y rechaza la petición con código HTTP 422 (Unprocessable Entity) sin guardarlo en el servidor.

---

### FAQ 12: ¿Cuáles son las principales lecciones aprendidas y mejoras para futuros sprints?
**Respuesta:**  
1. **La importancia de probar temprano (*Shift-Left Testing*):** Descubrir los fallos de concurrencia y encoding en el ciclo V1 confirmó que esperar al final del desarrollo para probar multiplica el costo de corrección.
2. **Defensa en profundidad:** Validar tanto en frontend como en backend. Las validaciones visuales mejoran la experiencia de usuario, pero solo las validaciones en la capa de modelo y base de datos garantizan la integridad de la información.
3. **Automatización como catalizador:** Mantener una batería de pruebas automatizadas le dio al equipo la confianza necesaria para aplicar refactorizaciones y correcciones sin temor a romper funcionalidades previamente entregadas.


---

## 6. ANÁLISIS ESTRATÉGICO FODA POR SISTEMA

A continuación se presenta el diagnóstico estratégico FODA (Fortalezas, Oportunidades, Debilidades y Amenazas) para cada uno de los tres subsistemas evaluados en el Sprint 2:

---

### 6.1 SYS-01: Sistema Interno UPS (`sigps-app`)
*Núcleo transaccional de la Unidad de Proyección Social desarrollado en Laravel 11 y PostgreSQL 16.*

| Dimensión | Detalle Estratégico y Técnico |
|---|---|
| **Fortalezas (F)** | • Arquitectura MVC madura con Eloquent ORM y control estricto de acceso basado en roles (RBAC: Administrador vs. Auxiliar).<br>• Máquina de estados blindada para el ciclo de vida del servicio social (Inscripción $\rightarrow$ Anteproyecto $\rightarrow$ 50 % $\rightarrow$ Memoria Final).<br>• Amplia batería de pruebas de integración automatizadas en PHPUnit (`tests/Feature/`) con transacciones aisladas que garantizan idempotencia.<br>• Trazabilidad y auditoría completa de marcas de tiempo, usuarios y resoluciones en base de datos PostgreSQL. |
| **Oportunidades (O)** | • Exposición de una API REST centralizada y documentada para conectar de forma nativa a los otros dos portales en el siguiente sprint.<br>• Integración de firma electrónica institucional para emisión automatizada de certificaciones de servicio social.<br>• Generación de tableros analíticos e indicadores de impacto social para las autoridades universitarias. |
| **Debilidades (D)** | • Susceptibilidad al problema de consultas N+1 en listados masivos de expedientes si no se implementa carga ansiosa (*Eager Loading* con `with()`).<br>• La exportación institucional de datos quedó condicionada a la recepción de la plantilla oficial definitiva del MINED.<br>• Acceso restringido al personal de red interna, requiriendo configuración de túneles o VPN para soporte remoto. |
| **Amenazas (A)** | • Modificaciones imprevistas en los reglamentos universitarios o formatos oficiales del MINED que alteren la estructura de datos.<br>• Intentos de inyección de archivos o subidas maliciosas con extensiones falseadas (mitigado en backend con validación por *magic bytes*). |

---

### 6.2 SYS-02: Portal de Coordinadores y Tutores (`sigps-admin-portal`)
*Entorno administrativo departamental para la asignación docente y flujo multinivel de revisión documental.*

| Dimensión | Detalle Estratégico y Técnico |
|---|---|
| **Fortalezas (F)** | • Flujo multinivel secuencial blindado: el sistema impide al coordinador saltarse el dictamen técnico del tutor (*anti-bypass* jerárquico).<br>• Aislamiento estricto de bandejas documentales según la asignación activa de cada docente tutor.<br>• Dictámenes transparentes que exigen justificación obligatoria ante cualquier rechazo u observación de expediente.<br>• Pruebas de integración automatizadas en Laravel que certifican el recorrido del documento entre los tres actores. |
| **Oportunidades (O)** | • Implementar notificaciones automáticas por correo electrónico cuando un estudiante someta un documento para revisión.<br>• Integración directa con el sistema académico central de la UES para sincronizar la nómina docente y cargas académicas.<br>• Módulo de métricas de cumplimiento sobre tiempos de respuesta de los tutores en emitir dictámenes. |
| **Debilidades (D)** | • Dependencia directa de la sincronización de estados con el núcleo de Proyección Social.<br>• Complejidad en la gestión de reasignaciones docentes en caliente cuando un expediente ya está en proceso de revisión. |
| **Amenazas (A)** | • Sobrecarga y cuellos de botella en la bandeja de coordinadores durante los periodos de cierre de ciclo lectivo.<br>• Disparidad de criterios de evaluación entre tutores de distintas carreras por falta de una rúbrica digital estandarizada. |

---

### 6.3 SYS-03: Portal Estudiantil y Autoservicio (`sigps-student-portal`)
*Portal web público y responsivo para consulta de horas, catálogo de formatos oficiales y apoyo al estudiante.*

| Dimensión | Detalle Estratégico y Técnico |
|---|---|
| **Fortalezas (F)** | • Autoservicio sin fricción: el estudiante consulta su avance con su carnet sin contraseñas olvidadas ni inicios de sesión pesados.<br>• Totalmente responsivo y ligero (optimizado desde pantallas móviles de 360px hasta monitores de escritorio).<br>• Catálogo completo de formatos F1 a F8 descargables y checklist de seguimiento con persistencia en `sessionStorage`.<br>• Resiliencia operativa: continúa disponible para los alumnos incluso si la base de datos interna entra en mantenimiento. |
| **Oportunidades (O)** | • Habilitar la conexión mediante API directa con UPS para actualizar el avance de horas en tiempo real en una siguiente fase.<br>• Conversión a PWA (Progressive Web App) para permitir la consulta y llenado de bitácoras sin conexión a internet.<br>• Prellenado automático de datos del alumno en los formatos PDF antes de su descarga. |
| **Debilidades (D)** | • El checklist local depende de la caché del navegador (`sessionStorage`): si el alumno cambia de dispositivo, no conserva su avance local.<br>• No cuenta con autenticación individual institucional (se priorizó la consulta pública según PBI original).<br>• No permite al estudiante subir documentos directamente; funciona únicamente como portal de consulta y descarga. |
| **Amenazas (A)** | • Intentos de consultas automatizadas masivas de carnets (*scraping*), requiriendo limitadores de tasa (*rate limiters*) en el servidor web.<br>• Susceptibilidad a errores de escritura del alumno al ingresar su carnet (mitigado en V2 con sanitización `trim` y mayúsculas). |
