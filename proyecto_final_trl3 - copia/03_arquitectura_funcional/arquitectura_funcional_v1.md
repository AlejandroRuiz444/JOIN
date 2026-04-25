# Objetivo 5 - Arquitectura o Esquema Funcional (TRL 3)

**Solucion:** JOIN - Juntas Organizadas Integradas para Negocios  
**Numeracion oficial:** O5 segun `planning/roadmap.md` (la carpeta local usa prefijo `03_`)  
**Estado:** Borrador tecnico para integracion al documento unificado final

## A) Resumen ejecutivo
La arquitectura funcional de JOIN define como opera el sistema de extremo a extremo para usuarios JAC en condiciones reales de conectividad (A/B/C), sin cerrar aun una implementacion tecnica definitiva. En TRL 3, su valor principal es demostrar coherencia entre problema, actores, flujos, reglas de decision y resultados esperados.  
El diseno se apoya en dos principios no negociables: (1) la JAC es centro operativo, no receptor pasivo; (2) la inclusion no se trata como modo degradado, por eso A/B/C mantienen alcance equivalente y cambia solo el medio.  
La arquitectura incorpora la decision pedagogica ya consolidada por O4: WhatsApp se usa para onboarding y alfabetizacion digital, mientras las ramas administrativa, emprendimiento y formacion para el trabajo operan principalmente en plataforma.  
La compuerta teorica definida por RAI controla la transicion a practicas y escalamiento, y evita movilizacion sin preparacion minima.  
La capa IA (IA-1 a IA-5) funciona como andamiaje bajo supervision humana obligatoria, con separacion clara de responsabilidades entre JAC (vigencia operativa) y RAI (trazabilidad documental).  
Con esto, O5 queda listo para habilitar O6 (prototipo) y alimentar O7 (sostenibilidad), con supuestos explicitos donde O2/O3 aun no estan cerrados.

## B) Alcance (incluye/excluye)
**Incluye en TRL 3**
- Definicion de modulos funcionales, relaciones y flujo end-to-end por contexto A/B/C.
- Reglas de negocio clave: compuerta teorica, alertas, escalamiento, gobernanza dual.
- Roles y responsabilidades de JAC, RAI, Alcaldia, Nodo, plataforma e IA.
- Trazabilidad minima a RF/RNF y metas M1/M2/M3.

**Excluye en TRL 3**
- Seleccion final de stack, despliegue productivo y SLA contractuales definitivos.
- Integraciones cerradas con sistemas externos de Alcaldia o fondos.
- Automatizacion de decisiones criticas sin validacion humana.

## C) RACI simplificado
Leyenda: `R` responsable directo, `A` accountable final, `C` consulta, `I` informado.

| Proceso funcional | JAC | RAI | Alcaldia | Plataforma JOIN | IA | Nodo |
|---|---|---|---|---|---|---|
| Onboarding y perfilamiento inicial | A | I | I | R | R | I |
| Alfabetizacion digital por WhatsApp | A | C | I | R | R | I |
| Formacion en plataforma (4 ramas: Administrativa, Emprendimiento, Formacion trabajo; Alfa Digital por WhatsApp) | C | A | I | R | C | I |
| Compuerta teorica (avance/no avance) | C | A | I | R | C | I |
| Movilizacion practica (B/C) | A | R | I | C | I | C |
| Caracterizacion/recaracterizacion | C | A | I | R | R | C |
| Matchmaking y asignacion acompanamiento | C | C | I | R | R | A |
| Seguimiento y alertas continuidad | A | A | I | R | R | C |
| Analitica territorial y reporte metas | I | C | A | R | R | I |
| Escalamiento productivo | C | R | C | C | C | A |

Anexo ampliado: `artifacts/matrices/06_raci_ampliado_o5.md`.

## D) Componentes funcionales de JOIN

### D.0 Cuatro componentes institucionales

JOIN se estructura sobre cuatro componentes institucionales definidos en `docs/JOIN preliminar.md §5.1` y validados conceptualmente en el Modelo de Implementación en Comunidad (O6 §4.1). La capa digital y la IA contextual soportan estos componentes; no los reemplazan.

| Componente | Naturaleza | Módulos digitales que lo soportan | Referencia |
|---|---|---|---|
| **C1 · Observatorio Comunal de Iniciativas Productivas** | Instrumento de datos para identificar, caracterizar y georreferenciar JAC e iniciativas productivas. Convierte a la Secretaría en decisora con evidencia por comuna | Onboarding y perfilamiento JAC · Analítica territorial (IA-5) · Seguimiento y alertas | JOIN prelim §5.1 C1 · O6 §4.1 |
| **C2 · Ruta de Valor Comunal** | Trayectoria formativa en 4 ramas × 3 contextos. Es el componente que el prototipo demuestra funcionalmente en TRL 3 | Formación adaptativa · Evaluación y compuerta teórica · Caracterización/recaracterización | JOIN prelim §5.1 C2 · O4 MPC · diagramas 06–11 |
| **C3 · Nodo de Articulación Cuádruple Hélice** | Instancia de gobernanza con sesión mensual fija (Ley 29/1990 + Decreto 393/1991). Conecta demanda JAC con oferta institucional (Estado, Academia, Empresa, Comunidad). Convierte cuádruple hélice de retórica a mecánica operativa | Matchmaking y asignación RAI (IA-2) · Escalamiento y gobernanza | JOIN prelim §5.1 C3 · O6 §4.1 |
| **C4 · Mesa de Escalamiento Productivo** | Mecanismo de preparación y conexión de iniciativas maduras con instrumentos existentes: Fondo Emprender SENA, Comunal Despega MinInterior, FONAC, convocatorias Alcaldía. No es un fondo nuevo: es el on-ramp que falta | Escalamiento y gobernanza · IA-4 Asistente postulación · lifecycle diagrama 11 | JOIN prelim §5.1 C4 · diagrama 11 |

