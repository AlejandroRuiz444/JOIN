# Objetivo 1 — Perfil JAC Priorizado
## Identificación del usuario de las Juntas de Acción Comunal para JOIN (Juntas Organizadas Integradas para Negocios)

**Reto de Innovación Alcaldía de Pereira 2026 · CIDT–UTP**
**Equipo INTEGRADAV** — Objetivo 1 elaborado por **Alejo y Cesar**
**Entregable:** `proyecto_final_trl3/01_identificacion_usuario_jac/perfil_jac_priorizado.md`
**Nivel de madurez:** TRL 3 (prototipo conceptual con arquitectura verificable)
**Fecha:** 19 de abril de 2026
**Versión:** 1.0 — base común para O2 (desafío/solución), O3 (implementación), O4 (formación), O5 (arquitectura)

---

## Tabla de contenido

1. Resumen ejecutivo
2. Alcance y propósito del perfil JAC dentro del entregable TRL 3
3. Metodología usada para construir el perfil
4. Segmentación priorizada de usuarios JAC
5. Barreras priorizadas por segmento
6. Contextos de uso (A, B, C) y su implicación operativa
7. Persona arquetípica y journey resumido
8. Matriz de priorización (Impacto × Urgencia × Factibilidad)
9. Requerimientos derivados para los siguientes objetivos
10. Riesgos y supuestos críticos
11. Checklist de validación (GO/NO-GO) del Objetivo 1
12. Preguntas abiertas para tutor/Alcaldía

---

## 1. Resumen ejecutivo

El Objetivo 1 establece quién es realmente el usuario JAC que JOIN debe servir y en qué condiciones lo hará. Pereira cuenta con más de 300 Juntas de Acción Comunal distribuidas en 19 comunas (urbanas, periurbanas y rurales), con dignatarios cuyo rango etario típico es 30–65 años, alfabetización digital media-baja, canal estable WhatsApp y disponibilidad horaria residual [fuente: base documental del proyecto]. El diagnóstico institucional reporta brechas de conectividad y formación digital, lo que invalida cualquier modelo que asuma conectividad universal. Esta heterogeneidad justifica una segmentación por rol (primario / secundario / operativo), por contexto de conectividad (A, B, C) y por madurez organizativa (inicial / intermedia / avanzada). Las seis barreras críticas —acceso, conectividad, movilidad, alfabetización digital, disponibilidad de tiempo y continuidad formativa— son priorizadas por impacto competitivo, urgencia de diseño y factibilidad TRL 3. El perfil queda listo para que O2 derive desafío, O3 derive modelo de implementación, O4 derive estrategia formativa y O5 derive arquitectura, sin ambigüedad.

---

## 2. Alcance y propósito del perfil JAC dentro del entregable TRL 3

### 2.1 Propósito

Este documento **no diseña arquitectura ni mockups**. Define con precisión el usuario y su contexto para que los Objetivos 2 a 7 del entregable final [fuente: `planning/roadmap.md`, §5 y `proyecto_final_trl3/README.md`] se construyan sobre una base común, verificable y defendible.

### 2.2 Alcance incluido

- Segmentación priorizada del usuario JAC (primario, secundario, operativo).
- Clasificación por contexto de conectividad y por madurez organizativa.
- Catálogo de barreras relevantes para TRL 3 con priorización estructurada.
- Persona arquetípica y journey síntesis de 24 semanas.
- Requerimientos derivados para los siguientes objetivos.

### 2.3 Alcance excluido (disciplina TRL 3)

- Diseño de arquitectura técnica, diagramas C4, mockups finales [fuente: `docs/constraints.md`, §1].
- Datos primarios de campo no presentes en el repositorio; cuando se requieran estimaciones, se marcan explícitamente como **Supuesto**.
- Despliegue, contratación o medición en campo [fuente: `docs/constraints.md`, §10].

### 2.4 Encaje con requerimientos oficiales

El Objetivo 1 cubre directamente el requerimiento **RF-24** (Definir identificación del usuario / perfil JAC) y aporta evidencia a **RF-18** (pertinencia social) y **RF-19** (facilidad de uso para la población objetivo) [fuente: `docs/requirements.md`, §4.2 y §4.5].

---

## 3. Metodología usada para construir el perfil

### 3.1 Principio rector

La construcción del perfil sigue un enfoque **documental y triangulado**, coherente con la disciplina TRL 3: no se inventan datos de campo y cada afirmación se ancla a una fuente verificable del repositorio o a un supuesto declarado.

### 3.2 Ruta metodológica aplicada

