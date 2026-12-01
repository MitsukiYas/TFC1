"""Plano normalizado (borrador) del eje conector L7 (salida del reductor -> brazo motor), segun 1MTR03.

STEP MECANISMO_ELEVACION (EJE CONECTOR): s desde el extremo del cubo con brida (0) al de la ranura (108).
- Ø14 (s 0..25), cubo con brida de 14 mm; chavetero 5 de ancho, s 2..22 (chaveta 5 x 5 x 20).
- Collar Ø22 (s 25..27), chaflan 0,5 hacia el lado del reductor.
- Ø18 (s 27..105), eje hueco del NMRVS40; chavetero 6 de ancho, s 46..86 (chaveta 6 x 6 x 40).
- Ranura DIN 471-18: Ø17 x 1,3 (s 105..106,3). Chaflanes 0,5 x 45 en los extremos.
Profundidad de los chaveteros segun DIN 6885-1 (t1 = 3,0 y 3,5); el CAD tiene 2,18 y 2,98 (ver nota 4).
Vista con los chaveteros de frente (sin corte longitudinal, clase 2), secciones B-B y C-C y detalle D.
"""
import math, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "SubsistemaEstructura" / "Planos" / "Normalizados"))
from plano_pucp import Sheet, THICK, THIN
from dibujo_avanzado import wavy_paper

S = 2.0
MX, MY = 60.0, 205.0
sh = Sheet()
m = lambda s, r: (MX + S * s, MY + S * r)
prof = [(0, 6.5), (0.5, 7), (25, 7), (25, 11), (26.5, 11), (27, 10.5), (27, 9), (105, 9), (105, 8.5), (106.3, 8.5),
        (106.3, 9), (107.5, 9), (108, 8.5)]
sh.line([m(*p) for p in prof]); sh.line([m(x, -r) for x, r in prof])
sh.line([m(0, -6.5), m(0, 6.5)]); sh.line([m(108, -8.5), m(108, 8.5)])
for x, r in ((0.5, 7), (25, 11), (26.5, 11), (27, 10.5), (105, 9), (106.3, 9), (107.5, 9)):
    sh.line([m(x, -r), m(x, r)], THICK if x in (25, 105, 106.3) else THIN)
sh.line([m(25, -7), m(25, 7)]); sh.line([m(27, -9), m(27, 9)])
# chaveteros vistos de frente
for (a, b, w) in ((2, 22, 5.0), (46, 86, 6.0)):
    sh.line([m(a, -w / 2), m(b, -w / 2), m(b, w / 2), m(a, w / 2), m(a, -w / 2)])
sh.centerline(m(-3, 0), m(111, 0))
# cotas de longitud
yb = MY - S * 11 - 20
for a, b, t in ((0, 25, "25"), (25, 27, "2"), (27, 105, "78"), (105, 106.3, "")):
    if t:
        sh.hdim(m(a, 0)[0], m(b, 0)[0], m(a, -7)[1], m(b, -9)[1], yb, t, inside=(b - a) > 5,
                tx=None if (b - a) > 5 else m(b, 0)[0] + 7)
sh.hdim(m(0, 0)[0], m(108, 0)[0], m(0, -6.5)[1], m(108, -8.5)[1], yb - 10, "108")
yt = MY + S * 11 + 22
sh.hdim(m(0, 0)[0], m(2, 0)[0], m(0, 6.5)[1], m(2, 2.5)[1], yt, "2", inside=False, tx=m(0, 0)[0] - 7)
sh.hdim(m(2, 0)[0], m(22, 0)[0], m(2, 2.5)[1], m(22, 2.5)[1], yt, r"$20^{+0{,}2}$")
sh.hdim(m(27, 0)[0], m(46, 0)[0], m(27, 9)[1], m(46, 3)[1], yt, "19")
sh.hdim(m(46, 0)[0], m(86, 0)[0], m(46, 3)[1], m(86, 3)[1], yt, r"$40^{+0{,}2}$")
# diametros
def dia(s, r, txt, dy=0):
    xd = m(s, 0)[0]
    sh.line([(xd, m(0, -r)[1]), (xd, m(0, r)[1])], THIN)
    sh.arrow((xd, m(0, -r)[1]), (0, -1)); sh.arrow((xd, m(0, r)[1]), (0, 1))
    sh.text(xd - 0.8, MY + dy, txt, 2.5 if len(txt) > 6 else 3.5, rot=90, ha="right", va="center")
