# Propuesta técnica — armada-2026 (borrador)

> **BORRADOR** — migrar a Anexo B oficial. No enviar sin revisión.  
> **Leyenda:** **Secc.** = *sección* de este documento (ej. **Secc. 3.9** = sección 3.9).

## 0. Trazabilidad Anexo B

| Anexo B | Criterio | Sección oferta |
|---------|----------|----------------|
| G01 | Administración | Secc. 3.2 |
| G02 | Infraestructura tecnológica | Secc. 3.2, Secc. 6 |
| G03–G04 | Seguridad + confidencialidad | Secc. 5 |
| G05–G06 | Gantt + marcha blanca 30d | Secc. 10 |
| G07 | Dólar observado BC/CMF | Secc. 3.3.1 |
| G08–G09 | Documentación + PI DIRECTEMAR | Secc. 8 |
| G10 | Punto 5 bases técnicas | Secc. 3.3–3.11 |
| Legados | Interoperabilidad 5.g | Secc. 3.9 |
| Integraciones | Hub + flujos por sistema | Secc. 3.9.1–3.9.7 |
| POC integraciones | Plan Hito 1 | Secc. 3.12 |
| Soporte | Mesa ayuda + portal tickets | Secc. 3.10 |
| M01–M06 | Módulo emisión OO.II. | Secc. 3.3 |
| M07–M09 | Gestión documentos cobro | Secc. 3.4 |
| M10–M14 | Gestión cobranza | Secc. 3.5 |
| M15–M17 | Reportes y trazabilidad | Secc. 3.6 |
| M18 | Pago a terceros | Secc. 3.7 |
| M19–M20 | Sistema / administración | Secc. 3.2, Secc. 3.8 |
| M21–M22 | Gestión tarifas | Secc. 3.8 |
| SLA | Tiempos Anexo B tabla 3 | Secc. 4 |
| Matriz | R001–R018 | `matriz-cumplimiento.md` |

---

## 1. Resumen ejecutivo y problema

DIRECTEMAR requiere reemplazar el sistema de recaudaciones (operativo desde 2003) por una plataforma moderna de **emisión de Órdenes de Ingreso**, **gestión de cobranza** y **recaudación**, integrada con sistemas marítimos y contabilidad, con **soporte de 48 meses**.

**Propuesta:** desarrollo por hitos + **capa de integración** desacoplada (API + eventos + batch), POC temprano en Hito 1 (bases 5.f.2 / 5.g), despliegue progresivo en capitanías, cumpliendo evaluación técnica vía **anexo B** trazable.

## 2. Análisis de bases y plazos

- **ID:** 3134-72-LR26 | **Presupuesto tope:** $434.042.600 IVA incl.
- **Componentes:** $314M desarrollo+puesta en marcha; $120M soporte 48m
- **Cronograma licitación:** ver concepto [overview](../../../memory-bank/knowledge/concepts/licitaciones/armada-2026/overview.md)
- **Modificación 11-ago-2026:** respuestas consultas hasta 24-ago-2026

## 3. Arquitectura propuesta

```mermaid
flowchart TB
    subgraph canales [Canales]
        Web["Portal y ODR"]
        Presencial["Capitanias offline"]
    end
    subgraph core [Core OOII]
        API["API Gateway JWT"]
        Emision[Emision OOII]
        GestionDoc[Gestion documentos]
        Cobranza[Cobranza]
        Recaudacion[Recaudacion]
    end
    subgraph hub [Capa integracion]
        INT[Integration Hub]
        Batch[Jobs batch conciliacion]
        EVT[Bus eventos outbox]
    end
    subgraph internos [Sistemas DIRECTEMAR]
        SIAN[SIAN]
        INTERMAR[INTERMAR]
        Planillas[Planillas practicaje]
        RegNaves[Registro naves]
        Legados[Apps legadas]
    end
    subgraph externos [Externos]
        Contab[Sistema contable]
        BCCh["BC Chile CMF"]
        BE["Banco Estado"]
    end
    subgraph datos [Persistencia]
        DB[("SQL Server 2022")]
        Audit[Auditoria]
    end
    Web --> API
    Presencial --> API
    API --> Emision
    Emision --> GestionDoc
    GestionDoc --> Cobranza
    Cobranza --> Recaudacion
    API --> INT
    INT --> SIAN
    INT --> INTERMAR
    INT --> Planillas
    INT --> RegNaves
    INT --> Legados
    INT --> Contab
    INT --> BCCh
    Batch --> BE
    Batch --> DB
    INT --> EVT
    EVT --> DB
    Emision --> DB
    INT --> Audit
```

