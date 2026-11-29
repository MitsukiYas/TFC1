"""Plano normalizado (borrador) del soporte de motor en L, F1.

Sigue las indicaciones del curso 1MTR03 (Representacion grafica, PUCP):
- Formato A3 horizontal (ISO 216), marco con margen izquierdo de 20 mm y 10 mm en los
  demas lados, bloque de titulo abajo a la derecha (ISO 5457, ISO 7200, sello PUCP MTR).
- Proyeccion del primer diedro (ISO 5456-2): la vista superior va debajo de la frontal
  y la vista desde la derecha (aqui, el corte A-A) va a la izquierda de la frontal.
- Lineas ISO 128-24, grupo 0,5: gruesa 01.2 de 0,5 mm y fina 01.1 / 04.1 de 0,25 mm.
- Escala normalizada 2:1 (ISO 5455).
- Acotado ISO 129, metodo 1 (cifra arriba o a la izquierda de la linea de cota).
- Corte con achurado a 45 grados y 2,5 mm de separacion (ISO 128-50).
- Rugosidad ISO 1302, dibujo simplificado (rugosidad general y excepciones).
- Tolerancia general ISO 2768-mK; ajuste Ø26 H7 segun ISO 286 (IT7, 18-30 mm = 21 um).

Geometria tomada del plano F1_soporte_motor.png (no se cambia ninguna dimension).
Ejes de la pieza: x a lo largo (0..66), y en profundidad (0 = borde libre de la base,
16..20 = ala vertical), z en altura (0 = cara inferior de la base).

Salida: F1_soporte_motor_A3.pdf (vectorial, escala real) y F1_soporte_motor_A3.png.
"""
import math
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, PathPatch
from matplotlib.path import Path as MPath

plt.rcParams["lines.scale_dashes"] = False
plt.rcParams["font.family"] = "DejaVu Sans"

OUT = Path(__file__).resolve().parent
MM2PT = 72 / 25.4
CAP = 0.729                      # altura de mayuscula de DejaVu Sans / em
THICK = 0.5 * MM2PT              # 01.2
THIN = 0.25 * MM2PT              # 01.1, 04.1
CHAIN = (0, (8 * MM2PT, 1 * MM2PT, 0.5 * MM2PT, 1 * MM2PT))
S = 2.0                          # escala 2:1

# ---------------------------------------------------------------- geometria (mm)
L, H, B, T = 66.0, 50.0, 20.0, 4.0
Y_ALA = B - T                    # 16, cara del ala hacia la base
R_INT = 1.0
C26 = (30.0, 21.0)               # centro del Ø26 H7 (x, z)
D26, PCD, D45 = 26.0, 35.0, 4.5
X55, Y55, D55 = (10.0, 30.0, 50.0), 10.0, 5.5

# posicion de las vistas en el papel (mm)
FX, FY = 150.0, 155.0            # frontal: origen x=0, z=0
SX = 60.0                        # corte A-A: y=0 en SX, z=0 en FY
TY = 85.0                        # superior: y=0 en TY, x=0 en FX

fig = plt.figure(figsize=(420 / 25.4, 297 / 25.4))
ax = fig.add_axes([0, 0, 1, 1])
ax.set_xlim(0, 420)
ax.set_ylim(0, 297)
ax.set_aspect("equal")
ax.axis("off")


def fs(h):
    """Tamano de fuente (pt) para una altura de mayuscula h en mm (ISO 3098 tipo B)."""
    return h * MM2PT / CAP


def line(pts, lw=THICK, ls="-", **kw):
    xs, ys = zip(*pts)
    ax.plot(xs, ys, color="k", lw=lw, ls=ls, solid_capstyle="butt", **kw)


def circle(c, d, lw=THICK, ls="-", n=180):
    pts = [(c[0] + d / 2 * math.cos(2 * math.pi * i / n),
            c[1] + d / 2 * math.sin(2 * math.pi * i / n)) for i in range(n + 1)]
    line(pts, lw, ls)


