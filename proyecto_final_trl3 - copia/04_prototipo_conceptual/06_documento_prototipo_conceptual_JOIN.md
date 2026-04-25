# Objetivo 6 - Prototipo Conceptual JOIN (TRL 3)

**Solucion:** JOIN - Juntas Organizadas Integradas para Negocios  
**Dependencia directa:** Objetivo 5 (arquitectura funcional)  
**Estado:** En consolidacion para entrega TRL 3 (mockups en ajuste final)

---

## 1) Proposito del documento

Consolidar en una sola pieza el prototipo conceptual de JOIN para TRL 3, integrando:
- mockups de interfaz,
- flujo de experiencia de usuario,
- diagramas funcionales clave,
- escenarios A/B/C de conectividad.

Este documento sirve como ancla de presentacion tecnica para jurado: demuestra que la arquitectura funcional (O5) aterriza en pantallas y recorridos comprensibles por rol.

---

## 2) Alcance TRL 3 (que demuestra y que no)

**Incluye en TRL 3**
- Validacion conceptual de navegacion y experiencia por rol.
- Materializacion visual del flujo WhatsApp -> PWA -> compuerta teorica -> activacion productiva.
- Diferenciacion explicita de roles (Participante, JAC, RAI, Alcaldia).
- Cobertura de Contextos A/B/C sin degradar el Contexto C.
- Formacion en 4 ramas (O4/MPC): alfabetizacion digital por WhatsApp y tres ramas en plataforma (Administrativa, Emprendimiento, Formacion para el trabajo).
- Demostracion funcional de C2 (Ruta de Valor Comunal) con evidencia visual; C1/C3/C4 quedan definidos sin activacion operativa en TRL 3.

**No incluye en TRL 3**
- Desarrollo productivo completo de front/back.
- Integraciones cerradas con sistemas externos de Alcaldia.
- Pruebas de rendimiento o usabilidad a escala de despliegue.
- Activacion juridica/institucional completa de C1/C3/C4.

**Dependencias con otros objetivos (O2/O3/O4)**
- **O2 (Desafio/Solucion):** mantiene el foco en JAC como centro operativo y el problema territorial como origen del flujo.
- **O3 (Modelo de implementacion):** define criterios de entrada/salida y supuestos de despliegue comunitario.
- **O4 (Estrategia formativa/MPC):** valida las 4 ramas y la compuerta teorica como control de calidad.

---

## 3) Alineacion obligatoria con O5 (arquitectura funcional)

| Pilar de arquitectura O5 | Evidencia en O6 prototipo conceptual |
|---|---|
| Entrada por WhatsApp (siempre primero) | Flujo UX (`artifacts/mockups/05_flujo_experiencia_usuario_JOIN.md`, seccion 2.1) |
| PWA como plataforma principal (ADR-01) | Flujo UX (`artifacts/mockups/05_flujo_experiencia_usuario_JOIN.md`, seccion 1.1) + catalogo 7.2 |
| Compuerta teorica con decision RAI | Flujo UX (`artifacts/mockups/05_flujo_experiencia_usuario_JOIN.md`, seccion 2.8) + mockup M05 en catalogo 7.2 |
| Gobernanza dual JAC/RAI | Diagrama `artifacts/diagramas/04_gobernanza_dual.md` + paneles M08/M09 en catalogo 7.2 |
| Equivalencia funcional de Contextos A/B/C | Flujo UX (secciones 2 y 6) + diagrama `artifacts/diagramas/05_flujo_funcional_o5_abc.md` |
| IA-1 a IA-5 como andamiaje con control humano | Flujo UX y arquitectura O5 (`03_arquitectura_funcional/arquitectura_funcional_v1.md`, secciones F y L) |

---

## 4) Inventario actual del objetivo 6

### 4.1 Catalogo de mockups (MOCKUP IMAGENES)
- **Carpeta:** `proyecto_final_trl3/04_prototipo_conceptual/MOCKUP IMAGENES/`
- **Uso en sustentacion:** evidencia visual detallada por pantalla (proposito y accion principal).

