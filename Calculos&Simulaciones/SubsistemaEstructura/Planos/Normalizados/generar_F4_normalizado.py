"""Plano normalizado (borrador) de la placa base de la bateria F4, segun el curso 1MTR03.

Medidas del plano original F4_placa_bateria.png: chapa de Al 5052-H32 de 4 mm, 230 x 140;
4 x Ø5,5 avellanados a 90 para M5 ISO 10642 en x = 15 y 215, y = 45 y 95; 4 x M4 pasantes
(taladro Ø3,3) para el gabinete Ensto Cubo D en la plantilla 188 x 90, centrada en la placa.

Representacion: vista superior y corte A-A por los avellanados (primer diedro: el corte, que es la
vista frontal, va encima de la superior). Escala 1:1.
"""
from pathlib import Path

from plano_pucp import Sheet, THICK, THIN

sh = Sheet()
W, H, T = 230.0, 140.0, 4.0
PX, PY = 100.0, 104.0
p = lambda x, y: (PX + x, PY + y)
CSK = [(15.0, 45.0), (15.0, 95.0), (215.0, 45.0), (215.0, 95.0)]
M4 = [(21.0, 25.0), (209.0, 25.0), (21.0, 115.0), (209.0, 115.0)]
DK = 11.2                                   # diametro de cabeza representado (ISO 10642 M5)

sh.line([p(0, 0), p(W, 0), p(W, H), p(0, H), p(0, 0)])
for q in CSK:
    sh.circle(p(*q), 5.5)
    sh.circle(p(*q), DK)
for q in M4:
    sh.circle(p(*q), 3.3)                                          # cresta (taladro) gruesa
    sh.arc(p(*q), 2.0, 100, 370, THIN)                             # fondo de rosca 3/4
for q, r in [(c, 8.0) for c in CSK] + [(c, 4.0) for c in M4]:
    sh.centerline(p(q[0] - r, q[1]), p(q[0] + r, q[1]))
    sh.centerline(p(q[0], q[1] - r), p(q[0], q[1] + r))
# plano de corte A-A (y = 45), vista hacia +y
for x0, sg in ((-4.0, -1), (W + 4.0, 1)):
    a = p(x0, 45)
    b = (a[0] + sg * 4, a[1])
    sh.line([a, b], THICK)
    sh.line([b, (b[0], b[1] + 4)], THICK)
    sh.arrow((b[0], b[1] + 7), (0, 1), size=4)
    sh.text(b[0] + sg * 4, b[1] + 6, "A", 5, va="center")
sh.centerline(p(-4, 45), p(W + 4, 45))

sh.hdim(p(0, 0)[0], p(W, 0)[0], p(0, 0)[1], p(W, 0)[1], PY - 22, "230")
sh.hdim(p(0, 0)[0], p(15, 0)[0], p(0, 0)[1], p(15, 37)[1], PY - 12, "15", inside=False, tx=p(0, 0)[0] - 6)
sh.hdim(p(15, 0)[0], p(215, 0)[0], p(15, 37)[1], p(215, 37)[1], PY - 12, "200")
sh.vdim(p(0, 0)[1], p(0, H)[1], p(W, 0)[0], p(W, H)[0], p(W, 0)[0] + 20, "140")
sh.vdim(p(0, 0)[1], p(0, 45)[1], p(0, 0)[0], p(7, 45)[0], PX - 18, "45")
sh.vdim(p(0, 45)[1], p(0, 95)[1], p(7, 45)[0], p(7, 95)[0], PX - 18, "50")
sh.hdim(p(21, 0)[0], p(209, 0)[0], p(21, 119)[1], p(209, 119)[1], p(0, H)[1] + 10, "188")
sh.vdim(p(0, 25)[1], p(0, 115)[1], p(213, 25)[0], p(213, 115)[0], p(W, 0)[0] + 10, "90")
q = p(CSK[1][0] + 2.75 * 0.7, CSK[1][1] + 2.75 * 0.7)
sh.leader(q, (p(45, 118)[0], p(45, 118)[1]), "Ø5,5 (4×) avellanado 90° para M5 ISO 10642", ha="left", shelf=96)
q = p(M4[0][0] + 1.65 * 0.7, M4[0][1] - 1.65 * 0.7)
sh.leader(q, (p(45, 12)[0], p(45, 12)[1]), "M4 (4×) pasante", ha="left", shelf=34)

# ---------------------------------------------------------------- corte A-A
SY = PY + H + 28
s = lambda x, z: (PX + x, SY + z)
cs = (DK - 5.5) / 2
xs = [0.0, 15 - 2.75, 215 - 2.75, W]
regs = [[(0, 0), (12.25, 0), (12.25, T - cs), (15 - DK / 2, T), (0, T)],
        [(17.75, 0), (212.25, 0), (212.25, T - cs), (215 - DK / 2, T), (15 + DK / 2, T), (17.75, T - cs)],
        [(217.75, 0), (W, 0), (W, T), (215 + DK / 2, T), (217.75, T - cs)]]
sh.hatch([[s(*q) for q in r] for r in regs], spacing=1.5)
for r in regs:
    sh.line([s(*q) for q in r + [r[0]]])
for x in (15.0, 215.0):
    sh.centerline(s(x, -3), s(x, T + 3))
sh.text(s(W / 2, 0)[0] - 60, SY + 7, "A–A", 5)
sh.vdim(s(0, 0)[1], s(0, T)[1], s(0, 0)[0], s(0, 0)[0], PX - 8, "4", inside=False)

sh.text(395, 282, "BORRADOR — no válido para fabricación", 3.5, ha="right", va="top", color="#c00000")
sh.notes([
    "NOTAS:",
    "1. Placa de chapa de Al 5052-H32 de 4 mm. Cantidad: 1.",
    "2. Tolerancias generales ISO 2768-mK, salvo indicación.",
    "3. Avellanados según la cabeza del tornillo M5 ISO 10642 (enrasado).",
    "4. M4: roscados en la placa para el gabinete Ensto Cubo D (sin tuerca).",
    "5. Aristas sin cota: matar filo 0,3 × 45°.",
], y=72)
sh.title_block("PLACA BASE DE LA BATERÍA", "Al 5052-H32", "F4", "1:1", "Ra 6,3", excepciones=False)
sh.save(Path(__file__).resolve().parent / "F4_placa_bateria_A3")
print("ok")
