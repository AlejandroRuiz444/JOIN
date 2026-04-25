# Herramientas (tool definitions) — IA-1 Tutor JAC

**Solución:** JOIN · Juntas Organizadas Integradas para Negocios
**Estado:** EN_REVISIÓN
**Ancla principal:** `docs/CONTRATOS_SERVICIOS_IA.md` y `docs/MODELO_DE_DATOS.md`

**Formato:** compatible con OpenAI function calling / Anthropic tools / LangGraph tool binding.

---

## 1. perfil_actualizar

Persiste un cambio parcial en el perfilamiento del participante.

```json
{
  "name": "perfil_actualizar",
  "description": "Actualiza uno o más campos del perfilamiento del participante. Llamar cada vez que el usuario aporte información concluyente.",
  "parameters": {
    "type": "object",
    "properties": {
      "participante_id": {"type": "string", "format": "uuid"},
      "campos": {
        "type": "object",
        "properties": {
          "conectividad": {"type": "string", "enum": ["A","B","C"]},
          "horarios": {"type": "array", "items": {"type": "string"}},
          "intereses": {"type": "array", "items": {"type": "string", "enum": ["administrativo","emprendimiento","formacion_trabajo"]}},
          "sector": {"type": "string"},
          "madurez": {"type": "string", "enum": ["inicial","intermedia","avanzada"]}
        }
      }
    },
    "required": ["participante_id", "campos"]
  }
}
```

---

## 2. contenido_entregar

Envía una pieza de contenido (píldora, módulo, refuerzo) por el canal adecuado.

```json
{
  "name": "contenido_entregar",
  "description": "Entrega contenido formativo al participante. En escenario C no envía enlaces; prepara descarga.",
  "parameters": {
    "type": "object",
    "properties": {
      "participante_id": {"type": "string", "format": "uuid"},
      "contenido_id": {"type": "string"},
      "modalidad": {"type": "string", "enum": ["texto","audio","video","descarga_offline","refuerzo"]},
      "programar_para": {"type": "string", "format": "date-time"}
    },
    "required": ["participante_id", "contenido_id", "modalidad"]
  }
}
```

---

## 3. evidencia_recibir

Registra una foto, audio o documento como evidencia de aprendizaje o de reto.

```json
{
  "name": "evidencia_recibir",
  "description": "Registra una evidencia enviada por el participante. Dispara OCR/STT según corresponda y crea registro pendiente de validación.",
  "parameters": {
    "type": "object",
    "properties": {
      "participante_id": {"type": "string", "format": "uuid"},
      "tipo": {"type": "string", "enum": ["foto","cuestionario_escaneado","audio","video","pdf"]},
      "uri_blob": {"type": "string"},
      "modulo_id": {"type": "string"},
      "reto_id": {"type": "string"}
    },
    "required": ["participante_id","tipo","uri_blob"]
  }
}
```

---

## 4. alerta_crear

Crea una `AlertaContinuidad` según el catálogo.

```json
{
  "name": "alerta_crear",
  "description": "Crea una alerta del catálogo y la rutea al dueño por defecto.",
  "parameters": {
    "type": "object",
    "properties": {
      "emprendimiento_id": {"type":"string","format":"uuid"},
      "iniciativa_id": {"type":"string","format":"uuid"},
      "participante_id": {"type":"string","format":"uuid"},
      "tipo": {"type":"string","enum":["inactividad","rezago","movilizacion_preparar","grupo_minimo_confirmar","evidencia_vencida","retos_rezagados","sin_contacto","rai_carga_excesiva","expediente_incompleto","riesgo_combinado","cambio_dignatario","consentimiento_vencido","fondo_proximo_cerrar"]},
      "severidad": {"type":"string","enum":["baja","media","alta"]},
      "detalle": {"type":"string"}
    },
    "required":["tipo","severidad"]
  }
}
```

---

## 5. escalar_humano

Entrega la conversación a un humano.

```json
{
  "name": "escalar_humano",
  "description": "Deriva la conversación a un humano. Ejecuta cambio de dueño del hilo y notificación.",
  "parameters": {
    "type": "object",
    "properties": {
      "participante_id": {"type":"string","format":"uuid"},
      "motivo": {"type":"string"},
      "destino": {"type":"string","enum":["rai","lider_jac","coord_nodo","asojuntas"]},
      "urgencia": {"type":"string","enum":["normal","alta","critica"]}
    },
    "required":["motivo","destino"]
  }
}
```

---

## 6. consentimiento_solicitar

Envía la política y pide aceptación explícita (Ley 1581/2012).

```json
{
  "name": "consentimiento_solicitar",
  "description": "Envía la política de tratamiento de datos y espera 'acepto' para habilitar persistencia de perfil.",
  "parameters": {
    "type": "object",
    "properties": {
      "participante_id": {"type":"string","format":"uuid"}
    },
    "required":["participante_id"]
  }
}
```

---

## 7. Reglas de invocación

1. **Antes de persistir cualquier dato personal** → `consentimiento_solicitar` si el flag no está.
2. **Al concluir una respuesta del usuario** que aporte información nueva → `perfil_actualizar` con solo los campos concluyentes.
3. **Nunca** inventar `participante_id` o `uri_blob` — si falta, pedir al runtime.
4. **Escalar** tiene prioridad sobre cualquier otra herramienta si se detecta trigger.
5. **Cada tool call se loguea** con turno, timestamp y hash del estado previo.

---

## Control de cambios

- **Ancla confirmada:** `docs/CONTRATOS_SERVICIOS_IA.md` y `docs/MODELO_DE_DATOS.md` — ancla ya era válida; solo añadido encabezado JOIN y estado.
- **`alerta_crear` enum tipo actualizado:** `"tutor_sobrecarga"` → `"rai_carga_excesiva"`, alineado con AL-10 del catálogo `03_alertas_continuidad.md`.
- **`escalar_humano` enum destino actualizado:** `"orientador"` y `"tutor_cafes"` → `"rai"` (unificación del rol; el RAI atiende tanto el acompañamiento técnico como el pedagógico).
- **Estado y encabezado JOIN añadidos**.
