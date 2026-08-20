# Decisiones (ADR) — <PROYECTO>

Formato por entrada:

```markdown
## ADR-<n>: <título>
- **Fecha:** YYYY-MM-DD
- **Estado:** Aceptada | Propuesta | Rechazada | Supersedida
- **Contexto:** <por qué existía la necesidad>
- **Decisión:** <qué se decidió>
- **Consecuencias:** <qué implica>
```

---

## ADR-002: Modo local — sin envío MP ni datos oferente

- **Fecha:** 2026-08-20
- **Estado:** Aceptada
- **Contexto:** Preparación borradores Armada; usuario aún no entrega datos empresa ni autoriza portal.
- **Decisión:** Trabajo **solo local** en `licitaciones/<slug>/`. `oferente.yaml` y anexos A.1/A.2/C en blanco. Prohibido subir a Mercado Público hasta frase explícita del usuario.
- **Consecuencias:** Regla en `propuesta-licitacion.mdc`, journal, AGENTS. Export Word permitido; envío portal bloqueado por agente.

<!-- Añadir ADRs debajo -->
