# Matriz de indicadores de formación teórica — JOIN

**Solución:** JOIN · Juntas Organizadas Integradas para Negocios
**Propósito:** operacionalizar el "indicador de formación teórica" como compuerta de calidad antes de movilizar a CAFES/SENA (Paso 6 del flujo de 15 pasos).
**Ancla principal:** `docs/JOIN preliminar.md` v2.4 · §6.2 (MPC P4), §7 (Contextos A/B/C)
**Ancla secundaria:** `proyecto_final_trl3/01_identificacion_usuario_jac/perfil_jac_priorizado_vfinal.md` · §4 y §6.4
**Responsable pedagógico:** RAI (Rol de Acompañamiento Institucional) — CAFES, SENA, UTP-CIDT, IES u otra entidad del ecosistema
**Responsable sistémico:** API Central + IA-5 Analítica Territorial

> **Disciplina TRL 3:** los umbrales y módulos aquí definidos son un diseño conceptual base. Los valores concretos serán calibrados por el RAI en Fase 0 del piloto. Las cifras representan rangos orientativos para evaluación del reto.

---

## 1. Estructura del indicador

Cada módulo del roadmap tiene **un único** indicador teórico mínimo con los siguientes atributos:

| Atributo | Descripción |
|---|---|
| `tipo_evaluacion` | cuestionario_virtual · cuestionario_físico · evidencia_foto · mixto |
| `umbral_aprobacion` | Valor decimal 0–1 (ej. 0.70 = 70% correctas) |
| `cantidad_preguntas` | Número de ítems del cuestionario |
| `ponderacion_apertura` | % de preguntas abiertas (evaluadas por IA + RAI) |
| `tiempo_maximo_min` | Opcional, según modalidad |
| `reintentos_permitidos` | Default 3, con refuerzo entre intentos |
| `ventana_vigencia_dias` | Tiempo que el resultado queda vigente |

---

## 2. Matriz por eje y módulo (catálogo base)

### Eje alfabetización digital (WhatsApp)

| Código | Módulo | Umbral | Tipo | Preguntas | Reintentos |
|---|---|---|---|---|---|
| M-DI-01 | Uso básico de WhatsApp para interacción con JOIN | 0.65 | virtual / físico | 8 | 3 |
| M-DI-02 | Acceso inicial a plataforma y navegación básica | 0.65 | virtual / físico | 8 | 3 |
| M-DI-03 | Carga de evidencias y uso de canal OFFLINE | 0.70 | mixto | 10 | 3 |

> En este eje, WhatsApp funciona como canal principal de onboarding y andamiaje digital. La meta pedagógica es habilitar al participante para continuar sus rutas formativas en plataforma.

### Eje administrativo

| Código | Módulo | Umbral | Tipo | Preguntas | Reintentos |
|---|---|---|---|---|---|
| M-AD-01 | Ley 743 y rol del dignatario | 0.75 | virtual / físico | 10 | 3 |
| M-AD-02 | Asambleas y actas | 0.70 | virtual / físico | 12 | 3 |
| M-AD-03 | Estatutos y deberes éticos | 0.75 | virtual / físico | 10 | 3 |
| M-AD-04 | Transparencia y rendición de cuentas | 0.70 | mixto | 15 | 2 |

### Eje emprendimiento

| Código | Módulo | Umbral | Tipo | Preguntas | Reintentos |
|---|---|---|---|---|---|
| M-EM-01 | Ideación y oportunidad local | 0.65 | virtual / físico | 8 | 3 |
| M-EM-02 | Modelo de negocio básico | 0.70 | mixto | 12 | 3 |
| M-EM-03 | Propuesta de valor | 0.70 | mixto | 8 | 3 |
| M-EM-04 | Costeo y precio | 0.75 | virtual / físico | 10 | 3 |
| M-EM-05 | Canales de venta | 0.65 | virtual / físico | 8 | 3 |
| M-EM-06 | Formalización | 0.80 | virtual / físico | 10 | 2 |
| M-EM-07 | Finanzas para no financieros | 0.75 | mixto | 12 | 2 |

### Eje formación para el trabajo (oficios)