**Stack obligatorio (G02 — bases técnicas 2.a–2.b):**

| Capa | Tecnología |
|------|------------|
| BD | **MS SQL Server 2022** (servidor DIRECTEMAR) — datos persistentes, no en contenedor |
| Aplicación | **Docker** en Linux (servidor aplicación DIRECTEMAR) |
| Backend | Servicios API REST — **Java / Node / Python** (última versión estable al entrega) |
| Frontend | **JavaScript / TypeScript** — SPA web + estación desktop capitanías (Windows 10+, sin internet) |
| ORM / datos | ORM y/o procedimientos almacenados |
| Integración | API REST + cola mensajes (contabilidad, SIAN, INTERMAR, Banco Estado, ODR) |
| Identidad | **Active Directory** + sesiones **JWT** |
| Repo | **GitLab privado** oferente → transferencia a DIRECTEMAR en producción |
| Cifrado tránsito | **TLS 1.3 o superior** |
| Observabilidad | Logs centralizados, métricas, alertas |

---

### 3.2 Requerimientos técnicos generales (Anexo B — cumple)

#### G01 — ADMINISTRACIÓN (anexo 1, punto 6)

Módulo **Administración del Sistema** centralizado:

- Mantenedor de usuarios, roles y permisos por capitanía / oficina
- Parametrización global: calendarios, feriados, tipos documento, medios de pago
- Configuración integraciones (endpoints SIAN, INTERMAR, contabilidad)
- Monitor de jobs batch (tipo cambio, conciliaciones, alertas mora)
- Consola auditoría: quién cambió qué, cuándo, desde qué IP

#### G02 — INFRAESTRUCTURA TECNOLÓGICA

Ver tabla stack arriba y Secc. 6 DevOps. Arquitectura **modular desacoplada**, escalable horizontalmente en capa API y servicios de integración.

#### G07 — Dólar observado (anexo 1, N° 2)

Job programado (diario pre-apertura operativa) que:

1. Consume API/publicación **Banco Central de Chile** o **CMF** para dólar observado
2. Persiste valor, fecha y fuente en tabla parametrización
3. Fallback manual por rol Finanzas si fuente externa no disponible (auditoría obligatoria)
4. Propaga valor a módulo emisión OO.II. en USD el mismo día hábil

#### G10 — REQUERIMIENTO DEL SISTEMA (punto 5 bases técnicas)

Cumplimiento transversal desarrollado en Secc. 3.3–3.11 por módulo. **Estados OO.II. (Anexo 1):** impaga → pagada → depositada; además anulada e incobrable. Trazabilidad completa emisión → recaudación → contabilidad externa. Ver concepto [bases-tecnicas-anexo-1.md](../../../memory-bank/knowledge/concepts/licitaciones/armada-2026/bases-tecnicas-anexo-1.md).

---

### 3.3 Módulo de emisión de documentos de cobro (M01–M06)

**Campos mínimos OO.II. (Anexo 1):** usuario marítimo (RUT), nave, tarifa detallada, montos CLP/USD con tipo cambio, desglose **DIRECTEMAR / FONLIT / viáticos / terceros**, N° planilla, fechas emisión/vencimiento, glosa manual si emisión presencial.

