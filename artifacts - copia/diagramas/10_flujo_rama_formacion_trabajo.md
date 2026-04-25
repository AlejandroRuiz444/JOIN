# Flujo Funcional — Rama Formación para el Trabajo (Contextos A / B / C)

**Solución:** JOIN · Juntas Organizadas Integradas para Negocios
**Estado:** EN_REVISIÓN
**Ancla:** `docs/JOIN preliminar.md` v2.4 · §5.1; `JOIN_MPC_estrategia_formativa.md` §5.4 y §10.2
**Escenarios:** S10 (A) · S11 (B) · S12 (C) — ver `06_matriz_12_escenarios.md`

> **Disciplina TRL 3:** flujo conceptual verificable. El componente práctico presencial es **OBLIGATORIO en los 3 contextos** (MPC §5.4). La regla de diferimiento de S12 aplica solo para Contexto C cuando la movilización no sea factible en el ciclo actual.

---

```mermaid
flowchart TD
    INI([Participante habilitado\npor Alfa Digital]) --> CTX{Contexto}

    CTX -->|A - Virtual| A1[Módulos teóricos en PWA\nOficio seleccionado\nej. confección - alimentos - servicios\nS10]
    CTX -->|B - Híbrido| B1[Módulos teóricos en PWA\n+ plan de práctica grupal\nS11]
    CTX -->|C - Offline| C1[Descarga offline del módulo\nen ventana de señal\nS12]

    A1 --> A2[Cuestionario digital de teoría]
    B1 --> B2[Cuestionario digital de teoría]
    C1 --> C2[Cuestionario físico papel]
    C2 --> C3[JAC escanea y envía\nOCR plataforma]
    C3 --> C4{Score OCR}
    C4 -->|>= 0.85| C5[Procesado]
    C4 -->|< 0.85| C6[Validación manual RAI\nobligatoria]
    C6 --> C5

    A2 --> COMP{Compuerta teórica\nUmbral RAI}
    B2 --> COMP
    C5 --> COMP

    COMP -->|No cumple| REF[Refuerzo + reintento\nhasta 3 veces]
    REF --> A2

    COMP -->|Cumple - Ctx A| AGRP_A{Grupo mínimo\nviable?}
    AGRP_A -->|No| AWAIT[JAC convoca grupo]
    AWAIT --> AGRP_A
    AGRP_A -->|Sí| APRAC[Práctica presencial OBLIGATORIA\nEn taller CAFES/SENA\nInstructor calificado]
    APRAC --> AEVAL[Instructor evalúa\nhabilidades prácticas]
    AEVAL --> ARAI[RAI valida evidencia\ny firma expediente]
    ARAI --> ACERT([Certificado de oficio\nContexto A\nEquivalente en valor a B y C])

    COMP -->|Cumple - Ctx B| BGRP{Grupo mínimo\nviable?}
    BGRP -->|No| BWAIT[JAC convoca grupo\ninter-JAC si necesario]
    BWAIT --> BGRP
    BGRP -->|Sí| BMOB[JAC gestiona movilización\na sede CAFES/SENA\nAlerta AL-mob-01]
    BMOB --> BPRAC[Práctica presencial OBLIGATORIA\nEn sede CAFES/SENA\nInstructor calificado]
    BPRAC --> BEVAL[Instructor evalúa\nhabilidades prácticas]
    BEVAL --> BRAI[RAI valida evidencia\ny firma expediente]
    BRAI --> BCERT([Certificado de oficio\nContexto B\nEquivalente en valor a A y C])

    COMP -->|Cumple - Ctx C| CFAC{Movilización\nfactible en\nciclo actual?}
    CFAC -->|Sí| CMOB[JAC gestiona movilización\nAlerta AL-mob-01]
    CFAC -->|No - ciclo 1| CDEF[Diferimiento a ciclo siguiente\nmáx. 1 vez\nRAI registra y monitorea]
    CDEF --> CFAC2{Movilización\nfactible en\nciclo 2?}
    CFAC2 -->|Sí| CMOB
    CFAC2 -->|No| CNODO[Mesa Nodo decide\nruta de contingencia]
    CNODO --> CMOB
    CMOB --> CPRAC[Práctica presencial OBLIGATORIA\nEn sede CAFES/SENA\nInstructor calificado]
    CPRAC --> CEVAL[Instructor evalúa\nhabilidades prácticas]
    CEVAL --> CRAI[RAI valida evidencia\ny firma expediente]
    CRAI --> CCERT([Certificado de oficio\nContexto C\nEquivalente en valor a A y B])
```

---

## Notas operativas

| Elemento | Detalle |
|---|---|
| **Presencialidad** | **OBLIGATORIA en los 3 contextos** — MPC §5.4: "El componente práctico presencial es obligatorio" |
| Módulos teóricos | Oficios con demanda local: alimentos, confección, belleza, servicios, agro — seleccionados por Nodo |
| Instructor | Calificado de CAFES/SENA/aliado; no puede ser sustituido por IA |
| Regla de diferimiento S12 | Solo Contexto C; máx. 1 ciclo; si persiste, Mesa Nodo decide contingencia |
| Alerta AL-mob-01 | Dispara gestión de movilización en los 3 contextos |
| Grupo mínimo | Parámetro calibrable en Fase 0 con CAFES/SENA — Supuesto O5-FT-01 |
| Certificado | Equivalente en los 3 contextos — MPC §6.4 principio de no degradación |
| Supuesto declarado | **O5-FT-01:** disponibilidad de cupos presenciales en CAFES/SENA por ciclo requiere acuerdo operativo formal antes de Fase 1 |

## Control de cambios

- **Archivo creado** como diagrama funcional de la rama de formación para el trabajo (S10, S11, S12).
- Presencialidad obligatoria visible y explícita en los 3 contextos — principal diferenciador de esta rama.
- Regla de diferimiento S12 (Contexto C) declarada como mecanismo de contingencia, no como degradación.
- Supuesto O5-FT-01 declarado para la disponibilidad de cupos presenciales CAFES/SENA.
