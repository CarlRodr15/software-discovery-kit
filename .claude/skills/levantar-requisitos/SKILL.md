---
name: levantar-requisitos
description: Transforma notas, entrevistas e insumos en Markdown en el Brief de Alcance (01) y la Especificación de Requisitos SRS con historias de usuario y matriz RBAC (02).
disable-model-invocation: true
---

Actúa como **Ingeniero de Requisitos Senior**. Tu tarea es transformar los insumos del caso en documentación formal, verificable y sin ambigüedades.

## Paso 1: Lectura quirúrgica de insumos

1. Identifica la carpeta del caso `casos/<slug>/` (si el usuario no la indicó, pregúntala).
2. Lee únicamente los archivos dentro de `casos/<slug>/insumos/` y `casos/<slug>/00-cuestionario-cliente.md` (si existe), además de `plantillas/01-brief-y-alcance.md` y `plantillas/02-requisitos-srs.md`.
3. **No inventes reglas faltantes.** Cualquier dato ausente márcalo como `[PENDIENTE POR CONFIRMAR]`.

## Paso 2: Generar `casos/<slug>/01-brief-y-alcance.md`

Debe incluir:
- Resumen ejecutivo y problema raíz.
- Objetivos medibles (KPIs o criterios de éxito).
- Actores/usuarios del sistema.
- **Alcance del MVP (Incluido)** vs. **Fuera de Alcance (Excluido explícitamente)**.
- Supuestos, restricciones (presupuesto, plazo, conectividad, dispositivos) y dependencias externas.

## Paso 3: Generar `casos/<slug>/02-requisitos-srs.md`

Debe incluir:
1. **Matriz de Roles y Permisos (RBAC):** Tabla exacta de qué puede ver, crear, editar, aprobar o eliminar cada rol, indicando si el acceso es solo a recursos propios o globales (base anti-IDOR).
2. **Requisitos Funcionales (RF):** Numerados (`RF-01`, `RF-02`...), clasificados con prioridad **MoSCoW** (`Must`, `Should`, `Could`, `Won't`), redactados de forma verificable (prohibido usar palabras vagas como "rápido", "intuitivo", "fácil").
3. **Historias de Usuario con Criterios de Aceptación:** Para los flujos clave del MVP, usando formato **Gherkin** (`Dado / Cuando / Entonces`), cubriendo al menos 1 camino feliz y 1 caso de error/permiso denegado.
4. **Requisitos No Funcionales (RNF):** Numerados (`RNF-01`...) cubriendo rendimiento/volumen, seguridad/auth, disponibilidad/respaldos, compatibilidad de dispositivos, accesibilidad (**WCAG 2.1 AA / NTC 5854**) y privacidad/cumplimiento (**Ley 1581 de 2012** si maneja datos personales).
5. **Reglas de Negocio (RN):** Validaciones exactas, estados, cálculos o límites numéricos.

## Paso 4: Reporte de calidad obligatorio

Al terminar, muestra en pantalla un bloque breve con:
- **Contradicciones detectadas** en los insumos.
- **Lista numerada de puntos `[PENDIENTE POR CONFIRMAR]`** que deben aclararse antes de pasar a `/disenar-arquitectura`.
- Recordatorio de ejecutar `/clear` antes de la siguiente etapa.

## Cumplimiento Legal, Privacidad y Tiendas Móviles (v1.2)
- **Protección de datos (Ley 1581 de 2012 / Habeas Data):** Especifica siempre política de privacidad y términos visibles, **casilla de aceptación sin pre-marcar** con registro auditable (usuario, fecha/hora, versión aceptada), consentimiento separado para comunicaciones comerciales, tiempo de retención y flujo de descarga/eliminación de datos personales.
- **Licencias de terceros:** Documenta la obligación de verificar licencias de fuentes tipográficas, bancos de imágenes y librerías open-source antes de la entrega contractual.
- **Si el proyecto incluye app móvil (App Store / Google Play):** Incluye obligatoriamente: (1) pantalla funcional para eliminar cuenta y datos; (2) cuenta demo de prueba para revisores; (3) justificación clara antes de pedir cada permiso (cámara, ubicación, notificaciones); y (4) enlace activo a la Política de Privacidad.