| Código | Módulo | Umbral | Tipo | Preguntas | Reintentos |
|---|---|---|---|---|---|
| M-OF-01 | Panadería y amasijos — teoría | 0.70 | virtual / físico | 10 | 3 |
| M-OF-02 | Confección básica — teoría | 0.70 | virtual / físico | 10 | 3 |
| M-OF-03 | Servicios de belleza — teoría | 0.70 | virtual / físico | 10 | 3 |
| M-OF-04 | Agro / huertas — teoría | 0.70 | virtual / físico | 10 | 3 |
| M-OF-05 | Servicios digitales básicos — teoría | 0.70 | virtual / físico | 10 | 3 |

> Los módulos de oficios llevan **componente práctico presencial obligatorio** en CAFES/SENA (Contextos B o C únicamente). El umbral teórico es condición necesaria pero no suficiente para el certificado.

---

## 3. Matriz de evaluación por tipo de pregunta

| Tipo de pregunta | Peso sugerido | Evaluador | Validación |
|---|---|---|---|
| Opción múltiple (clave única) | 1.0 | Automática | Contra clave definida por el RAI |
| Opción múltiple (múltiples correctas) | 1.0 | Automática | Puntaje proporcional |
| Verdadero / falso con justificación | 1.0 | Automática + IA | Justificación evaluada semánticamente |
| Respuesta corta abierta (≤50 palabras) | 2.0 | IA + RAI | Rúbrica de 3 criterios |
| Respuesta desarrollada (>50 palabras) | 3.0 | RAI | Rúbrica completa |
| Evidencia fotográfica | 2.0 | IA visión + RAI | Contra criterio definido por módulo |

---

## 4. Protocolo de aprobación

```mermaid
flowchart TD
    A[Participante completa cuestionario] --> B{¿Score ≥ umbral?}
    B -->|Sí| C[Estado = aprobado_teoria]
    B -->|No| D{¿Reintentos disponibles?}
    D -->|Sí| E[Refuerzo + módulo pendiente]
    E --> A
    D -->|No| F[Escalamiento al RAI]
    F --> G{¿RAI autoriza reintento extra?}
    G -->|Sí| E
    G -->|No| H[Participante va a ruta alternativa:\nacompañamiento personalizado por RAI]
    C --> I[Pasa al Contexto A/B/C correspondiente]
```

---

## 5. Métricas de salud del indicador

| Métrica | Fórmula | Meta piloto |
|---|---|---|
| Tasa de aprobación al primer intento | aprobados_1º_intento / total_intentos_1º | ≥ 55% |
| Tasa de aprobación total (hasta 3 intentos) | aprobados / iniciaron | ≥ 85% |
| Tiempo medio a aprobación | diferencia media fecha_inicio → fecha_aprobado | ≤ 21 días |
| Discrepancia IA vs RAI (preguntas abiertas) | desacuerdos / total_evaluaciones_abiertas | ≤ 10% |
| Uso efectivo del refuerzo | participantes_que_usan_refuerzo / reprobados | ≥ 70% |

> **Supuesto S-01:** las metas del piloto son orientativas en TRL 3. Serán recalibradas por el RAI y el Nodo durante Fase 0 del piloto, con base en los primeros 30 días de operación.

---

## 6. Revisión y calibración

- **Mensual:** RAI revisa los 10 ítems más fallados por módulo y ajusta el refuerzo.
- **Trimestral:** recalibración de umbrales si la tasa de aprobación al primer intento baja del 40% o supera el 90%.
- **Anual:** revisión completa del catálogo de módulos con evidencia del territorio.
- Todos los cambios quedan versionados en el campo `vigente_desde` de la entidad `IndicadorTeorico`.

---

## Control de cambios

- **Ancla corregida:** actualizada a `docs/JOIN preliminar.md` v2.4 §6.2 y §7 y perfil JAC vfinal §4/§6.4.
- **Terminología unificada:** "orientador/educador" y "Orientador" → RAI en encabezado, §3, §4 (flowchart) y §5.
- **Supuesto declarado:** S-01 añadido en §5 y nota TRL 3 en encabezado para evitar tono de implementación garantizada.
- **Título normalizado:** encabezado y anclas alineados a JOIN.
- **Flowchart actualizado:** "Escalamiento al orientador" y "¿Orientador autoriza reintento extra?" → RAI.
- **§3 tabla actualizada:** "Contra clave del orientador" → "Contra clave definida por el RAI"; "IA + orientador" → "IA + RAI".
