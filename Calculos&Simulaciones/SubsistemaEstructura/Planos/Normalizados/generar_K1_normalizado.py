"""Plano normalizado (borrador) de la mangueta soldada K1, segun el curso 1MTR03.

Geometria: geom_pivote.k1_parts(), que reproduce exactamente ../generar_step_pivote_mangueta.py
(volumen identico al de K1_mangueta_soldada.step; masa 209 g). Las vistas se obtienen por
proyeccion con eliminacion de lineas ocultas (proyeccion.py).

Representacion (clases 1, 2, 3, 5 y 6):
- Corte A-A por el plano medio, interrumpido en la barra (vista interrumpida), escala 2:1.
- Vista desde la rueda (primer diedro: a la derecha del corte), interrumpida igual.
- Detalle Y del pivote, girado 15,1 grados para que el eje quede vertical (vista girada).
- Vista parcial X segun el eje del pivote: alojamiento Ø8 H7 y chavetero de cubo.
- Achurado distinto en subpiezas contiguas; simbolos de soldadura ISO 2553 sistema B.
"""
import math
from pathlib import Path

import geom_pivote as g
import proyeccion as pr
from dibujo_avanzado import (View, adim, balloon, draw_lines, hatch_regions, table, wavy_paper,
                             weld_symbol)
from plano_pucp import Sheet, THICK, THIN, CHAIN

parts = g.k1_parts()
U = g.union_all(parts)
ANG = {"1": 45, "2": 135, "3": 45, "4": 45, "5": 135, "6": 135}
TH = math.radians(g.KPI)
Pc = g.L2G(0, 12.0)                          # centro del cilindro inferior (sobre el eje del pivote)

sh = Sheet()

# ---------------------------------------------------------------- corte A-A (x = 0, visto desde +x)
VA, XA = (1, 0, 0), (0, 1, 0)
half = pr.half(U, (0, 0, 0), (1, 0, 0))
edgesA = pr.project(half, VA, XA)["vis"]
secA = {k: pr.section(p, (0, 0, 0), (1, 0, 0), VA, XA) for k, p in parts.items()}
BRK = (58.0, 148.0)
mv = View(200, 90, 2.0, u0=-73.0, v0=32.0, brk=BRK)
for k, regs in secA.items():
    hatch_regions(sh, regs, mv, angle=ANG[k.split()[0]])
draw_lines(sh, edgesA, mv)
for zb in BRK:                                                   # lineas de interrupcion (01.1)
    y0 = mv(-72.5, zb if zb == BRK[0] else BRK[1])
    y1 = mv(-61.5, zb if zb == BRK[0] else BRK[1])
    sh.line(wavy_paper((y0[0], y0[1]), (y1[0], y1[1]), amp=0.7), THIN)
sh.centerline(mv(-76, 41), mv(-49, 41))
sh.centerline(mv(-58, 36), mv(-58, 46))
ax_lo, ax_hi = g.L2G(0, -0.5), g.L2G(0, 50.0)                  # eje del pivote
sh.centerline(mv(*ax_lo), mv(*ax_hi))
sh.text(mv(-48, 0)[0], 272, "A–A", 5)

# cotas del corte
sh.vdim(mv(0, 32)[1], mv(0, 201)[1], mv(-73, 32)[0], mv(-71, 201)[0], mv(-73, 0)[0] - 12, "169")
sh.hdim(mv(-71, 0)[0], mv(-63, 0)[0], mv(0, 201)[1], mv(0, 201)[1], mv(0, 201)[1] + 8, "8", inside=False,
        tx=mv(-71, 0)[0] - 6)
sh.hdim(mv(-73, 0)[0], mv(-71, 0)[0], mv(0, 50)[1], mv(0, 52)[1], mv(0, 56)[1], "2", inside=False,
        tx=mv(-73, 0)[0] - 6)
