# Carpeta de Artefactos TRL 3 — JOIN

**Solución:** JOIN · Juntas Organizadas Integradas para Negocios
**Marco maestro:** `docs/JOIN preliminar.md` v2.4
**Equipo:** INTEGRADAV · Reto Alcaldía de Pereira 2026 · CIDT–UTP

Esta carpeta centraliza todas las evidencias verificables que sustentan el nivel TRL 3 de JOIN. Cada artefacto apunta a un objetivo específico del paquete de entregables y a la fuente de verdad que lo valida.

---

## Estructura de subcarpetas

| Carpeta | Contenido |
|---|---|
| `diagramas/` | Arquitectura funcional, mapas C4, flujo operativo, gobernanza dual |
| `mockups/` | Prototipos conceptuales de interfaz: WhatsApp, cuestionario físico, dashboards, flujo experiencia y guías de handoff |
| `matrices/` | Perfil JAC, riesgos, indicadores, alertas, mapeo de metas públicas |
| `prototipo_ia1/` | Prototipo funcional de IA-1 Tutor JAC (LangGraph + prompt + casos de prueba) |
| `_borradores_pre_trl3/` | Documentos en etapa temprana no alineados aún; conservados sin eliminar |

---

## Estado de artefactos

> Sistema de estados: **VALIDADO** · **EN_REVISIÓN** · **BORRADOR**

### Diagramas

| Archivo | Estado | Objetivo TRL3 | Fuente de verdad |
|---|---|---|---|
| `diagramas/01_contexto_C4_L1.md` | VALIDADO | O5 · Arquitectura funcional | `docs/JOIN preliminar.md` v2.4 §5 |
| `diagramas/02_contenedores_C4_L2.md` | VALIDADO | O5 · Arquitectura funcional | `docs/JOIN preliminar.md` v2.4 §5 |
| `diagramas/03_flujo_15_pasos.md` | VALIDADO | O3 y O4 · Flujo operativo | `docs/JOIN preliminar.md` v2.4 §7 |
| `diagramas/04_gobernanza_dual.md` | VALIDADO | O3 · Modelo de implementación | `docs/JOIN preliminar.md` v2.4 §9 |

### Mockups

| Archivo | Estado | Objetivo TRL3 | Fuente de verdad |
|---|---|---|---|
| `mockups/01_whatsapp_pasos_2_a_4.md` | VALIDADO | O6 · Prototipo conceptual | `docs/JOIN preliminar.md` v2.4 §7 |
| `mockups/02_cuestionario_fisico_escenario_C.md` | VALIDADO | O6 · Prototipo conceptual | `docs/JOIN preliminar.md` v2.4 §7.5 |
| `mockups/03_dashboard_JAC.md` | VALIDADO | O6 · Prototipo conceptual | `docs/JOIN preliminar.md` v2.4 §9 |
| `mockups/04_dashboard_tutor_CAFES.md` | VALIDADO | O6 · Prototipo conceptual | `docs/JOIN preliminar.md` v2.4 §9 |
| `mockups/05_flujo_experiencia_usuario_JOIN.md` | VALIDADO | O6 · Prototipo conceptual | `proyecto_final_trl3/03_arquitectura_funcional/arquitectura_funcional_v1.md` y `docs/JOIN preliminar.md` v2.4 |
| `mockups/06_guia_handoff_figma_andres.md` | EN_REVISIÓN | O6 · Guía operativa de diseño | `proyecto_final_trl3/03_arquitectura_funcional/arquitectura_funcional_v1.md`, `docs/GLOSARIO.md` y `mockups/05_flujo_experiencia_usuario_JOIN.md` |

### Matrices

| Archivo | Estado | Objetivo TRL3 | Fuente de verdad |
|---|---|---|---|
| `matrices/01_riesgos_por_escenario.md` | VALIDADO | O3 · Modelo de implementación | `docs/JOIN preliminar.md` v2.4 §13 |
| `matrices/02_indicadores_formacion_teorica.md` | VALIDADO | O4 · Estrategia de formación | `docs/JOIN preliminar.md` v2.4 §6.2, §7 |
| `matrices/03_alertas_continuidad.md` | VALIDADO | O3 · Modelo de implementación | `docs/JOIN preliminar.md` v2.4 §9 |
| `matrices/04_mapeo_metas_publicas.md` | VALIDADO | O1/O3 · Trazabilidad pública | `docs/JOIN preliminar.md` v2.4 §14 |
| `matrices/README_ajustes_join.md` | VALIDADO | Transversal | — (documento de control interno) |

