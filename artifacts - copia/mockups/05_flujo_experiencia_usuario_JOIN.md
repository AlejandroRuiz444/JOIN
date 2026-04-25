# Flujo y Experiencia de Usuario — JOIN (PWA)

**Solución:** JOIN · Juntas Organizadas Integradas para Negocios  
**Estado:** REVISADO — alineado con O5 (arquitectura_funcional_v1.md), ADR-01 PWA y nomenclatura RAI.  
**Ancla principal:** `proyecto_final_trl3/03_arquitectura_funcional/arquitectura_funcional_v1.md` · §D–§L y `docs/JOIN preliminar.md` v2.4 · §5–§9.

> **Disciplina TRL 3:** los flujos y pantallas describen el diseño de interacción conceptual. La implementación técnica se concreta en TRL 4+.

---

## 1. Naturaleza del producto y tipología de usuarios

### 1.1 JOIN es una PWA (Progressive Web App)

JOIN no es una app nativa descargada desde tienda ni un sitio web estático. Es una **Progressive Web App** instalable desde el navegador del smartphone, que opera offline para los Contextos B y C, y sincroniza cuando vuelve la conexión. Esta decisión está formalizada en ADR-01 (`arquitectura_funcional_v1.md §L`).

La **entrada principal al ecosistema siempre es WhatsApp**: el perfilamiento inicial, el onboarding y la alfabetización digital ocurren por WhatsApp + IA-1 Tutor JAC antes de que el participante llegue a la PWA. La PWA es el destino de las tres ramas formativas principales (administrativa, emprendimiento, formación para el trabajo) y de todos los dashboards de seguimiento.

Principio fundamental de interfaz: **visual antes que textual**, accesible para alfabetización digital media-baja, funcional en smartphone básico de 360 px.

---

### 1.2 Actores y sus canales

| Actor | Canal principal | Canal complementario |
|---|---|---|
| **Dignatario / Líder JAC** | WhatsApp (onboarding, alfabetización, envío de fotos Contexto C) | PWA JOIN (dashboard vigencia comunitaria, agendamiento) |
| **Participante comunal** | WhatsApp (entrada inicial, notificaciones) | PWA JOIN (formación, cuestionarios, descarga offline) |
| **RAI (Rol de Acompañamiento Institucional)** | PWA JOIN — Panel RAI (validación de evidencias, guía de retos, trazabilidad) | WhatsApp (recepción de evidencias Contexto C) |
| **Funcionario Alcaldía** | PWA JOIN — Panel Alcaldía (analítica territorial, exportación de reportes) | — |

> **Nota sobre roles:** el actor RAI consolida el acompañamiento técnico a emprendimientos y la definición/validación de indicadores de formación teórica, según `docs/JOIN preliminar.md §4.3` y `artifacts/diagramas/04_gobernanza_dual.md §3`.

---

## 2. Flujo principal — Dignatario / Líder JAC y Participante comunal

El flujo está estructurado en dos etapas: **WhatsApp-first** (previo a la PWA) y **PWA JOIN** (plataforma enriquecida). Corresponde al flujo de 15 pasos documentado en `artifacts/diagramas/03_flujo_15_pasos.md`.

### 2.1 Etapa 1 — Entrada por WhatsApp (Pasos 1–3)

**Canal:** WhatsApp + IA-1 Tutor JAC.  
**Ocurre antes de abrir la PWA.**

El participante envía "Hola" al número JOIN y IA-1 conduce:
1. Bienvenida y política de datos (Ley 1581/2012) — consentimiento explícito.
2. Diagnóstico conversacional de 8 preguntas: conectividad disponible, dispositivo, horarios, intereses, experiencia previa, sector de interés.
3. Clasificación en **Contexto A, B o C** y asignación de ruta formativa personalizada.
4. Si el participante tiene conectividad: IA-1 envía por WhatsApp el enlace de instalación de la PWA JOIN con instrucciones paso a paso ("Toca el enlace → toca los tres puntos → Añadir a pantalla de inicio").

> No se usa formulario de registro con correo/contraseña como primer contacto. La identidad se acredita por número WhatsApp + OTP; el correo es opcional y secundario.

---

### 2.2 Pantalla 1 — Instalación de la PWA (guiada por IA-1)

**Propósito:** reducir fricción de primer acceso para usuario con alfabetización digital media-baja.