| ID | Requisito Anexo B | Solución propuesta |
|----|-------------------|-------------------|
| **M01** | OO.II. y egreso en CLP y USD | Emisión online (portal) y manual (estación capitanía). Múltiples tarifas por OO.II. con unidad ejecutora distinta. Orden egreso anula/modifica/reversa OO.II. (nota crédito). PDF + impresión + email automático. |
| **M02** | Tasa interés morosidad manual | Parametrización central Finanzas: tasa diaria vigente, historial. Fórmula: monto OO.II. vencida × tasa × días atraso. **No** interés sobre interés (OO.II. mora excluida). |
| **M03** | Duplicados OO.II. y egreso | Duplicado PDF con marca **DUPLICADO**; traza usuario/fecha y referencia al original. |
| **M04** | Alertas suspensión servicio | Restricciones configurables por usuario marítimo, tarifa, nave y puerto al emitir; alertas tempranas internas y a cliente según reglas apremio. |
| **M05** | Cálculo y emisión automática mora | **Presencial:** al registrar pago OO.II. vencida → OO.II. mora automática (PDF/email). **ODR/web:** integración carrito Banco Estado — comprobante informa mora pagable al instante. **Medios externos:** al reconocer pago TXT/conciliación → genera OO.II. mora y email. |
| **M06** | Envío OO.II. por email | SMTP institucional con PDF adjunto; reintentos, log entrega, duplicados por email bajo demanda. |

**Integraciones emisión:** planillas inspección/practicaje/pilotaje, SIAN, INTERMAR, registro naves, contabilidad, **dólar observado BC/CMF** (job diario Secc. 3.2 G07). **Medios recaudación:** Caja Vecina, sucursales y botones Banco Estado (TXT diario), POS y webpay (reporte diario), **ODR** (carrito multi-documento).

---

### 3.4 Módulo de gestión de documentos de cobro (M07–M09)

**Estados OO.II. gestionados:** impaga (post-emisión) → pagada → depositada; anulada (orden egreso); incobrable (resolución DG/subdirector → contabilidad).

| ID | Requisito | Solución propuesta |
|----|-----------|-------------------|
| **M07** | Registro pago (anexo 1, punto 3) | Registro manual y automático (Banco Estado, POS, web). Captura entidad recaudadora, fecha, medio pago. Seguimiento pagado→depositado por ente recaudador. Hecho económico → contabilidad automática. |
| **M08** | Cambio excepcional moneda | Solicitud Usuario Local con comentario → bandeja Usuario Finanzas autoriza CLP↔USD; traza usuario autorizador; sincroniza emisión, cobranza y contabilidad. |
| **M09** | Copias comprobante pago | Comprobante PDF; reimpresión **COPIA** con auditoría. Reporte documentos pagados pendientes de depósito por recaudador. |

---

### 3.5 Módulo de gestión de cobranza (M10–M14)

| ID | Requisito | Solución propuesta |
|----|-----------|-------------------|
| **M10** | Alertas medidas apremio | Calendario de hitos legales/operativos por OO.II.: pre-aviso vencimiento, vencimiento, escalamiento apremio; tareas asignadas a rol cobranza. |
| **M11** | API + reporte suspensiones | API REST `GET /suspensiones` (filtros capitanía, RUT armador, estado); reporte web y export con listado usuarios marítimos suspendidos y motivo. |
| **M12** | Autorización excepcional Local→Finanzas | Bandeja solicitudes Usuario Local: emitir OO.II. excepcional o cambio moneda; Finanzas aprueba/rechaza con comentario; queda traza auditable. |
| **M13** | Levantar suspensiones excepcional | Tras autorización Finanzas, acción manual levantamiento con motivo; notifica sistemas dependientes (SIAN si aplica). |
| **M14** | Levantamiento automático al pagar | Al registrar pago total OO.II. vencida (M07), job revierte suspensión automáticamente y notifica usuario marítimo. |

---

### 3.6 Módulo de reportes de gestión y trazabilidad (M15–M17)

| ID | Requisito | Solución propuesta |
|----|-----------|-------------------|
| **M15** | Reportes parametrizables | Constructor filtros: capitanía, rango fechas, moneda, estado OO.II., armador, tipo servicio; guardado plantillas por rol. |
| **M16** | Export PDF y Excel | Botones export en cada reporte; Excel Open XML; PDF con logo DIRECTEMAR. |
| **M17** | 4 reportes mínimos tiempo real / rango | **(1)** Emisión diaria OO.II. por capitanía; **(2)** Recaudación vs emitido (conciliación); **(3)** Cartera impaga por antigüedad; **(4)** Suspensiones activas e históricas. Actualización near-real-time (< 5 min) o batch horario configurable. |

