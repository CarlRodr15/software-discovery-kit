# Guía 00: Arquitectura y Operación del Estudio Pre-Programación

Esta guía define cómo operar el repositorio `software-discovery-kit` para convertir una idea informal o la necesidad de un cliente en ingeniería completa y verificable antes de escribir código.

## 1. Principio rector: dos entornos separados

- **Estudio Pre-Código (`software-discovery-kit`):** Piensa, entrevista, cuestiona, diseña y documenta. **Cero código de aplicación.**
- **Fábrica de Programación (`vibe-coding-kit`):** Construye el software en cortes verticales, prueba, audita y despliega a partir del paquete `handoff/`.

Separar ambos mundos evita que la IA improvise arquitectura sobre la marcha y ahorra hasta la mitad de tu cuota de Claude Pro en retrabajo.

## 2. Cómo iniciar un caso nuevo

Cada cliente o proyecto propio vive en una carpeta aislada dentro de `casos/`:

    mkdir "$HOME\software-discovery-kit\casos\mi-proyecto\insumos" -Force

Si recibes PDFs, Word, Excel o presentaciones del cliente, conviértelos primero a Markdown limpio con `markitdown` antes de abrir Claude:

    markitdown "propuesta.pdf" -o "$HOME\software-discovery-kit\casos\mi-proyecto\insumos\propuesta.md"

*(Limpia portadas o páginas de relleno del `.md` resultante para ahorrar tokens).*

## 3. Cómo usar este estudio con $0 (Claude Free) vs. Claude Pro

- **Con Claude Free ($0):** Abre `claude.ai`, copia las instrucciones del archivo `.claude/skills/<etapa>/SKILL.md`, pega los insumos del caso y guarda el resultado en tu carpeta `casos/<slug>/`.
- **Con Claude Pro (Claude Code):** Abre `$HOME\software-discovery-kit` en VS Code o PowerShell, invoca el skill (`/entrevista-cliente`, `/levantar-requisitos`, etc.) y ejecuta `/clear` al terminar cada etapa.

## 4. Orden obligatorio de las 6 etapas

1. **Descubrimiento (`/entrevista-cliente`):** Extraer verdad del negocio (Modo A: cliente externo; Modo B: idea propia).
2. **Requisitos (`/levantar-requisitos`):** Brief de alcance + SRS + Matriz RBAC + Historias de usuario.
3. **Arquitectura (`/disenar-arquitectura`):** Stack (ADRs) + Diagramas Mermaid + BD con índices/RLS + Contrato API + Amenazas.
4. **UX/UI (`/disenar-ux`):** Mapa de vistas + Flujos + 4 estados obligatorios + Tokens + Accesibilidad.
5. **Planificación (`/planificar-proyecto`):** Cortes verticales + Pruebas críticas + Matriz de riesgos + DoD.
6. **Traspaso (`/generar-handoff`):** Compilar `handoff/` liviano para el repositorio de código + propuesta ejecutiva opcional.

## 5. Regla de oro de economía de tokens

- Ejecuta `/clear` entre cada una de las 6 etapas.
- Usa **Sonnet** para casi todo; reserva **Opus** solo si la arquitectura de datos o las reglas de negocio son inusualmente complejas.
- Nunca dejes pasar puntos `[PENDIENTE POR CONFIRMAR]` críticos a la fase de código.