# Flujo Funcional — Rama Emprendimiento (Contextos A / B / C)

**Solución:** JOIN · Juntas Organizadas Integradas para Negocios
**Estado:** EN_REVISIÓN
**Ancla:** `docs/JOIN preliminar.md` v2.4 · §5.1, §8; `JOIN_MPC_estrategia_formativa.md` §5.3
**Escenarios:** S07 (A) · S08 (B) · S09 (C) — ver `06_matriz_12_escenarios.md`

> **Disciplina TRL 3:** flujo conceptual verificable. RAI y Nodo confirman parámetros en Fase 0.

---

```mermaid
flowchart TD
    INI([Participante habilitado\npor Alfa Digital]) --> CTX{Contexto}

    CTX -->|A - Virtual| A1[Módulos en PWA\nPropuesta valor · Costeo\nModelo negocio · Asociatividad\nS07]
    CTX -->|B - Híbrido| B1[Módulos en PWA\n+ preparación\ntaller grupal\nS08]
    CTX -->|C - Offline| C1[Descarga offline\nen ventana de señal\nS09]

    A1 --> A2[Cuestionario digital\n+ entregable de iniciativa\nej. propuesta de valor real]
    B1 --> B2[Cuestionario digital\n+ entregable de iniciativa]
    C1 --> C2[Cuestionario físico\npapel]
    C2 --> C3[JAC escanea y envía\na plataforma - OCR]
    C3 --> C4{Score OCR}
    C4 -->|>= 0.85| C5[Procesado]
    C4 -->|< 0.85| C6[Validación manual RAI]
    C6 --> C5

    A2 --> COMP{Compuerta teórica\nUmbral RAI}
    B2 --> COMP
    C5 --> COMP

    COMP -->|No cumple| REF[Refuerzo + reintento\nhasta 3 veces]
    REF --> A2

    COMP -->|Cumple - Ctx A| AINIT[Conformación\nde iniciativa comunal]
    AINIT --> AIA3[IA-3 estructura\nperfil iniciativa]
    AIA3 --> ARAI[RAI revisa y aprueba\nficha iniciativa]
    ARAI --> ARETO[Ruta de retos asignada\npor RAI]
    ARETO --> ACERT([Iniciativa caracterizada\nRama Emprendimiento\nContexto A])

    COMP -->|Cumple - Ctx B| BGRP{Grupo mínimo\nviable?}
    BGRP -->|No| BWAIT[JAC agrupa participantes]
    BWAIT --> BGRP
    BGRP -->|Sí| BTAL[Taller presencial\nde formulación de iniciativa\nEn sede aliada]
    BTAL --> BIA3[IA-3 estructura\nperfil iniciativa]
    BIA3 --> BRAI[RAI revisa y aprueba\nficha + acta taller]
    BRAI --> BRETO[Ruta de retos asignada]
    BRETO --> BCERT([Iniciativa caracterizada\nRama Emprendimiento\nContexto B])

    COMP -->|Cumple - Ctx C| CGRP{Grupo mínimo\nviable?}
    CGRP -->|No| CWAIT[JAC agrupa participantes]
    CWAIT --> CGRP
    CGRP -->|Sí| CMOB[Alerta AL-mob-01\nJAC gestiona movilización]
    CMOB --> CTAL[Taller presencial\nde formulación de iniciativa]
    CTAL --> CIA3[IA-3 estructura iniciativa\nen ventana de conectividad]
    CIA3 --> CRAI[RAI revisa y aprueba\nficha + acta taller]
    CRAI --> CRETO[Ruta de retos asignada]
    CRETO --> CCERT([Iniciativa caracterizada\nRama Emprendimiento\nContexto C])
```

---

## Notas operativas

| Elemento | Detalle |
|---|---|
| Módulos | Propuesta de valor, costeo unitario, modelo de negocio, formalización, comercialización, asociatividad |
| Entregable obligatorio | Producto real de la iniciativa (propuesta de valor, costeo real del producto) — MPC P7 |
| IA-3 Caracterizador | Estructura y propone ficha; RAI aprueba y firma — nunca decisión automatizada |
| Taller B y C | Formulación grupal de iniciativa; produce acta validada por RAI |
| Alerta AL-mob-01 | Activa gestión de movilización en B y C |
| Salida | Iniciativa con ficha activa en plataforma + RAI asignado + ruta de retos lista |
| Continuación | Flujo sigue en `11_lifecycle_emprendimiento.md` (estados: en_retos → listo_para_fondo → escalado) |

## Control de cambios

- **Archivo creado** como diagrama funcional de la rama de emprendimiento (S07, S08, S09).
- IA-3 como asistente con aprobación RAI obligatoria — coherente con regla transversal de O5 §F.
- Entregable de iniciativa como evidencia pedagógica y productiva simultánea (MPC P7).