---

### 3.7 Módulo de pago a terceros (M18)

| ID | Requisito | Solución propuesta |
|----|-----------|-------------------|
| **M18** | 2 reportes parametrizables | **(1)** Detalle pagos a terceros por periodo y concepto; **(2)** Resumen consolidado por capitanía/beneficiario. Filtros parametrizables y export PDF/Excel. Integración contable para montos transferidos. |

---

### 3.8 Módulo administración, tarifas y procedimientos (M19–M22, G01)

| ID | Requisito | Solución propuesta |
|----|-----------|-------------------|
| **M19** | Validación usuario ingreso | Login SSO + segundo factor según política DIRECTEMAR; captcha tras N intentos fallidos; bloqueo temporal cuenta. |
| **M20** | Admin permisos por módulo | Matriz rol×módulo×acción (crear/leer/aprobar/exportar); delegación temporal; revisión trimestral accesos. |
| **M21** | CRUD tarifas | ABM tarifas PROTADER: código, descripción, monto CLP/USD, vigencia, servicio asociado; validación no solapamiento vigencias. |
| **M22** | Auditoría cambios tarifas | Log inmutable: valor anterior/nuevo, usuario, timestamp, motivo; reporte auditoría exportable. |

---

### 3.9 Arquitectura de integración (bases 5.g + Anexo 1, punto 2.c)

Principio: **Integration Hub** (servicio Docker dedicado) desacopla módulos OO.II. de sistemas externos. Patrones combinados según origen del dato:

| Patrón | Uso | Garantía |
|--------|-----|----------|
| **API REST síncrona** | Creación OO.II. desde SIAN/INTERMAR/planillas; consulta suspensiones (M11) | Idempotencia por `correlationId` + timeout/reintento |
| **Eventos / outbox** | Hechos contables (emisión, pago, incobrable); notificación mora ODR | Entrega at-least-once; tabla `integration_outbox` en SQL Server |
| **Batch / ETL** | TXT Banco Estado; conciliación POS/webpay; migración histórica | Jobs programados + log por archivo |
| **Vistas SQL** | Legados que hoy leen BD recaudaciones (5.g.1) | Vistas equivalentes sobre esquema nuevo |
| **Escritura directa controlada** | Legados autorizados escriben vía SP/API (5.g.2) | Validación constraints + auditoría |

Trazabilidad: cada intercambio registra timestamp, sistema origen, payload hash, resultado y usuario/job.

#### 3.9.1 Datos maestros y planillas (Anexo 1, punto 2.c.1–2.c.2)

| Fuente | Datos | Mecanismo | Disparador |
|--------|-------|-----------|------------|
| BD usuarios marítimos | RUT, razón social, tipo persona | Sync nocturno + cache local | Job 05:00 o lectura bajo demanda |
| Registro naves | Nombre, señal, TRG, bandera | API/BD según levantamiento Hito 1 | Emisión OO.II. |
| Prácticos / pilotos / inspectores | RUT, clasificación | BD planillas | Emisión por servicio |
| Planillas practicaje/pilotaje/inspección | N° planilla, montos DIRECTEMAR/FONLIT/viáticos/terceros | **Pull** al emitir o **push** evento “planilla cerrada” | Cierre planilla en sistema origen |
| Dólar observado | Valor diario CLP/USD | Job BC Chile o CMF (Secc. 3.2 G07) | Pre-apertura día hábil |

**Desglose contable en emisión:** el Hub recibe líneas de planilla ya separadas por plan de cuentas; el módulo emisión arma OO.II. con líneas múltiples (tarifa × unidad ejecutora) sin recalcular montos de terceros en core.

#### 3.9.2 SIAN e INTERMAR

