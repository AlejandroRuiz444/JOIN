# JOIN
## Juntas Organizadas Integradas para Negocios

**06 · Modelo de Implementación en Comunidad**

---

## 1. Resumen

El presente documento formaliza el **Modelo de Implementación en Comunidad (MIC)** de JOIN entendido como un **plan de validación conceptual y experimental progresiva** del sistema socio-técnico. No describe un despliegue comprometido: documenta la ruta por la cual la arquitectura de JOIN —sus cuatro componentes institucionales, su capa digital con IA contextual y su Modelo Pedagógico Comunal (MPC)— se contrasta en condiciones cada vez más cercanas al entorno real, avanzando por niveles de madurez tecnológica conforme al marco TRL.

El MIC es, en sí mismo, un artefacto TRL 3. Su propósito no es prescribir operaciones ni comprometer despliegues, sino documentar **cómo el diseño ha sido validado preliminarmente** mediante simulaciones, prototipos funcionales, casos de prueba, mockups por contexto y revisión con referentes del ecosistema. Toda mención a "activación", "operación" o "piloto" en las páginas siguientes debe leerse como **escenario modelado o propuesta de validación experimental**, no como compromiso de ejecución del paquete TRL 3. Ninguna JAC queda vinculada, ningún convenio queda suscrito y ninguna plataforma queda contratada por el contenido de este documento.

La ruta se estructura en cinco niveles de validación progresiva: **F0 Diseño y validación conceptual** (TRL 3, alcance comprometido en la propuesta), **F1 Validación experimental extendida propuesta** (TRL 4–5 objetivo, sujeto a habilitación), **F2 Evaluación formal propuesta** (TRL 5–6), **F3 Expansión municipal proyectada** (TRL 7) y **F4 Replicación regional proyectada** (TRL 8+). Solo F0 se entrega como parte del paquete actual; F1 se describe como propuesta metodológica de validación, y F2–F4 se enuncian como proyecciones con criterios de habilitación. La progresión es coherente con la tabla de fases del marco maestro §13.3 y admite desagregaciones adicionales documentadas en el modelo de sostenibilidad básica (07).

El modelo incorpora una **propuesta preliminar de distribución de responsabilidades (matriz RACI)** entre los actores del ecosistema: Alcaldía (Secretaría de Desarrollo Económico y Competitividad), CIDT–UTP, Asojuntas, JAC, RAI, Nodo Cuádruple Hélice, INTEGRADAV, instituciones de acompañamiento (CAFES, SENA, IES, MinEducación) y operador técnico de la capa digital. Esta matriz no constituye acuerdo suscrito ni compromiso institucional vigente: es un **esquema de gobernanza propuesto**, validado preliminarmente en la revisión de la arquitectura, y cuyas asignaciones concretas requerirían formalización en etapas de mayor madurez mediante instrumentos jurídicos bajo Ley 29/1990 y Decreto 393/1991.

Los rangos cuantitativos asociados a las transiciones (porcentajes de completación, número de iniciativas, postulaciones) se presentan como **rangos de referencia exploratorios y preliminares**, no como predicciones de desempeño ni como umbrales calibrados por iteraciones previas. Son supuestos de diseño a validar en campo: su propósito es hacer explícita la lógica con la que se juzgaría el experimento, no anticipar resultados. Cada transición entre niveles se describe con tres familias de condiciones hipotéticas: rangos de referencia exploratorios (supuestos cuantitativos preliminares, sujetos a ajuste), aprobaciones institucionales previstas (condiciones de legitimidad a formalizar) y chequeos de salud del sistema (riesgos a mitigar antes de avanzar).

Por su naturaleza TRL 3, el MIC es un documento **explícitamente abierto**: cada elemento aquí descrito —arquitectura de fases, matriz RACI, rangos exploratorios, membresía propuesta del Nodo, flujos modelados del experimento F1— es una **hipótesis de diseño**, no una decisión tomada ni un acuerdo cerrado. La propuesta gana valor por hacerlas explícitas, no por disimular que existen.

> El MIC convierte a JOIN en una propuesta **validable por fases**, con evidencia verificable en TRL 3 y rutas explícitas de escalamiento hacia madurez mayor. Ni compromisos sin validación previa, ni validación sin ruta de escalamiento.

---

## 2. Propósito y alcance del modelo de implementación

### 2.1 Propósito

El MIC cumple tres funciones complementarias dentro de la propuesta JOIN:

- **Documenta la validación conceptual del diseño.** Describe qué evidencia de validación preliminar sustenta cada componente institucional, cada servicio de IA y cada principio del MPC, y cómo esa evidencia se articula en un sistema coherente.
- **Propone una ruta de validación progresiva por niveles de madurez.** Los componentes no se validan simultáneamente ni al mismo nivel de profundidad: el MIC establece la secuencia, el alcance de cada nivel de validación y los actores cuya participación tendría que activarse en cada uno.
- **Protege la propuesta frente a sobrepromesas.** Cada enunciado del documento delimita lo que se entrega como evidencia TRL 3 y lo que queda proyectado para niveles posteriores, evitando que el jurado, la Alcaldía o cualquier mecanismo de control público lea compromisos operativos donde sólo hay diseño validado preliminarmente.

### 2.2 Alcance TRL 3

Conforme al nivel de madurez tecnológica declarado (TRL 3: prototipo conceptual con arquitectura verificable y factibilidad demostrable, sin despliegue operativo; marco maestro §2.3), el presente documento compromete como entregable únicamente el **diseño completo del modelo de implementación acompañado de su evidencia de validación conceptual**. Específicamente:

- **Se entrega como parte del paquete TRL 3:** la arquitectura de fases con sus criterios de habilitación, la propuesta de distribución de responsabilidades (RACI), las metas proyectadas de validación, los mecanismos de gobernanza del proceso y el conjunto de artefactos de prueba que sustentan la propuesta.
- **Se describe como propuesta metodológica sujeta a habilitación posterior, no como compromiso:** el plan de validación experimental extendida con 10 JAC (F1), los acuerdos institucionales que habría que suscribir para activar la solución, la operación efectiva de la capa digital en producción, la asignación real de roles RAI y el funcionamiento permanente del Nodo Cuádruple Hélice. Todos estos elementos están modelados y validados preliminarmente, pero su realización exige formalización jurídica, asignación de recursos y decisión institucional que exceden el alcance del paquete TRL 3.
- **Se enuncia como proyección con criterios de habilitación:** las fases F2 (evaluación formal), F3 (expansión municipal) y F4 (replicación regional), cuya activación depende de decisiones institucionales posteriores y de la evidencia producida en fases anteriores.

La frontera es nítida: **el paquete TRL 3 entrega un diseño validado conceptualmente; la ejecución y el despliegue son asuntos de TRL 4+**.

---

## 3. Principios rectores de la implementación

El MIC se rige por ocho principios que son condición de coherencia con el resto de la propuesta JOIN y con el encuadre TRL 3. Ninguna meta de validación, asignación preliminar de responsabilidades ni propuesta de avance puede violar estos principios.

### 3.1 Validación antes que ejecución

El documento distingue sistemáticamente tres niveles de compromiso: lo **validado conceptualmente** (parte del entregable TRL 3), lo **propuesto metodológicamente** (plan sujeto a habilitación en TRL 4+) y lo **proyectado** (dependiente de decisiones futuras). Ninguna afirmación sobre operaciones, asignaciones o compromisos puede leerse como ejecución vigente.

### 3.2 Avance por evidencia, no por calendario

Ninguna transición entre niveles de validación se considera cumplida por fecha, sino por producción de la evidencia prevista. Si una fase requiere más tiempo para generar su evidencia de validación, la alternativa correcta es extenderla, no forzar la transición.

### 3.3 JAC como centro operativo del diseño

En coherencia con el Principio 6 del MPC (empoderamiento comunitario), las JAC no son objeto de la implementación: son actor operativo con responsabilidades modeladas desde el diseño. Cada fase documenta qué haría la JAC, qué decidiría la JAC y qué recibiría la JAC si la solución se activara. La implementación propuesta no sucede sobre las JAC; sucedería con las JAC.


### 3.4 Supervisión humana obligatoria

En línea con el marco ético del sistema y con los principios del MPC, ninguna decisión administrativa contemplada en el modelo —selección de JAC, asignación de RAI, aprobación de movilizaciones, validación de certificaciones— se concibe como automatizada. La IA contextual opera como andamiaje; la decisión humana es un requisito de diseño, no una salvaguarda añadida.

### 3.5 Transparencia institucional

