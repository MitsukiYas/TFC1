"""Plano normalizado (borrador) del soporte de pivote soldado F2, segun el curso 1MTR03.

Medidas segun el plano original F2_soporte_pivote.png (alma de 6 mm, 390 g). Para proyectar las
vistas se usa la geometria de geom_pivote.f2_parts(), coherente con ese plano. Es un plano de
despiece de una pieza soldada (clase 1): sin globos ni lista de piezas.

Representacion: corte A-A interrumpido (1:1), vista desde la rueda (1:1), detalle Y girado
15,1 grados (2:1), vistas parciales X (desde arriba, segun el eje) y Z (desde abajo, segun el eje)
a 2:1; simbolos de soldadura ISO 2553 sistema B; lista de subpiezas.
"""
import math
from pathlib import Path

import geom_pivote as g
import proyeccion as pr
from dibujo_avanzado import (View, draw_lines, hatch_regions, wavy_paper, weld_symbol)
from plano_pucp import Sheet, THICK, THIN

parts = g.f2_parts()
U = g.union_all(parts)
HATCH = {"1": (45, 2.5), "2": (135, 2.5), "3": (135, 2.5), "4": (135, 2.5), "7": (45, 2.5),
         "8": (45, 2.5), "9": (135, 1.25)}
TH = math.radians(g.KPI)
P0 = g.P0                                   # centro del cilindro inferior (u = 0)
sh = Sheet()

# ---------------------------------------------------------------- corte A-A (x = 0, desde +x), 1:1
VA, XA = (1, 0, 0), (0, 1, 0)
edgesA = pr.project(pr.half(U, (0, 0, 0), (1, 0, 0)), VA, XA)["vis"]
secA = {k: pr.section(p, (0, 0, 0), (1, 0, 0), VA, XA) for k, p in parts.items()}
BRK = (65.0, 105.0)
mv = View(150, 76, 1.0, u0=-54.0, v0=-4.0, brk=BRK)
for k, regs in secA.items():
    a, sp = HATCH.get(k.split()[0], (45, 2.5))
    hatch_regions(sh, regs, mv, angle=a, spacing=sp)
draw_lines(sh, edgesA, mv)
for zb in BRK:
    sh.line(wavy_paper(mv(-7, zb), mv(1, zb), amp=0.6, waves=1), THIN)
sh.centerline(mv(*g.L2G(0, -10)), mv(*g.L2G(0, 63)))
for zb in (10, 60, 110, 175, 215):
    sh.centerline(mv(-9, zb), mv(3, zb))
sh.text(mv(-30, 0)[0], 279, "A–A", 5)
# cotas
sh.vdim(mv(0, -4)[1], mv(0, 230)[1], mv(20, -4)[0], mv(0, 230)[0], mv(20, 0)[0] + 10, "234")
sh.line([(mv(-6, 0)[0] - 7, mv(0, 40)[1]), (mv(0, 0)[0] + 7, mv(0, 40)[1])], THIN)
sh.arrow(mv(-6, 40), (1, 0))
sh.arrow(mv(0, 40), (-1, 0))
sh.text(mv(-6, 0)[0] - 6, mv(0, 40)[1] + 0.8, "6", 3.5)
sh.hdim(mv(0, 0)[0], mv(20, 0)[0], mv(0, -4)[1], mv(20, -4)[1], mv(0, -4)[1] - 7, "20")
sh.vdim(mv(0, -4)[1], mv(0, 0)[1], mv(20, -4)[0], mv(20, 0)[0], mv(20, 0)[0] + 3.5, "4", inside=False)
p0 = mv(*P0)
sh.vdim(mv(0, 0)[1], p0[1], mv(20, 0)[0], p0[0] + 10, mv(0, 0)[0] + 9, "150")
sh.line([(p0[0] + 8, p0[1]), (mv(0, 0)[0] + 11, p0[1])], THIN)
p1 = mv(*g.L2G(0, 52.2))                                         # centro del cilindro superior
sh.vdim(mv(0, 0)[1], p1[1], mv(20, 0)[0], p1[0] + 12, mv(0, 0)[0] + 18, "(200,4)")
sh.line([(p0[0], p0[1] - 8), (p0[0], mv(0, 128)[1] - 2)], THIN)
sh.hdim(p0[0], mv(0, 0)[0], mv(0, 128)[1] + 2, mv(0, 128)[1] + 2, mv(0, 128)[1], "43,61")
r_ang = 15.0
sh.arc(p0, r_ang, 270 - g.KPI, 270, THIN)
sh.arrow((p0[0], p0[1] - r_ang), (1, 0), 2.5)
sh.arrow((p0[0] - math.sin(TH) * r_ang, p0[1] - math.cos(TH) * r_ang), (-math.cos(TH), math.sin(TH)), 2.5)
sh.text(p0[0] - 4, p0[1] - r_ang - 1.5, "15,1°", 3.5, ha="right", va="top")
cY = mv(*g.L2G(10, 26.0))
sh.circle(cY, 2 * 42, THIN)
sh.text(cY[0] - 34, cY[1] + 34, "Y", 5)
weld_symbol(sh, [mv(0, 0.2), mv(-6, 0)], (mv(-54, 0)[0] - 4, mv(0, 14)[1]), direction=1, length=22)
weld_symbol(sh, [mv(*g.L2G(g.v_at_y(-6, 2.5), 2.5)), mv(*g.L2G(g.v_at_y(-6, 54.7), 54.7))],
            (mv(-54, 0)[0] + 4, mv(0, 185)[1]), length=22)

