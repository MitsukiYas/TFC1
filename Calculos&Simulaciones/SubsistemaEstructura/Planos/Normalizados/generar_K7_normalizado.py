"""Plano normalizado (borrador) de la placa de montaje del servo K7, segun el curso 1MTR03.

Medidas del plano original K7_placa_servo.png: chapa de Al 6061-T6 de 3 mm, 54 x 32 con 4 x R3;
Ø26 pasante con centro a 22 del borde derecho; 2 x Ø4,5 avellanados 90 x Ø9 separados 34 y
simetricos respecto al Ø26; 2 x Ø3 H7 en (-18, +6) y (+18, -6) respecto al centro del Ø26.

Representacion: vista superior y corte A-A por los agujeros (primer diedro: el corte, que es la
vista frontal, va encima de la superior). Escala 2:1.
"""
import math
from pathlib import Path

from plano_pucp import Sheet, THICK, THIN

S = 2.0
sh = Sheet()
PX, PY = 150.0, 132.0                     # vista superior: esquina inferior izquierda de la placa
p = lambda x, y: (PX + S * x, PY + S * y)
W, H, T, R = 54.0, 32.0, 3.0, 3.0
C = (32.0, 16.0)
HOLES = ((15.0, 16.0), (49.0, 16.0))
PINS = ((14.0, 22.0), (50.0, 10.0))

# ---------------------------------------------------------------- vista superior
pts = []
for cx, cy, a0 in ((W - R, R, -90), (W - R, H - R, 0), (R, H - R, 90), (R, R, 180)):
    pts += [(cx + R * math.cos(math.radians(a0 + 90 * i / 12)), cy + R * math.sin(math.radians(a0 + 90 * i / 12)))
            for i in range(13)]
sh.line([p(*q) for q in pts + [pts[0]]])
sh.circle(p(*C), S * 26)
for h in HOLES:
    sh.circle(p(*h), S * 4.5)
    sh.circle(p(*h), S * 9.0)
for q in PINS:
    sh.circle(p(*q), S * 3.0)
for q, r in [(C, 15.0)] + [(h, 6.5) for h in HOLES] + [(q, 3.0) for q in PINS]:
    sh.centerline(p(q[0] - r, q[1]), p(q[0] + r, q[1]))
    sh.centerline(p(q[0], q[1] - r), p(q[0], q[1] + r))
sh.centerline(p(-3, 16), p(W + 3, 16))
# plano de corte A-A (y = 16), vista hacia +y
for x0, sg in ((-14.0, -1), (W + 4.0, 1)):
    a = p(x0, 16)
    b = (a[0] + sg * 4, a[1])
    sh.line([a, b], THICK)
    sh.line([b, (b[0], b[1] + 4)], THICK)
    sh.arrow((b[0], b[1] + 7), (0, 1), size=4)
    sh.text(b[0] + sg * 4, b[1] + 6, "A", 5, va="center")

sh.hdim(p(0, 0)[0], p(W, 0)[0], p(0, 0)[1], p(W, 0)[1], PY - 26, "54")
sh.hdim(p(*C)[0], p(W, 0)[0], p(*C)[1] - 14, p(W, 3)[1], PY - 10, "22")
sh.hdim(p(*HOLES[0])[0], p(*HOLES[1])[0], p(*HOLES[0])[1] - 10, p(*HOLES[1])[1] - 10, PY - 18, "34",
        tx=p(24, 0)[0])
sh.vdim(p(0, 0)[1], p(0, H)[1], p(W, 0)[0], p(W, H)[0], p(W, 0)[0] + 30, "32")
sh.hdim(p(*PINS[0])[0], p(*C)[0], p(*PINS[0])[1] + 3, p(0, H)[1] - 4, p(0, H)[1] + 9, "18")
sh.vdim(p(*C)[1], p(*PINS[0])[1], p(-3, 0)[0], p(*PINS[0])[0] - 3, PX - 20, "6")
q = p(C[0] + 13 * math.cos(math.radians(60)), C[1] + 13 * math.sin(math.radians(60)))
sh.leader(q, (p(W, 0)[0] + 20, p(0, H)[1] + 18), "Ø26", ha="left", shelf=14)
q = p(HOLES[0][0] + 4.5 * math.cos(math.radians(225)), HOLES[0][1] + 4.5 * math.sin(math.radians(225)))
sh.leader(q, (PX - 6, PY - 40), "Ø4,5 (2×) avellanado 90° × Ø9", shelf=70)
q = p(PINS[1][0] + 1.5 * math.cos(math.radians(-45)), PINS[1][1] + 1.5 * math.sin(math.radians(-45)))
sh.leader(q, (p(W, 0)[0] + 20, PY - 16), "Ø3 H7 (2×)", ha="left", shelf=27)
sh.ra(p(W, 0)[0] + 54, PY - 16, "Ra 1,6", h=2.5)
q = p(W - R + R * math.cos(math.radians(45)), H - R + R * math.sin(math.radians(45)))
sh.leader(q, (p(W, 0)[0] + 12, p(0, H)[1] + 4), "R3 (4×)", ha="left", shelf=16)

# ---------------------------------------------------------------- corte A-A (encima de la superior)
SY = 225.0
s = lambda x, z: (PX + S * x, SY + S * z)
cs = (9.0 - 4.5) / 2
regs = [[(0, 0), (12.75, 0), (12.75, T - cs), (10.5, T), (0, T)],
        [(17.25, 0), (19, 0), (19, T - 0.5), (17.25, T - cs)],
        [(45, 0), (46.75, 0), (46.75, T - cs), (45, T - 0.5)],
        [(51.25, 0), (W, 0), (W, T), (53.5, T), (51.25, T - cs)]]
sh.hatch([[s(*q) for q in r] for r in regs], spacing=1.5)
for r in regs:
    sh.line([s(*q) for q in r + [r[0]]])
for x in (19.0, 45.0):
    sh.line([s(x, 0), s(x, T)])
for x in (15.0, 49.0):
    sh.centerline(s(x, -3), s(x, T + 3))
sh.centerline(s(32, -3), s(32, T + 3))
sh.text(s(27, 0)[0], SY + 18, "A–A", 5)
sh.vdim(s(0, 0)[1], s(0, T)[1], s(0, 0)[0], s(0, 0)[0], PX - 8, "3", inside=False)

sh.draft_mark()
sh.notes([
    "NOTAS:",
    "1. Placa de chapa de Al 6061-T6 de 3 mm. Cantidad: 2 (izq. y der.).",
    "2. Tolerancias generales ISO 2768-mK; Ø3 H7 = +0,010 / 0.",
    "3. Ø3 H7 (2×) simétricos respecto al centro del Ø26 (pasadores DIN 6325 Ø3 h6).",
    "4. Los avellanados Ø9 cortan el borde del Ø26 (0,5 mm), según el plano original.",
    "5. PENDIENTE: fijación del cuerpo del servo RDS3225 a la placa.",
    "6. Aristas sin cota: matar filo 0,3 × 45°.",
], y=72)
sh.title_block("PLACA DE MONTAJE DEL SERVO", "Al 6061-T6", "K7", "2:1", "Ra 6,3")
sh.save(Path(__file__).resolve().parent / "K7_placa_servo_A3")
print("ok")
