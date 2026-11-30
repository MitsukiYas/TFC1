"""Plano normalizado (borrador) de la placa de montaje del piranometro O5, segun 1MTR03.

Geometria del STEP (PLATAFORMA MONTAJE PIRANOMETRO): chapa de aluminio 90 x 100 x 3, simetrica
respecto a sus dos ejes (u = 45, w = 50). u a lo ancho (90, transversal al eje basculante),
w a lo largo (100, paralelo al eje basculante).
- 4 x Ø3,2 (M3 hacia los soportes O4): u = 34 / 56, w = 7,5 / 92,5.
- 10 x Ø8: u = 11 / 79; w = 17,5 + k * 16,25 (k = 0..4).
- 44 x Ø5,5: 6 columnas u = 19,5 / 28 / 36,5 / 53,5 / 62 / 70,5 x 7 filas w = 20,555 + k * 9,815,
  y 2 en u = 45, w = 17,5 / 82,5.
"""
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "SubsistemaEstructura" / "Planos" / "Normalizados"))
from plano_pucp import Sheet, THICK, THIN

sh = Sheet()
PX, PY = 130.0, 118.0                       # esquina u = 0, w = 0 (escala 1:1)
p = lambda u, w: (PX + u, PY + w)
W, H, T = 90.0, 100.0, 3.0
sh.line([p(0, 0), p(W, 0), p(W, H), p(0, H), p(0, 0)])
H32 = [(u, w) for u in (34, 56) for w in (7.5, 92.5)]
H8 = [(u, 17.5 + 16.25 * k) for u in (11, 79) for k in range(5)]
COLS = (19.5, 28, 36.5, 53.5, 62, 70.5)
ROWS = [20.555 + 9.815 * k for k in range(7)]
H55 = [(u, w) for u in COLS for w in ROWS] + [(45, 17.5), (45, 82.5)]
for d, hs in ((3.2, H32), (8.0, H8), (5.5, H55)):
    for c in hs:
        sh.circle(p(*c), d)
        sh.line([p(c[0] - d / 2 - 1, c[1]), p(c[0] + d / 2 + 1, c[1])], THIN, (0, (4, 1.5, 1, 1.5)))
        sh.line([p(c[0], c[1] - d / 2 - 1), p(c[0], c[1] + d / 2 + 1)], THIN, (0, (4, 1.5, 1, 1.5)))
sh.centerline(p(45, -4), p(45, H + 4)); sh.centerline(p(-4, 50), p(W + 4, 50))
# ---------------------------------------------------------------- cotas (desde los ejes de simetria)
yt = PY + H
sh.hdim(p(0, 0)[0], p(W, 0)[0], yt, yt, yt + 40, "90")
sh.hdim(p(11, 0)[0], p(79, 0)[0], yt - 1, yt - 1, yt + 32, "68")
sh.hdim(p(34, 0)[0], p(56, 0)[0], p(34, 92.5)[1] + 2, p(56, 92.5)[1] + 2, yt + 24, "22")
sh.hdim(p(36.5, 0)[0], p(53.5, 0)[0], p(36.5, 79.445)[1] + 3, p(53.5, 79.445)[1] + 3, yt + 8, "17")
sh.hdim(p(53.5, 0)[0], p(70.5, 0)[0], p(53.5, 79.445)[1] + 3, p(70.5, 79.445)[1] + 3, yt + 16, "2 × 8,5 (=17)", tx=p(70.5, 0)[0] + 16)
xl = PX
sh.vdim(p(0, 0)[1], p(0, H)[1], xl, xl, xl - 34, "100")
sh.vdim(p(0, 7.5)[1], p(0, 92.5)[1], p(34, 7.5)[0] - 2, p(34, 92.5)[0] - 2, xl - 26, "85")
sh.vdim(p(0, 17.5)[1], p(0, 82.5)[1], p(11, 17.5)[0] - 4, p(11, 82.5)[0] - 4, xl - 18, "4 × 16,25 (=65)")
sh.vdim(p(0, ROWS[0])[1], p(0, ROWS[-1])[1], p(19.5, ROWS[0])[0] - 3, p(19.5, ROWS[-1])[0] - 3, xl - 10,
        "6 × 9,815 (=58,89)")
# indicaciones de los agujeros
sh.leader(p(34 + 1.1, 7.5 - 1.1), (PX + 60, PY - 16), "4 × Ø3,2", ha="left", shelf=20)
sh.leader(p(79 + 2.8, 17.5 - 2.8), (PX + W + 10, PY - 8), "10 × Ø8", ha="left", shelf=20)
sh.leader(p(53.5 + 1.9, ROWS[-1] + 1.9), (PX + W + 14, PY + H - 4), "44 × Ø5,5", ha="left", shelf=24)
sh.text(PX + W + 14, PY + H - 10, "(42 en retícula + 2 en el eje)", 2.5, ha="left")
# ---------------------------------------------------------------- vista lateral (espesor)
SX = PX + W + 70
sh.line([(SX, PY), (SX + T, PY), (SX + T, PY + H), (SX, PY + H), (SX, PY)])
sh.hdim(SX, SX + T, PY + H, PY + H, PY + H + 10, "3", inside=False, tx=SX - 8)
sh.centerline((SX - 3, PY + 50), (SX + T + 3, PY + 50))

sh.text(405, 282, "BORRADOR — no válido para fabricación", 3.5, ha="right", va="top", color="#c00000")
sh.notes([
    "NOTAS:",
    "1. Chapa de aluminio de 3 mm (aleación propuesta: 6061-T6; el .tex",
    "   solo indica «aluminio»). Cantidad: 1.",
    "2. Tolerancias generales ISO 2768-mK. Pieza simétrica respecto a sus ejes.",
    "3. Ø3,2: tornillos M3 × 12 con tuerca hacia los soportes O4.",
    "4. Ø5,5 y Ø8: montaje del piranómetro y de sus accesorios (según CAD).",
    "5. Aristas y bordes de agujeros sin rebabas; matar filo 0,3 × 45°.",
], y=66)
sh.title_block("PLACA DE MONTAJE DEL PIRANÓMETRO", "Al 6061-T6", "O5", "1:1", "Ra 6,3", fecha="30-11-2026",
               excepciones=False)
sh.save(HERE / "O5_placa_piranometro_A3")
print("ok")
