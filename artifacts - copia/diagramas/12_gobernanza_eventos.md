# Gobernanza Operativa por Eventos — JOIN

**Solución:** JOIN · Juntas Organizadas Integradas para Negocios
**Estado:** EN_REVISIÓN
**Ancla:** `docs/JOIN preliminar.md` v2.4 · §6 (Gobernanza); `artifacts/matrices/03_alertas_continuidad.md`
**Complementa:** `artifacts/diagramas/04_gobernanza_dual.md`

> **Disciplina TRL 3:** tabla de eventos conceptual verificable. Los SLAs son propuestos y defendibles; se calibran con JAC, CAFES y Asojuntas en Fase 0.

---

## Tabla de gobernanza por eventos

| ID Evento | Evento / Alerta | Dueño primario | SLA de respuesta | Condición de escalamiento al Nodo | Cierre con evidencia |
|---|---|---|---|---|---|
| **EV-01** | AL-mob-01 · Movilización pendiente (grupo mínimo conformado, traslado no iniciado) | JAC | 72 h hábiles desde conformación de grupo | Si a las 72 h no hay confirmación de sede o transporte → escala a Nodo | Acta de sesión presencial firmada RAI |
| **EV-02** | AL-ocr-01 · Score OCR < 0.85 en cuestionario físico (S03, S06, S09, S12) | RAI | 48 h hábiles desde recepción de escaneo | Si a las 48 h RAI no valida → Nodo asigna RAI de apoyo | Registro de validación manual en plataforma + score ajustado |
| **EV-03** | AL-refuerzo-01 · Compuerta teórica no cumplida (hasta 3 reintentos agotados) | JAC + RAI | RAI revisa en 24 h hábiles; JAC contacta participante en 48 h | Si tras 3 reintentos el participante no cumple → RAI evalúa cierre de proceso o ruta alternativa | Acta de cierre o ruta alternativa firmada RAI |
| **EV-04** | AL-inactividad-01 · Sin avance > 14 días calendario en cualquier estado activo | JAC | JAC contacta participante en 48 h | Si a los 7 días de contacto no hay respuesta → RAI decide suspensión temporal | Registro de contacto + respuesta del participante o acta de suspensión |
| **EV-05** | AL-carga-RAI · RAI con > 10 iniciativas de emprendimiento activas simultáneamente | Nodo | Nodo reasigna o incorpora RAI adicional en 5 días hábiles | Si no hay RAI disponible → Mesa Nodo declara congelamiento temporal de nuevas inscripciones | Registro de reasignación en plataforma |
| **EV-06** | Diferimiento S12 · Práctica presencial formación para el trabajo — ciclo 1 infactible | JAC + RAI | RAI registra diferimiento en plataforma el mismo día de la decisión | Si en ciclo 2 también infactible → Mesa Nodo convoca en 10 días hábiles para contingencia | Acta de contingencia Mesa Nodo + nueva fecha de práctica confirmada |
| **EV-07** | Rechazo de ficha de iniciativa por RAI | RAI | RAI emite acta con observaciones en 48 h hábiles desde entrega | Si participante no corrige en plazo definido por RAI (máx. 2 ciclos) → RAI cierra proceso con acta | Acta de rechazo con observaciones + acta de corrección o cierre |
| **EV-08** | Reto de emprendimiento fallido o no completado | RAI | RAI notifica en 24 h hábiles desde vencimiento del reto | Si tras máx. reintentos (definido Fase 0) persiste fallo → RAI evalúa recaracterización de iniciativa | Evidencia del intento + acta de reintento o acta de recaracterización |
| **EV-09** | Certificado de oficio bloqueado · Instructor CAFES/SENA no disponible | JAC + RAI | JAC busca instructor alternativo en 72 h; RAI coordina sede | Si a los 72 h no hay instructor → Nodo activa aliado SENA de contingencia (SUPUESTO O5-FT-01) | Acta de práctica firmada por instructor calificado + certificado emitido |
| **EV-10** | Conflicto de datos entre expediente físico y plataforma | RAI | RAI resuelve en 48 h (fuente primaria = plataforma) | Si el conflicto involucra firma o certificado ya emitido → Nodo decide con acta notarial si aplica | Registro de corrección en plataforma + nota de auditoría |

---

## Diagrama de flujo de escalamiento

```mermaid
flowchart TD
    EVT([Evento / Alerta\ndetectado]) --> DUE{Dueño primario\nresponde en SLA?}

    DUE -->|Sí| CIE[Dueño primario\nresuelve y cierra\ncon evidencia]
    CIE --> REG([Registro en plataforma\ncaso cerrado])

    DUE -->|No / SLA vencido| ESC[Escalamiento al Nodo]
    ESC --> NODO{Mesa Nodo\ndecide en 10 días?}

    NODO -->|Sí| NRES[Nodo emite resolución\ncon acta y nueva asignación]
    NRES --> CIE

    NODO -->|No — caso excepcional| INST[Escalamiento institucional\nAlcaldía / CAFES / Asojuntas]
    INST --> IRES[Resolución institucional\ncon acta formal]
    IRES --> CIE
```

---

## Principios de la gobernanza por eventos

| Principio | Descripción |
|---|---|
| **Trazabilidad total** | Todo evento, respuesta y escalamiento queda registrado en plataforma con timestamp y actor responsable |
| **Gobernanza dual** | JAC = vigencia comunitaria y primer contacto; RAI = trazabilidad técnica y firma de evidencias |
| **SLA como contrato interno** | Los tiempos de respuesta son compromisos operativos, no aspiraciones; su incumplimiento activa escalamiento automático |
| **Cierre con evidencia** | Ningún evento se cierra sin evidencia verificable: acta, registro digital, o validación RAI |
| **Escalamiento progresivo** | Dueño primario → Nodo → Institucional. No se salta niveles sin justificación documentada |
| **No degradación del participante** | Los escalamientos no penalizan al participante; preservan su expediente activo mientras se resuelve la contingencia |

## Alertas vinculadas (fuente: `03_alertas_continuidad.md`)

| Alerta | Evento vinculado | Escenarios activadores |
|---|---|---|
| AL-mob-01 | EV-01 | S05, S06, S08, S09, S11, S12 |
| AL-ocr-01 | EV-02 | S03, S06, S09, S12 |
| AL-refuerzo-01 | EV-03 | Todos los escenarios |
| AL-inactividad-01 | EV-04 | Todos los escenarios |
| AL-carga-RAI | EV-05 | S07, S08, S09, S10, S11, S12 |

## Control de cambios

- **Archivo creado** como tabla y diagrama de gobernanza operativa por eventos para JOIN (TRL 3).
- Derivado de `artifacts/matrices/03_alertas_continuidad.md` y `04_gobernanza_dual.md`.
- SLAs propuestos y defendibles — calibración con actores en Fase 0.
- Principio de no degradación del participante explícito en todos los escalamientos.
- Referencia actualizada a `docs/JOIN preliminar.md` v2.4 §6.
