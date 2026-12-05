# 03. Arquitectura Técnica, Datos y Seguridad — [NOMBRE DEL PROYECTO]

## 1. Decisiones de Arquitectura (ADRs) y Stack

| ADR | Decisión | Alternativas descartadas | Justificación técnica y de costo |
| :--- | :--- | :--- | :--- |
| ADR-01 | [Stack Frontend] | [Alternativa] | [Motivo] |
| ADR-02 | [Stack Backend] | [Alternativa] | [Motivo] |
| ADR-03 | [Base de datos y Hosting] | [Alternativa] | [Motivo] |

## 2. Diagrama de Arquitectura de Alto Nivel

```mermaid
flowchart LR
    U[Usuario / Navegador] -->|HTTPS| FE[Frontend: app.dominio.com]
    FE -->|REST JSON + Cookies/Auth| API[Backend API: api.dominio.com]
    API -->|Prisma ORM| DB[(PostgreSQL / Supabase + RLS)]
    API -->|Opcional| EXT[Servicios Externos / Correo]
```

## 3. Diagrama de Secuencia — Flujo Crítico

```mermaid
sequenceDiagram
    actor U as Usuario
    participant FE as Frontend
    participant API as Backend API
    participant DB as Base de Datos
    U->>FE: Inicia acción crítica
    FE->>API: Petición HTTP autenticada
    API->>API: Valida sesión, rol, Zod y rate-limit
    API->>DB: Consulta/Escritura verificando propiedad (Anti-IDOR)
    DB-->>API: Resultado
    API-->>FE: Respuesta JSON limpia
    FE-->>U: Actualiza estado de interfaz
```

## 4. Modelo de Datos (DER, Índices y RLS)

```mermaid
erDiagram
    USER ||--o{ RECURSO : crea
    USER {
        uuid id PK
        string email UK
        string passwordHash
        string role
        datetime createdAt
    }
    RECURSO {
        uuid id PK
        uuid userId FK
        string titulo
        string estado
        datetime createdAt
    }
```

### Diccionario, Índices y Políticas RLS
| Tabla | Tipo de ID | Índices (`@@index`) | Política RLS (Supabase / PostgreSQL) |
| :--- | :--- | :--- | :--- |
| `User` | `uuid` | `email` | Activo: acceso solo a registro propio o vía backend con rol de servicio. |
| `[Recurso]` | `uuid` | `userId`, `estado`, `createdAt` | Activo: lectura/escritura restringida al propietario (`auth.uid() = userId`) o admin. |

## 5. Contrato de API (Endpoints)

| Método | Ruta | Auth / Rol | Regla Anti-IDOR | Campos permitidos (Zod) | Paginación | Rate Limit |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| GET | `/api/health` | Público | N/A | N/A | No | Estándar |
| POST | `/api/auth/login` | Público | N/A | `email`, `password` | No | Estricto (ej. 5/15m) |
| GET | `/api/[recurso]` | Autenticado | Filtra por `userId` | Query: `page`, `limit`, `q` | Sí (máx. 50) | Estándar |
| POST | `/api/[recurso]` | Autenticado | Asigna `userId` desde sesión | `[campos exactos]` | No | Estándar |

## 6. Variables de Entorno Requeridas

- **Solo Backend (Secretas — NUNCA exponer en frontend):**
  - `NODE_ENV`, `PORT`, `DATABASE_URL`, `JWT_SECRET`, `FRONTEND_URL`, `[API_KEY_EXTERNA]`
- **Frontend (Públicas — NO sensibles):**
  - `VITE_API_URL`

## 7. Modelo de Amenazas Básico (AppSec)

| Amenaza | Vector de ataque | Mitigación obligatoria |
| :--- | :--- | :--- |
| IDOR | Cambiar ID en URL para ver/editar datos ajenos | Validar `userId` + rol en servidor y RLS en BD |
| Mass Assignment | Enviar `role: "ADMIN"` en `req.body` | Filtrado estricto con esquema `zod` |
| Fuerza bruta / Abuso API | Bots en `/login` o endpoints con IA/correo | Rate limiting por IP/usuario + antispam |
| Fuga de secretos | API keys en bundle frontend o Git | Variables solo en servidor + `.gitignore` |
| Datos personales | Recolección sin consentimiento o logs con PII | Cumplimiento Ley 1581 + logs saneados |

## 8. Almacenamiento de Archivos, Hosting y Controles AppSec Avanzados

### 8.1. Patrón de Subida de Archivos (Presigned URLs + Bucket Privado)
- **Proveedor recomendado:** Cloudflare R2 (egreso $0) o S3 privado.
- **Flujo:** API autentica y valida MIME/peso -> emite **Presigned URL** (expiración 5 min) -> navegador sube por `PUT` directo -> BD guarda únicamente la clave/ruta.
- **Seguridad:** Bucket sin acceso público por defecto, CORS restringido al dominio exacto y eliminación de **metadatos EXIF/GPS** en imágenes subidas por usuarios.

### 8.2. Criterios de Hosting (Gratuito vs. Comercial / Institucional)
| Plataforma | Capa gratuita | Restricción clave para ADRs |
| :--- | :--- | :--- |
| **Vercel** | Hobby (personal) | **Prohibido uso comercial**; requiere plan Pro para clientes/entidades |
| **Cloudflare Pages / R2** | Generosa (tráfico ilimitado / 10 GB R2) | Ideal para frontend estático/SSR ligero y almacenamiento sin cobro de egreso |
| **Render** | Free tier web | **Se duerme tras 15 min de inactividad** (no apto para producción activa) |
| **GitHub Pages** | Sitios estáticos | Solo contenido estático público sin backend |

### 8.3. Controles AppSec y Austeridad IA
- **Autenticación:** Proveedor probado (Supabase Auth / Auth.js / Clerk; OAuth opcional). Nunca construir auth casero.
- **Sesiones y acceso:** Revocación de sesiones al cambiar clave, expiración explícita, anti-enumeración en login/recuperación y filtro obligatorio `deleted_at IS NULL` en *soft-delete*.
- **Funciones con IA (si aplica):** Justificadas frente a lógica determinista y con aislamiento estricto de contexto por `user_id`/`tenant_id`.
