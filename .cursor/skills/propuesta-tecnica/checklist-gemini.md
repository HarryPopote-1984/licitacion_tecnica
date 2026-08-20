# Checklist técnico Gemini (referencia)

Secciones obligatorias integradas en `@propuesta-tecnica`. No crear skills separadas.

## Bloque licitación-first (antes)

- Análisis de bases y plazos
- Matriz de cumplimiento referenciada (IDs R001…)
- Alineación criterios de evaluación

## Bloque técnico (Gemini)

| Sección | Origen Gemini | Salida |
|---------|---------------|--------|
| Resumen y problema | executive-summary-writer | §1 |
| Arquitectura | solution-architect | §3 + Mermaid C4 |
| Diagramas | architecture-diagrammer | Mermaid / secuencia |
| NFR / SLA | sla-nfr-analyst | §4 |
| Seguridad | security-compliance-officer | §5 |
| DevOps / cloud | devops-cloud-spec | §6 |
| FinOps / TCO | finops-cloud-estimator | §7 |
| IA / agentes | agentic-systems-architect | §8 (si aplica) |
| WBS + Gantt | tech-project-planner, gantt-chart-generator | §9 |
| Riesgos | risk-mitigation-matrix | §10 |

## Diagramas

- Mermaid para flujos, secuencia, Gantt
- C4: Contexto y Contenedores mínimo
- Python `diagrams` solo si el usuario pide export visual cloud

## Patrones reutilizables

Leer `memory-bank/knowledge/concepts/_shared/` antes de redactar:

- `patron-matriz-seguridad.md`
- `patron-estimacion-finops.md`
- `patron-cronograma-gantt.md`
- `patron-licitacion-chile.md`
