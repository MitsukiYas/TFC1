"""Plano normalizado (borrador) de la espiga fija K5, segun el curso 1MTR03.

Geometria tomada de K5_espiga_fija.png y de draw_k5() en ../generar_k2_k7_detallados.py:
Ø10 j6 (x = 0..20, dentro de la mangueta K1) con chaflan 0,7 x 45 y rosca trasera M5 de
10 mm; resalte Ø14 (x = 20..29); Ø10 g6 (x = 29..55) para 2 x NTN 6800-2RS con R0,3 max.
en el escalon; rosca M10 x 1,5 (x = 55..67) con chaflan 1 x 45.

Representacion: los ejes no se cortan longitudinalmente (clase 2): una vista exterior con
seccion local en la rosca M5 y vista de detalle B del radio del asiento del rodamiento.
"""
import math
from pathlib import Path

from plano_pucp import Sheet, THICK, THIN

S = 5.0
MX, MY = 45.0, 215.0
sh = Sheet()
m = lambda x, r: (MX + S * x, MY + S * r)


def wavy(p0, p1, amp=0.18, n=60, waves=2.5):
    pts = []
    dx, dr = p1[0] - p0[0], p1[1] - p0[1]
    L = math.hypot(dx, dr)
    nx, nr = -dr / L, dx / L
    for i in range(n + 1):
        t = i / n
        w = amp * math.sin(2 * math.pi * waves * t)
        pts.append((p0[0] + dx * t + nx * w, p0[1] + dr * t + nr * w))
    return pts


fil = [(29.3 + 0.3 * math.cos(math.radians(t)), 5.3 + 0.3 * math.sin(math.radians(t)))
       for t in range(180, 271, 10)]
top = [(0, 4.3), (0.7, 5.0), (20, 5.0), (20, 7.0), (29, 7.0)] + fil + [(66, 5.0), (67, 4.0)]
bot = [(x, -r) for x, r in top]
sh.line([m(*p) for p in top] + [m(*p) for p in bot[::-1]] + [m(*top[0])])
for x, r0, r1 in ((0.7, 2.9, 5.0), (20, -7, 7), (29, -7, 7), (55, -5, 5), (66, -5, 5)):
    sh.line([m(x, r0), m(x, r1)])
for r in (4.08, -4.08):                                            # fondo de la rosca M10 (fino)
    sh.line([m(55, r), m(66, r)], THIN)
sh.centerline(m(-2, 0), m(69, 0))

# seccion local: rosca M5 x 0,8 (rosca 10, taladro Ø4,2 x 14,2 segun DIN 76-1)
TIP = 14.2 + 2.1 / math.tan(math.radians(59))
w_r = wavy((16.5, -5.0), (16.5, 2.9))
w_t = wavy((16.5, 2.9), (0.0, 2.9), waves=4)
reg = [(0, 2.9), (0, -4.3), (0.7, -5.0)] + w_r + w_t[1:]
hole = [(0, -2.1), (14.2, -2.1), (TIP, 0), (14.2, 2.1), (0, 2.1)][::-1]
sh.hatch([[m(*p) for p in reg], [m(*p) for p in hole]])
sh.line([m(*p) for p in w_r + w_t[1:]], THIN)
sh.line([m(0, 2.1), m(14.2, 2.1), m(TIP, 0), m(14.2, -2.1), m(0, -2.1)])
for r in (2.5, -2.5):
    sh.line([m(0, r), m(10, r)], THIN)
sh.line([m(10, -2.5), m(10, 2.5)])

# cotas de longitud
yr = MY + S * 7
sh.hdim(m(0, 0)[0], m(20, 0)[0], m(0, 4.3)[1], m(20, 7)[1], yr + 9, "20")
sh.hdim(m(20, 0)[0], m(29, 0)[0], m(20, 7)[1], m(29, 7)[1], yr + 9, "9")
sh.hdim(m(29, 0)[0], m(55, 0)[0], m(29, 7)[1], m(55, 5)[1], yr + 9, "26")
sh.hdim(m(55, 0)[0], m(67, 0)[0], m(55, 5)[1], m(67, 4)[1], yr + 9, "12")
sh.hdim(m(0, 0)[0], m(67, 0)[0], m(0, 4.3)[1], m(67, 4)[1], yr + 19, "(67)")

# cotas de diametro dentro de la vista
for x, R, s in ((18, 5, "Ø10 j6"), (24.5, 7, "Ø14"), (42, 5, "Ø10 g6")):
    xd = m(x, 0)[0]
    sh.line([(xd, m(0, -R)[1]), (xd, m(0, R)[1])], THIN)
    sh.arrow((xd, m(0, -R)[1]), (0, -1))
    sh.arrow((xd, m(0, R)[1]), (0, 1))
    sh.text(xd - 0.8, MY, s, rot=90, ha="right", va="center")

# chaflanes, roscas y rugosidad
sh.leader(m(0.35, -4.65), (40, 165), "0,7 × 45°", ha="left", shelf=22)
sh.leader(m(66.5, 4.5), (386, 262), "1 × 45°", ha="left", shelf=17)
sh.leader(m(6, -2.1), (100, 165), "M5 × 10 / Ø4,2 × 14,2", ha="left", shelf=50)
sh.leader(m(61, -5), (352, 165), "M10", ha="left", shelf=12)
sh.ra(m(8, 5)[0], m(8, 5)[1], "Ra 1,6")
sh.ra(m(36, 5)[0], m(36, 5)[1], "Ra 1,6")

# vista de detalle B (10:1) del radio del asiento del rodamiento
cB = m(29, 5)
sh.circle(cB, 2 * S * 2.2, THIN)
sh.text(cB[0] + 9, cB[1] + 9, "B", 5, ha="left", va="bottom")
DS = 10.0
d = lambda x, r: (300 + DS * (x - 29), 105 + DS * (r - 5))
det = [(26, 7.0), (29, 7.0)] + fil + [(32.5, 5.0)]
sh.line([d(*p) for p in det])
sh.line([d(*p) for p in wavy((32.5, 5.0), (32.5, 3.6), amp=0.08, waves=1.5)
         + wavy((32.5, 3.6), (26, 3.6), amp=0.08, waves=3)[1:] + wavy((26, 3.6), (26, 7.0), amp=0.08, waves=1.5)[1:]],
        THIN)
pf = (29.3 + 0.3 * math.cos(math.radians(225)), 5.3 + 0.3 * math.sin(math.radians(225)))
sh.leader(d(*pf), (330, 132), "R0,3 máx.", ha="left", shelf=22)
sh.text(285, 142, "B (10:1)", 5)

# ---------------------------------------------------------------- notas y cajetin
sh.draft_mark()
sh.notes([
    "NOTAS:",
    "1. Pieza torneada en barra de acero AISI 1045. Cantidad: 2.",
    "2. Tolerancias generales ISO 2768-mK, salvo indicación.",
    "3. Ajustes ISO 286: Ø10 j6 = +0,007 / −0,002; Ø10 g6 = −0,005 / −0,014.",
    "4. Taladro M5 según DIN 76-1 (e1 = 4,2): Ø4,2 × 14,2.",
    "5. R0,3 máx.: radio admisible del aro interior del NTN 6800-2RS.",
    "6. Aristas sin cota: matar filo 0,3 × 45°.",
], y=72)
sh.title_block("ESPIGA FIJA DE RUEDA DELANTERA", "AISI 1045", "K5", "5:1", "Ra 3,2")
sh.save(Path(__file__).resolve().parent / "K5_espiga_fija_A3")
print("ok")
