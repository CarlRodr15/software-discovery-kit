# Guía 04: Flujos UX/UI, Estados de Interfaz y Accesibilidad

El 90% de las apps hechas con IA se ven genéricas o confusas porque nunca se diseñaron sus pantallas ni sus estados de borde antes de pedir el frontend.

## 1. Arquitectura de información primero, colores después

Antes de pensar en estética, define:
1. **Mapa de rutas:** Qué páginas existen, cuáles son públicas, cuáles requieren sesión/rol y cómo redirige si alguien no tiene permisos.
2. **Flujos de usuario:** Paso a paso real desde que el usuario entra hasta que completa su objetivo (y qué pasa si ocurre un error a mitad del proceso).

## 2. Ley de Hick aplicada a cada vista

- Cada pantalla debe tener **una acción principal clara**.
- Evita llenar tarjetas con párrafos explicativos redundantes, 4 botones del mismo peso visual o métricas decorativas que nadie pidió.
- **Cero contenido inventado:** Nunca autorices testimonios falsos, cifras inventadas ni reseñas ficticias en el diseño.

## 3. Los 4 estados obligatorios de toda pantalla con datos

Al documentar cada vista en `04-flujos-ux-ui.md`, exige definir los cuatro estados:
1. **Cargando (Loading):** *Skeleton* con la forma del contenido (nunca pantalla en blanco).
2. **Vacío (Empty):** Mensaje claro + botón con la acción para crear el primer registro.
3. **Error:** Mensaje entendible para humanos (sin errores técnicos) + botón de reintentar.
4. **Éxito (Data):** Vista poblada con paginación o controles claros.

Y en todo componente interactivo: `hover`, `focus-visible`, `active` y `disabled` (fundamental para impedir dobles clics en envíos de formularios).

## 4. Diseño responsive y accesibilidad (WCAG 2.1 AA / NTC 5854)

- Define cómo se reorganiza cada vista en **375px (móvil)**, **768px (tablet)** y **1280px+ (escritorio)** (por ejemplo: tablas anchas pasan a tarjetas apiladas en móvil).
- Garantiza contraste mínimo de texto `4.5:1`, atributos `alt`, `<label>`/`aria-label` en cada campo o botón de solo ícono, y navegación completa por teclado (`Tab`, `Enter`, `Escape`).
- Si hay formularios públicos: prever espacio para antispam (*honeypot*/Turnstile) y checkbox sin premarcar de autorización de datos (Ley 1581 de 2012).
- No olvidar los detalles de cierre: `favicon` y página `404` personalizada.

## 5. Criterio de salida de la Etapa 4

`04-flujos-ux-ui.md` completo con mapa de navegación, inventario de pantallas con los 4 estados, sistema de tokens visuales y checklist de accesibilidad.

## Vocabulario de Layouts y Reglas Anti-Estética IA
- Describe cada vista con vocabulario preciso (**Bento grid**, **Split screen**, **Masonry**, **Hero full bleed**, **Editorial asimétrico**) para eliminar ambigüedad en el traspaso a desarrollo.
- Bloquea clichés visuales de IA (exceso de *badges*, íconos `✨`, flechas en cada botón, *preloaders* artificiales con logo) y exige mínimo táctil **`44x44px`**, prevención de saltos de fuente (FOUT/CLS), `prefers-reduced-motion` y canal visible de soporte/PQRS.
