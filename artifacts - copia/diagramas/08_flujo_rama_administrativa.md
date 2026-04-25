# Flujo Funcional — Rama Administrativa (Contextos A / B / C)

**Solución:** JOIN · Juntas Organizadas Integradas para Negocios
**Estado:** EN_REVISIÓN
**Ancla:** `docs/JOIN preliminar.md` v2.4 · §5.1; `JOIN_MPC_estrategia_formativa.md` §5.2
**Escenarios:** S04 (A) · S05 (B) · S06 (C) — ver `06_matriz_12_escenarios.md`

> **Disciplina TRL 3:** flujo conceptual verificable. Umbrales y grupos mínimos se calibran con CAFES/Asojuntas en Fase 0.

---

```mermaid
flowchart TD
    INI([Participante habilitado\npor Alfa Digital]) --> CTX{Contexto}

    CTX -->|A - Virtual| A1[Módulos en PWA\nGestión JAC · Normativa\nAcuerdos · Presupuesto\nS04]
    CTX -->|B - Híbrido| B1[Módulos en PWA\n+ preparación\npráctica grupal\nS05]
    CTX -->|C - Offline| C1[Descarga offline\nen ventana de señal\nS06]

    A1 --> A2[Cuestionario digital\n+ entregable organizativo\nej. acta modelo, reglamento]
    B1 --> B2[Cuestionario digital\n+ entregable organizativo]
    C1 --> C2[Cuestionario físico\npapel]
    C2 --> C3[JAC escanea y envía\na plataforma - OCR]
    C3 --> C4{Score OCR}
    C4 -->|>= 0.85| C5[Cuestionario procesado]
    C4 -->|< 0.85| C6[Validación manual RAI]
    C6 --> C5

    A2 --> COMP{Compuerta teórica\nUmbral RAI}
    B2 --> COMP
    C5 --> COMP

    COMP -->|No cumple| REF[Refuerzo + reintento\nhasta 3 veces]
    REF --> A2

    COMP -->|Cumple - Ctx A| ACERT([Certificación\nRama Administrativa\nContexto A])

    COMP -->|Cumple - Ctx B| BGRP{Grupo mínimo\nviable?}
    BGRP -->|No| BWAIT[JAC agrupa\nparticipantes\ninter-JAC si necesario]
    BWAIT --> BGRP
    BGRP -->|Sí| BPRAC[Sesión práctica presencial\nen sede aliada\nJAC gestiona movilización]
    BPRAC --> BVAL[RAI evalúa y firma\nacta de sesión]
    BVAL --> BCERT([Certificación\nRama Administrativa\nContexto B])

    COMP -->|Cumple - Ctx C| CGRP{Grupo mínimo\nviable?}
    CGRP -->|No| CWAIT[JAC agrupa\nparticipantes]
    CWAIT --> CGRP
    CGRP -->|Sí| CMOB[Alerta AL-mob-01\nJAC gestiona\nmovilización]
    CMOB --> CPRAC[Sesión práctica presencial\nen sede aliada]
    CPRAC --> CVAL[RAI evalúa y firma\nacta de sesión]
    CVAL --> CCERT([Certificación\nRama Administrativa\nContexto C])
```

---

## Notas operativas

| Elemento | Detalle |
|---|---|
| Módulos | Ley 743/2002; Ley 2166/2021; gestión de actas, presupuesto comunal, estatutos |
| Entregable obligatorio | Producto real aplicado a la JAC (acta modelo, reglamento, plan de trabajo) |
| Presencialidad B | Sesión práctica grupal en sede aliada (CAFES, JAC, UTP); RAI firma acta |
| Presencialidad C | Movilización gestionada por JAC; misma sesión que B una vez grupo mínimo conformado |
| Grupo mínimo | Parámetro calibrable en Fase 0 (Supuesto O5-ADM-01) |
| Alerta AL-mob-01 | Activa gestión de movilización en B y C — ver `artifacts/matrices/03_alertas_continuidad.md` |

## Control de cambios

- **Archivo creado** como diagrama funcional de la rama administrativa (S04, S05, S06).
- Bifurcación presencial en B y C alineada con MPC §10.2 y §6.2.
- Entregable organizativo como evidencia de aprendizaje situado (MPC P1 y P7).