def text(x, y, s, h=3.5, rot=0, ha="center", va="bottom", **kw):
    ax.text(x, y, s, fontsize=fs(h), rotation=rot, ha=ha, va=va, **kw)


def arrow(tip, direction, size=3.0):
    """Flecha cerrada y rellena de 30 grados (ISO 129)."""
    ux, uy = direction
    n = math.hypot(ux, uy)
    ux, uy = ux / n, uy / n
    w = size * math.tan(math.radians(15))
    base = (tip[0] - ux * size, tip[1] - uy * size)
    pts = [tip, (base[0] - uy * w, base[1] + ux * w), (base[0] + uy * w, base[1] - ux * w)]
    ax.add_patch(Polygon(pts, closed=True, color="k", lw=0))


def hdim(x1, x2, yf1, yf2, yd, s, inside=True):
    """Cota horizontal entre x1 y x2; yf = extremo del objeto en cada lado."""
    sgn = 1 if yd > max(yf1, yf2) else -1
    for x, yf in ((x1, yf1), (x2, yf2)):
        line([(x, yf + sgn * 1.0), (x, yd + sgn * 2.0)], THIN)
    if inside:
        line([(x1, yd), (x2, yd)], THIN)
        arrow((x1, yd), (-1, 0))
        arrow((x2, yd), (1, 0))
    else:
        line([(x1 - 7, yd), (x2 + 7, yd)], THIN)
        arrow((x1, yd), (1, 0))
        arrow((x2, yd), (-1, 0))
    text((x1 + x2) / 2, yd + 0.8, s)


def vdim(y1, y2, xf1, xf2, xd, s, inside=True):
    """Cota vertical entre y1 e y2; la cifra se lee desde la derecha (rotada 90)."""
    sgn = 1 if xd > max(xf1, xf2) else -1
    for y, xf in ((y1, xf1), (y2, xf2)):
        line([(xf + sgn * 1.0, y), (xd + sgn * 2.0, y)], THIN)
    if inside:
        line([(xd, y1), (xd, y2)], THIN)
        arrow((xd, y1), (0, -1))
        arrow((xd, y2), (0, 1))
    else:
        line([(xd, y1 - 7), (xd, y2 + 7)], THIN)
        arrow((xd, y1), (0, 1))
        arrow((xd, y2), (0, -1))
    text(xd - 0.8, (y1 + y2) / 2, s, rot=90, ha="right", va="center")


def leader(p_obj, p_knee, s, h=3.5, end="arrow", ha="left", shelf=None):
    """Linea de referencia con flecha sobre el contorno y repisa horizontal."""
    line([p_obj, p_knee], THIN)
    if end == "arrow":
        arrow(p_obj, (p_obj[0] - p_knee[0], p_obj[1] - p_knee[1]))
    w = shelf if shelf is not None else 0.62 * h * len(s)
    x2 = p_knee[0] + (w if ha == "left" else -w)
    line([p_knee, (x2, p_knee[1])], THIN)
    text(p_knee[0] if ha == "left" else x2, p_knee[1] + 0.8, s, h, ha="left")
    return x2


def ra_symbol(x, y, value, h=3.5, removal=True, bar=None):
    """Simbolo ISO 1302 con arranque de material; (x, y) es el vertice."""
    h1, h2 = 1.4 * h, 2.9 * h
    t = math.tan(math.radians(30))
    left = (x - h1 * t, y + h1)
    right = (x + h2 * t, y + h2)
    line([left, (x, y), right], THIN)
    if removal:
        line([left, (x + h1 * t, y + h1)], THIN)
    if value:
        w = bar if bar is not None else 0.62 * h * len(value) + 1.5
        line([right, (right[0] + w, right[1])], THIN)
        text(right[0] + 0.8, right[1] - 0.8, value, h, ha="left", va="top")