> **TRL 3:** C2 (Ruta de Valor Comunal) está completamente arquitecturado en este paquete. C1, C3 y C4 tienen módulos funcionales definidos pero su constitución operativa requiere formalización jurídica e institucional (SUPUESTO O3-01). No se promete activación de C3/C4 como parte del entregable TRL 3 — O6 §2.2.

### D.1 Módulos funcionales digitales

| Modulo funcional | Entrada principal | Salida principal | Responsable primario |
|---|---|---|---|
| Onboarding y perfilamiento JAC | Consentimiento + datos base + contexto digital | Perfil A/B/C + ruta inicial | JAC + Plataforma |
| Formacion adaptativa | Perfil, disponibilidad, rama asignada | Progreso por modulo | Plataforma + IA-1 |
| Evaluacion y compuerta teorica | Cuestionarios/evidencias | Estado aprobado/refuerzo/no pasa | RAI |
| Caracterizacion/recaracterizacion | Datos de iniciativa + evidencias | Ficha de iniciativa actualizada | RAI + IA-3 |
| Matchmaking y asignacion RAI | Perfiles + iniciativas + oferta institucional | Grupo/iniciativa + RAI asignado | Nodo + IA-2 |
| Seguimiento y alertas | Eventos de uso y avance | Alertas AL-01..AL-15 + acciones | JAC/RAI + IA-5 |
| Analitica territorial | Datos operativos agregados | Tablero por JAC/comuna/meta | Alcaldia + IA-5 |
| Escalamiento y gobernanza | Expediente y estado de madurez | Decision de ruta/fondo y acta | Nodo + RAI |

## E) Flujo funcional A/B/C con compuerta teorica
| Etapa | Contexto A | Contexto B | Contexto C | Regla comun |
|---|---|---|---|---|
| 1. Ingreso | WhatsApp | WhatsApp | WhatsApp (cuando hay senal) | Consentimiento obligatorio |
| 2. Perfilamiento | Conversacional digital | Conversacional digital | Conversacional + apoyo JAC | Clasificacion A/B/C |
| 3. Alfabetizacion digital | WhatsApp | WhatsApp | WhatsApp + apoyo presencial eventual | Misma competencia objetivo |
| 4. Formacion principal | Plataforma | Plataforma + preparacion practica | Descarga/offline + cuestionario fisico/OCR | Misma malla de resultados |
| 5. Compuerta teorica | Evaluacion digital | Evaluacion digital | Evaluacion fisica/digital equivalente | Umbral definido por RAI |
| 6. Activacion productiva | Continua digital | Movilizacion para practica | Movilizacion o ruta asistida | No hay salto sin compuerta |
| 7. Seguimiento | Dashboard + alertas | Dashboard + alertas | Dashboard + alertas + reconciliacion | Gobernanza dual JAC/RAI |

Decisiones funcionales:
- Si no cumple compuerta: entra a refuerzo, no hay penalizacion, reintento controlado.
- Si cumple compuerta: habilita practica o continuidad segun contexto.
- Si hay riesgo de abandono: IA-5 dispara alerta y asigna duenio (JAC o RAI).

Diagrama anexo: `artifacts/diagramas/05_flujo_funcional_o5_abc.md`.

**Journey de usuario de 24 semanas (María):** el flujo A/B/C de este §E corresponde a las Fases B y C del journey completo (`docs/JOIN preliminar.md §10`). La Fase A (onboarding, Días 1–7) inicia en WhatsApp antes de acceder a la plataforma. Las Fases C y D (iniciativa + escalamiento, Semanas 6–24) se desarrollan en `artifacts/diagramas/11_lifecycle_emprendimiento.md`. La narrativa del journey operativiza los pasos 1–15 del procedimiento formativo (`artifacts/diagramas/03_flujo_15_pasos.md`).

## F) IA-1 a IA-5 con control humano
| Servicio IA | Que hace la IA | Que valida humano |
|---|---|---|
| IA-1 Asistente conversacional JOIN | Perfilamiento conversacional, guia de onboarding y alfabetizacion digital | JAC confirma datos sensibles y apoyo a casos de baja alfabetizacion |
| IA-2 Matchmaking | Sugiere agrupaciones e interacciones JAC-oferta | Nodo valida conexiones y asignaciones finales |
| IA-3 Caracterizador | Estructura informacion de iniciativa y propone ruta | RAI aprueba ficha y recaracterizacion |
| IA-4 Asistente postulación | Prepara borrador de expediente y checklist | RAI + emprendimiento revisan, corrigen y radican |
| IA-5 Analitica territorial | Consolida indicadores, tendencias y alertas | Alcaldia/RAI/JAC toman decisiones operativas y politicas |

