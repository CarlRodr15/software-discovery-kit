# Cómo personalizar tu membrete institucional o comercial

El script `scripts/exportar-word.py` utiliza un archivo `.docx` como molde y conserva intactos su **encabezado**, **pie de página**, **márgenes** y **tipografía**. Es compatible con plantillas creadas en Microsoft Word en español o inglés, incluso si no contienen estilos predefinidos (`Heading 1` / `Título 1` / listas).

## Regla de privacidad (muy importante)

- **`membrete-base.docx`** es la plantilla genérica pública usada por el repositorio y las pruebas de GitHub Actions. **No pongas logos privados ni institucionales en este archivo si tu repo es público.**
- Guarda tus membretes reales con otro nombre en esta misma carpeta (por ejemplo `membrete-personal.docx` o `membrete-entidad.docx`): `.gitignore` los ignora automáticamente para que nunca se suban a GitHub.

## Pasos para crear tu membrete personalizado (1 sola vez)

1. Duplica `membrete-base.docx` (o crea un documento nuevo en Microsoft Word) y guárdalo como `plantillas/word/membrete-personal.docx`.
2. Configura el **Encabezado** (logo, código de formato, versión) y el **Pie de página** (dirección y numeración `Página X de Y`).
3. **Deja el cuerpo del documento en blanco** y guarda (`Ctrl + S`).

## Cómo usarlo al exportar un caso

- Con la plantilla genérica:

      python scripts/exportar-word.py --caso mi-proyecto --tipo informe-integral --mermaid

- Con tu membrete personalizado:

      python scripts/exportar-word.py --caso mi-proyecto --tipo acta-levantamiento --membrete plantillas/word/membrete-personal.docx

- Regenerar el molde genérico limpio:

      python scripts/exportar-word.py --crear-membrete plantillas/word/membrete-base.docx