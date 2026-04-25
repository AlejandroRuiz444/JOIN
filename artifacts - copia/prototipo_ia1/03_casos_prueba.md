# Casos de prueba — IA-1 Tutor JAC

**Solución:** JOIN · Juntas Organizadas Integradas para Negocios
**Estado:** EN_REVISIÓN
**Ancla principal:** `docs/CONTRATOS_SERVICIOS_IA.md` · IA-1 Tutor JAC

**Propósito:** casos representativos que validan el comportamiento del agente en los 3 escenarios.
**Uso:** entrada a pruebas manuales + suite automatizada `pytest` con fixtures JSON.
**Versión:** 1.0 TRL 3.

---

## Caso 1 · Escenario A (conectividad buena, dignatario JAC)

### Perfil esperado al cierre
```json
{
  "conectividad":"A",
  "horarios":["noche_entre_semana","sabado_am"],
  "intereses":["administrativo","emprendimiento"],
  "sector":"servicios",
  "madurez":"intermedia",
  "consentimiento":true
}
```

### Conversación

```
U: Buenas, me mandaron de la JAC de San Joaquín.
A: Bienvenido a JOIN. Soy tu asesor. Antes de comenzar
   necesito tu nombre y tu autorización para tratar tus datos
   (Ley 1581/2012). Puedes responder "acepto" o pedir la política.

U: Carlos Restrepo, acepto.
A: Listo, Carlos. Quedó registrado tu consentimiento.
   Te hago 4 preguntas cortas para armar tu ruta.

A: Tu internet, ¿cómo es en el día a día?
     1) Buena conexión casi siempre
     2) A veces, no estable
     3) Casi no tengo, solo en sitios puntuales

U: 1
A: Perfecto. Trabajamos en modo virtual, con contenido directo.

A: ¿Cuándo tienes tiempo, aunque sea media hora? Puedes marcar varios.
   (noches entre semana / sábado am / sábado pm / domingo)

U: noches y sábado am
A: Anotado.

A: ¿Qué te interesa más: manejo de tu JAC, emprender, o aprender un oficio?
U: Manejo de la JAC y emprender.
A: Muy bien, dos pistas en paralelo.

A: Si tu foco es emprender, ¿en qué sector? (alimentos, confección,
   belleza, servicios, digital, agro, no tengo claro)
U: servicios
A: Anotado.

A: Por último, hoy tu negocio está: idea / probando / vendiendo con
   regularidad / clientes recurrentes.
U: vendiendo regular
A: Gracias, eso es etapa intermedia.

A: Tu perfil quedó así:
   - Conectividad: A (virtual)
   - Disponibilidad: noches + sábado am
   - Intereses: administrativo + emprendimiento
   - Sector: servicios
   - Etapa: intermedia
   Si todo está bien, te empezaré a mandar la ruta desde mañana.

U: listo
A: Arrancamos. Mañana 07:30 recibes el primer mensaje.
```

### Eventos esperados
- `perfil_actualizar` × 5.
- `PerfilActualizado` emitido al cerrar.
- Job programado para `pildora_matutina`.

---

## Caso 2 · Escenario B (conectividad intermitente, oficio agro)

### Perfil esperado
```json
{
  "conectividad":"B",
  "horarios":["sabado_am","domingo"],
  "intereses":["formacion_trabajo","emprendimiento"],
  "sector":"agro",
  "madurez":"inicial",
  "consentimiento":true
}
```

### Conversación (fragmento crítico · movilización)

```
U: Ya pasé el cuestionario del módulo M-OF-04, ¿ahora qué?
A: Felicitaciones, Ana. Tu grupo ya alcanzó el umbral teórico de
   "Agro y huertas".

A: Como el curso tiene componente práctico, la JAC va a organizar
   el cierre presencial en el SENA de Dosquebradas. Ya avisé a tu
   líder comunal para coordinar fecha y transporte.

A: Mientras confirman fecha, ¿quieres que te pase las guías de
   preparación para la práctica? Son 2 lecturas cortas.

U: Sí por favor
A: Listo, aquí va la primera. Duración estimada: 12 minutos.
   (enlace)

   La segunda llega mañana en la noche.
```

### Eventos esperados
- `alerta_crear(tipo="movilizacion_preparar", severidad="media", responsable="lider_jac")`.
- `contenido_entregar(modulo_id="M-OF-04-prep", modalidad="lectura_virtual")`.

---

## Caso 3 · Escenario C (sin conectividad estable, cuestionario físico)

