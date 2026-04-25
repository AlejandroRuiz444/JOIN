# Prototipo IA-1 · Tutor JAC conversacional

**Propósito:** prototipo TRL 3 del servicio IA-1 que demuestra los pasos 2, 3 y 4 del procedimiento v2.1.
**Base tecnológica propuesta:** LangGraph (grafo de estados) + modelo LLM + RAG sobre contenidos + WhatsApp Cloud API.

Esta carpeta contiene el prompt de sistema, el grafo de conversación y los casos de prueba con conversaciones esperadas por escenario.

## Archivos

| Archivo | Contenido |
|---|---|
| `01_system_prompt.md` | Prompt maestro del Tutor JAC con reglas inviolables y ejemplos |
| `02_grafo_conversacion.md` | Grafo LangGraph del perfilamiento + contenido diario |
| `03_casos_prueba.md` | Casos representativos (A, B, C) con conversaciones validadas |
| `04_herramientas.md` | Definición de las `tools` que el agente puede usar |

## Criterios de validación TRL 3

- Cobertura conversacional completa de los 4 pilares de perfilamiento (conectividad, horarios, intereses, madurez).
- Clasificación correcta del escenario (A/B/C) en ≥90% de casos de prueba.
- Generación de eventos de dominio documentados en `CONTRATOS_SERVICIOS_IA.md`.
- Respeto a las 8 reglas inviolables del prompt de sistema.