| Paso | Actividad | Fuente(s) del repo |
|---|---|---|
| 1 | Lectura obligatoria del marco maestro | `docs/JOIN preliminar.md` v2.4 |
| 2 | Revisión del reto oficial y la lógica de evaluación | `input/comunicaciones/REUNION RETOS ALCALDIA #01.txt`; `input/comunicaciones/CORREO PRESENTACION DE SOLUCIONES.txt`; `README.md` §4 |
| 3 | Análisis del problema, brechas y causas raíz | `docs/problem_analysis.md` §3–§5 |
| 4 | Identificación de stakeholders y expectativas por actor | `docs/stakeholders.md` §1–§2 |
| 5 | Verificación de restricciones TRL 3 y convocatoria | `docs/constraints.md` §1–§9 |
| 6 | Revisión de requerimientos funcionales y de aceptación | `docs/requirements.md` RF-24, RF-18, RF-19, RF-22 |
| 7 | Triangulación con benchmarks públicos | `docs/benchmark_research.md` §2–§4 |
| 8 | Encaje con estrategia y propuesta de valor | `strategy/winning_strategy.md`; `strategy/value_proposition.md` |
| 9 | Consistencia con hitos y distribución del equipo | `planning/roadmap.md` §5; `planning/milestones.md`; `planning/deliverables.md` A-01 |
| 10 | Declaración explícita de supuestos cuando falta dato | Este documento, §10 |

### 3.3 Criterio editorial

- Redacción formal, sin jerga innecesaria, lista para evaluación por jurado multidisciplinario [fuente: `docs/requirements.md`, RNF-02].
- Cada bloque del documento incluye referencia interna verificable.
- Cuando una cifra o comportamiento no está documentado en el repositorio, se marca como **Supuesto** y se aclara su papel (si es dato puntual, si es ilustrativo o si requiere validación en piloto).

---

## 4. Segmentación priorizada de usuarios JAC

### 4.1 Principio de segmentación

La segmentación combina tres ejes coherentes con la propuesta maestra [fuente: `docs/JOIN preliminar.md`, §4 y §6]:

1. **Rol en el ecosistema JOIN:** primario, secundario, operativo.
2. **Contexto de conectividad:** A (virtual completo), B (intermitente con movilización), C (sin conectividad estable).
3. **Madurez organizativa de la JAC y de la iniciativa productiva:** inicial, intermedia, avanzada.

Estos tres ejes son los mismos que el prototipo IA-1 aplica durante el perfilamiento conversacional por WhatsApp [fuente implícita: el MPC Principio 2 y el indicador de formación teórica, `docs/JOIN preliminar.md` §6.2 y §7.6].

### 4.2 Segmentos principales (usuario primario)

El **usuario primario** de JOIN son los **dignatarios y líderes activos de las JAC de Pereira (más de 300)** [fuente: base documental del proyecto; `README.md`, §1].

| Segmento P | Descripción | Rasgos operativos clave |
|---|---|---|
| **P1 · Dignatarios en funciones** | Presidente, secretario, tesorero, fiscal, vocales de la JAC con responsabilidad vigente | Liderazgo comunitario, vocería, decisión sobre movilización grupal, firma de evidencias |
| **P2 · Líderes comunitarios activos sin rol formal** | Personas con reconocimiento comunal que participan en iniciativas productivas sin necesariamente ser dignatarios | Alta motivación, baja disponibilidad horaria continua, interés en emprendimiento |
| **P3 · Participantes de iniciativas productivas vinculadas a la JAC** | Personas que se integran a la Iniciativa Comunal conformada tras la formación | Adopción reactiva, dependencia del liderazgo de la JAC para mantener continuidad |

Rasgos transversales de los tres segmentos [fuente: `docs/JOIN preliminar.md`, §4.1]:
- Rango etario 30–65 años.
- Smartphone básico y WhatsApp como canal estable.
- Alfabetización digital media-baja.
- Disponibilidad en horario residual (noches, fines de semana).
- Alta motivación comunitaria.

### 4.3 Segmentos secundarios (usuario secundario)

| Segmento S | Descripción | Necesidad principal |
|---|---|---|
| **S1 · Funcionarios Secretaría de Desarrollo Económico y Competitividad** | Tomadores de decisión de política pública | Datos agregados por comuna, sector y madurez para focalizar inversión [fuente: `docs/JOIN preliminar.md`, §4.2 y §5.1 Componente 1] |
| **S2 · CIDT-UTP y Vicerrectoría IIE** | Articulador académico y metodológico | Calidad técnica, innovación aplicada, transferencia de conocimiento [fuente: `docs/stakeholders.md`, §1] |
| **S3 · Asojuntas y estructura comunal municipal** | Representación gremial de las JAC | Respeto a la autonomía comunal (Ley 2166/2021) y coherencia con plan de desarrollo comunal |

### 4.4 Segmentos operativos (usuario operativo)

