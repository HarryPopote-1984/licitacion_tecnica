---
type: Reference
title: Armada 2026 — Bases técnicas y Anexo 1
description: Stack obligatorio, punto 5 requerimientos sistema, módulos Anexo 1 (PDF p.31–46+)
tags: [licitacion, armada-2026, bases-tecnicas, anexo-1]
status: current
generated:
  by: agent/cursor
  at: 2026-08-20
sources:
  - resource: licitaciones/armada-2026/raw/adjuntos/Res_4100-900-135_BASES_DE_LICITACIÓN.pdf
    title: BASES TÉCNICAS + ANEXO 1 (p.31+)
---

# Bases técnicas + Anexo 1 — armada-2026

Fuente: PDF resolución 4100-900-135, **páginas 31 en adelante**.

## Stack obligatorio (punto 2.a–2.b)

| Componente | Exigencia |
|------------|-----------|
| BD | **MS SQL Server 2022** (servidor DIRECTEMAR) |
| App | **Docker** en Linux (servidor aplicación DIRECTEMAR) |
| Auth | **Active Directory** + sesiones **JWT** |
| Lenguajes | Java, Node, Python, JavaScript, TypeScript — última versión estable al entrega |
| ORM | ORM y/o procedimientos almacenados |
| Repo | **GitLab privado** oferente → transferir a DIRECTEMAR en producción |
| Clientes | Windows 10+; estaciones **sin internet** |
| TLS | **1.3 o superior** |
| Datos | Persistir en BD, **no en contenedor** |

## Seguridad (punto 2.c–3–4)

- Parches, PENTEST, ciberseguridad Ley 21.663, ISO 27001/27002
- Acuerdo confidencialidad (2.e.1)
- **PI DIRECTEMAR** (2.c propiedad intelectual)

## Punto 5 — Soporte y operación (extracto)

| Tema | Requisito |
|------|-----------|
| Mesa ayuda | Teléfono Chile, email, portal incidencias; 8:00–17:00 hábil |
| Portal tickets | DIRECTEMAR acceso irrestricto; cierre solo DIRECTEMAR |
| Diagnóstico falla | **≤ 4 h** desde notificación |
| Falla menor | **≤ 2 días hábiles** desde diagnóstico |
| Falla mayor | **≤ 1 día hábil** desde diagnóstico |
| Informe falla | **≤ 48 h** desde solución |
| Indisponibilidad | **7 h/mes** máximo |
| Respuesta UI | **≤ 5 s** (incumplimiento = falla menor) |
| HH evolutivas | Mínimo **400 HH** en oferta |
| Marcha blanca | **≥ 30 días corridos** por Hito (5.i.2) |
| Capacitación | 1 día/módulo + 1 semana usuarios finales |
| Garantía técnica | 3 meses post go-live completo (5.m) |

## Ponderación evaluación SLA (Cláusula 10)

| Criterio | 100 pts | Inadmisible |
|----------|---------|-------------|
| Diagnóstico | ≤ 4 h | > 8 h |
| Falla menor | < 1 día | > 2 días |
| Falla mayor | < 8 h | > 24 h |
| Informe | < 48 h | > 48 h |
| HH evolutivas | > 800 HH | < 400 HH |
| Exp. sector público | ≥ 5 contratos | 0 |

## Anexo 1 — Módulos (resumen)

### Emisión OO.II.

Campos mínimos: usuario marítimo, nave, tarifa, montos CLP/USD, FONLIT/viáticos/terceros, planilla, fechas, glosa manual.

Integraciones: planillas, SIAN, INTERMAR, registro naves, contabilidad, **dólar BC/CMF**.

Estados OO.II.: impaga → pagada → depositada (+ anulada, incobrable).

Medios pago: Banco Estado/Caja Vecina, POS, webpay, ODR.

### Gestión documentos

Registro pago: entidad, fecha, medio; cambio moneda excepcional vía Finanzas.

### Cobranza

Apremios: llamadas, email, **suspensión servicios**; alertas; compromisos pago.

### Reportes mínimos (4)

Parametrizables, PDF/Excel, tiempo real o rango fechas.

## Interoperabilidad legados (5.g)

- Vistas equivalentes tablas actuales
- Escritura desde legados a BD nueva
- APIs creación OO.II. patrón actual + IDs legacy
- Migración histórica por fases
- Redirección Caja Vecina / TXT Banco Estado

Detalle arquitectura: [integraciones-sistema.md](integraciones-sistema.md) · propuesta Secc. 3.9–3.12

## Relaciones

- [anexo-b-criterios-tecnicos.md](anexo-b-criterios-tecnicos.md)
- [requisitos-tecnicos.md](requisitos-tecnicos.md)