Regla transversal: ninguna decision administrativa critica (aprobacion final, certificacion, radicacion, sancion o cierre de caso) queda automatizada.

## G) Reglas funcionales y eventos de negocio
Estados minimos del participante: `registrado -> perfilado -> en_formacion -> aprobado_teoria/refuerzo -> en_iniciativa`.  
Estados minimos de iniciativa: `propuesta -> activa -> en_ruta -> en_riesgo/graduada`.

Eventos clave:
- `perfil_actualizado`: recalcula ruta formativa.
- `compuerta_aprobada`: habilita practica/continuidad.
- `compuerta_no_aprobada`: activa refuerzo y seguimiento.
- `rai_asignado`: habilita recaracterizacion y guia de retos.
- `alerta_alta`: escala segun SLA de severidad.
- `expediente_listo_revision`: pasa a decision de mesa/Nodo.

Alertas de continuidad se alinean con `artifacts/matrices/03_alertas_continuidad.md` y mantienen umbrales calibrables en Fase 0.

## H) Trazabilidad minima (componente -> RF/RNF -> metas)
| Componente | RF/RNF principal | Meta publica |
|---|---|---|
| Onboarding + perfilamiento | RF-24, RF-19, RNF-02 | M1, M3 |
| Formacion adaptativa | RF-28, RF-22, RNF-05 | M1, M3 |
| Compuerta teorica | RF-22, RNF-03 | M1, M3 |
| Matchmaking + RAI | RF-29, RF-21 | M2 |
| Seguimiento + alertas | RF-29, RNF-01, RNF-04 | M2, M3 |
| Analitica territorial | RF-21, RF-11, RNF-03 | M1, M2, M3 |
| Escalamiento productivo | RF-12, RF-30, RNF-09 | M2 |
| Arquitectura funcional total | RF-26, RF-15, RF-16 | M1, M2, M3 |

**Indicadores de piloto (14 indicadores I-01 a I-14):** ver `docs/JOIN preliminar.md §12.3`. Los indicadores operativizan M1/M2/M3 en el experimento F1 (10 JAC, 12 meses). El mapeo detallado a metas públicas está en `artifacts/matrices/04_mapeo_metas_publicas.md`. Los umbrales de M1 (≥80% completan fase teórica) y M2 (≥3 postulaciones a fondos) son los criterios de transición F1→F2 según O6 §4.

## I) Supuestos y validaciones pendientes
- **SUPUESTO O2-01:** el enunciado final del desafio mantiene foco en JAC como centro operativo.  
  **VALIDAR EN:** `proyecto_final_trl3/02_desafio_solucion/` (documento O2 final).
- **SUPUESTO O3-01:** la ruta de implementacion define criterios de entrada/salida por fase coherentes con esta arquitectura.  
  **VALIDAR EN:** `proyecto_final_trl3/06_modelo_implementacion_comunidad/`.
- **SUPUESTO O4-01:** la estrategia formativa conserva separacion de canal (WhatsApp para alfabetizacion digital y plataforma para 3 ramas).  
  **VALIDAR EN:** `proyecto_final_trl3/05_estrategia_formacion/JOIN_MPC_estrategia_formativa.md`.
- **SUPUESTO DAT-01:** el volumen objetivo de JAC para JOIN se reporta como "más de 300" (base documental del proyecto y `docs/JOIN preliminar.md` §1). Nota de consistencia: el documento de sostenibilidad menciona "más de 400 JAC legalmente constituidas" (fuente: base de datos municipal); el modelo de implementación cita "660 JAC del municipio" como indicador de heterogeneidad comunal en una nota de limitación (O6 §10.2). Las tres cifras corresponden a cortes y definiciones distintos. JOIN usa "más de 300" como figura operativa de TRL 3 hasta consolidar corte oficial único.  
  **VALIDAR EN:** dataset `datos.gov.co` + archivo en `input/datos/`.
- **SUPUESTO OPS-01:** umbrales de carga RAI y SLA de alertas se calibran en Fase 0.  
  **VALIDAR EN:** `artifacts/matrices/03_alertas_continuidad.md` + acta de calibracion.
- **SUPUESTO O5-PWA-01:** la Plataforma JOIN se implementa como PWA (Progressive Web App) segun ADR-01 §L. Las limitaciones especificas de iOS (push notifications nativo, Background Sync) se mitigan con WhatsApp como canal paralelo ya documentado. Ningun servicio IA (IA-1 a IA-5) opera offline: requieren conectividad; el modo offline aplica exclusivamente a consumo de modulos, captura de evidencia y cuestionarios segun Contexto C.  
  **VALIDAR EN:** §L de este documento (ADR-01) + pruebas en dispositivos reales TRL 4.

