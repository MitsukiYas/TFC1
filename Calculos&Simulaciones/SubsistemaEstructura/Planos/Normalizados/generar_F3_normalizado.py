"""Plano normalizado (borrador) del soporte de gabinete en L F3, segun el curso 1MTR03 (clase 5, chapa).

Medidas del plano original F3_soporte_gabinete.png: chapa de Al 5052-H32 de 3 mm plegada a 90 con
radio interior 6 (2t); ancho 250, base de 123, pared de 186 (medidas exteriores); base con
3 x Ø5,5 a 10 del borde libre (x = 25, 125, 225); pared con 4 x Ø4,5 en plantilla 235 x 160
(a 7,5 de los bordes laterales y 16,5 sobre la cara inferior de la base). 2 piezas simetricas.

Desarrollo (referencia *): K = 0,33 -> BA = pi/2 (6 + 0,33*3) = 10,98;
L = (123 - 9) + (186 - 9) + 10,98 = 301,98 ~ 302; linea de doblez a 114 + 10,98/2 = 119,49 del borde libre.

Coordenadas: x a lo ancho (0..250), y en la base (0 = borde libre, 123 = cara exterior de la pared),
z vertical (0 = cara inferior de la base). Vistas en primer diedro, escala 1:2; desarrollo 1:5.
"""
import math
from pathlib import Path

from plano_pucp import Sheet, THICK, THIN

S = 0.5
W, A, B, T, RI = 250.0, 123.0, 186.0, 3.0, 6.0
RO = RI + T
YC, ZC = A - RO, RO                              # centro del doblez (114, 9)
BASE_H = ((25.0, 10.0), (125.0, 10.0), (225.0, 10.0))
WALL_H = [(x, z) for x in (7.5, 242.5) for z in (16.5, 176.5)]
sh = Sheet()

# ---------------------------------------------------------------- vista frontal (pared, desde el interior)
FX, FZ = 55.0, 168.0
f = lambda x, z: (FX + S * x, FZ + S * z)
sh.line([f(0, 0), f(W, 0), f(W, B), f(0, B), f(0, 0)])
sh.line([f(0, T), f(W, T)])                                       # arista superior del borde libre
sh.line([f(0, ZC), f(W, ZC)], THIN)                               # linea de tangencia del doblez (01.1)
for h in WALL_H:
    sh.circle(f(*h), S * 4.5)
    sh.centerline(f(h[0] - 5, h[1]), f(h[0] + 5, h[1]))
    sh.centerline(f(h[0], h[1] - 5), f(h[0], h[1] + 5))
ztop = f(0, B)[1]
sh.hdim(f(0, 0)[0], f(W, 0)[0], ztop, ztop, ztop + 16, "250")
sh.hdim(f(0, 0)[0], f(7.5, 0)[0], ztop, f(7.5, 176.5)[1] + 3, ztop + 8, "7,5", inside=False, tx=f(0, 0)[0] - 8)
sh.hdim(f(7.5, 0)[0], f(242.5, 0)[0], f(7.5, 176.5)[1] + 3, f(242.5, 176.5)[1] + 3, ztop + 8, "235")
sh.vdim(f(0, 0)[1], f(0, B)[1], f(0, 0)[0], f(0, B)[0], FX - 18, "186")
sh.vdim(f(0, 0)[1], f(0, 16.5)[1], f(0, 0)[0], f(7.5, 16.5)[0] - 3, FX - 9, "16,5", inside=False,
        ty=f(0, 0)[1] - 12)
sh.vdim(f(0, 16.5)[1], f(0, 176.5)[1], f(7.5, 16.5)[0] - 3, f(7.5, 176.5)[0] - 3, FX - 9, "160")
q = f(242.5 - 2.25 * 0.7, 176.5 - 2.25 * 0.7)
sh.leader(q, f(205, 130), "Ø4,5 (4×) (ver nota 5)", shelf=54)

# ---------------------------------------------------------------- vista superior (debajo, primer diedro)
TY = 86.0
t = lambda x, y: (FX + S * x, TY + S * y)
sh.line([t(0, 0), t(W, 0), t(W, A), t(0, A), t(0, 0)])
sh.line([t(0, A - T), t(W, A - T)])                               # canto superior de la pared
sh.line([t(0, YC), t(W, YC)], THIN)                               # tangencia del doblez (01.1)
for h in BASE_H:
    sh.circle(t(*h), S * 5.5)
    sh.centerline(t(h[0] - 6, h[1]), t(h[0] + 6, h[1]))
    sh.centerline(t(h[0], h[1] - 6), t(h[0], h[1] + 6))
