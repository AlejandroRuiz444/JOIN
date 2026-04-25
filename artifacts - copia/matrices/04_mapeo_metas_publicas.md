# Mapeo a metas públicas — JOIN

**Solución:** JOIN · Juntas Organizadas Integradas para Negocios
**Propósito:** cerrar la trazabilidad desde cada paso del flujo JOIN hasta las 3 metas públicas del reto de la Alcaldía 2026, según `INFORMACIONRETO.xlsx`.
**Ancla principal:** `docs/JOIN preliminar.md` v2.4 · §14 (Relación con metas públicas)
**Ancla secundaria:** `proyecto_final_trl3/01_identificacion_usuario_jac/perfil_jac_priorizado_vfinal.md` · §7 (Trazabilidad a metas M1/M2/M3)
**Fuente oficial de metas:** `input/datos/INFORMACIONRETO.xlsx` · Plan de Desarrollo Pereira 2024–2027

> **Disciplina TRL 3:** los indicadores y frecuencias aquí definidos son diseño conceptual. Los valores meta y las fuentes de datos se definirán con precisión en TRL 4+ con el Sistema de Información de la Alcaldía.

---

## 1. Las 3 metas públicas

| Código | Meta pública |
|---|---|
| **M1** | Capacitación a dignatarios en emprendimiento |
| **M2** | Acompañamiento a iniciativas empresariales y microempresas de organismos comunales |
| **M3** | Formación para el trabajo |

---

## 2. Cobertura por paso del procedimiento JOIN

| Paso | Actividad | M1 | M2 | M3 |
|---|---|---|---|---|
| 1 | Arranque del roadmap comunal | ● | ● | ● |
| 2 | Ingreso WhatsApp (onboarding y alfabetización digital) con IA-1 Tutor JAC | ● | — | ● |
| 3 | Perfilamiento inicial | ● | — | ● |
| 4 | Microlearning de alfabetización digital por WhatsApp | ● | — | ● |
| 5 | Monitoreo por dashboard JAC | ● | ● | ● |
| 6 | Regla de avance teórico (indicador compuerta) | ● | — | ● |
| 7 | Contexto A — virtual completo | ● | — | ● |
| 8 | Contexto B — híbrido | ● | — | ● |
| 9 | Contexto C — offline | ● | — | ● |
| 10 | Conformación de Iniciativa Comunal | — | ● | — |
| 11 | Doble ruta de continuidad | — | ● | — |
| 12 | Asignación de RAI + recaracterización | — | ● | — |
| 13 | Guía de retos y trazabilidad | — | ● | — |
| 14 | Salida a activación productiva | — | ● | — |
| 15 | Gobernanza dual de seguimiento (JAC + RAI) | ● | ● | ● |

Leyenda: ● contribuye directamente · — no aplica en este paso.

---

## 3. Indicadores reportables al Concejo

| Meta | Indicador | Fuente en el sistema JOIN | Frecuencia |
|---|---|---|---|
| M1 | Dignatarios con módulo administrativo aprobado | `ProgresoModulo.estado = aprobado` + `participante.cargo ≠ null` | Mensual |
| M1 | Dignatarios con certificación completa | `estado = certificado_*` | Trimestral |
| M1 | % de JAC con al menos 1 dignatario formado | agregado por JAC | Trimestral |
| M2 | Iniciativas comunales conformadas | `IniciativaComunal.estado = activa` | Mensual |
| M2 | Emprendimientos con RAI asignado | `Emprendimiento.rai_id ≠ null` | Mensual |
| M2 | Emprendimientos aprobados para salida | `estado_operacion = graduado` | Trimestral |
| M2 | Expedientes radicados a fondos | eventos `ExpedienteListoParaRevision` firmados | Mensual |
| M3 | Participantes formados en oficios | módulos eje `formacion_trabajo` aprobados | Mensual |
| M3 | Oficios priorizados por comuna | agregado perfiles + distribución territorial | Semestral |
| M3 | Conversión oficio → iniciativa productiva | cruce módulo_oficio × iniciativa_sector | Trimestral |

> **Supuesto S-01:** los nombres de entidades del sistema (`ProgresoModulo`, `IniciativaComunal`, `Emprendimiento`, `ExpedienteListoParaRevision`) corresponden al modelo de datos conceptual definido en `docs/MODELO_DE_DATOS.md`. Su implementación técnica se concreta en TRL 4+.

---

## 4. Panel ejecutivo sugerido para Concejo

> ⚠️ **DATOS ILUSTRATIVOS — NO OFICIALES**
> Las cifras de este panel son ejemplos de visualización. No representan resultados reales del piloto. Su propósito es mostrar el formato de reporte al Concejo en TRL 3.

```
┌──────────────────────────────────────────────────────────────┐
│  JOIN · Reporte al Concejo                                  │
│  Período: Q2 · 2026  [EJEMPLO ILUSTRATIVO]                  │
├──────────────────────────────────────────────────────────────┤
│  META M1 · Capacitación dignatarios en emprendimiento        │
│     Dignatarios formados      184 / 200 (meta período)      │
│     JAC con al menos 1        58 / 80 (meta período)         │
│                                                              │
│  META M2 · Acompañamiento a iniciativas comunales            │
│     Iniciativas conformadas   32                             │
│     Emprendimientos en Ruta 2 22                             │
│     Graduados a salida        6                              │
│     Expedientes radicados     4                              │
│                                                              │
│  META M3 · Formación para el trabajo                         │
│     Participantes formados    311                            │
│     Oficios más activos       Alimentos, Confección, Agro    │
│     Conversión a iniciativa   N/D (por validar en piloto)    │
├──────────────────────────────────────────────────────────────┤
│  DISTRIBUCIÓN TERRITORIAL                                    │
│   Comunas con mayor avance    Centro, Cuba, Villa Santana    │
│   Comunas en seguimiento      Cerritos, Corregimientos       │
├──────────────────────────────────────────────────────────────┤
│  [ Exportar PDF oficial ] [ Ver detalle por comuna ]         │
│  NOTA: Panel de diseño conceptual. Datos no reales.          │
└──────────────────────────────────────────────────────────────┘
```

---

## Control de cambios

- **Ancla corregida:** actualizada a `docs/JOIN preliminar.md` v2.4 §14 y perfil JAC vfinal §7.
- **Terminología unificada:** "tutor asignado" → "RAI asignado" en §3; campo `tutor_id` → `rai_id` en indicador M2.
- **Título normalizado:** encabezado y anclas alineados a JOIN.
- **Panel ilustrativo marcado explícitamente:** añadido bloque de advertencia "DATOS ILUSTRATIVOS — NO OFICIALES" antes del panel en §4 y nota al pie del panel.
- **Supuesto S-01 declarado:** referencia al modelo de datos conceptual marcada como supuesto de TRL 4+.
- **Nota TRL 3 añadida** en encabezado para explicitar nivel de madurez de los indicadores y frecuencias.
