# Grafo de conversación — IA-1 Tutor JAC

**Solución:** JOIN · Juntas Organizadas Integradas para Negocios
**Estado:** EN_REVISIÓN
**Ancla principal:** `docs/CONTRATOS_SERVICIOS_IA.md` · IA-1 Tutor JAC

**Motor:** LangGraph (Python).
**Nodos:** cada uno es una función pura que recibe estado y devuelve actualización + siguiente nodo.
**Estado global:** perfil parcial + historial de turnos + flags operativos.

---

## 1. Estructura del grafo

```mermaid
stateDiagram-v2
    [*] --> bienvenida
    bienvenida --> consentimiento
    consentimiento --> perfil_conectividad: acepta
    consentimiento --> despedida_suave: rechaza
    perfil_conectividad --> perfil_horarios
    perfil_horarios --> perfil_intereses
    perfil_intereses --> perfil_sector
    perfil_sector --> perfil_madurez
    perfil_madurez --> confirmacion_perfil
    confirmacion_perfil --> calendarizar_contenido
    calendarizar_contenido --> ciclo_diario

    ciclo_diario --> pildora_matutina
    pildora_matutina --> pausa
    pausa --> pildora_nocturna
    pildora_nocturna --> preguntas_abiertas
    preguntas_abiertas --> ciclo_diario: día siguiente

    pildora_nocturna --> cuestionario: día programado
    cuestionario --> evalua_umbral
    evalua_umbral --> aprobado: score ≥ umbral
    evalua_umbral --> refuerzo: score < umbral, reintentos >0
    evalua_umbral --> escala_rai: reintentos agotados
    refuerzo --> cuestionario

    aprobado --> derivar_escenario
    derivar_escenario --> escenario_A: conectividad=A
    derivar_escenario --> escenario_B: conectividad=B
    derivar_escenario --> escenario_C: conectividad=C

    preguntas_abiertas --> escala_humano: detección de angustia
    preguntas_abiertas --> escala_lider_jac: queja institucional
    preguntas_abiertas --> escala_rai: tema emprendimiento avanzado
```

---

## 2. Contrato de estado

```typescript
type State = {
  participante_id: string
  jac_id: string | null
  sesion_id: string
  nodo_actual: NodeName
  historial: Array<{rol:"user"|"assistant", texto:string, ts:string}>
  perfil: {
    consentimiento: boolean
    conectividad: "A"|"B"|"C"|null
    horarios: string[]
    intereses: string[]
    sector: string|null
    madurez: "inicial"|"intermedia"|"avanzada"|null
  }
  cursos_en_curso: Array<{modulo_id:string, porcentaje:number, reintentos:number}>
  flags: {
    escalamiento_pendiente: string|null
    datos_bajos: boolean
  }
}
```

---

## 3. Nodos y responsabilidad

| Nodo | Entrada esperada | Salida | Tool calls |
|---|---|---|---|
| `bienvenida` | primer contacto | saludo + preparación para consentimiento | — |
| `consentimiento` | "acepto" / "no" / "política" | flag persistido | `consentimiento_solicitar` si falta, luego `perfil_actualizar` |
| `perfil_conectividad` | 1/2/3 o texto libre | conectividad ∈ {A,B,C} | `perfil_actualizar("conectividad",...)` |
| `perfil_horarios` | selección múltiple | horarios[] | `perfil_actualizar("horarios",...)` |
| `perfil_intereses` | selección múltiple | intereses[] | `perfil_actualizar("intereses",...)` |
| `perfil_sector` | selección | sector | `perfil_actualizar("sector",...)` |
| `perfil_madurez` | 1-4 | madurez | `perfil_actualizar("madurez",...)` |
| `confirmacion_perfil` | "ok" / "cambiar" | perfil final | — |
| `calendarizar_contenido` | (automático) | agenda creada | `contenido_entregar` en scheduler |
| `pildora_matutina` | (automático) | mensaje corto | — |
| `pildora_nocturna` | (automático) | contenido del día | `contenido_entregar` |
| `preguntas_abiertas` | cualquier texto | respuesta empática + routing | ninguno por defecto |
| `cuestionario` | respuestas | score parcial | — |
| `evalua_umbral` | (automático) | rama | — |
| `refuerzo` | (automático) | audio/texto de refuerzo | `contenido_entregar(tipo="refuerzo")` |
| `aprobado` | (automático) | felicitación + siguiente | — |
| `derivar_escenario` | (automático) | rutea por escenario | — |
| `escenario_A` | — | instrucciones virtuales | — |
| `escenario_B` | — | movilización + JAC | `alerta_crear("movilizacion_preparar")` |
| `escenario_C` | — | instrucciones offline + JAC | `alerta_crear("grupo_minimo_confirmar")` |
| `escala_humano` | (trigger) | mensaje de transición | `escalar_humano(motivo, destino)` |
| `escala_lider_jac` | (trigger) | handoff con líder | `escalar_humano` |
| `escala_rai` | (trigger) | handoff con RAI | `escalar_humano` |
| `despedida_suave` | (trigger) | cierre no intrusivo | — |

