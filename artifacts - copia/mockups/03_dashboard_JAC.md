# Mockup Dashboard JAC — Vista del líder

**Solución:** JOIN · Juntas Organizadas Integradas para Negocios
**Estado:** EN_REVISIÓN
**Propósito:** prototipo visual del tablero que usa el líder / dignatario para monitorear vigencia comunitaria. Pasos 5 y 15.
**Plataforma:** web responsiva (móvil y escritorio).
**Ancla principal:** `docs/JOIN preliminar.md` v2.4 · §9 (Gobernanza dual — dominio vigencia JAC); entidad `AlertaContinuidad` en `docs/MODELO_DE_DATOS.md`

> **Disciplina TRL 3:** prototipo conceptual de interfaz. No implica implementación funcional.

---

## 1. Wireframe textual — pantalla principal

```
┌───────────────────────────────────────────────────────────────────────┐
│  JOIN                                JAC: 📍 Cerritos Sur      Salir  │
│  👤 María Fernanda (Presidenta)                   🔔 3 alertas         │
├───────────────────────────────────────────────────────────────────────┤
│                                                                       │
│  RESUMEN DE TU COMUNIDAD                              abril 19, 2026  │
│                                                                       │
│  ┌───────────────────┐ ┌───────────────────┐ ┌───────────────────┐    │
│  │ Participantes     │ │ Iniciativas       │ │ Emprendimientos   │    │
│  │    activos        │ │    comunales      │ │    graduados      │    │
│  │      42           │ │       4           │ │       2           │    │
│  │   ▲ +6 en 30 d.   │ │   ▲ +1 en 30 d.   │ │   ─               │    │
│  └───────────────────┘ └───────────────────┘ └───────────────────┘    │
│                                                                       │
│  DISTRIBUCIÓN POR ESCENARIO (conectividad)                            │
│  A virtual      ████░░░░░░░░░░░░░░  25% (10 personas)                │
│  B híbrido      ██████████░░░░░░░░  45% (19 personas)                │
│  C offline      ██████░░░░░░░░░░░░  30% (13 personas)                │
│                                                                       │
│                                                                       │
│  🚨 ALERTAS ABIERTAS (3)                          [ Ver todas ]       │
│  ────────────────────────────────────────────────────────────────     │
│  ● MEDIA  Inactividad · "Arepas Doña Elsa"                            │
│           Sin movimiento desde hace 11 días                           │
│           [ Llamar ] [ Ver emprendimiento ]                           │
│                                                                       │
│  ● BAJA   Rezago formativo · 3 participantes                          │
│           No han pasado indicador teórico módulo M-AD-02              │
│           [ Ver lista ]                                               │
│                                                                       │
│  ● ALTA   Sin contacto · "Confecciones Andinas"                       │
│           15 días sin respuesta del líder del grupo                   │
│           [ Atender ahora ]                                           │
│                                                                       │
├───────────────────────────────────────────────────────────────────────┤
│  [ Mis participantes ] [ Iniciativas ] [ Emprendimientos ] [ Agenda ] │
└───────────────────────────────────────────────────────────────────────┘
```

---

## 2. Pantalla de iniciativas comunales (Paso 10)

```
┌───────────────────────────────────────────────────────────────────────┐
│  Iniciativas comunales · JAC Cerritos Sur               [ + Nueva ]   │
├───────────────────────────────────────────────────────────────────────┤
│                                                                       │
│  🍞 Agroalimentario · "Arepas comunales"                              │
│     8 personas  ·  Ruta 2 digital  ·  Fase: en_marcha                 │
│     RAI asignado: Laura Pineda (CAFES Centro)                         │
│     Retos aprobados: 4/7                                              │
│     [ Ver ficha ] [ Conversar con RAI ]                               │
│                                                                       │
│  👗 Confección · "Confecciones Andinas"                               │
│     6 personas  ·  Ruta 1 CAFES/SENA  ·  Fase: prototipo              │
│     🚨 ALERTA alta — 15 días sin contacto                             │
│     [ Ver ficha ] [ Atender alerta ]                                  │
│                                                                       │
│  🌾 Agro y huertas · "Huertas Cerritos"                               │
│     5 personas  ·  Ruta 2 digital  ·  Fase: idea                      │
│     Recaracterización pendiente                                       │
│     [ Ver ficha ]                                                     │
│                                                                       │
│  🧼 Servicios · "Limpieza Ambiental Comunal"                          │
│     9 personas  ·  Ruta 2 digital  ·  Fase: con_clientes             │
│     ✔ Aprobado para salida. Postulación a Fondo Emprender.            │
│     [ Ver expediente ]                                                │
│                                                                       │
└───────────────────────────────────────────────────────────────────────┘
```

