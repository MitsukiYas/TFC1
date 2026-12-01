"""Plano normalizado (borrador) del acoplador en U L8 (chapa plegada, clase 5), segun 1MTR03.

STEP MECANISMO_ELEVACION (ACOPLADOR BLOQUE ORIENTACION): chapa Al 5052-H32 de 3, U invertida de
222 (exterior) x 213 de alto x 34 de ancho; dobleces de 90 grados con R3 interior (R6 exterior).
Coordenadas: Z a lo ancho (0..222), Y vertical (0 = extremo de las alas, 213 = cara superior del alma),
X en el espesor de la pieza (0..34).
- Alas: 2 x Ø8 por ala (pivotes del acoplador) en X = 17, Y = 20 y 170 (150 entre ejes, 43 al alma).
- Alma: 4 x Ø5,5 en X = 7 / 27 y Z = 111,34 / 131,34 (fijacion de la viga 2040 de orientacion).
Desarrollo de referencia (*) con K = 0,33: BA = pi/2 (3 + 0,33*3) = 6,27; L = 2*207 + 210 + 2*6,27 = 636,5.
"""
import math, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "SubsistemaEstructura" / "Planos" / "Normalizados"))
from plano_pucp import Sheet, THICK, THIN

W, Hh, D, T, RI = 222.0, 213.0, 34.0, 3.0, 3.0
RO = RI + T
HA = ((17.0, 20.0), (17.0, 170.0))                       # (X, Y) agujeros de cada ala
HB = [(x, z) for x in (7.0, 27.0) for z in (111.34, 131.34)]
S = 0.5
sh = Sheet()
# ---------------------------------------------------------------- vista frontal (perfil en U)
FX, FY = 55.0, 146.0
f = lambda z, y: (FX + S * z, FY + S * y)
def arc(c, r, a0, a1, n=12):
    return [(c[0] + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), c[1] + r * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]
outer = [(0, 0), (0, Hh - RO)] + arc((RO, Hh - RO), RO, 180, 90) + arc((W - RO, Hh - RO), RO, 90, 0) + [(W, 0)]
inner = [(T, 0), (T, Hh - RO)] + arc((RO, Hh - RO), RI, 180, 90) + arc((W - RO, Hh - RO), RI, 90, 0) + [(W - T, 0)]
sh.line([f(*p) for p in outer]); sh.line([f(*p) for p in inner])
sh.line([f(0, 0), f(T, 0)]); sh.line([f(W - T, 0), f(W, 0)])
for y in (20.0, 170.0):
    sh.centerline(f(-4, y), f(T + 4, y)); sh.centerline(f(W - T - 4, y), f(W + 4, y))
sh.centerline(f(W / 2, -4), f(W / 2, Hh + 4))
# ---------------------------------------------------------------- vista lateral izquierda (a la derecha): ala
LX = 200.0
l = lambda x, y: (LX + S * x, FY + S * y)
sh.line([l(0, 0), l(D, 0), l(D, Hh), l(0, Hh), l(0, 0)])
sh.line([l(0, Hh - RO), l(D, Hh - RO)], THIN)             # tangencia del doblez
for x, y in HA:
    sh.circle(l(x, y), S * 8.0)
    sh.centerline(l(x - 6, y), l(x + 6, y)); sh.centerline(l(x, y - 6), l(x, y + 6))
# ---------------------------------------------------------------- vista superior (debajo): alma
TY = 103.0
t = lambda z, x: (FX + S * z, TY + S * (D - x))
sh.line([t(0, 0), t(W, 0), t(W, D), t(0, D), t(0, 0)])
for z in (RO, W - RO):
    sh.line([t(z, 0), t(z, D)], THIN)
for x, z in HB:
    sh.circle(t(z, x), S * 5.5)
    sh.centerline(t(z - 5, x), t(z + 5, x)); sh.centerline(t(z, x - 5), t(z, x + 5))
