# Flujo Funcional — Rama Alfabetización Digital (Contextos A / B / C)

**Solución:** JOIN · Juntas Organizadas Integradas para Negocios
**Estado:** EN_REVISIÓN
**Ancla:** `docs/JOIN preliminar.md` v2.4 · §5.1; `JOIN_MPC_estrategia_formativa.md` §5.1
**Escenarios:** S01 (A) · S02 (B) · S03 (C) — ver `06_matriz_12_escenarios.md`

> **Disciplina TRL 3:** flujo conceptual verificable. Umbrales calibrables en Fase 0.

---

```mermaid
flowchart TD
    START([Participante contacta JOIN\npor WhatsApp]) --> CONSENT[Consentimiento\nLey 1581/2012]
    CONSENT --> PERFL[Perfilamiento A/B/C\nIA-1 Tutor JAC]
    PERFL --> CTX{Contexto\ndetectado}

    CTX -->|A - Virtual| A1[WhatsApp: micropíldoras\ndiarias IA-1\nS01]
    CTX -->|B - Híbrido| B1[WhatsApp: micropíldoras\ndiarias IA-1\nS02]
    CTX -->|C - Offline| C1[WhatsApp en ventanas\nde señal\nS03]

    A1 --> A2[Cuestionario digital\nen PWA]
    B1 --> B2[Cuestionario digital\nen PWA\n+ apoyo puntual JAC]
    C1 --> C2{Tiene acceso\na plataforma?}

    C2 -->|Sí, en ventana| C3[Cuestionario digital\nen PWA]
    C2 -->|No| C4[Cuestionario físico\npapel vía JAC]
    C4 --> C5[JAC fotografia/escanea\ny envía a plataforma]
    C5 --> C6[OCR en plataforma]
    C6 --> C7{Score OCR}
    C7 -->|>= 0.85| C3
    C7 -->|< 0.85| C8[Validación manual RAI\nobligatoria]
    C8 --> C3

    A2 --> COMP{Compuerta teórica\nUmbral RAI}
    B2 --> COMP
    C3 --> COMP

    COMP -->|No cumple\nhasta 3 reintentos| REF[Refuerzo dirigido\npor IA-1 Tutor JAC]
    REF --> A2

    COMP -->|Cumple| CERT([Competencias digitales\nbásicas certificadas\nParticipante habilitado\npara Adm · Emp · Formación trabajo\nen PWA — 3 ramas de plataforma])
```

---

## Notas operativas

| Elemento | Detalle |
|---|---|
| Canal único | WhatsApp — no requiere acceso previo a la plataforma |
| Contenido | Micropíldoras de 5–20 min en lenguaje cotidiano (MPC P3 Microlearning) |
| IA-1 como andamiaje | Guía cada acción digital paso a paso (MPC P5) |
| Presencialidad | No aplica; el apoyo JAC en C es logístico, no práctica formal |
| Reintentos | Hasta 3 sin penalización; refuerzo adaptativo por ítem fallado |
| Validación OCR | Solo en C; RAI valida manualmente si score < 0.85 |
| Salida | Participante habilitado para acceder a ramas administrativa, emprendimiento y formación para el trabajo en PWA |

## Control de cambios

- **Archivo creado** como diagrama funcional de la rama de alfabetización digital (S01, S02, S03).
- Refleja la doble naturaleza de la rama: habilitadora (primer contacto) y formativa transversal (MPC §5.1).
- Incluye bifurcación OCR para Contexto C alineada con `artifacts/matrices/02_indicadores_formacion_teorica.md`.