def hatch(regions, spacing=2.5, angle=45):
    """Achurado a 45 grados recortado a una o varias regiones (lista de poligonos)."""
    verts, codes = [], []
    for poly in regions:
        verts += list(poly) + [poly[0]]
        codes += [MPath.MOVETO] + [MPath.LINETO] * (len(poly) - 1) + [MPath.CLOSEPOLY]
    clip = PathPatch(MPath(verts, codes), facecolor="none", edgecolor="none")
    ax.add_patch(clip)
    xs = [p[0] for r in regions for p in r]
    ys = [p[1] for r in regions for p in r]
    x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
    span = (x1 - x0) + (y1 - y0)
    k = 0.0
    while k <= span + spacing:
        a = (x0 - (y1 - y0) + k, y0)
        b = (a[0] + (y1 - y0) + 1, y1 + 1)
        ln, = ax.plot([a[0], b[0]], [a[1], b[1]], color="k", lw=THIN)
        ln.set_clip_path(clip)
        k += spacing


# ---------------------------------------------------------------- marco A3
line([(0, 0), (420, 0), (420, 297), (0, 297), (0, 0)], THIN)       # borde del formato
line([(20, 10), (410, 10), (410, 287), (20, 287), (20, 10)], 0.7 * MM2PT)

# ---------------------------------------------------------------- vista frontal
f = lambda x, z: (FX + S * x, FY + S * z)
line([f(0, 0), f(L, 0), f(L, H), f(0, H), f(0, 0)])
line([f(0, T), f(L, T)])                                         # canto de la base
c26 = f(*C26)
circle(c26, S * D26)
holes45 = []
for k in range(4):
    a = math.radians(45 + 90 * k)
    holes45.append((C26[0] + PCD / 2 * math.cos(a), C26[1] + PCD / 2 * math.sin(a)))
    circle(f(*holes45[-1]), S * D45)
circle(c26, S * PCD, THIN, CHAIN)                                # circulo de agujeros 04.1
line([f(C26[0] - 22, C26[1]), f(C26[0] + 25, C26[1])], THIN, CHAIN)
line([f(C26[0], C26[1] - 17), f(C26[0], H + 6)], THIN, CHAIN)    # eje vertical / plano A
for hx, hz in holes45:                                           # ejes radiales
    a = math.atan2(hz - C26[1], hx - C26[0])
    r0, r1 = PCD / 2 - 4.5, PCD / 2 + 4.5
    if abs(math.degrees(a) - 45) < 1:
        r1 = 25.0
    line([f(C26[0] + r0 * math.cos(a), C26[1] + r0 * math.sin(a)),
          f(C26[0] + r1 * math.cos(a), C26[1] + r1 * math.sin(a))], THIN, CHAIN)

# plano de corte A-A (x = 30): extremos gruesos y flechas hacia -x (vista desde la derecha)
for z0, z1 in ((H + 2, H + 5), (-5, -2)):
    line([f(C26[0], z0), f(C26[0], z1)], THICK)
    zc = z1 if z0 > H else z0
    p = f(C26[0], zc)
    line([p, (p[0] - 7, p[1])], THICK)
    arrow((p[0] - 10, p[1]), (-1, 0), size=4)
    line([(p[0] - 7, p[1]), (p[0] - 7.5, p[1])], THICK)
    text(p[0] - 9.5, p[1] + (1.0 if z0 > H else -6.5), "A", 5)

# cotas de la frontal
hdim(f(0, 0)[0], c26[0], f(0, H)[1], f(0, H + 6)[1] - 1, FY + S * H + 12, "30")
hdim(f(0, 0)[0], f(L, 0)[0], f(0, H)[1], f(L, H)[1], FY + S * H + 21, "66")
vdim(f(0, 0)[1], c26[1], f(L, 0)[0], f(C26[0] + 25, 0)[0], FX + S * L + 9, "21")
vdim(f(0, 0)[1], f(0, H)[1], f(L, 0)[0], f(L, H)[0], FX + S * L + 18, "50")

# angulo de 45 grados
r_arc = S * 22.5
arc = [(c26[0] + r_arc * math.cos(math.radians(t)), c26[1] + r_arc * math.sin(math.radians(t)))
       for t in range(0, 46)]
