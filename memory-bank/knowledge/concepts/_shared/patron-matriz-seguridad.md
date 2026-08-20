---
type: Reference
title: Patrón — matriz de seguridad
description: Plantilla reutilizable de sección seguridad en propuestas técnicas TI
tags: [seguridad, shared, propuesta]
status: current
generated:
  by: agent/cursor
  at: 2026-08-20
sources: []
---

# Patrón — matriz de seguridad

Adaptar a requisitos de la licitación activa.

## Autenticación y autorización

| Control | Implementación propuesta |
|---------|-------------------------|
| Autenticación | OAuth2 / OIDC / MFA según bases |
| Autorización | RBAC / ABAC |
| Sesiones | TTL, rotación tokens |

## Datos

| Control | Detalle |
|---------|---------|
| Cifrado en tránsito | TLS 1.2+ |
| Cifrado en reposo | AES-256 / KMS |
| Clasificación | Según sensibilidad del organismo |

## IA / agentes (si aplica)

- No enviar datos clasificados a modelos externos sin aprobación
- Logging de prompts sin PII
- Human-in-the-loop para decisiones críticas

## Cumplimiento

Mapear a normativa citada en bases (ISO 27001, GDPR, etc.) — no inventar certificaciones.