Cada transición entre niveles de validación generaría, en caso de habilitarse, un acta de cierre con evidencias adjuntas disponible para la Alcaldía, el CIDT y los mecanismos de control previstos en la Ley 1712/2014. Se propone, además, que el Observatorio Comunal publique indicadores agregados sin exposición de datos personales.

### 3.7 Reversibilidad del diseño

Cualquier decisión de diseño propuesta en F0 es ajustable si la evidencia de validación lo justifica. El MIC contempla ciclos de ajuste dentro de cada fase sin que ello implique reabrir el modelo completo. Los ajustes se documentarían en bitácora de cambios.

### 3.8 Hipótesis antes que certezas

Todo enunciado del MIC —número de JAC, membresía del Nodo, asignaciones RACI, umbrales de compuerta, duración de sub-fases, flujos operativos— es una **hipótesis de diseño con respaldo conceptual**, no una certeza calibrada en campo. El documento no anticipa comportamientos del sistema bajo uso real; los formula con precisión suficiente para que, cuando se sometan a validación experimental en TRL 4–5, sea posible medir su acierto. La "completitud" del MIC no es sinónimo de "acordado" ni de "validado en campo": es la exigencia mínima para que un diseño pueda ser validado.

---

## 4. Arquitectura general de fases

El MIC organiza la ruta de validación en cinco niveles con compuertas explícitas entre ellos. Cada nivel tiene un estatus distinto respecto al paquete TRL 3 presentado: sólo F0 se entrega como artefacto comprometido; F1 se describe como propuesta metodológica de validación experimental; F2, F3 y F4 se enuncian como proyecciones.



Las referencias temporales son orientativas para dimensionar el esfuerzo de cada nivel, no compromisos de cronograma. La activación efectiva de cualquiera de estas fases dependería de decisiones institucionales, disponibilidad de recursos y formalización de acuerdos, ninguno de los cuales se asume vigente en el presente documento.

---

## 4.1. Alcance de la validación realizada

Con base en el paquete anterior, en TRL 3 se considera validado conceptualmente:

- La **completitud de la arquitectura** de cuatro componentes institucionales y cinco servicios de IA frente a los requerimientos del reto oficial.
- La **coherencia de los flujos** en los tres contextos de conectividad (A, B, C) y su equivalencia como rutas —no como modos degradados.
- El **comportamiento conversacional del servicio IA-1** a través de casos de prueba sobre el prototipo funcional.
- La **plausibilidad de la gobernanza dual** del monitoreo y la **viabilidad conceptual del Nodo Cuádruple Hélice** como instancia de articulación, sin asumir su constitución formal.
- La **consistencia de la matriz RACI** con la arquitectura del sistema y con el modelo de gobernanza de sostenibilidad (07).
- La **trazabilidad del modelo de impacto** a metas públicas documentadas.

---

## 5. Fase F0 — Diseño y validación conceptual

### 5.1 Ventana y propósito

- **Referencia temporal:** Primer bloque.
- **TRL objetivo:** 3.
- **Propósito:** cerrar el diseño del sistema con evidencia de validación conceptual suficiente para sustentar la propuesta ante el jurado y habilitar, en caso de decisión institucional posterior, el paso a validación experimental extendida (F1).

F0 es la única fase cuyo alcance se declara **comprometido dentro del paquete TRL 3**. Incluye, sin embargo, dos tipos de actividades que conviene distinguir con precisión: (i) las que ya se han realizado o se completarán con el diseño entregado, produciendo la evidencia de validación conceptual documentada en §4 bis; y (ii) las que se describen como **propuestas a realizar en caso de que la Alcaldía decida activar F0 como fase operativa efectiva** —por ejemplo, la suscripción formal de acuerdos institucionales, la identificación nominal de JAC específicas y el aprovisionamiento de infraestructura técnica—. Las segundas exceden el alcance TRL 3 y se enuncian en modo potencial.

### 5.2 Líneas de trabajo de F0 — separación diseño (TRL 3) / alistamiento preoperativo (TRL 4)

F0 agrupa **dos niveles distintos de actividad** que conviene separar con nitidez para no mezclar el alcance TRL 3 con preparación preoperativa propia de TRL 4. Solo el primer bloque forma parte del paquete que esta propuesta entrega como evidencia de validación conceptual. El segundo bloque se enuncia para trazabilidad, pero **su ejecución excede el alcance TRL 3** y se describe en modo potencial.

#### Bloque A — Actividades de diseño conceptual (TRL 3, entregadas en la propuesta)

Estas actividades producen artefactos verificables dentro del paquete TRL 3. Ninguna requiere acuerdo institucional suscrito ni despliegue técnico real.

- **Consolidación documental del diseño operativo.** Arquitectura de contexto y contenedores (C4), modelo de datos conceptual, contratos funcionales de los cinco servicios de IA, protocolo de formación de 15 pasos, mockups para los tres contextos de conectividad y prototipo funcional del servicio IA-1 con sus casos de prueba (§4 bis.2).
- **Esquema conceptual del marco de acuerdos institucionales habilitantes.** Identificación de instrumentos jurídicos aplicables bajo Ley 29/1990 y Decreto 393/1991, mapa de actores del ecosistema y matriz RACI de gobernanza como hipótesis de distribución.
- **Definición hipotética de criterios de elegibilidad de JAC.** Configuración conceptual de los parámetros de diversidad (comunas, madurez organizativa, disposición participativa, cobertura A/B/C) y descripción del procedimiento que el Nodo aplicaría hipotéticamente, sin que ello implique identificación nominal ni contacto con JAC específicas.
- **Arquitectura pedagógica conceptual por rama y contexto.** Diseño teórico de las cuatro ramas con sus niveles N1–N4 y los indicadores de aprobación asociados, según la estrategia formativa (`05_estrategia_formacion/JOIN_MPC_estrategia_formativa.md`), sin producción efectiva de materiales didácticos.
- **Especificación técnica conceptual de la capa digital.** Descripción arquitectónica de la plataforma, interfaces modeladas con WhatsApp Business API y dashboards base, junto con los prototipos funcionales de los servicios de IA evaluados en casos de prueba sobre el prototipo IA-1.

#### Bloque B — Alistamiento preoperativo (no incluido en el alcance TRL 3)

Estas actividades **no forman parte del paquete entregado**. Se enuncian únicamente para indicar qué sería necesario realizar si la Alcaldía y el ecosistema decidieran activar F0 como fase operativa y preparar la transición a TRL 4. Su descripción en modo potencial cumple una función de trazabilidad metodológica, no de compromiso:

- La **suscripción efectiva de convenios o manifestaciones de interés** con CIDT–UTP, Asojuntas, CAFES, SENA e IES aliadas.
- La **identificación nominal y vinculación formal de JAC** específicas, incluyendo la documentación de su aceptación.
- La **especificación y producción** de contenidos formativos específicos listos para uso.
- El **aprovisionamiento y configuración de ambientes técnicos**, la integración con WhatsApp Business API y la definición del operador técnico.

La frontera entre ambos bloques es deliberada: permite que la propuesta TRL 3 conserve integridad conceptual sin contaminarse con actividades de despliegue que requieren recursos, decisiones institucionales y marcos contractuales que exceden lo que el paquete puede ofrecer.

### 5.3 Entregables del paquete TRL 3 asociados a F0

El paquete TRL 3 entregado con la presente propuesta contiene los siguientes artefactos derivados del trabajo de F0:

- **Diseño conceptual consolidado:** documentación técnica de arquitectura (`artifacts/diagramas/`), modelo de datos conceptual, contratos funcionales de los servicios de IA, mockups para los tres contextos de conectividad (`artifacts/mockups/`) y protocolo de formación de 15 pasos.
- **Prototipo funcional del servicio IA-1** con system prompt, grafo de conversación, herramientas y casos de prueba ejecutados (`artifacts/prototipo_ia1/`).
- **Paquete de matrices de diseño:** riesgos por escenario, indicadores de formación teórica, alertas de continuidad, mapeo a metas públicas y RACI ampliada (`artifacts/matrices/`).
- **Marco de indicadores de aprobación teórica** por módulo y rama, en coherencia con la estrategia formativa.
- **Esquema de acuerdos institucionales aplicables** bajo Ley 29/1990 y Decreto 393/1991, con identificación de actores y dominios de acompañamiento del RAI.
- **Diseño preliminar del esquema de validación para F1** con secuencia hipotética de sub-fases, hitos verificables en condiciones controladas, responsables propuestos según la matriz RACI y protocolo general de gestión de incidentes.

