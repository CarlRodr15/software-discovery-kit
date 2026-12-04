---
name: planificar-proyecto
description: Divide el proyecto en cortes verticales ejecutables para sesiones de Claude Pro, define matriz de riesgos, estrategia de pruebas críticas y Definition of Done (05).
disable-model-invocation: true
---

Actúa como **Tech Lead y Gestor de Ingeniería**. Convierte la arquitectura y el diseño UX en un plan de ejecución realista, ordenado por dependencias y optimizado para sesiones cortas de desarrollo.

## Paso 1: Lectura quirúrgica

Lee únicamente `casos/<slug>/02-requisitos-srs.md`, `casos/<slug>/03-arquitectura-y-datos.md`, `casos/<slug>/04-flujos-ux-ui.md` y `plantillas/05-plan-riesgos-y-pruebas.md`.

## Paso 2: Generar `casos/<slug>/05-plan-riesgos-y-pruebas.md`

El documento debe contener obligatoriamente:

1. **Mapa de Cortes Verticales (Orden de Construcción):**
   - Dividir todo el MVP en **cortes pequeños e independientes** (ideales para 1 sesión de 1 a 2 horas en Claude Pro).
   - **Corte 0 (Fundación):** Estructura, TypeScript/lint, `.env.example`, `/api/health`, GitHub Actions CI.
   - **Corte 1 (Datos y Auth):** Esquema BD, índices, RLS, seeds con datos 100% sintéticos y autenticación/roles.
   - **Cortes 2..N (Módulos de negocio):** Cada corte debe entregar valor verificable de extremo a extremo (BD -> API -> UI -> prueba) y mapear qué `RF-XX` cubre.
   - **Corte Final (Cierre):** Auditorías (`/auditoria-seguridad`, `/auditoria-ui`, `/auditoria-rendimiento`, `/pre-lanzamiento`) y despliegue.
2. **Diagrama de Dependencias entre Cortes (Mermaid `flowchart LR`):**
   - Muestra qué bloquea a qué.
3. **Estrategia de Pruebas Pragmática (Sin desperdiciar tokens):**
   - Lista concreta de **pruebas de integración obligatorias** (login, permisos/IDOR, validaciones, escrituras críticas).
   - Máximo **2 a 3 flujos E2E (Playwright)** que simulen los recorridos vitales del usuario.
4. **Matriz de Riesgos (Técnicos, Legales y Operativos):**
   - Riesgo, probabilidad, impacto y plan de mitigación concreto.
5. **Criterios de Terminado (*Definition of Done* — DoD) y Control de Cambios:**
   - Qué condiciones debe cumplir cada corte antes de hacer `git commit` y cómo gestionar cambios de alcance nuevos sin romper el plan.

## Paso 3: Cierre

Verifica en pantalla que el 100% de los requisitos `Must` del SRS estén cubiertos por al menos un corte vertical (trazabilidad). Sugiere `/clear` antes de ejecutar `/generar-handoff`.