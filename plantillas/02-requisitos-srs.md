# 02. Especificación de Requisitos de Software (SRS) — [NOMBRE DEL PROYECTO]

## 1. Matriz de Roles y Permisos (RBAC — Base Anti-IDOR)

| Entidad / Módulo | Rol | Ver | Crear | Editar | Eliminar | Alcance de acceso |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| [Entidad 1] | Invitado | Sí / No | No | No | No | Solo registros públicos |
| [Entidad 1] | Usuario | Sí | Sí | Sí | Sí / No | **Solo propios (`userId === sesion.id`)** |
| [Entidad 1] | Admin | Todos | Sí | Todos | Con log | Global |

## 2. Requisitos Funcionales (RF) — Prioridad MoSCoW

| ID | Módulo | Descripción verificable | Prioridad |
| :--- | :--- | :--- | :--- |
| RF-01 | Auth | [Descripción exacta y medible] | Must |
| RF-02 | [Módulo] | [Descripción exacta y medible] | Must |
| RF-03 | [Módulo] | [Descripción exacta y medible] | Should |
| RF-04 | [Módulo] | [Descripción descartada en V1] | Won't |

## 3. Historias de Usuario y Criterios de Aceptación (Gherkin)

### HU-01: [Título breve] (Cubre RF-XX)
Como **[rol]**, quiero **[acción]**, para **[beneficio]**.

- **Escenario 1 (Camino feliz):**
    Dado que [contexto inicial]
    Cuando [acción ejecutada]
    Entonces [resultado verificable en UI y BD]

- **Escenario 2 (Error o permiso denegado):**
    Dado que [contexto sin permisos o datos inválidos]
    Cuando [acción ejecutada]
    Entonces [respuesta 400/403/404 y mensaje claro sin filtrar datos internos]

## 4. Requisitos No Funcionales (RNF)

| ID | Categoría | Requisito verificable |
| :--- | :--- | :--- |
| RNF-01 | Seguridad | Auth con hash `bcrypt`/`argon2`, validación `zod` en servidor, anti-IDOR, RLS activo, rate-limit en auth y APIs externas, CORS restringido. |
| RNF-02 | Rendimiento | Listados paginados (máx. 50-100 registros), índices en filtros frecuentes, cero N+1, compresión HTTP. |
| RNF-03 | Accesibilidad | Cumplimiento WCAG 2.1 AA / NTC 5854 (contraste >= 4.5:1, teclado completo, etiquetas `alt` y `label`). |
| RNF-04 | Privacidad | [Aplica / No aplica] Ley 1581 de 2012: política visible, autorización expresa sin premarcar y canal de supresión. |
| RNF-05 | Compatibilidad | Responsive en `375px`, `768px` y `1280px+`; probado en Chrome y Safari móvil. |
| RNF-06 | Operación | Endpoint `/api/health`, respaldos automáticos de BD y logs estructurados sin datos sensibles. |

## 5. Reglas de Negocio (RN)
- **RN-01:** [Cálculo, validación exacta, límite o transición de estado].

## 6. Contradicciones detectadas y `[PENDIENTE POR CONFIRMAR]`
- **Contradicciones:** [Ninguna / Detallar conflicto encontrado].
- **Pendientes:**
  - [ ] [Punto crítico por resolver antes de arquitectura].

## 8. Cumplimiento Legal, Licencias y Requisitos Móviles

### 8.1. Protección de Datos y Licencias (Ley 1581 de 2012)
- [ ] Política de Tratamiento de Datos Personales y Términos de Uso visibles y enlazados.
- [ ] Aceptación mediante **casilla sin pre-marcar** con registro auditable (`user_id`, `timestamp`, `version_politica`).
- [ ] Consentimiento separado para comunicaciones/marketing y mecanismo de baja.
- [ ] Plazo de retención definido y flujo para descargar o eliminar datos personales.
- [ ] Verificación de licencias comerciales/libres para fuentes, imágenes y paquetes open-source.

### 8.2. Requisitos Obligatorios para App Móvil (si aplica — App Store / Google Play)
- [ ] Flujo in-app completo para **eliminar cuenta y datos asociados**.
- [ ] Credenciales de cuenta demo preparadas para el equipo revisor de tiendas.
- [ ] Mensajes previos explicando el uso de cada permiso (cámara, GPS, notificaciones).
- [ ] Enlace público y activo a la Política de Privacidad sin requerir inicio de sesión.
