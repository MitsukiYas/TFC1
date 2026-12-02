"""Globos de la hoja 3 del ensamble E3 (corte A-A 1:1), alineados en columnas (clase 7-8, ISO 6433).

Puntos de anclaje en mm de la hoja, tomados sobre el corte renderizado (piezas visibles en A-A).
Las referencias 14, 15, 16, 18 y 19 quedan ocultas detras del servo y de la brida de la ref. 4: van en la hoja 2.
"""
import generar_E3_ensamble_direccion as g

ARRIBA = [(8, (78.3, 256.7)), (17, (92.3, 232.9)), (7, (70.7, 229.1)), (4, (88.0, 221.2)),
          (10, (94.8, 214.4)), (13, (89.1, 201.5)), ((20, 21), (95.5, 192.6)), (11, (104.7, 176.3)),
          (2, (126.6, 170.0)), (3, (103.1, 164.9))]
ABAJO = [(9, (159.6, 138.0)), (6, (151.6, 74.5)), (12, (165.3, 61.8)), (22, (167.9, 35.7)), (23, (146.9, 35.5))]


def poner(sh, m):
    for i, (r, p) in enumerate(ARRIBA):
        c = (150, 262 - 9 * i)
        if isinstance(r, tuple):
            g.globos_apilados(sh, p, c, list(r))
        else:
            g.globo(sh, p, c, r)
    for (r, p), y in zip(ABAJO, (138, 104, 90, 76, 62)):
        g.globo(sh, p, (192, y), r)
    g.globo(sh, (137.4, 51.0), (110, 34), 5)
    g.globo(sh, (62.2, 120.0), (85, 122), 1)
    g.globos_apilados(sh, (57.0, 76.7), (80, 92), [24, 25])


def poner_h2(sh):
    """Hoja 2: piezas que el corte A-A no muestra, globadas en la vista desde la rueda (1:2).
    Tornillo y tuerca M3 (18, 19) y separador con su tornillo avellanado (15, 16) van como grupos de
    elementos de union con una sola linea de referencia (clase 7-8, globos agrupados)."""
    Lv = lambda x, y: (75 + 0.5 * x, 205 + 0.5 * y)
    g.globos_apilados(sh, Lv(39.6, 105.0), (112, 270), [18, 19])
    g.globo(sh, Lv(18.5, 76.0), (120, 240), 14)
    g.globos_apilados(sh, Lv(-17.5, 76.0), (32, 250), [15, 16])
