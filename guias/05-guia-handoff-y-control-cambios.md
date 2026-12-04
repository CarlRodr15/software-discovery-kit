# Guía 05: Planificación, Handoff a Vibe Coding y Control de Cambios

Esta guía cierra el ciclo pre-código: divide el trabajo en entregas pequeñas, blinda el alcance con el cliente y traspasa un paquete limpio al entorno de programación.

## 1. Por qué planificar por cortes verticales (y no por capas)

- **Mal (por capas):** "Semana 1 todo el backend, Semana 2 todo el frontend". Si algo falla al conectar, descubres el error demasiado tarde.
- **Bien (cortes verticales):** Cada corte entrega una pieza completa y verificable (`BD -> API -> UI -> Prueba crítica`) en una sesión de 1 a 2 horas de Claude Pro, seguida de `git commit` y `/clear`.

Verifica siempre **trazabilidad 100%**: ningún requisito `Must` del SRS puede quedar huérfano sin un corte asignado.

## 2. Estrategia de pruebas pragmática

No malgastes tokens en cobertura unitaria del 100% sobre código trivial. Define desde el plan:
- **Pruebas de integración obligatorias:** Login, validación de roles/anti-IDOR, esquemas `zod` rechazando datos maliciosos y escrituras críticas en BD.
- **Pruebas E2E (Playwright):** Solo 2 o 3 flujos vitales de punta a punta.

## 3. El puente exacto hacia `vibe-coding-kit` (Handoff)

Nunca copies las 40 o 60 páginas del estudio completo al repositorio de programación, porque quemarías tu cupo de Claude Pro leyendo prosa repetida.

Al ejecutar `/generar-handoff`, Claude destila todo en 4 archivos compactos dentro de `casos/<slug>/handoff/`:
1. `CLAUDE.md` (reglas y comandos específicos del proyecto).
2. `SPEC.md` (alcance, RBAC, BD/índices/RLS, endpoints, vistas y RNF sin relleno).
3. `PLAN.md` (lista de cortes verticales ejecutables con checkboxes).
4. `.env.example` (variables requeridas sin valores reales).

**Traspaso en PowerShell al repositorio de código (Fase 4 de `vibe-coding-kit`):**

    copy "$HOME\software-discovery-kit\casos\<slug>\handoff\CLAUDE.md" "$HOME\proyectos\<slug>\CLAUDE.md"
    copy "$HOME\software-discovery-kit\casos\<slug>\handoff\SPEC.md" "$HOME\proyectos\<slug>\SPEC.md"
    copy "$HOME\software-discovery-kit\casos\<slug>\handoff\PLAN.md" "$HOME\proyectos\<slug>\PLAN.md"
    copy "$HOME\software-discovery-kit\casos\<slug>\handoff\.env.example" "$HOME\proyectos\<slug>\.env.example"

## 4. Aprobación con cliente y Control de Cambios (Anti-Scope Creep)

Antes de empezar a programar para un tercero:
1. Genera y entrega `propuesta-cliente.md` (alcance incluido, exclusiones explícitas, entregables y responsabilidades del cliente como entrega de logos, textos, dominios o accesos).
2. Pide confirmación escrita (correo o firma) antes de iniciar el Corte 0.
3. **Si durante el desarrollo piden algo nuevo ("ya que estás ahí..."):**
   - No lo improvises en el código.
   - Regístralo primero como cambio de alcance en `01-brief-y-alcance.md` / `02-requisitos-srs.md`, evalúa impacto en tiempo/costo y decide si entra a una **Fase 2** o reemplaza otro requisito del MVP.