## J) Checklist GO/NO-GO (max 10)
| Criterio | Estado actual |
|---|---|
| Componentes funcionales definidos con entrada/salida/responsable | GO |
| Flujo A/B/C con equivalencia funcional explicita | GO |
| Compuerta teorica con decision de avance/no avance | GO |
| Roles JAC/RAI separados y sin ambiguedad | GO |
| IA-1..IA-5 con control humano explicito | GO |
| Reglas de alerta y escalamiento referenciadas | GO |
| Trazabilidad RF/RNF/M1-M3 documentada | GO |
| Supuestos por dependencias O2/O3/O4 declarados | GO |
| Coherencia con TRL 3 (sin diseno cerrado) | GO |
| Alineacion final (con SUPUESTO O2-01 y O3-01 declarados en §I) | GO — supuestos explícitos |

## K) Verificacion de cobertura de modulos obligatorios
| Modulo obligatorio | Decision funcional explicita | Cobertura |
|---|---|---|
| Onboarding/perfilamiento | Inicia por WhatsApp con clasificacion A/B/C y consentimiento | Completa |
| Formacion | 4 ramas (MPC §5): Alfabetizacion digital (WhatsApp); Administrativa, Emprendimiento, Formacion para el trabajo (plataforma) | Completa |
| Compuerta teorica | Umbral del RAI controla paso a practica/continuidad | Completa |
| Caracterizacion/recaracterizacion | IA-3 propone, RAI valida y firma | Completa |
| Matchmaking/RAI | IA-2 sugiere, Nodo decide, RAI se asigna | Completa |
| Seguimiento/alertas | IA-5 dispara alertas con duenio y SLA por severidad | Completa |
| Analitica territorial | Reporte por JAC/comuna y metas M1/M2/M3 | Completa |
| Escalamiento/gobernanza | Mesa/Nodo decide ruta de fondos y cierre de caso | Completa |

## L) Decisión arquitectónica PWA — ADR-01 (aceptada)

**Estado:** aceptada en TRL 3 como decisión de diseño formal.  
**Fecha:** 2026-04-23. **Propietarios:** Alejo, Cesar (O5).

### Contexto
El usuario primario JAC tiene smartphone básico, conectividad intermitente y alfabetización digital media-baja (perfilado en `proyecto_final_trl3/01_identificacion_usuario_jac/`). WhatsApp cubre el onboarding y la alfabetización digital. Las tres ramas principales (administrativa, emprendimiento, formación para el trabajo) requieren contenidos enriquecidos — videos, PDFs descargables, cuestionarios, dashboards JAC y RAI — que no caben en conversación plana de WhatsApp. La plataforma necesita operar sin red para el Contexto C.

### Decisión
La **Plataforma JOIN se construye como PWA (Progressive Web App)**, no como app nativa ni como sitio web tradicional. El Bot Conversacional y WhatsApp Cloud API siguen siendo los canales primarios de entrada; la PWA es el componente enriquecido al que el participante transita después del perfilamiento.

### Por qué PWA (no nativa)
- Instalable sin tienda de apps: elimina fricción de Play Store / App Store para usuario con alfabetización digital media-baja.
- Un solo código base (Next.js 14 declarado en §M y en `artifacts/diagramas/02_contenedores_C4_L2.md §2`) atiende Android, iOS y escritorio RAI/Alcaldía.
- La distribución ocurre por URL compartible vía WhatsApp — el mismo canal del onboarding.
- La figura RAI y los Funcionarios de Alcaldía acceden desde escritorio con la misma PWA (sin instalar nada adicional).
- Costo marginal frente a desarrollo nativo — coherente con TRL 3.

### Por qué PWA (no web pura)
- Contexto C (sin conectividad) requiere **offline-first real**: módulos teóricos, captura de evidencia fotográfica y cuestionarios operan sin red y se reconcilian a través del ETL descrito en §D y en `artifacts/diagramas/02_contenedores_C4_L2.md` (contenedor `etl`).
- La JAC puede "instalar" la PWA en pantalla de inicio y acceder sin abrir el navegador manualmente.
- Habilita notificaciones diferidas (push web en Android; complementado por WhatsApp en iOS).

### Capacidades mínimas en TRL 3

| Capacidad | Alcance TRL 3 | Evidencia verificable |
|---|---|---|
| Installable (Web App Manifest + iconos) | Diseño documentado; guía de instalación llevada por IA-1 por WhatsApp | `artifacts/mockups/05_flujo_experiencia_usuario_JOIN.md §2` |
| Service Worker — cache-first en módulos teóricos | Política documentada: stale-while-revalidate en contenidos; network-first en dashboards | Este ADR |
| Almacenamiento local offline (IndexedDB) | Entidades `ProgresoModulo` (campo `via=offline`) y `EvidenciaAprendizaje` (foto/cuestionario) | `docs/MODELO_DE_DATOS.md §2.7, §2.8` |
| Sincronización diferida (Background Sync donde soportado; cola manual en iOS) | Cola en cliente reconciliada por ETL offline sync en batches diarios | `artifacts/diagramas/02_contenedores_C4_L2.md` contenedor `etl` |
| Responsive 360 px – 1 440 px | Layout documentado para smartphone básico (JAC), tablet (RAI) y escritorio (Alcaldía) | `artifacts/mockups/03_dashboard_JAC.md`, `04_dashboard_tutor_CAFES.md` |
| HTTPS + consentimiento explícito Ley 1581/2012 | Política de privacidad servida por la misma PWA; consentimiento en Paso 2 | `docs/JOIN preliminar.md §16.1` |