**Componentes:**
- Pantalla de bienvenida PWA con logo JOIN y tagline corto.
- Indicador visual de pasos: "1 · Instala → 2 · Abre → 3 · Aprende".
- Botón grande: "Añadir JOIN a mi pantalla de inicio".
- Texto de instrucción contextual según navegador (Chrome Android / Safari iOS / Samsung Internet).
- Opción: "Continuar en navegador sin instalar" (acceso completo online).
- Indicador visual del estado de sincronización (ícono de nube).

**Principios UX:**
- Máximo 2 acciones visibles sin scroll.
- Instrucciones ilustradas, no solo texto.
- Compatible con lectores de pantalla (etiquetas alt; WCAG AA).

---

### 2.3 Pantalla 2 — Dashboard Principal (Centro de control JAC / Participante)

**Propósito:** vista personalizada según el contexto asignado (A, B o C) y el rol del usuario.

**Componentes para Participante:**
- Saludo dinámico: nombre del participante + nombre de la JAC.
- Tarjeta de contexto activo: insignia visual "Contexto A / B / C" con explicación en lenguaje cotidiano.
- Sección "Mis módulos en progreso": tarjetas con imagen, título, porcentaje de avance y botón "Continuar".
- Sección "Próxima práctica agendada" (solo Contextos B y C): fecha, horario, nombre del CAFES, botón "Ver indicaciones".
- Indicador circular de progreso general (porcentaje completado de la ruta actual).
- Alerta de sincronización pendiente (solo visible si hay datos offline sin subir).
- Barra de navegación inferior fija.

**Componentes adicionales para Líder JAC:**
- Tarjeta "Mi comunidad": número de participantes activos en mi JAC, alertas de inactividad abiertas.
- Acceso rápido al Dashboard de Vigencia Comunitaria (ver Pantalla 7).

**Principios UX:**
- Información crítica en el primer tercio de pantalla (no requiere scroll).
- Tarjetas modulares con scroll vertical.
- El indicador de contexto A/B/C es visible siempre para que el participante entienda su ruta.

---

### 2.4 Pantalla 3 — Navegación principal (barra inferior fija)

**Propósito:** acceso rápido a las cuatro secciones principales.

| Ícono | Sección | Descripción |
|---|---|---|
| 🏠 Inicio | Dashboard principal | Retorna al panel personalizado |
| 📚 Formación | Catálogo de módulos | Módulos de las 3 ramas formativas |
| 📊 Progreso | Vista de avances | Estado individual y de la JAC |
| 👤 Perfil | Ajustes y contexto | Información personal, contexto A/B/C, ayuda |

**Criterio de diseño:**
- Iconografía reconocible sin necesidad de lectura.
- Indicador visual (highlight) en sección activa.
- Retroalimentación táctil en cada selección.
- Tamaño mínimo de elemento tocable: 44 × 44 px.

---

### 2.5 Pantalla 4 — Catálogo de módulos (3 ramas formativas)

**Propósito:** acceder a los módulos de las ramas disponibles según la ruta del participante.

**Ramas visibles:**
- **Administrativa** — fortalecimiento organizativo y gestión comunal.
- **Emprendimiento** — formulación, asociatividad, comercialización, escalamiento.
- **Formación para el trabajo** — oficios vinculados a la demanda productiva local.

> La rama Alfabetización Digital se conduce en WhatsApp por IA-1; no aparece como módulo separado en el catálogo de la PWA.

**Componentes por módulo:**
- Imagen representativa del tema.
- Título y rama.
- Duración estimada (15–30 min — microlearning según MPC P3).
- Barra de progreso (si fue iniciado).
- Ícono de estado de descarga (disponible offline / solo online / descargado).
- Ícono de candado si requiere aprobar compuerta teórica de módulo previo.

**Principios UX:**
- Estado de descarga visible en cada tarjeta (crítico para Contexto C).
- Filtro rápido por rama.
- Búsqueda por palabra clave.

---

### 2.6 Pantalla 5 — Detalle del módulo

**Propósito:** presentar estructura del módulo y rutas de consumo según contexto A/B/C.

**Componentes:**
- Nombre del módulo y rama.
- Duración total y número de unidades.
- Indicador de Contexto activo del participante.
- Opciones de consumo diferenciadas por contexto:
  - **Contexto A:** "Ver en plataforma" (stream online).
  - **Contexto B:** "Descargar para práctica" (teoría offline + práctica en CAFES).
  - **Contexto C:** "Descargar completo" (módulo zip offline + cuestionario físico imprimible).
