# Diagrama de Contexto (C4 · Nivel 1) — JOIN

**Solución:** JOIN · Juntas Organizadas Integradas para Negocios
**Estado:** EN_REVISIÓN
**Propósito:** mostrar el sistema desde afuera: qué actores lo usan, con qué propósito, y qué sistemas externos toca.
**Ancla principal:** `docs/JOIN preliminar.md` v2.4 · §5 (Arquitectura de la solución)  
**Glosario:** `docs/GLOSARIO.md` — fuente única de nomenclatura JOIN/RAI/Nodo/Contextos A-B-C

> **Disciplina TRL 3:** diagrama conceptual del ecosistema. Los actores y sistemas externos están definidos en diseño; las integraciones se concretarán en TRL 4+.

---

## 1. Diagrama

```mermaid
C4Context
    title Contexto — JOIN (TRL 3)

    Person(lider, "Líder / Dignatario JAC", "Perfila, moviliza, monitorea vigencia comunitaria")
    Person(participante, "Participante comunal", "Accede a formación en escenarios A/B/C")
    Person(rai, "RAI (Rol de Acompañamiento Institucional)", "Recaracteriza emprendimientos, guía retos, valida evidencia, define indicadores de formación teórica")
    Person(funcionario, "Funcionario Alcaldía", "Usa analítica territorial para política pública")
    Person(nodo, "Miembro Nodo Cuádruple Hélice", "Alcaldía + UTP + CAFES/SENA + Comunidad + Empresa")

    System(join, "JOIN", "Ecosistema digital: WhatsApp + plataforma + IA + dashboards")

    System_Ext(wa, "WhatsApp Business API", "Canal conversacional principal")
    System_Ext(cafes, "CAFES / SENA", "Entidad que provee el RAI; acompañamiento presencial y certificación")
    System_Ext(fondos, "Fondo Emprender / FONAC / Comunal Despega", "Rutas de escalamiento productivo")
    System_Ext(alcaldia, "Sistemas Alcaldía", "Reportes, indicadores, metas públicas")
    System_Ext(openai, "Proveedor LLM", "Modelos para Tutor, Matchmaking, Caracterizador, Asistente, Analítica")

    Rel(lider, join, "Perfila participantes, moviliza, monitorea")
    Rel(participante, join, "Formación implícita diaria, cuestionarios, evidencias")
    Rel(rai, join, "Recaracteriza, envía guías de retos, valida documentos, define indicadores")
    Rel(funcionario, join, "Consulta tablero territorial, descarga reportes")
    Rel(nodo, join, "Decide asignaciones y escalamientos mensuales")

    Rel(join, wa, "Entrega contenido diario, recibe respuestas")
    Rel(join, cafes, "Movilización de grupos aprobados, asignación de RAI")
    Rel(join, fondos, "Postulación asistida de emprendimientos aprobados")
    Rel(join, alcaldia, "Exporta indicadores y trazabilidad")
    Rel(join, openai, "Inferencia IA-1 a IA-5")
```

---

## 2. Actores humanos

| Actor | Responsabilidad | Pasos del flujo donde interviene |
|---|---|---|
| Líder / Dignatario JAC | Perfila, moviliza grupos, envía foto/cuestionario físico, vigila vigencia | 1, 2, 3, 9, 10, 15 |
| Participante comunal | Consume formación implícita, completa cuestionarios, entrega evidencia | 4, 6, 7, 8, 9, 13 |
| RAI (Rol de Acompañamiento Institucional) | Recaracteriza, envía guía de retos, valida documentos, define indicador teórico, valida cuestionarios físicos, aprueba salida | 6, 9, 12, 13, 14, 15 |
| Funcionario Alcaldía | Consulta dashboard territorial, reporta al Concejo | 5, 15 |
| Miembro Nodo Cuádruple Hélice | Decide asignaciones y escalamientos en mesa mensual | 12, 14 |

> **Nota sobre el RAI:** el RAI consolida las funciones que en versiones anteriores estaban distribuidas entre "Tutor CAFES" (acompañamiento técnico) y "Orientador/Educador" (indicadores pedagógicos). Ambas son subroles del mismo Rol de Acompañamiento Institucional según `docs/JOIN preliminar.md` v2.4 §4.3.

## 3. Sistemas externos

| Sistema | Uso | Protocolo |
|---|---|---|
| WhatsApp Business API | Canal principal de entrada y entrega diaria | Webhooks + Cloud API |
| CAFES / SENA | Proveedor institucional del RAI; certificación y acompañamiento presencial; backbone institucional | Integración documental + convenios |
| Fondo Emprender / FONAC / Comunal Despega | Destino de emprendimientos aprobados por el RAI | Exportación de expediente |
| Sistemas Alcaldía | Trazabilidad de metas y reporte al Concejo | Export CSV / API interna |
| Proveedor LLM | Inferencia de los 5 servicios IA | HTTPS + API keys |

## 4. Fronteras del sistema

- **Dentro:** plataforma web, bot WhatsApp, dashboards (JAC + RAI + Alcaldía), servicios IA-1 a IA-5, almacenamiento de contenidos y evidencia.
- **Fuera:** certificación oficial (CAFES/SENA), otorgamiento de fondos (Fondo Emprender, FONAC), reglas pedagógicas del indicador teórico (las define el RAI, el sistema las aplica).

---

## Control de cambios

- **Título normalizado:** "Pereira Comunal 360°" → "JOIN" en encabezado y en nodo `System`.
- **Ancla actualizada:** referencia a `docs/JOIN preliminar.md` v2.4 §5.
- **Actores unificados:** `Person(tutor, "Tutor CAFES")` y `Person(orientador, "Orientador/Educador")` fusionados en `Person(rai, "RAI (Rol de Acompañamiento Institucional)")` con descripción ampliada que cubre ambas funciones.
- **Sistema externo CAFES actualizado:** descripción ajustada para reflejar que CAFES/SENA es la entidad proveedora del RAI, no el rol en sí.
- **§4 fronteras actualizadas:** "reglas pedagógicas las define el orientador" → "las define el RAI".
- **Nota explicativa añadida** en §2 sobre la unificación del rol RAI.
- **Estado y disciplina TRL 3 añadidos** en encabezado.
