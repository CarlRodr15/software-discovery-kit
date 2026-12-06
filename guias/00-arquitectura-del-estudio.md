# Guía 00: Arquitectura y Operación del Estudio Pre-Programación

Esta guía define cómo operar el repositorio `software-discovery-kit` para convertir una idea informal o la necesidad de un cliente/entidad en ingeniería verificable y evidencias contractuales editables antes de escribir código.

## 1. Principio rector: dos entornos separados

- **Estudio Pre-Código (`software-discovery-kit`):** Entrevista, cuestiona, diseña, documenta y genera entregables formales en Word (`.docx`). **Cero código de aplicación.**
- **Fábrica de Programación (`vibe-coding-kit`):** Construye el software en cortes verticales, prueba, audita y despliega a partir del paquete compacto `handoff/`.

Separar ambos mundos evita que la IA improvise arquitectura sobre la marcha y ahorra hasta la mitad de tu cuota de Claude Pro en retrabajo.

## 2. Cómo iniciar un caso nuevo

Cada cliente, entidad o proyecto propio vive aislado dentro de `casos/` (carpeta ignorada por `.gitignore` para proteger confidencialidad):

    New-Item -ItemType Directory -Force -Path "$HOME\software-discovery-kit\casos\mi-proyecto\insumos" | Out-Null
    Copy-Item "$HOME\software-discovery-kit\plantillas\ficha-entregable.json" "$HOME\software-discovery-kit\casos\mi-proyecto\ficha-entregable.json"

Si recibes PDFs, Word, Excel o presentaciones del cliente, conviértelos primero a Markdown limpio con `markitdown` antes de abrir Claude:

    markitdown "propuesta.pdf" -o "$HOME\software-discovery-kit\casos\mi-proyecto\insumos\propuesta.md"

*(Limpia portadas o páginas de relleno del `.md` resultante para ahorrar tokens).*

## 3. Cómo usar este estudio con $0 (Claude Free) vs. Claude Pro

- **Con Claude Free ($0):** Abre `claude.ai`, copia las instrucciones del archivo `.claude/skills/<etapa>/SKILL.md`, pega los insumos del caso y guarda el resultado en `casos/<slug>/`. El exportador a Word (`scripts/exportar-word.py`) funciona 100% local sin pagar suscripción.
- **Con Claude Pro (Claude Code):** Abre `$HOME\software-discovery-kit` en VS Code o PowerShell, invoca cada skill (`/entrevista-cliente`, `/levantar-requisitos`, etc.) y ejecuta `/clear` al terminar cada etapa.

## 4. Orden de las 7 etapas

1. **Descubrimiento (`/entrevista-cliente`):** Extraer verdad del negocio (Modo A: cliente/entidad; Modo B: idea propia).
2. **Requisitos (`/levantar-requisitos`):** Brief de alcance + SRS + Matriz RBAC + Historias de usuario en Gherkin.
3. **Arquitectura (`/disenar-arquitectura`):** Stack (ADRs) + Diagramas Mermaid + BD con índices/RLS + Contrato API + Amenazas.
4. **UX/UI (`/disenar-ux`):** Mapa de vistas + Flujos + 4 estados obligatorios + Tokens + Accesibilidad (WCAG 2.1 AA / NTC 5854).
5. **Planificación (`/planificar-proyecto`):** Cortes verticales + Pruebas críticas + Matriz de riesgos + DoD.
6. **Traspaso técnico (`/generar-handoff`):** Compilar `handoff/` liviano para el repositorio de código + propuesta comercial opcional.
7. **Entregables formales (`/generar-entregable-word`):** Compilar `.docx` 100% editable con membrete institucional o comercial (evidencia contractual).

## 5. Flujo de ramas y entorno de pruebas del repositorio

Cuando actualices skills, guías, plantillas o el motor de exportación en este repositorio, nunca subas directo a `main`:

1. **Trabaja siempre en la rama `dev`:** `git checkout dev`
2. **Valida en local antes de subir:** `python scripts/test-kit.py` (verifica estructura, UTF-8 sin BOM, privacidad en `casos/` y exportación real en modo público y privado). Si quieres revisar visualmente los `.docx`, usa `--guardar-demo` y elimina `casos/demo-visual/` al terminar.
3. **Sube a `dev` y espera el CI:** `git push origin dev` ejecuta automáticamente GitHub Actions (`.github/workflows/ci.yml`).
4. **Integra a `main` solo en verde:** Abre un Pull Request de `dev` hacia `main` y haz merge únicamente cuando todas las pruebas pasen.

## 6. Regla de oro de economía de tokens

- Ejecuta `/clear` entre cada una de las etapas.
- Usa **Sonnet** para casi todo; reserva **Opus** solo si la arquitectura de datos o las reglas de negocio son inusualmente complejas.
- Nunca dejes pasar puntos `[PENDIENTE POR CONFIRMAR]` críticos a la fase de código ni a un entregable contractual firmado.

### Estrategia de Modelos (`/advisor opus`) y Austeridad IA
- En sesiones de **Claude Code (Plan Pro)**, activa `/advisor opus` para combinar los tres modelos: **Sonnet** redacta y ejecuta el trabajo diario, **Opus** asesora únicamente en decisiones complejas de arquitectura o revisión final, y **Haiku** corre tareas ligeras de búsqueda/lectura.
- Aplica siempre **Austeridad IA** en tus diseños: no incorpores llamadas a modelos de IA donde una regla determinista o consulta SQL resuelve el requisito con menor costo y mayor confiabilidad.

### Tres Modos de Operación (Público, Privado y Personal)
- **`publico`:** Evidencia contractual formal para entidades del Estado (membrete, contrato, supervisor, marco normativo MinTIC/MSPI/Ley 1581/NTC 5854 y bloque de firmas).
- **`privado`:** Propuesta y especificación técnica para empresas o clientes externos (alcance, hitos y control de cambios con firmas).
- **`personal` (`blueprint-tecnico`):** Modo ligero para proyectos propios: cero campos de contrato, cero bloque de firmas, hoja técnica limpia y documento único (`01` a `05`) listo para diseñar y programar la aplicación.
