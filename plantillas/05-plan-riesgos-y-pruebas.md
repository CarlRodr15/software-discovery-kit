# 05. Plan de Cortes Verticales, Pruebas y Riesgos — [NOMBRE DEL PROYECTO]

## 1. Mapa de Cortes Verticales (Trazabilidad con SRS)

| Corte | Objetivo entregable (BD -> API -> UI -> Prueba) | RF cubiertos | Criterio de verificación |
| :--- | :--- | :--- | :--- |
| Corte 0 | Estructura, TS/lint, `.env.example`, `/api/health`, GitHub Actions CI | Base | `npm run build` y CI en verde |
| Corte 1 | Esquema BD, índices, RLS, seeds ficticios, Auth + roles + rate-limit | RF-01 | Tests de login y permiso denegado |
| Corte 2 | [Módulo principal extremo a extremo] | RF-02.. | CRUD paginado + anti-IDOR + UI 4 estados |
| Corte N | Auditorías (`/auditoria-seguridad`, `/auditoria-ui`, `/auditoria-rendimiento`, `/pre-lanzamiento`) | RNF-01..06 | Hallazgos críticos/altos en 0 |

## 2. Diagrama de Dependencias entre Cortes

```mermaid
flowchart LR
    C0[Corte 0: Base y CI] --> C1[Corte 1: BD y Auth]
    C1 --> C2[Corte 2: Módulo Principal]
    C2 --> C3[Corte 3: Módulo Secundario]
    C3 --> CF[Corte Final: Auditorías y Despliegue]
```

## 3. Estrategia de Pruebas Pragmática

### Pruebas de integración obligatorias (Backend / API)
1. Login válido, credenciales inválidas (mensaje genérico) y bloqueo por rate-limit.
2. Prueba Anti-IDOR: Usuario A intenta leer/editar recurso de Usuario B -> `403`/`404`.
3. Validación `zod` rechazando campos maliciosos o no permitidos (anti-Mass Assignment).
4. Escritura crítica principal verificando persistencia en BD de pruebas.

### Flujos E2E clave (Playwright — máx. 2 a 3)
1. [Recorrido completo principal del usuario].
2. [Recorrido de administración o aprobación].

## 4. Matriz de Riesgos

| Riesgo | Tipo | Prob. | Impacto | Mitigación concreta |
| :--- | :--- | :--- | :--- | :--- |
| Cambios de alcance a mitad del MVP | Gestión | Alta | Alta | Congelar `SPEC.md` y pasar extras a Fase 2 |
| Fuga de datos o permisos rotos | Seguridad | Media | Crítica | RLS + pruebas Anti-IDOR + `/auditoria-seguridad` |
| Límites de capas gratuitas (BD/Hosting) | Técnico | Media | Media | Paginación, índices y plan de respaldo/migración |

## 5. Definition of Done (DoD) por Corte y Control de Cambios

Un corte solo se marca completado en `PLAN.md` cuando:
- [ ] Compila sin errores (`npm run build` / `tsc --noEmit`) y CI pasa en verde.
- [ ] Cumple reglas de seguridad (anti-IDOR, Zod, sin secretos en frontend) y UI (4 estados + responsive).
- [ ] Se probó manualmente y pasaron los tests de integración del corte.
- [ ] Se realizó `git commit` limpio y `/clear` antes del siguiente corte.

**Control de cambios:** Ninguna petición fuera de `01-brief-y-alcance.md` entra directo al código; primero se documenta impacto y se decide si pasa a Fase 2 o reemplaza otro `RF`.