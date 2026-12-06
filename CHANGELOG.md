# Changelog

Todos los cambios relevantes de este repositorio se documentan siguiendo [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/) y [Versionado Semántico](https://semver.org/lang/es/).

## [1.3.0] - 2026-12-05

### Agregado
- **Modo Proyecto Personal (`--modo personal`) y entregable `blueprint-tecnico`:** Nuevo formato limpio sin campos contractuales, sin control documental ni bloque de firmas, pensado para compilar en un único documento técnico (`01` a `05`) todo el levantamiento de apps personales (visión, funciones, arquitectura/BD, diseño UX/UI y plan de cortes verticales).
- **Plantilla `plantillas/ficha-personal.json`:** Ficha técnica liviana (proyecto, autor, tipo de app, stack objetivo, repositorio y estándares técnicos).
- **Hoja limpia automática:** Cuando `modo == "personal"` y no se pasa `--membrete`, el exportador crea un documento Word moderno con encabezado discreto y numeración de página sin caja institucional.
- **Pruebas automatizadas (`scripts/test-kit.py`):** Cobertura CI ampliada a los tres modos (`publico`, `privado` y `personal`/`blueprint-tecnico`), verificando ausencia de campos contractuales y firmas en modo personal.

### Corregido
- **Exportador Word (`scripts/exportar-word.py`):** Limpieza de comillas invertidas Markdown (backticks) en encabezados, negritas, cursivas y cabeceras de tabla, y conversión automática de casillas `[ ]` / `[x]` a `☐` / `☑` dentro de celdas de tabla.

## [1.2.0] - 2026-12-04

### Agregado
- **Infraestructura y archivos (`disenar-arquitectura` + `03-arquitectura-y-datos.md`):** Patrón estándar de subida directa con **Presigned URLs + Cloudflare R2/S3 privado + CORS + limpieza EXIF**, tabla de límites reales de hosting gratuito vs. comercial (Vercel Hobby, Render, Cloudflare Pages) y regla de no construir autenticación casera.
- **Seguridad y austeridad IA (`CLAUDE.md` + `disenar-arquitectura`):** Principio de austeridad IA, aislamiento estricto de contexto IA por usuario/tenant, revocación de sesiones al cambiar clave, anti-enumeración y filtro obligatorio `deleted_at IS NULL` en *soft-delete*.
- **Cumplimiento legal y apps móviles (`levantar-requisitos` + `02-requisitos-srs.md`):** Controles **Ley 1581 de 2012** (casilla sin pre-marcar + log auditable de aceptación, retención/supresión, verificación de licencias de terceros) y requisitos obligatorios de App Store / Google Play (borrado de cuenta in-app, cuenta demo y justificación de permisos).
- **Dirección visual (`disenar-ux` + `04-flujos-ux-ui.md`):** Vocabulario exacto de layouts (*Bento, Split, Masonry, Hero full bleed, Editorial*), lista anti-cliché de diseño IA genérico, mínimo táctil `44x44px`, prevención de FOUT/CLS, no *preloaders* artificiales y canal visible de soporte/PQRS.
- **Guías actualizadas (`00`, `02`, `03`, `04`):** Incorporación de estrategia `/advisor opus` (Sonnet + Opus + Haiku) y estándares de v1.2.0.

## [1.1.0] - 2026-12-04

### Agregado
- **Motor local de exportación a Word (`scripts/exportar-word.py`):** Compila archivos Markdown en documentos `.docx` 100% editables con portada institucional o comercial, control documental, marco normativo, tablas estilizadas, cajas de notas y bloque de firmas.
- **Compatibilidad universal con membretes de Word:** Soporte para plantillas creadas en Microsoft Word en español o inglés, incluso sin estilos predefinidos (`Heading` / `Título` / listas), preservando niveles de esquema (`outlineLvl`) para Tabla de Contenido y Panel de Navegación.
- **Soporte dual Sector Público / Sector Privado (`plantillas/ficha-entregable.json`):** Metadatos contractuales estatales (Entidad, N° de Contrato, Objeto, Obligación, Supervisión) y normativa colombiana (Gobierno Digital, MSPI, Ley 1581 de 2012, NTC 5854 / WCAG 2.1 AA, OWASP) o modo comercial privado.
- **Sistema de membretes intercambiables (`plantillas/word/membrete-base.docx`):** Molde genérico editable con numeración automática `Página X de Y`, guía `LEEME-MEMBRETE.md` y protección en `.gitignore` para membretes privados.
- **Renderizado opcional de diagramas Mermaid a PNG (`--mermaid`):** Incrusta diagramas técnicos como imágenes nítidas dentro del Word.
- **7° Skill (`/generar-entregable-word`) y Guía `06-guia-entregables-formales-word.md`.**
- **Entorno de pruebas automatizado (`scripts/test-kit.py` + `.github/workflows/ci.yml`):** Valida estructura, UTF-8 sin BOM, privacidad en `casos/` y exportación real en modo público y privado antes de integrar `dev` en `main`.
- **Presentación profesional del repositorio:** `README.md` renovado con badges e indicador de CI, `LICENSE` MIT, `CHANGELOG.md` y `CONTRIBUTING.md`.

### Cambiado
- Actualización de `CLAUDE.md`, `guias/00-arquitectura-del-estudio.md` y `.gitignore` para cubrir el flujo de 7 etapas, exportación Word, privacidad de membretes y flujo de ramas `dev -> main`.

## [1.0.0] - 2026-12-04

### Agregado
- Estructura inicial del Estudio de Ingeniería Pre-Programación (`CLAUDE.md` + 6 skills bajo demanda con `disable-model-invocation: true`).
- 6 guías metodológicas paso a paso (`guias/00` a `guias/05`).
- 7 plantillas maestras en Markdown y Mermaid (`plantillas/00` a `plantillas/05` y `propuesta-cliente.md`).
- Empaquetado compacto `handoff/` compatible con `vibe-coding-kit`.