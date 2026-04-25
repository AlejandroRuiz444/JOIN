# Guía Única de Handoff Figma — Andrés (JOIN TRL3)

**Estado:** EN_REVISIÓN  
**Objetivo:** convertir la arquitectura cerrada (O5) en mockups de Figma coherentes, completos y listos para jurado.  
**Referencias normativas:**  
- `proyecto_final_trl3/03_arquitectura_funcional/arquitectura_funcional_v1.md`  
- `docs/GLOSARIO.md`  
- `artifacts/mockups/05_flujo_experiencia_usuario_JOIN.md` (flujo UX base)

---

## 1) Propósito, alcance TRL3 y regla de oro

Esta guía define exactamente qué diseñar en Figma, módulo por módulo, y cómo debe comportarse cada flujo según la arquitectura JOIN.

**Alcance TRL3:**
- Diseñar experiencia funcional verificable (no implementación técnica final).
- Cubrir roles, módulos y Contextos A/B/C con equivalencia funcional.
- Dejar claro qué pasa antes, durante y después de cada interacción.

**Regla de oro (obligatoria):**  
Si un mockup contradice O5 o el glosario, el mockup está incorrecto aunque “se vea bonito”.

---

## 2) Nomenclatura obligatoria (usar tal cual)

| Elemento | Término obligatorio |
|---|---|
| Actor comunitario líder | Dignatario / Líder JAC |
| Usuario en formación | Participante |
| Acompañamiento institucional | RAI (Rol de Acompañamiento Institucional) |
| Actor estatal | Funcionario Alcaldía |
| Conectividad plena | Contexto A |
| Conectividad parcial/híbrida | Contexto B |
| Conectividad intermitente/sin red estable | Contexto C |
| Plataforma | PWA JOIN |
| Componente conversacional | Bot Conversacional JOIN (WhatsApp) |
| Evaluación de paso a práctica | Compuerta teórica |

**Convención visual recomendada en Figma para Contextos:**
- Contexto A: etiqueta azul.
- Contexto B: etiqueta ámbar.
- Contexto C: etiqueta verde.

---

## 3) Mapa maestro de módulos (catálogo mínimo obligatorio)

| # | Módulo | Objetivo funcional | Actor principal | Entrada | Salida | Dueño funcional |
|---|---|---|---|---|---|---|
| 1 | Onboarding WhatsApp + instalación PWA | Perfilar y activar acceso | Participante / JAC | Conversación inicial + consentimiento | Perfil A/B/C + acceso a PWA | JAC + IA-1 |
| 2 | Home / Dashboard principal | Centro de control del usuario | Participante | Perfil activo + progreso | Accesos a módulos y estado | Plataforma |
| 3 | Catálogo + detalle de módulos | Elegir ruta formativa | Participante | Rama asignada | Inicio de aprendizaje | Plataforma |
| 4 | Lección teórica + recursos | Consumir contenido | Participante | Módulo seleccionado | Avance guardado | Plataforma |
| 5 | Compuerta teórica | Decidir avance o refuerzo | Participante / RAI | Evidencia/cuestionario | Aprobado o refuerzo | RAI |
| 6 | Agendamiento práctica CAFES/SENA | Conectar teoría con práctica | Participante / JAC | Compuerta aprobada | Cita programada | RAI + JAC |
| 7 | Progreso + notificaciones | Sostener continuidad | Participante | Eventos de avance | Alertas y recordatorios | IA-5 + Plataforma |
| 8 | Panel JAC (vigencia) | Seguimiento comunitario | Dignatario / Líder JAC | Estado de participantes | Alertas de vigencia | JAC |
| 9 | Panel RAI (trazabilidad) | Validación técnica y documental | RAI | Evidencias e iniciativas | Validación, observaciones y ruta | RAI |
| 10 | Panel Alcaldía (analítica) | Visión territorial agregada | Funcionario Alcaldía | Datos consolidados | Reportes y decisiones | Alcaldía |
| 11 | Estados offline/sync (cross-module) | Garantizar continuidad en Contexto C | Participante / RAI | Uso sin red | Cola + sincronización + confirmación | Plataforma + ETL |

---

## 4) Especificación módulo a módulo (qué hacer en Figma y cómo funciona)

### 4.1 Módulo 1 — Onboarding WhatsApp + instalación PWA
**Pantallas Figma:**
- `M01_01_WA_Bienvenida`
- `M01_02_WA_Consentimiento`
- `M01_03_WA_Perfil_Contexto`
- `M01_04_PWA_Instalacion_Guiada`