Los entregables que requerirían activación operativa de F0 para producirse —actas de selección firmadas por JAC, convenios suscritos, ambiente de preproducción desplegado— se enuncian en §5.2 como propuestas y no integran el paquete TRL 3 actual.

### 5.4 Secuencia metodológica de referencia

La tabla siguiente describe cómo se distribuirían conceptualmente las líneas de trabajo de F0 si la fase se activara operativamente. Es una referencia metodológica para dimensionar el esfuerzo hipotético, no un cronograma comprometido ni una secuencia lista para ejecutar:

| Mes | Hito metodológico de referencia | Actividad tipo |
|-----|---------------------------------|----------------|
| **M1** | Consolidación documental del diseño | Revisión técnica conceptual por CIDT–UTP, ajustes de arquitectura, cierre de contratos funcionales de IA |
| **M2** | Configuración conceptual de la articulación institucional | Definición hipotética de actores elegibles para el Nodo, modelado del procedimiento de elegibilidad de JAC, esquema de instrumentos jurídicos aplicables |
| **M3** | Cierre del diseño de validación | Verificación de completitud arquitectónica, consolidación de indicadores teóricos, especificación del plan de validación experimental (F1) |

La ventana de tres meses, la distribución entre meses y la concreción de actividades son ajustables en el momento en que F0 se active; la presente tabla se entrega como configuración conceptual del experimento dentro de la propuesta TRL 3.

### 5.5 Ruptura conceptual entre F0 y F1

El paso de F0 a F1 **no implica continuidad operativa directa** ni transición automática. F0 produce un diseño validado conceptualmente; F1 constituiría un entorno de validación controlada cuya activación depende de decisiones institucionales, acuerdos formales y asignación de recursos que no forman parte del paquete TRL 3. La frontera entre ambas fases es deliberada: F0 cierra con un diseño evaluable; F1 abre —si se habilita— con un experimento por configurar. No existe un pipeline de implementación: existe una compuerta institucional cuyas condiciones de apertura se enuncian en §9.2 como hipótesis, no como trámite resuelto.

El cierre de esta fase no implica la preparación ni habilitación directa para la ejecución, sino la consolidación de un diseño conceptual evaluable. La transición hacia fases posteriores representa un cambio de nivel de madurez y no una continuidad operativa inmediata.

---

## 6. Fase F1 — Validación experimental extendida propuesta (piloto dirigido con 10 JAC)

La siguiente estructuración de la Fase 1 responde a la necesidad de hacer evaluable el modelo conceptual en un entorno controlado. Su nivel de detalle no constituye una programación operativa ni implica viabilidad inmediata de ejecución, sino una representación analítica del comportamiento esperado del sistema bajo condiciones simuladas.

> **Encuadre TRL 3 de esta sección.** La totalidad del capítulo 6 es un **diseño de experimento**, no una coreografía operativa lista para ejecutar. Los elementos descritos —sub-fases, hipótesis, tipos de evidencia, membresía del Nodo, asignaciones RACI— son **supuestos de diseño formulados con precisión suficiente para que puedan ser validados** cuando el experimento se active en TRL 4–5. Ninguno de ellos anticipa comportamientos reales del sistema ni predice resultados. La propuesta no promete dinámicas ya probadas, ni actores ya alineados, ni evidencias ya disponibles: propone **qué habría que contrastar, cómo se contrastaría y qué tipo de evidencia haría falta** para juzgar si el diseño se sostiene bajo condiciones reales. Los verbos operativos ("activar", "operar", "ejecutar", "registrar") deben leerse en modo potencial a lo largo de todo el capítulo. Ninguna JAC queda nominada, ningún acuerdo queda suscrito, ningún recurso queda comprometido.
>
> **Nota adicional sobre la narrativa.** La siguiente estructuración responde a necesidades de evaluabilidad del diseño y no a una programación operativa comprometida. Las interacciones, sesiones y registros que se mencionan a lo largo de este capítulo son **escenarios modelados** —descripciones de lo que el experimento observaría si se activara— no actividades reales programadas. La estructura secuencial (F1.1 → F1.2 → F1.3) es una **simulación controlada del flujo de validación**, no un itinerario de ejecución. Su propósito es demostrar que el diseño ha previsto con rigor qué se pondría a prueba, no que la prueba esté lista para correr mañana.
>
> **Sobre el nivel de detalle.** El nivel de detalle del modelo responde a la necesidad de análisis conceptual riguroso y no implica disponibilidad ni viabilidad inmediata de implementación. Un diseño TRL 3 que careciera de esta especificidad no sería evaluable; un diseño que la confundiera con capacidad de ejecución no sería honesto. El MIC busca el punto intermedio: suficiente precisión para ser validable, suficiente humildad para reconocer que nada de lo descrito ha sido probado en campo.

### 6.1 Propósito de validación

- **TRL objetivo:** 4–5.
- **Propósito de validación:** en caso de habilitarse, F1 permitiría contrastar en condiciones controladas, con un conjunto representativo de 10 JAC, las hipótesis de funcionamiento del sistema validado conceptualmente en F0: adopción del MPC, comportamiento de la capa digital bajo carga real, desempeño de los servicios de IA en interacción con usuarios, dinámica del Nodo Cuádruple Hélice y trazabilidad institucional de la ruta de valor.

### 6.2 Relación entre F1 y el journey individual

El diseño experimental de F1 contempla dos escalas complementarias que conviene distinguir:

- **Escala del experimento (F1):** ventana durante la cual las diez JAC estarían simultáneamente activas en el sistema si F1 se habilita. Es la escala en la que se modelarían indicadores agregados y se observaría la adopción de los componentes.
- **Escala individual del journey:** la ruta formativa y de acompañamiento documentada en el marco maestro §9 para la persona arquetípica (María), estructurada en cuatro fases pedagógicas: **Fase A — Descubrimiento y onboarding**, **Fase B — Formación N1**, **Fase C — Niveles N2–N3 y registro de iniciativa** y **Fase D — Nivel N4 y escalamiento**.

Las dos escalas se articulan así: dentro de F1 convivirían **múltiples cohortes de dignatarios escalonadas**, cada una recorriendo su journey individual. Esta lectura preserva el compromiso del marco maestro sin contradecir la estructura propuesta para el experimento.

### 6.3 Estructura propuesta en tres sub-fases

El diseño experimental de F1 se desagrega, en caso de activarse, en tres sub-fases lógicas. Cada sub-fase tendría objetivos propios y criterios de transición diferenciados. No se asignan ventanas temporales fijas: la duración de cada sub-fase dependería de la evidencia acumulada y de las decisiones de la instancia de gobernanza.

| Sub-fase | Denominación | Foco hipotético de validación | Correspondencia con journey (marco maestro §9) |
|----------|--------------|------------------------------|----------------|
| **F1.1** | Arranque | Viabilidad del onboarding, entrada por WhatsApp, estabilidad inicial de la capa digital | Fase A + inicio Fase B |
| **F1.2** | Ejecución | Sostenibilidad del modelo formativo, comportamiento de servicios de IA bajo interacción modelada, dinámica del Nodo | Fase B + Fase C |
| **F1.3** | Cierre | Capacidad de acompañamiento a postulación y suficiencia del paquete de evidencias para F2 | Fase D |

---

### 6.4 Sub-fase F1.1 — Arranque (diseño de validación)

#### Pregunta de validación
¿Es viable el onboarding comunitario del modelo JOIN en JAC reales, con consentimiento informado, perfilamiento de contexto A/B/C y primer contacto por WhatsApp, sin que la capa digital se vuelva barrera de entrada?

#### Hipótesis operativas a validar
El diseño se compromete con las siguientes hipótesis que requieren confirmación o ajuste en campo:

- **H1.1.a** — Una asamblea informativa con dignatarios permite obtener consentimiento y compromiso de participación suficiente para iniciar el journey.
- **H1.1.b** — El contacto por WhatsApp es percibido por las dignatarias como un canal de confianza para la rama de alfabetización digital.
- **H1.1.c** — El perfilamiento A/B/C propuesto (instrumentos digital y físico) recoge información suficiente para asignar ruta de formación sin fricción.
- **H1.1.d** — La capa digital es lo suficientemente estable, en su configuración inicial, para no generar abandono en las primeras dos semanas.

#### Tipos de evidencia esperada (indicadores de validación conceptual)
Para evaluar estas hipótesis, el experimento necesitaría observar evidencia de la siguiente naturaleza. Los instrumentos específicos se diseñarían en el plan operativo de F1, no aquí. Lo que sigue son **categorías de observación anticipadas**, no productos generados:

- Indicadores de validación del proceso de onboarding (p. ej., nivel de participación en asambleas, obtención de consentimientos).
- Indicadores de adopción inicial del canal WhatsApp (señales de actividad, no umbrales predefinidos).
- Indicadores cualitativos de percepción del canal y del onboarding por parte de las dignatarias.
- Indicadores técnicos de estabilidad (tipo de eventos a registrar en bitácora) sin fijar métricas de desempeño de antemano.
- Indicadores de funcionamiento del Nodo como mecanismo de gobernanza propuesto.

---

### 6.5 Sub-fase F1.2 — Ejecución (diseño de validación)

#### Pregunta de validación
¿El modelo formativo (cuatro ramas × tres contextos A/B/C) y los servicios de IA sostienen adopción cuando se someten a uso real por múltiples dignatarios y se articulan con oferta institucional del ecosistema?

#### Hipótesis operativas a validar
- **H1.2.a** — Las cuatro ramas formativas del MPC funcionan simultáneamente en los tres contextos de conectividad como rutas equivalentes (P8 UDL), no como modos degradados.
- **H1.2.b** — Los servicios IA-1 (tutor) e IA-3 (caracterizador) sostienen utilidad percibida en interacción con dignatarias reales de perfil demográfico similar a la persona arquetípica "María".
- **H1.2.c** — La figura RAI es asignable con criterio institucional y opera con supervisión humana obligatoria sin que la IA sustituya decisiones.
- **H1.2.d** — El servicio IA-2 de matchmaking produce recomendaciones que el Nodo valida como pertinentes, no ruido descontextualizado.
- **H1.2.e** — El Nodo, como mecanismo propuesto de gobernanza, logra sesionar con regularidad y decidir sobre asignaciones y matchmaking.

#### Tipos de evidencia esperada (indicadores de validación conceptual)
- Indicadores de participación modelada en las cuatro ramas con desagregación por contexto de conectividad.
- Indicadores cualitativos y cuantitativos de interacción con los servicios de IA (sin fijar volúmenes exigibles).
- Indicadores del comportamiento de la figura RAI bajo el marco de supervisión humana.
- Indicadores de gobernanza del Nodo: tipo de decisiones observables y registro de disidencias.
- Indicadores de articulación con oferta del ecosistema (CAFES, SENA, IES, programas MinInterior).

---

### 6.6 Sub-fase F1.3 — Cierre (diseño de validación)

#### Pregunta de validación
¿El acompañamiento del sistema permite a iniciativas comunitarias alcanzar condiciones reales de postulación a instrumentos de financiación externa, y el piloto produce evidencia suficiente para sustentar una evaluación formal independiente?

#### Hipótesis operativas a validar
- **H1.3.a** — La Mesa de Escalamiento Productivo, como componente institucional propuesto, logra funcionar con iniciativas reales y no solo con casos teóricos.
- **H1.3.b** — El servicio IA-4 (asistente de postulación) es útil en el ejercicio de preformulación de planes de negocio bajo validación del RAI.
- **H1.3.c** — Las iniciativas acompañadas alcanzan condiciones formales para postular a Fondo Emprender, FONAC, Comunal Despega o convocatorias de la Alcaldía —sin que esta propuesta comprometa resultados de esa postulación.
- **H1.3.d** — El paquete de evidencias resultante del experimento es adecuado para una evaluación independiente F2 bajo el mecanismo previsto en el modelo de sostenibilidad básica.

#### Tipos de evidencia esperada (indicadores de validación conceptual)
- Indicadores de funcionamiento de la Mesa de Escalamiento como escenario modelado.
- Indicadores del acompañamiento IA-4 + RAI en preformulación como interacción simulada.
- Indicadores de condiciones formales de postulación alcanzables por iniciativas acompañadas, sin anticipar aprobación.
- Categorías de información que conformarían el paquete documental del experimento.
- Indicadores de cierre del Nodo y tipo de decisiones de transición a F2 o de extensión.

---

## 7. Proyección de fases posteriores (F2–F4)

Las fases siguientes se enuncian como **proyección con criterios de habilitación**, no como compromiso. Su activación dependería de decisiones institucionales posteriores a la evaluación formal del experimento F1 y excede el alcance TRL 3 de la presente propuesta. Se incluyen en el MIC para evidenciar que el diseño contempla una ruta de escalamiento coherente, no para comprometer su ejecución.

### 7.1 F2 — Evaluación formal proyectada

Se proyecta como una evaluación independiente del experimento F1 por parte de la Alcaldía con apoyo de CIDT–UTP. Produciría un informe de hallazgos que determinaría si el modelo está en condiciones de escalar a TRL 6. Su cierre requeriría decisión institucional explícita de continuidad.

### 7.2 F3 — Expansión municipal proyectada (Año 2)

Se proyecta como extensión progresiva del modelo a un número mayor de JAC del municipio, con ajustes derivados de la evaluación de F2. En esta fase se activarían, si la Alcaldía lo decide, procesos contractuales bajo el régimen jurídico correspondiente (Ley 80/1993 y Ley 1150/2007), conforme a la tabla de cumplimiento normativo del marco maestro §16.1.

### 7.3 F4 — Replicación regional proyectada (Año 3 en adelante)

Se proyecta como replicación del modelo en otros municipios del departamento o de la región, bajo acuerdos específicos con Gobernación, Asojuntas Departamental u otras entidades territoriales. La replicación exigiría ajustes de contexto que se definirían en planes específicos por territorio.

---

## 8. Roles de actores: matriz RACI por fase

Esta sección asigna responsabilidades explícitas mediante el modelo RACI, que distingue cuatro tipos de rol sobre cada actividad:

- **R (Responsable):** ejecuta la actividad.
- **A (Aprueba):** autoriza el cierre o validación formal.
- **C (Consultado):** aporta criterio técnico o comunitario antes de la decisión.
- **I (Informado):** recibe la información una vez la decisión se ha tomado.

### 8.1 Actores del modelo

| Código | Actor | Descripción |
|--------|-------|-------------|
| **ALC** | Alcaldía de Pereira | Secretaría de Desarrollo Económico y Competitividad como entidad retadora y decisora final |
| **CIDT** | CIDT–UTP | Centro de innovación como aliado técnico-académico y garante del MPC |
| **INT** | INTEGRADAV | Equipo formulador, responsable del diseño, acompañamiento metodológico y funciones de coordinación operativa durante F0–F1. El rol de Coordinador permanente (trazabilidad, seguimiento, reportes) documentado en el modelo de sostenibilidad básica (`07_sostenibilidad_basica_borrador.md` §12.1) se asume desde INTEGRADAV en el alcance TRL 3 y se proyecta transferible a la Alcaldía en fases posteriores. |
| **ASO** | Asojuntas | Articulador comunitario departamental y puente con las JAC |
| **JAC** | JAC piloto | Diez juntas seleccionadas, una por comuna, como centro operativo |
| **RAI** | Rol de Acompañamiento Institucional | Figura técnica asignada desde los CAFES, el SENA, la UTP–CIDT, IES u otras entidades del ecosistema, según perfil del emprendimiento y fase del proceso (marco maestro §4.3). La asignación no es automática: la valida el Nodo Cuádruple Hélice. |
| **NOD** | Nodo Cuádruple Hélice | **Instancia propuesta** de gobernanza, concebida como mecanismo conceptual con sesión periódica hipotética bajo el marco jurídico de la Ley 29/1990 (marco maestro §5, Componente 3). No es un órgano constituido al momento de esta propuesta: su constitución formal y su funcionamiento son parte de lo que el experimento F1 pondría a prueba (H1.2.e). Su capacidad real de coordinación y decisión es hipotética y podría presentar limitaciones significativas. **Membresía propuesta (hipótesis):** Alcaldía (Secretaría DEC), CIDT–UTP, Asojuntas, CAFES, SENA, MinInterior (cuando aplica al perfil de la iniciativa) y representación rotativa de las JAC participantes. INTEGRADAV participaría hipotéticamente como facilitador técnico sin voto. |
| **INS** | Instituciones de acompañamiento | Actores institucionales del ecosistema que ejercen el rol RAI o aportan oferta especializada: CAFES, SENA, IES, programas MinInterior y, cuando corresponda, instrumentos como Fondo Emprender y FONAC. Se distinguen del rol RAI en que la institución es un actor y el RAI es el rol operativo que la institución encarna. |
| **OPT** | Operador técnico | Responsable de la capa digital (plataforma JOIN, WhatsApp Business API, servicios de IA, integraciones) bajo supervisión de CIDT–UTP |