---

## 4. Clasificación del escenario

El nodo `perfil_conectividad` aplica esta matriz:

| Respuesta del usuario | Clasificación |
|---|---|
| "tengo internet bien", "todo el tiempo", "fibra en casa", "datos 4G estables" | **A** |
| "a veces sí a veces no", "en el trabajo sí pero en casa no", "poco estable", "datos limitados" | **B** |
| "casi no", "solo cuando voy a...", "no tengo internet propio", "salgo a buscar señal" | **C** |

Si la respuesta es ambigua, el nodo hace **una sola** pregunta de desambiguación antes de clasificar.

---

## 5. Triggers de escalamiento

```python
def detectar_escalamiento(turno_usuario: str) -> str | None:
    patrones = {
      "escala_humano": ["me siento mal", "no puedo más", "estoy deprimido",
                       "problema familiar", "violencia"],
      "escala_lider_jac": ["presidente de la jac", "plata mal",
                          "no me dejan participar", "corrupción"],
      "escala_rai": ["fondo emprender", "cámara de comercio",
                     "plan de negocio", "registro mercantil",
                     "ya facturo y necesito formalizar"]
    }
    for destino, claves in patrones.items():
        if any(k in turno_usuario.lower() for k in claves):
            return destino
    return None
```

---

## 6. Scheduler del ciclo diario (capacitación implícita)

- 07:30 — `pildora_matutina` (solo si perfil.conectividad ≠ C o si la persona marca "prefiero mañana").
- 20:00 — `pildora_nocturna` con el contenido del día.
- Día 7, 14, 21... — `cuestionario` cuando cierra bloque temático.
- Cadencia configurable por JAC en el dashboard.

```python
schedule = {
  "A": {"matutina": "07:30", "nocturna": "20:00"},
  "B": {"matutina": "07:30", "nocturna": "20:00"},
  "C": {"preparacion_descarga": "18:30 (cuando la persona avisa que tiene señal)"}
}
```

---

## Control de cambios

- **Ancla corregida:** referencia al flujo v2.1 → `docs/CONTRATOS_SERVICIOS_IA.md` · IA-1 Tutor JAC.
- **Nodos renombrados:** `escala_orientador` → `escala_rai`; `escala_tutor_cafes` → `escala_rai` (ambos nodos unificados en un único `escala_rai` porque el RAI consolida ambos roles).
- **§3 tabla actualizada:** fila `escala_tutor_cafes` renombrada a `escala_rai`; descripción "handoff con tutor" → "handoff con RAI".
- **§5 triggers actualizados:** clave `"escala_tutor_cafes"` → `"escala_rai"` en el dict de patrones.
- **§1 grafo mermaid:** transición `escala_orientador` y `escala_tutor_cafes` unificadas en `escala_rai`.
- **Estado y ancla añadidos** en encabezado.
