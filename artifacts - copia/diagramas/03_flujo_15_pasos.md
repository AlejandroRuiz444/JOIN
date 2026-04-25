# Flujo operativo de los 15 pasos — JOIN

**Solución:** JOIN · Juntas Organizadas Integradas para Negocios
**Estado:** EN_REVISIÓN
**Propósito:** visualizar de extremo a extremo el flujo del procedimiento. Diagrama para revisión del equipo y base del deck.
**Ancla principal:** `docs/JOIN preliminar.md` v2.4 · §7 (Procedimiento de formación detallado)  
**Glosario:** `docs/GLOSARIO.md` — fuente única de nomenclatura JOIN/RAI/Nodo/Contextos A-B-C

> **Disciplina TRL 3:** flujo operativo conceptual. Los pasos describen el diseño del proceso; la implementación técnica se concreta en TRL 4+.

---

## 1. Vista general (swimlane por actor)

```mermaid
flowchart TD
    subgraph JAC["JAC (líder / dignatario)"]
        P1[1. Arranque del roadmap comunal]
        P2[2. Ingreso por WhatsApp con IA-1 Tutor JAC]
        P3[3. Perfilamiento inicial]
        P10[10. Conformación de iniciativa comunal]
    end

    subgraph PARTICIPANTE["Participante"]
        P4[4. Capacitación implícita diaria]
        P6[6. Regla de avance teórico]
        P7A[7. Escenario A virtual]
        P8B[8. Escenario B híbrido]
        P9C[9. Escenario C offline]
    end

    subgraph PLATAFORMA["Plataforma + IA"]
        P5[5. Monitoreo por dashboard JAC]
        P11[11. Doble ruta de continuidad]
    end

    subgraph RAI_CAFES["RAI / CAFES / SENA"]
        P12[12. Asignación de RAI y recaracterización]
        P13[13. Guía de retos y trazabilidad]
        P14[14. Cierre de preparación y salida]
    end

    subgraph GOBERNANZA["Gobernanza compartida"]
        P15[15. Dashboard dual: JAC vigencia + RAI trazabilidad]
    end

    P1 --> P2 --> P3 --> P4 --> P5
    P4 --> P6
    P6 -->|Escenario A| P7A
    P6 -->|Escenario B| P8B
    P6 -->|Escenario C| P9C
    P7A --> P10
    P8B --> P10
    P9C --> P10
    P10 --> P11
    P11 -->|Ruta 2 seguimiento digital| P12 --> P13 --> P14
    P11 -->|Ruta 1 tradicional CAFES/SENA| P15
    P14 --> P15
```

---

## 2. Vista detallada (secuencia con decisiones)

```mermaid
flowchart TD
    Start([Líder JAC activa ruta comunal]) --> P1[1. Dos frentes paralelos:\nadministrativo + emprendimiento\n+ formación para el trabajo]
    P1 --> P2[2. Participante entra por WhatsApp]
    P2 --> P3[3. Perfilamiento conversacional:\nconectividad, horarios, intereses, madurez]
    P3 --> P4[4. Capacitación implícita diaria\nen 3 líneas]
    P4 --> P5[5. Dashboard JAC:\nprogreso, estado, alertas]
    P5 --> P6{6. ¿Alcanza indicador\nde formación teórica?}
    P6 -->|No| P4
    P6 -->|Sí| Escenario{Escenario}

    Escenario -->|A: virtual| P7[7. Proceso virtual\ndesde dispositivo]
    Escenario -->|B: híbrido| P8a[8a. Módulo teórico digital]
    Escenario -->|C: offline| P9a[9a. Descarga módulo\nen ventana de conexión]

    P7 --> Cert1[Certificación virtual]

    P8a --> P8b{8b. ¿Aprueba\ncuestionario?}
    P8b -->|No| P8a
    P8b -->|Sí| P8c[8c. JAC moviliza\na CAFES/SENA]
    P8c --> Cert2[Cierre práctico + certificación]

    P9a --> P9b[9b. Avance offline]
    P9b --> P9c[9c. Líder envía foto\no lleva cuestionario físico]
    P9c --> P9d{9d. ¿Valida RAI?}
    P9d -->|No| P9b
    P9d -->|Sí| P9e[9e. Grupo mínimo conformado]
    P9e --> P9f[9f. JAC moviliza\na CAFES/SENA]
    P9f --> Cert3[Cierre práctico + certificación]

    Cert1 --> P10[10. Agrupación por intereses\n→ iniciativa comunal]
    Cert2 --> P10
    Cert3 --> P10

    P10 --> P11{11. ¿Puede sostener\npresencialidad?}
    P11 -->|Sí, Ruta 1| R1[Ruta tradicional\nCAFES/SENA]
    P11 -->|No, Ruta 2| P12[12. Asignación de RAI\n+ recaracterización]

    P12 --> P13[13. Guía de retos\nWhatsApp + correo\nEvidencia validada]
    P13 --> P14[14. Cierre preparación\nsalida a activación:\nComercialización, vitrina,\nFondo Emprender, FONAC]

    R1 --> P15[15. Dashboard dual:\nJAC vigilancia comunitaria\nRAI trazabilidad técnica]
    P14 --> P15
    P15 --> Fin([Emprendimiento operando\ncon monitoreo dual])
```