line(arc, THIN)
arrow(arc[0], (0, -1), 2.5)
arrow(arc[-1], (-math.sin(math.radians(45)), math.cos(math.radians(45))), 2.5)
text(c26[0] + (r_arc + 1.5) * math.cos(math.radians(22)),
     c26[1] + (r_arc + 1.5) * math.sin(math.radians(22)), "45°", ha="left", va="center")

# Ø26 H7 con rugosidad, Ø35 y 4x Ø4,5
a = math.radians(95)
p = (c26[0] + S * D26 / 2 * math.cos(a), c26[1] + S * D26 / 2 * math.sin(a))
ky = FY + 96
leader(p, (142, ky), "Ø26 H7", ha="right", shelf=34)
text(108, ky - 0.8, "(+0,021 / 0)", 2.5, ha="left", va="top")
ra_symbol(130.5, ky, "Ra 3,2", h=2.5)
a = math.radians(160)
p = (c26[0] + S * PCD / 2 * math.cos(a), c26[1] + S * PCD / 2 * math.sin(a))
leader(p, (140, FY + 60), "Ø35", ha="right", shelf=30)
hx, hz = holes45[2]
a = math.radians(225)
p = (f(hx, hz)[0] + S * D45 / 2 * math.cos(a), f(hx, hz)[1] + S * D45 / 2 * math.sin(a))
leader(p, (142, FY + 12), "Ø4,5 (4×)", ha="right", shelf=34)

# ---------------------------------------------------------------- corte A-A
s_ = lambda y, z: (SX + S * y, FY + S * z)
fil = [(Y_ALA - R_INT + R_INT * math.cos(math.radians(t)),
        T + R_INT + R_INT * math.sin(math.radians(t))) for t in range(270, 361, 5)]
outline = [(0, 0), (B, 0), (B, H), (Y_ALA, H), (Y_ALA, T + R_INT)] + fil[::-1] + [(0, T)]
line([s_(*p) for p in outline + [outline[0]]])
y55a, y55b = Y55 - D55 / 2, Y55 + D55 / 2
z26a, z26b = C26[1] - D26 / 2, C26[1] + D26 / 2
line([s_(y55a, 0), s_(y55a, T)])
line([s_(y55b, 0), s_(y55b, T)])
line([s_(Y_ALA, z26a), s_(B, z26a)])
line([s_(Y_ALA, z26b), s_(B, z26b)])
reg1 = [(0, 0), (y55a, 0), (y55a, T), (0, T)]
reg2 = ([(y55b, 0), (B, 0), (B, z26a), (Y_ALA, z26a), (Y_ALA, T + R_INT)]
        + fil[::-1] + [(y55b, T)])
reg3 = [(Y_ALA, z26b), (B, z26b), (B, H), (Y_ALA, H)]
hatch([[s_(*p) for p in r] for r in (reg1, reg2, reg3)])
line([s_(Y55, -3), s_(Y55, T + 3)], THIN, CHAIN)
line([s_(Y_ALA - 3, C26[1]), s_(B + 3, C26[1])], THIN, CHAIN)
text(SX + 10, FY + S * H + 6, "A–A", 5)

hdim(SX, SX + S * B, FY, FY, FY - 9, "20")
vdim(FY, FY + S * T, SX, SX, SX - 9, "4", inside=False)
hdim(SX + S * Y_ALA, SX + S * B, FY + S * H, FY + S * H, FY + S * H + 7, "4", inside=False)
pf = s_(Y_ALA - R_INT + R_INT * math.cos(math.radians(315)),
        T + R_INT + R_INT * math.sin(math.radians(315)))
leader(pf, (SX + 12, FY + 30), "R1", shelf=8)

# ---------------------------------------------------------------- vista superior
t_ = lambda x, y: (FX + S * x, TY + S * y)
line([t_(0, 0), t_(L, 0), t_(L, B), t_(0, B), t_(0, 0)])
line([t_(0, Y_ALA), t_(L, Y_ALA)])
for x in X55:
    circle(t_(x, Y55), S * D55)
    line([t_(x - 5, Y55), t_(x + 5, Y55)], THIN, CHAIN)
    line([t_(x, Y55 - 5), t_(x, Y55 + 3.9)], THIN, CHAIN)