### Prototipo IA-1

| Archivo | Estado | Objetivo TRL3 | Fuente de verdad |
|---|---|---|---|
| `prototipo_ia1/01_system_prompt.md` | VALIDADO | O5/O6 · Arquitectura IA-1 | `docs/JOIN preliminar.md` v2.4 §5.3 y `docs/CONTRATOS_SERVICIOS_IA.md` |
| `prototipo_ia1/02_grafo_conversacion.md` | EN_REVISIÓN | O5/O6 · Arquitectura IA-1 | `docs/CONTRATOS_SERVICIOS_IA.md` |
| `prototipo_ia1/03_casos_prueba.md` | EN_REVISIÓN | O5/O6 · Validación IA-1 | `docs/CONTRATOS_SERVICIOS_IA.md` |
| `prototipo_ia1/04_herramientas.md` | EN_REVISIÓN | O5/O6 · Contratos IA-1 | `docs/CONTRATOS_SERVICIOS_IA.md` |

---

## Relación con los 7 objetivos de arquitectura (O1–O7)

| Objetivo | Artefactos que lo sustentan |
|---|---|
| **O1** Perfil JAC | `matrices/04_mapeo_metas_publicas.md`, `perfil_jac_priorizado_vfinal.md` |
| **O2** Desafío de la solución | `docs/problem_analysis.md` |
| **O3** Modelo de implementación | `diagramas/03*`, `diagramas/04*`, `matrices/01*`, `matrices/03*`, `matrices/04*` |
| **O4** Estrategia de formación | `matrices/02_indicadores_formacion_teorica.md`, `diagramas/03*` |
| **O5** Arquitectura funcional | `diagramas/01*`, `diagramas/02*`, `prototipo_ia1/`, `docs/MODELO_DE_DATOS.md`, `docs/CONTRATOS_SERVICIOS_IA.md`, `proyecto_final_trl3/03_arquitectura_funcional/arquitectura_funcional_v1.md` |
| **O6** Prototipo conceptual | `mockups/01*`, `mockups/02*`, `mockups/03*`, `mockups/04*`, `mockups/05*` |
| **O7** Sostenibilidad básica | `proyecto_final_trl3/07_sostenibilidad_basica/`, `matrices/01*`, `matrices/04*` |

---

## Reglas de uso

1. Todo artefacto visual o matriz clave guardado aquí debe referenciarse desde el documento que lo usa.
2. Cualquier artefacto **BORRADOR** se mueve a `_borradores_pre_trl3/` sin eliminar.
3. Un artefacto pasa a **VALIDADO** solo cuando el equipo completa la revisión contra la fuente de verdad indicada.
4. Anclas rotas o referencias a archivos inexistentes se corrigen inmediatamente al detectarse.

---

## Control de cambios

- Archivo creado de nuevo con estructura completa de estado documental y trazabilidad a O1–O7.
- Añadida tabla de estado (VALIDADO/EN_REVISIÓN/BORRADOR) para todos los artefactos.
- Añadida relación explícita entre artefactos y los 7 objetivos del paquete de entregables.
- Creada referencia a carpeta `_borradores_pre_trl3/` para documentos en etapa temprana.
- Título normalizado a JOIN; eliminada descripción genérica anterior.
- **Marco maestro actualizado** en encabezado y todas las tablas de fuente de verdad: versión anterior (PROPUESTA v2.3) → `docs/JOIN preliminar.md` v2.4.
- **O-numeración corregida:** diagramas y mockups reasignados a O-números correctos según `planning/deliverables.md` (O3=modelo, O4=formación, O5=arquitectura, O6=prototipo).
- **Mockup 05 añadido** a la tabla de mockups (flujo experiencia usuario JOIN, completamente reescrito y alineado con O5).
- **Mockup 06 añadido** a la tabla de mockups (guía única de handoff Figma para ejecución por módulos y roles, alineada con O5 + glosario).
- **Estados actualizados** a VALIDADO para todos los artefactos revisados en esta ronda de normalización.