# ---------------------------------------------------------------- cotas
yt = f(0, Hh)[1]
sh.hdim(f(0, 0)[0], f(W, 0)[0], yt, yt, yt + 14, "222")
sh.hdim(f(T, 0)[0], f(W - T, 0)[0], f(T, 100)[1], f(W - T, 100)[1], f(0, 100)[1], "(216)")
sh.vdim(f(0, 0)[1], f(0, Hh)[1], f(0, 0)[0], f(0, Hh)[0], f(0, 0)[0] - 10, "213")
sh.vdim(f(0, Hh - T)[1], f(0, Hh)[1], f(W, Hh - T)[0], f(W, Hh)[0], f(W, 0)[0] + 8, "3", inside=False)
q = arc((W - RO, Hh - RO), RI, 45, 45, 1)[0]
sh.leader(f(*q), (f(W, 0)[0] - 30, yt - 30), "R3 int. (2×)", shelf=24)
xr = l(D, 0)[0]
sh.vdim(l(0, 170)[1], l(0, Hh)[1], l(D, 170)[0] + 3, l(D, Hh)[0], xr + 8, "43")
sh.vdim(l(0, 20)[1], l(0, 170)[1], l(D, 20)[0] + 3, l(D, 170)[0] + 3, xr + 8, "150")
sh.vdim(l(0, 0)[1], l(0, 20)[1], l(D, 0)[0], l(D, 20)[0] + 3, xr + 8, "(20)", inside=False, ty=l(0, 10)[1])
sh.hdim(l(0, 0)[0], l(D, 0)[0], l(0, Hh)[1], l(D, Hh)[1], yt + 6, "34")
sh.hdim(l(0, 0)[0], l(17, 0)[0], l(0, Hh)[1], l(17, 170)[1] + 3, yt + 14, "17")
sh.leader(l(17 + 2.8, 170 + 2.8), (xr + 26, l(0, 190)[1]), "4 × Ø8 (2 por ala)", ha="left", shelf=36)
sh.hdim(t(0, 0)[0], t(111.34, 0)[0], t(0, 0)[1], t(111.34, 7)[1] + 2, TY - 9, "111,34")
sh.hdim(t(111.34, 0)[0], t(131.34, 0)[0], t(111.34, 7)[1] + 2, t(131.34, 7)[1] + 2, TY - 9, "20")
sh.vdim(t(0, 7)[1], t(0, 27)[1], t(131.34, 7)[0] + 2, t(131.34, 27)[0] + 2, t(W, 0)[0] + 8, "20")
sh.vdim(t(0, 0)[1], t(0, 7)[1], t(W, 0)[0], t(131.34, 7)[0] + 2, t(W, 0)[0] + 16, "7", inside=False, ty=t(0, 0)[1] - 9)
sh.leader(t(131.34 + 2, 27 + 2), (t(W, 0)[0] + 28, TY + 30), "4 × Ø5,5", ha="left", shelf=20)
sh.text(t(W, 0)[0] + 28, TY + 25, "(viga 2040 de orientación)", 2.5, ha="left")
# ---------------------------------------------------------------- desarrollo (1:4)
BA = math.pi / 2 * (RI + 0.33 * T)
A = Hh - RO
LF = 2 * A + (W - 2 * RO) + 2 * BA
E = 0.25
DX, DY = 244.0, 112.0
g = lambda s, x: (DX + E * s, DY + E * x)
sh.line([g(0, 0), g(LF, 0), g(LF, D), g(0, D), g(0, 0)])
for sb in (A + BA / 2, LF - A - BA / 2):
    sh.line([g(sb, -2), g(sb, D + 2)], THIN)
for s_ in (20, 170, LF - 20, LF - 170):
    sh.circle(g(s_, 17), E * 8.0, THIN)
for x, z in HB:
    sh.circle(g(A + BA + (z - RO), x), E * 5.5, THIN)
sh.text(DX + E * LF / 2, g(0, D)[1] + 5, "DESARROLLO (1:4)", 3.5)
sh.hdim(g(0, 0)[0], g(LF, 0)[0], DY, DY, DY - 7, "(636,5)*")
sh.hdim(g(0, 0)[0], g(A + BA / 2, 0)[0], DY, DY, DY - 14, "(210,1)*")
sh.vdim(g(0, 0)[1], g(0, D)[1], g(LF, 0)[0], g(LF, D)[0], g(LF, 0)[0] + 7, "34")

sh.text(25, 282, "BORRADOR — no válido para fabricación", 3.5, ha="left", va="top", color="#c00000")
sh.notes(["NOTAS:",
          "1. Chapa de Al 5052-H32 de 3 mm plegada en U. Cantidad: 1.",
          "2. ISO 2768-mK. Taladrar los 4 Ø8 de las alas juntos (coaxiales; 150 ± 0,1 entre ejes).",
          "3. Dobleces 90° R3 int., ambos al mismo lado; tangencias en línea fina (01.1).",
          "4. * Desarrollo de referencia con K = 0,33 (BA = 6,27); ajustar al factor K del taller.",
          "5. Ancho interior (216) según CAD; el .tex usa w = 212: unificar."], y=70, x=25)
sh.title_block("ACOPLADOR EN U", "Al 5052-H32", "L8", "1:2", "Ra 6,3", fecha="01-12-2026", excepciones=False)
sh.save(HERE / "L8_acoplador_U_A3")
print("ok")
