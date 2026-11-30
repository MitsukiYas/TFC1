"""Plano normalizado (borrador) del eje basculante O1 del subsistema de orientacion, segun 1MTR03.

Geometria del STEP del ensamble (opcion c) con las correcciones: barra Ø10 de AISI 1045 rectificada,
largo 174,5 (acortada 0,5 para no chocar con el agujero ciego del soporte del IMU).
s = distancia desde el extremo izquierdo (z = 0 del ensamble).
- Rodamientos MR2010ZZ: s = 7..13 y 118..124.
- Planos de los soportes de la plataforma: 2 opuestos (180 grados), 0,25 x 4, s = 21,05..25,05 y 106,05..110,05.
- Planos de la corona: 2 a 90 grados, 0,25 x 4, s = 163,5..167,5.
- Asientos de los prisioneros M2 del soporte del IMU: 2 a 90 grados, 2 x 2 x 0,25, s = 171..173.
Vista principal desde +y del ensamble (arriba = -x): los planos a -x quedan en el contorno superior,
los de +x en el inferior y los de +y de frente.
"""
import math, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "SubsistemaEstructura" / "Planos" / "Normalizados"))
from plano_pucp import Sheet, THICK, THIN, CHAIN

S = 2.0
MX, MY = 32.0, 225.0
L = 174.5
R, F = 5.0, 0.25
sh = Sheet()
m = lambda s, r: (MX + S * s, MY + S * r)
FS = [(21.05, 25.05), (106.05, 110.05)]          # soportes (arriba y abajo)
FC = (163.5, 167.5)                              # corona (arriba y de frente)
FI = (171.0, 173.0)                              # IMU (arriba y de frente, cajeado de 2 de ancho)
CH = 0.5
# ---------------------------------------------------------------- contorno
def contour(sign, flats):
    pts = [(0, sign * (R - CH)), (CH, sign * R)]
    for a, b in flats:
        pts += [(a, sign * R), (a, sign * (R - F)), (b, sign * (R - F)), (b, sign * R)]
    pts += [(L - CH, sign * R), (L, sign * (R - CH))]
    return pts
top = contour(1, FS + [FC, FI]); bot = contour(-1, FS)
sh.line([m(*p) for p in top]); sh.line([m(*p) for p in bot])
sh.line([m(0, -(R - CH)), m(0, R - CH)]); sh.line([m(L, -(R - CH)), m(L, R - CH)])
sh.line([m(CH, -R), m(CH, R)], THIN); sh.line([m(L - CH, -R), m(L - CH, R)], THIN)
for a, b in FS + [FC, FI]:
    for x in (a, b): sh.line([m(x, R - F), m(x, R)])
# planos de frente (+y): cuerda de un plano de 0,25 -> semiancho 1,56; cajeado del IMU: 2 de ancho
hw = math.sqrt(R ** 2 - (R - F) ** 2)
for (a, b), w in ((FC, hw), (FI, 1.0)):
    sh.line([m(a, -w), m(b, -w), m(b, w), m(a, w), m(a, -w)])
sh.centerline(m(-3, 0), m(L + 3, 0))
# zonas de asiento de los rodamientos (linea gruesa de trazo y punto 04.2 sobre el contorno)
for a, b in ((7, 13), (118, 124)):
    sh.line([m(a, R + 1.6), m(b, R + 1.6)], THICK, CHAIN)

# ---------------------------------------------------------------- cotas (desde el extremo izquierdo)
def hd(a, b, y, s, inside=True, tx=None, ya=R, yb=R):
    sh.hdim(m(a, 0)[0], m(b, 0)[0], m(a, ya)[1], m(b, yb)[1], y, s, inside=inside, tx=tx)
yt1, yt2, yt3 = MY + 24, MY + 33, MY + 42
hd(0, 7, yt1, "7", ya=R - CH, yb=R + 1.6); hd(7, 13, yt1, "6", ya=R + 1.6, yb=R + 1.6)
hd(0, 118, yt3, "118", ya=R - CH, yb=R + 1.6); hd(118, 124, yt1, "6", ya=R + 1.6, yb=R + 1.6)
yb1, yb2, yb3, yb4 = MY - 34, MY - 42, MY - 50, MY - 58
for (a, b), y in zip(FS, (yb1, yb1)):
    yy = yb1 if a < 50 else yb2
    hd(0, a, yy, f"{a:.2f}".replace(".", ","), ya=-(R - CH), yb=-(R - F), tx=m(a * 0.62, 0)[0] if a < 50 else None)
    hd(a, b, yy, "4", inside=False, tx=m(b, 0)[0] + 7, ya=-(R - F), yb=-(R - F))