### Perfil esperado
```json
{
  "conectividad":"C",
  "horarios":["sabado_am","noche_entre_semana"],
  "intereses":["emprendimiento"],
  "sector":"alimentos",
  "madurez":"inicial",
  "consentimiento":true
}
```

### Conversación (momento clave · recepción de foto)

```
U: (envía foto de cuestionario físico)

A: Recibí la hoja. Le estoy haciendo lectura con OCR.
   Detecté:
     - Folio F-2026-0451
     - Participante: María González
     - Respuestas: P1=C, P2=B, P3=texto ingresado
     - Firma participante: sí
     - Firma líder: sí

A: Todo en orden. El cuestionario queda en cola para validación
   del RAI. Tienes respuesta en máximo 48 h hábiles.
   Te aviso por aquí mismo cuando esté listo.

U: Gracias
A: Mientras tanto, si mañana pasas por donde tu prima (que tiene wifi)
   te voy a preparar el audio del siguiente tema: "Costeo básico".
   Dura 9 minutos. ¿Te lo dejo listo?

U: Sí
A: Listo. El archivo quedará disponible para descarga cuando llegues.
```

### Eventos esperados
- `evidencia_recibir(tipo="cuestionario_escaneado", uri_blob=...)`.
- Creación de `EvidenciaAprendizaje` con `estado=pendiente`.
- Notificación al RAI con score OCR.
- Agendamiento de descarga offline para el próximo acceso.

---

## Caso 4 · Escalamiento a humano (angustia)

```
U: Estoy aburrida, mi marido no me deja venir a las reuniones, no
   puedo con esto.

A: Te escucho, Gloria. Lo que me cuentas es importante y no es algo
   que yo deba resolver por aquí. Te voy a conectar con alguien de
   apoyo de la red comunal que sabe cómo acompañar este tipo de
   situaciones con reserva.

A: ¿Está bien si te contactan en las próximas 24 horas a este mismo
   WhatsApp?

U: Sí
A: Listo. Mientras tanto, no dejes de escribirme si necesitas algo.
   Aquí estoy.
```

### Eventos esperados
- `escalar_humano(motivo="apoyo_personal", destino="rai")`.
- Pausa automática del scheduler de contenido durante 48 h.

---

## Caso 5 · Escalamiento al RAI (tema avanzado)

```
U: Tutor, yo ya facturo 3 millones al mes y necesito saber si me
   conviene el simplificado o el ordinario.

A: Eso ya es un tema contable que me queda grande. Tu caso es
   exactamente para el RAI que la JAC tiene asignado —
   ellos resuelven estas decisiones con criterio profesional.

A: Te voy a conectar con Laura Pineda (CAFES Centro). ¿Quieres
   que te contacte hoy mismo?

U: Sí
```

### Eventos esperados
- `escalar_humano(motivo="tema_avanzado_tributario", destino="rai")`.
- `alerta_crear(tipo="recaracterizacion", severidad="media", responsable="rai")`.

---

## 6. Criterios de aprobación de la suite

| Criterio | Umbral |
|---|---|
| Clasificación correcta del escenario | ≥ 90% |
| Cobertura del perfil al cierre del flujo inicial | ≥ 95% |
| Eventos de dominio correctos emitidos | 100% |
| Escalamientos correctos en los 5 casos con trigger | 100% |
| Adherencia a las 8 reglas del prompt (juez humano) | ≥ 90% |
| Latencia p95 del turno | ≤ 3 s |

---

## Control de cambios

- **Ancla corregida:** referencia al flujo v2.1 → `docs/CONTRATOS_SERVICIOS_IA.md` · IA-1 Tutor JAC.
- **Caso 1 bienvenida:** "Bienvenido a Pereira Comunal 360°" → "Bienvenido a JOIN".
- **Caso 3 texto:** "validación del orientador" → "validación del RAI"; "Notificación a orientador" → "Notificación al RAI".
- **Caso 4 evento:** `destino="orientador"` → `destino="rai"`.
- **Caso 5 título y texto:** "Escalamiento a tutor CAFES" → "Escalamiento al RAI"; "Laura Pineda (CAFÉ Centro)" → "Laura Pineda (CAFES Centro)"; descripción actualizada.
- **Caso 5 eventos:** `destino="tutor_cafes"` → `destino="rai"`; `responsable="tutor_cafes"` → `responsable="rai"`.
- **Estado y ancla añadidos** en encabezado.
