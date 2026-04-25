# Mockup Panel RAI — Vista del Rol de Acompañamiento Institucional

**Solución:** JOIN · Juntas Organizadas Integradas para Negocios
**Estado:** EN_REVISIÓN
**Propósito:** prototipo visual de la bandeja del RAI con recaracterización, guía de retos y validación de evidencia. Pasos 12, 13, 14 y 15.
**Plataforma:** web (escritorio primario).
**Ancla principal:** `docs/JOIN preliminar.md` v2.4 · §9 (Gobernanza dual — dominio trazabilidad RAI); entidades `Reto`, `EvidenciaDocumental`, `Validacion` en `docs/MODELO_DE_DATOS.md`

> **Disciplina TRL 3:** prototipo conceptual de interfaz. No implica implementación funcional.

---

## 1. Pantalla principal del RAI

```
┌────────────────────────────────────────────────────────────────────────┐
│  JOIN · Panel RAI                    Laura Pineda (RAI)                 │
│  Sede: CAFES Centro                                         Salir      │
├────────────────────────────────────────────────────────────────────────┤
│                                                                        │
│  MI CARGA ACTUAL                                                       │
│                                                                        │
│  ┌──────────────────┐ ┌──────────────────┐ ┌──────────────────┐        │
│  │ Emprendimientos  │ │ Retos pendientes │ │ Evidencias por   │        │
│  │     activos      │ │    de asignar    │ │     validar      │        │
│  │        7         │ │        3         │ │        11        │        │
│  │   ▲ +2 este mes  │ │   🟡 medio       │ │   🔴 atención    │        │
│  └──────────────────┘ └──────────────────┘ └──────────────────┘        │
│                                                                        │
│  BANDEJA DE TRABAJO                                                    │
│  ────────────────────────────────────────────────────────────────      │
│                                                                        │
│  🔴 "Arepas comunales"                JAC Cerritos Sur                 │
│      Evidencia por validar · Reto R-FI-01 "Flujo de caja 3 meses"     │
│      Subido ayer, pendiente desde 26 h                                 │
│      [ Abrir evidencia ] [ Validar ] [ Solicitar ampliación ]          │
│                                                                        │
│  🟡 "Huertas Cerritos"                JAC Cerritos Sur                 │
│      Recaracterización pendiente · Iniciativa ingresó hace 4 días     │
│      [ Iniciar entrevista ]                                            │
│                                                                        │
│  🟢 "Confecciones Andinas"            JAC La Esperanza                 │
│      Reto R-ME-03 aprobado · Siguiente: R-FO-01 formalización         │
│      [ Enviar siguiente reto ]                                         │
│                                                                        │
│  ─────────────────────────────                                         │
│  [ Ver todos mis emprendimientos (7) ]                                 │
│                                                                        │
├────────────────────────────────────────────────────────────────────────┤
│  [ Mi bandeja ] [ Guía de retos ] [ Expedientes ] [ Reportes ]         │
└────────────────────────────────────────────────────────────────────────┘
```

---

## 2. Recaracterización guiada (Paso 12 · apoyado por IA-3)

```
┌────────────────────────────────────────────────────────────────────────┐
│  RECARACTERIZACIÓN · "Huertas Cerritos"                                │
├────────────────────────────────────────────────────────────────────────┤
│                                                                        │
│  Emprendimiento ingresado como: idea                                   │
│  Miembros: 5  ·  Sector: agro y huertas                                │
│                                                                        │
│  🤖 IA-3 te sugiere una entrevista guiada. Puedes responder tú         │
│      o dejar que los miembros del grupo respondan y grabas audio.     │
│                                                                        │
│  P1. ¿Hace cuánto tiempo la iniciativa está operando o probando?       │
│      ○ Menos de 1 mes                                                  │
│      ● Entre 1 y 3 meses                                               │
│      ○ Más de 3 meses                                                  │
│                                                                        │
│  P2. ¿Tienen algún producto o servicio ya vendido (aunque sea a        │
│      conocidos)?                                                       │
│      ● Sí, a conocidos                                                 │
│      ○ Sí, a clientes nuevos                                           │
│      ○ Todavía no                                                      │
│                                                                        │
│  P3. ¿Tienen RUT, registro mercantil o alguna formalización?           │
│      ○ Sí                                                              │
│      ● No, son informales                                              │
│                                                                        │
│  P4. ¿Estimación de ingresos mensuales del grupo?                      │
│      [ $ 300.000 ▼ ]                                                   │
│                                                                        │
│  📎 Evidencias actuales (2): huerta.jpg · producto.jpg                  │
│                                                                        │
│  [ Guardar y ver sugerencia de IA-3 ]                                  │
│                                                                        │
└────────────────────────────────────────────────────────────────────────┘
```

### Resultado de IA-3

```
┌────────────────────────────────────────────────────────────────────────┐
│  SUGERENCIA DE IA-3                                                    │
├────────────────────────────────────────────────────────────────────────┤
│  Fase real propuesta: prototipo (no idea)                              │
│                                                                        │
│  Brechas prioritarias detectadas:                                      │
│  1. Formalización                                                      │
│  2. Canales de venta                                                   │
│  3. Costeo y precio                                                    │
│                                                                        │
│  Retos sugeridos para siguientes 8 semanas:                            │
│    Etapa formalización:                                                │
│      R-FO-01  "Registro mercantil Cámara de Comercio"                  │
│      R-FO-02  "Solicitud de RUT"                                       │
│    Etapa mercadeo:                                                     │
│      R-ME-03  "Identifica 3 canales de venta locales"                  │
│    Etapa finanzas:                                                     │
│      R-FI-01  "Costeo unitario del producto principal"                 │
│                                                                        │
│  [ Aceptar plan ] [ Ajustar ] [ Descartar y proponer propio ]          │
└────────────────────────────────────────────────────────────────────────┘
```