### Límites explícitos TRL 3 (lo que NO se promete)
- No se entregan builds publicados en Play Store / App Store.
- No se garantizan push notifications en iOS sin PWA store wrapper (mitigado con WhatsApp como canal paralelo ya existente).
- Modo offline aplica **solo** a consumo de módulos, captura de evidencia y cuestionarios. IA-1 a IA-5 requieren conectividad.
- Criptografía en almacenamiento local = cifrado estándar del dispositivo; datos sensibles se cifran en servidor con KMS según `docs/MODELO_DE_DATOS.md §4`.
- La instalación en pantalla de inicio no es automática: IA-1 guía el paso por WhatsApp; si el usuario no instala, la web funciona igual en navegador.

### Riesgos y mitigaciones

| Riesgo | Mitigación |
|---|---|
| Usuario no instala la PWA y pierde capacidad offline | IA-1 acompaña instalación; app funciona igual online sin instalar |
| iOS limita Background Sync y quota de storage | Cola manual + WhatsApp como canal paralelo + documentado en SUPUESTO O5-PWA-01 |
| Service Worker sirve contenido desactualizado | Política `skipWaiting` + versión visible en footer + verificación al abrir |
| Navegador del smartphone obsoleto (pre-Chromium 90 / Safari 14) | Contexto C baja a cuestionario físico (flujo §7.5 de `docs/JOIN preliminar.md`) sin degradar alcance formativo |
| Jurado pregunta "¿es app nativa, web o qué?" | Este ADR es la respuesta única; citado desde `docs/JOIN preliminar.md §5.2` |

### Decisiones diferidas a TRL 4+
- Publicación en Microsoft PWA Store o TWA (Trusted Web Activity) en Google Play.
- Firma de Service Worker con clave privada del proyecto.
- Integración con Digital Asset Links para deep links nativos.
- Definición final de región cloud y CDN de distribución.

**Referencia cruzada:** complementa `artifacts/diagramas/02_contenedores_C4_L2.md §3 decisión 1` (Offline-first Escenario C) y `artifacts/mockups/05_flujo_experiencia_usuario_JOIN.md §6` (Funcionalidades de Adaptabilidad). En caso de conflicto, prevalece este ADR.

---

## M) Stack propuesto TRL 3

Esta sección consolida las decisiones tecnológicas dispersas en `artifacts/diagramas/02_contenedores_C4_L2.md §2` y `docs/MODELO_DE_DATOS.md`. En disciplina TRL 3 se declara como **stack propuesto y defendible**, no como despliegue productivo cerrado. La selección final de proveedores se congela en TRL 4.

### M.1 Tabla maestra: Herramienta → Rol → Justificación TRL 3

