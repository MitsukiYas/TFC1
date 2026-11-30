"""Plano normalizado (borrador) de la corona O3 del subsistema de orientacion, segun 1MTR03.

Geometria del STEP del ensamble (opcion c) con las correcciones acordadas: corona de 30 dientes,
m = 1, helice a derecha (beta = 4,574 grados, igual al avance del sin fin), da 32 (cilindrica, sin
garganta), d 30, df 27,5; ancho de dientes 10; cubo Ø15 x 8; agujero Ø10 pasante (corregido: en
v74 faltaban los primeros 2 mm); 2 x M4 radiales a 90 grados, a 4 de la cara del cubo.
w = coordenada axial desde la cara de los dientes (0) hasta la cara del cubo (18).
Representacion (clase 10): vista desde el cubo (izquierda, primer diedro) y corte A-A por un
prisionero; dientes sin rayar en el corte; cuadro DATOS.
"""
import math, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "SubsistemaEstructura" / "Planos" / "Normalizados"))
from plano_pucp import Sheet, THICK, THIN, CHAIN

S = 5.0
sh = Sheet()
RA, RD, RF, RH, RB = 16.0, 15.0, 13.75, 7.5, 5.0
B, H = 10.0, 18.0
WM = 14.0                                     # eje de los M4
# ---------------------------------------------------------------- vista desde el cubo (izquierda)
VX, VY = 108.0, 180.0
v = lambda u, t: (VX + S * u, VY + S * t)
sh.circle(v(0, 0), S * 2 * RA)
sh.circle(v(0, 0), S * 2 * RD, THIN); sh.ax.lines[-1].set_linestyle(CHAIN)
sh.circle(v(0, 0), S * 2 * RH)
sh.circle(v(0, 0), S * 2 * RB)
sh.centerline(v(-17.5, 0), v(17.5, 0)); sh.centerline(v(0, -17.5), v(0, 17.5))
# M4 radiales (ocultos, 02.1): uno hacia la derecha (plano A-A) y otro hacia arriba
DASH = (0, (3 * 72 / 25.4, 1.5 * 72 / 25.4))
for ang in (0, 90):
    a = math.radians(ang); ca, sa = math.cos(a), math.sin(a)
    for off in (-1.65, 1.65):
        p0 = (RB * ca - off * sa, RB * sa + off * ca); p1 = (RH * ca - off * sa, RH * sa + off * ca)
        sh.line([v(*p0), v(*p1)], THIN, DASH)
sh.arc(v(0, 0), S * 10.5, 0, 90, THIN)
sh.arrow(v(10.5, 0), (0, -1), 2.5); sh.arrow(v(0, 10.5), (1, 0), 2.5)
sh.text(v(7.6, 7.6)[0] + 1, v(7.6, 7.6)[1] + 1, "90°", ha="left")
# plano de corte A-A (horizontal, por el M4 de la derecha), vista hacia abajo -> corte a la derecha
# plano de corte A-A vertical por el M4 superior; se mira hacia +x (corte a la derecha, primer diedro)
sh.section_arrows(v(0, 18.5), (0, 1), (1, 0), "A")
sh.section_arrows(v(0, -18.5), (0, -1), (1, 0), "A")
pq = v(RH * math.cos(math.radians(225)), RH * math.sin(math.radians(225)))
sh.leader(pq, (VX - 50, VY - 62), "Ø15", shelf=14)

# ---------------------------------------------------------------- corte A-A (derecha), eje horizontal
CX, CY = 222.0, 180.0
c = lambda w, r: (CX + S * w, CY + S * r)
for s in (1, -1):
    body = [(0, s * RB), (0, s * RF), (B, s * RF), (B, s * RH), (H, s * RH), (H, s * RB)]
    if s == 1:      # agujero roscado M4 en el plano (taladro Ø3,3 pasante al agujero)
        part1 = [(0, RB), (0, RF), (B, RF), (B, RH), (WM - 1.65, RH), (WM - 1.65, RB)]
        part2 = [(WM + 1.65, RB), (WM + 1.65, RH), (H, RH), (H, RB)]
        sh.hatch([[c(*p) for p in part1], [c(*p) for p in part2]][:1]); sh.hatch([[c(*p) for p in part2]])
        sh.line([c(*p) for p in part1 + [part1[0]]]); sh.line([c(*p) for p in part2 + [part2[0]]])
        for wv in (WM - 2.0, WM + 2.0):
            sh.line([c(wv, RB), c(wv, RH)], THIN)               # fondo de rosca (01.1)
        sh.centerline(c(WM, RB - 1.2), c(WM, RH + 2.5))
    else:
        sh.hatch([[c(*p) for p in body]])
        sh.line([c(*p) for p in body + [body[0]]])
    # dientes sin rayar: cabeza (gruesa), primitiva (cadena), fondo (gruesa, ya dibujada)
    sh.line([c(0, s * RF), c(0, s * RA), c(B, s * RA), c(B, s * RF)])
    sh.line([c(-0.8, s * RD), c(B + 0.8, s * RD)], THIN, CHAIN)