| Aspecto | Diseño |
|---------|--------|
| Dirección | SIAN/INTERMAR → Hub → Emisión OO.II. |
| Contrato API | `POST /integrations/v1/ooii/requests` — parámetros equivalentes al flujo actual de generación OO.II. (bases 5.g.3) |
| Respuesta | `ooiiId`, correlativo DIRECTEMAR, PDF URL, estado `impaga` |
| Identificadores | **Mantiene patrón actual** OO.II. / OOEE (5.g.4) — mapeo documentado en Hito 1 |
| Errores | Códigos HTTP + catálogo negocio; reintentos idempotentes 24 h |
| Suspensiones | SIAN consulta `GET /integrations/v1/suspensiones?rut=` antes de permitir nuevos servicios (Anexo 1, punto 4.e) |

**Flujo:** servicio aprobado en SIAN/INTERMAR → solicitud OO.II. → validación tarifa/suspensiones → persistencia → PDF/email → evento contable devengación.

#### 3.9.3 Sistema contable externo

| Hecho económico | Momento | Integración |
|-----------------|---------|-------------|
| Emisión OO.II. | Al pasar a `impaga` | Asiento devengado — evento outbox |
| Registro pago | Estado `pagada` | Asiento ingreso + medio pago |
| Depósito recaudador | Estado `depositada` | Asiento traspaso según ente |
| Orden egreso / anulación | Estado `anulada` | Reverso / nota crédito contable |
| Incobrable | Resolución DG | Asiento castigo — integración obligatoria Anexo 1 |

Mecanismo: adaptador configurable (REST/SOAP/archivo plano) definido en levantamiento; cola `contabilidad_pending` con reintentos y bandeja Finanzas para excepciones. **Cuadratura diaria** reporte M17 vs contabilidad.

#### 3.9.4 Banco Estado y medios de recaudación externa

| Medio | Entrada | Procesamiento | Estado OO.II. |
|-------|---------|---------------|---------------|
| Caja Vecina | Proceso directo BE → BD (hoy histórica) | **Redirección** al SQL Server 2022 nuevo (5.g + Anexo 1) | `pagada` automática |
| Sucursales / botón pago CLP-USD | TXT diario BE | Parser batch + matching por correlativo/monto | `pagada` |
| POS / webpay | Reporte diario adquirente | Batch conciliación | `pagada` |
| Pago OO.II. vencida | Cualquier medio | Tras confirmar pago → **OO.II. mora automática** (M05) | nueva OO.II. `impaga` |

Job conciliación: unmatched → bandeja Usuario Local; duplicados bloqueados por idempotencia de comprobante.

#### 3.9.5 Oficina Digital de Recaudaciones (ODR)

| Paso | Comportamiento |
|------|----------------|
| 1 | Usuario selecciona OO.II. impagas en carrito ODR (portal DIRECTEMAR) |
| 2 | ODR invoca Hub: `POST /integrations/v1/odr/checkout` con lista IDs |
| 3 | Si OO.II. vencida → Hub calcula mora y **añade** OO.II. mora al carrito antes del pago |
| 4 | Post-pago Banco Estado → webhook/callback ODR ↔ Hub confirma estados |
| 5 | Comprobante ODR muestra mora emitida pagable en misma sesión (Anexo 1, punto 2.c.4.b) |

Contrato ODR acordado en levantamiento; pruebas en ambiente QA DIRECTEMAR incluidas en POC Secc. 3.12.

#### 3.9.6 Interoperabilidad legados (bases 5.g.1–5.g.5)

| # Bases | Entrega |
|---------|---------|
| 5.g.1 Vistas | Catálogo `vw_legacy_*` documentado; equivalencia 1:1 campos críticos validada con dueños de cada legado |
| 5.g.2 Escritura | Procedimientos almacenados `sp_legacy_*` con validación; solo roles técnicos legado |
| 5.g.3 APIs OO.II. | OpenAPI publicado; compatibilidad parámetros entrada/salida actuales |
| 5.g.4 Identificación | Misma numeración/correlativo OO.II. y OOEE; tabla mapeo legacyId ↔ newId durante transición |
| 5.g.5 Migración | Plan por fases (Secc. 3.12); cutover por capitanía o módulo según DIRECTEMAR |

Coexistencia: periodo dual-run con comparación automática de totales emitidos/recaudados por día.