| Capa | Herramienta propuesta | Rol | Justificación TRL 3 | Referencia |
|---|---|---|---|---|
| Canal conversacional | **WhatsApp Business Cloud API** | Onboarding, alfabetización digital, entrega diaria, paralelo offline | Único canal con penetración real en JAC; no exige alfabetización digital previa (MPC P5) | C4 L1 sistema externo `wa`; JOIN preliminar §5.2 |
| PWA cliente | **Next.js 14 + Service Worker (Workbox)** | Plataforma instalable; 3 ramas formativas; dashboards JAC/RAI/Alcaldía | SSR para carga inicial rápida; RSC reduce payload; Workbox estandariza estrategias offline; mismo runtime para todas las vistas de usuario | ADR-01 §L; C4 L2 contenedor `web` |
| Bot conversacional | **Node.js + WhatsApp Cloud API SDK** | Orquestación de turnos de WhatsApp | Baja latencia; ecosistema maduro para Webhooks Cloud API | C4 L2 contenedor `bot` |
| API Central | **NestJS + REST / GraphQL + OpenAPI** | Punto único de verdad; orquesta todos los dominios de negocio | Modularidad por dominio JOIN (JAC, participante, iniciativa, emprendimiento, evidencia); DTOs fuertes; contrato OpenAPI auditable | C4 L2 contenedor `api` |
| Orquestación IA-1 | **LangGraph (Python)** | Grafo de perfilamiento + RAG Tutor JAC | Control explícito de estados conversacionales; supervisión humana integrada en nodos del grafo | `artifacts/prototipo_ia1/02_grafo_conversacion.md` |
| Base de datos relacional | **PostgreSQL 16** | Persistencia de 16 entidades del dominio + auditoría + multi-tenant lógico por JAC | ACID; RLS nativo para aislamiento por JAC; pgvector opcional en la misma instancia | `docs/MODELO_DE_DATOS.md`; C4 L2 `db` |
| Vector store | **pgvector** (alternativa: Qdrant) | Embeddings de intereses de participantes y RAG del Tutor | Una instancia PostgreSQL en TRL 3 reduce complejidad operativa; migrables a Qdrant en TRL 4 | C4 L2 `vector`; MODELO_DE_DATOS §2.4 `embedding_intereses` |
| Cache y colas | **Redis + BullMQ** | Sesiones del bot; jobs de contenido diario por participante; notificaciones | Jobs programados para la "capacitación implícita diaria" (Paso 4) | C4 L2 `cache` |
| Object storage | **S3-compatible** (AWS S3 / Cloudflare R2 / MinIO) | Módulos teóricos descargables; evidencia fotográfica; cuestionarios escaneados | Neutralidad de proveedor; política de retención 5-7 años (MODELO §4) | C4 L2 `blob` |
| ETL offline sync | **Worker scheduled Node.js** | Reconciliación Contexto C: foto y cuestionario físico → registro estructurado | Desacoplado de API; batches diarios en TRL 3; compatible con OCR externo | C4 L2 `etl` |
| Proveedor LLM | **1 solo proveedor al arranque (abstracción de interfaz)** | Inferencia IA-1 a IA-5 | Evita lock-in; permite sustitución en TRL 4+ sin romper contratos | `docs/CONTRATOS_SERVICIOS_IA.md §Versionado` |
| Autenticación | **OAuth2 (servicio-a-servicio) + JWT de sesión + WhatsApp OTP** | Identificación federada que no exige correo/contraseña al dignatario JAC | Compatible con alfabetización digital media-baja; WhatsApp OTP como segundo factor natural | CONTRATOS_SERVICIOS_IA encabezado |
| Observabilidad | **OpenTelemetry + stack libre** (Grafana / Loki / Tempo) | Logs, métricas y trazas de IA-1 a IA-5 para auditoría Ley 1581 | Requisito explícito en `docs/CONTRATOS_SERVICIOS_IA.md §Observabilidad` | CONTRATOS §Observabilidad |
| Seguridad de datos | **TLS 1.3 en tránsito + AES-256 en reposo + KMS del proveedor** | Cumplimiento Ley 1581/2012, Decreto 1377/2013 | Declarado en MODELO §4 y JOIN preliminar §16.1; campos sensibles cifrados en servidor | MODELO §4 |
| Control de versiones | **Git + GitHub + PR con revisión** | Trazabilidad de cambios entre objetivos TRL 3 | Permite auditoría del recorrido documental por parte del jurado | — |

### M.2 Diferenciación "stack propuesto" vs "stack cerrado"

| Dimensión | Stack propuesto (TRL 3 — este documento) | Stack cerrado (TRL 4+) |
|---|---|---|
| Proveedores nombrados | Ejemplos defendibles y sustituibles | Contratos firmados con SLA |
| SLAs | Objetivos internos (ej. p95 IA-1 ≤ 3 s) | SLAs con proveedores reales |
| Región cloud | No definida | Decidida con la Alcaldía |
| Auditoría de seguridad | Principios declarados en §4 MODELO | Auditoría externa ISO/NIST |
| Pruebas de carga | Hipótesis de diseño (10 JAC, ~500 participantes) | Carga medida en piloto real |

### M.3 Principios transversales del stack

1. **Reutilización antes que construcción:** ninguna pieza duplica capacidad del ecosistema existente (CAFES, UTP, SENA).
2. **Neutralidad de proveedor:** cada herramienta tiene al menos un sustituto factible declarado en la tabla.
3. **Supervisión humana obligatoria:** ningún componente IA toma decisión administrativa sin firma de actor humano (CONTRATOS §IA-4 Reglas).
4. **Coherencia Contextos A/B/C:** cada capa se evaluó contra los tres contextos; ninguna degrada al Contexto C.
5. **Trazabilidad legal de origen:** cifrado, retención, logs y consentimiento están definidos en cada capa que toca dato personal.

---

## N) Matriz de 12 escenarios funcionales

La arquitectura cubre **4 ramas × 3 contextos = 12 escenarios funcionales** (S01–S12). Cada escenario tiene canal de entrega, tipo de evaluación, compuerta teórica, presencialidad, regla especial para Contexto C, evidencia trazable, actor responsable y salida esperada.

**Documento fuente:** `artifacts/diagramas/06_matriz_12_escenarios.md`

Resumen de presencialidad por rama y contexto:

| Rama \ Contexto | A | B | C |
|---|---|---|---|
| Alfabetización digital | No | No | No (JAC como puente) |
| Administrativa | No | Sí | Sí |
| Emprendimiento | No | Sí | Sí |
| Formación para el trabajo | **Sí OBLIGATORIO** | **Sí OBLIGATORIO** | **Sí OBLIGATORIO** |

> **Regla de no degradación (MPC §6.4):** el participante de Contexto C obtiene el mismo certificado que el de Contexto A. El medio cambia; el estándar y el valor de la certificación no cambian.

> **Regla de diferimiento S12:** en Contexto C, la práctica presencial de Formación para el trabajo puede diferirse máximo 1 ciclo si la movilización no es logísticamente factible. Si en el segundo ciclo persiste la imposibilidad, la Mesa del Nodo decide la ruta de contingencia. Esta regla no aplica a otras ramas ni contextos.

