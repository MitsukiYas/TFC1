# Opción c) — scripts de verificación

1. `python extraer_piezas_step.py MECANISMO_ORIENTACION_v74.stp` (en una carpeta vacía): separa cada pieza del STEP en un `.brep`.
2. `python nuevo.py`: construye el sin fin, el soporte del motor y la carcasa modificados, el motor según su ficha (17HS16-2004S1), el F688-2RS, el anillo DIN 471-8 y los 4 tornillos ISO 7380 M3 × 16, e imprime las interferencias entre piezas.
3. `python chk2.py`: holguras mínimas entre piezas.
4. `fig_conjunto.py`, `fig_sinfin.py`, `fig_soporte.py`: figuras (cortes calculados del modelo).

Requiere `cadquery` (2.x) y `matplotlib`.