sh.line([c(0, -RB), c(0, RB)]); sh.line([c(H, -RB), c(H, RB)])
# el otro M4 (a 90 grados) se ve de frente en el fondo del agujero
sh.circle(c(WM, 0), S * 3.3)
sh.arc(c(WM, 0), S * 2.0, 100, 370, THIN)
sh.centerline(c(-2, 0), c(H + 2, 0)); sh.centerline(c(WM, -2.8), c(WM, 2.8))
sh.text(CX + S * H / 2, CY + S * RA + 12, "A–A", 5)
# cotas
yb = CY - S * RA - 10
sh.hdim(c(0, 0)[0], c(B, 0)[0], c(0, -RA)[1], c(B, -RA)[1], yb, "10")
sh.hdim(c(B, 0)[0], c(H, 0)[0], c(B, -RA)[1], c(H, -RH)[1], yb, "8")
sh.hdim(c(0, 0)[0], c(H, 0)[0], c(0, -RA)[1], c(H, -RH)[1], yb - 9, "18")
yt = CY + S * RH + 14
sh.hdim(c(WM, 0)[0], c(H, 0)[0], c(WM, RH + 2.5)[1], c(H, RH)[1], yt, "4")
def dia(xd, r, s_, left=False):
    sh.line([(xd, CY - S * r), (xd, CY + S * r)], THIN)
    sh.arrow((xd, CY - S * r), (0, -1)); sh.arrow((xd, CY + S * r), (0, 1))
    sh.text(xd - 0.8, CY + (S * 9 if left else 0), s_, rot=90, ha="right", va="center")
dia(c(0, 0)[0] - 14, RA, "Ø32", left=True)
for r in (RA,):
    for s in (1, -1): sh.line([(c(0, 0)[0] - 1, CY + s * S * r), (c(0, 0)[0] - 16, CY + s * S * r)], THIN)
dia(c(6.0, 0)[0], RB, "Ø10 H7")
sh.leader(c(WM + 1.65, RH), (c(H, 0)[0] + 10, CY + S * RH + 24), "M4 (2×) a 90°", ha="left", shelf=30)
# rugosidad y tolerancias geometricas
sh.ra(c(3.0, -RB)[0], c(3.0, -RB)[1], "Ra 1,6")
sh.leader(c(5.0, -RA), (c(0, 0)[0] - 6, CY - S * RA - 6), "flancos Ra 1,6", shelf=30)
sh.datum(c(16.8, -RB), (0, 1), "A")
FX = c(H, 0)[0] + 18
sh.frame_gdt(FX, CY + S * RA - 3.5, ["↗", "0,02", "A"])         # salto radial de la cabeza
sh.line([(FX, CY + S * RA), c(B, RA)], THIN); sh.arrow(c(B - 0.01, RA), (-1, 0))
pf = c(H, -6.25)                                                  # salto axial de la cara del cubo
sh.line([pf, (FX, pf[1])], THIN); sh.arrow(pf, (-1, 0))
sh.frame_gdt(FX, pf[1] - 3.5, ["↗", "0,02", "A"])

# ---------------------------------------------------------------- cuadro DATOS
TX, TY, TW = 318.0, 70.0, 87.0
rows = [("DATOS", ""), ("módulo", "m = 1"), ("nº de dientes", "z = 30"), ("ángulo de hélice", "β = 4,574°"),
        ("sentido de la hélice", "der."), ("ángulo de presión", "α = 20°"), ("diámetro primitivo", "d = 30"),
        ("diámetro de fondo", "df = 27,5"), ("sin fin (plano O2)", "z₁ = 1"), ("distancia entre ejes", "a = 21,08")]
rh = 6.0
for i, (k, val) in enumerate(rows[::-1]):
    y0 = TY + i * rh
    sh.line([(TX, y0), (TX + TW, y0), (TX + TW, y0 + rh), (TX, y0 + rh), (TX, y0)], THIN)
    if k == "DATOS":
        sh.text(TX + TW / 2, y0 + rh / 2, k, 3.5, va="center")
    else:
        sh.line([(TX + 52, y0), (TX + 52, y0 + rh)], THIN)
        sh.text(TX + 2, y0 + rh / 2, k, 2.5, ha="left", va="center")
        sh.text(TX + 69.5, y0 + rh / 2, val, 2.5, va="center")

sh.text(405, 282, "BORRADOR — no válido para fabricación", 3.5, ha="right", va="top", color="#c00000")
sh.notes([
    "NOTAS:",
    "1. Bronce al plomo SAE 660 (UNS C93200). Cantidad: 1.",
    "2. Tolerancias generales ISO 2768-mK, salvo indicación.",
    "3. ISO 286: Ø10 H7 = 0 / +0,015. Referencia A: agujero Ø10 H7.",
    "4. Dentado tallado con fresa madre (fresadora universal con cabezal divisor),",
    "   conjugado con el sin fin O2; juego de diseño j = 0,28 a la distancia teórica.",
    "5. M4 × 0,7 pasantes al agujero (taladro Ø3,3), para prisioneros de punta copa.",
    "6. Rugosidades y tolerancias geométricas: valores propuestos.",
    "7. Aristas sin cota: matar filo 0,3 × 45°.",
], y=76)
sh.title_block("CORONA", "SAE 660", "O3", "5:1", "Ra 3,2", fecha="30-11-2026")
sh.save(HERE / "O3_corona_A3")
print("ok")