---

## 3. Pantalla de participantes

```
┌───────────────────────────────────────────────────────────────────────┐
│  Participantes · JAC Cerritos Sur       🔎 Buscar   ⚙ Filtros          │
├───────────────────────────────────────────────────────────────────────┤
│                                                                       │
│  Filtros activos: [Todos] [Escenario C ✕] [En refuerzo ✕]             │
│                                                                       │
│  ─────────────────────────────────────────────────────────────────    │
│  👤 Elsa Martínez            C · alimentos · madurez_2                │
│     Módulo actual: M-EM-03  ·  Avance: 68%  ·  En refuerzo            │
│     🟡 Próximo reintento: 22 abr                                      │
│                                                                       │
│  👤 Julio Ramírez            C · oficios    · madurez_1                │
│     Módulo actual: M-OF-01  ·  Avance: 40%  ·  Descargando            │
│     ⚪ Sin alertas                                                    │
│                                                                       │
│  👤 Carmen Vélez             C · agro       · madurez_2                │
│     Módulo actual: M-EM-02  ·  Avance: 95%  ·  Cuestionario enviado   │
│     🟢 Pendiente validación RAI                                       │
│                                                                       │
│  [ Cargar más ]                                                       │
└───────────────────────────────────────────────────────────────────────┘
```

---

## 4. Diferencias con la vista del RAI

| Elemento | Dashboard JAC | Panel RAI |
|---|---|---|
| Alertas priorizadas | Inactividad, sin contacto, rezago | Evidencia vencida, retos rezagados, faltan documentos |
| Escala geográfica | Solo su propia JAC | Todos los emprendimientos que el RAI acompaña (posible multi-JAC) |
| Acciones posibles | Llamar, visitar, escalar a Nodo | Validar evidencia, aprobar reto, cambiar fase, firmar expediente |
| Reportes | A presidente de JAC + Asojuntas | A coordinación CAFES + Nodo Hélice |
| Datos sensibles visibles | Parcial (4 últimos dígitos del documento) | Completo con justificación documentada |

---

## 5. Notas de diseño

- **Mobile-first:** el líder JAC usará el tablero en su celular en el 80% de los casos.
- **Pocos KPIs en portada.** Tres tarjetas principales, no diez.
- **Alertas con acción directa** — cada una con un único botón primario.
- **Terminología comunal, no corporativa.** Se dice "tu comunidad", no "tu cartera de usuarios".
- **Tiempos reales del territorio** — actualización cada 30 min es suficiente, no hay necesidad de tiempo real.
- **Contrastes altos y tipografía grande** — los líderes son en su mayoría adultos; se cumple WCAG AA.

---

## Control de cambios

- **Ancla actualizada:** referencia a `docs/JOIN preliminar.md` v2.4 §5.2.
- **Cabecera UI actualizada:** "PEREIRA COMUNAL 360°" → "JOIN".
- **§2 iniciativas:** "Tutor asignado" → "RAI asignado"; "Conversar con tutor" → "Conversar con RAI".
- **§3 participantes:** "Pendiente validación orientador" → "Pendiente validación RAI".
- **§4 tabla renombrada:** "Dashboard tutor CAFES" → "Panel RAI"; descripción de acciones actualizada.
- **Estado y ancla añadidos** en encabezado.