# ---------------------------------------------------------------- vista desde la rueda (-y), 1:1
VB, XB = (0, -1, 0), (1, 0, 0)
edgesB = pr.project(U, VB, XB)["vis"]
sv = View(262, 76, 1.0, u0=0.0, v0=-4.0, brk=BRK)
draw_lines(sh, edgesB, sv)
for zb in BRK:
    sh.line(wavy_paper(sv(-13, zb), sv(13, zb), amp=0.6, waves=1.5), THIN)
sh.centerline(sv(0, -7), sv(0, 233))
for zt, sg in ((230.0, 1), (-4.0, -1)):
    a0 = sv(0, zt)
    a1 = (a0[0], a0[1] + sg * 4)
    sh.line([(a0[0], a0[1] + sg * 1), a1], THICK)
    sh.line([a1, (a1[0] - 4, a1[1])], THICK)
    sh.arrow((a1[0] - 7, a1[1]), (-1, 0), size=4)
    sh.text(a1[0] - 11, a1[1], "A", 5, ha="right", va="center")
for zb in (10, 60, 110, 175, 215):
    sh.centerline(sv(-5, zb), sv(5, zb))
xd = sv(12, 0)[0] + 6
prev = 0
for i, zb in enumerate((10, 60, 110, 175, 215)):
    sh.vdim(sv(0, prev)[1], sv(0, zb)[1], sv(12, prev)[0], sv(3, zb)[0], xd, str(zb - prev),
            inside=(zb - prev) > 12)
    prev = zb
sh.line([sv(-12, 35), sv(12, 35)], THIN)
sh.arrow(sv(-12, 35), (-1, 0))
sh.arrow(sv(12, 35), (1, 0))
sh.text(sv(0, 35)[0] - 4, sv(0, 35)[1] + 0.8, "24", 3.5)
p55 = sv(2.75 * math.cos(math.radians(225)), 10 + 2.75 * math.sin(math.radians(225)))
p55 = sv(2.75 * math.cos(math.radians(-45)), 10 + 2.75 * math.sin(math.radians(-45)))
sh.leader(p55, (sv(16, 0)[0] + 14, 70), "Ø5,5 (5×)", ha="left", shelf=22)
pm4 = sv(17.5, 150)
sh.leader((pm4[0] + 1.2, pm4[1] - 1.2), (sv(22, 0)[0] + 18, 96), "M4 (2×) pasante", ha="left", shelf=34)

# ---------------------------------------------------------------- detalle Y (girado 15,1 grados), 2:1
def rot(p):
    y, z = p[0] - P0[0], p[1] - P0[1]
    return (y * math.cos(TH) - z * math.sin(TH), y * math.sin(TH) + z * math.cos(TH))


BOX = (-11.0, -8.0, 17.0, 60.0)
dv = View(352, 138, 2.0)
for k, regs in secA.items():
    if k.split()[0] not in "34789":
        continue
    a, sp = HATCH[k.split()[0]]
    hatch_regions(sh, [[[rot(q) for q in poly] for poly in reg] for reg in regs], dv, angle=a,
                  spacing=sp, box=BOX)
draw_lines(sh, [[rot(q) for q in l] for l in edgesA], dv, box=BOX)
for w0, w1 in ((-3.0, 3.0), (49.2, 55.2)):
    sh.line(wavy_paper(dv(17, w0 - 0.6), dv(17, w1 + 0.6), amp=0.6), THIN)