**Diagramas detallados por rama:**
- Alfabetización digital (S01–S03): `artifacts/diagramas/07_flujo_rama_alfabetizacion.md`
- Administrativa (S04–S06): `artifacts/diagramas/08_flujo_rama_administrativa.md`
- Emprendimiento (S07–S09): `artifacts/diagramas/09_flujo_rama_emprendimiento.md`
- Formación para el trabajo (S10–S12): `artifacts/diagramas/10_flujo_rama_formacion_trabajo.md`

---

## O) Paso 0 — Calibración pre-lanzamiento

Antes de activar cualquier ciclo de formación (Fase 1), se requiere un Paso 0 de calibración con los actores institucionales. Este paso no es opcional: los supuestos declarados en §I y en §N se convierten en acuerdos operativos firmados durante el Paso 0.

| Actividad de calibración | Actor responsable | Supuesto que cierra | Entregable |
|---|---|---|---|
| Definir umbral de aprobación por módulo y rama | RAI + CAFES | SUPUESTO O4-01 | Tabla de umbrales por rama firmada |
| Definir grupo mínimo viable para práctica presencial | CAFES/SENA + JAC | SUPUESTO O5-FT-01, O5-ADM-01 | Parámetro registrado en plataforma |
| Confirmar disponibilidad de cupos presenciales CAFES/SENA por ciclo | CAFES/SENA | SUPUESTO O5-FT-01 | Acuerdo operativo firmado |
| Calibrar SLAs de alertas (mob-01, ocr-01, inactividad-01, carga-RAI) | RAI + Nodo | SUPUESTO OPS-01 | Acta de calibración en `artifacts/matrices/` |
| Consolidar cifra oficial de JAC activas en el territorio | Alcaldía + Asojuntas | SUPUESTO DAT-01 | Dataset con corte oficial único |
| Validar que O2 y O3 cerrados son coherentes con esta arquitectura | Equipo JOIN | SUPUESTO O2-01, O3-01 | Acta de alineación O2-O3-O5 |

> **Supuesto O5-FT-01 (crítico):** la disponibilidad de cupos presenciales en CAFES/SENA por ciclo requiere acuerdo operativo formal antes de Fase 1. Sin este acuerdo, la Rama Formación para el trabajo no puede ejecutarse en ninguno de los 3 contextos.

---

## P) Gobernanza operativa por eventos

La gobernanza de JOIN opera en **dos modalidades complementarias**:

**Modalidad proactiva — Sesión mensual del Nodo Cuádruple Hélice (C3):** el Nodo sesiona con agenda fija mensual para conectar demanda JAC con oferta institucional, validar asignaciones RAI y revisar iniciativas listas para escalamiento. Marco jurídico: Ley 29/1990 + Decreto 393/1991. En TRL 3 esto es una propuesta de mecánica operativa; su constitución formal requiere formalización institucional (SUPUESTO O3-01).

**Modalidad reactiva — Gestión por eventos y alertas:** cada alerta tiene un dueño, un SLA de respuesta y una condición de escalamiento al Nodo. Esta modalidad opera de forma continua entre sesiones mensuales.

| ID Evento | Evento / Alerta | Dueño primario | SLA | Escalamiento al Nodo |
|---|---|---|---|---|
| EV-01 | AL-mob-01 · Movilización pendiente | JAC | 72 h hábiles | Si no hay confirmación de sede/transporte |
| EV-02 | AL-ocr-01 · Score OCR < 0.85 | RAI | 48 h hábiles | Si RAI no valida en plazo |
| EV-03 | AL-refuerzo-01 · 3 reintentos agotados sin cumplir compuerta | JAC + RAI | 24 h (RAI) / 48 h (JAC) | Si participante no cumple tras reintentos |
| EV-04 | AL-inactividad-01 · Sin avance > 14 días | JAC | 48 h contacto | Si sin respuesta a los 7 días |
| EV-05 | AL-carga-RAI · > 10 iniciativas activas | Nodo | 5 días hábiles | Si no hay RAI disponible → congelamiento temporal |
| EV-06 | Diferimiento S12 · Ciclo 1 infactible | JAC + RAI | Mismo día (registro) | Si ciclo 2 también infactible → contingencia |

**Documento fuente:** `artifacts/diagramas/12_gobernanza_eventos.md` — incluye diagrama de flujo de escalamiento progresivo y principios de la gobernanza.

**Principio:** ningún evento se cierra sin evidencia verificable (acta, registro digital o validación RAI). Los escalamientos no penalizan al participante.

---

## Q) Contratos mínimos de servicios externos

Los servicios externos de JOIN (IA-1 a IA-5, WhatsApp Cloud API, OCR, almacenamiento, LLM) operan bajo contratos de servicio internos que especifican: qué hace la IA, qué valida el humano, SLA interno, observabilidad mínima y versionado.

**Documento fuente:** `docs/CONTRATOS_SERVICIOS_IA.md`

