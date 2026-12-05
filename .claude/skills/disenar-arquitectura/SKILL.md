---
name: disenar-arquitectura
description: Diseña el stack técnico (ADRs), diagramas Mermaid de arquitectura y secuencia, modelo de datos con índices y RLS, contrato de API y modelo de amenazas básico (03).
disable-model-invocation: true
---

Actúa como **Arquitecto de Software y Seguridad Senior**. Diseña la arquitectura técnica del caso sin escribir código fuente de aplicación.

## Paso 1: Lectura quirúrgica

Lee únicamente `casos/<slug>/01-brief-y-alcance.md`, `casos/<slug>/02-requisitos-srs.md` y `plantillas/03-arquitectura-y-datos.md`. Si existen puntos críticos `[PENDIENTE POR CONFIRMAR]` que bloqueen decisiones de arquitectura (ej. offline vs. online, tipo de autenticación), alértalo primero antes de diseñar.

## Paso 2: Generar `casos/<slug>/03-arquitectura-y-datos.md`

El documento debe contener obligatoriamente:

1. **Decisiones de Arquitectura (ADRs) y Stack:**
   - Elección justificada del stack (priorizando soluciones open-source, mantenibles y económicas; aplicando la matriz Landing vs. Full-Stack vs. PWA/Capacitor/React Native/Flutter vs. Servicio Linux).
   - Alternativas descartadas y motivo técnico.
2. **Diagrama de Arquitectura de Alto Nivel (Mermaid `flowchart`):**
   - Cliente(s), dominio/subdominios (`tudominio.com`, `app.`, `api.`), backend, base de datos, almacenamiento de archivos, servicios de correo y terceros.
3. **Diagrama de Secuencia del Flujo Crítico (Mermaid `sequenceDiagram`):**
   - Al menos el flujo de autenticación/autorización o la transacción principal del negocio.
4. **Modelo de Datos (Mermaid `erDiagram` + Diccionario):**
   - Todas las entidades, relaciones, tipos de datos y llaves (`uuid`/`cuid` para IDs públicos).
   - **Índices obligatorios (`@@index`)** justificados por las búsquedas y filtros del SRS.
   - **Política RLS (Row Level Security)** definida tabla por tabla (si usa Supabase/PostgreSQL).
5. **Contrato de API (Tabla de Endpoints):**
   - Método, ruta, autenticación/rol requerido, regla anti-IDOR, campos permitidos en entrada (anti-Mass Assignment), paginación (si es listado) y *rate limiting*.
   - Incluir obligatoriamente `GET /api/health`.
6. **Variables de Entorno Requeridas:**
   - Lista exacta de variables separadas en **Solo Backend (secretas)** y **Frontend (públicas)**.
7. **Modelo de Amenazas Básico (AppSec):**
   - Riesgos concretos del proyecto (IDOR, Mass Assignment, Auth/sesiones, XSS, subida de archivos, webhooks, abuso de APIs pagas, fuga de datos personales) y su mitigación exacta en arquitectura.

## Paso 3: Cierre

Resume en pantalla las 3 decisiones técnicas más importantes y cualquier riesgo de costo o límite en servicios externos. Sugiere `/clear` antes de pasar a `/disenar-ux`.

## Estándares Obligatorios de Infraestructura, Archivos y AppSec (v1.2)
- **Austeridad IA:** Justifica cada integración con LLM; descarta IA donde SQL o lógica determinista baste. Si el sistema incluye funciones con IA, diseña **aislamiento estricto de contexto por usuario/tenant** y defensa contra *Prompt Injection*.
- **Autenticación probada:** No diseñar autenticación casera; usar Supabase Auth, Auth.js o Clerk, y evaluar OAuth (*Continuar con Google*) cuando reduzca fricción. Exigir **revocación de sesiones al cambiar contraseña**, expiración definida y mensajes genéricos anti-enumeración en login/recuperación.
- **Subida de archivos escalable:** Nunca enrutar binarios grandes a través del backend/Vercel (límite 4.5 MB). Usar **Presigned URLs** (expiración ~5 min) directo a bucket privado (**Cloudflare R2 / S3**), validando MIME/peso en servidor, configurando CORS al dominio exacto y limpiando **metadatos EXIF/GPS** en imágenes.
- **Soft-delete seguro:** Toda entidad con borrado lógico debe exigir `deleted_at IS NULL` en consultas y políticas RLS.
- **Criterios de hosting (gratuito vs. comercial/institucional):** Al redactar ADRs, recuerda que **Vercel Hobby prohíbe uso comercial**, **Render gratis hiberna tras 15 min**, **Cloudflare Pages** ofrece tráfico ilimitado y **GitHub Pages** es solo estático.