| Segmento O | Descripción | Función en JOIN |
|---|---|---|
| **O1 · RAI (Rol de Acompañamiento Institucional)** | Figura ampliada que puede provenir de CAFES, SENA, UTP-CIDT, IES u otras entidades del ecosistema | Define el indicador de formación teórica, recibe grupos movilizados, valida documentación en plataforma [fuente: `docs/JOIN preliminar.md`, §4.3; §7.6; §8.3] |
| **O2 · Nodo Cuádruple Hélice** | Instancia mensual de gobernanza (Estado + Academia + Empresa + Comunidad) bajo Ley 29/1990 | Valida matchmaking y asigna institución de acompañamiento pertinente [fuente: `docs/JOIN preliminar.md`, §5.1 Componente 3] |
| **O3 · Mesa de Escalamiento Productivo** | Mecanismo de on-ramp a fondos existentes (Fondo Emprender, Comunal Despega, FONAC) | Revisa preformulación de planes de negocio con el RAI [fuente: `docs/JOIN preliminar.md`, §5.1 Componente 4] |

### 4.5 Criterios de segmentación aplicados

- **Por rol y grado de agencia** (decisión vs. participación) — coherente con el Principio 6 del MPC (empoderamiento comunitario) [fuente: §6.2].
- **Por contexto de conectividad** (A, B, C) — coherente con el Principio 8 del MPC (inclusión activa) [fuente: §6.2].
- **Por madurez organizativa y de iniciativa productiva** (inicial / intermedia / avanzada) — coherente con el Principio 2 del MPC (andragogía) [fuente: §6.2].
- **Por sector productivo** (alimentos, confección, belleza, servicios, digital, agro) — variable auxiliar para matchmaking (IA-2), no para excluir participación [fuente implícita: prototipo IA-1, categoría `sector` en perfilamiento].
- **Por disponibilidad horaria declarada** (noche entre semana, sábado am/pm, domingo) — insumo para calendarización de píldoras formativas [fuente implícita: prototipo IA-1, categoría `horarios`].

### 4.6 Priorización operativa para el piloto

Para la Fase 1 de piloto (Meses 4–12, 10 JAC — una por comuna) [fuente: `docs/JOIN preliminar.md`, §13.3], la priorización operativa del equipo INTEGRADAV es:

| Orden | Segmento prioritario | Motivo |
|---|---|---|
| 1 | P1 · Dignatarios en funciones | Son el nodo que perfila y moviliza; sin ellos JOIN no opera (Principio 6 del MPC) |
| 2 | O1 · RAI | Habilitan el indicador de formación teórica como compuerta de calidad (§7.6) |
| 3 | P2 · Líderes activos sin rol formal | Masa crítica para conformar la Iniciativa Comunal (§8.1) |
| 4 | S1 · Funcionarios Alcaldía | Consumidores del Observatorio (§5.1 Componente 1); su adopción legitima el sistema |
| 5 | P3 · Participantes de iniciativas | Se incorporan una vez hay iniciativa comunal conformada |

---

## 5. Barreras priorizadas por segmento

Las barreras están documentadas en el marco maestro [fuente: `docs/JOIN preliminar.md`, §3 y §4.4] y en el análisis del problema [fuente: `docs/problem_analysis.md`, §4]. Se clasifican en seis categorías exigidas y se cruzan con los segmentos.

### 5.1 Catálogo consolidado de barreras

| # | Barrera | Evidencia documentada |
|---|---|---|
| B1 | **Acceso** | Los 7 CAFES están centralizados; transporte, logística y mínimos de asistencia excluyen a dignatarios rurales y periurbanos [§3, PROPUESTA] |
| B2 | **Conectividad** | 72% con acceso a internet, solo 38% con conexión estable, 56% sin formación digital formal (TEINCO 2024) [§3, PROPUESTA] |
| B3 | **Movilidad** | Transporte, tiempo de desplazamiento y disponibilidad limitan la asistencia a jornadas presenciales centralizadas [§3, PROPUESTA; §4.1, problem_analysis] |
| B4 | **Alfabetización digital** | Alfabetización media-baja; requiere interfaz conversacional que funcione como andamiaje (Principio 5 del MPC) [§4.1 y §6.2, PROPUESTA] |
| B5 | **Disponibilidad de tiempo** | Tiempo fragmentado, horario residual; incompatible con bloques extensos de formación [§4.1, PROPUESTA; Principio 3 MPC] |
| B6 | **Continuidad formativa** | Formación entregada como evento puntual, sin andragogía ni acompañamiento posterior; se registra asistencia sin adopción [§3 y §12.1, PROPUESTA; §4.2, problem_analysis] |

### 5.2 Matriz barrera × segmento

**Leyenda de severidad:** Alta (3) / Media (2) / Baja (1). Alta = bloqueo crítico sin el cual el segmento no puede participar en JOIN tal como fue concebido.

| Barrera | P1 Dignatarios | P2 Líderes | P3 Participantes | O1 RAI | S1 Funcionarios | Severidad agregada |
|---|---|---|---|---|---|---|
| B1 Acceso | 3 | 3 | 3 | 1 | 1 | Alta |
| B2 Conectividad | 3 | 3 | 3 | 1 | 1 | Alta |
| B3 Movilidad | 3 | 2 | 2 | 2 | 1 | Alta |
| B4 Alfabetización digital | 3 | 2 | 2 | 1 | 1 | Alta |
| B5 Disponibilidad de tiempo | 3 | 3 | 3 | 2 | 1 | Alta |
| B6 Continuidad formativa | 3 | 3 | 3 | 2 | 2 | Alta |