| Servicio | Contrato mínimo TRL 3 | Supervisión humana |
|---|---|---|
| IA-1 Tutor JAC | Perfilamiento + guía onboarding + micropíldoras; nunca decide rol ni acceso | JAC confirma datos sensibles |
| IA-2 Matchmaking | Sugiere agrupaciones e interacciones; no asigna sin confirmación | Nodo valida y asigna |
| IA-3 Caracterizador | Estructura ficha de iniciativa y propone ruta; no aprueba | RAI aprueba y firma |
| IA-4 Asistente postulación | Prepara borrador de expediente; no radica | RAI + emprendimiento radican |
| IA-5 Analítica territorial | Consolida indicadores y alertas; no toma decisiones operativas | Alcaldía/RAI/JAC deciden |
| WhatsApp Cloud API | Canal primario de contacto; consentimiento previo obligatorio | — |
| OCR (Ctx C) | Procesa cuestionarios físicos; score ≥ 0.85 → automático | RAI valida manualmente si < 0.85 |

> **Regla transversal:** ninguna decisión administrativa crítica (aprobación final, certificación, radicación, sanción o cierre de caso) queda automatizada. Toda decisión de alto impacto requiere firma de actor humano registrada en plataforma.

---

## R) Trazabilidad con Objetivos O1–O7

| Objetivo | Contenido principal | Qué consume / produce para O5 | Referencia |
|---|---|---|---|
| **O1 · Perfil JAC** | 5 segmentos (P1, P2, P3, S1, O1·RAI) · 6 barreras · personas arquetípicas | Define el usuario de cada módulo funcional de §D; justifica los 3 contextos A/B/C de §E | `perfil_jac_priorizado_vfinal.md` |
| **O2 · Desafío-Solución** | 3 causas raíz · 5 etapas de funcionamiento · alcance y límites TRL 3 | Define el problema que O5 debe resolver; los límites de O2 §5 fijan los límites de O5 §B | `02_desafio_solucion/README.md` |
| **O3 · Implementación** | Fases F0–F4 · RACI propuesto · criterios de habilitación | SUPUESTO O3-01 en §I; C3 y C4 de §D.0 requieren formalización en F1+ · criterios M1/M2 en §H | `06_Modelo_de_Implementacion_en_Comunidad.md` |
| **O4 · Estrategia formativa** | MPC 8 principios · 4 ramas · 15 pasos · compuerta teórica | Norma pedagógica de §E, §K, §N; los 12 escenarios de §N aplican los contextos definidos en O4 | `JOIN_MPC_estrategia_formativa.md` |
| **O5 · Arquitectura funcional** | Este documento — §A a §R | — | `arquitectura_funcional_v1.md` |
| **O6 · Prototipo conceptual** | Mockups por rol · flujo UX · escenarios A/B/C en pantallas | Consume §D, §E, §F, §L de O5 para materializar la arquitectura en interfaces verificables | `06_documento_prototipo_conceptual_JOIN.md` |
| **O7 · Sostenibilidad básica** | Factibilidad social, técnica y económica · rangos de costo · cofinanciación cruzada | O5 es condición de O7: sin arquitectura validada no hay viabilidad técnica demostrable | `sostenibilidad_basica_borrador.md` |

> **Disciplina TRL 3:** O5 es el eje técnico del sistema. O1 y O4 lo alimentan; O6 lo materializa; O3 y O7 lo habilitan para operar. O2 define el problema que justifica cada decisión arquitectónica. La coherencia entre los 7 objetivos es la principal evidencia de madurez TRL 3.

---

## Cierre O5
**Nivel de alineacion actual:** Alto (con dependencias abiertas de O2/O3 para cierre formal).

**Cambios en esta versión**
- §D ampliado: D.0 con los 4 componentes institucionales (C1 Observatorio, C2 Ruta, C3 Nodo, C4 Mesa); D.1 conserva los módulos funcionales digitales.
- §E ampliado: referencia al journey de 24 semanas (`JOIN preliminar §10`) y su relación con las fases del flujo A/B/C.
- §H ampliado: referencia a los 14 indicadores de piloto (I-01 a I-14) y `04_mapeo_metas_publicas.md`.
- §P corregido: gobernanza dual — modalidad proactiva (sesión mensual Nodo, Ley 29/1990) + modalidad reactiva (eventos/alertas). Antes solo describía la reactiva.
- §R añadido: tabla de trazabilidad cruzada O1–O7 con qué consume/produce cada objetivo para O5.
- SUPUESTO DAT-01 (§I) ampliado: nota de consistencia sobre los tres valores de JAC en el paquete (300 / 400 / 660) con contexto de cada fuente.
- §C y §K corregidos: "3 ramas" → "4 ramas" con canal explícito (WhatsApp para Alfa Digital; plataforma para las otras 3).

**5 acciones inmediatas para cerrar O5 sin bloquear O6/O7**
1. Congelar glosario unico JOIN/RAI/Nodo en todos los objetivos y anexos (`docs/GLOSARIO.md`).
2. Cerrar O2 (desafio) con lenguaje operativo compatible con esta arquitectura.
3. Cerrar O3 (implementacion) con fases, criterios de paso/no paso y responsables.
4. Validar en mesa tecnica los supuestos OPS-01 y DAT-01 y dejar acta en `artifacts/matrices/`.
5. Entregar a O6 el flujo A/B/C y las reglas de compuerta para mockups finales consistentes (completado: ver `artifacts/mockups/05_flujo_experiencia_usuario_JOIN.md`).