- Sección "Componente práctico en CAFES" (para módulos con práctica presencial):
  - Descripción de qué se aprende en la práctica.
  - Requisito previo: "Debes aprobar el indicador teórico antes de agendar".
  - Botón destacado: "Agendar práctica" (habilitado solo si compuerta aprobada).
- Indicador del umbral del indicador de formación teórica definido por el RAI.

**Principios UX:**
- La jerarquía visual diferencia el componente práctico del teórico con mayor énfasis.
- El botón "Agendar práctica" está deshabilitado visualmente hasta que el indicador teórico esté aprobado (reduce confusión sobre el flujo).

---

### 2.7 Pantalla 6 — Lección teórica (consumo adaptativo)

**Propósito:** consumo de contenido formativo adaptado al ancho de banda disponible.

**Opciones de consumo (se muestran las disponibles según contexto detectado):**
- Reproducir video (requiere más datos — Contexto A).
- Escuchar audio únicamente (menor consumo — Contextos A y B).
- Leer resumen de texto (mínimo consumo — todos los contextos).
- Descargar módulo completo para uso offline (Contextos B y C).

**Componentes adicionales:**
- Reproductor con play prominente + indicador de duración.
- Botón "Descargar transcripción".
- Botón "Siguiente lección".
- Indicador de progreso de la lección dentro del módulo.
- Botón "Ir a cuestionario del indicador teórico" (al finalizar el contenido).

**Principios UX:**
- El modo de reproducción se sugiere automáticamente según la velocidad de conexión detectada.
- La descarga local habilita continuidad sin conectividad (Contexto C).
- Compatible con lectores de pantalla.

---

### 2.8 Pantalla 7 — Compuerta teórica (indicador de formación)

**Propósito:** evaluar la apropiación teórica mínima antes de habilitar la práctica. Corresponde al Paso 6 del flujo de 15 pasos.

**Componentes:**
- Explicación breve del propósito del indicador en lenguaje cotidiano: "Antes de ir al CAFES, tu tutor quiere asegurarse de que estás listo/a."
- Formulario de cuestionario virtual (Contextos A y B) o instrucciones para cuestionario físico (Contexto C).
- Para Contexto C: botón "Enviar foto del cuestionario completado" — dirige a captura de cámara y envío a JAC/RAI.
- Resultado inmediato:
  - **Aprueba:** mensaje de felicitación + botón "Agendar práctica" habilitado.
  - **No aprueba:** mensaje motivacional ("Puedes reintentarlo cuando estés listo/a") + acceso al material de refuerzo sugerido. Sin penalización, sin bloqueo de contenido.
- Ícono del RAI responsable del indicador (nombre + entidad).

**Principios UX:**
- El resultado no usa lenguaje de "nota" ni "puntaje"; usa estados: "Listo para práctica" / "Continúa reforzando".
- No hay ranking ni comparativa con otros participantes (alineado con principio ético IA-5: `docs/JOIN preliminar.md §5.3`).

---

### 2.9 Pantalla 8 — Agendar práctica en CAFES

**Propósito:** nexo entre aprendizaje digital y experiencia presencial. Solo disponible después de aprobar la compuerta teórica.

**Componentes:**
- Confirmación visual: "Indicador teórico aprobado ✓ — puedes agendar tu práctica."
- Selección de CAFES cercano: lista ordenada por distancia + mapa interactivo opcional.
- Por CAFES: nombre, dirección, distancia estimada, horario de funcionamiento, estado (Disponible / Próximamente / Lleno).
- Calendario simple: fechas disponibles en las próximas 4 semanas.
- Horarios disponibles como tarjetas visuales (bloques de tiempo seleccionables).
- Confirmación de selección: tarjeta resumen con fecha + horario + CAFES + opción de cancelar.
- Botón de acción primaria: "Confirmar práctica".
- Opción: "Recibir recordatorio vía WhatsApp" (activado por defecto, desactivable).
- Para Contexto C: si el participante no puede desplazarse, botón "Pedir apoyo a mi JAC" — notifica al Líder JAC para gestionar la movilización grupal.

**Principios UX:**
- Este es el punto de mayor importancia del flujo (integración digital-presencial).
- La confirmación es explícita y sin ambigüedad.
- El flujo de soporte al Contexto C es accesible desde esta misma pantalla.

---

### 2.10 Pantalla 9 — Progreso individual

**Propósito:** visualizar el avance propio en la ruta formativa asignada.

**Componentes:**
- Indicador circular de progreso general (porcentaje de la ruta completada).
- Desglose por rama:
  - Nombre de la rama.
  - Barra de progreso lineal.
  - Número de módulos completados vs. totales.
  - Módulos prácticos realizados en CAFES.