**Lectura clave:** las seis barreras son altas para todos los segmentos primarios (P1–P3). Esto justifica que JOIN no trate la inclusión como "modo degradado" sino como diseño de origen (Principio 8 del MPC) [fuente: §6.2, PROPUESTA].

### 5.3 Estrategia de mitigación por barrera (referencia para O3 y O4)

| Barrera | Mitigación en JOIN | Referencia |
|---|---|---|
| B1 Acceso | JAC como "centro operativo" y puente humano; no se exige presencia en CAFE central | §7.1 PROPUESTA; Principio 6 MPC |
| B2 Conectividad | Tres contextos de uso (A, B, C) diseñados como rutas iguales, no excepciones | §4.4 y §7 PROPUESTA; Principio 8 MPC |
| B3 Movilidad | Movilización organizada por la JAC solo cuando se supera el indicador teórico | §7.4 y §7.6 PROPUESTA |
| B4 Alfabetización digital | Interfaz conversacional WhatsApp + IA-1 Tutor JAC como andamiaje | Principio 5 MPC; §5.3 PROPUESTA |
| B5 Disponibilidad de tiempo | Microlearning de 15–20 min acumulable, horario declarado por el participante | Principio 3 MPC; §7.3 PROPUESTA |
| B6 Continuidad formativa | Evaluación formativa no sumativa + reintentos sin penalización + acompañamiento RAI continuo | Principio 4 MPC; §8.3 PROPUESTA |

---

## 6. Contextos de uso (A, B, C) y su implicación operativa

Los tres contextos están definidos en §4.4 y §7 del marco maestro [fuente: `docs/JOIN preliminar.md`]. A continuación se explicitan sus implicaciones operativas para el diseño posterior.

### 6.1 Definición canónica

| Contexto | Descripción | Estrategia de operación |
|---|---|---|
| **A** | Con conectividad + curso virtual | Proceso digital completo desde el dispositivo del participante |
| **B** | Con conectividad + curso requiere presencialidad | Teoría digital + movilización JAC a institución de acompañamiento para la parte práctica |
| **C** | Sin conectividad estable | Descarga offline del módulo + cuestionario físico gestionado por la JAC |

### 6.2 Implicación operativa por contexto

| Contexto | Canal principal | Rol de la JAC | Responsabilidad del RAI | Alerta crítica |
|---|---|---|---|---|
| A | WhatsApp + biblioteca digital | Registra, monitorea vigencia operativa | Define indicador teórico, recibe evidencia digital | Inactividad del participante, rezago de módulo |
| B | WhatsApp + sesiones presenciales programadas | Gestiona movilización al lograrse grupo mínimo | Confirma grupo mínimo, coordina práctica con institución acompañante | `movilizacion_preparar`, `grupo_minimo_confirmar` |
| C | Descarga offline + cuestionario físico + OCR | Actúa como puente humano; custodia evidencia física | Valida OCR de cuestionario escaneado, agenda descarga offline | `evidencia_vencida`, `sin_contacto` |

Referencia: §7.3, §7.4 y §7.5 del marco maestro; §9 (gobernanza dual del monitoreo) complementa el RACI por contexto.

### 6.3 Distribución estimada para el piloto

**Supuesto declarado (S-01):** en el piloto con 10 JAC (una por comuna), se espera una distribución aproximada del orden 50% Contexto A, 30% Contexto B, 20% Contexto C. Esta estimación es coherente con el indicador **I-12 · Cuestionarios físicos gestionados ≥ 20% del total** definido en §12.3 del marco maestro. La distribución real deberá confirmarse con la caracterización TEINCO por comuna en Fase 0 (Diseño, Meses 0–3) y ajustarse antes de Fase 1 (Piloto).

### 6.4 Principio de no degradación

JOIN no trata al Contexto C como "modo reducido". Se diseña para que el alcance formativo y la trazabilidad del proceso sean equivalentes en los tres contextos, cambiando únicamente el **medio** (digital, presencial, físico) [fuente: §6.2 Principio 8 MPC; §7.5 PROPUESTA]. Esta es una decisión pedagógica y ética que debe respetarse en O3, O4 y O5.

---

## 7. Persona arquetípica y journey resumido

### 7.1 Persona arquetípica

**María** — persona arquetípica del usuario primario documentada en el marco maestro [fuente: `docs/JOIN preliminar.md`, §4.1 y §10].

| Atributo | Valor | Fuente |
|---|---|---|
| Edad | 52 años | §4.1 PROPUESTA |
| Rol | Presidenta de la JAC del barrio El Remanso | §4.1 PROPUESTA |
| Experiencia comunitaria | Alta | §4.1 PROPUESTA |
| Experiencia digital | Media-baja | §4.1 PROPUESTA |
| Canal estable | WhatsApp en smartphone básico | §4.1 PROPUESTA |
| Disponibilidad declarada | Noches entre semana y sábado am (ilustrativo) | Coherente con §4.1 y prototipo IA-1 casos de prueba |
| Motivación central | Transformar su barrio a partir de iniciativas productivas reales | §10 PROPUESTA (caso 24 semanas) |

