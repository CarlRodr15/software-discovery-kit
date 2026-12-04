# Guía 01: Descubrimiento y Entrevistas (Modo Cliente y Modo Propio)

El objetivo de esta etapa no es recolectar una "lista de deseos", sino descubrir el **problema real**, cómo operan hoy y cuál es el alcance mínimo que entrega valor (MVP).

## 1. Reglas de oro al entrevistar clientes no técnicos (Modo A)

1. **Habla en idioma de negocio, jamás de tecnología:** No preguntes "¿necesitas REST o GraphQL ni RLS?"; pregunta "¿quién puede ver las facturas de otros vendedores?" y "¿si se cae el internet, deben seguir trabajando?".
2. **Pregunta por el proceso actual ("el dolor"):** Pide ver sus archivos de Excel, formularios de papel, formatos PDF o chats de WhatsApp actuales. Ahí están los campos y reglas reales que el cliente olvida mencionar verbalmente.
3. **Busca siempre el "camino infeliz":** Por cada acción que describan, pregunta: *"¿y qué pasa si se equivocan?", "¿quién puede anular esto?", "¿qué ocurre si el usuario no responde?"*.
4. **Fuerza la priorización desde el día 1:** Si todo es "urgente", nada lo es. Obliga a separar qué es indispensable para el lanzamiento 1 (**Must**) y qué puede esperar a la versión 2 (**Could / Won't**).
5. **Define el criterio de éxito medible:** Pregunta *"Dentro de 3 meses, ¿qué número o situación nos demostrará que el sistema funcionó?"*.

## 2. Las 6 dimensiones que nunca pueden faltar

- **Negocio:** Problema raíz, objetivo medible, usuarios beneficiados.
- **Actores y permisos:** Qué perfiles existen y qué puede hacer cada uno sobre datos propios vs. ajenos.
- **Flujo operativo:** Pasos de inicio a fin, aprobaciones, estados y excepciones.
- **Datos e integraciones:** Qué datos se capturan (si son datos personales -> aplicar **Ley 1581 de 2012**), si requiere correos, mapas, pagos, PDFs o APIs externas.
- **Restricciones:** Presupuesto de infraestructura (capas gratuitas vs. pago), fecha límite, dispositivos (móvil, PC oficina, kiosco táctil) y conectividad (online vs. offline).
- **Exclusiones:** Qué NO se va a construir en esta versión.

## 3. Cómo usar `/entrevista-cliente`

- **Si es para un cliente:** Describe el rubro y el contexto que conoces -> Claude genera `casos/<slug>/00-cuestionario-cliente.md` con cuestionario completo y versión corta de 8 preguntas para WhatsApp/correo. Cuando el cliente responda, guarda sus respuestas en `casos/<slug>/insumos/respuestas-cliente.md`.
- **Si es una idea propia (Modo B):** Cuéntale tu idea en lenguaje natural -> responde las 3 rondas cortas de preguntas -> Claude consolidará todo en `casos/<slug>/insumos/entrevista-consolidada.md`.

## 4. Criterio de salida de la Etapa 1

Pasas a la Etapa 2 (`/levantar-requisitos`) únicamente cuando tienes claros: el problema, los roles, el flujo principal, las restricciones técnicas clave y una lista inicial de qué queda fuera del MVP.