"""Plano normalizado (borrador) del semieje trasero T2, segun el curso 1MTR03.

Medidas del plano original T2_semieje.png y de BOM_traccion_trasera.md: barra Ø12 de AISI 1045,
113 de largo, con tramos 13 (acople), 8 (6001 libre), 26 (casquillo interior), 8 (6001 fijo),
23 (casquillo exterior), 16 (brida, chavetero 4 x 4 x 16 con t1 = 2,5) y 14 (rosca M12 x 1,75);
ranura DIN 471-12 junto al rodamiento libre (y = -24 en el conjunto, a 18 del extremo interior).

Medidas de referencia (*), que no figuran en el plano original:
- ranura DIN 471-12: diametro 11,5 y ancho 1,1 (valores usuales de DIN 471 para eje de 12;
  verificar con la tabla de la norma o del fabricante del anillo);
- tramo de 5 entre el acople y la ranura (resulta de 18 - 13);
- chaflanes 0,5 x 45 en el extremo interior y 1 x 45 al inicio de la rosca;
- ajuste k5 en los asientos de rodamiento y h6 en el resto (el plano dice "Ø12 k5/h6").

Representacion: eje sin corte longitudinal (clase 2), seccion B-B por el chavetero y detalle C
de la ranura. Escala 2:1.
"""
import math
from pathlib import Path

from plano_pucp import Sheet, THICK, THIN
from dibujo_avanzado import wavy_paper

S = 2.0
MX, MY = 85.0, 200.0
sh = Sheet()
m = lambda x, r: (MX + S * x, MY + S * r)
KW = math.sqrt(36 - 4)                     # arista del chavetero (b = 4) sobre Ø12

top = [(0, 5.5), (0.5, 6), (16.9, 6), (16.9, 5.75), (18, 5.75), (18, 6), (83, 6), (83, KW), (99, KW), (99, 6),
       (112, 6), (113, 5)]
bot = [(0, -5.5), (0.5, -6), (16.9, -6), (16.9, -5.75), (18, -5.75), (18, -6), (112, -6), (113, -5)]
sh.line([m(*p) for p in top] + [m(113, 0)])
sh.line([m(*p) for p in bot] + [m(113, 0)])
sh.line([m(0, -5.5), m(0, 5.5)])
for x, r in ((0.5, 6), (16.9, 6), (18, 6), (112, 6)):
    sh.line([m(x, -r), m(x, r if x != 112 else 6)])
sh.line([m(99, -6), m(99, 6)])                                     # limite de rosca (01.2)
for r in (4.93, -4.93):                                            # fondo de rosca M12 (01.1)
    sh.line([m(99, r), m(112, r)], THIN)
for x in (26, 52, 60):                                             # limites de zonas de tolerancia (01.1)
    sh.line([m(x, -6), m(x, 6)], THIN)
sh.centerline(m(-3, 0), m(116, 0))

# cotas de longitud
yr = MY + S * 6 + 18
chain = [(0, 13, "13"), (13, 18, "5*"), (18, 26, "8"), (26, 52, "26"), (52, 60, "8"), (60, 83, "23"),
         (83, 99, "16"), (99, 113, "14")]
for a, b, s in chain:
    sh.hdim(m(a, 0)[0], m(b, 0)[0], m(a, 6)[1], m(b, 6)[1], yr, s, inside=(b - a) >= 7,
            tx=None if (b - a) >= 7 else (m(a, 0)[0] + m(b, 0)[0]) / 2)
sh.hdim(m(0, 0)[0], m(113, 0)[0], m(0, 6)[1], m(113, 5)[1], yr + 10, "(113)")
# diametros
for x, s in ((7, "Ø12 h6"), (22, "Ø12 k5"), (39, "Ø12 h6"), (56, "Ø12 k5"), (71.5, "Ø12 h6")):
    xd = m(x, 0)[0]
    sh.line([(xd, m(0, -6)[1]), (xd, m(0, 6)[1])], THIN)
    sh.arrow((xd, m(0, -6)[1]), (0, -1))
    sh.arrow((xd, m(0, 6)[1]), (0, 1))
    sh.text(xd - 0.8, MY, s, rot=90, ha="right", va="center")
for x in (22.0, 56.0):                                             # rugosidad de los asientos (Ra 1,6)
    pq = m(x + 2, -6)
    knee = (pq[0] - 5, pq[1] - 14)
    sh.line([pq, knee], THIN)
    sh.arrow(pq, (pq[0] - knee[0], pq[1] - knee[1]))
    sh.line([knee, (knee[0] - 20, knee[1])], THIN)
    sh.ra(knee[0] - 14, knee[1], "Ra 1,6", h=2.5)
