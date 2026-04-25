# Matriz de riesgos por escenario — JOIN

**Solución:** JOIN · Juntas Organizadas Integradas para Negocios
**Versión:** 1.1 TRL 3
**Ancla principal:** `docs/JOIN preliminar.md` v2.4 · §5 (Arquitectura), §7 (Formación), §13 (Viabilidad)
**Ancla secundaria:** `proyecto_final_trl3/01_identificacion_usuario_jac/perfil_jac_priorizado_vfinal.md` · §7 y §8
**Método:** probabilidad × impacto (escala 1–5) → nivel (Bajo/Medio/Alto/Crítico)
**Responsable general del seguimiento:** coordinación del Nodo Cuádruple Hélice

> **Disciplina TRL 3:** esta matriz describe riesgos de diseño conceptual y piloto. Las mitigaciones son mecanismos propuestos, no medidas implementadas. Los supuestos sin verificar se indican explícitamente.

---

## 1. Escala

| Valor | Probabilidad | Impacto |
|---|---|---|
| 1 | Muy baja | Insignificante |
| 2 | Baja | Menor |
| 3 | Media | Moderado |
| 4 | Alta | Mayor |
| 5 | Muy alta | Crítico |

Nivel = P × I → Bajo 1–5 · Medio 6–10 · Alto 11–17 · Crítico 18–25

---

## 2. Riesgos transversales

| ID | Riesgo | P | I | P×I | Nivel | Mitigación |
|---|---|---|---|---|---|---|
| R-T-01 | Baja adopción del canal WhatsApp en líderes JAC mayores | 3 | 4 | 12 | Alto | Onboarding presencial asistido + plantilla de ingreso rápido |
| R-T-02 | Fuga de datos personales de participantes | 2 | 5 | 10 | Medio | Cifrado en reposo + auditoría + política Ley 1581/2012 |
| R-T-03 | Saturación del proveedor LLM / costo descontrolado | 3 | 3 | 9 | Medio | Capa de abstracción + límite de tokens por sesión + caché de respuestas frecuentes |
| R-T-04 | Sesgo de IA-1 Tutor JAC al perfilar (exclusión involuntaria) | 3 | 4 | 12 | Alto | Pruebas con muestras diversas + revisión humana semanal por RAI + botón "hablar con persona" |
| R-T-05 | Solapamiento de roles JAC vs RAI (Rol de Acompañamiento Institucional) | 3 | 3 | 9 | Medio | Matriz RACI (`artifacts/diagramas/04_gobernanza_dual.md`) + capacitación inicial obligatoria |
| R-T-06 | Falta de contenidos en oficios demandados por comunas | 4 | 3 | 12 | Alto | Convenio con SENA para reutilizar biblioteca + curaduría UTP — **Supuesto S-01:** disponibilidad confirmada mediante acuerdo operativo en Fase 0 |
| R-T-07 | Cambio político que suspende el programa | 3 | 5 | 15 | Alto | Convenio multianual + respaldo UTP / privados como sostenibilidad — **Supuesto S-02:** requiere formalización en TRL 4+ |
| R-T-08 | Incidentes de ciberseguridad en la plataforma | 2 | 5 | 10 | Medio | Pentest trimestral + SLA de parcheo + WAF — **Supuesto S-03:** capacidad técnica de seguridad definida en TRL 4+ |

---

## 3. Escenario A · Virtual con conectividad

| ID | Riesgo | P | I | P×I | Nivel | Mitigación |
|---|---|---|---|---|---|---|
| R-A-01 | Abandono por falta de seguimiento (virtual se siente impersonal) | 3 | 4 | 12 | Alto | Cadencia de contacto semanal de IA-1 Tutor JAC + llamadas del líder JAC cada 2 semanas |
| R-A-02 | Fraude en cuestionarios (alguien responde por otro) | 3 | 3 | 9 | Medio | Preguntas con contexto biográfico + verificación de disponibilidad horaria |
| R-A-03 | Datos móviles insuficientes para contenido diario | 3 | 3 | 9 | Medio | Modo "texto liviano" para datos bajos — **Supuesto S-04:** convenio con operadores de telecomunicaciones requiere validación con Secretaría TIC y Alcaldía antes de Fase 1 |
| R-A-04 | Cuestionarios virtuales mal calibrados (muy fáciles/difíciles) | 2 | 3 | 6 | Medio | Revisión semestral por RAI + curva de dificultad por módulo (`artifacts/matrices/02_indicadores_formacion_teorica.md`) |

---

## 4. Escenario B · Híbrido (teórico digital + práctica presencial)

| ID | Riesgo | P | I | P×I | Nivel | Mitigación |
|---|---|---|---|---|---|---|
| R-B-01 | Falta de cupos presenciales en CAFES/SENA cuando el grupo ya está listo | 4 | 4 | 16 | Alto | Calendario conjunto CAFES/SENA–Nodo — **Supuesto S-05:** disponibilidad de cupos requiere acuerdo operativo con Secretaría de Desarrollo Económico |
| R-B-02 | No se completa el grupo mínimo para activar presencialidad | 3 | 4 | 12 | Alto | Agrupación inter-JAC vecinas + fechas abiertas para reintentar |
| R-B-03 | Logística de movilización falla (transporte, refrigerios) | 3 | 3 | 9 | Medio | Cronograma con 2 semanas de antelación + responsables comunales designados |
| R-B-04 | Participantes aprueban teoría pero no asisten a práctica | 2 | 4 | 8 | Medio | Recordatorios escalonados + compromiso firmado al completar teoría |

