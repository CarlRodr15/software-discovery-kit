# 04. Flujos UX/UI, Pantallas y Accesibilidad — [NOMBRE DEL PROYECTO]

## 1. Mapa del Sitio y Navegación

```mermaid
flowchart TD
    HOME["/ (Inicio / Landing)"] --> LOGIN["/login"]
    HOME --> PUB["/[ruta-publica]"]
    LOGIN --> DASH["/app (Panel principal)"]
    DASH --> MOD1["/app/[modulo-1]"]
    DASH --> ADMIN["/admin (Solo Admin)"]
    HOME --> NF["* (Página 404 personalizada)"]
```

## 2. Flujo de Usuario Crítico

```mermaid
flowchart LR
    A[Ingreso a vista] --> B{¿Autenticado?}
    B -- No --> C[Redirigir a /login]
    B -- Sí --> D[Mostrar Skeleton]
    D --> E{¿Respuesta API?}
    E -- Error --> F[Estado Error + Botón Reintentar]
    E -- Vacío --> G[Estado Vacío + CTA Crear]
    E -- Datos --> H[Vista principal con acción única]
```

## 3. Inventario de Pantallas del MVP

### Pantalla 1: [Nombre] — Ruta: `/[ruta]`
- **Roles permitidos:** [Roles]
- **Acción principal única (Ley de Hick):** [Botón/objetivo principal; elementos a evitar].
- **Estructura (wireframe textual):**
  - Encabezado: [Título + acción principal]
  - Cuerpo: [Filtros mínimos + listado/formulario]
  - Pie: [Paginación / enlaces legales]
- **Los 4 estados obligatorios:**
  - *Cargando:* Skeleton replicando la grilla/tarjetas.
  - *Vacío:* Mensaje breve + botón directo para crear primer registro.
  - *Error:* Mensaje claro en español + botón "Reintentar".
  - *Éxito:* Datos visibles + confirmación no intrusiva (*toast*) tras acciones.
- **Estados interactivos:** `hover`, `focus-visible`, `active`, `disabled` (bloquear botón durante envío).
- **Responsive:**
  - `375px` (móvil): 1 columna, tablas convertidas a tarjetas.
  - `768px` (tablet): 2 columnas, menú colapsable.
  - `1280px+` (escritorio): barra lateral o navegación superior completa.

## 4. Tokens Visuales Base

- **Paleta semántica:** Primario (`#[HEX]`), Secundario (`#[HEX]`), Fondo (`#[HEX]`), Superficie (`#[HEX]`), Texto principal (`#[HEX]`), Éxito, Alerta y Error.
- **Tipografía:** [Fuente principal legible] + jerarquía (`h1`, `h2`, `h3`, cuerpo, texto auxiliar).
- **Espaciados y bordes:** Escala consistente (`4px`, `8px`, `16px`, `24px`), radios uniformes.
- **Regla de contenido:** Prohibido inventar testimonios, estadísticas o logos de clientes ficticios.

## 5. Checklist de Accesibilidad (WCAG 2.1 AA / NTC 5854) y Cierre

- [ ] Contraste texto/fondo >= 4.5:1.
- [ ] Navegación completa por teclado (`Tab`, `Enter`, `Escape` en modales).
- [ ] Todos los inputs tienen `<label>` y botones de solo ícono tienen `aria-label`.
- [ ] Imágenes con atributo `alt` descriptivo (y optimizadas en WebP).
- [ ] Formularios públicos con antispam y checkbox sin premarcar de Ley 1581 (si aplica).
- [ ] `favicon` y página `404` definidos.

## 7. Composición Visual, Reglas Anti-Cliché y Canal de Soporte

- **Layout principal por vista:** [Ej. Dashboard con barra lateral / Bento grid / Split screen / Editorial asimétrico].
- **Reglas anti-estética IA genérica:** Sin *badges* repetitivos sobre cada título, sin íconos `✨`, sin 3 tarjetas idénticas de relleno, sin *copy* genérico ni datos falsos.
- **Ergonomía y carga:** Botones y controles táctiles de mínimo **`44x44px`**, fuentes precargadas sin salto visual (FOUT/CLS), respeto a `prefers-reduced-motion` y cero pantallas de carga artificiales (solo *skeletons* reales).
- **Canal de contacto / soporte / PQRS:** [Ubicación visible en footer o menú de ayuda + canal real de atención].