### 8.1 bis Encuadre TRL 3 de las matrices RACI como hipótesis de gobernanza

Las matrices que siguen son una **hipótesis de distribución de responsabilidades** sujeta a validación. No son un contrato institucional ya suscrito, no reflejan un acuerdo cerrado con los actores referenciados y no presumen que esas instituciones hayan aceptado los roles que la matriz les propone. Son artefactos conceptuales propios del alcance TRL 3: ofrecen una **propuesta específica de cómo podrían distribuirse los dominios de decisión, ejecución, consulta e información**, formulada con precisión suficiente para que actores reales puedan discutirla, ajustarla o rechazarla.

Cuatro aclaraciones son necesarias para su lectura:

- Las asignaciones se expresan en términos de **actores institucionales**, no de personas nominadas. Su traducción a responsables operativos concretos requeriría acuerdos bajo Ley 29/1990 y Decreto 393/1991 que exceden el alcance TRL 3.
- Las asignaciones de aprobación (**A**) son hipótesis sobre quién debería aprobar qué. **No presumen aceptación institucional**; su formalización corresponde a la activación operativa de F0 y al diálogo con los actores referenciados.
- La matriz es **revisable en cualquier momento** por el Nodo Cuádruple Hélice —como instancia propuesta de gobernanza— conforme al mecanismo de ajuste de diseño descrito en §10.3. Las asignaciones pueden moverse, fusionarse o dividirse si los actores reales determinan, una vez involucrados, que el reparto propuesto no calza con sus capacidades, mandatos o disponibilidad.
- La validación de la matriz es, de hecho, una de las hipótesis del experimento F1 (ver §6.5, H1.2.c y H1.2.e). El MIC no asume que esta distribución funcione: propone someterla a prueba.

Con este encuadre, las matrices son defensibles ante jurado, ante la Alcaldía y ante los mecanismos de control público previstos en la Ley 1712/2014 como **hipótesis de gobernanza**, no como documento acordado ni como compromiso operativo vigente.

### 8.2 Matriz RACI — F0 Diseño y validación conceptual

| Actividad | ALC | CIDT | INT | ASO | JAC | RAI | NOD | INS | OPT |
|-----------|:---:|:----:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| Consolidación del diseño técnico y del MPC | I | A | R | C | – | – | C | C | C |
| Definición de criterios de elegibilidad de JAC | A | C | C | C | I | – | R | C | – |
| Modelado del procedimiento de selección de JAC † | A | C | C | C | C | – | R | – | – |
| Esquema conceptual de acuerdos institucionales † | A | C | C | C | – | – | R | C | – |
| Diseño de arquitectura pedagógica por rama y contexto | I | A | R | C | – | C | C | C | C |
| Diseño de indicadores de aprobación teórica | I | A | C | – | – | – | – | R | – |
| Especificación de condiciones requeridas del entorno técnico † | I | A | C | – | – | – | – | – | R |
| Diseño preliminar del esquema de validación de F1 | A | A | R | C | C | C | C | C | C |
| Cierre formal de F0 | A | A | R | C | I | – | C | I | I |

† Las actividades marcadas con † distinguen dos horizontes: en el bloque A de F0 (TRL 3) se entrega el diseño conceptual; la ejecución efectiva corresponde al bloque B (TRL 4+) y no forma parte del paquete actual.

### 8.3 Matriz RACI — F1 Validación experimental extendida propuesta

#### F1.1 Arranque

| Actividad | ALC | CIDT | INT | ASO | JAC | RAI | NOD | INS | OPT |
|-----------|:---:|:----:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| Asambleas de onboarding con las 10 JAC | I | C | R | C | R | – | I | – | – |
| Registro y consentimiento de participantes | I | C | C | C | R | – | I | – | C |
| Activación de rama de alfabetización digital | I | C | C | – | C | – | I | – | R |
| Perfilamiento de contexto operativo (A/B/C) | I | C | C | – | C | – | I | – | R |
| Estabilización técnica en producción | I | A | C | – | I | – | I | – | R |
| Primera sesión mensual del Nodo | I | C | C | C | I | I | R | C | I |
| Cierre formal de F1.1 | A | A | R | C | C | – | C | I | C |

#### F1.2 Ejecución

| Actividad | ALC | CIDT | INT | ASO | JAC | RAI | NOD | INS | OPT |
|-----------|:---:|:----:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| Operación de las cuatro ramas formativas | I | A | C | C | R | C | I | R | C |
| Aplicación de indicadores de aprobación teórica | I | A | C | – | C | C | – | R | C |
| Caracterización de iniciativas en Observatorio | I | C | C | C | R | C | I | – | C |
| Movilización a componentes presenciales | I | C | C | C | R | C | I | C | – |
| Asignación de RAI a emprendimientos | I | C | C | C | C | I | A | R | – |
| Matchmaking con oferta del ecosistema | I | C | C | C | I | C | A | C | R |
| Sesiones mensuales del Nodo | I | C | C | C | I | I | R | C | I |
| Cierre formal de F1.2 | A | A | R | C | C | C | C | C | C |

#### F1.3 Cierre

| Actividad | ALC | CIDT | INT | ASO | JAC | RAI | NOD | INS | OPT |
|-----------|:---:|:----:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| Operación de la Mesa de Escalamiento | I | C | C | C | C | R | A | C | C |
| Preformulación de planes de negocio | I | C | C | – | C | R | C | C | C |
| Postulación a fondos e instrumentos | I | C | C | – | C | R | C | C | – |
| Consolidación del informe final del piloto | A | A | R | C | C | C | C | C | C |
| Preparación del paquete para F2 | A | A | R | C | I | I | C | I | C |
| Cierre formal de F1 | A | A | R | C | C | C | C | I | I |

### 8.4 Lectura transversal de la hipótesis de gobernanza

La hipótesis de distribución propuesta, si se validara, arrojaría un patrón consistente:

- **A la Alcaldía se le propone aprobar** las decisiones de cierre de fase y las definiciones estratégicas, sin ejecución operativa. Su rol hipotético es decisor final e informado continuo.
- **A CIDT–UTP se le propone aprobar** lo técnico-pedagógico en su dominio de garantía del MPC, acompañando transversalmente todas las fases.
- **A INTEGRADAV se le propone ejecutar** el diseño, la consolidación documental y el acompañamiento metodológico del experimento.
- **A las JAC se les propone ejecutar** onboarding comunitario, registro, movilización y caracterización de iniciativas; el diseño las asume como actor operativo, no como receptor pasivo.
- **Al Nodo Cuádruple Hélice, como instancia propuesta,** se le asigna hipotéticamente aprobar selección de JAC, asignación de RAI y matchmaking.
- **Al RAI se le propone ejecutar** el acompañamiento técnico de los emprendimientos en la ruta de seguimiento en plataforma.
- **Al operador técnico se le propone ejecutar** la capa digital bajo supervisión de CIDT.

Esta hipótesis de distribución busca evitar que un solo actor acumule responsabilidades incompatibles y mantener la supervisión humana obligatoria prevista en el marco ético del sistema. Su validación efectiva es parte de lo que el experimento F1 pondría a prueba.

---

## 9. Umbrales de referencia y condiciones de avance (supuestos de diseño a validar)

> **Encuadre TRL 3 de esta sección.** Los números que aparecen a continuación (porcentajes, cantidades de iniciativas, sesiones del Nodo, RAI asignados) son **rangos de referencia exploratorios**, no predicciones calibradas en campo ni umbrales validados por iteraciones previas. Son **supuestos preliminares de diseño, sujetos a ajuste**, formulados para hacer explícita la lógica con la que se evaluaría el experimento si se activara —lógica que bajo TRL 4–5 quedaría sujeta a calibración con datos reales—. No deben leerse como compromisos de desempeño del paquete TRL 3, ni como promesas de resultados, ni como evidencia de que el sistema ya ha sido sometido a prueba. Su valor consiste en hacer visible el criterio de juicio, no en anticipar comportamientos del sistema. El propio MIC contempla, en §3.8 y §10.3, que estos rangos se ajusten —incluso sustancialmente— si la evidencia del experimento así lo justifica.
>
> **Sobre los valores numéricos.** Los valores numéricos definidos (80 %, 65 %, 15 iniciativas, 10 emprendimientos, 12 sesiones, etc.) corresponden a **órdenes de magnitud plausibles** para permitir la evaluabilidad del modelo y no a resultados calibrados empíricamente. Ninguno de ellos ha sido derivado de iteraciones previas ni de datos de campo: son estimaciones de diseño basadas en la lógica del sistema y en referencias de programas análogos, cuyo propósito es hacer explícito el criterio con el que se juzgaría el experimento, no predeterminar sus resultados.