pq = m(105, -6)
sh.leader(pq, (m(113, 0)[0] + 4, MY - 24), "M12 × 1,75", ha="left", shelf=24)
sh.leader(m(0.25, -5.75), (MX - 6, MY - 24), "0,5 × 45°*", shelf=22)
sh.leader(m(112.5, 5.5), (m(113, 0)[0] + 6, MY + 20), "1 × 45°*", ha="left", shelf=18)
# detalle C y plano de corte B-B
sh.circle(m(17.5, 6), 2 * 7, THIN)
sh.text(m(17.5, 0)[0] - 8, m(0, 6)[1] - 12, "C", 5, ha="right")
xb = m(91, 0)[0]
sh.centerline((xb, MY - 17), (xb, MY + 17))
for yb, sg in ((MY + 17, 1), (MY - 17, -1)):
    sh.line([(xb, yb), (xb, yb + sg * 4)], THICK)
    sh.line([(xb, yb + sg * 4), (xb - 4, yb + sg * 4)], THICK)
    sh.arrow((xb - 7, yb + sg * 4), (-1, 0), size=4)
    sh.text(xb - 11, yb + sg * 4, "B", 5, ha="right", va="center")

# ---------------------------------------------------------------- seccion B-B (5:1)
BX, BY, D = 330.0, 104.0, 5.0
b = lambda u, v: (BX + D * u, BY + D * v)
a0 = 90 + math.degrees(math.asin(2 / 6))
outer = [(6 * math.cos(math.radians(t)), 6 * math.sin(math.radians(t)))
         for t in [a0 + (360 - 2 * (a0 - 90)) * i / 120 for i in range(121)]] + [(2, 3.5), (-2, 3.5)]
sh.hatch([[b(*q) for q in outer]])
sh.line([b(*q) for q in outer + [outer[0]]])
sh.centerline(b(-8, 0), b(8, 0))
sh.centerline(b(0, -8), b(0, 8))
sh.text(BX, BY + D * 6 + 22, "B–B", 5)
sh.hdim(b(-2, 0)[0], b(2, 0)[0], b(-2, KW)[1], b(2, KW)[1], b(0, 6)[1] + 8, "4 N9", inside=False, tx=BX - 20)
sh.vdim(b(0, -6)[1], b(0, 3.5)[1], b(0, -6)[0], b(2, 3.5)[0], BX + D * 6 + 10, r"$9{,}5^{\,0}_{-0{,}1}$")

# ---------------------------------------------------------------- detalle C (10:1)
CX, CY, C10 = 185.0, 112.0, 10.0
c = lambda x, r: (CX + C10 * (x - 17.45), CY + C10 * (r - 5.0))
gro = [(14.5, 6), (16.9, 6), (16.9, 5.75), (18, 5.75), (18, 6), (20.5, 6)]
sh.line([c(*q) for q in gro])
sh.line(wavy_paper(c(14.5, 6.2), c(14.5, 1.8), amp=1.2, waves=1.5), THIN)
sh.line(wavy_paper(c(20.5, 6.2), c(20.5, 1.8), amp=1.2, waves=1.5), THIN)
sh.line([c(16.9, 5.75), c(16.9, 1.8)])
sh.line([c(18, 5.75), c(18, 1.8)])
sh.text(c(17.45, 0)[0], c(0, 6)[1] + 26, "C (10:1)", 5)
sh.hdim(c(16.9, 0)[0], c(18, 0)[0], c(16.9, 6)[1], c(18, 6)[1], c(0, 6)[1] + 10, "1,1*", inside=False,
        tx=c(16.9, 0)[0] - 14)
sh.vdim(c(0, 5.75)[1], c(0, 6)[1], c(18, 5.75)[0], c(20.5, 6)[0], c(20.5, 0)[0] + 10, "0,25*", inside=False)
sh.leader(c(17.45, 5.75), (c(21.5, 0)[0], c(0, 3.2)[1]), "Ø11,5* (fondo)", ha="left")

sh.draft_mark()
sh.notes([
    "NOTAS:",
    "1. Semieje de acero AISI 1045 (barra Ø12 rectificada). Cantidad: 2.",
    "2. ISO 2768-mK; Ø12 k5 = +0,009 / +0,001; Ø12 h6 = 0 / −0,011.",
    "3. Chavetero DIN 6885-1 para chaveta A 4 × 4 × 16: t1 = 2,5 (+0,1), long. 16 (+0,2).",
    "4. Ranura para anillo DIN 471-12 (valores * de la norma: verificar).",
    "5. * Medida de referencia, no figura en el plano original; confirmar.",
    "6. Chaflanes no indicados: 0,3 × 45°.",
], y=72)
sh.title_block("SEMIEJE TRASERO", "AISI 1045", "T2", "2:1", "Ra 3,2")
sh.save(Path(__file__).resolve().parent / "T2_semieje_A3")
print("ok")
