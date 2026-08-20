# Product Context — Snoop

## Problema

Las licitaciones públicas implican bases extensas (PDF/DOCX), plazos, requisitos técnicos y administrativos difíciles de seguir manualmente. Se pierde tiempo releyendo documentos y es fácil omitir criterios de evaluación o anexos obligatorios.

## Solución

Un workspace con agente de IA (Cursor) y Memory Bank que:

- Mantiene contexto del proyecto y de cada licitación
- Sintetiza bases y adjuntos en conocimiento reutilizable
- Apoya planificación (`PLAN:`) e implementación (`ACT`) de herramientas o flujos de cotización

## Experiencia de usuario

- Abrir Cursor en la carpeta del proyecto y continuar donde se quedó (`Lee memory-bank/index.md y activeContext.md`)
- Cargar documentos en `raw/` o `licitacion_armada/` e ingerir con `ingest:`
- Pedir análisis, checklists o borradores en lenguaje natural

## Casos de uso principales

1. **Onboarding de licitación** — resumir bases, fechas clave, requisitos y criterios de evaluación
2. **Preparación de cotización** — checklist de anexos, gaps vs. capacidades del oferente
3. **Continuidad entre sesiones** — el agente no pierde el hilo gracias al Memory Bank
