"""Plano normalizado (borrador) de la brida de arrastre trasera, segun el curso 1MTR03.

Geometria tomada de BRIDAS_rueda.png y de generar_traccion.py (seccion BRIDA TRASERA):
disco Ø56 x 6 con 4 x Ø4,5 pasantes en PCD Ø40 a 90 grados; centrador Ø25 g6 x 10;
agujero Ø12 H7 pasante con chavetero de cubo 4 x 1,8 para chaveta DIN 6885 A 4 x 4 x 16.

El plano original no tiene numero de pieza; se usa T3 (T1 y T2 son el soporte y el semieje).
Representacion: corte A-A por el eje (vista principal) y vista desde la izquierda (primer
diedro: a la derecha). Chavetero de cubo acotado con b (4 JS9) y d + t2 (13,8), clase 10.
"""
import math
from pathlib import Path

from plano_pucp import Sheet, THICK, THIN

S = 2.0
MX, MY = 150.0, 180.0
EX, EY = 300.0, 180.0
sh = Sheet()
m = lambda x, r: (MX + S * x, MY + S * r)

RK = 6 + 1.8                                                       # fondo del chavetero (d + t2 - d/2)
up1 = [(0, RK), (16, RK), (16, 12.5), (6, 12.5), (6, 17.75), (0, 17.75)]
up2 = [(0, 22.25), (6, 22.25), (6, 28.0), (0, 28.0)]
lo1 = [(0, -6), (16, -6), (16, -12.5), (6, -12.5), (6, -17.75), (0, -17.75)]
lo2 = [(x, -r) for x, r in up2]
regs = [up1, up2, lo1, lo2]
sh.hatch([[m(*p) for p in r] for r in regs])
for r in regs:
    sh.line([m(*p) for p in r + [r[0]]])
sh.line([m(0, math.sqrt(32)), m(16, math.sqrt(32))])                # arista chavetero-agujero tras el plano
sh.centerline(m(-3, 0), m(19, 0))
for sg in (1, -1):
    sh.centerline(m(-2, sg * 20), m(8, sg * 20))
sh.text(m(8, 0)[0], MY + S * 28 + 30, "A–A", 5)

# longitudes
sh.hdim(m(0, 0)[0], m(6, 0)[0], m(0, 28)[1], m(6, 28)[1], MY + S * 28 + 8, "6", inside=False,
        tx=m(0, 0)[0] - 6)
sh.hdim(m(6, 0)[0], m(16, 0)[0], m(6, 28)[1], m(16, 12.5)[1], MY + S * 28 + 8, "10")
sh.hdim(m(0, 0)[0], m(16, 0)[0], m(0, 28)[1], m(16, 12.5)[1], MY + S * 28 + 18, "(16)")
# diametros
sh.vdim(m(0, -28)[1], m(0, 28)[1], m(0, 0)[0], m(0, 0)[0], MX - 12, "Ø56")
sh.vdim(m(16, -12.5)[1], m(16, 12.5)[1], m(16, 0)[0], m(16, 0)[0], m(16, 0)[0] + 12, "Ø25 g6")
# coaxialidad del centrador respecto del agujero (referencia A): marco alineado con la linea de cota (clase 5)
xg = m(16, 0)[0] + 12
yf = m(0, -12.5)[1] - 12
sh.line([(xg, m(0, -12.5)[1]), (xg, yf)], THIN)
sh.frame_gdt(xg - 14, yf - 7, ["◎", "Ø0,02", "A"])
sh.ra(m(7.2, 12.5)[0], m(7.2, 12.5)[1], "Ra 3,2", bar=9)

# ---------------------------------------------------------------- vista desde la izquierda
e = lambda u, v: (EX + S * u, EY + S * v)
sh.circle(e(0, 0), S * 56)
sh.circle(e(0, 0), S * 40, THIN)
sh.ax.lines[-1].set_linestyle((0, (8 * 72 / 25.4, 1 * 72 / 25.4, 0.5 * 72 / 25.4, 1 * 72 / 25.4)))
a0 = 90 + math.degrees(math.asin(2 / 6))
bore = [(6 * math.cos(math.radians(t)), 6 * math.sin(math.radians(t)))
        for t in [a0 + (360 - 2 * (a0 - 90)) * i / 120 for i in range(121)]]