sh.hdim(t(0, 0)[0], t(25, 0)[0], TY, t(25, 10)[1] - 3, TY - 8, "25")
sh.hdim(t(25, 0)[0], t(225, 0)[0], t(25, 10)[1] - 3, t(225, 10)[1] - 3, TY - 8, "2×100 (=200)")
sh.vdim(t(0, 0)[1], t(0, 10)[1], t(W, 0)[0], t(225, 10)[0] + 3, t(W, 0)[0] + 8, "10", inside=False,
        ty=t(0, 0)[1] - 12)
sh.vdim(t(0, 0)[1], t(0, A)[1], t(W, 0)[0], t(W, A)[0], t(W, 0)[0] + 17, "123")
q = t(125 + 2.75 * 0.7, 10 + 2.75 * 0.7)
sh.leader(q, t(150, 40), "Ø5,5 (3×)", ha="left", shelf=22)

# ---------------------------------------------------------------- vista lateral izquierda (a la derecha)
SX = 215.0
l = lambda y, z: (SX + S * (A - y), FZ + S * z)
prof = [(0, 0), (YC, 0)]
prof += [(YC + RO * math.cos(math.radians(a)), ZC + RO * math.sin(math.radians(a))) for a in range(-90, 1, 5)]
prof += [(A, B), (A - T, B)]
prof += [(YC + RI * math.cos(math.radians(a)), ZC + RI * math.sin(math.radians(a))) for a in range(0, -91, -5)]
prof += [(0, T), (0, 0)]
sh.line([l(*q) for q in prof])
for h in BASE_H[:1]:
    sh.centerline(l(h[1], -3), l(h[1], T + 3))
for z in (16.5, 176.5):
    sh.centerline(l(A + 3, z), l(A - T - 3, z))
sh.hdim(l(A, 0)[0], l(0, 0)[0], l(A, B)[1], l(0, T)[1], ztop + 8, "123")
sh.vdim(l(0, 0)[1], l(0, T)[1], l(0, 0)[0], l(0, 0)[0], l(0, 0)[0] + 8, "3", inside=False)
q = l(YC + RI * math.cos(math.radians(-45)), ZC + RI * math.sin(math.radians(-45)))
sh.leader(q, (q[0] + 14, q[1] + 22), "R6 int.", ha="left", shelf=14)
sh.text(l(60, 0)[0], l(0, 100)[1], "Doblez 90°", 3.5)

# ---------------------------------------------------------------- desarrollo (1:5)
D = 0.2
K, BA = 0.33, math.pi / 2 * (RI + 0.33 * T)
LF = (A - RO) + (B - RO) + BA
YB = (A - RO) + BA / 2
DX, DY = 300.0, 150.0
g = lambda x, y: (DX + D * x, DY + D * y)
sh.line([g(0, 0), g(W, 0), g(W, LF), g(0, LF), g(0, 0)])
sh.line([g(0, YB), g(W, YB)], THIN)                               # linea de doblez (01.1)
for h in BASE_H:
    sh.circle(g(*h), D * 5.5, THIN)
for x, z in WALL_H:
    sh.circle(g(x, (A - RO) + BA + (z - RO)), D * 4.5, THIN)
sh.text(DX + D * W / 2, g(0, LF)[1] + 6, "DESARROLLO (1:5)", 5)
sh.text(DX + D * W / 2, g(0, YB)[1] + 1, "ARRIBA 90° R6", 2.5)
sh.hdim(g(0, 0)[0], g(W, 0)[0], DY, DY, DY - 8, "250")
sh.vdim(g(0, 0)[1], g(0, LF)[1], g(W, 0)[0], g(W, LF)[0], g(W, 0)[0] + 16, "(302)*")
sh.vdim(g(0, 0)[1], g(0, YB)[1], g(W, 0)[0], g(W, YB)[0], g(W, 0)[0] + 8, "(119,5)*")

sh.text(395, 282, "BORRADOR — no válido para fabricación", 3.5, ha="right", va="top", color="#c00000")
sh.notes([
    "NOTAS:",
    "1. Chapa de Al 5052-H32 de 3 mm plegada. Cantidad: 2 (izq. y der., simétricas).",
    "2. Tolerancias generales ISO 2768-mK. Medidas exteriores.",
    "3. Doblez 90° con radio interior R6 (2t); línea de doblez en línea fina (01.1).",
    "4. * Desarrollo de referencia con K = 0,33 (BA = 10,98); ajustar al factor K del taller.",
    "5. Ø4,5: plantilla 235 × 160 del Ensto Cubo S (M4 con tuerca);",
    "    confirmar el diámetro con el catálogo Ensto.",
    "6. Aristas sin cota: matar filo 0,3 × 45°.",
], y=72)
sh.title_block("SOPORTE DE GABINETE EN L", "Al 5052-H32", "F3", "1:2", "Ra 6,3", excepciones=False)
sh.save(Path(__file__).resolve().parent / "F3_soporte_gabinete_A3")
print("ok")
