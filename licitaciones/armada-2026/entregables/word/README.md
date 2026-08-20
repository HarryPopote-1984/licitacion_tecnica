# Export Word — armada-2026

Archivos generados por `scripts/export-anexos-word.py`.

| Archivo | Uso Mercado Público |
|---------|---------------------|
| `propuesta-tecnica.docx` | Cuerpo técnico — exportar PDF numerado |
| `anexos-oferta.docx` | Anexos A.1, A.2, B, C, D (plantilla oficial rellenada) |
| `mapa-paginas.txt` | Referencia sección → página estimada |

## Regenerar

1. Completar `../oferente.yaml` (copiar desde `oferente.example.yaml`)
2. Ejecutar:

```bash
python3 licitaciones/armada-2026/scripts/export-anexos-word.py
```

3. Abrir `propuesta-tecnica.docx` en Word → vista impresión → **ajustar páginas** en Anexo B si difieren del estimado
4. Firmar anexos en `anexos-oferta.docx` (A.1, A.2, B, C, D)

## Notas

- Las páginas son **estimadas** (~42 líneas/página). Validar en Word antes de un envío futuro.
- Campos vacíos en A.1/A.2/C = `oferente.yaml` en blanco (modo local).
- **No subir** estos archivos a Mercado Público sin autorización explícita del usuario.
