# Gobernanza dual de monitoreo — JOIN

**Solución:** JOIN · Juntas Organizadas Integradas para Negocios
**Estado:** EN_REVISIÓN
**Propósito:** formalizar las dos responsabilidades de seguimiento (Paso 15) y evitar solapamiento o vacíos.
**Ancla principal:** `docs/JOIN preliminar.md` v2.4 · §9 (Gobernanza dual del monitoreo)  
**Glosario:** `docs/GLOSARIO.md` — fuente única de nomenclatura JOIN/RAI/Nodo/Contextos A-B-C

> **Disciplina TRL 3:** modelo de gobernanza conceptual. La separación de dominios es un principio de diseño; los mecanismos operativos se validarán en TRL 4+.

---

## 1. Principio de separación de dominios

| Actor | Dominio | Pregunta que responde | Herramienta |
|---|---|---|---|
| **Líder / Dignatario JAC** | Vigencia comunitaria | *"¿Este emprendimiento sigue activo en el territorio?"* | Dashboard JAC |
| **RAI (Rol de Acompañamiento Institucional)** | Trazabilidad técnica | *"¿Las evidencias, retos y documentos están completos y válidos?"* | Panel RAI |

Ambos ven el mismo emprendimiento con **vistas diferenciadas según el rol**.

---

## 2. Diagrama de responsabilidades

```mermaid
flowchart LR
    subgraph Emp[Emprendimiento activo]
        E[Ficha de emprendimiento]
    end

    subgraph Vig[Vigencia comunitaria]
        V1[Frecuencia de operación]
        V2[Continuidad del grupo]
        V3[Riesgo de abandono]
        V4[Señales territoriales]
    end

    subgraph Traza[Trazabilidad técnica]
        T1[Evidencias cargadas]
        T2[Retos aprobados]
        T3[Documentos firmados]
        T4[Aprobación para salida]
    end

    subgraph JAC[Líder JAC]
    end
    subgraph RAI_ROL[RAI]
    end

    JAC --> Vig --> E
    RAI_ROL --> Traza --> E
    E --> Dash[Dashboard dual\ncon vistas por rol]
```

---

## 3. Matriz RACI (responsable · accountable · consultado · informado)

> **Nota sobre columnas RAI:** el RAI consolida dos subroles que en versiones anteriores aparecían separados: "RAI (acompañamiento)" corresponde al acompañamiento técnico de emprendimientos; "RAI (pedagógico)" corresponde a la definición y validación de indicadores de formación teórica. Ambos son ejercidos por el mismo Rol de Acompañamiento Institucional.

| Actividad | Líder JAC | RAI (acompañamiento) | RAI (pedagógico) | Coord. Nodo | Funcionario Alcaldía |
|---|---|---|---|---|---|
| Perfilamiento de participantes | **R/A** | I | I | I | I |
| Definir indicador formación teórica | I | I | **R/A** | I | I |
| Validar cuestionario físico (Esc. C) | C | I | **R/A** | I | I |
| Organizar movilización a CAFES/SENA | **R/A** | I | I | C | I |
| Recaracterización del emprendimiento | I | **R/A** | C | I | I |
| Envío de guía de retos por etapa | I | **R/A** | I | I | I |
| Validación de evidencia documental | I | **R/A** | I | I | I |
| Aprobación de salida a activación | C | **R/A** | I | I | I |
| Postulación a fondos | C | **R/A** | I | C | I |
| Monitoreo de vigencia comunitaria | **R/A** | C | I | I | I |
| Trazabilidad técnica del proceso | I | **R/A** | I | I | I |
| Alerta de riesgo de abandono | **R** | C | I | I | **A** (decisión política) |
| Decisión de escalamiento a fondo | C | C | I | **R/A** | C |

Leyenda: **R** Responsable de ejecutar · **A** Accountable de la decisión final · **C** Consultado · **I** Informado.

---

## 4. Reglas operativas

1. **Solo un Accountable por fila.** Si alguien duda de quién decide, se revisa esta matriz.
2. **El RAI no monitorea vigencia comunitaria**, el líder JAC no valida evidencia técnica. Cruzar roles dispara alerta de gobernanza.
3. **Alertas automáticas del dashboard** cambian de dueño según su naturaleza:
   - Alerta por inactividad → dueño líder JAC.
   - Alerta por evidencia vencida → dueño RAI.
4. **Escalamiento a Nodo Cuádruple Hélice** cuando ambos responsables coincidan en que un emprendimiento requiere decisión superior (presupuesto, conflicto, ruta de fondo).
5. **Auditoría de gobernanza** mensual en la Mesa de Escalamiento: se revisa al menos 10% aleatorio de emprendimientos activos.

---

## Control de cambios

- **Título normalizado:** "Pereira Comunal 360°" → "JOIN" en encabezado.
- **Ancla actualizada:** referencia a `docs/JOIN preliminar.md` v2.4 §9.
- **§1 tabla actualizada:** "Tutor CAFES" → "RAI (Rol de Acompañamiento Institucional)"; "Plataforma CAFES" → "Panel RAI".
- **§2 diagrama actualizado:** `subgraph TUT[Tutor CAFES]` → `subgraph RAI_ROL[RAI]`.
- **§3 RACI columnas renombradas:** "Tutor CAFES" → "RAI (acompañamiento)"; "Orientador" → "RAI (pedagógico)"; nota explicativa añadida sobre la unificación.
- **§4 regla 2 actualizada:** "El tutor CAFES no monitorea vigencia" → "El RAI no monitorea vigencia comunitaria".
- **§4 regla 3 actualizada:** "alerta por evidencia vencida → dueño tutor CAFES" → "dueño RAI".
- **Estado y disciplina TRL 3 añadidos** en encabezado.