**Debe mostrar:** consentimiento, clasificación por Contexto, CTA de acceso a PWA.  
**Disparo:** primer contacto por WhatsApp.  
**Resultado esperado:** usuario entra a PWA con contexto asignado.  
**Variación A/B/C:** cambia recomendación de consumo y sincronización, no cambia objetivo.

### 4.2 Módulo 2 — Home / Dashboard principal
**Pantallas Figma:**
- `M02_01_Home_Resumen`
- `M02_02_Home_Acciones_Rapidas`

**Debe mostrar:** contexto activo, progreso, notificaciones y accesos a módulos.  
**Disparo:** apertura de PWA.  
**Resultado esperado:** navegación clara al siguiente paso formativo.  
**Variación A/B/C:** estados de conectividad y descarga visibles.

### 4.3 Módulo 3 — Catálogo y detalle de módulos
**Pantallas Figma:**
- `M03_01_Catalogo_Ramas`
- `M03_02_Detalle_Modulo`

**Debe mostrar:** ramas principales (administrativa, emprendimiento, formación para el trabajo), dificultad y formato.  
**Disparo:** clic en “Formación”.  
**Resultado esperado:** inicio de lección o descarga según contexto.  
**Variación A/B/C:** botón principal cambia entre consumo en línea, híbrido o paquete completo.

### 4.4 Módulo 4 — Lección teórica y recursos
**Pantallas Figma:**
- `M04_01_Leccion_Contenido`
- `M04_02_Recurso_Descargable`
- `M04_03_Actividad_Corta`

**Debe mostrar:** video/texto breve, material descargable y avance.  
**Disparo:** selección de lección.  
**Resultado esperado:** progreso persistido y habilitación de compuerta.  
**Variación A/B/C:** disponibilidad de contenido guardado localmente.

### 4.5 Módulo 5 — Compuerta teórica
**Pantallas Figma:**
- `M05_01_Compuerta_Inicio`
- `M05_02_Cuestionario`
- `M05_03_Resultado_Aprobado`
- `M05_04_Resultado_Refuerzo`

**Debe mostrar:** estado de evaluación, umbral de aprobación y ruta siguiente.  
**Disparo:** finalización de contenido teórico mínimo.  
**Resultado esperado:** paso a práctica o plan de refuerzo.  
**Variación A/B/C:** evidencia digital o evidencia equivalente capturada para conciliación.

### 4.6 Módulo 6 — Agendamiento práctica CAFES/SENA
**Pantallas Figma:**
- `M06_01_Agenda_Disponibilidad`
- `M06_02_Confirmacion_Cita`
- `M06_03_Recordatorio`

**Debe mostrar:** fecha, sede, requisitos y canal de recordatorio.  
**Disparo:** compuerta aprobada.  
**Resultado esperado:** cita confirmada y trazada.  
**Variación A/B/C:** opción de apoyo JAC para movilización en contextos con mayor fricción.

### 4.7 Módulo 7 — Progreso y notificaciones
**Pantallas Figma:**
- `M07_01_Progreso_Personal`
- `M07_02_Bandeja_Notificaciones`

**Debe mostrar:** avance individual, hitos completados, alertas accionables.  
**Disparo:** eventos del flujo (avance, retraso, cita, sincronización).  
**Resultado esperado:** continuidad y menor abandono.  
**Variación A/B/C:** misma lógica de progreso; cambia canal y momento de entrega.

### 4.8 Módulo 8 — Panel JAC (vigencia comunitaria)
**Pantallas Figma:**
- `M08_01_Panel_JAC_Resumen`
- `M08_02_Panel_JAC_Alertas`
- `M08_03_Panel_JAC_Casos`

**Debe mostrar:** estado de vigencia, inactividad y continuidad por participante/grupo.  
**Disparo:** acceso rol JAC.  
**Resultado esperado:** acciones de acompañamiento comunitario registradas.  
**Variación A/B/C:** prioridad de acciones cambia por disponibilidad de conexión.

### 4.9 Módulo 9 — Panel RAI (trazabilidad técnica)
**Pantallas Figma:**
- `M09_01_Panel_RAI_Emprendimientos`
- `M09_02_RAI_Validacion_Evidencias`
- `M09_03_RAI_Compuerta_y_Observaciones`
- `M09_04_RAI_Guia_Retos`

