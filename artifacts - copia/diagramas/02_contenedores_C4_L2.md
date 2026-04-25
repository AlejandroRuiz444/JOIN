# Diagrama de Contenedores (C4 · Nivel 2) — JOIN

**Solución:** JOIN · Juntas Organizadas Integradas para Negocios
**Estado:** EN_REVISIÓN
**Propósito:** desglosar el sistema en contenedores desplegables (apps, servicios, bases de datos, colas), con protocolos de comunicación.
**Ancla principal:** `docs/JOIN preliminar.md` v2.4 · §5.2 (Capa digital institucional) y `docs/CONTRATOS_SERVICIOS_IA.md`  
**Glosario:** `docs/GLOSARIO.md` — fuente única de nomenclatura JOIN/RAI/Nodo/Contextos A-B-C

> **Disciplina TRL 3:** arquitectura conceptual de contenedores. Las tecnologías nombradas son decisiones de diseño validables en TRL 4+; no implican despliegue existente.

---

## 1. Diagrama

```mermaid
C4Container
    title Contenedores — JOIN

    Person(lider, "Líder JAC")
    Person(participante, "Participante")
    Person(rai, "RAI")
    Person(funcionario, "Funcionario Alcaldía")

    System_Boundary(join, "JOIN") {
        Container(bot, "Bot Conversacional", "Node.js + WhatsApp Cloud API", "Entrada única; orquesta perfilamiento, contenido diario, validación")
        Container(web, "Plataforma Web Responsiva", "Next.js 14", "Dashboards JAC, RAI, Alcaldía; carga de evidencia; cuestionarios virtuales")
        Container(api, "API Central", "NestJS + REST/GraphQL", "Orquesta dominios: JAC, participantes, iniciativas, emprendimientos, evidencia")

        Container(ia1, "IA-1 Tutor JAC", "LLM orquestado (LangGraph)", "Perfilamiento conversacional + asistencia 24/7 (Pasos 2, 3, 4)")
        Container(ia2, "IA-2 Matchmaking Motor", "Embeddings + reglas", "Agrupa personas con intereses similares (Paso 10)")
        Container(ia3, "IA-3 Caracterizador", "LLM + formulario dinámico", "Apoya al RAI en recaracterización del emprendimiento (Paso 12)")
        Container(ia4, "IA-4 Asistente Postulación", "LLM + templates", "Prepara expediente Fondo Emprender/FONAC (Paso 14)")
        Container(ia5, "IA-5 Analítica Territorial", "SQL + modelos predictivos", "Alertas, tendencias y reportes (Pasos 5, 15)")

        ContainerDb(db, "Base de datos relacional", "PostgreSQL 16", "JAC, participantes, módulos, iniciativas, emprendimientos, evidencia")
        ContainerDb(cache, "Cache + colas", "Redis + BullMQ", "Sesiones bot, jobs de contenido diario, notificaciones")
        ContainerDb(blob, "Almacenamiento de objetos", "S3-compatible", "Contenidos teóricos descargables, evidencia fotográfica, cuestionarios escaneados")
        ContainerDb(vector, "Vector store", "pgvector / Qdrant", "Embeddings para matchmaking y RAG del Tutor JAC")

        Container(etl, "ETL offline sync", "Worker scheduled", "Reconciliación Escenario C: foto/cuestionario físico → base central")
    }

    System_Ext(wa, "WhatsApp Business API")
    System_Ext(llm, "Proveedor LLM")
    System_Ext(cafes, "CAFES / SENA")
    System_Ext(fondos, "Fondos (Emprender / FONAC)")

    Rel(lider, bot, "Perfila, envía fotos de cuestionario físico", "WhatsApp")
    Rel(participante, bot, "Recibe contenido diario, responde cuestionarios", "WhatsApp")
    Rel(lider, web, "Consulta dashboard JAC, vigencia de emprendimientos", "HTTPS")
    Rel(rai, web, "Recaracteriza, valida evidencia, aprueba guía de retos", "HTTPS")
    Rel(funcionario, web, "Consulta analítica territorial", "HTTPS")

    Rel(bot, wa, "Envía/recibe mensajes", "Cloud API webhooks")
    Rel(bot, api, "Persiste perfilamientos, progreso, eventos", "REST")
    Rel(bot, ia1, "Delega diálogo y perfilamiento", "RPC")
    Rel(web, api, "CRUD + consultas", "REST/GraphQL")

    Rel(api, db, "Lee/escribe", "SQL")
    Rel(api, cache, "Sesión, locks, colas", "Redis protocol")
    Rel(api, blob, "Sube/lee archivos", "S3 API")
    Rel(api, ia2, "Solicita grupos candidatos", "RPC")
    Rel(api, ia3, "Inicia recaracterización", "RPC")
    Rel(api, ia4, "Genera expediente postulación", "RPC")
    Rel(api, ia5, "Consulta indicadores y alertas", "RPC")

    Rel(ia1, llm, "Inferencia", "HTTPS")
    Rel(ia2, vector, "Similaridad", "pgvector")
    Rel(ia3, llm, "Inferencia", "HTTPS")
    Rel(ia4, llm, "Inferencia", "HTTPS")
    Rel(ia5, db, "Agregaciones", "SQL")

    Rel(etl, blob, "Procesa foto/cuestionario físico", "S3 API")
    Rel(etl, api, "Reconcilia progreso offline", "REST")

    Rel(api, cafes, "Movilización, certificación, asignación de RAI", "integración documental")
    Rel(api, fondos, "Exporta expediente aprobado", "export + manual")
```