### 7.2 Journey síntesis de 24 semanas

Resumen narrativo del recorrido canónico definido en §10 del marco maestro. Este journey es la referencia de experiencia que O3 (implementación), O4 (formación) y O6 (prototipo) deben honrar.

| Fase | Ventana | Hito central | Principio MPC dominante |
|---|---|---|---|
| A · Descubrimiento y onboarding | Días 1–7 | "Hola" al WhatsApp → consentimiento Ley 1581/2012 → diagnóstico conversacional de 8 preguntas | P2 Andragogía |
| B · N1 Diagnóstico y Fundamentos | Semanas 1–4 | Microlearning diario + IA-1 Tutor JAC + autoevaluación formativa | P3 Microlearning / P4 Evaluación formativa |
| C · N2–N3 Registro de Iniciativa | Semanas 5–18 | Caracterización por IA-3 + Matchmaking por IA-2 + acompañamiento RAI asignado por el Nodo | P1 Situado / P6 Empoderamiento / P7 Proyectos reales |
| D · N4 Escalamiento | Semanas 19–24 | IA-4 preformulación de plan de negocio + Mesa de Escalamiento + postulación a Fondo Emprender | P7 Proyectos reales / P4 Evaluación formativa |

**Resultado tangible a 24 semanas:** dignataria formada con adopción real, iniciativa caracterizada y visible, RAI activo con trazabilidad completa, postulación oficial radicada [fuente: §10 PROPUESTA].

### 7.3 Interpretación por segmento

- **P1 Dignatarios:** recorren el journey completo y son los "anclajes" de su JAC. Son los que decidirán si movilizan a su comunidad a la parte práctica (Contexto B).
- **P2 Líderes activos sin rol formal:** pueden completar el journey individual pero requieren la cobertura administrativa de un dignatario P1 para movilizaciones y firmas de evidencia.
- **P3 Participantes:** entran al journey en Fase C (Semana 6 en adelante) cuando se conforma la Iniciativa Comunal; su ciclo se centra en N3–N4.
- **O1 RAI:** no recorre el journey; se integra desde Semana 14 como figura de acompañamiento técnico.
- **S1 Funcionarios:** consumen indicadores y dashboard público, no recorren journey.

---

## 8. Matriz de priorización (Impacto × Urgencia × Factibilidad)

### 8.1 Marco de priorización

- **Impacto (I):** magnitud del efecto sobre el objetivo del reto (fortalecer capacidades JAC en asociatividad, emprendimiento y generación de valor) [fuente: `README.md`, §1].
- **Urgencia (U):** necesidad de resolver la barrera o atender al segmento antes del cierre TRL 3 y del piloto.
- **Factibilidad (F):** probabilidad de abordar el elemento dentro del alcance TRL 3 con los recursos previstos [fuente: `docs/constraints.md`, §1 y §8].

**Escala:** 1 (bajo), 2 (medio), 3 (alto). **Prioridad compuesta = I × U × F** (rango 1–27).

### 8.2 Matriz de priorización por segmento

| Segmento | I | U | F | Prioridad | Clasificación |
|---|---|---|---|---|---|
| P1 · Dignatarios en funciones | 3 | 3 | 3 | 27 | Crítica — centro del piloto |
| O1 · RAI | 3 | 3 | 2 | 18 | Crítica — requiere acuerdo con CAFES/SENA/UTP |
| P2 · Líderes activos sin rol formal | 3 | 2 | 3 | 18 | Alta — masa crítica para Iniciativa Comunal |
| S1 · Funcionarios Alcaldía | 2 | 3 | 3 | 18 | Alta — legitimación institucional del Observatorio |
| O2 · Nodo Cuádruple Hélice | 3 | 2 | 2 | 12 | Alta — depende de Ley 29/1990 y convenios |
| P3 · Participantes | 2 | 2 | 3 | 12 | Media — se activa tras conformación de iniciativa |
| S3 · Asojuntas | 2 | 2 | 3 | 12 | Media — clave para legitimidad comunal |
| S2 · CIDT-UTP | 2 | 2 | 3 | 12 | Media — aliado natural como encargado de datos |
| O3 · Mesa de Escalamiento | 3 | 1 | 2 | 6 | Media-baja — activa en Semanas 19–24 |

### 8.3 Matriz de priorización por barrera

