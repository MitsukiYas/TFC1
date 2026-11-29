"""Plano normalizado (borrador) del cubo-brida delantero K6, segun el curso 1MTR03.

Geometria tomada de K6_cubo_brida_delantero.png y de draw_k6() en ../generar_k2_k7_detallados.py
(x = 0 cara interior, x = 26 cara exterior):
- alojamientos Ø19 H7 de 5 mm en ambos extremos para 2 x NTN 6800-2RS (10 x 19 x 5);
- hombro interior Ø16,5 entre x = 5 y 21;
- barril exterior Ø25 g6 (centrador en el nucleo de la rueda);
- brida Ø56 x 6 entre x = 7 y 13, con 4 x Ø4,5 pasantes en PCD Ø40 a 90 grados.

Representacion: corte A-A por el eje (vista principal) y vista desde la izquierda
(primer diedro: a la derecha de la principal). El plano de corte pasa por dos agujeros.
"""
import math
from pathlib import Path

from plano_pucp import Sheet, THICK, THIN

S = 2.0
MX, MY = 150.0, 180.0            # corte A-A: x = 0 y eje
EX, EY = 300.0, 180.0            # vista desde la izquierda

sh = Sheet()
m = lambda x, r: (MX + S * x, MY + S * r)

# ---------------------------------------------------------------- corte A-A
up1 = [(0, 9.5), (5, 9.5), (5, 8.25), (21, 8.25), (21, 9.5), (26, 9.5), (26, 12.5), (13, 12.5),
       (13, 17.75), (7, 17.75), (7, 12.5), (0, 12.5)]
up2 = [(7, 22.25), (13, 22.25), (13, 28.0), (7, 28.0)]
regs = [up1, up2, [(x, -r) for x, r in up1], [(x, -r) for x, r in up2]]
sh.hatch([[m(*p) for p in r] for r in regs])
for r in regs:
    sh.line([m(*p) for p in r + [r[0]]])
for x in (5, 21):                                                  # aristas del hombro tras el plano
    sh.line([m(x, -8.25), m(x, 8.25)])
sh.centerline(m(-3, 0), m(29, 0))
for sg in (1, -1):
    sh.centerline(m(5, sg * 20), m(15, sg * 20))
sh.text(m(13, 0)[0], MY + S * 28 + 30, "A–A", 5)

# longitudes
sh.hdim(m(0, 0)[0], m(7, 0)[0], m(0, 12.5)[1], m(7, 28)[1], MY + S * 28 + 8, "7")
sh.hdim(m(7, 0)[0], m(13, 0)[0], m(7, 28)[1], m(13, 28)[1], MY + S * 28 + 8, "6", inside=False,
        tx=m(13, 0)[0] + 8)
sh.hdim(m(0, 0)[0], m(26, 0)[0], m(0, 12.5)[1], m(26, 12.5)[1], MY + S * 28 + 18, "26")
sh.hdim(m(0, 0)[0], m(5, 0)[0], m(0, -12.5)[1], m(5, -9.5)[1], MY - S * 28 - 8, "5", inside=False,
        tx=m(0, 0)[0] - 6)
sh.hdim(m(21, 0)[0], m(26, 0)[0], m(21, -9.5)[1], m(26, -12.5)[1], MY - S * 28 - 8, "5", inside=False,
        tx=m(26, 0)[0] + 6)
sh.hdim(m(5, 0)[0], m(21, 0)[0], m(5, -9.5)[1], m(21, -9.5)[1], MY - S * 28 - 17, "(16)")

