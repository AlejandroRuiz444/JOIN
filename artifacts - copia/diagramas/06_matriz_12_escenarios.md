# Matriz de 12 Escenarios Funcionales — JOIN

**Solución:** JOIN · Juntas Organizadas Integradas para Negocios
**Versión:** 1.0 TRL 3
**Estado:** EN_REVISIÓN
**Ancla principal:** `docs/JOIN preliminar.md` v2.4 · §5 (Arquitectura), §5.1 (Ruta de Valor Comunal)
**Ancla pedagógica:** `proyecto_final_trl3/05_estrategia_formacion/JOIN_MPC_estrategia_formativa.md` · §5 y §6
**Ancla arquitectura:** `proyecto_final_trl3/03_arquitectura_funcional/arquitectura_funcional_v1.md` · §N

> **Disciplina TRL 3:** matriz de diseño conceptual. Los umbrales, canales y SLAs son propuestos y defendibles; se calibran con actores institucionales en Fase 0.

---

## 1. Principio rector

Las 4 ramas × 3 contextos producen **12 escenarios funcionales** que deben cubrirse con equivalencia de alcance y calidad. El medio cambia; el estándar de certificación y la compuerta teórica no cambian.

**Regla de no degradación (MPC §6.4):** el participante de Contexto C obtiene el mismo certificado que el de Contexto A, con el mismo valor institucional.

---

## 2. Clarificación de Ramas

| Rama | Naturaleza | Canal principal | Presencialidad |
|---|---|---|---|
| Alfabetización digital | Habilitadora y transversal. Primera en activarse; acompaña todo el proceso | WhatsApp conversacional (IA-1) | No (JAC da apoyo logístico puntual en C) |
| Administrativa | Fortalecimiento organizativo JAC (Ley 743/2002; Ley 2166/2021) | PWA plataforma | No en A; Sí en B y C (práctica grupal) |
| Emprendimiento | Formulación, asociatividad, comercialización, escalamiento | PWA plataforma + IA-3 | No en A; Sí en B y C (taller de iniciativa) |
| Formación para el trabajo | Oficios con demanda local — habilidades productivas prácticas | PWA plataforma + práctica presencial CAFES/SENA | **Sí OBLIGATORIO en los 3 contextos** |

---

## 3. Matriz completa — 12 escenarios

| ID | Rama | Ctx | Canal de entrega | Tipo de evaluación | Compuerta teórica (regla) | Presencialidad | Regla especial Contexto C | Evidencia trazable | Actor responsable principal | Salida esperada |
|---|---|---|---|---|---|---|---|---|---|---|
| **S01** | Alfa digital | A | WhatsApp conversacional diario (IA-1 Tutor JAC) | Cuestionario digital en PWA | Umbral parametrizable por RAI; hasta 3 reintentos sin penalización | No | — | Respuestas digitales en plataforma; tasa de completitud por módulo | JAC (A) + Plataforma | Competencias digitales básicas para navegar PWA; participante habilitado para las demás ramas |
| **S02** | Alfa digital | B | WhatsApp conversacional (IA-1) + apoyo puntual JAC | Cuestionario digital en PWA | Igual que S01 | No | — | Respuestas digitales + registro de apoyo JAC si aplica | JAC (A) + Plataforma | Igual que S01 |
| **S03** | Alfa digital | C | WhatsApp en ventanas de señal + apoyo presencial JAC como mediador | Cuestionario físico (papel) → OCR; o digital en ventanas | Umbral RAI; si OCR score < 0.85 → validación manual RAI obligatoria | No (JAC como puente, no práctica formal de oficio) | JAC fotocopia/escanea cuestionario y envía por WhatsApp; plataforma procesa OCR; si falla, RAI valida manualmente | Cuestionario escaneado + score OCR + validación RAI | JAC (A) + Plataforma | Igual que S01; acceso a otras ramas en ventanas de conectividad |
| **S04** | Administrativa | A | PWA (plataforma online) | Cuestionario digital + entregable organizativo aplicado (acta modelo, reglamento, presupuesto) | Umbral RAI por módulo; hasta 3 reintentos | No | — | Cuestionario digital + entregable en plataforma + firma digital RAI | RAI (A) + Plataforma | Certificación rama administrativa Contexto A |
| **S05** | Administrativa | B | PWA (teoría) + sesión práctica presencial en sede aliada | Cuestionario digital (teoría) + evaluación participación práctica grupal | Umbral teoría RAI + grupo mínimo viable conformado por JAC | Sí — sesión práctica en sede aliada (CAFES / JAC) | — | Cuestionario digital + acta sesión presencial firmada RAI | JAC (movilización) + RAI (A) | Certificación rama administrativa Contexto B |
| **S06** | Administrativa | C | Descarga offline + cuestionario físico (OCR) + práctica presencial por movilización JAC | Cuestionario físico (OCR) + evaluación práctica grupal | Umbral RAI; validación manual si OCR < 0.85; grupo mínimo | Sí — movilización gestionada por JAC (alerta AL-mob-01) | JAC gestiona descarga en ventana de señal; cuestionario físico + OCR; movilización por AL-mob-01 | Cuestionario escaneado + acta práctica firmada RAI | JAC (A) + RAI | Certificación rama administrativa Contexto C |
| **S07** | Emprendimiento | A | PWA online + IA-3 asistida en caracterización | Cuestionario digital + entregable de iniciativa (propuesta de valor, costeo, modelo de negocio) | Umbral RAI; hasta 3 reintentos | No | — | Cuestionario digital + ficha de iniciativa + entregables en plataforma | RAI (A) + IA-3 | Iniciativa caracterizada con ficha activa y ruta de retos asignada |
| **S08** | Emprendimiento | B | PWA (teoría) + taller presencial de iniciativa en sede aliada | Cuestionario digital + evaluación taller grupal | Umbral teoría RAI + grupo mínimo viable | Sí — taller de formulación de iniciativa en sede aliada | — | Cuestionario digital + acta taller + ficha iniciativa actualizada | JAC (movilización) + RAI (A) | Iniciativa caracterizada Contexto B con práctica grupal |
| **S09** | Emprendimiento | C | Descarga offline + cuestionario físico + IA-3 en ventanas | Cuestionario físico (OCR) + entregable iniciativa | Umbral RAI + validación manual; grupo mínimo | Sí — taller cuando movilización factible (AL-mob-01) | JAC como puente; taller presencial cuando grupo mínimo confirmado; cuestionario escaneado | Cuestionario escaneado + ficha iniciativa + acta taller | JAC (A) + RAI | Iniciativa caracterizada Contexto C |
| **S10** | Formación trabajo | A | PWA online (teoría de oficio) + práctica presencial en taller CAFES/SENA | Cuestionario digital (teoría) + evaluación práctica presencial por instructor | Umbral teoría RAI; cumplida → habilita práctica OBLIGATORIA | **Sí OBLIGATORIO** — oficio requiere práctica presencial en todo contexto | — | Cuestionario digital + evidencia práctica firmada RAI/instructor | RAI (A) + JAC (agenda) + CAFES/SENA (instructor) | Certificado de oficio Contexto A con práctica completada |
| **S11** | Formación trabajo | B | PWA (teoría) + práctica presencial organizada en sede CAFES/SENA | Cuestionario digital + evaluación presencial por instructor | Umbral teoría + grupo mínimo viable conformado por JAC | **Sí OBLIGATORIO** | — | Cuestionario digital + acta práctica + certificado CAFES/SENA | JAC (movilización) + RAI (A) + CAFES/SENA (instructor) | Certificado de oficio Contexto B |
| **S12** | Formación trabajo | C | Descarga offline (teoría) + cuestionario físico + práctica presencial por movilización JAC | Cuestionario físico (OCR) + evaluación presencial instructor | Umbral RAI + validación manual; cumplida → práctica OBLIGATORIA | **Sí OBLIGATORIO** — con regla de diferimiento Ctx C | Movilización por JAC (AL-mob-01). Diferible máx. 1 ciclo si logística no factible. Si en ciclo 2 tampoco factible → Mesa Nodo decide contingencia | Cuestionario escaneado + acta práctica + certificado CAFES/SENA | JAC (A) + RAI + CAFES/SENA (instructor) | Certificado de oficio Contexto C — equivalente a S10 y S11 |