sh.centerline(dv(0, -11), dv(0, 63))
sh.text(dv(0, 0)[0] + 10, 268, "Y (girado 15,1°)", 5, ha="center")
xl = dv(-9, 0)[0]
sh.vdim(dv(0, -6)[1], dv(0, 6)[1], dv(-7, 0)[0], dv(-7, 0)[0], xl - 8, "12")
sh.vdim(dv(0, 46.2)[1], dv(0, 58.2)[1], dv(-9, 0)[0], dv(-9, 0)[0], xl - 8, "12")
sh.vdim(dv(0, 6)[1], dv(0, 46.2)[1], dv(-7, 0)[0], dv(-9, 0)[0], xl - 18, r"$40{,}20\pm0{,}05$")
sh.vdim(dv(0, 54.2)[1], dv(0, 58.2)[1], dv(9, 0)[0], dv(9, 0)[0], dv(17, 0)[0] + 8, "4", inside=False)
sh.vdim(dv(0, -3)[1], dv(0, 3)[1], dv(17, 0)[0], dv(17, 0)[0], dv(17, 0)[0] + 8, "6", inside=False)
pp = dv(-9.5, -1.0)
sh.leader(pp, (dv(-9, 0)[0] - 4, dv(0, -16)[1]), "pestañas: espesor 6", shelf=34)
sh.vdim(dv(0, 49.2)[1], dv(0, 55.2)[1], dv(17, 0)[0], dv(17, 0)[0], dv(17, 0)[0] + 16, "6", inside=False)
sh.hdim(dv(-7, 0)[0], dv(7, 0)[0], dv(0, -6)[1], dv(0, -6)[1], dv(0, -6)[1] - 9, "Ø14")
for w, d, s in ((0.0, 8.0, "Ø8 H7"), (52.2, 12.0, "Ø12 H7")):
    sh.line([dv(-d / 2, w), dv(d / 2, w)], THIN)
    sh.arrow(dv(-d / 2, w), (-1, 0))
    sh.arrow(dv(d / 2, w), (1, 0))
    sh.text(dv(0, w)[0], dv(0, w)[1] + 0.8, s, 3.0)
sh.hdim(dv(-9, 0)[0], dv(9, 0)[0], dv(0, 58.2)[1], dv(0, 58.2)[1], dv(0, 58.2)[1] + 8, "Ø18")
weld_symbol(sh, [dv(7.2, -2.0), dv(9.2, 50.5), dv(-9.2, 55.5)], (dv(4, 0)[0], dv(0, 24)[1]), length=22)
# ---------------------------------------------------------------- vista parcial X (desde arriba, segun el eje), 2:1
VX = (0, math.sin(TH), math.cos(TH))
XX = (1, 0, 0)
top = parts["9 Puente del servo"].union(parts["8 Cilindro superior"])
edgesX = pr.project(top, VX, XX)["vis"]
cX = pr.to2d((0, *g.L2G(0, 58.2)), VX, XX)
xv = View(80, 252, 2.0, u0=cX[0], v0=cX[1])
draw_lines(sh, edgesX, xv)
for px, pv in ((-17, 0), (17, 0), (-18, 6), (18, -6), (0, 0)):
    sh.centerline(xv(cX[0] + px - 4, cX[1] + pv), xv(cX[0] + px + 4, cX[1] + pv))
    sh.centerline(xv(cX[0] + px, cX[1] + pv - 4), xv(cX[0] + px, cX[1] + pv + 4))
sh.text(100, 281, "X", 5)
sh.hdim(xv(cX[0] - 22, 0)[0], xv(cX[0] + 22, 0)[0], xv(0, cX[1] + 9)[1], xv(0, cX[1] + 9)[1],
        xv(0, cX[1] + 9)[1] + 7, "44")
sh.hdim(xv(cX[0] - 17, 0)[0], xv(cX[0] + 17, 0)[0], xv(0, cX[1])[1] - 3, xv(0, cX[1])[1] - 3,
        xv(0, cX[1] - 9)[1] - 6, "34")
sh.hdim(xv(cX[0] - 18, 0)[0], xv(cX[0] + 18, 0)[0], xv(0, cX[1] - 9)[1], xv(0, cX[1] - 9)[1],
        xv(0, cX[1] - 9)[1] - 14, "36")
sh.vdim(xv(0, cX[1] - 9)[1], xv(0, cX[1] + 9)[1], xv(cX[0] + 22, 0)[0], xv(cX[0] + 22, 0)[0],
        xv(cX[0] + 22, 0)[0] + 7, "18")
sh.vdim(xv(0, cX[1] - 6)[1], xv(0, cX[1] + 6)[1], xv(cX[0] + 18, 0)[0], xv(cX[0] - 18, 0)[0],
        xv(cX[0] - 22, 0)[0] - 7, "12")