# diametros: las cotas menores mas cerca de la pieza (Ø19 H7 dentro, Ø56 fuera)
sh.vdim(m(0, -9.5)[1], m(0, 9.5)[1], m(0, 0)[0], m(0, 0)[0], MX - 12, "Ø19 H7 (2×)")
sh.vdim(m(0, -28)[1], m(0, 28)[1], m(7, 0)[0], m(7, 0)[0], MX - 26, "Ø56")
xs = m(13, 0)[0]                                                    # Ø16,5 del hombro
sh.line([(xs, m(0, -8.25)[1]), (xs, m(0, 8.25)[1])], THIN)
sh.arrow((xs, m(0, -8.25)[1]), (0, -1))
sh.arrow((xs, m(0, 8.25)[1]), (0, 1))
sh.text(xs - 0.8, MY - 4, "Ø16,5", rot=90, ha="right", va="center")
# coaxialidad de los alojamientos respecto a A (propuesta): flecha alineada con la cota Ø19 H7
y_top = m(0, 9.5)[1]
sh.line([(MX - 12, y_top + 0.5), (MX - 12, y_top + 14)], THIN)
sh.arrow((MX - 12, y_top + 0.3), (0, -1))
sh.frame_gdt(MX - 12 - 5, y_top + 14, ["◎", "Ø0,02", "A"])
# rugosidad de los alojamientos con linea de referencia
sh.line([m(24.5, 9.5), (222, 240)], THIN)
sh.arrow(m(24.5, 9.5), (m(24.5, 9.5)[0] - 222, m(24.5, 9.5)[1] - 240))
sh.line([(222, 240), (250, 240)], THIN)
sh.ra(229, 240, "Ra 1,6", bar=11)
# Ø25 g6 a la derecha; referencia A en el extremo inferior de la linea de cota (eje del centrador)
xd = m(26, 0)[0] + 12
for r in (12.5, -12.5):
    sh.line([(m(26, r)[0] + 1, m(26, r)[1]), (xd + 2, m(26, r)[1])], THIN)
sh.line([(xd, m(0, -12.5)[1]), (xd, m(0, 12.5)[1])], THIN)
sh.arrow((xd, m(0, 12.5)[1]), (0, 1))
sh.text(xd - 0.8, MY + 8, "Ø25 g6", rot=90, ha="right", va="center")
sh.datum((xd, m(0, -12.5)[1]), (0, -1), "A")

# rugosidad del centrador
sh.ra(m(17.5, 12.5)[0], m(17.5, 12.5)[1], "Ra 3,2", bar=11)

# ---------------------------------------------------------------- vista desde la izquierda
e = lambda u, v: (EX + S * u, EY + S * v)
for d in (56, 25, 19, 16.5):
    sh.circle(e(0, 0), S * d)
sh.circle(e(0, 0), S * 40, THIN)
sh.ax.lines[-1].set_linestyle((0, (8 * 72 / 25.4, 1 * 72 / 25.4, 0.5 * 72 / 25.4, 1 * 72 / 25.4)))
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
a = math.radians(35)
sh.leader(e(20 * math.cos(a), 20 * math.sin(a)), (372, 250), "Ø40", ha="left", shelf=14)
c = e(20 * math.cos(math.radians(-90)), 20 * math.sin(math.radians(-90)))
p = (c[0] + S * 2.25 * math.cos(math.radians(-45)), c[1] + S * 2.25 * math.sin(math.radians(-45)))
sh.leader(p, (345, 102), "Ø4,5 (4×)", ha="left", shelf=22)

# ---------------------------------------------------------------- notas y cajetin
sh.draft_mark()
sh.notes([
    "NOTAS:",
    "1. Pieza torneada en barra de Al 6061-T6. Cantidad: 2.",
    "2. Tolerancias generales ISO 2768-mK, salvo indicación.",
    "3. Ajustes ISO 286: Ø19 H7 = +0,021 / 0; Ø25 g6 = −0,007 / −0,020.",
    "4. Ø19 H7 (2×): alojamientos de NTN 6800-2RS; mecanizar en una sujeción.",
    "5. Ø4,5 (4×) pasantes a 90°: tornillos M4 al núcleo de la rueda.",
    "6. Aristas sin cota: matar filo 0,3 × 45°.",
], y=72)
sh.title_block("CUBO-BRIDA DELANTERO", "Al 6061-T6", "K6", "2:1", "Ra 6,3")
sh.save(Path(__file__).resolve().parent / "K6_cubo_brida_delantero_A3")
print("ok")
