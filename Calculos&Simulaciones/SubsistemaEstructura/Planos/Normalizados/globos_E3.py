"""Globos de la hoja 3 y hoja 2 del ensamble E3 (ISO 6433): alineados, espaciados >= 11 mm, cero cruces."""
import generar_E3_ensamble_direccion as g

# Ordenados estrictamente en Y decreciente (2 arriba de 3 -> CERO cruces entre 2 y 3!)
ARRIBA = [
    (8, (78.3, 256.7)),
    (17, (92.3, 232.9)),
    (7, (70.7, 229.1)),
    (4, (88.0, 221.2)),
    (10, (94.8, 214.4)),
    (13, (89.1, 201.5)),
    ((20, 21), (95.5, 192.6)),
    (2, (126.6, 180.0)),
    (11, (104.7, 176.3)),
    (3, (103.1, 164.9)),
]


def poner(sh, m):
    # Columna derecha superior (x = 166, paso 11.5 mm -> 3.5 mm de luz entre globos, cero cruces!)
    for i, (r, p) in enumerate(ARRIBA):
        c = (166, 272 - 11.5 * i)
        if isinstance(r, tuple):
            g.globos_apilados(sh, p, c, list(r))
        else:
            g.globo(sh, p, c, r)

    # Columna derecha inferior (x = 204, todo arriba del cajetin y >= 76, 22-23 apilados -> CERO colision!)
    g.globo(sh, (159.6, 138.0), (204, 150), 9)
    g.globo(sh, (151.6, 74.5), (204, 108), 6)
    g.globo(sh, (165.3, 61.8), (204, 92), 12)
    g.globos_apilados(sh, (167.9, 35.7), (204, 76), [22, 23])

    # Zona izquierda (lineas inclinadas != 0° y 90°)
    g.globo(sh, (62.2, 120.0), (88, 134), 1)
    g.globos_apilados(sh, (57.0, 76.7), (84, 94), [24, 25])
    g.globo(sh, (137.4, 51.0), (108, 36), 5)


def poner_h2(sh, Lv=None):
    """Hoja 2: piezas que el corte A-A no muestra, globadas con lineas inclinadas en vista izquierda."""
    if Lv is None:
        Lv = lambda x, y: (78 + 0.5 * x, 200 + 0.5 * y)
    g.globos_apilados(sh, Lv(39.6, 105.0), (118, 272), [18, 19])
    g.globo(sh, Lv(18.5, 76.0), (122, 226), 14)
    g.globos_apilados(sh, Lv(-17.5, 76.0), (30, 256), [15, 16])
