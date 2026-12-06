<div align="center">

# Software Discovery Kit

### Estudio de Ingeniería Pre-Programación asistido por IA (Sector Público, Privado y Proyectos Personales)

Metodología, skills para **Claude Code**, plantillas en Markdown/Mermaid y motor local de exportación a **Microsoft Word (`.docx`) membretado** para levantar requerimientos, diseñar arquitectura, modelar seguridad y producir **evidencias contractuales formales** antes de escribir una sola línea de código.

[![CI Validación](https://github.com/CarlRodr15/software-discovery-kit/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/CarlRodr15/software-discovery-kit/actions/workflows/ci.yml)
[![Versión](https://img.shields.io/badge/versi%C3%B3n-1.3.0-1B365D?style=flat-square)](https://github.com/CarlRodr15/software-discovery-kit/releases)
[![Licencia MIT](https://img.shields.io/badge/licencia-MIT-0F766E?style=flat-square)](LICENSE)
[![Claude Code](https://img.shields.io/badge/Claude_Code-7_Skills_Ready-D97706?style=flat-square)](.claude/skills)
[![Python](https://img.shields.io/badge/Python-3.12%2B_%7C_python--docx-2563EB?style=flat-square&logo=python&logoColor=white)](scripts/exportar-word.py)
[![Enfoque](https://img.shields.io/badge/Enfoque-P%C3%BAblico_%7C_Privado_%7C_Personal-475569?style=flat-square)](#-entregables-formales-en-word-evidencia-contractual)

[![Estándares](https://img.shields.io/badge/Cumplimiento-Gobierno_Digital_%7C_MSPI_%7C_Ley_1581_%7C_NTC_5854_%7C_OWASP-334155?style=flat-square)](guias/06-guia-entregables-formales-word.md)

[Flujo de Trabajo](#-flujo-de-trabajo-completo) •
[Skills](#-catálogo-de-skills-7-etapas) •
[Entregables Word](#-entregables-formales-en-word-evidencia-contractual) •
[Pruebas y CI](#-entorno-de-pruebas-y-flujo-de-ramas) •
[Inicio Rápido](#-inicio-rápido) •
[Autor](#-autor)

</div>

---

## ¿Qué problema resuelve?

En proyectos de software asistidos por IA (*vibe coding*) y en contratos de tecnología, el **80% de los sobrecostos, brechas de seguridad y retrabajo** nacen al empezar a programar con requisitos ambiguos.

Este repositorio separa el **Estudio de Ingeniería Pre-Código** de la **Fábrica de Programación**, logrando dos salidas concretas desde una sola fuente de verdad:

1. **Evidencias formales editables en Microsoft Word (`.docx`)** con membrete institucional o comercial, portada contractual, control documental, marco normativo, diagramas incrustados y bloque de firmas (para supervisión estatal o aprobación comercial).
2. **Paquete técnico compacto (`handoff/`)** optimizado en tokens para alimentar directamente al entorno de desarrollo hermano [**`vibe-coding-kit`**](https://github.com/CarlRodr15/vibe-coding-kit).

---

## Flujo de Trabajo Completo

```mermaid
flowchart TB
    IN["Idea / Cliente / Entidad<br/>(Lenguaje natural, audios, PDFs via markitdown)"] --> S1["1. /entrevista-cliente<br/>Cuestionario Modo Cliente o Entrevista Guiada"]
    S1 --> S2["2. /levantar-requisitos<br/>Brief de Alcance + SRS + Matriz RBAC + Gherkin"]
    S2 --> S3["3. /disenar-arquitectura<br/>ADRs + Mermaid + BD/Índices/RLS + API + Amenazas"]
    S3 --> S4["4. /disenar-ux<br/>Mapa de Rutas + 4 Estados UI + WCAG / NTC 5854"]
    S4 --> S5["5. /planificar-proyecto<br/>Cortes Verticales + Pruebas + Riesgos + DoD"]
    S5 --> S6["6. /generar-handoff<br/>Paquete liviano: CLAUDE.md, SPEC.md, PLAN.md, .env.example"]
    S5 --> S7["7. /generar-entregable-word<br/>Motor Python local + Membrete editable"]
    S6 --> DEV["Entorno Vibe Coding<br/>(Construcción, CI y Auditorías)"]
    S7 --> DOC["Entregables Formales .docx<br/>(Evidencia Contractual / Aprobación Cliente)"]
```

---

## Catálogo de Skills (7 Etapas)

Todos los skills viven aislados en `.claude/skills/` con `disable-model-invocation: true` para mantener el consumo de tokens en cero hasta que los invoques explícitamente.

| # | Comando | Rol que adopta Claude | Artefacto generado |
| :-: | :--- | :--- | :--- |
| 1 | `/entrevista-cliente` | Analista de Descubrimiento | `00-cuestionario-cliente.md` o `insumos/entrevista-consolidada.md` |
| 2 | `/levantar-requisitos` | Ingeniero de Requisitos Senior | `01-brief-y-alcance.md` + `02-requisitos-srs.md` (RBAC + MoSCoW) |
| 3 | `/disenar-arquitectura` | Arquitecto de Software y AppSec | `03-arquitectura-y-datos.md` (ADRs, Mermaid, RLS, API, Amenazas) |
| 4 | `/disenar-ux` | Diseñador UX/UI y Accesibilidad | `04-flujos-ux-ui.md` (Vistas, 4 estados, Tokens, WCAG / NTC 5854) |
| 5 | `/planificar-proyecto` | Tech Lead / Gestor de Ingeniería | `05-plan-riesgos-y-pruebas.md` (Cortes verticales, Riesgos, DoD) |
| 6 | `/generar-handoff` | Release & Handoff Engineer | `handoff/` (`CLAUDE.md`, `SPEC.md`, `PLAN.md`, `.env.example`) + `propuesta-cliente.md` |
| 7 | `/generar-entregable-word` | Especialista en Entregables Contractuales | `entregables-word/<caso>-<tipo>.docx` (100% editable con membrete) |

---

## Entregables Formales en Word (Evidencia Contractual)

El motor determinista `scripts/exportar-word.py` compila tus archivos Markdown sobre cualquier plantilla `.docx` creada en Word (español o inglés, con o sin estilos predefinidos) y se adapta automáticamente mediante `ficha-entregable.json`:

- **Modo Sector Público (`"modo": "publico"`):** Portada con Entidad, Dependencia, N° de Contrato, Objeto Contractual, Producto/Obligación, Contratista y Supervisión; marco normativo (Gobierno Digital, MSPI, Ley 1581 de 2012, NTC 5854 / WCAG 2.1 AA, OWASP) y bloque de firmas contractuales.
- **Modo Sector Privado (`"modo": "privado"`):** Portada comercial con Cliente, Proyecto, Fase/Hito, Responsable Técnico, Aprobador y cláusula de control de cambios.

| Clave `--tipo` | Documento Word generado | Fuentes compiladas |
| :--- | :--- | :--- |
| `acta-levantamiento` | Acta de Levantamiento de Información y Alcance | `00` + `01` |
| `ers-srs` | Especificación de Requisitos de Software (ERS / SRS) | `01` + `02` |
| `arquitectura-ux` | Arquitectura Técnica, Datos, Seguridad y UX/UI | `03` + `04` |
| `informe-integral` | Informe Técnico Integral de Ingeniería Pre-Desarrollo | `01` a `05` |
| `propuesta` | Propuesta de Alcance, Entregables y Control de Cambios | `propuesta-cliente.md` |

---

## Entorno de Pruebas y Flujo de Ramas

Ningún cambio llega directo a `main` sin pasar primero por validación automática:

- **Rama `dev`:** Entorno de trabajo y pruebas previas.
- **Validación local (`python scripts/test-kit.py`):** Verifica integridad de los 7 skills, UTF-8 sin BOM, JSON válido, ausencia de fugas privadas en `casos/` y exportación real de `.docx` en modo público y privado.
- **GitHub Actions CI (`.github/workflows/ci.yml`):** Se ejecuta automáticamente en cada `push` a `dev`/`main` y en cada **Pull Request** hacia `main`.

---

## Inicio Rápido

### 1. Clonar e instalar dependencias mínimas

```powershell
git clone https://github.com/CarlRodr15/software-discovery-kit.git
cd software-discovery-kit
python -m pip install python-docx
code --install-extension bierner.markdown-mermaid
```

### 2. Iniciar un proyecto (caso) nuevo

```powershell
New-Item -ItemType Directory -Force -Path ".\casos\mi-proyecto\insumos" | Out-Null
Copy-Item ".\plantillas\ficha-entregable.json" ".\casos\mi-proyecto\ficha-entregable.json"
```

> **Conversión de insumos del cliente:** Si recibes PDFs, Word o Excel, conviértelos antes a Markdown liviano con `markitdown archivo.pdf -o .\casos\mi-proyecto\insumos\archivo.md`.

### 3. Ejecutar con Claude Code (o en modo $0 con Claude Free)

- **Con Claude Code (Plan Pro):** Abre el repositorio y ejecuta los skills en orden (`/entrevista-cliente` -> `/levantar-requisitos` -> ... -> `/generar-handoff` / `/generar-entregable-word`), aplicando `/clear` entre cada etapa.
- **Sin costo ($0):** Copia las instrucciones del `SKILL.md` correspondiente en `claude.ai`, pega tus insumos y guarda las salidas en `casos/mi-proyecto/`.

### 4. Exportar documento Word formal desde PowerShell (0 tokens)

```powershell
# Exportación estándar
python scripts/exportar-word.py --caso mi-proyecto --tipo informe-integral

# Con renderizado automático de diagramas Mermaid a PNG y membrete personalizado
python scripts/exportar-word.py --caso mi-proyecto --tipo ers-srs --mermaid --membrete plantillas/word/membrete-personal.docx
```

---

## Estructura del Repositorio

```text
software-discovery-kit/
├── CLAUDE.md                                # Cerebro del estudio (Analista + Arquitecto, cero código app)
├── LICENSE                                  # Licencia MIT
├── CHANGELOG.md                             # Historial de versiones
├── CONTRIBUTING.md                          # Lineamientos de contribución y flujo dev -> main
├── .github/workflows/ci.yml                 # Validación automática en GitHub Actions
├── .claude/skills/                          # 7 skills bajo demanda (disable-model-invocation: true)
├── scripts/
│   ├── exportar-word.py                     # Motor local Markdown + Ficha + Membrete -> .docx editable
│   └── test-kit.py                          # Suite automatizada de integridad, privacidad y Word
├── guias/                                   # Metodología paso a paso (00 a 06)
├── plantillas/
│   ├── 00..05-*.md & propuesta-cliente.md   # Plantillas técnicas y comerciales
│   ├── ficha-entregable.json                # Metadatos sector público / privado
│   └── word/
│       ├── membrete-base.docx               # Molde genérico público editable en Word
│       └── LEEME-MEMBRETE.md                # Guía para crear membretes privados protegidos
└── casos/                                   # Proyectos reales (ignorados por .gitignore para privacidad)
```

---

## Ecosistema Completo

Este repositorio forma parte de un flujo integral en dos repositorios complementarios:

| Repositorio | Rol | Propósito |
| :--- | :--- | :--- |
| **`software-discovery-kit`** *(este repo)* | Estudio Pre-Código | Levantamiento, SRS, arquitectura, UX, entregables Word y `handoff/` |
| [**`vibe-coding-kit`**](https://github.com/CarlRodr15/vibe-coding-kit) | Fábrica de Código | Desarrollo en cortes verticales, escudo de permisos, CI y auditorías |

---

## Seguridad y Privacidad por Diseño

- La carpeta `casos/` y cualquier membrete adicional distinto a `membrete-base.docx` están protegidos en `.gitignore` y auditados automáticamente por `scripts/test-kit.py` en cada CI.
- Los documentos generados incorporan desde el diseño controles de **RBAC / Anti-IDOR**, **RLS**, validación en servidor, **Ley 1581 de 2012** y accesibilidad **WCAG 2.1 AA / NTC 5854**.

---

## Autor

**Carlos Andrés Rodríguez Benjumea**  
Especialista en TIC, Gobierno Digital y Desarrollo de Software  
📍 Calima El Darién, Valle del Cauca, Colombia  

[![GitHub](https://img.shields.io/badge/GitHub-@CarlRodr15-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/CarlRodr15)

---

<div align="center">
Distribuido bajo licencia <strong>MIT</strong>. Si este kit te resulta útil para tus proyectos públicos o privados, deja una ⭐ en el repositorio.
</div>