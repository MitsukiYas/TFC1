"""Planos normalizados (borrador) de las placas base L11 y motor L12 del mecanismo de elevacion, segun 1MTR03.

STEP MECANISMO_ELEVACION (PLACA BASE / PLACA MOTOR ELEVACION): chapa Al 6061-T6 de 5, 229,8 x 90 con un
estrechamiento a 61 (base: rampa de y = 100 a 160; motor: de 100 a 133). Coordenadas del CAD: x a lo ancho
(0..90), y a lo largo (0..229,8). En el plano: u = 229,8 - y (cota desde el extremo derecho, origen 0),
v = x (desde el borde superior). Cotas de situacion escalonadas desde el extremo izquierdo y el borde superior (clase 3).
"""
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "SubsistemaEstructura" / "Planos" / "Normalizados"))
from plano_pucp import Sheet, THICK, THIN

Lp, Wp, T = 229.8, 90.0, 5.0


def plano(numero, nombre, rampa_y, holes, extras, notas):
    sh = Sheet()
    X0, Y0 = 70.0, 225.0                         # esquina superior derecha de la placa en el papel = (u0, v0)
    P = lambda x, y: (X0 + 229.8 - y, Y0 - x)     # placa: y hacia la izquierda desde el extremo, x hacia abajo
    PX = lambda x, y: P(x, y)
    out = [(0, 0), (0, Lp), (61, Lp), (61, rampa_y), (90, 100), (90, 0), (0, 0)]
    sh.line([P(*p) for p in out])
    for d, x, y in holes:
        c = P(x, y)
        sh.circle(c, d)
        r = d / 2 + 2.5
        sh.centerline((c[0] - r, c[1]), (c[0] + r, c[1])); sh.centerline((c[0], c[1] - r), (c[0], c[1] + r))
    for e in extras:
        e(sh, P)
    # ------------------------------------------------ cotas de situacion (clase 3: escalonadas, de menor a mayor)
    U = lambda u: X0 + u                          # u desde el borde izquierdo (y = 229,8)
    V = lambda v: Y0 - v                          # v desde el borde superior (x = 0)
    centros = {(round(Lp - y, 2), round(x, 2)): d for d, x, y in holes}
    def top(u):                                   # punto mas alto del agujero mas alto en esa u
        vv = min(v for (uu, v) in centros if abs(uu - u) < 0.01)
        return V(vv) + centros[[k for k in centros if abs(k[0] - u) < 0.01 and k[1] == vv][0]] / 2
    for i, u in enumerate((20, 30, 55, 95)):
        sh.hdim(U(0), U(u), Y0, top(u), Y0 + 8 + 7 * i, f"{u:g}")
    sh.hdim(U(30), U(180), top(30), top(180), Y0 + 36, "150")
    if (190.0, 10.0) in centros:
        sh.hdim(U(180), U(190), top(180), top(190), Y0 + 36, "10", inside=False, tx=U(190) + 7)
    sh.hdim(U(217.49), U(Lp), top(217.49), Y0, Y0 + (15 if (153.48, 18.48) in centros else 8), "12,31", inside=False,
            tx=U(Lp) + 9)
    if (153.48, 18.48) in centros:
        sh.hdim(U(153.48), U(206.52), top(153.48), top(206.52), Y0 + 8, "53,04")
        sh.vdim(V(71.52), V(18.48), U(153.48) - 3.3, U(153.48) - 3.3, U(153.48) - 10, "53,04")
    for i, v in enumerate((10, 30, 45)):
        sh.vdim(V(v), V(0), U({10: 20, 30: 55, 45: 30}[v]) - 3.5, U(0), U(0) - 8 - 8 * i, f"{v:g}")
    sh.vdim(V(58.11), V(0), U(217.49) + 3, U(Lp), U(Lp) + 8, "58,11")
    # cotas del contorno
    yb = Y0 - Wp - 10
    sh.hdim(X0, X0 + Lp, Y0 - Wp, Y0 - 61, yb - 16, "229,8")
    sh.hdim(X0 + Lp - 100, X0 + Lp, Y0 - Wp, Y0 - Wp, yb, "100")
    sh.hdim(X0, X0 + Lp - rampa_y, Y0 - 61, Y0 - Wp, yb - 8, f"{Lp - rampa_y:g}".replace(".", ","))
    xr = X0 + Lp
    sh.vdim(Y0 - Wp, Y0, xr, xr, xr + 16, "90")
    sh.vdim(Y0 - 61, Y0, X0, X0, X0 - 34, "61")
    # leyenda de agujeros
    ly = 118.0
    tipos = {}
    for d, x, y in holes:
        tipos.setdefault(d, 0); tipos[d] += 1
    # vista lateral (espesor)
    sh.text(X0 + 122, Y0 - 80, "e = 5", 3.5, ha="left")      # espesor (pieza plana, ISO 129-1)
    sh.text(25, 282, "BORRADOR — no válido para fabricación", 3.5, ha="left", va="top", color="#c00000")
    sh.notes(["NOTAS:"] + notas + ["Acotado por coordenadas desde el extremo y el borde marcados con «0»."
              .join(["", ""]) or ""], y=100) if False else sh.notes(["NOTAS:"] + notas, y=100)
    sh.title_block(nombre, "Al 6061-T6", numero, "1:1", "Ra 6,3", fecha="01-12-2026", excepciones=False)
    sh.save(HERE / f"{numero}_{nombre.lower().replace(' ', '_')}_A3")
    return sh


