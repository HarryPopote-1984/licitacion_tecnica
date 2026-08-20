# Licitación: <slug>

## Metadata

| Campo | Valor |
|-------|-------|
| **Slug** | `<slug>` |
| **Organismo** | `<organismo>` |
| **ID / Código** | `<codigo-licitacion>` |
| **Objeto** | `<descripcion breve>` |
| **Estado** | `borrador` \| `en_analisis` \| `propuesta` \| `enviada` \| `cerrada` |
| **Fecha apertura** | YYYY-MM-DD |
| **Fecha cierre** | YYYY-MM-DD |
| **Licitación activa** | no |

## Estructura

```
<slug>/
├── README.md           ← este archivo
├── raw/                ← fuentes inmutables (PDF, DOCX) — solo lectura
└── entregables/        ← matriz, propuesta, anexos generados
```

## Comandos

```
LICITACION ACTIVA: <slug>
ingest: licitaciones/<slug>/raw/...
@analizar-bases
@matriz-cumplimiento
@propuesta-tecnica
```

## Enlaces Memory Bank

Conceptos de dominio: `memory-bank/knowledge/concepts/licitaciones/<slug>/`