#### 3.9.7 Seguridad y operación de integraciones

- Credenciales por integración en vault/variables Docker — rotación anual
- TLS 1.3+ en todo tráfico externo; legados en red DIRECTEMAR sin exposición internet
- Monitor Integration Hub: latencia, tasa error, cola outbox pendiente — alertas mesa Secc. 3.10
- Ventana contable **día 25 – día 10**: solo integraciones críticas pago; cambios vía Finanzas

---

### 3.12 Plan de integración y POC (bases 5.f.2 — Hito 1)

Entregable Hito 1 incluye **Documento de arquitectura de integración** + actas POC firmadas DIRECTEMAR.

| Fase | Semanas | Actividad | Criterio éxito POC |
|------|---------|-----------|-------------------|
| **D1 Descubrimiento** | 1–3 | Talleres por sistema; inventario APIs/BD/TXT actuales; matriz datos | Documento interfaces aprobado |
| **P1 Planillas + maestros** | 4–5 | Lectura planilla practicaje → borrador OO.II. multimoneda | OO.II. PDF con desglose FONLIT/terceros |
| **P2 SIAN o INTERMAR** | 6–7 | `POST` creación OO.II. end-to-end en QA | OO.II. `impaga` + correlativo legacy OK |
| **P3 Contabilidad** | 8–9 | Evento emisión + pago → mock/adaptador contable | Asiento recibido sin error |
| **P4 Banco Estado** | 10 | Ingesta TXT muestra + Caja Vecina sandbox | Estado `pagada` + conciliación |
| **P5 ODR** | 11 | Carrito con OO.II. vencida → mora en checkout QA | Comprobante incluye mora |
| **Cierre POC** | 12 | Informe riesgos/residuos; actualización Gantt integraciones | Acta DIRECTEMAR |

Pruebas integración legados (5.f.2) en **ambiente QA DIRECTEMAR** antes de QA formal por módulo (5.h). Cada Hito posterior incluye regresión de interfaces afectadas.

**Riesgo residual mitigado:** complejidad legado → budget 15% HH Hito 1 en integración; 850 HH evolutivas para ajustes post marcha blanca.

### 3.10 Mesa de ayuda y portal de incidencias (bases 5.b–5.c)

| Componente | Detalle ofertado |
|------------|------------------|
| Canales | Teléfono Chile, email, **portal web de incidencias** |
| Horario | **8:00–17:00** días hábiles (mesa operativa) |
| Portal tickets | Acceso irrestricto DIRECTEMAR; **cierre solo DIRECTEMAR**; ticket único por incidencia |
| Campos ticket | Fecha/hora falla, descripción, reportante, estado, solución, criticidad, adjuntos evidencia |
| Export | Incidencias mensuales filtrables (fecha, estado, reportante) |
| Escalamiento | Procedimiento jerárquico documentado: ejecutivo → líder técnico → gerente general (nombre, cargo, email, teléfono Chile) |
| Tipos falla | Mayor/urgente (operación detenida), menor (funciones secundarias), mantención preventiva |
| Regla cierre contable | Fallas entre **últimos 4 y primeros 4 días hábiles** del mes = **falla mayor** |

---

### 3.11 Metodología y entregables diseño (bases 6 + Anexo 1 intro)

Fase de levantamiento entrega: documento requerimientos, **mockups todos los módulos**, modelo BD, arquitectura software (mockups + modelo incluidos en Hito 1 Anexo D).

Capacitación: **1 día por módulo** + **1 semana** usuarios finales. Garantía técnica **3 meses** post go-live completo (5.m).

Oferta incluye **850 HH** evolutivas (sin vencimiento durante contrato) — ver Secc. 4.1. Valor hora adicional: [`anexo-d-economico.md`](anexo-d-economico.md) Cuadro 3.

---

## 4. Requisitos no funcionales y SLAs

Valores **contractuales** (bases 5.d.2) y **oferta para evaluación** (Cláusula 10 — maximizar puntaje):