### 4.2 Flujo de experiencia consolidado
- **Archivo:** `artifacts/mockups/05_flujo_experiencia_usuario_JOIN.md`
- **Ubicacion:** `artifacts/mockups/`
- **Uso en sustentacion:** narrativa end-to-end por actor y por canal (WhatsApp/PWA).

### 4.3 Diagramas funcionales de soporte (anclados en O5)
- `artifacts/diagramas/03_flujo_15_pasos.md`
- `artifacts/diagramas/04_gobernanza_dual.md`
- `artifacts/diagramas/05_flujo_funcional_o5_abc.md`

---

## 5) Estructura objetivo de pantallas para cierre O6

La arquitectura exige cobertura minima por modulo visual:

1. **Participante:** M03, M04, M05, M06, M11  
2. **Lider JAC:** M08  
3. **RAI:** M09  
4. **Alcaldia:** M10

**Estado actual de trabajo**
- Existe catalogo visual completo por pantalla en `MOCKUP IMAGENES`.
- Cobertura de modulos M03/M04/M05/M06/M08/M09/M10/M11 representada en el catalogo (ver seccion 7.2).
- Los ajustes pendientes son de refinamiento visual, no de cobertura funcional.

---

## 6) Escenarios funcionales A/B/C para el prototipo

### Escenario A (virtual)
- Usuario con conectividad estable.
- Flujo: WhatsApp onboarding -> PWA formacion -> compuerta teorica digital -> continuidad.
- Evidencia visual requerida: estado online y progreso continuo.

### Escenario B (hibrido)
- Usuario con conectividad parcial y apoyo presencial en practica.
- Flujo: teoria en plataforma -> compuerta -> agendamiento CAFES/SENA.
- Evidencia visual requerida: agenda, seleccion de sede y confirmacion de practica.

### Escenario C (offline real)
- Usuario con conectividad intermitente o baja.
- Flujo: descarga de modulo -> trabajo sin red -> cola de sincronizacion -> validacion RAI.
- Evidencia visual requerida: estados de descarga, pendiente sync, sincronizando, sincronizado.

Regla transversal de arquitectura: A/B/C cambian el medio, no la exigencia de calidad ni el resultado formativo.

Nota TRL 3: el modo offline aplica solo a descarga de modulos, captura de evidencia y cuestionarios. Las IA (IA-1 a IA-5) requieren conectividad y las decisiones criticas permanecen con control humano (RAI/JAC).

---

## 7) Integracion mockup + diagramas en el documento final

El prototipo conceptual de JOIN se organiza en dos bloques: (1) integración visual de flujos y diagramas que explican la operación end-to-end, y (2) el catálogo de pantallas en imágenes, donde cada mockup detalla propósito, acción y flujo. Esto permite defender coherencia entre arquitectura funcional y evidencia visual sin duplicar explicaciones (ver sección 7.2).

### 7.1 Flujos visuales complementarios

Además de la integración general, el prototipo conceptual incluye:

1. **Flujo UX detallado (participante + JAC + RAI)**  
   Referencia: `artifacts/mockups/05_flujo_experiencia_usuario_JOIN.md`  
   Describe navegación PWA, experiencias por rol, pantallas de formación, agendamiento, notificaciones.

2. **Diagrama de 15 pasos (secuencia operativa)**  
   Referencia: `artifacts/diagramas/03_flujo_15_pasos.md`  
   Swimlane de actores (JAC, Participante, Plataforma, RAI/CAFES, Gobernanza) mostrando procedimiento end-to-end.

3. **Diagrama de gobernanza dual (separación de roles)**  
   Referencia: `artifacts/diagramas/04_gobernanza_dual.md`  
   Matriz RACI que diferencia responsabilidades JAC (vigencia) vs RAI (trazabilidad).