sh.hdim(mv(-73, 0)[0], mv(-53, 0)[0], mv(0, 32)[1], mv(0, 32)[1], mv(0, 32)[1] - 9, "20")
pc = mv(*Pc)
# ubicacion del eje del pivote: centro del cilindro inferior respecto al eje de la espiga y a la barra
sh.vdim(mv(0, 41)[1], pc[1], mv(-49, 41)[0], pc[0] + 16, mv(-14, 0)[0], "120,59")
sh.line([(pc[0] + 3, pc[1]), (mv(-14, 0)[0] + 2, pc[1])], THIN)
sh.line([(pc[0], pc[1] - 3), (pc[0], mv(0, 150)[1] - 2)], THIN)
sh.hdim(mv(-71, 0)[0], pc[0], mv(0, 150)[1] + 3, mv(0, 150)[1] + 3, mv(0, 150)[1], "30,52")
r_ang = 18.0                                                    # angulo del eje con la vertical
d_ax = (-math.sin(TH), -math.cos(TH))
sh.arc(pc, r_ang, 270 - g.KPI, 270, THIN)
sh.arrow((pc[0], pc[1] - r_ang), (1, 0), 2.5)
sh.arrow((pc[0] + d_ax[0] * r_ang, pc[1] + d_ax[1] * r_ang), (-math.cos(TH), math.sin(TH)), 2.5)
sh.text(pc[0] - 3, pc[1] - r_ang - 2.5, "15,1°", 3.5, ha="right", va="top")
sh.circle(mv(*g.L2G(-1, 26.0)), 2 * 27, THIN)                   # zona del detalle Y
sh.text(mv(*g.L2G(-1, 26.0))[0] + 22, mv(*g.L2G(-1, 26.0))[1] + 24, "Y", 5)

# globos de subpieza
for n, pobj, cen in ((1, mv(-56, 35), (mv(-53, 0)[0] + 16, mv(0, 33)[1] - 4)),
                     (2, mv(-67, 152), (mv(-63, 0)[0] + 14, mv(0, 152)[1] + 14)),
                     (3, mv(*g.L2G(-16, 12)), (pc[0] + 14, mv(0, 150)[1] - 10)),
                     (4, mv(*g.L2G(-22, 40)), (mv(-60, 0)[0], 270)),
                     (5, mv(*g.L2G(4, 8)), (mv(-26, 0)[0], mv(0, 150)[1] + 2)),
                     (6, mv(*g.L2G(4, 44)), (mv(-24, 0)[0], 262))):
    balloon(sh, pobj, cen, n)

# simbolos de soldadura (lado z3 = 3 mm, todo alrededor, procedimiento A)
weld_symbol(sh, [mv(-63, 50)], (mv(-53, 0)[0] + 12, mv(0, 46)[1]))
weld_symbol(sh, [mv(*g.L2G(g.v_at_y(-63, 12), 12)), mv(*g.L2G(g.v_at_y(-63, 40), 40))],
            (mv(-60, 0)[0], (mv(*g.L2G(g.v_at_y(-63, 15), 15))[1] + mv(*g.L2G(g.v_at_y(-63, 37), 37))[1]) / 2), length=20)

# ---------------------------------------------------------------- vista desde la rueda (-y)
VB, XB = (0, -1, 0), (1, 0, 0)
edgesB = pr.project(U, VB, XB)["vis"]
sv = View(345, 90, 2.0, u0=0.0, v0=32.0, brk=BRK)
draw_lines(sh, edgesB, sv)
for zb in BRK:
    a, b = sv(-8.5, zb), sv(8.5, zb)
    sh.line(wavy_paper(a, b, amp=0.7), THIN)
sh.centerline(sv(-11, 41), sv(11, 41))
sh.centerline(sv(0, 28), sv(0, 205))
sh.section_arrows(sv(0, 205), (0, 1), (-1, 0), "A")
sh.section_arrows(sv(0, 28), (0, -1), (-1, 0), "A")
sh.line([sv(-7, 152), sv(7, 152)], THIN)
sh.arrow(sv(-7, 152), (-1, 0))
sh.arrow(sv(7, 152), (1, 0))
sh.text(sv(0, 152)[0] - 4, sv(0, 152)[1] + 0.8, "14", 3.5)
p18 = sv(9 * math.cos(math.radians(-30)), 41 + 9 * math.sin(math.radians(-30)))
sh.leader(p18, (sv(0, 0)[0] + 24, sv(0, 41)[1] - 16), "Ø18", ha="left", shelf=12)
p10 = sv(5 * math.cos(math.radians(45)), 41 + 5 * math.sin(math.radians(45)))
sh.leader(p10, (sv(0, 0)[0] + 22, sv(0, 41)[1] + 24), "Ø10 H7", ha="left", shelf=34)
sh.ra(sv(0, 0)[0] + 41, sv(0, 41)[1] + 24, "Ra 1,6", h=2.0)

