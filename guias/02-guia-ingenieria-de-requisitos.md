# Guía 02: Ingeniería de Requisitos (Brief, SRS y Matriz RBAC)

Un requisito mal redactado es un bug garantizado. En esta etapa convertimos entrevistas e insumos en reglas verificables que cualquier desarrollador (o IA) interprete de una sola manera.

## 1. Cómo redactar requisitos sin ambigüedad

- **Prohibidas palabras subjetivas:** Nunca aceptes requisitos como *"el sistema debe ser rápido, seguro, moderno e intuitivo"*.
- **Cámbialos por criterios medibles:**
  - Mal: *"La búsqueda debe ser rápida."*
  - Bien: *"El listado paginado de hasta 50 registros debe responder en menos de 500 ms con filtros por fecha y estado."*
  - Mal: *"El usuario solo ve sus cosas."*
  - Bien: *"Un usuario con rol `CLIENTE` solo puede consultar y editar registros donde `registro.userId === sesion.userId`; cualquier intento sobre otro ID responde `403` o `404`."*

## 2. Priorización MoSCoW (protección contra alcance infinito)

Clasifica cada Requisito Funcional (`RF-XX`) en una sola categoría:
- **Must (Obligatorio):** Sin esto el sistema no sirve ni puede lanzarse (MVP estricto).
- **Should (Importante):** Aporta mucho valor, entra solo si los `Must` quedan cerrados sin sacrificar calidad.
- **Could (Deseable):** Mejoras menores para iteraciones posteriores.
- **Won't (Descartado en esta versión):** Documentado explícitamente para que nadie asuma que estaba incluido.

## 3. Historias de usuario verificables (Gherkin)

Cada flujo clave debe traducirse en escenarios de prueba concretos antes de programar:

    Dado que [contexto inicial y rol del usuario]
    Cuando [acción concreta que ejecuta]
    Entonces [resultado exacto esperado en pantalla y/o base de datos]

Incluye siempre al menos **un camino feliz** y **un camino de rechazo/error** (datos inválidos, permiso denegado o límite excedido).

## 4. La Matriz RBAC: la vacuna contra el fallo #1 en Vibe Coding

La matriz de Roles y Permisos define para cada entidad (`Usuarios`, `Registros`, `Reportes`, etc.) quién puede **Ver**, **Crear**, **Editar** y **Eliminar**, especificando si es sobre **Propios** o **Todos**. Esta tabla es la fuente directa para implementar RLS en base de datos y middleware anti-IDOR en el backend.

## 5. Requisitos No Funcionales (RNF) obligatorios en todo proyecto

1. **Seguridad:** Auth, roles, rate-limit, validación en servidor, protección de secretos.
2. **Privacidad (Ley 1581 de 2012):** Si captura datos personales, exigir autorización expresa, política visible y canal de supresión.
3. **Accesibilidad:** Estándar **WCAG 2.1 AA / NTC 5854** (contraste, teclado, etiquetas).
4. **Escalabilidad y respaldo:** Volumen estimado inicial y a 12 meses, paginación y estrategia de backups.

## 6. Criterio de salida de la Etapa 2

Deben existir `01-brief-y-alcance.md` y `02-requisitos-srs.md` aprobados, y **resueltos** todos los `[PENDIENTE POR CONFIRMAR]` que afecten seguridad, roles o modelo de negocio.

## Cumplimiento Legal (Ley 1581) y Tiendas Móviles
- Todo proyecto que capture datos personales debe definir desde el SRS: política visible, **casilla de aceptación sin pre-marcar**, log auditable de consentimiento, consentimiento separado para marketing, retención y mecanismo de descarga/supresión.
- Si el entregable contempla app móvil, documenta desde esta etapa la eliminación de cuenta in-app, credenciales demo para revisión en App Store / Google Play y justificación de permisos.