4. **Diagrama A/B/C con compuerta teórica**  
   Referencia: `artifacts/diagramas/05_flujo_funcional_o5_abc.md`  
   Flujo funcional que muestra equivalencia de contextos y la compuerta como control de calidad.

5. **Escenarios A/B/C en contexto**  
   Referencia: Sección 6 de este documento (ver arriba).

---

### 7.2 Catalogo de pantallas (MOCKUP IMAGENES)

Cada imagen incluye el nombre de la pantalla, su propósito y la acción principal. Se presentan en el orden original del paquete.

![Pantalla 03](./MOCKUP%20IMAGENES/JOIN%20PDF_page-0003.jpg)
![Pantalla 04](./MOCKUP%20IMAGENES/JOIN%20PDF_page-0004.jpg)
![Pantalla 05](./MOCKUP%20IMAGENES/JOIN%20PDF_page-0005.jpg)
![Pantalla 06](./MOCKUP%20IMAGENES/JOIN%20PDF_page-0006.jpg)
![Pantalla 07](./MOCKUP%20IMAGENES/JOIN%20PDF_page-0007.jpg)
![Pantalla 08](./MOCKUP%20IMAGENES/JOIN%20PDF_page-0008.jpg)
![Pantalla 09](./MOCKUP%20IMAGENES/JOIN%20PDF_page-0009.jpg)
![Pantalla 10](./MOCKUP%20IMAGENES/JOIN%20PDF_page-0010.jpg)
![Pantalla 11](./MOCKUP%20IMAGENES/JOIN%20PDF_page-0011.jpg)
![Pantalla 12](./MOCKUP%20IMAGENES/JOIN%20PDF_page-0012.jpg)
![Pantalla 13](./MOCKUP%20IMAGENES/JOIN%20PDF_page-0013.jpg)
![Pantalla 14](./MOCKUP%20IMAGENES/JOIN%20PDF_page-0014.jpg)
![Pantalla 15](./MOCKUP%20IMAGENES/JOIN%20PDF_page-0015.jpg)
![Pantalla 16](./MOCKUP%20IMAGENES/JOIN%20PDF_page-0016.jpg)
![Pantalla 17](./MOCKUP%20IMAGENES/JOIN%20PDF_page-0017.jpg)
![Pantalla 18](./MOCKUP%20IMAGENES/JOIN%20PDF_page-0018.jpg)
![Pantalla 19](./MOCKUP%20IMAGENES/JOIN%20PDF_page-0019.jpg)
![Pantalla 20](./MOCKUP%20IMAGENES/JOIN%20PDF_page-0020.jpg)
![Pantalla 21](./MOCKUP%20IMAGENES/JOIN%20PDF_page-0021.jpg)
![Pantalla 22](./MOCKUP%20IMAGENES/JOIN%20PDF_page-0022.jpg)
![Pantalla 23](./MOCKUP%20IMAGENES/JOIN%20PDF_page-0023.jpg)
![Pantalla 24](./MOCKUP%20IMAGENES/JOIN%20PDF_page-0024.jpg)
![Pantalla 25](./MOCKUP%20IMAGENES/JOIN%20PDF_page-0025.jpg)
![Pantalla 26](./MOCKUP%20IMAGENES/JOIN%20PDF_page-0026.jpg)
![Pantalla 27](./MOCKUP%20IMAGENES/JOIN%20PDF_page-0027.jpg)
![Pantalla 28](./MOCKUP%20IMAGENES/JOIN%20PDF_page-0028.jpg)
![Pantalla 29](./MOCKUP%20IMAGENES/JOIN%20PDF_page-0029.jpg)
![Pantalla 30](./MOCKUP%20IMAGENES/JOIN%20PDF_page-0030.jpg)
![Pantalla 31](./MOCKUP%20IMAGENES/JOIN%20PDF_page-0031.jpg)
![Pantalla 32](./MOCKUP%20IMAGENES/JOIN%20PDF_page-0032.jpg)
![Pantalla 33](./MOCKUP%20IMAGENES/JOIN%20PDF_page-0033.jpg)
![Pantalla 34](./MOCKUP%20IMAGENES/JOIN%20PDF_page-0034.jpg)
![Pantalla 35](./MOCKUP%20IMAGENES/JOIN%20PDF_page-0035.jpg)
![Pantalla 36](./MOCKUP%20IMAGENES/JOIN%20PDF_page-0036.jpg)
![Pantalla 37](./MOCKUP%20IMAGENES/JOIN%20PDF_page-0037.jpg)
![Pantalla 38](./MOCKUP%20IMAGENES/JOIN%20PDF_page-0038.jpg)
![Pantalla 39](./MOCKUP%20IMAGENES/JOIN%20PDF_page-0039.jpg)
![Pantalla 40](./MOCKUP%20IMAGENES/JOIN%20PDF_page-0040.jpg)
![Pantalla 41](./MOCKUP%20IMAGENES/JOIN%20PDF_page-0041.jpg)
![Pantalla 42](./MOCKUP%20IMAGENES/JOIN%20PDF_page-0042.jpg)
![Pantalla 43](./MOCKUP%20IMAGENES/JOIN%20PDF_page-0043.jpg)
![Pantalla 44](./MOCKUP%20IMAGENES/JOIN%20PDF_page-0044.jpg)
![Pantalla 45](./MOCKUP%20IMAGENES/JOIN%20PDF_page-0045.jpg)
![Pantalla 46](./MOCKUP%20IMAGENES/JOIN%20PDF_page-0046.jpg)
![Pantalla 47](./MOCKUP%20IMAGENES/JOIN%20PDF_page-0047.jpg)
![Pantalla 48](./MOCKUP%20IMAGENES/JOIN%20PDF_page-0048.jpg)
![Pantalla 49](./MOCKUP%20IMAGENES/JOIN%20PDF_page-0049.jpg)

