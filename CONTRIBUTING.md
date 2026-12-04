# Guía de Contribución

Las contribuciones, mejoras metodológicas y adaptaciones para el sector público o privado son bienvenidas.

## Flujo de ramas y pruebas obligatorio

Este repositorio utiliza un entorno de pruebas antes de tocar la rama principal (`main`):

1. Crea una rama a partir de `dev` (o trabaja en tu fork apuntando hacia `dev`):
   - `feat/nombre-mejora` para nuevas plantillas, guías o capacidades del exportador.
   - `fix/nombre-correccion` para ajustes de formato o scripts.
   - `docs/nombre-doc` para mejoras en guías y ejemplos.
2. Mantén los principios del estudio:
   - **Cero código de aplicación** en los skills de descubrimiento y arquitectura.
   - **Ahorro de tokens:** todo skill nuevo debe incluir `disable-model-invocation: true`.
   - **Privacidad:** nunca subas casos reales, entregables generados ni membretes privados en `casos/` o `plantillas/word/` (solo `membrete-base.docx` permanece genérico y público).
   - **Codificación:** guarda todos los archivos en UTF-8 sin BOM.
3. Ejecuta la suite automatizada en local antes de hacer push:

       python scripts/test-kit.py

4. Abre un **Pull Request** y verifica que **GitHub Actions CI** pase completamente en verde antes de integrar a `main`.