---

## 3. Validación de evidencia (Paso 13)

```
┌────────────────────────────────────────────────────────────────────────┐
│  VALIDAR EVIDENCIA · "Arepas comunales"                                │
├────────────────────────────────────────────────────────────────────────┤
│  Reto:       R-FI-01 "Flujo de caja 3 meses"                           │
│  Subido por: Elsa Martínez (líder de grupo)                            │
│  Fecha:      18 abr 2026, 16:44                                        │
│                                                                        │
│  Documento:                                                            │
│  ┌────────────────────────────────────────────┐                        │
│  │  [ Vista previa del Excel/PDF ]            │                        │
│  │                                            │                        │
│  │  Ingreso mes 1 ......... $ 420.000         │                        │
│  │  Ingreso mes 2 ......... $ 480.000         │                        │
│  │  Ingreso mes 3 ......... $ 510.000         │                        │
│  │  Egresos totales ....... $ 780.000         │                        │
│  │  Margen neto ........... $ 630.000         │                        │
│  │                                            │                        │
│  └────────────────────────────────────────────┘                        │
│  [ Descargar original ]                                                │
│                                                                        │
│  Criterio de aprobación del reto:                                      │
│   ✔ Incluye 3 meses consecutivos                                       │
│   ✔ Separa ingresos y egresos                                          │
│   ✔ Calcula margen neto                                                │
│   ✗ No incluye supuestos del cálculo                                   │
│                                                                        │
│  Decisión:                                                             │
│  ( ) Aprobar completo                                                  │
│  (●) Aprobar con nota                                                  │
│  ( ) Solicitar ampliación                                              │
│  ( ) Rechazar                                                          │
│                                                                        │
│  Comentario (se envía por WhatsApp al grupo):                          │
│  ┌──────────────────────────────────────────────────────────────┐      │
│  │ Muy buen trabajo. Agreguen una línea con los supuestos       │      │
│  │ que usaron para proyectar: ¿asumen mismo volumen cada mes?   │      │
│  │ ¿incluyen insumos? Con eso queda listo.                     │      │
│  └──────────────────────────────────────────────────────────────┘      │
│                                                                        │
│  [ Firmar y enviar ]                                                   │
└────────────────────────────────────────────────────────────────────────┘
```

---

## 4. Panel de trazabilidad del emprendimiento

```
┌────────────────────────────────────────────────────────────────────────┐
│  "Arepas comunales" · ficha técnica                                    │
├────────────────────────────────────────────────────────────────────────┤
│                                                                        │
│  LÍNEA DE TIEMPO                                                       │
│                                                                        │
│   ● 18 feb · Iniciativa conformada (8 miembros)                        │
│   ● 25 feb · RAI asignado (Laura Pineda)                               │
│   ● 02 mar · Recaracterización completa (fase=en_marcha)              │
│   ● 05 mar · Reto R-ME-03 enviado                                      │
│   ● 20 mar · Reto R-ME-03 aprobado                                     │
│   ● 02 abr · Reto R-FI-01 enviado                                      │
│   ● 18 abr · Evidencia subida, pendiente validación                    │
│                                                                        │
│  PROGRESO POR ETAPAS                                                   │
│                                                                        │
│    Diagnóstico     ████████  completo                                  │
│    Modelo          ████████  completo                                  │
│    Finanzas        ████░░░░  en trabajo (1/2 retos)                   │
│    Mercadeo        ████████  completo                                  │
│    Formalización   ░░░░░░░░  pendiente                                 │
│    Escalamiento    ░░░░░░░░  pendiente                                 │
│                                                                        │
│  DOCUMENTACIÓN ACUMULADA                                               │
│    📄 12 evidencias validadas                                          │
│    📄  2 evidencias pendientes                                         │
│    📄  1 acta de conformación (firmada)                                │
│                                                                        │
│  [ Exportar expediente ] [ Compartir con Nodo Hélice ]                 │
└────────────────────────────────────────────────────────────────────────┘
```

---

## 5. Principios de diseño del Panel RAI

1. **Bandeja centrada en acción** — el RAI no navega por menús; entra y la primera pantalla le dice qué hacer.
2. **IA como asistente, no automatizador.** Todo cierre (reto aprobado, evidencia validada, expediente firmado) requiere firma del RAI.
3. **Trazabilidad visible al instante.** Cualquier persona (auditor, nodo hélice) puede abrir un emprendimiento y ver línea de tiempo completa.
4. **Cero sorpresas al finalizar.** Antes de "aprobar salida a activación" el sistema muestra el checklist del fondo objetivo y lo que falta.
5. **Carga balanceada** — un RAI con más de 10 emprendimientos activos recibe alerta de sobrecarga (AL-10); el Nodo puede redistribuir.

---

## Control de cambios

- **Título del archivo y documento reescritos:** "Mockup Dashboard Tutor CAFES" → "Mockup Panel RAI — Vista del Rol de Acompañamiento Institucional".
- **Ancla actualizada:** referencia a `docs/JOIN preliminar.md` v2.4 §5.2 y §9.
- **Cabecera UI actualizada:** "PEREIRA COMUNAL 360° · CAFES" → "JOIN · Panel RAI".
- **Identidad del usuario:** "Laura Pineda (Tutor)" → "Laura Pineda (RAI)"; "CAFÉ Centro" → "CAFES Centro".
- **§4 línea de tiempo:** "Tutor asignado" → "RAI asignado".
- **§5 principios actualizados:** "tutor" → "RAI" en todos los principios; umbral de carga referencia AL-10 del catálogo de alertas.
- **Estado y ancla añadidos** en encabezado.
