# Flujo Funcional O5 — 4 Ramas × 3 Contextos

**Solución:** JOIN · Juntas Organizadas Integradas para Negocios
**Estado:** EN_REVISIÓN
**Ancla:** `docs/JOIN preliminar.md` v2.4 · §5 (Arquitectura); `JOIN_MPC_estrategia_formativa.md` §5
**Detalle por rama:** diagramas 07–10 (flujos individuales) y 11 (lifecycle emprendimiento)
**Detalle por escenario:** `06_matriz_12_escenarios.md` (S01–S12)

> **Disciplina TRL 3:** flujo de visión consolidada. El medio cambia por contexto; el estándar de certificación y la compuerta teórica no cambian. Cada rama se documenta en su propio diagrama.

---

```mermaid
flowchart TD
    ENT([Participante contacta JOIN\npor WhatsApp]) --> CONS[Consentimiento\nLey 1581/2012]
    CONS --> PERF[Perfilamiento A/B/C\nIA-1 Tutor JAC]
    PERF --> ALFA

    subgraph ALFA["Rama 1 · Alfabetización Digital (S01–S03)"]
        direction TB
        ALFA_IN[WhatsApp micropíldoras IA-1\nContextos A/B/C] --> ALFA_COMP{Compuerta teórica\nUmbral RAI}
        ALFA_COMP -->|No cumple| ALFA_REF[Refuerzo + reintento\nhasta 3 veces]
        ALFA_REF --> ALFA_COMP
        ALFA_COMP -->|Cumple| ALFA_OUT([Competencias digitales\nbásicas certificadas\nParticipante habilitado\npara ramas 2–4])
    end

    ALFA_OUT --> RAMAS{Rama elegida\no asignada}

    RAMAS -->|Administrativa| ADM
    RAMAS -->|Emprendimiento| EMP
    RAMAS -->|Formación\npara el trabajo| FT
    RAMAS -->|Varias\n(itinerario)| ADM & EMP & FT

    subgraph ADM["Rama 2 · Administrativa (S04–S06)"]
        direction TB
        ADM_CTX{Contexto} -->|A| ADM_A[PWA online\n+ entregable organizativo]
        ADM_CTX -->|B| ADM_B[PWA + práctica\npresencial grupal]
        ADM_CTX -->|C| ADM_C[Offline + OCR\n+ movilización JAC]
        ADM_A --> ADM_COMP{Compuerta\nteórica RAI}
        ADM_B --> ADM_COMP
        ADM_C --> ADM_COMP
        ADM_COMP -->|Cumple| ADM_OUT([Certificación\nRama Administrativa\nCtx A / B / C])
        ADM_COMP -->|No cumple| ADM_REF[Refuerzo] --> ADM_COMP
    end

    subgraph EMP["Rama 3 · Emprendimiento (S07–S09)"]
        direction TB
        EMP_CTX{Contexto} -->|A| EMP_A[PWA + IA-3\n+ entregable iniciativa]
        EMP_CTX -->|B| EMP_B[PWA + taller\npresencial iniciativa]
        EMP_CTX -->|C| EMP_C[Offline + OCR\n+ taller c/movilización]
        EMP_A --> EMP_COMP{Compuerta\nteórica RAI}
        EMP_B --> EMP_COMP
        EMP_C --> EMP_COMP
        EMP_COMP -->|Cumple| EMP_OUT([Iniciativa caracterizada\nFicha activa + RAI asignado\nRuta de retos → lifecycle 11])
        EMP_COMP -->|No cumple| EMP_REF[Refuerzo] --> EMP_COMP
    end

    subgraph FT["Rama 4 · Formación para el Trabajo (S10–S12)"]
        direction TB
        FT_CTX{Contexto} -->|A| FT_A[PWA + práctica\npresencial CAFES/SENA\nOBLIGATORIO]
        FT_CTX -->|B| FT_B[PWA + práctica\npresencial CAFES/SENA\nOBLIGATORIO]
        FT_CTX -->|C| FT_C[Offline + OCR\n+ práctica presencial\nOBLIGATORIO\nRegla diferimiento S12]
        FT_A --> FT_COMP{Compuerta\nteórica RAI}
        FT_B --> FT_COMP
        FT_C --> FT_COMP
        FT_COMP -->|Cumple| FT_OUT([Certificado de oficio\nInstructor calificado\nCtx A / B / C\nEquivalente en valor])
        FT_COMP -->|No cumple| FT_REF[Refuerzo] --> FT_COMP
    end

    ADM_OUT --> GOB
    EMP_OUT --> GOB
    FT_OUT --> GOB

    subgraph GOB["Gobernanza dual continua"]
        direction LR
        JAC_G[JAC\nVigencia comunitaria\nAL-mob-01 / AL-inactividad-01] <--> RAI_G[RAI\nTrazabilidad técnica\nFirma expedientes]
        RAI_G --> NODO_G[Mesa Nodo\nEscalamiento\nDecisiones excepcionales]
    end
```

---

## Principios del flujo consolidado

| Principio | Aplicación en este diagrama |
|---|---|
| **No degradación (MPC §6.4)** | Todos los contextos producen el mismo certificado o habilitación — el medio cambia, no el valor |
| **Compuerta única transversal** | Umbral definido por RAI; hasta 3 reintentos; OCR + validación manual en Ctx C |
| **Presencialidad diferenciada** | Alfa digital: no; Administrativa y Emprendimiento: sí en B y C; Formación trabajo: **OBLIGATORIO en los 3** |
| **Gobernanza dual** | JAC = primer contacto y movilización; RAI = firma y trazabilidad; Nodo = escalamiento |
| **Itinerario libre** | El participante puede cursar 1, 2, 3 o las 4 ramas según su proyecto de vida (no es secuencia forzada tras Alfa Digital) |

## Referencias a diagramas detallados

| Diagrama | Contenido |
|---|---|
| [07_flujo_rama_alfabetizacion.md](07_flujo_rama_alfabetizacion.md) | Flujo completo S01–S03 con bifurcación OCR |
| [08_flujo_rama_administrativa.md](08_flujo_rama_administrativa.md) | Flujo completo S04–S06 con práctica presencial B/C |
| [09_flujo_rama_emprendimiento.md](09_flujo_rama_emprendimiento.md) | Flujo completo S07–S09 con IA-3 y taller B/C |
| [10_flujo_rama_formacion_trabajo.md](10_flujo_rama_formacion_trabajo.md) | Flujo completo S10–S12 con presencial obligatorio y regla diferimiento |
| [11_lifecycle_emprendimiento.md](11_lifecycle_emprendimiento.md) | Ciclo de vida de iniciativa: en_formacion → escalado |
| [12_gobernanza_eventos.md](12_gobernanza_eventos.md) | Gobernanza por eventos: alerta → dueño → SLA → escalamiento |
| [06_matriz_12_escenarios.md](06_matriz_12_escenarios.md) | Matriz completa 12 escenarios con actores, evidencias y reglas especiales |

## Control de cambios

- **Archivo reescrito** desde flujo simplificado por contexto hacia flujo estructurado por rama × contexto.
- Anterior versión: flujo lineal A/B/C sin diferenciación de ramas — insuficiente para TRL 3 defendible.
- Nueva versión: 4 subgrafos de rama + gobernanza dual + referencias cruzadas a diagramas 06–12.
- Referencia actualizada a `docs/JOIN preliminar.md` v2.4 §5.
