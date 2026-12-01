"""Planos normalizados (borrador) del travesano L9 y de la cartela en T L10, segun 1MTR03.

STEP MECANISMO_ELEVACION:
- L9 BARRA CONEXION BRAZOS: tubo rectangular Al 6061-T6 31,75 x 25,4 x 2, largo 147; 4 x Ø5,5 pasantes
  (atraviesan el lado de 31,75) en las caras de 25,4, a 9 de cada extremo y a +-6,25 del eje (12,5 entre si).
- L10 CARTELA T: chapa Al 6061-T6 de 3, en T: ala 60 x 25,4 y alma 32,5 x 20 (alto total 45,4);
  2 x Ø5,5 en el alma (z = 10, 12,5 entre si, hacia el travesano) y 2 x Ø5,5 en el ala (z = 32,7, 40 entre si,
  hacia el brazo: agujeros del brazo en u = 70 y 110).
"""
import math, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "SubsistemaEstructura" / "Planos" / "Normalizados"))
from plano_pucp import Sheet, THICK, THIN

NOTA_BORR = lambda sh: sh.text(25, 282, "BORRADOR — no válido para fabricación", 3.5, ha="left", va="top", color="#c00000")

# =================================================================== L9 travesano
sh = Sheet()
L, A, B, T = 147.0, 31.75, 25.4, 2.0
S = 1.0
FX, FY = 80.0, 195.0
f = lambda z, b: (FX + S * z, FY + S * b)          # vista frontal: cara de 25,4 con los agujeros
sh.line([f(0, 0), f(L, 0), f(L, B), f(0, B), f(0, 0)])
for z in (9.0, 138.0):
    for bb in (B / 2 - 6.25, B / 2 + 6.25):
        sh.circle(f(z, bb), 5.5)
        sh.centerline(f(z - 4.5, bb), f(z + 4.5, bb))
    sh.centerline(f(z, -3), f(z, B + 3))
sh.centerline(f(-3, B / 2), f(L + 3, B / 2))
TY = 140.0
t = lambda z, a: (FX + S * z, TY + S * a)          # vista superior: lado de 31,75 (agujeros de canto, ocultos)

yt = FY + B
sh.hdim(f(0, 0)[0], f(L, 0)[0], yt, yt, yt + 26, "147")
sh.hdim(f(0, 0)[0], f(9, 0)[0], yt, f(9, B / 2 + 6.25)[1] + 3, yt + 17, "9", inside=False, tx=f(0, 0)[0] - 7)
sh.hdim(f(9, 0)[0], f(138, 0)[0], f(9, B)[1] + 3, f(138, B)[1] + 3, yt + 17, "129", tx=f(60, 0)[0])
sh.vdim(FY, FY + B, f(L, 0)[0], f(L, B)[0], f(L, 0)[0] + 16, "25,4")
sh.vdim(f(0, B / 2 - 6.25)[1], f(0, B / 2 + 6.25)[1], f(138, 0)[0] + 3, f(138, 0)[0] + 3, f(L, 0)[0] + 8, "12,5")
sh.leader(f(138 + 1.9, B / 2 + 6.25 + 1.9), (f(L, 0)[0] + 24, yt + 14), "4 × Ø5,5 pasantes", ha="left", shelf=36)
# corte A-A
xa = f(138, 0)[0]
sh.section_arrows((xa + 0.0, FY + B + 3), (0, 1), (1, 0), "A", gap=5) if False else None
AX, AY = 320.0, 190.0
D2 = 2.0
a = lambda u, v: (AX + D2 * u, AY + D2 * v)
regs = [[(0, 0), (B, 0), (B, T), (0, T)], [(0, A - T), (B, A - T), (B, A), (0, A)]]
for b0, b1 in ((0, B / 2 - 6.25 - 2.75), (B / 2 - 6.25 + 2.75, B / 2 + 6.25 - 2.75), (B / 2 + 6.25 + 2.75, B)):
    pass
# paredes de 31,75 (u = 0..T y B-T..B) enteras; paredes de 25,4 (v) con los dos agujeros
regs = [[(0, T), (T, T), (T, A - T), (0, A - T)], [(B - T, T), (B, T), (B, A - T), (B - T, A - T)]]
for v0, v1 in ((0, T), (A - T, A)):
    cuts = [0, B / 2 - 6.25 - 2.75, B / 2 - 6.25 + 2.75, B / 2 + 6.25 - 2.75, B / 2 + 6.25 + 2.75, B]
    for i in range(0, 6, 2):
        regs.append([(cuts[i], v0), (cuts[i + 1], v0), (cuts[i + 1], v1), (cuts[i], v1)])
sh.hatch([[a(*p) for p in r] for r in regs], spacing=2.0)
for r in regs:
    sh.line([a(*p) for p in r + [r[0]]])
for uu in (B / 2 - 6.25, B / 2 + 6.25):
    sh.centerline(a(uu, -3), a(uu, A + 3))
