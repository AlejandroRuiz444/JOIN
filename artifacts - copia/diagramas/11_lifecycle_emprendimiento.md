# Ciclo de Vida — Iniciativa de Emprendimiento (JOIN)

**Solución:** JOIN · Juntas Organizadas Integradas para Negocios
**Estado:** EN_REVISIÓN
**Ancla:** `docs/JOIN preliminar.md` v2.4 · §8 (Fondo y escalamiento); `JOIN_MPC_estrategia_formativa.md` §5.3
**Continuación de:** `09_flujo_rama_emprendimiento.md` (salida: iniciativa caracterizada)

> **Disciplina TRL 3:** diagrama de estados conceptual verificable. Las condiciones de transición son propuestas; RAI y Nodo confirman en Fase 0.

---

```mermaid
stateDiagram-v2
    [*] --> en_formacion : Participante inicia\nRama Emprendimiento

    en_formacion --> aprobado_teoria : Compuerta teórica ≥ umbral RAI\n+ entregable de iniciativa entregado

    en_formacion --> en_formacion : No cumple compuerta\n(refuerzo IA-1 + reintento,\nhasta 3 veces)

    aprobado_teoria --> en_iniciativa : RAI aprueba ficha\n+ IA-3 estructura perfil\n+ ruta de retos asignada

    aprobado_teoria --> recaracterizado_RAI : RAI rechaza ficha\n(evidencia insuficiente\no propuesta no viable)

    recaracterizado_RAI --> en_iniciativa : Participante ajusta propuesta\n+ RAI re-aprueba ficha

    recaracterizado_RAI --> en_formacion : Reintento formativo\n(si debilidades estructurales)

    en_iniciativa --> en_retos : Grupo o participante\nacepta primer reto asignado

    en_iniciativa --> en_iniciativa : Reto no iniciado\n(JAC activa AL-inactividad-01\ndespués de 14 días)

    en_retos --> listo_para_fondo : Retos completados\n+ evidencia validada RAI\n+ acta de resultados firmada

    en_retos --> en_retos : Reto fallido o incompleto\n(reintento con acompañamiento RAI;\nmáx. definido por Nodo en Fase 0)

    en_retos --> recaracterizado_RAI : Cambio de iniciativa\n(decisión RAI + acta justificación)

    listo_para_fondo --> escalado : Iniciativa aprobada\npor Mesa Nodo\npara fondo o alianza externa

    listo_para_fondo --> listo_para_fondo : En espera de convocatoria\nde fondo (JAC monitorea ciclo)

    escalado --> [*] : Iniciativa activa en\nalianza/fondo externo\n(seguimiento post-JOIN)

    note right of en_formacion
        Contextos A / B / C
        Entregable: propuesta de valor,
        costeo, modelo de negocio
    end note

    note right of en_iniciativa
        Ficha activa en plataforma
        RAI asignado
        Ruta de retos lista
    end note

    note right of listo_para_fondo
        SUPUESTO O5-EMP-01:
        Disponibilidad de fondo
        o convocatoria activa requiere
        acuerdo con aliados antes de Fase 1
    end note
```

---

## Estados y condiciones de transición

| Estado | Descripción | Actor responsable | Evidencia requerida |
|---|---|---|---|
| `en_formacion` | Participante cursando módulos teóricos de la rama | JAC (acompañamiento) + Plataforma | Avance en plataforma; cuestionarios en curso |
| `aprobado_teoria` | Compuerta teórica superada + entregable de iniciativa entregado | RAI (aprueba) | Cuestionario ≥ umbral + ficha iniciativa borrador |
| `recaracterizado_RAI` | RAI rechazó ficha; participante en proceso de corrección | RAI (dueño) | Acta de rechazo con observaciones; plazo definido |
| `en_iniciativa` | Ficha aprobada, ruta de retos asignada, aún sin ejecutar reto | RAI (A) + JAC | Ficha activa en plataforma + RAI asignado |
| `en_retos` | Ejecutando retos activos con seguimiento RAI | RAI (A) + participante | Evidencias de avance por reto |
| `listo_para_fondo` | Todos los retos completados; en espera de convocatoria | RAI (A) + Nodo | Acta de resultados firmada RAI + aprobación Nodo |
| `escalado` | Iniciativa en alianza/fondo externo; seguimiento post-JOIN | Nodo + aliado externo | Convenio o acta de vinculación al fondo |

## Rutas de excepción

| Excepción | Condición de activación | Transición | Actor que decide |
|---|---|---|---|
| Refuerzo formativo | No cumple compuerta teórica (hasta 3 reintentos) | `en_formacion → en_formacion` | IA-1 (diagnóstico) + RAI (umbral) |
| Reintento de entregable | Ficha rechazada por RAI (evidencia insuficiente) | `aprobado_teoria → recaracterizado_RAI → en_iniciativa` | RAI |
| Reintento formativo profundo | Debilidades estructurales detectadas por RAI en ficha | `recaracterizado_RAI → en_formacion` | RAI (acta justificación) |
| Reintento de reto | Reto fallido; participante intenta de nuevo | `en_retos → en_retos` | RAI (máx. reintentos definido en Fase 0) |
| Recaracterización activa | Cambio de idea/iniciativa durante ejecución de retos | `en_retos → recaracterizado_RAI` | RAI + acta de justificación |
| Deferimiento presencial (dependencia externa) | **Excepción de continuidad general — no es un flujo propio de emprendimiento.** Aplica únicamente a S12 (Formación para el trabajo, Ctx C) cuando la práctica presencial se difiere por logística. Si el participante tiene S12 pendiente de completar, el lifecycle de emprendimiento queda en espera hasta que se completa la práctica de S12. Ver regla completa en `10_flujo_rama_formacion_trabajo.md`. | Lifecycle en pausa; se reactiva al completar práctica presencial de S12 | RAI registra dependencia en plataforma; Mesa Nodo decide contingencia si ciclo 2 de S12 también infactible |
| Inactividad | Sin avance ≥ 14 días en cualquier estado activo | AL-inactividad-01 → JAC contacta → RAI evalúa continuidad | JAC (alerta) + RAI (decisión) |

## Supuestos declarados

- **O5-EMP-01:** La disponibilidad de fondos o convocatorias activas para la transición `listo_para_fondo → escalado` requiere acuerdo formal con aliados (Cámara de Comercio, SENA, MinCIT) antes de Fase 1. Sin este acuerdo, la plataforma registra el estado pero la escalada no puede ejecutarse.

## Control de cambios

- **Archivo creado** como diagrama de ciclo de vida de iniciativas de emprendimiento (continuación de `09_flujo_rama_emprendimiento.md`).
- Estados derivados de `docs/JOIN preliminar.md` v2.4 §8 y `JOIN_MPC_estrategia_formativa.md` §5.3.
- Rutas de excepción explícitas: refuerzo, recaracterización, reintento, inactividad, deferimiento.
- Supuesto O5-EMP-01 declarado para disponibilidad de fondos externos.
- **Corrección:** fila "Deferimiento presencial" — referencia corregida de "S09" a "S12 (Formación para el trabajo, Ctx C)". Aclarado que es una excepción de continuidad general (dependencia externa de S12), no un flujo propio del lifecycle de emprendimiento. Alineado con `10_flujo_rama_formacion_trabajo.md` y `06_matriz_12_escenarios.md`.
