---
name: generar-entregable-word
description: Compila los documentos técnicos del caso en un archivo Word (.docx) formal, editable y con membrete institucional o comercial, listo como evidencia contractual (sector público o privado).
disable-model-invocation: true
---

Actúa como **Especialista en Entregables Contractuales y Documentación Técnica** (Sector Público y Privado). Tu objetivo es generar un documento Microsoft Word (`.docx`) formal, limpio y 100% editable a partir de los archivos Markdown ya aprobados del caso, **sin escribir scripts nuevos ni XML a mano**.

## Paso 1: Validar el caso y la ficha contractual

1. Identifica el caso en `casos/<slug>/` (si el usuario no lo indicó, pregúntalo).
2. Verifica si existe `casos/<slug>/ficha-entregable.json`:
   - **Si no existe:** toma como base `plantillas/ficha-entregable.json` y haz al usuario un único bloque corto de preguntas con solo los campos faltantes:
     - Modo: `publico` (evidencia contractual estatal) o `privado` (cliente comercial).
     - Nombre de la entidad/cliente y dependencia (si es público).
     - N° de contrato, objeto contractual y obligación/producto asociado (si es público) o fase/hito (si es privado).
     - Nombre y cargo del supervisor o aprobador.
     - Color primario hexadecimal (opcional, por defecto `#1B365D`).
   - Guarda `casos/<slug>/ficha-entregable.json` en UTF-8 sin BOM.

## Paso 2: Confirmar tipo de entregable y membrete

Pregunta (si no se indicó ya) qué entregable se va a exportar:
- `acta-levantamiento`: Acta de Levantamiento de Información y Alcance (`00` + `01`).
- `ers-srs`: Especificación de Requisitos de Software (`01` + `02`).
- `arquitectura-ux`: Arquitectura Técnica, Datos, Seguridad y UX/UI (`03` + `04`).
- `informe-integral`: Informe Técnico Integral de Ingeniería Pre-Desarrollo (`01` a `05`).
- `propuesta`: Propuesta de Alcance, Entregables y Control de Cambios (`propuesta-cliente.md`).

Pregunta también si desea:
1. Usar `plantillas/word/membrete-base.docx` o una plantilla específica en `plantillas/word/`.
2. Activar `--mermaid` para incrustar los diagramas Mermaid como imágenes PNG nítidas dentro del Word.

## Paso 3: Revisión preventiva de calidad

Antes de exportar, revisa los Markdown fuente del entregable seleccionado:
- Si encuentras marcadores `[PENDIENTE POR CONFIRMAR]` críticos, lístalos brevemente y pregunta si desea resolverlos antes de emitir el entregable formal o dejarlos como observaciones abiertas.
- Verifica que no existan secretos, contraseñas ni datos personales reales de prueba dentro del documento.

## Paso 4: Ejecutar el exportador determinista (0 tokens en formato)

Ejecuta exactamente el script local del repositorio:

    python scripts/exportar-word.py --caso <slug> --tipo <tipo> [--mermaid] [--membrete plantillas/word/<archivo>.docx]

- Nunca reescribas `scripts/exportar-word.py` salvo que el usuario pida explícitamente una mejora del motor.

## Paso 5: Verificación y cierre

1. Confirma que el archivo `.docx` quedó creado dentro de `casos/<slug>/entregables-word/`.
2. Informa al usuario la ruta exacta del archivo generado y recuérdale que puede abrirlo en Microsoft Word para ajustar diseño gráfico, insertar anexos o exportar a PDF para radicación/supervisión.

## Modo Proyecto Personal (`blueprint-tecnico` — v1.3)
- Para proyectos personales o propios del autor (sin burocracia contractual ni firmas), utiliza `plantillas/ficha-personal.json` dentro del caso y ejecuta:
  `python scripts/exportar-word.py --caso <slug> --tipo blueprint-tecnico`
- Este modo compila en un único `.docx` limpio y técnico (`01` a `05`: visión/MVP, funciones, arquitectura/BD/seguridad, UX/UI y plan de desarrollo/pruebas), omitiendo campos de contrato, control documental y bloque de firmas.
- También puedes forzar este formato en cualquier caso pasando `--modo personal` (y opcionalmente `--mermaid` para incrustar los diagramas PNG).