hdim(t_(0, 0)[0], t_(X55[0], 0)[0], TY, t_(0, Y55 - 5)[1], TY - 9, "10")
hdim(t_(X55[0], 0)[0], t_(X55[2], 0)[0], t_(0, Y55 - 5)[1], t_(0, Y55 - 5)[1], TY - 9,
     "2×20 (=40)")
vdim(TY, t_(0, Y55)[1], t_(L, 0)[0], t_(X55[2] + 5, 0)[0], FX + S * L + 9, "10")
a = math.radians(135)
p = (t_(X55[0], Y55)[0] + S * D55 / 2 * math.cos(a), t_(X55[0], Y55)[1] + S * D55 / 2 * math.sin(a))
leader(p, (142, TY + 45), "Ø5,5 (3×)", ha="right", shelf=34)

# ---------------------------------------------------------------- isometria (1:1)
IX, IY = 345.0, 160.0
r = (1 / math.sqrt(2), -1 / math.sqrt(2), 0)
u = (1 / math.sqrt(6), 1 / math.sqrt(6), 2 / math.sqrt(6))
iso = lambda x, y, z: (IX + x * r[0] + y * r[1] + z * r[2], IY + x * u[0] + y * u[1] + z * u[2])
edges = [
    [(0, 0, 0), (0, B, 0), (0, B, H), (0, Y_ALA, H), (0, Y_ALA, T), (0, 0, T), (0, 0, 0)],
    [(0, 0, 0), (L, 0, 0), (L, 0, T), (0, 0, T)],
    [(L, 0, T), (L, Y_ALA, T), (0, Y_ALA, T)],
    [(L, Y_ALA, T), (L, Y_ALA, H), (0, Y_ALA, H)],
    [(L, Y_ALA, H), (L, B, H), (0, B, H)],
]
for e in edges:
    line([iso(*p) for p in e])
n = 90
for (cx, cz), d in [(C26, D26)] + [(h, D45) for h in holes45]:
    line([iso(cx + d / 2 * math.cos(2 * math.pi * i / n), Y_ALA,
              cz + d / 2 * math.sin(2 * math.pi * i / n)) for i in range(n + 1)])
for x in X55:
    line([iso(x + D55 / 2 * math.cos(2 * math.pi * i / n), Y55 + D55 / 2 * math.sin(2 * math.pi * i / n),
              T) for i in range(n + 1)])
text(IX + 5, IY - 12, "ISOMETRÍA (1:1)", 3.5)

# ---------------------------------------------------------------- notas
notas = [
    "NOTAS:",
    "1. Pieza mecanizada (fresado CNC) en placa de Al 6061-T6 de 4 mm.",
    "2. Tolerancias generales ISO 2768-mK, salvo indicación.",
    "3. Aristas vivas sin cota: matar filo 0,3 × 45°.",
    "4. Ø4,5 (4×) pasantes: tornillos M4 de la brida del motorreductor.",
    "5. Ø5,5 (3×) pasantes: M5 ISO 4762 con tuerca en T al larguero.",
    "6. F1-D: pieza simétrica de F1-I respecto al plano YZ.",
]
for i, s in enumerate(notas):
    text(25, 70 - 6.2 * i, s, 2.5 if i else 3.5, ha="left", va="top")

# ---------------------------------------------------------------- bloque de titulo
X0, Y0, W = 180.0, 10.0, 230.0
g = lambda x, y: (X0 + x, Y0 + y)


def box(x0, y0, x1, y1):
    line([g(x0, y0), g(x1, y0), g(x1, y1), g(x0, y1), g(x0, y0)], 0.35 * MM2PT)


def cell_text(x0, y0, x1, y1, s, h=2.5, bold=False, color="k"):
    cx, cy = g((x0 + x1) / 2, (y0 + y1) / 2)
    ax.text(cx, cy, s, fontsize=fs(h), ha="center", va="center",
            fontweight="bold" if bold else "normal", color=color)


