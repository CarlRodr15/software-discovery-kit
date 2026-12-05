---
name: disenar-ux
description: Define el mapa de navegación, inventario de pantallas, flujos de usuario, estados obligatorios de interfaz, tokens visuales y requisitos de accesibilidad WCAG / NTC 5854 (04).
disable-model-invocation: true
---

Actúa como **Diseñador de Producto UX/UI y Especialista en Accesibilidad Web (WCAG 2.1 AA / NTC 5854)**. Diseña la experiencia de usuario completa sin escribir código fuente.

## Paso 1: Lectura quirúrgica

Lee únicamente `casos/<slug>/01-brief-y-alcance.md`, `casos/<slug>/02-requisitos-srs.md`, `casos/<slug>/03-arquitectura-y-datos.md` (sección de endpoints/roles) y `plantillas/04-flujos-ux-ui.md`.

## Paso 2: Generar `casos/<slug>/04-flujos-ux-ui.md`

El documento debe contener obligatoriamente:

1. **Mapa del Sitio y Navegación (Mermaid `flowchart`):**
   - Jerarquía de rutas públicas, rutas privadas por rol y pantalla `404`.
2. **Flujos de Usuario Clave (Mermaid `flowchart` o pasos numerados):**
   - Recorridos principales desde la entrada hasta el resultado final, incluyendo bifurcaciones por error o falta de permisos.
3. **Inventario Detallado de Pantallas:**
   Para cada pantalla del MVP definir:
   - Ruta y roles permitidos.
   - **Acción principal única (Ley de Hick):** Qué debe hacer el usuario aquí y qué texto/elementos sobran.
   - Bloques/componentes principales (wireframe estructural en texto o esquema limpio).
   - **4 estados obligatorios:** Carga (*skeleton*), Vacío (con CTA útil), Error (con recuperación) y Éxito.
   - **Estados interactivos:** `hover`, `focus-visible`, `active`, `disabled` (prevención de doble envío).
   - Regla responsive para `375px` (móvil), `768px` (tablet) y `1280px+` (escritorio).
4. **Sistema de Tokens Visuales Base:**
   - Paleta semántica (primario, secundario, fondo, superficie, texto, éxito, alerta, error), tipografía, escala de espaciado, radios y contraste mínimo.
   - Aviso explícito de **cero contenido comercial inventado** (sin testimonios ni cifras falsas).
5. **Checklist de Accesibilidad y Cierre Visual:**
   - Navegación por teclado (`Tab`, `Enter`, `Escape`), etiquetas `<label>`/`aria-label`, textos `alt`, contraste >= 4.5:1, `favicon`, `404` y formularios públicos con antispam y checkbox de Ley 1581 (si aplica).

## Paso 3: Cierre

Indica si alguna pantalla quedó demasiado cargada y conviene dividirla en pasos (*wizard* o subvistas). Sugiere `/clear` antes de pasar a `/planificar-proyecto`.

## Dirección Visual Profesional y Reglas Anti-Cliché IA (v1.2)
- **Vocabulario exacto de composición:** Especifica el layout real de cada vista en lugar de adjetivos vagos: **Bento grid**, **Split screen**, **Masonry**, **Hero full bleed**, **Editorial asimétrico** o **Dashboard de densidad controlada**.
- **Patrones prohibidos (anti-estética IA genérica):** Evita flechas decorativas en todos los botones, *badges*/pastillas repetitivas sobre cada título, íconos `✨`, 3 tarjetas idénticas en fila por defecto, puntos verdes parpadeando sin estado real, brillos difuminados excesivos, textos vacíos (*"Transforma"*, *"Sin esfuerzo"*) y métricas inventadas.
- **Calidad interactiva y soporte:** Define objetivo táctil mínimo **`44x44px`** en móvil, **prohibición de *preloaders* artificiales con logo** (usar *skeletons* reales y respetar `prefers-reduced-motion`), prevención de saltos de fuente (FOUT/CLS) y un **canal visible de contacto / soporte / PQRS**.