---

## 5. Escenario C · Sin conectividad estable

| ID | Riesgo | P | I | P×I | Nivel | Mitigación |
|---|---|---|---|---|---|---|
| R-C-01 | Cuestionarios físicos dañados o ilegibles en la foto | 4 | 3 | 12 | Alto | Plantilla con folio QR + instructivo de foto + revisión manual con OCR ≥0.85 |
| R-C-02 | Pérdida de hojas físicas en tránsito | 3 | 4 | 12 | Alto | Firma del líder JAC obligatoria + dos copias (una queda en la JAC) |
| R-C-03 | OCR confunde respuestas similares | 3 | 3 | 9 | Medio | Validación humana obligatoria por RAI cuando score <0.85 |
| R-C-04 | Violación de confidencialidad del cuestionario impreso | 2 | 4 | 8 | Medio | Protocolo de custodia del líder JAC + cuatro últimos dígitos del documento |
| R-C-05 | Contenidos descargables desactualizados en dispositivo | 3 | 3 | 9 | Medio | Hash de versión + notificación de versión nueva por WhatsApp |
| R-C-06 | Líder JAC se sobrecarga como puente humano | 4 | 4 | 16 | Alto | Carga máxima por líder JAC (configurable) + apoyo de dignatarios de otras JAC según alerta AL-10 (`artifacts/matrices/03_alertas_continuidad.md`) |

---

## 6. Riesgos del proceso de acompañamiento RAI (Fases C–D del journey)

| ID | Riesgo | P | I | P×I | Nivel | Mitigación |
|---|---|---|---|---|---|---|
| R-TU-01 | RAI saturado con muchos emprendimientos simultáneos | 4 | 4 | 16 | Alto | Tope por RAI + alerta de carga excesiva (AL-10) + redistribución mensual en Nodo |
| R-TU-02 | Recaracterización sesgada por respuestas incompletas | 3 | 3 | 9 | Medio | IA-3 reformula preguntas + entrevista presencial por RAI si persiste incertidumbre |
| R-TU-03 | Evidencia documental sin validación oportuna | 3 | 4 | 12 | Alto | SLA de 48 h + escalamiento automático al coordinador del Nodo Cuádruple Hélice |
| R-TU-04 | Expediente de postulación rechazado por fondo | 2 | 3 | 6 | Medio | Checklist estricto de IA-4 + revisión de pares del RAI antes de firmar |

---

## 7. Riesgos del ecosistema institucional

| ID | Riesgo | P | I | P×I | Nivel | Mitigación |
|---|---|---|---|---|---|---|
| R-EI-01 | CAFES/SENA no asigna RAI en el tiempo acordado | 3 | 4 | 12 | Alto | Acuerdo formal con metas mensuales + dashboard de cumplimiento — **Supuesto S-06:** requiere acuerdo operativo con Secretaría de Desarrollo Económico en Fase 0 |
| R-EI-02 | Asojuntas no valida el protocolo operativo | 2 | 5 | 10 | Medio | Co-construcción desde el inicio + mesa mensual del Nodo |
| R-EI-03 | Cambio de directivas JAC con rotación de líderes formados | 4 | 3 | 12 | Alto | Pack de inducción digital para nuevos dignatarios + continuidad garantizada al participante (no a la persona) |
| R-EI-04 | Conflictos entre JAC por participantes compartidos | 2 | 3 | 6 | Medio | JAC de origen visible + reglas de pertenencia únicas por participante |

---

## 8. Top-5 riesgos a vigilar en el piloto

1. **R-B-01 (16)** — Cupos presenciales CAFES/SENA. *(Supuesto S-05 pendiente de validación)*
2. **R-C-06 (16)** — Sobrecarga del líder JAC como puente humano.
3. **R-TU-01 (16)** — Carga excesiva del RAI.
4. **R-T-07 (15)** — Cambio político que suspende el programa. *(Supuesto S-02 pendiente)*
5. **R-A-01, R-B-02, R-C-01, R-C-02, R-EI-01, R-EI-03 (12)** — Riesgos de continuidad operativa a monitorear con dashboard mensual del Nodo.

---

## 9. Ritual de revisión

- **Semanal** (interno INTEGRADAV / TRL 3): revisión de alertas abiertas.
- **Mensual** (Nodo Cuádruple Hélice): revisión de riesgos Alto/Crítico con mitigaciones activas.
- **Trimestral** (Alcaldía + UTP): revisión estratégica de la matriz completa y reclasificación.

---

## Control de cambios

- **Ancla actualizada:** referencia a `docs/JOIN preliminar.md` v2.4 §5/§7/§13 y a perfil JAC vfinal.
- **Terminología unificada:** "Tutor CAFES" → RAI en R-T-05, R-TU-01, R-TU-02, R-TU-03, R-EI-01; "tutor IA" → IA-1 Tutor JAC en R-T-04, R-A-01.
- **Sección 6 renombrada:** "Riesgos del proceso de tutoría (Pasos 12–14)" → "Riesgos del proceso de acompañamiento RAI (Fases C–D del journey)".
- **Supuestos declarados:** S-01 a S-06 añadidos en R-T-06, R-T-07, R-T-08, R-A-03, R-B-01, R-EI-01 donde había afirmaciones no confirmadas.
- **Título normalizado:** "Pereira Comunal 360°" → "JOIN" + encabezado con anclas válidas y nota TRL 3.
- **R-C-03 y R-TU-03:** responsable actualizado a RAI y "coordinador del Nodo" respectivamente.
