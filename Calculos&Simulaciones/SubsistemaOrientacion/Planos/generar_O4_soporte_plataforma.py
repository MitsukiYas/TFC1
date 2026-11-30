"""Plano normalizado (borrador) del soporte de la plataforma O4 (2 piezas), segun 1MTR03.

Geometria del STEP (SOPORTE PLATAFORMA ORIENTACION). Coordenadas locales: u horizontal (0 = eje del
basculante), v vertical (0 = eje; ala arriba), w = espesor (0..15).
- Cubo Ø20 con agujero Ø10; cuello de 10 de ancho hasta v = 12; ala 28 x 15 x 3 (v = 12..15) con
  chaflanes a 45 grados que dejan planos de 2 en las puntas; 2 x Ø3,2 en el ala a u = +-11, w = 7,5.
- 2 x Ø4 radiales (u, v = 0, w = 7,5) para los prisioneros M4 (insertos PEM IPFC-M4 segun el .tex).
El corte A-A (plano medio, w = 7,5) se toma del modelo (O4_seccion_AA.json, calculado del STEP).
"""
import json, math, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "SubsistemaEstructura" / "Planos" / "Normalizados"))
from plano_pucp import Sheet, THICK, THIN, CHAIN

S = 5.0
sh = Sheet()
FX, FY = 125.0, 178.0                         # corte A-A (vista frontal): eje del cubo
f = lambda u, v: (FX + S * u, FY + S * v)
faces = json.load(open(HERE / "O4_seccion_AA.json"))
sh.hatch([[f(*p) for p in o] for o, _ in faces])
for o, _ in faces:
    sh.line([f(*p) for p in o + [o[0]]])
sh.centerline(f(-17, 0), f(17, 0)); sh.centerline(f(0, -12.5), f(0, 18))
for uh in (-11, 11):
    sh.centerline(f(uh, 10.5), f(uh, 16.5))
sh.text(FX - S * 14 - 14, FY + S * 15 - 8, "A–A", 5, ha="right")
# cotas del corte
sh.hdim(f(-14, 0)[0], f(14, 0)[0], f(-14, 15)[1], f(14, 15)[1], FY + S * 15 + 14, "28")
sh.hdim(f(-11, 0)[0], f(11, 0)[0], f(-11, 15)[1], f(11, 15)[1], FY + S * 15 + 6, "22")
sh.hdim(f(-5, 0)[0], f(5, 0)[0], f(-5, 12)[1], f(5, 12)[1], FY + S * 12 - 10, "10", inside=False, tx=f(-5, 0)[0] - 8)
sh.vdim(f(0, 0)[1], f(0, 15)[1], f(14, 0)[0] + 6, f(14, 15)[0], f(14, 0)[0] + 14, "15")
sh.vdim(f(0, 12)[1], f(0, 15)[1], f(14, 12)[0], f(14, 15)[0], f(14, 0)[0] + 6, "3", inside=False)
sh.leader(f(10 * math.cos(math.radians(230)), 10 * math.sin(math.radians(230))), (FX - 52, FY - 62), "Ø20", shelf=14)
p = f(5 * math.cos(math.radians(300)), 5 * math.sin(math.radians(300)))
sh.leader(p, (FX + 30, FY - 62), "Ø10 H8 (escariado)", ha="left", shelf=40)
sh.ra(FX + 36, FY - 74, "Ra 1,6")
sh.leader(f(-7.5, 2.0), (FX - 62, FY + 14), "Ø4* (2×) para inserto M4", shelf=50)
sh.leader(f(-11.8, 14.0), (FX - 76, FY + 50), "Ø3,2 (2×)", shelf=22)
# plano A-A en la vista superior (definido abajo)

# vista B (desde arriba), situada libremente con flecha de referencia (ISO 128-30)
ya = FY + S * 15 + 26
sh.line([(FX + 40, ya), (FX + 40, ya - 9)], THIN); sh.arrow((FX + 40, ya - 12), (0, -1), size=4)
sh.text(FX + 44, ya - 6, "B", 5, ha="left", va="center")
# ---------------------------------------------------------------- vista B
TX, TY = 305.0, 135.0                          # u = 0, w = 0
t = lambda u, w: (TX + S * u, TY + S * w)
outline = [(-10, 0), (-7.5, 0), (7.5, 0), (10, 0), (10, 2.5), (14, 6.5), (14, 8.5), (10, 12.5), (10, 15),
           (7.5, 15), (-7.5, 15), (-10, 15), (-10, 12.5), (-14, 8.5), (-14, 6.5), (-10, 2.5), (-10, 0)]
sh.line([t(*p) for p in outline])
sh.text(TX, TY + S * 15 + 10, "B", 5)
for s_ in (-1, 1):                            # aristas del chaflan del ala sobre el cubo
    sh.line([t(s_ * 7.5, 0), t(s_ * 10, 2.5)]); sh.line([t(s_ * 7.5, 15), t(s_ * 10, 12.5)])
for uh in (-11, 11):
    sh.circle(t(uh, 7.5), S * 3.2)
    sh.centerline(t(uh - 3, 7.5), t(uh + 3, 7.5)); sh.centerline(t(uh, 4.5), t(uh, 10.5))
sh.centerline(t(0, -2), t(0, 17))
# plano de corte A-A (w = 7,5), se mira hacia arriba (la vista frontal esta encima)
sh.centerline(t(-15.5, 7.5), t(15.5, 7.5))
sh.section_arrows(t(-15.5, 7.5), (-1, 0), (0, 1), "A")
sh.section_arrows(t(15.5, 7.5), (1, 0), (0, 1), "A")

sh.vdim(t(0, 0)[1], t(0, 15)[1], t(14, 0)[0], t(14, 15)[0], t(14, 0)[0] + 24, "15")
sh.leader(t(12.25, 4.75), (TX + 30, TY - 18), "6,5 × 45° (4×)", ha="left", shelf=32)

sh.text(405, 282, "BORRADOR — no válido para fabricación", 3.5, ha="right", va="top", color="#c00000")
sh.notes([
    "NOTAS:",
    "1. ABS impreso (100 % de relleno en el cubo). Cantidad: 2.",
    "2. Tolerancias generales ISO 2768-mK; Ø10 H8 = 0 / +0,022 (escariar).",
    "3. * Agujero del CAD; el diámetro para el inserto PEM IPFC-M4",
    "   debe tomarse de la ficha del fabricante (pendiente).",
    "4. Ø3,2: tornillos M3 × 12 con tuerca hacia la placa O5.",
    "5. Rugosidad: tal como sale de la impresión, salvo indicación.",
], y=66)
sh.title_block("SOPORTE DE LA PLATAFORMA", "ABS", "O4", "5:1", "Ra 12,5", fecha="30-11-2026")
sh.save(HERE / "O4_soporte_plataforma_A3")
print("ok")
