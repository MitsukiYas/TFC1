"""Plano normalizado (borrador) del soporte monolitico trasero T1, segun el curso 1MTR03.

Medidas del plano original T1_soporte_rodamientos.png: placa puente 148 x 40 x 6 con
3 x Ø5,5 (a 10 del extremo y separados 30); alojamiento de 46 (paredes de 10 y luz de 26) y
altura total 67; eje a 41 sobre la cara superior de la placa; Ø28 H7 en ambas paredes; pared
exterior (lado fijo) con hombro Ø25. Al 6061-T6.

Medidas de referencia (*), que no figuran en el plano original y se tomaron del plano de
conjunto TRACCION_CONJUNTO.png: piso de la U a 6 sobre la placa; asiento Ø28 H7 de 8 (ancho del
SKF 6001) en la pared exterior y hombro Ø25 de 2.

Coordenadas: s a lo largo de la placa (0 = extremo libre, 148 = cara exterior del alojamiento),
z vertical (0 = cara superior de la placa), x a lo ancho (0..40).
"""
from pathlib import Path

from plano_pucp import Sheet, THICK, THIN
from dibujo_avanzado import wavy_paper

sh = Sheet()
S = 1.0
MX, MZ = 120.0, 175.0                    # corte A-A: s = 0 y z = 0
m = lambda s_, z: (MX + S * s_, MZ + S * z)
HOLES = (10.0, 40.0, 70.0)

# ---------------------------------------------------------------- corte A-A (plano medio x = 20)
cuts = [0.0] + [v for h in HOLES for v in (h - 2.75, h + 2.75)] + [102.0]
plate = [[(cuts[i], -6), (cuts[i + 1], -6), (cuts[i + 1], 0), (cuts[i], 0)] for i in range(0, len(cuts), 2)]
body = [(102, -6), (148, -6), (148, 28.5), (146, 28.5), (146, 27), (138, 27), (138, 6), (112, 6), (112, 27),
        (102, 27)]
tops = [[(102, 55), (112, 55), (112, 61), (102, 61)], [(138, 55), (146, 55), (146, 53.5), (148, 53.5), (148, 61),
                                                       (138, 61)]]
regs = plate + [body] + tops
sh.hatch([[m(*q) for q in r] for r in regs])
for r in regs:
    sh.line([m(*q) for q in r + [r[0]]])
sh.line([m(146, 27), m(146, 55)])                                 # escalon Ø28 / Ø25 tras el plano
for h in HOLES:
    sh.centerline(m(h, -9), m(h, 3))
sh.centerline(m(98, 41), m(152, 41))
sh.text(m(74, 0)[0], m(0, 61)[1] + 26, "A–A", 5)

sh.hdim(m(0, 0)[0], m(148, 0)[0], m(0, 0)[1], m(148, 61)[1], m(0, 61)[1] + 18, "148")
sh.hdim(m(102, 0)[0], m(148, 0)[0], m(102, 61)[1], m(148, 61)[1], m(0, 61)[1] + 9, "46")
sh.hdim(m(102, 0)[0], m(112, 0)[0], m(102, 61)[1], m(112, 61)[1], m(0, 61)[1] + 3, "10", inside=False,
        tx=m(102, 0)[0] - 6)
sh.hdim(m(138, 0)[0], m(148, 0)[0], m(138, 61)[1], m(148, 61)[1], m(0, 61)[1] + 3, "10", inside=False,
        tx=m(148, 0)[0] + 6)
sh.hdim(m(112, 0)[0], m(138, 0)[0], m(112, 61)[1], m(138, 61)[1], m(0, 61)[1] + 3, "(26)")  # cota auxiliar (clase 3)
sh.vdim(m(0, -6)[1], m(0, 61)[1], m(148, -6)[0], m(148, 61)[0], m(148, 0)[0] + 30, "67")
sh.vdim(m(0, 0)[1], m(0, 41)[1], m(102, 0)[0], m(152, 0)[0], m(148, 0)[0] + 21, "41")
sh.vdim(m(0, -6)[1], m(0, 0)[1], m(0, -6)[0], m(0, 0)[0], m(0, 0)[0] - 8, "6", inside=False)
# profundidad de la U (fija el piso a 6 sobre la placa) dentro de la luz, sin cruzar el achurado
sh.vdim(m(0, 6)[1], m(0, 61)[1], m(120, 0)[0], m(138, 0)[0], m(120, 0)[0], "55*")
sh.hdim(m(0, 0)[0], m(10, 0)[0], m(0, -6)[1], m(10, -9)[1], m(0, -6)[1] - 9, "10")
sh.hdim(m(10, 0)[0], m(70, 0)[0], m(10, -9)[1], m(70, -9)[1], m(0, -6)[1] - 9, "2×30 (=60)")
# Ø28 H7 de cada pared, acotado fuera de la pieza (clase 3) para poder referir la coaxialidad (clase 5):
# pared exterior (rodamiento fijo) = referencia A, alineada con la linea de cota (eje como referencia);
# pared interior: ◎ Ø0,02 respecto de A, marco unido a la prolongacion de su linea de cota.
xo = m(156, 0)[0]
for z in (27.0, 55.0):
    sh.line([(m(148, 0)[0] + 1, m(0, z)[1]), (xo + 2, m(0, z)[1])], THIN)
