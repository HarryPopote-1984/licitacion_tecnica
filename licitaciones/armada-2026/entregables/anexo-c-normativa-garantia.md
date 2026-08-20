# Anexo C — Normativa legal y garantía técnica (borrador)

> **BORRADOR LOCAL** — sin envío MP. Firmar solo cuando el usuario autorice envío.

---

## Parte 1 — Declaración jurada simple (texto oficial)

**LICITACIÓN PÚBLICA ID N° 3134-72-LR26**

Yo _________________________, RUN N° _________________________, en mi calidad de representante legal de la empresa _________________________, RUT Nº _________________________, declaro bajo juramento que mi representada cumple con la normativa legal vigente y normas que sancionan la divulgación, entrega o el uso indebido de información clasificada, como también del que por negligencia o inobservancia de las leyes o reglamentos diere lugar a la sustracción, divulgación o destrucción de dichos documentos, especialmente en contratos que comprometen la defensa nacional o la seguridad de la República, establecidas en los puntos **3.-** y **4.-** de las bases técnicas.

Además, me comprometo a otorgar una **garantía técnica** que asegure de manera irrestricta la calidad del software, la estabilidad de la plataforma y el correcto funcionamiento de la totalidad del SISTEMA, establecidas en el punto **5.-, letra m)** de las bases técnicas.

| | |
|---|---|
| **FECHA** | _________________ |
| **FIRMA** | _________________ |
| **NOMBRE REPRESENTANTE LEGAL** | _________________ |
| **RUN N°** | _________________ |
| **NOMBRE DE LA EMPRESA** | _________________ |

---

## Parte 2 — Compromiso de garantía técnica (bases 5.m — para propuesta Secc. 8)

Documento de respaldo referenciado en [`propuesta-tecnica.md`](propuesta-tecnica.md) Secc. 8.1.

### Alcance

La garantía técnica cubre **todos los módulos** del SISTEMA:

- Emisión OO.II. / egreso
- Gestión documentos de cobro
- Gestión de cobranza
- Reportes y trazabilidad
- Pago a terceros
- Administración y gestión de tarifas
- Integraciones (SIAN, INTERMAR, contabilidad, Banco Estado, ODR, legados)

### Vigencia

| Evento | Inicio / fin |
|--------|----------------|
| Inicio | Recepción conforme del **primer Hito** |
| Término | **3 meses** después de la puesta en marcha en **producción del SISTEMA completo** (recepción final último Hito + acta DIRECTEMAR) |

### Cobertura

Durante la vigencia, el adjudicatario corrige **sin costo adicional** para DIRECTEMAR:

- Defectos de software y regresiones funcionales
- Inestabilidad de plataforma atribuible al desarrollo entregado
- Incumplimientos del correcto funcionamiento vs. bases y Anexo 1

### Niveles de servicio en garantía

Los incidentes en periodo de garantía se gestionan con los **mismos tiempos** ofertados en Anexo B tabla 3 y detallados en propuesta Secc. 4:

- Diagnóstico ≤ 4 h
- Falla menor < 1 día hábil (post diagnóstico)
- Falla mayor < 8 h (post diagnóstico)
- Informe post-solución ≤ 48 h

Canal: mesa de ayuda + portal incidencias (Secc. 3.10 propuesta).

### Exclusiones

No cubre: cambios de alcance evolutivo fuera de defectos, indisponibilidad por infraestructura DIRECTEMAR no atribuible al software, uso indebido, modificaciones no autorizadas por terceros.

### Coordinación ventana contable

Sin actualizaciones programadas entre **día 25** del mes y **día 10** del mes siguiente (bases 5.l), salvo autorización expresa DIRECTEMAR.

---

## Checklist pre-envío

- [ ] Texto Parte 1 copiado **literal** al Anexo C Word (sin alterar redacción legal)
- [ ] Firma representante legal + fecha
- [ ] Coherente con Anexo A.1 (misma empresa y representante)
- [ ] Parte 2 referenciada en propuesta técnica Secc. 8.1 (página PDF al exportar)