sh.text(AX + D2 * B / 2, AY + D2 * A + 8, "A–A (2:1)", 5)
sh.hdim(a(0, 0)[0], a(B, 0)[0], AY, AY, AY - 9, "25,4")
sh.vdim(AY, AY + D2 * A, a(B, 0)[0], a(B, A)[0], a(B, 0)[0] + 9, "31,75")
sh.hdim(a(0, 0)[0], a(T, 0)[0], a(0, A)[1], a(T, A)[1], a(0, A)[1] + 4, "2", inside=False, tx=a(0, 0)[0] - 7)
sh.section_arrows((xa, FY - 3), (0, -1), (-1, 0), "A", gap=5)
sh.section_arrows((xa, FY + B + 3), (0, 1), (-1, 0), "A", gap=5)
sh.centerline((xa, FY - 3), (xa, FY + B + 3))
NOTA_BORR(sh)
sh.notes(["NOTAS:", "1. Tubo rectangular Al 6061-T6 de 31,75 × 25,4 × 2, cortado a 147. Cantidad: 1.",
          "2. ISO 2768-mK. Taladrar los Ø5,5 en las dos paredes de una vez (coaxiales).",
          "3. Se une a los brazos inferiores L1 y L2 con 4 cartelas L10 (tornillos M5 × 45).",
          "4. Medidas tomadas del modelo CAD (borrador). Matar filos y rebabas."], y=70)
sh.title_block("TRAVESAÑO DE LOS BRAZOS", "Al 6061-T6", "L9", "1:1", "Ra 6,3", fecha="01-12-2026", excepciones=False)
sh.save(HERE / "L9_travesano_A3")

# =================================================================== L10 cartela en T
sh = Sheet()
S = 2.0
CX, CY = 70.0, 140.0
c = lambda b, z: (CX + S * b, CY + S * z)
out = [(13.75, 0), (46.25, 0), (46.25, 20), (60, 20), (60, 45.4), (0, 45.4), (0, 20), (13.75, 20), (13.75, 0)]
sh.line([c(*p) for p in out])
HOLES = [(23.75, 10.0), (36.25, 10.0), (10.0, 32.7), (50.0, 32.7)]
for h in HOLES:
    sh.circle(c(*h), S * 5.5)
    sh.centerline(c(h[0] - 5, h[1]), c(h[0] + 5, h[1])); sh.centerline(c(h[0], h[1] - 5), c(h[0], h[1] + 5))
sh.centerline(c(30, -4), c(30, 49))
yt = c(0, 45.4)[1]
sh.hdim(c(0, 0)[0], c(60, 0)[0], yt, yt, yt + 18, "60")
sh.hdim(c(10, 0)[0], c(50, 0)[0], c(10, 35.45)[1], c(50, 35.45)[1], yt + 9, "40")
sh.hdim(c(13.75, 0)[0], c(46.25, 0)[0], CY, CY, CY - 18, "32,5")
sh.hdim(c(23.75, 0)[0], c(36.25, 0)[0], c(23.75, 7.25)[1], c(36.25, 7.25)[1], CY - 9, "12,5")
xr = c(60, 0)[0]
sh.vdim(CY, yt, xr, xr, xr + 26, "45,4")
sh.vdim(c(0, 20)[1], yt, xr, xr, xr + 17, "25,4")
sh.vdim(c(0, 20)[1], c(0, 32.7)[1], c(50, 20)[0], c(52.75, 32.7)[0], xr + 8, "12,7")
sh.vdim(CY, c(0, 10)[1], c(46.25, 0)[0], c(39, 10)[0], c(46.25, 0)[0] + 8, "10")
sh.leader(c(50 + 1.9, 32.7 + 1.9), (xr + 34, yt + 14), "4 × Ø5,5", ha="left", shelf=20)
# vista lateral (espesor)
LX = xr + 70
sh.line([(LX, CY + S * 0), (LX + S * 3, CY + S * 0), (LX + S * 3, yt), (LX, yt), (LX, CY)])
sh.hdim(LX, LX + S * 3, yt, yt, yt + 9, "3", inside=False, tx=LX - 8)
for z in (10.0, 32.7):
    sh.centerline((LX - 4, c(0, z)[1]), (LX + S * 3 + 4, c(0, z)[1]))
NOTA_BORR(sh)
sh.notes(["NOTAS:", "1. Chapa de Al 6061-T6 de 3 mm, cortada (láser o agua) y taladrada. Cantidad: 4.",
          "2. ISO 2768-mK. Aristas vivas sin cota: matar filo 0,3 × 45°.",
          "3. Ø5,5 del alma: al travesaño L9 (12,5 entre sí); Ø5,5 del ala: a los brazos (40 entre sí).",
          "4. Medidas tomadas del modelo CAD (borrador)."], y=70)
sh.title_block("CARTELA EN T", "Al 6061-T6", "L10", "2:1", "Ra 6,3", fecha="01-12-2026", excepciones=False)
sh.save(HERE / "L10_cartela_T_A3")
print("ok")