Los valores numéricos definidos corresponden a órdenes de magnitud plausibles para permitir la evaluabilidad del diseño y no a resultados calibrados empíricamente. Estos umbrales son de carácter exploratorio y podrán ser ajustados en función de los hallazgos derivados de procesos posteriores de validación.

### 9.1 Tipología de condiciones

- **Rangos de referencia exploratorios (supuestos cuantitativos preliminares, sujetos a ajuste):** números de diseño que indican, hipotéticamente, cuándo una fase habría producido evidencia suficiente para habilitar la siguiente. Son referencias abiertas a ajuste sustancial —no mínimos contractuales ni umbrales calibrados— y su función es dar estructura al criterio de juicio, no predeterminar resultados.
- **Condiciones de legitimidad (hipótesis institucionales a validar):** aprobaciones formales y validaciones del Nodo Cuádruple Hélice como instancia propuesta. Son supuestos sobre cómo operaría la gobernanza, a contrastar en el experimento.
- **Chequeos de salud del sistema (supuestos de sostenibilidad):** alertas y riesgos que el diseño anticipa como relevantes. Son hipótesis sobre qué podría desestabilizar la validación.

Las tres categorías se concibieron para operar conjuntamente: bajo un experimento activo, una fase sólo avanzaría si los rangos de referencia se cumplen o se ajustan explícitamente, se obtienen las condiciones de legitimidad previstas y se documenta la mitigación de los riesgos activos pertinentes.

### 9.1 bis Trazabilidad con la matriz oficial de indicadores de piloto

Los rangos de referencia que siguen dialogan con la **matriz de indicadores de piloto Año 1** definida en el marco maestro §12.3 (I-01 a I-13). La relación conceptual es la siguiente:

- Los **indicadores del marco maestro** son referencias hipotéticas de resultado para el experimento completo (diez JAC): en torno a 70–80 % de completación teórica (I-02), en torno a 55–65 % de aprobación del indicador teórico (I-03), en el orden de 10 a 15 iniciativas registradas (I-04), en el orden de 5 a 8 postuladas (I-05), en el orden de 2 a 4 aprobadas (I-06), sesiones periódicas del Nodo (I-07), en el orden de 8 a 10 emprendimientos con RAI asignado (I-13), entre otros. **Estos valores son rangos exploratorios preliminares, no umbrales calibrados por iteraciones previas**: reflejan la mejor estimación de diseño disponible en TRL 3, y están explícitamente sujetos a revisión con datos reales en TRL 4–5.
- Los **rangos de referencia del MIC** son compuertas hipotéticas de avance entre sub-fases. No redefinen los rangos del marco maestro: los descomponen en hitos intermedios que, si se cumplen, indicarían que el experimento mantiene la dirección esperada.

En consecuencia, cualquier número citado en los apartados 9.2 a 9.5 referencia al indicador correspondiente del marco maestro y **puede ser ajustado —incluso sustancialmente—** por el Nodo como parte del mecanismo de ajuste de diseño previsto en §10.3 si la evidencia del experimento lo justifica. Los números no son condiciones cerradas: son **puntos de partida exploratorios** para estructurar el criterio de evaluación.

### 9.2 Compuerta F0 → F1

Condiciones para habilitar el inicio del piloto.

#### Rangos de referencia exploratorios (supuestos preliminares, sujetos a ajuste)
- Diez JAC identificadas según los criterios de elegibilidad definidos en F0, con registro de aceptación verificable.
- Cuatro ramas formativas con al menos el primer módulo disponible simultáneamente en los tres contextos de conectividad.
- Cinco servicios de IA con prototipos funcionales evaluados en casos de prueba documentados.
- Indicadores de aprobación teórica diseñados para los módulos de arranque de cada rama.
- En el orden de dos a cuatro acuerdos o manifestaciones de interés con instituciones del ecosistema (CIDT–UTP más una o dos adicionales entre Asojuntas, CAFES, SENA, IES). Estas cifras son referencias orientativas.

#### Condiciones de legitimidad (hipótesis institucionales a validar)
- Registro verificable de aprobación del diseño por la Alcaldía y por CIDT–UTP.
- Registro del Nodo Cuádruple Hélice que consigne el criterio aplicado en la identificación de las JAC y valide su composición.
- Diseño preliminar del esquema de validación de F1 aprobado con responsables hipotéticos y secuencia de referencia.

#### Chequeos de salud del sistema (supuestos de sostenibilidad)
- Sin riesgos abiertos de no disponibilidad del canal WhatsApp Business API.
- Sin riesgos abiertos sobre el tratamiento de datos personales conforme a la Ley 1581/2012.
- Sin objeciones institucionales pendientes de Asojuntas o de cualquier JAC seleccionada.
- Existencia de un protocolo de gestión de incidentes técnicos con responsables identificados.

### 9.3 Compuerta F1.1 → F1.2

Condiciones para pasar de la sub-fase de arranque a la de ejecución.

#### Rangos de referencia exploratorios (supuestos preliminares, sujetos a ajuste)
- La totalidad de las JAC identificadas con proceso de onboarding modelado (Fase A del journey individual completada en la primera cohorte). Este valor se toma como referencia de completitud, no como umbral rígido.
- Participantes registrados con perfil de contexto operativo (A, B o C) asignado.
- Rama de alfabetización digital activa con cobertura de la primera cohorte durante la Fase B del journey, con uso sostenido del canal WhatsApp verificable en registros.
- Al menos una sesión periódica del Nodo Cuádruple Hélice con registro publicado. Este rango es exploratorio.

#### Condiciones de legitimidad (hipótesis institucionales a validar)
- Registro de cierre de F1.1 verificable por Alcaldía, CIDT–UTP e INTEGRADAV.
- Validación del Nodo Cuádruple Hélice sobre el estado de arranque.
- Confirmación de CIDT–UTP de estabilidad técnica suficiente.

#### Chequeos de salud del sistema (supuestos de sostenibilidad)
- Bitácora de incidentes técnicos sin eventos críticos sin resolver al cierre de la sub-fase.
- Sin alertas activas de abandono masivo por parte de alguna JAC participante.
- Sin incumplimientos documentados del principio de supervisión humana obligatoria.

### 9.4 Compuerta F1.2 → F1.3

Condiciones hipotéticas para pasar de la sub-fase de ejecución a la de cierre. Los umbrales de esta compuerta constituyen la **descomposición hipotética y progresiva de los indicadores de referencia I-02, I-03, I-04, I-07 y I-13** del marco maestro §12.3: su cumplimiento en F1.2 —si se confirma en campo— indicaría que el experimento conserva dirección hacia las metas consolidadas del piloto al cierre de F1.

#### Rangos de referencia exploratorios (supuestos preliminares, sujetos a ajuste)
- En torno a un 70–80 % de los participantes activos de las cohortes avanzadas ha completado la fase teórica de al menos un módulo en alguna rama (referencia exploratoria derivada de I-02, sujeta a calibración).
- En torno a un 55–65 % de quienes completaron fase teórica ha aprobado el indicador correspondiente y avanzado a fase práctica (referencia exploratoria derivada de I-03, sujeta a calibración).
- En el orden de 10 a 15 iniciativas productivas registradas y caracterizadas en el Observatorio Comunal (referencia exploratoria de I-04, sujeta a ajuste).
- En el orden de 8 a 10 emprendimientos con RAI asignado y dominio de acompañamiento documentado (referencia exploratoria de I-13, sujeta a ajuste).
- Sesiones periódicas del Nodo Cuádruple Hélice durante la sub-fase, con registro verificable (referencia exploratoria de aporte acumulado a I-07, sujeta a calibración).

Todos estos rangos son **puntos de partida para estructurar el juicio del experimento**, no umbrales validados por iteraciones previas. Su ajuste es esperable y deseable conforme se acumule evidencia.

#### Condiciones de legitimidad (hipótesis institucionales a validar)
- Registro de cierre de F1.2 verificable por Alcaldía, CIDT–UTP e INTEGRADAV.
- Validación del Nodo Cuádruple Hélice sobre la consistencia de la articulación con instituciones de acompañamiento.
- Confirmación de INTEGRADAV sobre el cumplimiento del MPC en los contenidos y evaluaciones aplicados.