---

## 3. Puntos críticos del flujo

| Punto | Decisión | Consecuencia si falla |
|---|---|---|
| Paso 3 · Perfilamiento | Clasifica escenario A/B/C | Si es mal clasificado, la persona recibe un flujo inadecuado |
| Paso 6 · Indicador teórico | Compuerta antes de movilizar | Sin este control, los CAFES reciben grupos no preparados |
| Paso 9d · Validación RAI | Valida la foto/cuestionario físico | Cuello de botella si no hay RAI suficientes disponibles |
| Paso 10 · Agrupación | Define masa crítica del emprendimiento | Agrupaciones débiles producen iniciativas que se disuelven |
| Paso 11 · Ruta | Decide modalidad de continuidad | Ruta errada: o sobrecarga a CAFES o pierde acompañamiento |
| Paso 13 · Trazabilidad | Captura evidencia con autoría y fecha | Si se pierde, no hay base para postular a fondos |
| Paso 15 · Gobernanza dual | Ambos actores con dominios distintos | Si se solapan, alguien deja de hacer su parte |

## 4. Ciclos y estados del participante

```mermaid
stateDiagram-v2
    [*] --> Registrado
    Registrado --> Perfilado: Paso 3 completo
    Perfilado --> EnFormacion: Paso 4 inicia
    EnFormacion --> EnFormacion: refuerzo (no pasa umbral)
    EnFormacion --> PreListoA: umbral + escenario A
    EnFormacion --> PreListoB: umbral + escenario B
    EnFormacion --> PreListoC: umbral + escenario C
    PreListoA --> Certificado
    PreListoB --> EnPractica: JAC moviliza
    PreListoC --> EnPractica: JAC moviliza (con grupo mínimo)
    EnPractica --> Certificado
    Certificado --> EnIniciativa: Paso 10
    EnIniciativa --> EnEmprendimiento: Paso 11 ruta 2 o 1
    EnEmprendimiento --> EnEmprendimiento: guía de retos (Paso 13)
    EnEmprendimiento --> Graduado: Paso 14
    Graduado --> Graduado: monitoreo dual (Paso 15)
```

---

## Control de cambios

- **Título normalizado:** "Pereira Comunal 360°" → "JOIN" en encabezado.
- **Ancla actualizada:** referencia a `docs/JOIN preliminar.md` v2.4 §7.
- **Swimlane renombrado:** `subgraph CAFES["CAFES / SENA (tutor)"]` → `subgraph RAI_CAFES["RAI / CAFES / SENA"]`.
- **Paso 12 renombrado:** "Asignación de tutor CAFES + recaracterización" → "Asignación de RAI y recaracterización".
- **Paso 15 renombrado:** "CAFES trazabilidad" → "RAI trazabilidad" en vista general y detallada.
- **Paso 9d actualizado:** "¿Valida orientador?" → "¿Valida RAI?".
- **§3 tabla actualizada:** "Paso 9d · Validación orientador" → "Paso 9d · Validación RAI".
- **Estado y disciplina TRL 3 añadidos** en encabezado.
