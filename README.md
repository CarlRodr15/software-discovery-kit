# Software Discovery Kit — Estudio de Ingeniería Pre-Programación

Repositorio metodológico y operativo para levantar requerimientos, diseñar arquitectura, modelar datos, definir UX/UI y planificar proyectos de software **antes de escribir una sola línea de código**.

Su salida final (`handoff/`) conecta de forma directa con el entorno de desarrollo (`vibe-coding-kit`).

## Flujo de trabajo (6 etapas)

    Idea / Cliente (lenguaje natural, PDFs, audios)
       |
       +-- 1. /entrevista-cliente    -> 00-cuestionario-cliente.md (o entrevista guiada)
       +-- 2. /levantar-requisitos   -> 01-brief-y-alcance.md + 02-requisitos-srs.md
       +-- 3. /disenar-arquitectura  -> 03-arquitectura-y-datos.md (Mermaid + RLS + API)
       +-- 4. /disenar-ux            -> 04-flujos-ux-ui.md (Vistas + Estados + A11y)
       +-- 5. /planificar-proyecto   -> 05-plan-riesgos-y-pruebas.md (Cortes verticales)
       +-- 6. /generar-handoff       -> handoff/ (CLAUDE.md, SPEC.md, PLAN.md, .env.example)
                                         |
                                         v
                             [ Entorno Vibe Coding ]

## Estructura del repositorio

    software-discovery-kit/
    |-- CLAUDE.md
    |-- .gitignore
    |-- .claude/
    |   +-- skills/
    |       |-- entrevista-cliente/SKILL.md
    |       |-- levantar-requisitos/SKILL.md
    |       |-- disenar-arquitectura/SKILL.md
    |       |-- disenar-ux/SKILL.md
    |       |-- planificar-proyecto/SKILL.md
    |       +-- generar-handoff/SKILL.md
    |-- guias/
    |   |-- 00-arquitectura-del-estudio.md
    |   |-- 01-guia-descubrimiento-y-entrevistas.md
    |   |-- 02-guia-ingenieria-de-requisitos.md
    |   |-- 03-guia-arquitectura-datos-y-seguridad.md
    |   |-- 04-guia-ux-ui-y-prototipado.md
    |   +-- 05-guia-handoff-y-control-cambios.md
    |-- plantillas/
    |   |-- 00-cuestionario-cliente.md
    |   |-- 01-brief-y-alcance.md
    |   |-- 02-requisitos-srs.md
    |   |-- 03-arquitectura-y-datos.md
    |   |-- 04-flujos-ux-ui.md
    |   |-- 05-plan-riesgos-y-pruebas.md
    |   +-- propuesta-cliente.md
    +-- casos/
        +-- <slug-proyecto>/
            |-- insumos/          # Notas, transcripciones y PDFs convertidos con markitdown
            |-- 00..05-*.md       # Documentación técnica viva del proyecto
            +-- handoff/          # Paquete final listo para copiar al repo de código

## Compatibilidad (Claude Free y Claude Pro)

- **Antes de activar Claude Pro ($0):** Usa las guías y plantillas manualmente en el chat web de `claude.ai` pegando el contenido del `SKILL.md` correspondiente.
- **Con Claude Pro (Claude Code):** Abre esta carpeta en VS Code o PowerShell e invoca cada skill con `/entrevista-cliente`, `/levantar-requisitos`, etc. Todos tienen `disable-model-invocation: true` para no gastar tokens hasta que los llames.