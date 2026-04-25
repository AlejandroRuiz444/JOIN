# Cuestionario físico — Escenario C (sin conectividad estable)

**Solución:** JOIN · Juntas Organizadas Integradas para Negocios
**Estado:** EN_REVISIÓN
**Propósito:** protocolo operativo cuando el participante no puede realizar el cuestionario virtual. Resuelve el Paso 9 del flujo.
**Responsable operativo:** líder / dignatario JAC.
**Validación pedagógica:** RAI (Rol de Acompañamiento Institucional).
**Ancla principal:** `docs/JOIN preliminar.md` v2.4 · §7.5 (Contexto C — cuestionario físico)

> **Disciplina TRL 3:** protocolo conceptual. El flujo OCR y el proceso de validación se implementan en TRL 4+.

---

## 1. Cuándo aplica

- Participante con `perfil.escenario_conectividad = C`.
- Módulo teórico ya descargado y estudiado offline.
- El líder JAC confirma que la persona alcanzó el porcentaje de avance requerido.
- El grupo de la JAC reunió la **masa mínima** necesaria (configurable por curso, típicamente 10).

---

## 2. Plantilla de la hoja (una página por participante)

```
┌──────────────────────────────────────────────────────────────┐
│   JOIN · CUESTIONARIO FÍSICO                                 │
│   Módulo: M-EM-03  "Propuesta de valor"                     │
│   Versión hoja: v1.0 · Folio: _________________             │
├──────────────────────────────────────────────────────────────┤
│   Participante: ________________________________________     │
│   Documento: ______________   Teléfono: ________________     │
│   JAC: ____________________   Comuna/Vereda: ____________     │
│   Fecha de aplicación: ____ / ____ / 2026                    │
├──────────────────────────────────────────────────────────────┤
│   P1. La propuesta de valor es:                              │
│       ( ) A. Lo que vendes                                   │
│       ( ) B. El precio al que vendes                         │
│       ( ) C. La razón por la que te prefieren                │
│       ( ) D. El lugar donde vendes                           │
│                                                              │
│   P2. Marca el ejemplo más claro de propuesta de valor:      │
│       ( ) A. "Vendo arepas."                                 │
│       ( ) B. "Vendo arepas calientes y frescas en el         │
│               barrio, entrega al instante."                  │
│       ( ) C. "Vendo el producto más barato."                 │
│                                                              │
│   P3. Escribe en 3 líneas la propuesta de valor de tu        │
│       propia iniciativa productiva:                          │
│       ________________________________________________       │
│       ________________________________________________       │
│       ________________________________________________       │
├──────────────────────────────────────────────────────────────┤
│   Firma del participante: ________________________________   │
│   Firma del líder JAC:    ________________________________   │
│                                                              │
│   Marca de validación del RAI (uso interno):                 │
│       ( ) Aprueba  ( ) Reprueba  ( ) Requiere ampliación     │
│   RAI: ______________________________ Fecha: ____________    │
└──────────────────────────────────────────────────────────────┘
```

---

## 3. Flujo operativo paso a paso

```mermaid
sequenceDiagram
    participant P as Participante
    participant L as Líder JAC
    participant R as RAI
    participant S as Sistema (bot + API)

    P->>L: Completa cuestionario en papel
    L->>L: Toma foto de la hoja (app WhatsApp)
    L->>S: Envía foto por WhatsApp al Tutor IA
    S->>S: OCR extrae respuestas y metadatos
    S->>S: Crea EvidenciaAprendizaje (estado=pendiente)
    S->>R: Notifica: "Hay cuestionarios para validar"
    R->>S: Valida cada hoja (aprueba/reprueba/amplía)
    S->>P: Notifica resultado por WhatsApp
    S->>L: Notifica grupo aprobado listo para movilización
    L->>L: Organiza logística a CAFES/SENA
```

---

## 4. Procesamiento OCR + IA

Al recibir la foto, el sistema:

1. **Detecta folio y versión** (esquina superior) para asociar plantilla.
2. **OCR de campos de identidad** (nombre, documento, JAC).
3. **OCR de marcas** (radio buttons llenos).
4. **OCR de respuesta abierta** (P3) con validación semántica (IA-3 Caracterizador adapta esto).
5. **Detección de firma** presente/ausente.
6. **Score de confianza** del OCR; si < 0.85, se marca para revisión manual.

```json
{
  "folio": "F-2026-0451",
  "modulo_id": "M-EM-03",
  "participante_documento": "1088123456",
  "respuestas": {
    "P1": "C",
    "P2": "B",
    "P3_texto": "Yo vendo arepas calientes frescas en el barrio..."
  },
  "firma_participante": true,
  "firma_lider": true,
  "score_ocr": 0.92,
  "validacion_rai": "pendiente",
  "uri_blob_original": "s3://join-evidencia/2026/04/F-2026-0451.jpg"
}
```

---

## 5. Reglas de integridad del cuestionario físico

1. **Folio único** por hoja. Si el OCR detecta folios repetidos, se bloquea y se alerta al RAI.
2. **Firma del líder JAC obligatoria.** Sin firma, la hoja no se procesa (acta de responsabilidad comunal).
3. **Ventana de validez** de 15 días desde la fecha impresa hasta la subida de la foto.
4. **Confidencialidad** — el documento del participante aparece cifrado en la base; en pantalla del RAI solo los 4 últimos dígitos.
5. **Trazabilidad** — si el RAI reprueba, el sistema envía al participante un mensaje empático con el tema a reforzar y la fecha de reintento.

---

## 6. Métricas de adopción del escenario C

| Métrica | Meta piloto |
|---|---|
| % de cuestionarios físicos con score OCR ≥ 0.85 | ≥ 80% |
| Tiempo medio entre envío de foto y validación | ≤ 48 h hábiles |
| Tasa de reprobación por errores formales (folio, firma) | ≤ 5% |
| Participantes en Escenario C que llegan a certificación | ≥ 60% |

---

## Control de cambios

- **Ancla actualizada:** referencia a `docs/JOIN preliminar.md` v2.4 §7.5.
- **Terminología unificada:** "orientador/educador" → "RAI" en encabezado y §5.
- **Plantilla actualizada:** "PEREIRA COMUNAL 360°" → "JOIN"; "Marca de validación del orientador" → "Marca de validación del RAI"; "Orientador:" → "RAI:".
- **§3 diagrama actualizado:** participante `O as Orientador` → `R as RAI`; mensajes actualizados.
- **JSON campo actualizado:** `"validacion_orientador"` → `"validacion_rai"`; URI blob path `pc360-evidencia` → `join-evidencia`.
- **§5 reglas actualizadas:** "orientador" → "RAI" en reglas 1, 4 y 5.
- **Estado y ancla añadidos** en encabezado.