| Barrera | I | U | F | Prioridad | Clasificación |
|---|---|---|---|---|---|
| B2 Conectividad | 3 | 3 | 3 | 27 | Crítica — justifica los tres contextos |
| B6 Continuidad formativa | 3 | 3 | 3 | 27 | Crítica — justifica MPC y RAI |
| B4 Alfabetización digital | 3 | 3 | 3 | 27 | Crítica — justifica WhatsApp + IA-1 como andamiaje |
| B5 Disponibilidad de tiempo | 3 | 3 | 3 | 27 | Crítica — justifica microlearning |
| B1 Acceso | 3 | 2 | 3 | 18 | Alta — justifica JAC como centro operativo |
| B3 Movilidad | 3 | 2 | 2 | 12 | Alta — justifica que la movilización sea condicional al indicador teórico |

### 8.4 Conclusión de la priorización

Las cuatro barreras con prioridad compuesta máxima (B2, B4, B5, B6) son precisamente las que el diseño de JOIN ataca de forma estructural mediante el MPC y la arquitectura de tres contextos. Esta coherencia entre priorización y solución propuesta es un **activo competitivo evaluable** frente a jurado [fuente: `strategy/winning_strategy.md`, §2–§4].

---

## 9. Requerimientos derivados para los siguientes objetivos

Cada requerimiento derivado está formulado como instrucción accionable para que O2, O3, O4, O5, O6 y O7 avancen sin ambigüedad.

### 9.1 Requerimientos para Objetivo 2 — Desafío de la solución

- **R2.1** La declaración del desafío debe articularse sobre los tres segmentos primarios (P1, P2, P3) y sus barreras Altas, no sobre un "usuario genérico".
- **R2.2** El alcance debe excluir explícitamente la creación de programas o infraestructura nueva [fuente: §1 PROPUESTA; `strategy/value_proposition.md`].
- **R2.3** La narrativa debe posicionar a la JAC como **centro operativo**, no como destinatario pasivo (Principio 6 MPC).
- **R2.4** La declaración de desafío debe ser defendible en menos de 2 minutos de pitch [fuente: `strategy/winning_strategy.md`, §6].

### 9.2 Requerimientos para Objetivo 3 — Modelo de implementación en comunidad

- **R3.1** El modelo debe operar en los tres contextos (A, B, C) con **rutas iguales en alcance**, no degradadas.
- **R3.2** La JAC debe aparecer como actor operativo con cuatro funciones explícitas: perfilar, movilizar, monitorear, conectar.
- **R3.3** La separación de dominios del monitoreo (JAC → vigencia operativa / RAI → trazabilidad documental) debe formalizarse [fuente: §9 PROPUESTA].
- **R3.4** La ruta debe incluir un on-ramp desde la formación hasta la postulación a fondos existentes (Fondo Emprender, Comunal Despega, FONAC).
- **R3.5** El modelo debe respetar la Ley 743/2002 y la Ley 2166/2021 (autonomía de las JAC) y la Ley 29/1990 para el Nodo Cuádruple Hélice.

### 9.3 Requerimientos para Objetivo 4 — Estrategia de formación

- **R4.1** La estrategia debe adherir explícitamente a los 8 principios del MPC [fuente: §6 PROPUESTA].
- **R4.2** La unidad mínima de formación debe ser un **microlearning de 15–20 minutos** accionable y acumulable (Principio 3).
- **R4.3** La evaluación debe ser **formativa, no sumativa**, con reintentos sin penalización (Principio 4).
- **R4.4** El **indicador de formación teórica** definido por el RAI debe ser la compuerta de calidad antes de movilización (§7.6 PROPUESTA).
- **R4.5** El contenido debe estar disponible en los tres contextos (WhatsApp, presencial híbrido, descarga offline + cuestionario físico) sin reducir alcance (Principio 8).
- **R4.6** La estrategia debe contemplar las tres ramas del roadmap formativo: administrativo, emprendimiento, formación para el trabajo [fuente: §5.1 Componente 2 PROPUESTA].

### 9.4 Requerimientos para Objetivo 5 — Arquitectura funcional

- **R5.1** La arquitectura debe permitir **perfilamiento conversacional por WhatsApp** sin exigir competencia digital previa.
- **R5.2** Debe contemplar los 5 servicios de IA con sus salvaguardas éticas [fuente: §5.3 PROPUESTA].
- **R5.3** Debe incluir una **biblioteca de contenidos descargables** para soportar el Contexto C.
- **R5.4** Debe soportar OCR/STT para evidencia física y notas de voz [fuente: herramienta `evidencia_recibir` del prototipo IA-1; `artifacts/prototipo_ia1/04_herramientas.md`].
- **R5.5** Debe incluir un catálogo de alertas operativas trazables por actor (JAC, RAI, Nodo) [fuente: `artifacts/matrices/03_alertas_continuidad.md`].
- **R5.6** La arquitectura debe cumplir Ley 1581/2012 con consentimiento explícito, cifrado en tránsito y en reposo y derechos ARCO [fuente: §16.1 PROPUESTA].

### 9.5 Requerimientos para Objetivo 6 — Prototipo conceptual

- **R6.1** Los mockups deben ejemplificar los tres contextos (A, B, C) con equivalencia funcional visible.
- **R6.2** El prototipo conversacional debe reflejar el system prompt del Tutor JAC y el grafo de 15 nodos [fuente: `artifacts/prototipo_ia1/01_system_prompt.md` y `02_grafo_conversacion.md`].

