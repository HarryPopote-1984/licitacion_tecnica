# Project Brief — Snoop

> Plataforma reutilizable para cotizaciones y licitaciones con agente IA en Cursor.

## Objetivo

**Snoop** es un workspace permanente para gestionar **N licitaciones**: analizar bases, generar matriz de cumplimiento, redactar propuestas técnicas y acumular patrones reutilizables entre proyectos.

## Requisitos core

- [x] Memory Bank + rules Cursor
- [x] Estructura multi-licitación (`licitaciones/<slug>/`)
- [x] Skills: `@analizar-bases`, `@matriz-cumplimiento`, `@propuesta-tecnica`
- [x] Patrones compartidos (`knowledge/concepts/_shared/`)
- [ ] Validar flujo completo por licitación (piloto: armada-2026)
- [ ] Export scaffold a repos/clientes (`template/export/`)

## Fuera de alcance (fase 1)

- Integración Mercado Público
- App web desplegada
- MCP de memoria externa

## Stakeholders

- Hector — usuario principal del agente

## Criterios de éxito

- Nueva licitación en < 5 min (`NUEVA LICITACION` + copiar PDFs)
- Entregables trazables (matriz ↔ propuesta)
- Segunda licitación reutiliza `_shared/` sin reescribir rules/skills