---

## 4. Resumen de presencialidad por rama y contexto

| Rama \ Contexto | A | B | C |
|---|---|---|---|
| Alfabetización digital | No | No | No (apoyo JAC puntual) |
| Administrativa | No | Sí | Sí |
| Emprendimiento | No | Sí | Sí |
| Formación para el trabajo | **Sí OBLIGATORIO** | **Sí OBLIGATORIO** | **Sí OBLIGATORIO** |

> **Regla de diferimiento (solo S12):** en Contexto C, la práctica presencial de Formación para el trabajo puede diferirse máximo 1 ciclo si la movilización no es logísticamente factible. En el segundo ciclo, si persiste la imposibilidad, la Mesa del Nodo decide la ruta de contingencia. Esta regla no aplica a otras ramas ni a otros contextos.

---

## 5. Compuertas comunes a todos los escenarios

1. **Consentimiento Ley 1581/2012** — previo a cualquier persistencia de dato (Paso 2).
2. **Perfilamiento A/B/C** — determina canal y ruta antes del inicio de cualquier rama (Paso 3).
3. **Umbral de aprobación teórica** — definido por el RAI por módulo; hasta 3 reintentos sin penalización; en Contexto C con validación manual si OCR < 0.85 (Paso 9).
4. **Grupo mínimo viable** — condición para activar movilización y práctica grupal en B y C (Paso 11).
5. **Firma RAI** — cierre de compuerta teórica, validación de evidencia, aprobación de salida (Pasos 9, 13, 14).

---

## 6. Alertas operativas vinculadas

| Alerta | Escenario(s) activador(es) | Dueño | Fuente |
|---|---|---|---|
| AL-mob-01 (movilización pendiente) | S05, S06, S08, S09, S11, S12 | JAC | `artifacts/matrices/03_alertas_continuidad.md` |
| AL-ocr-01 (OCR bajo umbral) | S03, S06, S09, S12 | RAI | `artifacts/matrices/03_alertas_continuidad.md` |
| AL-refuerzo-01 (compuerta no cumplida) | Todos | JAC + RAI | `artifacts/matrices/02_indicadores_formacion_teorica.md` |
| AL-inactividad-01 (sin avance >14 días) | Todos | JAC | `artifacts/matrices/03_alertas_continuidad.md` |
| AL-carga-RAI (>10 emprendimientos) | S07, S08, S09, S10, S11, S12 | Nodo | `artifacts/matrices/03_alertas_continuidad.md` AL-10 |

---

## Control de cambios

- **Archivo creado** para formalizar en documento autónomo los 12 escenarios funcionales del sistema JOIN.
- **Ancla pedagógica:** `JOIN_MPC_estrategia_formativa.md` §5 y §6 — fuente normativa de las 4 ramas y los 3 contextos.
- **Regla de diferimiento S12** declarada explícitamente como mecanismo de no-degradación en Contexto C para formación para el trabajo.
- Referenciado desde `arquitectura_funcional_v1.md` §N como complemento al documento principal de O5.