### 9.6 Requerimientos para Objetivo 7 — Sostenibilidad básica

- **R7.1** La sostenibilidad debe explicitar el modelo de cofinanciación cruzada que reduce costo fiscal neto frente a alternativas que parten de cero [fuente: §11 diferencial 14 PROPUESTA].
- **R7.2** Debe proponer criterios paso/no paso por fase TRL (F0 a F4) [fuente: §13.3 PROPUESTA].

---

## 10. Riesgos y supuestos críticos

### 10.1 Riesgos

| ID | Riesgo | Impacto | Mitigación |
|---|---|---|---|
| R-01 | Que el perfilamiento conversacional falle por alfabetización digital muy baja en subgrupo de P1 | Exclusión de dignatarios rurales | IA-1 como andamiaje progresivo; JAC como asistente humano para primer onboarding |
| R-02 | Que la JAC no tenga capacidad real de operar el Contexto C (custodia de cuestionarios físicos, movilización) | Cuello de botella en territorio C | Definir mínimos operativos para cada JAC antes de aceptarla en piloto; protocolo de contingencia con Asojuntas |
| R-03 | Que el RAI no pueda definir un indicador teórico homogéneo entre instituciones acompañantes distintas | Inconsistencia de compuertas de calidad | Plantilla común del indicador en `artifacts/matrices/02_indicadores_formacion_teorica.md`; validación en Nodo Cuádruple Hélice |
| R-04 | Que los funcionarios S1 no adopten el dashboard del Observatorio y sigan operando por silos | Pérdida del valor de política pública | Vincular el Observatorio a un uso concreto del Plan de Desarrollo y reporte al Concejo |
| R-05 | Que la heterogeneidad de madurez entre JAC genere cohortes no comparables | Dificultad de evaluación del piloto | Diagnóstico de madurez en Fase A del journey y asignación de ruta personalizada |
| R-06 | Que la convocatoria evalúe "tecnología" por encima de "implementación" y el diferencial de JOIN se pierda | Menor puntaje en innovación si se interpreta como baja sofisticación | Reforzar narrativa "orquestación > producto" en pitch y soportar con MPC y RAI como diferenciales defendibles [fuente: `strategy/winning_strategy.md`, §2] |

### 10.2 Supuestos críticos

| ID | Supuesto | Base documental | Acción de validación |
|---|---|---|---|
| S-01 | Distribución estimada del piloto: 50% A / 30% B / 20% C | Coherente con I-12 ≥ 20% (PROPUESTA §12.3) | Caracterización TEINCO por comuna en Fase 0 |
| S-02 | Rango etario 30–65 años cubre > 80% de dignatarios en funciones | PROPUESTA §4.1 | Revisión con Asojuntas en Fase 0 |
| S-03 | WhatsApp es canal estable incluso para parte de Contexto C (acceso esporádico) | PROPUESTA §7.5 | Prueba de entrega diferida en mockups de piloto |
| S-04 | Los 7 CAFES están dispuestos a actuar como fuentes de RAI | `docs/benchmark_research.md` §2.1; PROPUESTA §1 | Acuerdo operativo con Secretaría de Desarrollo Económico |
| S-05 | La UTP-CIDT puede actuar como encargado de datos bajo Ley 1581/2012 | PROPUESTA §16.1 | Acuerdo formal de UTP como encargado |
| S-06 | El 20% mínimo de cuestionarios físicos es gestionable por la JAC con soporte de OCR | PROPUESTA §12.3 I-12; prototipo IA-1 Caso 3 | Ensayo de OCR con cuestionario piloto en Fase 0 |
| S-07 | El indicador de formación teórica puede homogeneizarse entre CAFES, SENA, UTP e IES | PROPUESTA §7.6 | Convocar Nodo para validación de plantilla en Mes 2 |

### 10.3 Principio de disciplina TRL 3

Ningún riesgo se declara "resuelto". Todos están **acotados y mitigables** dentro del alcance conceptual; su resolución definitiva corresponde a TRL 4+ [fuente: `docs/constraints.md`, §1 y §10].

---

## 11. Checklist de validación (GO/NO-GO) del Objetivo 1

La validación es **binaria por fila**. El Objetivo 1 está en estado **GO** solo si todas las filas están marcadas Sí.

