# Diagramas — JOIN · Juntas Organizadas Integradas para Negocios

Carpeta con los diagramas TRL 3 que sustentan la arquitectura funcional de JOIN. Todos los diagramas usan **Mermaid** (renderizable en GitHub) y están anclados a `docs/JOIN preliminar.md` v2.4.

## Diagramas disponibles

| # | Archivo | Contenido | Ancla |
|---|---|---|---|
| 01 | [`01_contexto_C4_L1.md`](01_contexto_C4_L1.md) | Sistema visto desde afuera: actores, sistemas externos, fronteras | C4 Nivel 1 · JOIN preliminar §5.2 |
| 02 | [`02_contenedores_C4_L2.md`](02_contenedores_C4_L2.md) | Contenedores desplegables, protocolos, ADR-01, decisiones de arquitectura | C4 Nivel 2 · ADR-01 |
| 03 | [`03_flujo_15_pasos.md`](03_flujo_15_pasos.md) | Flujo end-to-end con swimlane, decisiones y estados del participante (Pasos 1–15) | JOIN preliminar §5 · Pasos 1–15 |
| 04 | [`04_gobernanza_dual.md`](04_gobernanza_dual.md) | Separación de dominios JAC vs RAI, matriz RACI, reglas operativas | JOIN preliminar §6 · Gobernanza |
| 05 | [`05_flujo_funcional_o5_abc.md`](05_flujo_funcional_o5_abc.md) | Flujo consolidado de visión: 4 ramas × 3 contextos con subgrafos y gobernanza dual | JOIN preliminar §5 · O5 |
| 06 | [`06_matriz_12_escenarios.md`](06_matriz_12_escenarios.md) | Matriz completa S01–S12: canal, evaluación, compuerta, presencialidad, actor, salida | JOIN preliminar §5 · MPC §5–6 |
| 07 | [`07_flujo_rama_alfabetizacion.md`](07_flujo_rama_alfabetizacion.md) | Flujo funcional detallado: Rama Alfabetización Digital — S01 / S02 / S03 | MPC §5.1 |
| 08 | [`08_flujo_rama_administrativa.md`](08_flujo_rama_administrativa.md) | Flujo funcional detallado: Rama Administrativa — S04 / S05 / S06 | MPC §5.2 |
| 09 | [`09_flujo_rama_emprendimiento.md`](09_flujo_rama_emprendimiento.md) | Flujo funcional detallado: Rama Emprendimiento — S07 / S08 / S09 | MPC §5.3 |
| 10 | [`10_flujo_rama_formacion_trabajo.md`](10_flujo_rama_formacion_trabajo.md) | Flujo funcional detallado: Rama Formación para el Trabajo — S10 / S11 / S12 | MPC §5.4 |
| 11 | [`11_lifecycle_emprendimiento.md`](11_lifecycle_emprendimiento.md) | Diagrama de estados: ciclo de vida de iniciativa `en_formacion → escalado` | JOIN preliminar §8 · MPC §5.3 |
| 12 | [`12_gobernanza_eventos.md`](12_gobernanza_eventos.md) | Gobernanza por eventos: alerta → dueño → SLA → escalamiento → cierre con evidencia | JOIN preliminar §6 · alertas 03 |

## Organización de los diagramas

Los diagramas 01–04 cubren la arquitectura sistémica (C4, flujo general, gobernanza).
Los diagramas 05–12 cubren la arquitectura formativa (4 ramas × 3 contextos = 12 escenarios).

```
01-04  →  Arquitectura sistémica (C4, flujo 15 pasos, gobernanza)
05     →  Vista consolidada: 4 ramas × 3 contextos
06     →  Matriz de 12 escenarios
07-10  →  Flujos detallados por rama (S01–S12)
11     →  Ciclo de vida de iniciativa de emprendimiento
12     →  Gobernanza operativa por eventos
```

## Convenciones

- **Mermaid** para todo — renderizable directamente en GitHub y en herramientas de presentación compatibles.
- **Sin emojis** en los diagramas — requisito de plantilla UTP INNOVA.
- **Referencias cruzadas** apuntan al número de escenario (S01–S12) o sección de JOIN preliminar v2.4.
- **TRL 3:** todos los flujos son conceptuales verificables — parámetros se calibran con CAFES, SENA y Asojuntas en Fase 0.

## Control de cambios

- **Archivo reescrito** desde "Pereira Comunal 360°" a JOIN · juntas Organizadas Integradas para Negocios.
- Ancla actualizada de `PROCEDIMIENTO_FORMACION_DETALLADO.md` v2.1 a `docs/JOIN preliminar.md` v2.4.
- Diagramas 05–12 creados en esta sesión como cierre arquitectónico O5 TRL 3.