dia(1.2, 7, "Ø14 h7", 0); dia(96, 9, "Ø18 h7", 0)
sh.leader(m(26, 11), (m(26, 0)[0] + 10, MY + S * 11 + 10), "Ø22", ha="left", shelf=12)
sh.ra(m(10, 7)[0], m(10, 7)[1], "Ra 1,6"); sh.ra(m(95, 9)[0] - 30, m(95, 9)[1], "Ra 1,6")
sh.leader(m(0.25, -6.75), (MX - 4, MY - 34), "0,5 × 45° (3×)", shelf=26)
# planos de corte
for s_, k in ((12, "B"), (66, "C")):
    xc = m(s_, 0)[0]
    sh.centerline((xc, MY - S * 9 - 3), (xc, MY + S * 9 + 3))
    sh.section_arrows((xc, MY + S * 9 + 3), (0, 1), (1, 0), k, gap=5)
    sh.section_arrows((xc, MY - S * 9 - 3), (0, -1), (1, 0), k, gap=5)
sh.circle(m(105.65, 9), 2 * 6, THIN); sh.text(m(105.65, 0)[0] + 7, m(0, 9)[1] + 6, "D", 5, ha="left")

# ---------------------------------------------------------------- secciones (4:1)
def seccion(cx, cy, R, b, t1, label, xlab):
    D4 = 4.0
    a0 = math.degrees(math.asin(b / 2 / R))
    pts = [(R * math.cos(math.radians(t)), R * math.sin(math.radians(t)))
           for t in [90 + a0 + (360 - 2 * a0) * i / 160 for i in range(161)]]
    pts += [(b / 2, R - t1), (-b / 2, R - t1)]
    P = [(cx + D4 * u, cy + D4 * v) for u, v in pts]
    sh.hatch([P]); sh.line(P + [P[0]])
    sh.centerline((cx - D4 * (R + 2), cy), (cx + D4 * (R + 2), cy)); sh.centerline((cx, cy - D4 * (R + 2)), (cx, cy + D4 * (R + 2)))
    sh.text(cx, cy + D4 * R + 14, label, 5)
    sh.hdim(cx - D4 * b / 2, cx + D4 * b / 2, cy + D4 * (R - t1 * 0.4), cy + D4 * (R - t1 * 0.4), cy + D4 * R + 6,
            f"{b:g} N9", inside=False, tx=cx - D4 * b / 2 - 14)
    hv = 2 * R - t1
    sh.vdim(cy - D4 * R, cy + D4 * (R - t1), cx, cx + D4 * b / 2, cx + D4 * R + 10,
            "$" + f"{hv:g}".replace(".", "{,}") + r"^{\,0}_{-0{,}1}$")
seccion(325.0, 225.0, 7.0, 5.0, 3.0, "B–B (4:1)", 0)
seccion(325.0, 132.0, 9.0, 6.0, 3.5, "C–C (4:1)", 0)

# ---------------------------------------------------------------- detalle D (10:1): ranura DIN 471-18
D10 = 10.0
DX, DY = 215.0, 112.0
d = lambda s, r: (DX + D10 * (s - 105.65), DY + D10 * (r - 8.0))
pts = [(102.5, 9), (105, 9), (105, 8.5), (106.3, 8.5), (106.3, 9), (107.5, 9), (108, 8.5), (108, 6.3)]
sh.line([d(*p) for p in pts])
sh.line(wavy_paper(d(102.5, 9.2), d(102.5, 6.1), amp=1.2, waves=1.0), THIN)
sh.text(DX, d(0, 9)[1] + 18, "D (10:1)", 5)
sh.hdim(d(105, 0)[0], d(106.3, 0)[0], d(105, 9)[1], d(106.3, 9)[1], d(0, 9)[1] + 7, r"$1{,}3^{+0{,}14}_{\,0}$")
sh.hdim(d(106.3, 0)[0], d(108, 0)[0], d(106.3, 9)[1], d(108, 8.5)[1], d(0, 9)[1] + 7, "1,7", inside=False, tx=d(108, 0)[0] + 9)
sh.leader(d(105.65, 8.5), (DX - 22, DY - 26), "Ø17 h11 (DIN 471-18)", shelf=40)

sh.text(25, 282, "BORRADOR — no válido para fabricación", 3.5, ha="left", va="top", color="#c00000")
sh.notes(["NOTAS:",
          "1. Acero AISI 1045, torneado y fresado. Cantidad: 1.",
          "2. ISO 2768-mK, salvo indicación. Ø14 h7 = 0 / −0,018; Ø18 h7 = 0 / −0,018.",
          "3. Chaveteros DIN 6885-1 (ancho N9, t1 +0,1, largo +0,2), chavetas 5 × 5 × 20 y 6 × 6 × 40.",
          "4. t1 = 3,0 y 3,5 según DIN 6885-1; el CAD tiene 2,18 y 2,98 (con el t2 del cubo",
          "   y del reductor, la chaveta no entraría). Extremos rectos según CAD.",
          "5. Ranura para anillo DIN 471-18 (d2 = 17, m = 1,3)."], y=72)
sh.title_block("EJE CONECTOR", "AISI 1045", "L7", "2:1", "Ra 3,2", fecha="01-12-2026")
sh.save(HERE / "L7_eje_conector_A3")
print("ok")