hd(0, FC[0], yb3, "163,5", ya=-(R - CH), yb=-hw)
hd(FC[0], FC[1], yb3, "4", inside=False, tx=m(FC[0], 0)[0] - 7, ya=-hw, yb=-hw)
hd(0, FI[0], yb4, "171", ya=-(R - CH), yb=-1.0)
hd(FI[0], FI[1], yb4, "2", inside=False, tx=m(FI[1], 0)[0] + 7, ya=-1.0, yb=-1.0)
hd(0, L, MY - 66, "174,5", ya=-(R - CH), yb=-(R - CH))
# diametro y chaflanes
xd = m(60, 0)[0]
sh.line([(xd, m(0, -R)[1]), (xd, m(0, R)[1])], THIN); sh.arrow((xd, m(0, -R)[1]), (0, -1)); sh.arrow((xd, m(0, R)[1]), (0, 1))
sh.text(xd - 0.8, MY, "Ø10 h6", 2.5, rot=90, ha="right", va="center")
sh.leader(m(0.25, R - 0.25), (MX + 40, MY + 52), "0,5 × 45° (2×)", ha="left", shelf=26)
# referencias, rugosidad, tolerancia geometrica
sh.datum(m(10, -R), (0, -1), "A"); sh.datum(m(121, -R), (0, -1), "B")
for sx in (10.0, 121.0):
    sh.ra(m(sx - 3, R + 1.6)[0], m(sx - 3, R + 1.6)[1] + 0.6, "Ra 0,4")
x1 = sh.frame_gdt(m(128, 0)[0], MY + 22, ["↗", "0,02", "A-B"])
sh.line([(x1, MY + 25.5), (m(158.0, 0)[0], MY + 25.5), m(158.0, R)], THIN)
sh.arrow(m(158.0, R), (0, -1))
# planos de corte (s = 23,05; 165,5; 172), vista hacia +s
for s_, k in ((23.05, "A"), (165.5, "B"), (172.0, "C")):
    xc = m(s_, 0)[0]
    sh.section_arrows((xc, MY + 9), (0, 1), (1, 0), k)
    sh.section_arrows((xc, MY - 9), (0, -1), (1, 0), k)

# ---------------------------------------------------------------- secciones (5:1), vista hacia +s
D = 5.0
def section(cx, cy, flats, label, note=None):
    """flats: lista de (angulo_grados, semiancho). angulo 90 = arriba (-x), 0 = derecha."""
    pts = []
    n = 360
    for i in range(n):
        t = 2 * math.pi * i / n
        u, w = R * math.cos(t), R * math.sin(t)
        for ang, hwid in flats:
            a = math.radians(ang); ca, sa = math.cos(a), math.sin(a)
            d = u * ca + w * sa; tng = -u * sa + w * ca
            if d > R - F and abs(tng) <= hwid:
                u, w = u - (d - (R - F)) * ca, w - (d - (R - F)) * sa
        pts.append((cx + D * u, cy + D * w))
    sh.hatch([pts]); sh.line(pts + [pts[0]])
    sh.centerline((cx - D * 6.5, cy), (cx + D * 6.5, cy)); sh.centerline((cx, cy - D * 6.5), (cx, cy + D * 6.5))
    sh.text(cx, cy + D * R + 12, label, 5)
    if note: sh.text(cx, cy + D * R + 7, note, 2.5)
CY2 = 112.0
# A-A: soportes, planos a 180 grados (arriba -x y abajo +x)
section(75, CY2, [(90, 9), (270, 9)], "A–A", "(igual en s = 108,05)")
sh.vdim(CY2 - D * (R - F), CY2 + D * (R - F), 75 + D * 1.5, 75 + D * 1.5, 75 + D * R + 10, "9,5")
# B-B: corona, arriba (-x) y de frente (+y) -> en la seccion vista hacia +s, +y queda a la derecha
section(175, CY2, [(90, 9), (0, 9)], "B–B")
sh.vdim(CY2 - D * R, CY2 + D * (R - F), 175 - D * 1.5, 175 - D * 1.5, 175 - D * R - 10, "9,75")
sh.hdim(175 - D * R, 175 + D * (R - F), CY2 - D * 1.5, CY2 - D * 1.5, CY2 - D * R - 9, "9,75")
# C-C: IMU, cajeados de 2 de ancho
section(275, CY2, [(90, 1.0), (0, 1.0)], "C–C")
sh.vdim(CY2 - D * R, CY2 + D * (R - F), 275 - D * 1.5, 275 - D * 1.5, 275 - D * R - 10, "9,75")
sh.hdim(275 - D * 1.0, 275 + D * 1.0, CY2 + D * (R - F), CY2 + D * (R - F), CY2 + D * R + 3, "2", inside=False,
        tx=275 - D * 1.0 - 8)
sh.text(275 + D * R + 4, CY2 - D * R - 6, "(2×)", 2.5, ha="left")

sh.text(405, 282, "BORRADOR — no válido para fabricación", 3.5, ha="right", va="top", color="#c00000")
sh.notes([
    "NOTAS:",
    "1. Barra calibrada rectificada AISI 1045 Ø10 h6 (0 / −0,009). Cantidad: 1.",
    "2. Tolerancias generales ISO 2768-mK, salvo indicación.",
    "3. Zonas de los rodamientos MR2010ZZ (04.2): referencias A y B.",
    "4. Planos y cajeados de 0,25 de profundidad para prisioneros de punta copa:",
    "   soportes (A–A, 2 opuestos), corona (B–B, 2 a 90°), IMU (C–C, 2 a 90°).",
    "5. Orientación relativa: los planos de B–B y C–C están a 90° entre sí y",
    "   alineados con uno de los planos de A–A.",
    "6. Rugosidad y tolerancia geométrica: valores propuestos.",
], y=78)
sh.title_block("EJE BASCULANTE", "AISI 1045", "O1", "2:1", "Ra 1,6", fecha="30-11-2026")
sh.save(HERE / "O1_eje_basculante_A3")
print("ok")
