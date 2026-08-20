# Snoop

Plataforma de trabajo en **Cursor** para gestionar licitaciones públicas en Chile: analizar bases, construir matriz de cumplimiento, redactar propuesta técnica y exportar anexos. Diseñada para **varias licitaciones en paralelo** con memoria persistente entre sesiones.

**Repositorio:** [HarryPopote-1984/licitacion_tecnica](https://github.com/HarryPopote-1984/licitacion_tecnica)

---

## Qué hace

| Fase | Salida |
|------|--------|
| Ingesta de bases (PDF/DOCX) | Conceptos en `memory-bank/knowledge/` |
| Análisis estructurado | Requisitos, criterios, gaps |
| Matriz de cumplimiento | `entregables/matriz-cumplimiento.md` |
| Propuesta técnica | `entregables/propuesta-tecnica.md` |
| Export local | Word (`.docx`) y Excel (cronograma) |

El flujo obligatorio es **bases → matriz → propuesta**. No se redacta arquitectura sin matriz aprobada.

---

## Requisitos

- [Cursor](https://cursor.com) con **Agent mode**
- Python 3.10+ (scripts de export)
- Dependencias Python (solo para export Armada):

```bash
pip install python-docx openpyxl pyyaml
```

---

## Inicio rápido

```bash
git clone https://github.com/HarryPopote-1984/licitacion_tecnica.git
cd licitacion_tecnica
```

1. Abrir la carpeta en **Cursor** (`File → Open Folder`).
2. Leer el estado actual en `memory-bank/activeContext.md` (licitación activa).
3. En el chat del agente, usar los comandos del workspace (ver abajo).

### Primera licitación nueva

```
NUEVA LICITACION: mi-slug-2026 Nombre del organismo
```

Copiar PDFs/DOCX a `licitaciones/<slug>/raw/` y continuar con `ingest:`, `@analizar-bases`, etc.

---

## Estructura del repo

```
snoop/
├── .cursor/
│   ├── rules/              # Comportamiento del agente (8 rules)
│   └── skills/             # analizar-bases, matriz-cumplimiento, propuesta-tecnica
├── memory-bank/            # Memoria operativa + wiki de dominio
│   ├── activeContext.md    # Licitación activa y próximos pasos
│   ├── knowledge/concepts/ # Conocimiento por licitación + _shared/
│   └── ...
├── licitaciones/
│   ├── _template/          # Plantilla para NUEVA LICITACION
│   └── armada-2026/        # Piloto actual (DIRECTEMAR)
│       ├── raw/adjuntos/   # Bases originales (solo lectura)
│       ├── entregables/    # Matriz, propuesta, anexos, word/, excel/
│       ├── scripts/        # Export Word y Excel
│       └── oferente.yaml   # Datos oferente (no commitear secretos)
├── template/export/        # Script para clonar scaffold a otro proyecto
├── AGENTS.md               # Guía para agentes IA en este repo
└── README.md
```

---

## Comandos del agente (chat Cursor)

| Comando | Acción |
|---------|--------|
| `NUEVA LICITACION: <slug> <organismo>` | Crear carpeta desde `_template/` |
| `LICITACION ACTIVA: <slug>` | Cambiar foco de trabajo |
| `ingest: licitaciones/<slug>/raw/...` | Sintetizar fuente → conceptos |
| `@analizar-bases` | Extracción estructurada desde raw |
| `@matriz-cumplimiento` | Generar matriz de cumplimiento |
| `@propuesta-tecnica` | Borrador de propuesta (post-matriz) |
| `PLAN: ...` / `ACT` | Planificar e implementar cambios |
| `update memory bank` | Sincronizar memoria operativa |

Detalle en [AGENTS.md](AGENTS.md) y `.cursor/rules/propuesta-licitacion.mdc`.

---

## Licitación piloto: armada-2026

| Campo | Valor |
|-------|-------|
| ID Mercado Público | **3134-72-LR26** |
| Organismo | DIRECTEMAR |
| Entregables | `licitaciones/armada-2026/entregables/` |
| Revisión humana | `entregables/revision-hector.md` |

### Export local (Word + Excel)

```bash
python3 licitaciones/armada-2026/scripts/export-anexos-word.py
python3 licitaciones/armada-2026/scripts/export-plan-excel.py
```

Salida:

- `entregables/word/propuesta-tecnica.docx`
- `entregables/word/anexos-oferta.docx`
- `entregables/excel/plan-proyecto-armada-2026.xlsx`

Traspaso a plantillas oficiales: `entregables/guia-traspaso-word.md`.

---

## Modo local (importante)

Por defecto el workspace opera en **modo local**:

- Los borradores viven en el repo; **no se suben ofertas a Mercado Público** sin autorización explícita.
- `oferente.yaml` y anexos A.1 / A.2 / C quedan **en blanco** hasta que entregues datos reales del oferente.
- No inventar RUT, firmas, garantías ni experiencia sector público.

Ver `.cursor/rules/propuesta-licitacion.mdc` y ADR-002 en `memory-bank/decisiones.md`.

---

## Exportar scaffold a otro proyecto

Para reutilizar rules, skills y memory bank en un repo cliente o equipo:

```bash
./template/export/copy-scaffold.sh /ruta/destino/nuevo-proyecto
```

Ver [template/export/README.md](template/export/README.md).

---

## Qué no commitear

Definido en [.gitignore](.gitignore):

- `.env`, claves y certificados
- `*.extract.txt` (extracciones temporales de PDF)
- Secretos del oferente en archivos no previstos

---

## Estado del proyecto

- Plataforma multi-licitación: **implementada**
- Piloto Armada: matriz + borrador propuesta + exports — **revisión humana pendiente**
- Integración Mercado Público: **fuera de alcance fase 1**

Progreso detallado: [memory-bank/progress.md](memory-bank/progress.md).

---

## Licencia

Uso privado del equipo. Ajustar según política del repositorio antes de hacerlo público.
