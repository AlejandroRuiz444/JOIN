# README — Ajustes de normalización JOIN

**Fecha de ajuste:** 20 de abril de 2026
**Versión:** 1.0
**Responsable:** Equipo INTEGRADAV — revisión editorial y normalización TRL 3
**Ancla principal:** `docs/JOIN preliminar.md` v2.4
**Ancla secundaria:** `proyecto_final_trl3/01_identificacion_usuario_jac/perfil_jac_priorizado_vfinal.md`

---

## 1. Propósito de este documento

Registrar de forma trazable los problemas detectados, los cambios aplicados y los riesgos residuales de los 4 archivos de la carpeta `artifacts/matrices/`, tras la auditoría de coherencia con la solución JOIN y el perfil JAC final (vfinal).

---

## 2. Problemas detectados (antes de los ajustes)

| # | Problema | Archivos afectados | Severidad |
|---|---|---|---|
| P-01 | Ancla principal rota: todos los archivos referenciaban `PROCEDIMIENTO_FORMACION_DETALLADO.md` v2.1, archivo que ya no existe en el repositorio | 01, 02, 03, 04 | Alta |
| P-02 | Nomenclatura desalineada: "Tutor CAFES" y "Orientador" usados indistintamente, sin correspondencia con la convención oficial "RAI (Rol de Acompañamiento Institucional)" del marco maestro | 01, 02, 03 |Alta |
| P-03 | Título de proyecto inconsistente: encabezados decían "Pereira Comunal 360°" en lugar del nombre oficial del sistema "JOIN" | 01, 02, 03, 04 | Media |
| P-04 | Supuestos no declarados: afirmaciones sobre convenios institucionales (operadores telecom, CAFES, SENA, Asojuntas) presentadas como hechos sin acción de validación | 01, 03 | Alta |
| P-05 | Panel ilustrativo sin advertencia: §4 de `04_mapeo_metas_publicas.md` presentaba cifras de ejemplo sin dejar claro que son ilustrativas y no oficiales | 04 | Alta |
| P-06 | Tono de implementación garantizada: varios riesgos y métricas redactados como si el sistema ya existiera, violando disciplina TRL 3 | 02, 04 | Media |
| P-07 | Sección de tutoría mal nombrada: `01_riesgos_por_escenario.md` §6 se llamaba "Riesgos del proceso de tutoría (Pasos 12–14)", referenciando pasos del procedimiento ya no vinculado | 01 | Baja |

---

## 3. Cambios aplicados por archivo

### 01_riesgos_por_escenario.md

- Encabezado reemplazado: "Pereira Comunal 360°" → "JOIN" con ancla válida a `docs/JOIN preliminar.md` v2.4 §5/§7/§13 y perfil JAC vfinal §7/§8.
- "Tutor CAFES" → RAI en R-T-05, R-TU-01, R-TU-02, R-TU-03.
- "tutor IA" → IA-1 Tutor JAC en R-T-04 y R-A-01.
- "orientadores" → RAI en R-A-04.
- "coordinador CAFES" → coordinador del Nodo Cuádruple Hélice en R-TU-03.
- Sección §6 renombrada a "Riesgos del proceso de acompañamiento RAI (Fases C–D del journey)".
- Supuestos S-01 a S-06 declarados en R-T-06, R-T-07, R-T-08, R-A-03, R-B-01, R-EI-01.
- Nota TRL 3 añadida al encabezado.

### 02_indicadores_formacion_teorica.md

- Encabezado reemplazado con ancla válida a `docs/JOIN preliminar.md` v2.4 §6.2 y §7, y perfil JAC vfinal §4/§6.4.
- "Responsable pedagógico: orientador/educador" → RAI.
- §3 tabla: "Contra clave del orientador" → RAI; "IA + orientador" → "IA + RAI"; "Orientador" → RAI.
- §4 flowchart: "Escalamiento al orientador" → RAI; "¿Orientador autoriza reintento extra?" → RAI.
- §5 métrica: "Discrepancia IA vs orientador" → "Discrepancia IA vs RAI".
- §6: "orientadores revisan" → "RAI revisa" en las tres periodicidades.
- Supuesto S-01 declarado en §5 + nota TRL 3 en encabezado.

### 03_alertas_continuidad.md

- Encabezado reemplazado con ancla válida a `docs/JOIN preliminar.md` v2.4 §9, y perfil JAC vfinal §6.5/§6.6.
- "Tutor CAFES" → RAI en AL-06, AL-07, AL-08, AL-11, AL-12, AL-15.
- AL-10 renombrada: "Tutor sobrecargado" → "RAI con carga excesiva".
- Tabla de notificaciones §4: "Tutor CAFES" y "Orientador" → RAI.
- Supuestos declarados en AL-05 (cupos CAFES/SENA) y AL-10 (umbral de carga).
- Nota de supuesto institucional añadida al §4 (canales de notificación).
- Ley 1712/2014 referenciada en §3 para justificar retención de alertas.

### 04_mapeo_metas_publicas.md

- Encabezado reemplazado con ancla válida a `docs/JOIN preliminar.md` v2.4 §14, y perfil JAC vfinal §7.
- §3: "Emprendimientos con tutor asignado" → "Emprendimientos con RAI asignado"; campo `tutor_id` → `rai_id`.
- §4: añadido bloque de advertencia explícita "DATOS ILUSTRATIVOS — NO OFICIALES" antes del panel y nota al pie dentro del panel.
- Supuesto S-01 declarado para el modelo de datos conceptual.
- Nota TRL 3 añadida al encabezado.

---

## 4. Riesgos residuales

| # | Riesgo residual | Archivo | Acción recomendada |
|---|---|---|---|
| RR-01 | Los supuestos declarados (S-01 a S-06 en `01`; S-01 en `02` y `04`) aún necesitan validación formal antes de TRL 4+ | 01, 02, 04 | Verificar con Secretaría de Desarrollo Económico en Fase 0 del piloto |
| RR-02 | Los módulos de oficios en `02` (M-OF-01 a M-OF-05) asumen disponibilidad de SENA/CAFES como proveedor de contenidos sin acuerdo firmado | 02 | Incluir en convenio operativo de Fase 0 |
| RR-03 | Los umbrales de la matriz P×I en `01` no han sido validados por el Nodo Cuádruple Hélice ni por Asojuntas | 01 | Validar en primera sesión del Nodo (Fase 0) |
| RR-04 | Las frecuencias de reporte al Concejo en `04` §3 dependen de la disponibilidad del Sistema de Información de la Alcaldía (TRL 4+) | 04 | Declarar explícitamente como metas de diseño en la propuesta final |
| RR-05 | El umbral de carga del RAI (AL-10) está marcado como "config." sin valor definido; podría interpretarse como vacío de diseño | 03 | Proponer rango orientativo (ej. máximo 8 emprendimientos por RAI) en TRL 3 para hacerlo defendible |

---

## 5. Estado de coherencia post-ajuste

| Documento | Alineado con marco maestro | Terminología JOIN | Supuestos declarados | TRL 3 respetado |
|---|---|---|---|---|
| 01_riesgos_por_escenario.md | ✅ | ✅ | ✅ | ✅ |
| 02_indicadores_formacion_teorica.md | ✅ | ✅ | ✅ | ✅ |
| 03_alertas_continuidad.md | ✅ | ✅ | ✅ | ✅ |
| 04_mapeo_metas_publicas.md | ✅ | ✅ | ✅ | ✅ |