---

## 2. Responsabilidad por contenedor

| Contenedor | Pasos del flujo | Lenguaje / runtime | Justificación |
|---|---|---|---|
| Bot Conversacional | 2, 3, 4, 6, 9, 13 | Node.js | Baja latencia, ecosistema maduro para WhatsApp Cloud API |
| Plataforma Web | 5, 7, 8, 12, 13, 14, 15 | Next.js 14 | SSR, responsive, offline-first con Service Workers |
| API Central | Todas | NestJS | Modularidad por dominio, DTOs fuertes, OpenAPI |
| IA-1 Tutor JAC | 2, 3, 4 | LangGraph | Grafo de perfilamiento + RAG sobre contenidos |
| IA-2 Matchmaking | 10 | Embeddings | Agrupa por intereses + sector + madurez |
| IA-3 Caracterizador | 12 | LLM + forms | Apoya al RAI en la entrevista; construye ficha de recaracterización |
| IA-4 Asistente Postulación | 14 | LLM + templates | Rellena plantillas oficiales con datos trazables |
| IA-5 Analítica Territorial | 5, 15 | SQL + ML | Alertas, segmentación de JAC, proyección de cumplimiento |
| PostgreSQL | Todas | 16 | Transaccional, pgvector opcional |
| Redis + BullMQ | 4, 5 | — | Jobs programados para "tirar información diaria" |
| Object storage | 7, 8, 9, 13 | S3-compatible | Contenido descargable + evidencia fotográfica |
| Vector store | 3, 10 | pgvector / Qdrant | Similaridad semántica de intereses e iniciativas |
| ETL offline sync | 9 | Worker | Reconciliación Escenario C (foto → registro estructurado) |

## 3. Decisiones de arquitectura clave

1. **Offline-first para Escenario C:** los contenidos se empaquetan como ZIP descargable; el progreso se reconcilia cuando vuelve la conectividad. Foto/cuestionario físico pasan por OCR + validación del RAI.
2. **WhatsApp como canal principal, web como complemento:** el líder JAC vive en WhatsApp; el RAI y los funcionarios en la plataforma web.
3. **API Central como punto único de verdad:** ningún contenedor escribe directo a BD salvo la API; simplifica auditoría.
4. **Servicios IA desacoplados:** cada uno tiene su propia interfaz; se pueden sustituir por proveedor diferente sin romper el resto.
5. **Colas para "capacitación implícita diaria":** BullMQ programa el envío por participante según su perfil y escenario.

## 4. Límites operativos de la fase piloto

- **10 JAC (una por comuna)**, aproximadamente 500 participantes.
- Un solo proveedor LLM al arranque, con abstracción para cambiar.
- Dashboard Alcaldía en modo read-only con export CSV (integración profunda queda para fase 2).
- ETL offline reconcilia en batches diarios, no tiempo real.

---

## Control de cambios

- **Título normalizado:** "Pereira Comunal 360°" → "JOIN" en encabezado y en `title` del diagrama C4Container.
- **Ancla actualizada:** referencia a `docs/JOIN preliminar.md` v2.4 §5.1 y `docs/CONTRATOS_SERVICIOS_IA.md`.
- **Actor unificado:** `Person(tutor, "Tutor CAFES")` → `Person(rai, "RAI")` en diagrama y en todas las relaciones (`Rel(tutor,...)` → `Rel(rai,...)`).
- **IA-3 descripción actualizada:** "Recaracteriza emprendimiento con tutor" → "Apoya al RAI en recaracterización del emprendimiento".
- **Rel(api, cafes) actualizada:** "asignación tutor" → "asignación de RAI".
- **§3 decisión 1 actualizada:** "validación del orientador" → "validación del RAI".
- **§3 decisión 2 actualizada:** "los tutores y funcionarios" → "el RAI y los funcionarios".
- **§4 límite del piloto corregido:** "3 JAC piloto, ~150 participantes" → "10 JAC (una por comuna), aproximadamente 500 participantes", alineado con `docs/JOIN preliminar.md` v2.4 §12.3.
- **Estado y disciplina TRL 3 añadidos** en encabezado.