- Sección de logros:
  - Certificados descargables (por módulo completado + práctica validada por RAI).
  - Insignias de hito (ej. "Completó primer módulo", "Aprobó compuerta teórica").
- Indicador de contexto actual: A, B o C (y posibilidad de solicitar reclasificación si cambió la situación de conectividad).

**Lo que NO aparece aquí:**
- Ranking comparativo con otros participantes o con otras JAC (principio ético de no discriminación: `docs/JOIN preliminar.md §5.3`, IA-5 Analítica Territorial).
- Puntajes numéricos que califiquen o penalicen.

**Principios UX:**
- Motivación visual mediante insignias.
- Claridad sobre qué falta por completar.
- Certificados descargables tienen valor práctico (respaldo ante fondos y empleadores).

---

### 2.11 Pantalla 10 — Notificaciones y recordatorios

**Propósito:** mantener al participante informado y reducir abandonos.

**Tipos de notificaciones:**
- Recordatorio de práctica agendada (24 horas antes, con opción de cancelación).
- Alerta de módulo disponible para descarga offline (Contexto C: "Descarga mientras tienes señal").
- Confirmación de práctica completada y certificado disponible.
- Mensaje del RAI: nuevo reto de emprendimiento asignado.
- Alerta de sincronización completada (datos offline subidos correctamente).
- Recordatorio de continuidad (si lleva más de 7 días sin actividad — generado por IA-5).

**Canales de entrega:**
- Push notification web (Android — cuando la PWA está instalada).
- WhatsApp como canal paralelo obligatorio para iOS y como redundancia en Android.
- Historial de notificaciones accesible dentro de la PWA.

**Principios UX:**
- Mensajes concisos y accionables (máximo 2 líneas).
- Opción para desactivar tipos específicos.
- Jerarquización según urgencia (alerta de práctica > recordatorio de módulo > logro).

---

## 3. Flujo secundario — Dashboard del Líder JAC (Vigencia comunitaria)

Corresponde al dominio del Líder / Dignatario en la Gobernanza Dual descrita en `artifacts/diagramas/04_gobernanza_dual.md §1`.

**Pregunta que responde este panel:** _"¿Los emprendimientos de mi JAC siguen activos en el territorio?"_

### 3.1 Panel de Vigencia Comunitaria

**Componentes:**
- Lista de emprendimientos activos en la JAC: nombre, sector, estado operativo (activo / pausado / en riesgo).
- Tarjetas de alerta de inactividad: emprendimientos sin actividad reportada en los últimos N días (umbral calibrado por RAI).
- Botón por emprendimiento: "Reportar novedad" — registra señal de vigencia (texto corto o foto).
- Mapa territorial (opcional): geolocalización de los emprendimientos activos.
- Acceso rápido a "Solicitar apoyo del RAI" para casos de riesgo alto.

**Componentes de gestión de participantes:**
- Lista de participantes de la JAC con estado formativo (en formación / aprobó teoría / en práctica / certificado).
- Filtro por contexto A/B/C para gestionar la movilización a CAFES (Contextos B y C).
- Botón "Organizar movilización" — agrupa a los participantes con compuerta teórica aprobada que aún no han agendado práctica.

---

## 4. Flujo terciario — Panel del RAI (Trazabilidad técnica)

Corresponde al dominio del RAI en la Gobernanza Dual descrita en `artifacts/diagramas/04_gobernanza_dual.md §1`.

**Pregunta que responde este panel:** _"¿Las evidencias, retos y documentos del emprendimiento están completos y válidos?"_

### 4.1 Vista de emprendimientos asignados

**Componentes:**
- Lista de emprendimientos con RAI asignado: nombre, JAC, fase de caracterización (idea / prototipo / en marcha / con clientes), estado de la guía de retos.
- Indicador de semáforo: verde (al día), amarillo (próximo a vencer), rojo (evidencia vencida o reto rezagado).
- Acceso a la ficha de recaracterización (IA-3 genera borrador; el RAI revisa y aprueba).

### 4.2 Validación de evidencias

**Componentes:**
- Cola de evidencias pendientes de validación: foto, PDF, audio o texto libre enviado por el participante.
- Visualizador de evidencia (imagen / documento / audio).
- Botones de acción: "Aprobar evidencia" / "Solicitar corrección" (con campo de comentario).
- Para Contexto C: visualizador de foto del cuestionario físico con resultado OCR sugerido y campo de corrección manual.