#### Chequeos de salud del sistema (supuestos de sostenibilidad)
- Sin riesgos activos sobre la integridad de los datos del Observatorio.
- Sin alertas de sesgos en los servicios de IA detectados en la evaluación rutinaria.
- Sin emprendimientos huérfanos (sin RAI asignado) entre los que ya entraron a ruta de seguimiento.
- Sin objeciones activas de JAC participantes sobre el modelo de gobernanza dual del monitoreo.

### 9.5 Compuerta F1.3 → F2

Condiciones hipotéticas para cerrar el experimento F1 y habilitar la evaluación formal. Los umbrales de esta compuerta dialogan con los indicadores de referencia I-02, I-03, I-05, I-06, I-07 y I-13 del marco maestro §12.3, pero permanecen sujetos a calibración si el experimento demuestra que las referencias iniciales no son adecuadas.

#### Rangos de referencia exploratorios (supuestos preliminares, sujetos a ajuste)
- Cumplimiento consolidado aproximado de I-02 (en torno a 70–80 % de participantes completan fase teórica) y de I-03 (en torno a 55–65 % aprueban indicador teórico) al cierre del experimento. Estos porcentajes son **rangos exploratorios preliminares**, no umbrales rígidos derivados de iteraciones previas.
- En el orden de 5 a 8 iniciativas con preparación documentada para postulación a fondos externos (referencia exploratoria de I-05, sujeta a ajuste).
- En el orden de 2 a 4 postulaciones radicadas formalmente a instrumentos de financiación — Fondo Emprender, FONAC, Comunal Despega o convocatorias de la Alcaldía — con referencia exploratoria de aprobaciones al cierre o en un período posterior (referencia de I-06, sujeta a ajuste).
- Sesiones periódicas del Nodo Cuádruple Hélice documentadas en registros verificables (referencia exploratoria de I-07, sujeta a calibración).
- Informe final del experimento consolidado con los indicadores comprometidos en el marco maestro §12.3.
- Paquete de evidencias para F2 completo: datos estructurados, registros, bitácoras y hallazgos cualitativos documentados, en condiciones de ser entregado al evaluador independiente definido en el modelo de sostenibilidad básica.

#### Condiciones de legitimidad (hipótesis institucionales a validar)
- Registro de cierre de F1 verificable por Alcaldía, CIDT–UTP, Asojuntas e INTEGRADAV.
- Validación final del Nodo Cuádruple Hélice sobre el estado del ecosistema articulado.
- Confirmación de la Alcaldía de que el paquete de evidencias es suficiente para habilitar la evaluación formal.

#### Chequeos de salud del sistema (supuestos de sostenibilidad)
- Sin reclamaciones abiertas en materia de tratamiento de datos personales.
- Sin incumplimientos pendientes de los principios éticos de la IA.
- Sin conflictos activos entre JAC participantes, RAI o instituciones aliadas.
- Plan de transición a F2 documentado con responsables y ventana temporal.

### 9.6 Compuertas hacia fases de proyección (F2 → F3 → F4)

Por ser fases de proyección, las compuertas hacia F3 y F4 se enuncian como condiciones generales que se desarrollarán con detalle únicamente si la Alcaldía decide activar dichas fases tras la evaluación formal:

- **F2 → F3:** requiere informe de evaluación con hallazgos favorables, decisión institucional explícita de la Alcaldía, asignación de recursos adicionales y ajustes de diseño documentados.
- **F3 → F4:** requiere evidencia de sostenibilidad municipal, acuerdos con entidades territoriales regionales y planes de adaptación por contexto territorial específico.

Estas compuertas no se desarrollan con umbrales de referencia en la presente propuesta porque exceden el alcance TRL 3 declarado.

---

## 10. Gobernanza del proceso de implementación (mecanismos conceptuales)

Esta sección describe los **principios conceptuales de gobernanza** que el MIC propone como hipótesis. Son artefactos de diseño institucional —no procedimientos vigentes, no reglamentos aprobados, no órganos en funcionamiento— formulados al nivel de **principios orientadores**, no de manuales de operación. Su propósito es indicar qué tipo de mecanismos se anticipan como necesarios, no prescribir cómo se ejecutarían paso a paso. La forma específica de estos mecanismos se definiría en caso de activarse el experimento F1.

### 10.1 Principio de cierre de fase

Se plantea como posible mecanismo de cierre que cada transición entre fases o sub-fases produzca, en caso de activarse, un **registro de cierre verificable** que documente:

- Verificación de criterios con evidencia asociada.
- Registro de aprobaciones obtenidas.
- Estado de los chequeos de salud del sistema.
- Decisión explícita de avance, extensión o ajuste.

La forma específica del registro y su esquema de archivo se definirían al activar el experimento.

### 10.2 Principio de extensión de fase

Se plantea como posible mecanismo que, cuando una fase no alcanzara sus criterios en la ventana prevista, los actores con rol de aprobación pudieran emitir una declaración de extensión que documentara la nueva ventana temporal, los criterios pendientes y el plan de cierre. La forma específica de este mecanismo se definiría al activar el experimento.

### 10.3 Principio de ajuste de diseño

Se plantea como posible mecanismo que, si durante el experimento F1 se identificaran hallazgos que exigieran modificar el diseño, el equipo formulador preparara una propuesta de ajuste revisada por el garante técnico-pedagógico y aprobada por la instancia de gobernanza. La forma específica de este mecanismo se definiría al activar el experimento.

### 10.4 Rol proyectado del Nodo Cuádruple Hélice como garante del MIC (modelo teórico de gobernanza)

El Nodo Cuádruple Hélice, tal como se describe en este documento, es un **modelo teórico de gobernanza**: una hipótesis de diseño institucional que no constituye instancia activa, no implica participación real de los actores referenciados y no presume que dichos actores hayan aceptado los roles que el modelo les propone. En caso de constituirse formalmente en TRL 4+, el Nodo sería la instancia permanente que acompañaría la implementación a lo largo de todas las fases. Sus funciones propuestas — hipótesis funcionales, no atribuciones vigentes — son:

- Modelar la aprobación de la identificación de JAC, la asignación de RAI y las validaciones de matchmaking.
- Ser el espacio hipotético de resolución de tensiones entre actores del ecosistema.
- Validar los ajustes de diseño propuestos por el equipo formulador.
- Recomendar a la Alcaldía el avance, la extensión o el ajuste de fases.

Ninguna de estas funciones está en ejercicio al momento de esta propuesta. Los roles definidos, los momentos de decisión y las validaciones descritas son parte del **diseño conceptual** del mecanismo, no evidencia de que el mecanismo ya opera. Su capacidad de decisión es hipotética, su comportamiento no ha sido validado, y podría presentar limitaciones significativas en coordinación interinstitucional.

El comportamiento efectivo de esta instancia podría diferir significativamente del diseño propuesto, por lo que su configuración, dinámicas de interacción y capacidad de incidencia constituyen elementos centrales a validar en fases posteriores de maduración tecnológica.

---

## 10 bis. Limitaciones del modelo, aspectos no validados y dependencias críticas

> El presente modelo está diseñado para ser **evaluable**, no para ser **infalible**. Esta sección explicita las limitaciones reconocidas, los aspectos que permanecen sin validación y las dependencias cuya materialización es incierta. Su inclusión no debilita la propuesta: la fortalece, porque un diseño TRL 3 que no reconociera sus propios límites sería inverosímil.

### 10 bis.1 Limitaciones reconocidas del diseño

- **Ausencia de datos empíricos.** Ningún componente del MIC ha sido contrastado con datos de campo. Los flujos, los rangos de referencia, las asignaciones RACI y los mecanismos de gobernanza son hipótesis plausibles, no comportamientos observados.
- **Sesgo de coherencia.** El alto grado de articulación interna del documento refleja un ejercicio de diseño riguroso, no una prueba de funcionamiento. Es posible —y esperable— que la interacción entre componentes bajo condiciones reales produzca fricciones, contradicciones e incompatibilidades que el diseño conceptual no ha podido anticipar.
- **Limitación de perspectiva.** El diseño ha sido elaborado por el equipo formulador con consulta a referentes del ecosistema, pero no incorpora la perspectiva directa de dignatarias de JAC, de RAI potenciales ni de operadores técnicos como co-diseñadores. Esta limitación podría traducirse en supuestos culturales, tecnológicos o institucionales desalineados con la realidad de los actores.
- **Dependencia de contexto político-institucional.** El modelo asume estabilidad institucional, continuidad de política pública y disposición de la Alcaldía. Cambios de administración, reorientaciones presupuestales o cambios normativos podrían invalidar supuestos fundamentales del diseño.
- **Simplificación de la heterogeneidad comunal.** El diseño trabaja con una persona arquetípica ("María") y tres contextos de conectividad (A/B/C). La realidad de las 660 JAC del municipio es considerablemente más diversa; el modelo reconoce esta simplificación como una limitación deliberada para hacer viable el prototipo conceptual.