# ---------------------------------------------------------------- detalle Y (girado 15,1 grados)
def rot(p):
    y, z = p[0] - Pc[0], p[1] - Pc[1]
    return (y * math.cos(TH) - z * math.sin(TH), y * math.sin(TH) + z * math.cos(TH))


BOX = (-15.0, -7.5, 10.5, 35.5)
dv = View(95, 165, 2.0)
pk = {k: p for k, p in parts.items() if k.split()[0] in "3456"}
for k, regs in secA.items():
    if k.split()[0] not in "3456":
        continue
    hatch_regions(sh, [[[rot(q) for q in poly] for poly in reg] for reg in regs], dv,
                  angle=ANG[k.split()[0]], box=BOX)
draw_lines(sh, [[rot(q) for q in l] for l in edgesA], dv, box=BOX)
for w0, w1 in ((-3.0, 3.0), (25.0, 31.0)):                       # roturas de los brazos
    sh.line(wavy_paper(dv(-15, w0 - 0.6), dv(-15, w1 + 0.6), amp=0.6), THIN)
sh.centerline(dv(0, -10), dv(0, 38))
sh.text(25, 274, "Y (girado 15,1°)", 5, ha="left")
# cotas a lo largo del eje (verticales en el detalle)
xr = dv(8, 0)[0]
sh.vdim(dv(0, -5)[1], dv(0, 5)[1], xr, xr, dv(8, 0)[0] + 9, "10")
sh.vdim(dv(0, 23)[1], dv(0, 33)[1], xr, xr, dv(8, 0)[0] + 9, "10")
sh.vdim(dv(0, -5)[1], dv(0, 33)[1], xr, xr, dv(8, 0)[0] + 19, r"$38{,}00\pm0{,}05$")
sh.vdim(dv(0, -3)[1], dv(0, 3)[1], dv(-15, 0)[0], dv(-15, 0)[0], dv(-15, 0)[0] - 8, "6", inside=False)
sh.vdim(dv(0, 25)[1], dv(0, 31)[1], dv(-15, 0)[0], dv(-15, 0)[0], dv(-15, 0)[0] - 8, "6", inside=False)
# diametros (horizontales en el detalle)
sh.hdim(dv(-8, 0)[0], dv(8, 0)[0], dv(0, -5)[1], dv(0, -5)[1], dv(0, -5)[1] - 9, "Ø16 (2×)")
xb = dv(0, 0)[1]
sh.line([dv(-5, 0), dv(5, 0)], THIN)
sh.arrow(dv(-5, 0), (-1, 0))
sh.arrow(dv(5, 0), (1, 0))
sh.text(dv(0, 0)[0], dv(0, 0)[1] + 0.8, "Ø10 H7", 3.0)
sh.leader(dv(4.25, 32.75), (dv(8, 0)[0] + 2, dv(0, 40)[1]), "0,5 × 45°", ha="left", shelf=20)
# flecha de la vista X segun el eje
sh.line([dv(0, 44), dv(0, 39)], THICK)
sh.arrow(dv(0, 38), (0, -1), size=4)
sh.text(dv(0, 0)[0] + 3, dv(0, 43)[1], "X", 5, ha="left", va="center")
weld_symbol(sh, [dv(-8.3, 2.5), dv(-8.3, 30.5)], (30, dv(0, 42)[1]), length=22)