### 4.3 Indicadores de formación teórica

**Componentes:**
- Lista de módulos con umbral activo: nombre del módulo, porcentaje de aprobación actual del grupo, número de participantes en refuerzo.
- Botón "Ajustar umbral" (calibración del indicador teórico, operativa solo en Fase 0).

### 4.4 Guía de retos

**Componentes:**
- Cronograma de retos del emprendimiento activo: reto, etapa, criterio de aprobación, fecha límite, estado.
- Botón "Enviar nuevo reto" — prepopulado por IA-4 Asistente de Postulación; el RAI revisa y despacha.
- Historial de retos completados con firma digital y fecha.

---

## 5. Flujo cuaternario — Panel del Funcionario Alcaldía (Analítica territorial)

### 5.1 Dashboard de analítica territorial

**Métricas presentadas (impulsadas por IA-5):**
- Total de participantes activos por JAC y por comuna.
- Tasa de aprobación del indicador teórico (global y por contexto A/B/C).
- Iniciativas productivas identificadas y en seguimiento.
- Emprendimientos en fase de escalamiento (listos para fondos).
- Alertas de continuidad abiertas por severidad.

**Componentes visuales:**
- Tarjetas de KPI con cambio porcentual (mes a mes).
- Gráficos de tendencia temporal.
- Tabla comparativa entre JAC y entre comunas.
- Mapa territorial con capas de análisis (densidad de iniciativas, estado por contexto).
- Filtros por período, localidad, rama formativa y estado.

**Exportación:**
- Botón "Exportar reporte al Concejo" — genera PDF con las 3 metas públicas del reto (impulsado por `GET /ia5/reportes/concejo/:periodo`).
- Export CSV de datos tabulares para análisis propio.

**Principio:** el panel es de solo lectura en TRL 3; integración profunda con sistemas de la Alcaldía queda para TRL 4+ según `artifacts/diagramas/02_contenedores_C4_L2.md §4`.

---

## 6. Funcionalidades de adaptabilidad (PWA offline)

Estas capacidades son consecuencia directa de la decisión ADR-01 (`arquitectura_funcional_v1.md §L`) y corresponden al Contexto C del modelo.

### 6.1 Modo Offline

| Capacidad | Descripción | Estrategia de cache |
|---|---|---|
| Módulos teóricos | Descarga automática del módulo en progreso; descarga manual de módulos completos | Cache-first (stale-while-revalidate) |
| Cuestionarios e indicadores teóricos | Formularios guardados localmente; respuestas en cola hasta sincronizar | IndexedDB + Background Sync |
| Evidencia fotográfica | Captura de cámara y almacenamiento local hasta subida | IndexedDB + cola de sync |
| Dashboard básico | Última versión sincronizada visible sin conexión | Cache-first |
| Dashboards con datos en tiempo real (analítica, alertas) | No disponibles offline — requieren red | Network-first |

### 6.2 Sincronización diferida

- Indicador visual permanente del estado de sincronización: "Sincronizado ✓", "Pendiente de subir (3 elementos)", "Sin conexión".
- Background Sync automático cuando se detecta conexión (Android Chrome + navegadores modernos).
- Cola manual de sync para iOS: botón visible "Subir datos pendientes" cuando hay conexión.
- El ETL offline de la arquitectura procesa la cola en batches diarios y notifica por WhatsApp si hay error de validación.

### 6.3 Optimización de datos móviles

- Imágenes y videos con compresión adaptativa según ancho de banda.
- Alternativa de audio para cada video (menor consumo).
- Resúmenes de texto como opción de mínimo consumo.
- Descarga selectiva: el participante elige qué módulos descargar.

---

## 7. Principios de diseño transversales

### 7.1 Visual antes que textual
- Iconografía consistente reemplaza instrucciones escritas largas.
- Colores diferenciados por tipo de contenido y estado (aprobado, en curso, pendiente).
- Evitar párrafos; usar etiquetas cortas y gráficos.

### 7.2 Jerarquía clara de acciones
- Botón de acción primaria diferenciado por color, tamaño y posición.
- Máximo 3 acciones principales por pantalla.
- Espaciado generoso entre elementos táctiles (mínimo 44 × 44 px).

### 7.3 Flujo predecible
- El participante siempre sabe qué viene a continuación (indicador de pasos visible).
- Consistencia de navegación entre pantallas.
- Retorno intuitivo a pantalla anterior sin pérdida de datos.