p = xv(cX[0] + 17 + 1.65 * 0.7, cX[1] + 1.65 * 0.7)
sh.leader(p, (112, 280), "M4 (2×) pasante", ha="left", shelf=34)
p = xv(cX[0] - 18 - 1.5 * 0.7, cX[1] + 6 + 1.5 * 0.7)
sh.leader(p, (52, 280), "Ø3 H7 (2×)", shelf=26)

# ---------------------------------------------------------------- vista parcial Z (desde abajo, segun el eje), 2:1
VZ = (0, -math.sin(TH), -math.cos(TH))
XZ = (1, 0, 0)
bot = parts["5 Pestaña de tope (+x)"].union(parts["6 Pestaña de tope (-x)"]).union(
    parts["3 Brazo inferior"]).union(parts["7 Cilindro inferior"])
edgesZ = pr.project(bot, VZ, XZ)["vis"]
cZ = pr.to2d((0, *g.L2G(0, -3.0)), VZ, XZ)
zv = View(80, 176, 2.0, u0=cZ[0], v0=cZ[1])
BOXZ = (cZ[0] - 23, cZ[1] - 14, cZ[0] + 23, cZ[1] + 22)
draw_lines(sh, edgesZ, zv, box=BOXZ)
sh.line(wavy_paper(zv(cZ[0] - 8.6, cZ[1] - 14), zv(cZ[0] + 8.6, cZ[1] - 14), amp=0.6), THIN)
ya = zv(0, cZ[1] - 11)[1]
sh.line([zv(cZ[0] - 8, 0)[0:1] + (ya,), zv(cZ[0] + 8, 0)[0:1] + (ya,)], THIN)
sh.arrow((zv(cZ[0] - 8, 0)[0], ya), (-1, 0))
sh.arrow((zv(cZ[0] + 8, 0)[0], ya), (1, 0))
sh.text(zv(cZ[0], 0)[0], ya + 0.8, "16", 3.0)
vdir = pr.to2d((0, math.cos(TH), -math.sin(TH)), VZ, XZ)       # direccion +v en la vista Z
sv_sign = 1 if vdir[1] > 0 else -1
z = lambda x, v: zv(cZ[0] + x, cZ[1] + sv_sign * v)
for xs in (-17.5, 17.5):
    sh.centerline(z(xs, -12), z(xs, 15))
sh.centerline(z(-23, 0), z(23, 0))
sh.centerline(z(0, -9), z(0, 9))
sh.text(25, 206, "Z", 5, ha="left")
sh.hdim(z(-21, 0)[0], z(21, 0)[0], z(-21, -9.5)[1], z(21, -9.5)[1], z(0, -9.5)[1] - sv_sign * 8, "42")
sh.hdim(z(-17.5, 0)[0], z(17.5, 0)[0], z(-17.5, 12.5)[1], z(17.5, 12.5)[1], z(0, 12.5)[1] + sv_sign * 7, "35")
sh.hdim(z(12, 0)[0], z(21, 0)[0], z(12, -9.5)[1], z(21, -9.5)[1], z(0, -9.5)[1] - sv_sign * 16, "9",
        inside=False, tx=z(12, 0)[0] - 8)
sh.vdim(z(0, -9.5)[1], z(0, 12.5)[1], z(21, -9.5)[0], z(21, 12.5)[0], z(21, 0)[0] + 7, "22")
sh.vdim(z(0, 4)[1], z(0, 12.5)[1], z(21, 4)[0], z(21, 12.5)[0], z(21, 0)[0] + 15, "8,5")
weld_symbol(sh, [z(8, 3), z(-8, 3)], (z(0, 0)[0] - 2, 132), length=16)

# ---------------------------------------------------------------- lista de subpiezas y notassh.text(395, 282, "BORRADOR — no válido para fabricación", 3.5, ha="right", va="top", color="#c00000")
sh.notes([
    "NOTAS:",
    "1. Pieza soldada AISI 1018 HR; 390 g. Cant.: 2 (simétricas).",
    "2. ISO 2768-mK; Ø8 H7 = +0,015/0; Ø12 H7 = +0,018/0.",
    "3. A: ángulo z3, E70XX (111) o ER70S-6 (135).",
    "4. Tras soldar: escariar en línea Ø8/Ø12 H7, refrentar",
    "    a 40,20 ± 0,05 y taladrar Ø3 H7.",
    "5. Brazos y puente centrados en los cilindros.",
    "6. Aristas sin cota: matar filo 0,3 × 45°.",
], y=58)
sh.title_block("SOPORTE DE PIVOTE SOLDADO", "AISI 1018 HR", "F2", "1:1", "Ra 6,3")
sh.save(Path(__file__).resolve().parent / "F2_soporte_pivote_soldado_A3")
print("ok")