# ---------------------------------------------------------------- vista parcial X (segun el eje)
VX = (0, math.sin(TH), math.cos(TH))
edgesX = pr.project(parts["6 Cilindro superior"], VX, (1, 0, 0))["vis"]
cX = pr.to2d(g.L2G(0, 45.0) and (0, *g.L2G(0, 45.0)), VX, (1, 0, 0))
xv = View(150, 232, 2.0, u0=cX[0], v0=cX[1])
draw_lines(sh, edgesX, xv)
sh.centerline(xv(cX[0] - 10, cX[1]), xv(cX[0] + 10, cX[1]))
sh.centerline(xv(cX[0], cX[1] - 10), xv(cX[0], cX[1] + 10))
sh.text(xv(cX[0], 0)[0], xv(0, cX[1] + 8)[1] + 14, "X", 5)
sh.hdim(xv(cX[0] - 1, 0)[0], xv(cX[0] + 1, 0)[0], xv(0, cX[1] + 5)[1], xv(0, cX[1] + 5)[1],
        xv(0, cX[1] + 8)[1] + 4, "2 JS9", inside=False, tx=xv(cX[0], 0)[0] - 12)
sh.vdim(xv(0, cX[1] - 4)[1], xv(0, cX[1] + 5)[1], xv(cX[0], 0)[0], xv(cX[0] + 1, 0)[0],
        xv(cX[0] + 8, 0)[0] + 9, r"$9{,}0^{+0{,}1}_{\,0}$")
pb = xv(cX[0] + 4 * math.cos(math.radians(-60)), cX[1] + 4 * math.sin(math.radians(-60)))
sh.leader(pb, (xv(cX[0], 0)[0] + 4, xv(0, cX[1] - 8)[1] - 6), "Ø8 H7", ha="left", shelf=30)
sh.ra(xv(cX[0], 0)[0] + 20, xv(0, cX[1] - 8)[1] - 6, "Ra 1,6", h=2.0)

# ---------------------------------------------------------------- lista de subpiezas y notas
rows = [["1", "Cilindro de espiga", "Ø18 × 20; agujero Ø10 H7", "1"],
        ["2", "Barra vertical", "14 × 8; extremo inf. copiado a Ø18", "1"],
        ["3", "Brazo inferior", "14 × 6 × 15,6; extremos a 15,1° y Ø16", "1"],
        ["4", "Brazo superior", "14 × 6 × 22,9; extremos a 15,1° y Ø16", "1"],
        ["5", "Cilindro inferior", "Ø16 × 10; agujero Ø10 H7", "1"],
        ["6", "Cilindro superior", "Ø16 × 10; agujero Ø8 H7 y chavetero", "1"]]
table(sh, 25, 124, [("N°", 8), ("Subpieza", 34), ("Corte y mecanizado", 98), ("Cant.", 10)], rows,
      title="LISTA DE SUBPIEZAS (AISI 1018 HR)")
sh.text(395, 280, "BORRADOR — no válido para fabricación", 3.5, ha="right", va="top", color="#c00000")
sh.notes([
    "NOTAS:",
    "1. Conjunto soldado de AISI 1018 HR; 209 g. Cantidad: 2 (izq. y der., simétricas).",
    "2. Tolerancias generales ISO 2768-mK; ajustes: Ø10 H7 = +0,015 / 0; Ø8 H7 = +0,015 / 0.",
    "3. A: soldadura en ángulo z3, AWS E70XX (proceso 111) o ER70S-6 (proceso 135).",
    "4. Tras soldar: escariar en línea Ø10 H7 / Ø8 H7, refrentar a 38,00 ± 0,05, tallar chavetero.",
    "5. Chavetero de cubo DIN 6885-1, chaveta 2 × 2 × 8: t2 = 1,0 (+0,1); 2 JS9 = ±0,0125.",
    "6. Brazos centrados en los cilindros; eje del pivote a 0,02 del centro de la cara de la espiga.",
    "7. Aristas sin cota: matar filo 0,3 × 45°.",
], y=76)
sh.title_block("MANGUETA DE DIRECCIÓN SOLDADA", "AISI 1018 HR", "K1", "2:1", "Ra 6,3")
sh.save(Path(__file__).resolve().parent / "K1_mangueta_soldada_A3")
print("ok")