bore += [(2, RK), (-2, RK)]
sh.line([e(*p) for p in bore + [bore[0]]])
for k in range(4):
    a = math.radians(90 * k)
    c = (20 * math.cos(a), 20 * math.sin(a))
    sh.circle(e(*c), S * 4.5)
    t = (-math.sin(a), math.cos(a))
    sh.centerline(e(c[0] - 4.5 * t[0], c[1] - 4.5 * t[1]), e(c[0] + 4.5 * t[0], c[1] + 4.5 * t[1]))
sh.centerline(e(-31, 0), e(31, 0))
sh.centerline(e(0, -29), e(0, 29))
sh.section_arrows(e(0, 29), (0, 1), (-1, 0), "A")
sh.section_arrows(e(0, -29), (0, -1), (-1, 0), "A")
# chavetero de cubo: b = 4 JS9 y d + t2 = 13,8 (+0,1 / 0)
sh.hdim(e(-2, 0)[0], e(2, 0)[0], e(-2, RK)[1], e(2, RK)[1], e(0, RK)[1] + 10, "4 JS9", inside=False,
        tx=e(0, 0)[0] - 13)
sh.vdim(e(0, -6)[1], e(0, RK)[1], e(0, -6)[0], e(2, RK)[0], EX + 32,
        r"$13{,}8^{+0{,}1}_{\,0}$", ty=EY + 10)
# Ø12 H7 con linea de cota diametral; la referencia A reemplaza una flecha, alineada con la cota (clase 5)
ga = math.radians(-20)                                             # direccion libre de otras cotas
p225 = e(-6 * math.cos(ga), -6 * math.sin(ga))
p45 = e(6 * math.cos(ga), 6 * math.sin(ga))
knee = (EX - 40 * math.cos(ga), EY - 40 * math.sin(ga))
sh.line([p45, knee], THIN)
sh.arrow(p225, (-math.cos(ga), -math.sin(ga)))
sh.line([knee, (knee[0] - 42, knee[1])], THIN)
sh.text(knee[0] - 41.5, knee[1] + 0.8, "Ø12 H7", 3.5, ha="left")
sh.ra(knee[0] - 18.5, knee[1], "Ra 1,6", h=2.5)
sh.datum(p45, (math.cos(ga), math.sin(ga)), "A")
a = math.radians(35)
sh.leader(e(20 * math.cos(a), 20 * math.sin(a)), (372, 250), "Ø40", ha="left", shelf=14)
c = e(0, -20)
p = (c[0] + S * 2.25 * math.cos(math.radians(-45)), c[1] + S * 2.25 * math.sin(math.radians(-45)))
sh.leader(p, (345, 102), "Ø4,5 (4×)", ha="left", shelf=22)

# ---------------------------------------------------------------- notas y cajetin
sh.draft_mark()
sh.notes([
    "NOTAS:",
    "1. Pieza torneada en barra de Al 6061-T6. Cantidad: 2.",
    "2. Tolerancias generales ISO 2768-mK, salvo indicación.",
    "3. Ajustes ISO 286: Ø12 H7 = +0,018 / 0; Ø25 g6 = −0,007 / −0,020.",
    "4. Chavetero de cubo DIN 6885-1, chaveta A 4 × 4 × 16: t2 = 1,8 (+0,1);",
    "    4 JS9 = ±0,015; radio de fondo r2 = 0,08–0,16; pasante.",
    "5. Ø4,5 (4×) pasantes a 90°: tornillos M4 al núcleo de la rueda.",
    "6. Chaflanes no indicados: 0,3 × 45°.",
], y=72)
sh.title_block("BRIDA DE ARRASTRE TRASERA", "Al 6061-T6", "T3", "2:1", "Ra 6,3")
sh.save(Path(__file__).resolve().parent / "T3_brida_arrastre_A3")
print("ok")