| NFR | Contractual (bases) | **Valor ofertado** | Evaluación 100 pts | % técnica |
|-----|---------------------|--------------------|--------------------|-----------|
| Diagnóstico falla | ≤ 4 h desde notificación | **≤ 4 h** | ≤ 4 h (inadmisible > 8 h) | 10% |
| Falla menor | ≤ 2 días háb. post diagnóstico | **< 1 día hábil** | < 1 día (inadmisible > 2 días) | 10% |
| Falla mayor/urgente | ≤ 1 día hábil post diagnóstico | **< 8 horas** | **< 8 h** (inadmisible > 24 h) | 15% |
| Informe post-solución | ≤ 48 h desde solución | **≤ 48 h** | < 48 h (0 pts si > 48 h) | 5% |
| Respuesta UI | ≤ 5 s (incumplimiento = falla menor) | ≤ 5 s | — | — |
| Indisponibilidad | ≤ 7 h/mes | ≤ 7 h/mes | — | — |
| Marcha blanca | ≥ 30 días corridos por hito | **≥ 30 días** | Anexo B G06 | — |

### 4.1 Horas evolutivas (bases 5.e)

Oferta incluye **mínimo 400 HH** de mejoras evolutivas sin vencimiento durante vigencia contrato (48 meses soporte). **Valor ofertado: 850 HH** (100 pts evaluación — umbral > 800 HH). Valor hora adicional en [`anexo-d-economico.md`](anexo-d-economico.md) Cuadro 3. Ponderación evaluación: **> 800 HH = 100 pts**; **400–800 HH = 50 pts**; **< 400 HH = inadmisible**.

## 5. Seguridad y cumplimiento (G03, G04)

**G03 — bases técnicas 2.c:**

| Control | Implementación |
|---------|----------------|
| Autenticación | **Active Directory** + sesiones **JWT**; MFA roles críticos |
| Autorización | RBAC granular (Secc. 3.8 M20) |
| Cifrado tránsito | **TLS 1.3+** (mínimo bases) |
| Cifrado reposo | BD y backups cifrados |
| Segregación | Ambientes Dev/QA/Prod aislados |
| Auditoría | Log centralizado accesos y cambios OO.II./tarifas |
| Hardening | OWASP Top 10, scans CI, parches mensuales |
| Continuidad | Backup diario, RPO 1h, RTO 4h |

**G04 — Acuerdo reserva y confidencialidad:**

El oferente **acepta** suscribir acuerdo de reserva y confidencialidad con DIRECTEMAR previo acceso a información clasificada o sistemas internos. Personal asignado firmará NDAs individuales; acceso mínimo necesario por rol.

Ver patrón [patron-matriz-seguridad.md](../../../memory-bank/knowledge/concepts/_shared/patron-matriz-seguridad.md).

## 6. DevOps, CI/CD e infraestructura

- Repositorio **GitLab privado** (oferente) con transferencia código/config a DIRECTEMAR al paso a producción
- Contenedores **Docker** en Linux; persistencia exclusiva en **MS SQL Server 2022**
- IaC ambientes Dev / QA / Prod; pipeline CI: tests + SAST + despliegue automatizado
- Backups diarios, DRP documentado; monitoreo (métricas, logs, trazas)
- Mantención preventiva: informe **48 h hábiles** antes de parches; upgrades con informe **5 días hábiles** antes

## 7. FinOps y TCO

Techo contractual **$434.042.600 IVA incl.** — estrategia y desglose en [`anexo-d-economico.md`](anexo-d-economico.md):

| Componente | IVA incl. (oferta recomendada) |
|------------|-------------------------------|
| Hitos desarrollo (techo) | $ 314.042.600 |
| Soporte 48 meses (−4,7%) | $ 114.388.398 |
| **Total portal** | **$ 428.430.998** |

Oferta portal (neto): **$ 360.026.049** + IVA. Incluye **850 HH** evolutivas; hora adicional **$48.000** neto.

## 8. Documentación y propiedad intelectual

- Entrega documentación según bases técnicas punto 5.k (manuales, diseño, capacitación) al cierre de **cada Hito**
- **Propiedad intelectual del software desarrollado: DIRECTEMAR** (Anexo B criterio G09)
- Acuerdo de reserva y confidencialidad con DIRECTEMAR (criterio G04)

