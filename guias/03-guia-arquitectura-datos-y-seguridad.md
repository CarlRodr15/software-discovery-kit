# Guía 03: Arquitectura, Datos, API y Seguridad desde el Diseño

Aquí se toman las decisiones técnicas costosas de cambiar después: stack, infraestructura, estructura de tablas, contratos de API y defensas de seguridad.

## 1. Matriz de decisión de stack (sin sobre-ingeniería)

Elige la arquitectura más simple que cumpla los RNF:
- **Sitio informativo / Landing:** Web estática (HTML/CSS/JS o React + Vite) en Vercel o Cloudflare Pages.
- **App web, directorio o panel:** React + Vite + TypeScript / Node.js + Express + Zod / Prisma + PostgreSQL (Supabase o servidor propio).
- **Móvil sin tiendas:** PWA sobre tu app React/Vite (costo $0, soporte offline).
- **Móvil en tiendas reutilizando web:** CapacitorJS (nota: compilar iOS requiere Mac o CI en la nube).
- **Móvil nativa dedicada:** React Native (Expo) si vienes de JS/React, o Flutter si exige UI pixel-perfect idéntica.
- **Automatización / Kiosco / Hardware:** Scripts PowerShell/Bash o servicios Python/Node en Linux (Ubuntu Server / Xubuntu) con `systemd`.

Documenta siempre cada decisión importante en formato **ADR (Architecture Decision Record)**: contexto, decisión tomada, alternativas descartadas y consecuencias.

## 2. Reglas innegociables de diseño de Base de Datos

1. **IDs no predecibles:** Usa `uuid` o `cuid` en tablas expuestas en URLs o APIs para dificultar enumeración.
2. **Índices desde el diseño:** Toda columna usada en filtros (`WHERE`), ordenamientos (`ORDER BY`) o llaves foráneas frecuentes debe tener `@@index` definido desde el papel.
3. **RLS obligatorio en Supabase:** Aunque solo accedas desde tu backend con Prisma, la API REST de Supabase expone el esquema `public`. Activar RLS en todas las tablas cierra esa puerta.
4. **Auditoría básica:** Incluye `createdAt`, `updatedAt` y, en módulos sensibles, trazabilidad de quién creó o modificó registros críticos.

## 3. Reglas innegociables de diseño de API

- **Cero Mass Assignment:** El contrato de cada endpoint `POST`/`PUT`/`PATCH` lista exactamente los campos aceptados por el esquema `zod`.
- **Paginación en todo listado:** Todo `GET` de colecciones recibe `page`/`limit` o `cursor` con un tope máximo (ej. 50 o 100).
- **Rate Limiting definido:** Señalar límites explícitos en `/login`, `/register`, recuperación de contraseña y endpoints que llamen APIs externas/IA.
- **Observabilidad:** Incluir siempre `GET /api/health` para monitoreo de servidor y BD.
- **Arquitectura de dominio:** Separar `tudominio.com` (web), `app.tudominio.com` (app), `api.tudominio.com` (API) y subdominio dedicado para correos con SPF/DKIM/DMARC.

## 4. Diagramas en Mermaid (visualización gratis en VS Code)

Presiona `Ctrl + Shift + V` en VS Code sobre `03-arquitectura-y-datos.md` para previsualizar renderizados el `flowchart` de arquitectura, el `sequenceDiagram` de autenticación/flujo crítico y el `erDiagram` de la base de datos.

## 5. Criterio de salida de la Etapa 3

`03-arquitectura-y-datos.md` completo con ADRs, diagramas válidos, tablas con índices/RLS, contrato de API, lista de variables de entorno y modelo de amenazas mitigado.

## Patrón de Archivos (Cloudflare R2), Hosting y AppSec Avanzado
- **Subida de archivos:** Usa **Presigned URLs** (5 min) hacia un bucket privado (Cloudflare R2 o S3), validando MIME/tamaño en backend, restringiendo CORS a tu dominio y eliminando metadatos **EXIF/GPS** en imágenes.
- **Hosting comercial vs. gratuito:** Evita desplegar proyectos pagos o institucionales en **Vercel Hobby** (prohíbe uso comercial) o backends activos en **Render Free** (hiberna a los 15 min).
- **Controles críticos:** Autenticación delegada en proveedor probado, revocación de sesiones al cambiar clave, mensajes anti-enumeración, filtro `deleted_at IS NULL` en *soft-delete* y aislamiento por usuario/tenant si hay funciones con IA.
