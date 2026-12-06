# Guía 06: Entregables Formales Editables en Word (Sector Público y Privado)

En proyectos con entidades públicas (evidencia de ejecución contractual, supervisión, pagos parciales o informes de gestión) y en contratos privados (aprobación de hitos), el cliente necesita documentos **Microsoft Word (`.docx`) formales, membretados y editables**, no archivos `.md`.

Esta guía explica cómo producir y validar esos entregables con **cero desperdicio de tokens** en Claude Pro.

## 1. Arquitectura de exportación (Contenido vs. Maquetación)

- **Claude redacta el contenido técnico** en Markdown limpio (`00` a `05` y `propuesta-cliente.md`).
- **El script local (`scripts/exportar-word.py`)** inyecta ese contenido dentro de un molde `.docx` con tu membrete, añade portada institucional o comercial, control documental, marco normativo y bloque de firmas.
- **Compatibilidad universal con plantillas de Word:** El motor detecta estilos de títulos y listas en inglés o español (`Heading 1` / `Título 1`, `List Bullet` / `Lista con viñetas`). Si creaste un membrete limpio en Word que no incluye esos estilos internos, el script aplica el formato automáticamente e inyecta el nivel de esquema XML (`outlineLvl`) para que el **Panel de Navegación y la Tabla de Contenido de Word** sigan funcionando.

Resultado: un `.docx` 100% editable donde puedes ajustar diseño gráfico, insertar anexos o exportar a PDF para radicación.

## 2. Los 5 tipos de entregable disponibles

| Clave `--tipo` | Documento generado | Fuentes que compila | Uso principal |
| :--- | :--- | :--- | :--- |
| `acta-levantamiento` | Acta de Levantamiento de Información y Alcance | `00` + `01` | Evidencia de mesas técnicas y entrevistas iniciales |
| `ers-srs` | Especificación de Requisitos de Software (ERS / SRS) | `01` + `02` | Aprobación formal de alcance, roles RBAC y requisitos |
| `arquitectura-ux` | Arquitectura Técnica, Datos, Seguridad y UX/UI | `03` + `04` | Soporte técnico de diseño, seguridad y accesibilidad |
| `informe-integral` | Informe Técnico Integral de Ingeniería Pre-Desarrollo | `01` a `05` | Producto final compilado de fase de análisis y diseño |
| `propuesta` | Propuesta de Alcance y Control de Cambios | `propuesta-cliente.md` | Cotización, firma de alcance y blindaje anti-*scope creep* |

## 3. Configuración por caso: `ficha-entregable.json`

Copia `plantillas/ficha-entregable.json` a `casos/<slug>/ficha-entregable.json` y define el campo `"modo"`:

- **`"modo": "publico"`:** Genera portada con Entidad, Dependencia, N° de Contrato, Objeto Contractual, Producto/Obligación, Contratista y Supervisor; incluye marco normativo colombiano (Gobierno Digital, MSPI, Ley 1581 de 2012, NTC 5854 / WCAG 2.1 AA, OWASP) y firmas de Contratista / Supervisión.
- **`"modo": "privado"`:** Genera portada comercial con Cliente, Proyecto, Fase/Hito, Responsable Técnico y Aprobador; incluye estándares OWASP / Ley 1581 y cláusula de control de cambios.

## 4. Personalizar membretes y regla de privacidad

1. **Mantén `plantillas/word/membrete-base.docx` siempre genérico** (es la única plantilla `.docx` rastreada en Git para que el repositorio público y GitHub Actions CI funcionen sin exponer logos privados).
2. **Crea copias con otro nombre para cada entidad o marca personal** dentro de `plantillas/word/` (ej. `membrete-personal.docx`, `membrete-entidad.docx`). El archivo `.gitignore` bloquea automáticamente cualquier `.docx` distinto a `membrete-base.docx`.
3. Edita el encabezado (logo, código de formato, versión) y pie de página (dirección, numeración `Página X de Y`) en Microsoft Word, deja el cuerpo en blanco y guarda.
4. Si necesitas regenerar el molde genérico desde cero en cualquier momento:

       python scripts/exportar-word.py --crear-membrete plantillas/word/membrete-base.docx

## 5. Ejecución local ($0) o desde Claude Code

- **Exportación estándar:**

      python scripts/exportar-word.py --caso mi-proyecto --tipo informe-integral

- **Con membrete privado/institucional y diagramas Mermaid como imágenes PNG:**

      python scripts/exportar-word.py --caso mi-proyecto --tipo ers-srs --mermaid --membrete plantillas/word/membrete-entidad.docx

- **Con Claude Code:** Invoca `/generar-entregable-word` para que valide la ficha, revise pendientes `[PENDIENTE POR CONFIRMAR]` y ejecute el exportador.

> Nota sobre `--mermaid`: utiliza `npx @mermaid-js/mermaid-cli` para convertir cada bloque Mermaid en una imagen PNG nítida e incrustarla centrada en el Word. Sin internet o sin esa bandera, el documento inserta una caja limpia con el código listo para reemplazar por tu diagrama editado.

## 6. Validación automatizada (entorno de pruebas)

Antes de subir cambios al repositorio, ejecuta la suite automatizada:

    python scripts/test-kit.py

Para generar copias temporales de inspección visual en `casos/demo-visual/` (ignoradas por Git):

    python scripts/test-kit.py --guardar-demo

Elimina `casos/demo-visual/` una vez revisados los archivos para mantener limpio tu espacio local.

## Modo Personal: Blueprint Técnico de Producto (`v1.3`)
Para proyectos propios donde solo necesitas un documento técnico completo (funciones, arquitectura, base de datos, diseño UX/UI y plan de desarrollo) sin contrato ni firmas:

1. Copia `plantillas/ficha-personal.json` en `casos/<slug>/ficha-personal.json` y completa `nombre_proyecto`, `tipo_app`, `stack_objetivo` y `repositorio`.
2. Ejecuta: `python scripts/exportar-word.py --caso <slug> --tipo blueprint-tecnico` (agrega `--mermaid` si deseas incrustar los diagramas como imágenes PNG).
3. El motor crea automáticamente un `.docx` con encabezado minimalista, ficha técnica compacta y el desarrollo completo de `01` a `05`, listo para consultar mientras programas o archivar en tu portafolio.