sh.line([(xo, m(0, 27)[1]), (xo, m(0, 55)[1])], THIN)
sh.arrow((xo, m(0, 55)[1]), (0, 1))
sh.text(xo - 0.8, m(0, 41)[1], "Ø28 H7", rot=90, ha="right", va="center")
sh.datum((xo, m(0, 27)[1]), (0, -1), "A")
xi = m(95, 0)[0]
for z in (27.0, 55.0):
    sh.line([(m(102, 0)[0] - 1, m(0, z)[1]), (xi - 2, m(0, z)[1])], THIN)
sh.line([(xi, m(0, 27)[1]), (xi, m(0, 55)[1])], THIN)
sh.arrow((xi, m(0, 27)[1]), (0, -1))
sh.arrow((xi, m(0, 55)[1]), (0, 1))
sh.text(xi - 0.8, m(0, 41)[1], "Ø28 H7", rot=90, ha="right", va="center")
fy = m(0, 8)[1]
sh.line([(xi, m(0, 27)[1]), (xi, fy + 7)], THIN)
sh.frame_gdt(xi + 4 - 27.85, fy, ["◎", "Ø0,02", "A"])
sh.circle(m(143, 58), 2 * 8, THIN)
sh.text(m(134, 0)[0], m(0, 47)[1], "B", 5, ha="right")

# ---------------------------------------------------------------- vista superior (debajo del corte)
TY = 100.0
t = lambda s_, x: (MX + S * s_, TY + S * x)
sh.line([t(0, 0), t(148, 0), t(148, 40), t(0, 40), t(0, 0)])
for s_ in (102, 112, 138):
    sh.line([t(s_, 0), t(s_, 40)])
for h in HOLES:
    sh.circle(t(h, 20), 5.5)
    sh.centerline(t(h, 15), t(h, 25))
sh.centerline(t(-3, 20), t(151, 20))
sh.vdim(t(0, 0)[1], t(0, 40)[1], t(148, 0)[0], t(148, 40)[0], t(148, 0)[0] + 28, "40")
# plano de corte A-A (plano medio x = 20): extremos 04.2, flechas hacia el observador de la vista frontal (clase 2)
sh.section_arrows(t(-4, 20), (-1, 0), (0, 1), "A")
sh.section_arrows(t(152, 20), (1, 0), (0, 1), "A")
pq = t(HOLES[0] + 2.75 * 0.7, 20 - 2.75 * 0.7)
sh.leader(pq, (MX - 4, TY - 14), "Ø5,5 (3×)", shelf=26)

# ---------------------------------------------------------------- detalle B (5:1): mitad superior de la pared exterior
D = 5.0
d = lambda s_, z: (360 + D * (s_ - 142), 138 + D * (z - 41))
top = [(138, 55), (146, 55), (146, 53.5), (148, 53.5), (148, 62.5), (138, 62.5)]
sh.hatch([[d(*q) for q in top]])
sh.line([d(138, 62.5), d(138, 55), d(146, 55), d(146, 53.5), d(148, 53.5), d(148, 62.5)])
sh.line(wavy_paper(d(137.6, 62.5), d(148.4, 62.5), amp=1.0, waves=2), THIN)
sh.line([d(146, 41), d(146, 53.5)])
sh.centerline(d(136, 41), d(150, 41))
sh.text(d(143, 0)[0], d(0, 62.5)[1] + 15, "B (5:1)", 5)
sh.hdim(d(138, 0)[0], d(146, 0)[0], d(138, 62.5)[1], d(146, 55)[1], d(0, 62.5)[1] + 6, "8*")
sh.hdim(d(146, 0)[0], d(148, 0)[0], d(146, 55)[1], d(148, 62.5)[1], d(0, 62.5)[1] + 6, "2*", inside=False,
        tx=d(148, 0)[0] + 7)
sh.half_vdim(d(147, 0)[0], d(0, 53.5)[1], d(0, 41)[1], "Ø25", ty=d(0, 47)[1])
pr_ = d(143.5, 55)
knee = (pr_[0] - 18, pr_[1] - 30)
sh.line([pr_, knee], THIN)
sh.arrow(pr_, (pr_[0] - knee[0], pr_[1] - knee[1]))
sh.line([knee, (knee[0] - 22, knee[1])], THIN)
sh.ra(knee[0] - 17, knee[1], "Ra 1,6", h=2.5)

sh.draft_mark()
sh.notes([
    "NOTAS:",
    "1. Pieza mecanizada en una sola pieza de Al 6061-T6. Cantidad: 2.",
    "2. ISO 2768-mK; Ø28 H7 = +0,021 / 0. Mecanizar ambos Ø28 H7 en una sola sujeción.",
    "3. Pared exterior: rodamiento fijo (SKF 6001-2RS); pared interior: libre.",
    "4. * Medida de referencia, no figura en el plano original; confirmar.",
    "5. PENDIENTE: el anillo DIN 472-28 no cabe (pared 10 = asiento 8 + hombro 2).",
    "6. Chaflanes no indicados: 0,3 × 45°.",
], y=72)
sh.title_block("SOPORTE MONOLÍTICO TRASERO", "Al 6061-T6", "T1", "1:1", "Ra 6,3")
sh.save(Path(__file__).resolve().parent / "T1_soporte_rodamientos_A3")
print("ok")