### 7.4 Diseño inclusivo para baja alfabetización digital
- Lenguaje simple, sin tecnicismos.
- Compatible con lectores de pantalla (etiquetas alt, WCAG AA).
- Tamaño de fuente mínimo 14 px en elementos informativos.
- Contraste de color accesible (WCAG AA).
- La complejidad técnica (PWA, Service Worker, sync) es invisible para el usuario.

### 7.5 Integración digital-territorial
- La PWA es el medio; la práctica presencial en CAFES y la iniciativa comunal son el fin.
- "Agendar práctica" es elemento prominente en el flujo, no opción secundaria.
- El Líder JAC tiene rol operativo activo (no solo lector): gestiona movilización y vigencia.

---

## 8. Arquitectura de información

```
WHATSAPP (entrada)
    │
    ├── Onboarding + consentimiento (IA-1)
    ├── Diagnóstico y perfilamiento A/B/C (IA-1)
    ├── Alfabetización digital (IA-1 continuo)
    └── Enlace de instalación PWA JOIN
            │
PWA JOIN (plataforma enriquecida)
    │
    ├── DASHBOARD PRINCIPAL (personalizado por contexto A/B/C y rol)
    │       │
    │       ├── FORMACIÓN
    │       │       ├── Catálogo de módulos (3 ramas)
    │       │       ├── Lección teórica (adaptativa)
    │       │       ├── Compuerta teórica (indicador RAI)
    │       │       └── Agendamiento práctica CAFES
    │       │               └── Mapa/lista CAFES cercanos
    │       │
    │       ├── PROGRESO (avance individual)
    │       │       ├── Desglose por rama
    │       │       └── Certificados y logros (sin ranking)
    │       │
    │       └── PERFIL (ajustes, contexto A/B/C, ayuda)
    │
    ├── PANEL LÍDER JAC (vigencia comunitaria — Gobernanza Dual)
    │       ├── Estado de emprendimientos del territorio
    │       └── Gestión de movilización B/C
    │
    ├── PANEL RAI (trazabilidad técnica — Gobernanza Dual)
    │       ├── Validación de evidencias
    │       ├── Indicadores teóricos
    │       └── Guía de retos
    │
    └── PANEL ALCALDÍA (analítica territorial — solo lectura)
            ├── Dashboard IA-5
            └── Exportación de reportes

NOTIFICACIONES (push web + WhatsApp paralelo — accesibles desde cualquier pantalla)
```

---

## 9. Coherencia con O5 (arquitectura funcional)

| Elemento O5 | Cobertura en este documento |
|---|---|
| Contextos A, B y C con equivalencia funcional | §2 (flujo etapas), §2.5 (detalle módulo), §2.8 (agendamiento), §6 (offline) |
| Compuerta teórica definida por RAI | §2.7 pantalla 7 |
| Gobernanza dual JAC vigencia / RAI trazabilidad | §3 y §4 |
| IA-1 a IA-5 con supervisión humana | Referencias a IA-1 (§2.1), IA-3/IA-4 (§4.4), IA-5 (§5.1) |
| PWA como decisión arquitectónica | §1.1 (declaración), §6 (capacidades offline), referencia explícita a ADR-01 |
| Actores: Dignatario JAC, Participante, RAI, Funcionario Alcaldía | §1.2, §2, §3, §4, §5 |
| Sin rankings penalizadores (ética IA-5) | §2.10 (explícito "Lo que NO aparece") |
| WhatsApp como canal primario de entrada | §2.1 (explícito, antes de la PWA) |

---

## Control de cambios

- **Versión reescrita completamente** para alinear con `arquitectura_funcional_v1.md` (O5) y `docs/JOIN preliminar.md` v2.4.
- **Eliminado:** login con correo/contraseña como primera pantalla; ranking comunitario comparativo; tipología P1/P2/P3/S1/O1; referencia a "aplicación móvil nativa"; referencia genérica a "administrador/gestor institucional".
- **Añadido:** PWA explícita como naturaleza del producto (ADR-01); flujo WhatsApp-first antes de la PWA; contextos A/B/C en cada pantalla relevante; actores alineados con nomenclatura O5 (RAI, Dignatario JAC, Participante, Funcionario Alcaldía); panel RAI con validación de evidencias, indicadores teóricos y guía de retos; panel de vigencia comunitaria para Líder JAC; declaración explícita de "sin ranking" en §2.10; tabla de coherencia §9.
- **Ancla principal:** `proyecto_final_trl3/03_arquitectura_funcional/arquitectura_funcional_v1.md` y `docs/JOIN preliminar.md` v2.4.