**Debe mostrar:** evidencias, estado técnico, observaciones y decisión de compuerta.  
**Disparo:** acceso rol RAI o evento pendiente de validación.  
**Resultado esperado:** trazabilidad técnica cerrada y acciones siguientes claras.  
**Variación A/B/C:** misma regla de decisión; cambia el tipo de evidencia de entrada.

### 4.10 Módulo 10 — Panel Alcaldía (analítica territorial)
**Pantallas Figma:**
- `M10_01_Panel_Alcaldia_KPIs`
- `M10_02_Panel_Alcaldia_Mapa_Comunas`
- `M10_03_Panel_Alcaldia_Exportacion`

**Debe mostrar:** indicadores agregados, filtros por comuna y exportables.  
**Disparo:** acceso rol institucional.  
**Resultado esperado:** lectura estratégica para decisiones de política pública.  
**Variación A/B/C:** agregación muestra cobertura por contexto sin sesgo de exclusión.

### 4.11 Módulo 11 — Estados offline/sync (cross-module)
**Pantallas Figma:**
- `M11_01_Estado_Sin_Conexion`
- `M11_02_Cola_Pendiente`
- `M11_03_Sincronizacion_En_Proceso`
- `M11_04_Sincronizacion_Exitosa`
- `M11_05_Conflicto_De_Datos`

**Debe mostrar:** estado local, cantidad de pendientes y resolución simple de conflictos.  
**Disparo:** pérdida/retorno de conectividad.  
**Resultado esperado:** continuidad operativa y cierre de datos sin fricción.  
**Variación A/B/C:** en A casi no aparece; en B es ocasional; en C es parte central del flujo.

---

## 5) Reglas transversales UX derivadas de arquitectura

1. La entrada al ecosistema siempre arranca en WhatsApp.
2. La plataforma es PWA instalable con continuidad operativa.
3. La compuerta teórica la decide el RAI; nunca se omite.
4. No hay comparación competitiva pública entre participantes.
5. El primer contacto no depende de formulario de credenciales tradicional.
6. Los Contextos A/B/C tienen igualdad funcional; cambia el medio, no el alcance.
7. Gobernanza dual visible en navegación: JAC (vigencia) y RAI (técnico).
8. Lenguaje simple, accesibilidad y acciones de un clic para población objetivo.

---

## 6) Contrato de pantallas por rol

| Rol | Debe tener en Figma | KPI operativo visible |
|---|---|---|
| Participante | Home, catálogo, lección, compuerta, agenda, progreso, notificaciones, estados offline | Avance por módulo y siguiente acción |
| Dignatario / Líder JAC | Panel de vigencia, alertas comunitarias, casos con inactividad, acciones de acompañamiento | Continuidad y permanencia |
| RAI | Emprendimientos asignados, validación de evidencias, compuerta, observaciones, guía de retos | Trazabilidad técnica y calidad de evidencia |
| Funcionario Alcaldía | Analítica territorial, filtros por comuna, exportación de reportes | Cobertura, avance y efectividad territorial |

**Regla de navegación:**
- Menú y títulos deben dejar explícito el rol activo para evitar confusión.

---

## 7) Modo offline y sincronización (Contexto C)

### Estados UI obligatorios
| Estado | Mensaje recomendado | Acción principal |
|---|---|---|
| Sin conexión | “Puedes continuar. Guardaremos tus avances.” | Seguir trabajando |
| Cola pendiente | “Tienes elementos por sincronizar.” | Ver pendientes |
| Sincronizando | “Estamos enviando tus datos.” | Esperar / continuar |
| Sincronización exitosa | “Tus datos quedaron actualizados.” | Volver al flujo |
| Conflicto de datos | “Revisemos esta evidencia antes de cerrar.” | Resolver conflicto |

### Reglas funcionales
- Nunca bloquear aprendizaje por falta de red.
- Siempre mostrar estado de datos locales vs datos enviados.
- Priorizar retroalimentación clara y corta.

---

## 8) Checklist de construcción en Figma

1. Crear páginas por módulo: `M01` a `M11`.
2. Usar convención de frames: `M##_NN_NombrePantalla`.
3. Definir componentes base: botones, chips de contexto, tarjetas de módulo, estados de conexión, banners de alerta.
4. Crear variantes para Contexto A/B/C cuando cambie interacción.
5. Prototipar flujos completos por rol (no solo pantallas sueltas).
6. Incluir estados vacíos, carga, error y éxito.
7. Marcar en cada frame el rol y contexto aplicable.
8. Añadir notas de interacción para handoff técnico.
9. Revisar contraste y tamaño de tipografía para baja alfabetización digital.
10. Validar que ninguna pantalla rompa reglas del glosario.