def leyenda(txt, d, x, y, knee, ang=-45, ha="left", shelf=40):
    import math
    def f(sh, P):
        c = P(x, y)
        r = d / 2
        p = (c[0] + r * math.cos(math.radians(ang)), c[1] + r * math.sin(math.radians(ang)))
        sh.leader(p, knee, txt, h=3.0, ha=ha, shelf=shelf)
    return f


base_holes = [(6.0, 58.11, 12.31), (8.0, 45, 49.8), (8.0, 45, 199.8)] + \
             [(5.5, x, y) for x, y in ((30, 174.8), (10, 134.8), (10, 209.8), (10, 174.8), (10, 39.8), (30, 134.8))]
plano("L11", "PLACA BASE ELEVACIÓN", 160.0, base_holes,
      [leyenda("2 × Ø8 (pivotes)", 8, 45, 199.8, (95, 150), ang=-120, shelf=32),
       leyenda("6 × Ø5,5 (M5)", 5.5, 30, 134.8, (132, 140), ang=-100, shelf=28),
       leyenda("Ø6 H7* (varilla de anclaje)", 6, 58.11, 12.31, (318, 142), ang=-60, shelf=56)],
      ["1. Chapa de Al 6061-T6 de 5 mm, corte láser o agua y taladrado. Cantidad: 1.",
       "2. ISO 2768-mK. Ø8: taladrar con las mismas coordenadas que la placa motor L12 (coaxiales).",
       "3. * Ø6 de la varilla de anclaje con ajuste a presión: ajuste H7 propuesto (varilla Ø6 lisa).",
       "4. Cotas de situación de los agujeros desde el extremo izquierdo y el borde superior.",
       "5. Medidas tomadas del modelo CAD (borrador). Matar filos 0,3 × 45°."])

motor_holes = [(6.0, 58.11, 12.31), (60.0, 45, 49.8), (8.0, 45, 199.8)] + \
              [(6.6, x, y) for x, y in ((18.48, 76.32), (18.48, 23.28), (71.52, 23.28), (71.52, 76.32))] + \
              [(5.0, x, y) for x, y in ((10, 209.8), (10, 134.8), (30, 174.8), (30, 134.8), (10, 174.8))]
plano("L12", "PLACA MOTOR ELEVACIÓN", 133.0, motor_holes,
      [leyenda("Ø60 H8* (centrador NMRVS40)", 60, 45, 49.8, (318, 130), ang=-40, shelf=60),
       leyenda("4 × Ø6,6 (M6), en cuadrado 53,04", 6.6, 71.52, 23.28, (318, 118), ang=-60, shelf=72),
       leyenda("Ø8 (pivote de la base)", 8, 45, 199.8, (95, 150), ang=-120, shelf=48),
       leyenda("5 × Ø5* (M5)", 5, 30, 134.8, (132, 140), ang=-100, shelf=26),
       leyenda("Ø6 H7* (varilla de anclaje)", 6, 58.11, 12.31, (318, 142), ang=-60, shelf=56)],
      ["1. Chapa de Al 6061-T6 de 5 mm, corte láser o agua y taladrado. Cantidad: 1.",
       "2. ISO 2768-mK. El Ø60 y el Ø8 (150 entre ejes) coaxiales con los Ø8 de la placa base L11.",
       "3. * Ajustes propuestos (Ø60 H8, Ø6 H7). Ø5 según CAD; el paso normal para M5 es Ø5,5 (ISO 273).",
       "4. Cotas de situación de los agujeros desde el extremo izquierdo y el borde superior.",
       "5. Medidas tomadas del modelo CAD (borrador). Matar filos 0,3 × 45°."])
print("ok")
