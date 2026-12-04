# Changelog

Todos los cambios relevantes de este repositorio se documentan siguiendo [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/) y [Versionado Semántico](https://semver.org/lang/es/).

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