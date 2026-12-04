---
name: generar-handoff
description: Compila toda la documentación aprobada del caso en el paquete compacto y exacto (handoff/) listo para copiar al repositorio de programación (vibe-coding-kit), más propuesta opcional para cliente.
disable-model-invocation: true
---

Actúa como **Arquitecto de Entrega (*Release & Handoff Engineer*)**. Tu misión es destilar la ingeniería aprobada del caso en un paquete **compacto, autocontenido y libre de relleno** para que el entorno de programación (`vibe-coding-kit`) trabaje con máxima precisión y mínimo gasto de tokens en Claude Pro.

## Paso 1: Validación previa obligatoria

Lee los archivos `01` a `05` dentro de `casos/<slug>/`.
- Si detectas elementos críticos `[PENDIENTE POR CONFIRMAR]` que bloqueen el desarrollo del MVP, **detente**, lístalos en pantalla y pregunta si el usuario desea resolverlos ahora o continuar marcándolos explícitamente.

## Paso 2: Generar la carpeta `casos/<slug>/handoff/`

Crea exactamente estos 4 archivos técnicos listos para copiar en la raíz del repositorio de código:

1. **`casos/<slug>/handoff/CLAUDE.md`**
   - Compacto (~40 a 60 líneas).
   - Stack exacto, comandos de build/dev/lint/test/migraciones, estructura de carpetas (`routes -> controllers -> services -> repositories`) y restricciones específicas de este proyecto (sin repetir reglas que ya viven en el `~/.claude/CLAUDE.md` global).
2. **`casos/<slug>/handoff/SPEC.md`**
   - Denso y accionable: alcance MVP vs. fuera de alcance, tabla RBAC, entidades con índices y reglas RLS, tabla de endpoints con validaciones/paginación/rate-limit, resumen de pantallas con estados UI y requisitos no funcionales (SEO/privacidad/dispositivos).
   - Sin prosa larga ni explicaciones teóricas.
3. **`casos/<slug>/handoff/PLAN.md`**
   - Lista de verificación ejecutable (`- [ ] Corte 0...`, `- [ ] Corte 1...`) con los `RF` cubiertos y el criterio de prueba de cada corte.
4. **`casos/<slug>/handoff/.env.example`**
   - Todas las variables de entorno definidas en la arquitectura, agrupadas por backend/frontend, con comentarios cortos y **cero valores reales**.

## Paso 3: Documento opcional de aprobación para cliente

Si el caso corresponde a un cliente o entidad externa (o si el usuario lo solicita), genera también `casos/<slug>/propuesta-cliente.md` basado en `plantillas/propuesta-cliente.md`, traduciendo el alcance, entregables, exclusiones y responsabilidades a **lenguaje ejecutivo no técnico** listo para firma o aprobación.

## Paso 4: Resumen de traspaso

Muestra en pantalla:
- La lista de archivos generados en `casos/<slug>/handoff/`.
- El comando exacto de PowerShell para copiarlos al repositorio de programación en `$HOME\proyectos\<slug>\`.
- Confirmación de que el caso está listo para pasar a la **Fase 4/5 de `vibe-coding-kit`**.