### 10 bis.2 Aspectos explícitamente no validados en TRL 3

Los siguientes aspectos permanecen sin validación y constituyen preguntas abiertas para TRL 4–5:

- La **disposición real de las JAC** a participar en un programa de esta naturaleza, más allá de la disposición hipotética modelada en el diseño.
- La **capacidad efectiva de las instituciones del ecosistema** (CAFES, SENA, IES) para ejercer el rol RAI con la dedicación que el modelo requiere.
- La **estabilidad, usabilidad y escalabilidad** de la capa digital bajo uso real con dignatarias de perfil demográfico diverso.
- La **dinámica real del Nodo Cuádruple Hélice** como espacio de gobernanza: periodicidad, asistencia, calidad de las decisiones y manejo de conflictos.
- El **comportamiento de los servicios de IA** con usuarios reales en contextos de baja alfabetización digital, incluyendo sesgos no controlados en las recomendaciones de matchmaking y caracterización.
- La **sostenibilidad del modelo formativo** de cuatro ramas simultáneas en dignatarios con carga de trabajo voluntario preexistente.

### 10 bis.3 Dependencias críticas no controlables por el diseño

- **Decisión institucional de la Alcaldía** de activar la fase F0 operativa y de habilitar la transición a F1.
- **Disponibilidad de WhatsApp Business API** bajo condiciones de uso comunitario no comercial, incluyendo políticas de Meta sobre uso institucional.
- **Voluntad política y presupuestal** para suscribir los convenios y cartas de intención que el modelo requiere como condiciones de entrada a F1.
- **Estabilidad del equipo formulador (INTEGRADAV)** y del aliado técnico-académico (CIDT–UTP) durante la ventana temporal modelada.
- **Condiciones de seguridad y orden público** en las comunas donde se ubicarían las JAC piloto.

---

## 10 ter. Escenarios de fallo estructural del modelo

> Un diseño TRL 3 que no contemplara la posibilidad de fracaso no sería creíble. Esta sección describe escenarios en los que el modelo podría fallar de manera estructural —no por ajustes menores, sino por quiebre de supuestos fundamentales—. Su inclusión permite al jurado y a la Alcaldía evaluar la robustez del diseño frente a adversidades plausibles.

### Escenario F-1: Baja adopción comunitaria

**Descripción.** Las JAC participantes no adoptan el modelo formativo con la intensidad que el diseño requiere. La asistencia a formación es esporádica, el uso de WhatsApp como canal de aprendizaje es percibido como intrusivo y las dignatarias priorizan otras responsabilidades sobre la participación en JOIN.

**Impacto.** Los rangos de referencia de completación (I-02) y aprobación (I-03) no se alcanzan ni en órdenes de magnitud. El modelo formativo pierde viabilidad como ruta de empoderamiento.

**Indicador temprano.** Tasas de interacción con IA-1 significativamente por debajo de lo esperado en las primeras cuatro semanas de F1.1.

### Escenario F-2: Conflictos institucionales en el ecosistema

**Descripción.** Los actores del ecosistema (Alcaldía, CIDT–UTP, Asojuntas, instituciones de acompañamiento) no logran coordinarse efectivamente. El Nodo Cuádruple Hélice no consigue sesionar con regularidad o sus decisiones son bloqueadas por desacuerdos institucionales.

**Impacto.** La gobernanza del modelo colapsa. Las asignaciones de RAI se estancan, el matchmaking pierde legitimidad y las JAC pierden confianza en el sistema.

**Indicador temprano.** Dos o más sesiones consecutivas del Nodo sin quórum o sin capacidad de tomar decisiones vinculantes.

### Escenario F-3: Sesgos no controlados en los servicios de IA

**Descripción.** Los servicios de IA (particularmente IA-2 matchmaking e IA-3 caracterizador) producen recomendaciones sesgadas que favorecen sistemáticamente a ciertos perfiles de JAC o de iniciativas productivas, o que desvalorizan contextos de conectividad B y C.

**Impacto.** El principio de equivalencia de rutas (P8 del MPC) se quiebra. Las JAC en contextos C perciben el sistema como discriminatorio. El modelo pierde legitimidad comunitaria.

**Indicador temprano.** Disparidad significativa en las recomendaciones de matchmaking entre contextos A, B y C sin justificación técnica documentada.

### Escenario F-4: Ruptura del esquema de gobernanza

**Descripción.** El Nodo Cuádruple Hélice, como instancia propuesta, resulta inviable como mecanismo de gobernanza. Los actores no aceptan los roles propuestos, la Alcaldía no ejerce el rol de aprobación con la regularidad requerida, o INTEGRADAV no logra sostener la coordinación operativa.

**Impacto.** El modelo pierde su estructura de supervisión humana. Las decisiones se toman de facto por inercia o por el actor con más poder, no por el mecanismo diseñado.

**Indicador temprano.** Acumulación de decisiones pendientes (asignación de RAI, validación de matchmaking) sin resolución durante más de un ciclo mensual.

### Escenario F-5: Fatiga comunitaria y abandono progresivo

**Descripción.** Las dignatarias que inician el journey lo abandonan progresivamente al percibir que la carga formativa (cuatro ramas, 24 semanas) excede su disponibilidad real como voluntarias comunales.

**Impacto.** Las cohortes se desgranan. El modelo no produce evidencia suficiente para sostener la evaluación formal en F2. Los indicadores I-04 (iniciativas registradas) e I-05 (postulaciones) no se alcanzan.

**Indicador temprano.** Tasa de abandono superior al 40 % antes de la semana 12 del journey individual.

Estos escenarios no son predicciones: son **supuestos de adversidad** que el diseño reconoce como plausibles. Su valor consiste en demostrar que el modelo no ignora la posibilidad de fracaso, sino que la incorpora como variable del experimento. La respuesta a cada escenario —si se materializara— dependería de los mecanismos de ajuste de diseño propuestos en §10.3 y de las decisiones institucionales que exceden el alcance TRL 3.

---

## 11. Cierre

El Modelo de Implementación en Comunidad es el **diseño de validación conceptual y experimental** de JOIN: un conjunto articulado de hipótesis de arquitectura, gobernanza, operación y medición, formuladas con suficiente precisión para poder ser contrastadas cuando el sistema se someta a validación experimental. No describe un despliegue en curso, no promete resultados, no compromete acuerdos, y no presume dinámicas ya probadas. Lo que ofrece es un diseño **abierto, ajustable y auditable**, consistente con el nivel TRL 3 declarado.

En alcance TRL 3, el MIC entrega con profundidad de diseño una fase —F0 Diseño y validación conceptual, separada en bloque A (actividades de diseño entregadas) y bloque B (alistamiento preoperativo, fuera de alcance)— y describe como diseño de experimento una segunda —F1 Validación experimental extendida, estructurada como preguntas de validación + hipótesis operativas + tipos de evidencia—. Las fases posteriores quedan enunciadas como proyección, condicionadas a la evidencia producida en el experimento F1 y a decisiones institucionales formales.

La matriz RACI, los rangos de referencia exploratorios, la membresía del Nodo, la estructura de sub-fases y los flujos de validación son, todos, **hipótesis explícitas sometidas al experimento**, no acuerdos ya cerrados. Su valor como propuesta no reside en estar consumados, sino en estar formulados con la nitidez que hace posible su validación. Esta disciplina convierte el nivel de madurez en activo competitivo: la propuesta no promete más de lo que puede entregar, y lo que entrega lo presenta como **evidencia de diseño validable**, **hipótesis de gobernanza auditables** y **rangos de referencia exploratorios calibrables**.

El MIC, articulado con el MPC y con los cuatro componentes del sistema, responde a la exigencia del reto oficial en el plano que corresponde a TRL 3: un **diseño validable** de un modelo integral, accesible y de alto impacto, construido para no dejar por fuera ninguna JAC por razón de conectividad, ubicación o capacidad inicial, y listo para ser sometido a validación experimental extendida en caso de decisión institucional favorable.

El presente modelo no constituye un esquema de implementación ni un piloto en despliegue, sino una formulación conceptual estructurada orientada a su validación controlada. Aunque el nivel de detalle permite anticipar comportamientos del sistema, esto no implica que dichos comportamientos hayan sido verificados en entorno real ni que el modelo esté listo para su adopción operativa.

---

## JOIN. Ni una JAC por fuera.