| # | Criterio de validación | Sí/No |
|---|---|---|
| C-01 | Se identifican los tres roles de usuario (primario, secundario, operativo) con segmentos específicos dentro de cada uno | Sí |
| C-02 | Se declaran los tres contextos de uso (A, B, C) con implicación operativa por contexto | Sí |
| C-03 | Se enumeran las 6 barreras requeridas (acceso, conectividad, movilidad, alfabetización digital, tiempo, continuidad formativa) con evidencia documental | Sí |
| C-04 | Se presenta matriz de priorización Impacto × Urgencia × Factibilidad para segmentos y para barreras | Sí |
| C-05 | Se incluye persona arquetípica (María) y journey síntesis alineado al caso de 24 semanas del marco maestro | Sí |
| C-06 | Se derivan requerimientos explícitos para O2, O3, O4, O5, O6 y O7 | Sí |
| C-07 | Se declaran supuestos explícitos cuando un dato no está en el repositorio | Sí |
| C-08 | Cada afirmación crítica se sustenta con referencia interna verificable | Sí |
| C-09 | El documento respeta disciplina TRL 3 (no diseña arquitectura ni mockups) | Sí |
| C-10 | El documento cubre RF-24 y aporta evidencia a RF-18 y RF-19 | Sí |
| C-11 | Se identifica riesgo competitivo R-06 y se define vía de mitigación en pitch | Sí |
| C-12 | El documento queda firmado y fechado, listo para usarse como referencia común por los seis integrantes del equipo | Sí |

**Estado del Objetivo 1:** **GO** — base lista para que O2 a O7 avancen sin ambigüedad sobre quién es el usuario JAC y en qué condiciones se le sirve.

---

## 12. Preguntas abiertas para tutor/Alcaldía

Las siguientes preguntas se formulan únicamente para lo que **no puede resolverse con el material del repositorio** y cuya resolución tiene valor estratégico para el pitch o el piloto.

| # | Pregunta | Destinatario sugerido | Qué desbloquea |
|---|---|---|---|
| Q-01 | ¿Existe data oficial reciente por comuna sobre cobertura de conectividad que permita validar la distribución estimada 50/30/20 (A/B/C)? | Secretaría de Desarrollo Económico + TEINCO | Calibrar S-01 y el indicador I-12 antes de Fase 1 |
| Q-02 | ¿Cuál es el criterio oficial actual para medir "madurez" de una JAC en el municipio (si existe)? | Asojuntas / Secretaría de Desarrollo Comunitario | Homogeneizar la clasificación inicial / intermedia / avanzada |
| Q-03 | ¿Pueden los 7 CAFES aportar talento humano formal con Rol RAI dentro del convenio Ley 29/1990, o se requiere una figura contractual adicional? | Alcaldía + CIDT | Estabilidad del segmento O1 en TRL 4+ |
| Q-04 | ¿Hay preferencia institucional sobre cuáles 10 JAC serían las priorizadas en Fase 1 (una por comuna) o el equipo INTEGRADAV puede proponer criterios? | Alcaldía | Cerrar el diseño del piloto sin ambigüedad |
| Q-05 | ¿Existe disposición de Asojuntas para actuar como validador del consentimiento comunal agregado bajo Ley 2166/2021, además del consentimiento individual Ley 1581/2012? | Asojuntas | Blindaje legal-ético del modelo |

---

## 13. Cierre del Objetivo 1

El perfil JAC priorizado queda documentado con rigor TRL 3, trazabilidad completa al repositorio y marcaje explícito de supuestos. El usuario central de JOIN es el **dignatario en funciones** de una JAC de Pereira, operando en alguno de los tres contextos de conectividad, con acompañamiento técnico del RAI y bajo la gobernanza del Nodo Cuádruple Hélice. Sobre esta base común el equipo puede avanzar a:

- **Objetivo 2** — Desafío de la solución (responsables: Jannin y Mariana).
- **Objetivo 3** — Modelo de implementación en comunidad (responsables: Jannin y Mariana; cierre con O1 validado y O2 aprobado).
- **Objetivo 4** — Estrategia de formación (responsables: Jannin y Mariana).
- **Objetivo 5** — Arquitectura funcional (responsables: Alejo y Cesar; requiere O1–O4 cerrados).

[Fuente de la asignación: `planning/roadmap.md`, §5 y §6.]

---

**Documento preparado por:** Alejo y Cesar — Equipo INTEGRADAV
**Fecha de consolidación:** 19 de abril de 2026
**Versión:** 1.0 — GO para referencia común del equipo
**Referencias primarias:**
- `docs/JOIN preliminar.md` v2.4 (marco maestro)
- `docs/problem_analysis.md`, `docs/requirements.md`, `docs/constraints.md`, `docs/stakeholders.md`, `docs/benchmark_research.md`
- `planning/roadmap.md`, `planning/milestones.md`, `planning/deliverables.md`
- `strategy/winning_strategy.md`, `strategy/value_proposition.md`
- `input/comunicaciones/REUNION RETOS ALCALDIA #01.txt`, `input/comunicaciones/CORREO PRESENTACION DE SOLUCIONES.txt`
- `artifacts/matrices/02_indicadores_formacion_teorica.md`, `artifacts/matrices/03_alertas_continuidad.md`, `artifacts/matrices/04_mapeo_metas_publicas.md`
- `artifacts/prototipo_ia1/01_system_prompt.md`, `02_grafo_conversacion.md`, `03_casos_prueba.md`, `04_herramientas.md`