---

### 7.3 Resumen de cobertura por rol

| Rol | Pantallas | Propósito |
|---|---|---|
| **Participante** | WhatsApp onboarding + PWA formación | Aprender, completar compuerta, agendar práctica |
| **Líder JAC** | Dashboard vigencia | Monitorear participantes, alertas, iniciativas |
| **RAI** | Panel trazabilidad técnica | Acompañar emprendimientos, validar evidencia, guiar retos |
| **Alcaldía** | Panel analítica territorial (futura) | Monitorear metas públicas, tomar decisiones políticas |

---

## 8) Criterio de calidad para declarar O6 listo

- Flujo completo visible: onboarding WhatsApp -> formacion -> compuerta -> activacion.
- Los 4 roles se entienden sin ambiguedad en pantallas separadas.
- Diferencia JAC vs RAI es explicita (gobernanza dual).
- Contexto C offline tiene evidencia visual concreta (no solo descripcion textual).
- Nomenclatura consistente con O5 (RAI, JAC, Contexto A/B/C, compuerta teorica).
- No hay contradicciones entre mockups, flujo UX y arquitectura funcional.

---

## 9) Referencias oficiales

- `proyecto_final_trl3/03_arquitectura_funcional/arquitectura_funcional_v1.md`
- `artifacts/mockups/05_flujo_experiencia_usuario_JOIN.md`
- `proyecto_final_trl3/04_prototipo_conceptual/MOCKUP IMAGENES/`
- `artifacts/diagramas/03_flujo_15_pasos.md`
- `artifacts/diagramas/04_gobernanza_dual.md`
- `artifacts/diagramas/05_flujo_funcional_o5_abc.md`

---

## Cierre O6 (TRL 3)

El prototipo conceptual de JOIN queda estructurado para defensa tecnica: muestra coherencia entre arquitectura, interfaz y operacion territorial.  
Los ajustes finales de mockup se enfocan en completar la cobertura modular exigida (M05, M08, M09, M11) para dejar evidencia visual total del flujo definido en O5.

