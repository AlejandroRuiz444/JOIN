# Matriz de alertas de continuidad — JOIN

**Solución:** JOIN · Juntas Organizadas Integradas para Negocios
**Propósito:** definir las alertas automáticas que dispara IA-5 Analítica Territorial en los pasos de monitoreo (vigencia operativa y cierre de expedientes), con reglas claras de dueño y escalamiento.
**Ancla principal:** `docs/JOIN preliminar.md` v2.4 · §9 (Gobernanza dual del monitoreo)
**Ancla secundaria:** `proyecto_final_trl3/01_identificacion_usuario_jac/perfil_jac_priorizado_vfinal.md` · §6.5 y §6.6

> **Disciplina TRL 3:** los umbrales de tiempo y las reglas de escalamiento son parámetros de diseño conceptual. En TRL 4+ serán configurados con base en datos reales del piloto. Los supuestos institucionales se indican explícitamente.

---

## 1. Catálogo de alertas

| ID | Tipo | Disparador | Umbral | Severidad | Dueño por defecto |
|---|---|---|---|---|---|
| AL-01 | Inactividad de participante | Sin actividad en canal asignado (WhatsApp en alfabetización digital / plataforma en ramas formativas) | ≥ 10 días | Media | Líder JAC |
| AL-02 | Rezago formativo | Sin avanzar en módulo actual | ≥ 7 días | Baja | Líder JAC |
| AL-03 | Cuestionario pendiente validación | Foto/cuestionario subido sin revisar | ≥ 48 h hábiles | Alta | RAI |
| AL-04 | Grupo no completa masa mínima | Menos de N personas listas para movilización | 21 días | Media | Líder JAC + Coordinador Nodo |
| AL-05 | Movilización sin confirmar | Sin confirmación de cupo CAFES/SENA | 72 h antes | Alta | Líder JAC + Coord. CAFES/SENA — **Supuesto:** disponibilidad de cupos confirmada mediante acuerdo operativo en Fase 0 |
| AL-06 | Iniciativa sin recaracterización | Iniciativa activa sin ficha actualizada por RAI | ≥ 7 días tras asignación | Media | RAI |
| AL-07 | Evidencia documental vencida | Reto asignado sin evidencia subida | pasa fecha_límite | Alta | RAI |
| AL-08 | Retos rezagados | Emprendimiento con ≥3 retos pendientes acumulados | acumulado | Media | RAI |
| AL-09 | Emprendimiento sin contacto | Grupo no responde al RAI | ≥ 15 días | Alta | Líder JAC |
| AL-10 | RAI con carga excesiva | RAI con más de 15 emprendimientos activos simultáneos | ≥ 15 activos | Media | Coord. CAFES/SENA — **Supuesto:** umbral inicial TRL 3, calibrable en Fase 0 según capacidad institucional |
| AL-11 | Expediente incompleto | Checklist IA-4 con faltantes antes de radicación | <100% | Media | RAI |
| AL-12 | Emprendimiento en riesgo | Combinación AL-01 + AL-08 | correlación | Alta | Líder JAC + RAI |
| AL-13 | Cambio de dignatario JAC | Rotación de líder formado | evento | Media | Coord. Nodo |
| AL-14 | Consentimiento vencido | Consentimiento Ley 1581/2012 >2 años sin renovar | ≥ 2 años | Baja | IA-1 Tutor JAC |
| AL-15 | Fondo próximo a cerrar | Convocatoria ≤15 días y expediente listo | ≤ 15 días | Alta | RAI + emprendedor |

---

## 2. Política de escalamiento

```mermaid
flowchart LR
    A[Alerta creada] --> B{¿Dueño responde?}
    B -->|Sí, resuelve| R[Resuelta]
    B -->|No, según SLA por severidad| C[Re-notificación]
    C --> D{¿Sigue sin atender?}
    D -->|Sí| E[Escalamiento a coordinador del dominio]
    D -->|No| R
    E --> F{¿Coordinador atiende?}
    F -->|No, según SLA por severidad| G[Escalamiento al Nodo Cuádruple Hélice]
    F -->|Sí| R
    G --> H[Decisión en Mesa mensual]
```

| Severidad | Tiempo de atención | Reminder 1 | Escala coordinador | Escala Nodo |
|---|---|---|---|---|
| Baja | 7 días | día 3 | día 7 | día 14 |
| Media | 72 h | 24 h | 72 h | 7 días |
| Alta | 24 h | 6 h | 24 h | 72 h |

---

## 3. Reglas de deduplicación

- Mismo emprendimiento + mismo tipo + dueño idéntico → **una sola alerta abierta**.
- Si se crea una alerta AL-12 "en riesgo", se **silencian temporalmente** las alertas base (AL-01 y AL-08) mientras esté abierta.
- Alertas cerradas permanecen 12 meses para auditoría histórica (Ley 1712/2014).

---

## 4. Canales de notificación

| Dueño | Canales |
|---|---|
| Líder JAC | WhatsApp (inmediato) + push web |
| RAI | Email + push web + bandeja de trabajo |
| Coord. CAFES/SENA | Email + panel de revisión |
| Coordinador Nodo | Email diario resumen + dashboard |
| Funcionario Alcaldía / Secretaría Desarrollo Económico | Reporte semanal + dashboard |

> **Supuesto:** la configuración de canales de notificación institucionales (email corporativo de CAFES/SENA, dashboard Alcaldía) requiere integración formal en TRL 4+. En TRL 3 se describe el diseño conceptual.

---

## 5. Métricas de salud del sistema de alertas

| Métrica | Meta piloto |
|---|---|
| Tiempo medio de cierre (severidad media) | ≤ 48 h |
| Tasa de escalamiento a Nodo | ≤ 10% |
| Tasa de falsos positivos (cerradas sin acción) | ≤ 15% |
| Tasa de alertas resueltas al primer dueño | ≥ 80% |

---

## Control de cambios

- **Ancla corregida:** actualizada a `docs/JOIN preliminar.md` v2.4 §9 y perfil JAC vfinal §6.5/§6.6.
- **Terminología unificada:** "Tutor CAFES" → RAI en AL-06, AL-07, AL-08, AL-11, AL-12, AL-15; tabla de notificaciones actualizada de "Tutor CAFES" a RAI y de "Orientador" a RAI.
- **AL-10 renombrada:** "Tutor sobrecargado" → "RAI con carga excesiva".
- **Supuestos declarados:** AL-05 (cupos CAFES/SENA), AL-10 (umbral de carga RAI) y nota en §4 (canales institucionales) marcados explícitamente como supuestos.
- **Título normalizado:** encabezado y anclas alineados a JOIN.
- **Ley 1712/2014 referenciada** en §3 para justificar retención de alertas 12 meses.