# columna izquierda: acabado superficial y tolerancia general
box(0, 0, 50, 9); cell_text(0, 0, 50, 9, "ISO 2768 mK", 3.5)
box(0, 9, 50, 18); cell_text(0, 9, 50, 18, "TOLERANCIA GENERAL")
box(0, 18, 50, 32)
ra_symbol(X0 + 9, Y0 + 19.5, "Ra 6,3", h=2.5, bar=13)
text(X0 + 33, Y0 + 22, "(", 3.5, ha="center", va="bottom")
ra_symbol(X0 + 37, Y0 + 22.5, "", h=1.8)
text(X0 + 42, Y0 + 22, ")", 3.5, ha="center", va="bottom")
box(0, 32, 50, 39); cell_text(0, 32, 50, 39, "ACABADO SUPERFICIAL")
# filas inferiores
rows = [(0, 9, ["REVISADO POR:", "", "FECHA:", "29-11-2026", "FORMATO:", "A3", "N° DE HOJA:", "1 DE 1"]),
        (9, 18, ["ELABORADO POR:", "", "CÓDIGO:", "", "ESCALA:", "2:1", "UNIDADES:", "MM"])]
cols = [50, 80, 118, 135, 160, 178, 190, 215, 230]
for y0, y1, vals in rows:
    for i, v in enumerate(vals):
        box(cols[i], y0, cols[i + 1], y1)
        cell_text(cols[i], y0, cols[i + 1], y1, v, 2.0 if i % 2 == 0 else 2.5)
# nombre, material, numero de parte
for x0, x1, head, val in [(50, 160, "NOMBRE DE PARTE", "SOPORTE DE MOTOR EN L (IZQ.)"),
                          (160, 195, "MATERIAL", "Al 6061-T6"),
                          (195, 230, "NÚMERO DE PARTE", "F1-I")]:
    box(x0, 18, x1, 32); cell_text(x0, 18, x1, 32, val, 3.5)
    box(x0, 32, x1, 38); cell_text(x0, 32, x1, 38, head, 2.5)
# encabezado institucional
box(50, 38, 80, 56)
cell_text(50, 51.5, 80, 56, "MÉTODO DE PROYECCIÓN", 1.4)
line([g(50, 51.5), g(80, 51.5)], 0.35 * MM2PT)
# simbolo del primer diedro (ISO 5456-2, lamina del curso): cono a la izquierda, circulos a la derecha
hs = 3.0
cxs, cys = X0 + 58, Y0 + 44.7
line([(cxs, cys - hs / 2), (cxs + 2 * hs, cys - hs), (cxs + 2 * hs, cys + hs), (cxs, cys + hs / 2),
      (cxs, cys - hs / 2)], THIN)
line([(cxs - 1, cys), (cxs + 2 * hs + 1, cys)], THIN, CHAIN)
cc = (X0 + 72.5, cys)
circle(cc, 2 * hs, THIN)
circle(cc, hs, THIN)
line([(cc[0] - hs - 1.5, cc[1]), (cc[0] + hs + 1.5, cc[1])], THIN)
line([(cc[0], cc[1] - hs - 1.5), (cc[0], cc[1] + hs + 1.5)], THIN)
box(80, 46, 205, 56); cell_text(80, 46, 205, 56, "PONTIFICIA UNIVERSIDAD CATÓLICA DEL PERÚ", 3.5)
box(80, 38, 165, 46); cell_text(80, 38, 165, 46, "FACULTAD DE CIENCIAS E INGENIERÍA", 2.5)
box(165, 38, 205, 46); cell_text(165, 38, 205, 46, "ING. MECATRÓNICA", 2.5)
box(205, 38, 230, 56); cell_text(205, 38, 230, 56, "PUCP", 5, bold=True, color="#c00000")

text(25, 78, "BORRADOR — no válido para fabricación", 3.5, ha="left", va="bottom", color="#c00000")

fig.savefig(OUT / "F1_soporte_motor_A3.pdf")
fig.savefig(OUT / "F1_soporte_motor_A3.png", dpi=200)
print("ok")