---

## 9) Checklist QA funcional previo a entrega

1. ¿Cada módulo del mapa maestro tiene al menos una pantalla funcional?
2. ¿Se ve claramente la secuencia WhatsApp -> PWA -> compuerta -> práctica?
3. ¿Contexto A/B/C existe en flujo y estados críticos?
4. ¿Se refleja la separación JAC vs RAI sin solapes?
5. ¿Hay feedback de sincronización para continuidad sin red?
6. ¿La compuerta muestra salida de aprobado y de refuerzo?
7. ¿Los paneles de JAC, RAI y Alcaldía tienen propósito distinto y medible?
8. ¿La terminología coincide con `docs/GLOSARIO.md`?
9. ¿Cada pantalla tiene acción siguiente explícita?
10. ¿El recorrido demo para jurado puede hacerse en menos de 5 minutos?

---

## 10) Errores prohibidos y criterio “Listo para jurado”

### Errores prohibidos
- Mezclar responsabilidades de JAC y RAI.
- Omitir compuerta teórica antes de práctica.
- Diseñar Contexto C como ruta reducida sin equivalencia funcional.
- Usar términos fuera del glosario oficial.
- Ocultar estados de sincronización y continuidad.

### Listo para jurado (GO)
- Cobertura total de módulos `M01` a `M11`.
- Flujos completos por rol (Participante, JAC, RAI, Alcaldía).
- Evidencia clara de continuidad A/B/C.
- Navegación entendible sin explicación externa.
- Coherencia explícita con O5 y glosario.

---

## Diagramas de apoyo (Mermaid)

### D1) Flujo extremo a extremo
```mermaid
flowchart LR
    A[WhatsApp: onboarding y consentimiento] --> B[Clasificación Contexto A/B/C]
    B --> C[PWA JOIN: Home y catálogo]
    C --> D[Lección teórica y recursos]
    D --> E[Compuerta teórica]
    E -->|Aprobado| F[Agendamiento práctica CAFES/SENA]
    E -->|Refuerzo| G[Plan de refuerzo]
    F --> H[Seguimiento y notificaciones]
    G --> D
    H --> I[Paneles JAC / RAI / Alcaldía]
```

### D2) Diagrama de estados del participante
```mermaid
stateDiagram-v2
    [*] --> Inicio
    Inicio --> Perfilado: Consentimiento + datos base
    Perfilado --> EnFormacion: Ruta asignada
    EnFormacion --> Refuerzo: Compuerta no aprobada
    Refuerzo --> EnFormacion: Reintento
    EnFormacion --> Aprobado: Compuerta aprobada
    Aprobado --> EnPractica: Cita confirmada
    EnPractica --> Seguimiento: Evidencia registrada
    Seguimiento --> [*]
```

### D3) Secuencia de compuerta teórica
```mermaid
sequenceDiagram
    participant P as Participante
    participant W as PWA JOIN
    participant R as RAI

    P->>W: Envía cuestionario/evidencia
    W->>R: Notifica caso pendiente de validación
    R->>W: Registra decisión (aprobado/refuerzo)
    W->>P: Muestra resultado y siguiente paso
    alt aprobado
        W->>P: Habilita agendamiento de práctica
    else refuerzo
        W->>P: Activa plan de refuerzo y reintento
    end
```

### D4) Flujo offline Contexto C
```mermaid
flowchart LR
    A[Descarga de módulo] --> B[Consumo sin conexión]
    B --> C[Captura de evidencia local]
    C --> D[Cola local pendiente]
    D --> E{¿Conectividad disponible?}
    E -- No --> B
    E -- Sí --> F[Sincronización]
    F --> G[Validación RAI/Plataforma]
    G --> H[Confirmación al usuario]
    G --> I[Conflicto detectado]
    I --> J[Resolución guiada]
    J --> F
```

---

## Control de cambios

- Documento creado para handoff operativo de Figma sin rediseñar arquitectura.
- Se formaliza contrato UI módulo a módulo para ejecución directa.
- Se incluyen 4 diagramas Mermaid para alinear diseño, flujo y validación.
- Se incorpora checklist de construcción y checklist QA para cierre previo a jurado.