### 8.1 Garantía técnica del sistema (bases 5.m — Anexo C)

Ver detalle en [`anexo-c-normativa-garantia.md`](anexo-c-normativa-garantia.md) Parte 2 y DJ firmada Parte 1.

| Aspecto | Compromiso |
|---------|------------|
| Alcance | Todos los módulos + integraciones |
| Vigencia | Desde recepción conforme **Hito 1** hasta **3 meses** post producción completa |
| Cobertura | Defectos software, estabilidad, funcionamiento vs. bases — **sin costo** DIRECTEMAR |
| SLAs garantía | Mismos tiempos Secc. 4 vía mesa ayuda y portal incidencias |
| Ventana contable | Sin cambios programados día **25** al **10** mes siguiente |

## 9. Arquitectura agéntica / IA

No es requisito explícito de bases. **Fuera de alcance** salvo directriz contratante.

## 10. Plan de proyecto — WBS y cronograma

Incluye **marcha blanca mínima 30 días corridos** post go-live (Anexo B G06).

Hitos alineados a evaluación y puesta en producción:

### WBS resumido (referencia — usable en Word)

| Fase | Actividad | Duración | Hito Anexo D |
|------|-----------|----------|--------------|
| Análisis | POC integraciones P1–P5 (sección 3.12) | 60 días | Hito 1 inicio |
| Análisis | Levantamiento + doc integración | 15 días | Hito 1 |
| Diseño | Arquitectura detallada + mockups | 30 días | Hito 1 |
| Desarrollo | Core emisión OO.II. | 90 días | Hito 2 |
| Desarrollo | Integraciones + cobranza | 60 días | Hito 3 |
| Despliegue | Piloto capitanías | 45 días | Hito 3–4 |
| Despliegue | **Marcha blanca** | **30 días corridos** | Por módulo QA |
| Despliegue | Rollout nacional | 60 días | Hito 5 |
| Soporte | Operación y evolutivas | 48 meses | Cuadro 2 |

Vista simplificada (solo fase implementación; **soporte 48 meses** ver Excel):

```mermaid
gantt
    dateFormat YYYY-MM-DD
    axisFormat %b %Y
    title Cronograma implementacion
    section Analisis
    POC integraciones           :t1, 2026-10-01, 60d
    Levantamiento               :t2, after t1, 15d
    section Diseno
    Arquitectura detallada      :t3, after t2, 30d
    section Desarrollo
    Core emision OOII           :t4, after t3, 90d
    Integraciones cobranza      :t5, after t4, 60d
    section Despliegue
    Piloto capitanias           :t6, after t5, 45d
    Marcha blanca               :t7, after t6, 30d
    Rollout nacional            :t8, after t7, 60d
```

> Si el preview sigue con error, usa el **Excel** (abajo): el gráfico Mermaid es opcional; la tabla WBS y el `.xlsx` son la referencia oficial del cronograma.

Ajustar fechas a contrato adjudicado. Ver [patron-cronograma-gantt.md](../../../memory-bank/knowledge/concepts/_shared/patron-cronograma-gantt.md).

**Cronograma editable (Excel tipo Project):** [`excel/plan-proyecto-armada-2026.xlsx`](excel/plan-proyecto-armada-2026.xlsx) — hojas *Cronograma*, *Gantt*, *POC Integraciones*.

## 11. Matriz de riesgos

| Riesgo | Prob. | Impacto | Mitigación |
|--------|-------|---------|------------|
| Complejidad integraciones legacy | Alta | Alta | POC Secc. 3.12 Hito 1; Integration Hub + vistas 5.g |
| Adopción 60 oficinas | Media | Alta | Capacitación + piloto + soporte onsite |
| Techo presupuestal | Media | Alta | WBS con hitos pagables; control scope |
| Plazos subsanación 48h | Media | Media | Checklist pre-envío interno |
| Multimoneda CLP/USD | Baja | Media | Reglas parametrizables + pruebas |

## 12. Checklist pre-envío

Ver `checklist-pre-envio.md`. Guía revisión interna: [`revision-hector.md`](revision-hector.md).
