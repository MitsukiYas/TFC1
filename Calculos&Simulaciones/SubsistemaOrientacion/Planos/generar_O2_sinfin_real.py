"""Plano normalizado (borrador) del tornillo sin fin O2 del subsistema de orientacion, segun 1MTR03.

Geometria: STEP del ensamble (opcion c, union deslizante en D) con las correcciones acordadas:
x de la pieza desde el extremo libre (x_ensamble = x - 8,5).
- Munon libre Ø5 k5 (MR125ZZ): 0 - 8,0; tramo Ø10: 8,0 - 12,0; filetes: 12,0 - 27,0
  (m = 1, Z1 = 1, da 14,5, d 12,5, df 10, helice a derecha, gamma = 4,574 grados);
  tramo Ø10: 27,0 - 41,45 (hombro del F688-2RS); asiento Ø8 k5: 41,45 - 46,45;
  ranura DIN 471-8 (Ø7,6 x 0,9): 46,45 - 47,35; extremo: 48,45.
- Agujero Ø5 F7 desde el extremo hasta x = 26,0 (prof. 22,45); plano en D a 4,6 desde
  x = 26,0 hasta x = 41,0; redondo de 41,0 al extremo (el plano del eje del motor mide 15 mm).
Variante con representacion real de los filetes (clase 10, p. 65, fig. 2). Original: cabeza gruesa, primitiva en cadena, sentido de la helice con dos
lineas finas; cuadro DATOS. Ejes sin corte longitudinal (clase 2): corte local en el extremo.
"""
import math, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "SubsistemaEstructura" / "Planos" / "Normalizados"))
from plano_pucp import Sheet, THICK, THIN, CHAIN

S = 5.0
MX, MY = 45.0, 205.0
sh = Sheet()
m = lambda x, r: (MX + S * x, MY + S * r)
L = 48.45
XT0, XT1 = 12.0, 27.0            # filetes
XS = 41.45                       # hombro (cara del aro interior del F688)
XG0, XG1 = 46.45, 47.35          # ranura DIN 471-8
XB, XD = 26.0, 41.0              # fondo del agujero y fin del plano en D
def wavy(p0, p1, amp=0.18, n=60, waves=2.5):
    dx, dr = p1[0] - p0[0], p1[1] - p0[1]; Lw = math.hypot(dx, dr); nx, nr = -dr / Lw, dx / Lw
    return [(p0[0] + dx * t + nx * amp * math.sin(2 * math.pi * waves * t),
             p0[1] + dr * t + nr * amp * math.sin(2 * math.pi * waves * t)) for t in [i / n for i in range(n + 1)]]

# ---------------------------------------------------------------- contorno exterior
prof = [(0, 2.0), (0.5, 2.5), (8.0, 2.5), (8.0, 5.0), (XS, 5.0), (XS, 4.0), (XG0, 4.0), (XG0, 3.8),
        (XG1, 3.8), (XG1, 4.0), (L - 0.5, 4.0), (L, 3.5)]
XC = 25.0                                     # limite del corte local (mitad superior)
top_view = [p for p in prof if p[0] <= XC] + [(XC, 5.0)]
def sin_filetes(pts):  # el Ø10 queda oculto detras de los filetes entre XT0 y XT1
    a = [q for q in pts if q[0] <= XT0 - 1e-9] + [(XT0, pts[0][1] / abs(pts[0][1]) * 5.0)]
    b = [(XT1, pts[0][1] / abs(pts[0][1]) * 5.0)] + [q for q in pts if q[0] >= XT1 + 1e-9]
    return a, b
for part in sin_filetes(top_view):
    sh.line([m(*q) for q in part])
for part in sin_filetes([(x, -r) for x, r in prof]):
    sh.line([m(*q) for q in part])
sh.line([m(0, -2.0), m(0, 2.0)]); sh.line([m(L, -3.5), m(L, 0)])
sh.line([m(0.5, -2.5), m(0.5, 2.5)], THIN)                         # arista del chaflan
for x, r in ((8.0, 5.0),):
    sh.line([m(x, -r), m(x, r)])
sh.line([m(XS, -5.0), m(XS, -4.0)])
sh.line([m(XG0, -4.0), m(XG0, -3.8)]); sh.line([m(XG1, -4.0), m(XG1, -3.8)])
sh.line([m(L - 0.5, -4.0), m(L - 0.5, 0)], THIN)
# filetes en representacion real (clase 10, p. 65, fig. 2): perfil axial trapecial (alfa = 20 grados)
# en los contornos superior e inferior (el inferior desfasado p/2) y aristas de cresta y fondo de la helice.
PX = math.pi                                    # paso axial
TG = math.tan(math.radians(20))
HC = PX / 4 - 1.0 * TG                          # semiancho de la cresta (addendum 1)
HR = PX / 4 - 1.25 * TG                         # semiancho del hueco en el fondo (dedendum 1,25)
X0C = 13.2                                      # centro de una cresta en el contorno superior
def perfil(x, fase):
    """Radio del perfil axial en x (cresta 7,25, fondo 5,0)."""
    u = (x - X0C - fase) % PX
    u = min(u, PX - u)                           # distancia al centro de cresta
    if u <= HC: return 7.25
    if u >= PX / 2 - HR: return 5.0
    return 7.25 - (u - HC) / TG
def contorno(sgn, fase):
    xs = [XT0 + 15.0 * i / 1500 for i in range(1501)]
    return [m(x, sgn * perfil(x, fase)) for x in xs]
sh.line(contorno(1, 0.0)); sh.line(contorno(-1, PX / 2))
for s_ in (1, -1):
    sh.line([m(XT0, s_ * 5.0), m(XT0, s_ * perfil(XT0, 0.0 if s_ > 0 else PX / 2))])
    sh.line([m(XT1, s_ * 5.0), m(XT1, s_ * perfil(XT1, 0.0 if s_ > 0 else PX / 2))])
def clip_line(xa, ya, xb, yb):
    """Recorta el segmento al tramo de filetes XT0..XT1."""
    t0, t1 = 0.0, 1.0
    for xlim, sgn in ((XT0, 1), (XT1, -1)):
        if xb == xa: continue
        t = (xlim - xa) / (xb - xa)
        if sgn * (xb - xa) > 0: t0 = max(t0, t)
        else: t1 = min(t1, t)
    if t1 <= t0: return None
    return [(xa + (xb - xa) * t, ya + (yb - ya) * t) for t in (t0, t1)]
# aristas visibles de la helice (a derecha): de la arista superior en x a la inferior en x + p/2
for k in range(-2, 8):
    xc = X0C + k * PX
    for xa, r in ((xc - HC, 7.25), (xc + HC, 7.25), (xc + PX / 2 - HR, 5.0), (xc + PX / 2 + HR, 5.0)):
        seg = clip_line(xa, r, xa + PX / 2, -r)
        if seg:
            (xa_, ya_), (xb_, yb_) = seg
            ts = {0.0, 1.0}
            if xb_ != xa_ and 0 < (XC - xa_) / (xb_ - xa_) < 1: ts.add((XC - xa_) / (xb_ - xa_))
            if yb_ != ya_ and 0 < -ya_ / (yb_ - ya_) < 1: ts.add(-ya_ / (yb_ - ya_))
            ts = sorted(ts)
            for t0_, t1_ in zip(ts, ts[1:]):
                tm = (t0_ + t1_) / 2
                xm, ym = xa_ + (xb_ - xa_) * tm, ya_ + (yb_ - ya_) * tm
                if xm > XC and ym > 0:
                    continue                        # zona del corte local
                pts_ = [(xa_ + (xb_ - xa_) * t, ya_ + (yb_ - ya_) * t) for t in (t0_, t1_)]
                sh.line([m(*q) for q in pts_], THICK if r > 6 else THIN)
# linea primitiva (cadena fina), como en la representacion detallada de la clase
for s_ in (1, -1):
    sh.line([m(XT0 - 0.6, s_ * 6.25), m(XT1 + 0.6, s_ * 6.25)], THIN, CHAIN)
sh.centerline(m(-2, 0), m(L + 2, 0))

# ---------------------------------------------------------------- corte local del extremo (mitad superior)
wv = wavy((XC, 0.0), (XC, perfil(XC, 0.0)), waves=2)
outer = [(XC + 2.0 * i / 40, perfil(XC + 2.0 * i / 40, 0.0)) for i in range(41)] + [(XT1, 5.0), (XS, 5.0), (XS, 4.0), (XG0, 4.0), (XG0, 3.8), (XG1, 3.8), (XG1, 4.0), (L - 0.5, 4.0), (L, 3.5)]
bore = [(L, 2.5), (XD, 2.5), (XD, 2.3), (XB, 2.3), (XB, 0.0)]       # plano en D a 2,3 (4,6 - 2,3)
reg = outer + bore + [(XC, 0.0)]
sh.hatch([[m(*p) for p in reg]])
sh.line([m(*p) for p in outer])
sh.line([m(*p) for p in bore])
sh.line([m(*p) for p in wv], THIN)
sh.line([m(XC, 5.0), m(XC + 0.01, 5.0)])
# arista de la entrada del agujero (chaflan 0,3)
sh.line([m(L, 3.5), m(L, 2.8), m(L - 0.3, 2.5)])

# ---------------------------------------------------------------- cotas de longitud
yb = MY - S * 7.25 - 12
chain = [(0, 8.0, "8"), (8.0, XT0, "4"), (XT0, XT1, "15"), (XT1, XS, "14,45"), (XS, XG0, "5")]
for a, b_, s in chain:
    ra_ = dict(prof).get(a, 5.0)
    sh.hdim(m(a, 0)[0], m(b_, 0)[0], m(a, -2.5 if a == 0 else -5)[1], m(b_, -5)[1], yb, s)
sh.hdim(m(0, 0)[0], m(L, 0)[0], m(0, -2)[1], m(L, -3.5)[1], yb - 10, "48,45")
yt = MY + S * 7.25 + 10
sh.hdim(m(XB, 0)[0], m(L, 0)[0], m(XB, 2.3)[1], m(L, 3.5)[1], yt + 9, "22,45")
sh.hdim(m(XD, 0)[0], m(L, 0)[0], m(XD, 5)[1], m(L, 3.5)[1], yt, "7,45")
# diametros
def dia(x, r, s, xt=None):
    xd = m(x, 0)[0]
    sh.line([(xd, m(0, -r)[1]), (xd, m(0, r)[1])], THIN)
    sh.arrow((xd, m(0, -r)[1]), (0, -1)); sh.arrow((xd, m(0, r)[1]), (0, 1))
    sh.text(xd - 0.8, MY, s, rot=90, ha="right", va="center")
dia(4.0, 2.5, "Ø5 k5")
dia(9.0, 5.0, "Ø10")
sh.vdim(m(0, -7.25)[1], m(0, 7.25)[1], m(XT0, 0)[0], m(XT0, 0)[0], m(10.4, 0)[0], "Ø14,5")
sh.vdim(m(0, -6.25)[1], m(0, 6.25)[1], m(XT0 - 0.6, 0)[0], m(XT0 - 0.6, 0)[0], m(11.5, 0)[0], "Ø12,5")
dia(XS + 2.5, 4.0, "Ø8 k5")
# chaflanes
sh.leader(m(0.25, -2.25), (MX - 4, MY - 30), "0,5 × 45°", shelf=20)
sh.leader(m(L - 0.25, -3.75), (m(L, 0)[0] + 6, MY - 46), "0,5 × 45° (2×)", ha="left", shelf=28)
# detalle B (ranura) y seccion A-A
sh.circle(m(XG0 + 0.5, 3.9), 2 * 9, THIN)
sh.text(m(XG0 + 0.5, 0)[0] + 9, m(0, 3.9)[1] + 6, "B", 5, ha="left")
xa = m(33.0, 0)[0]
sh.centerline((xa, MY - S * 5 - 4), (xa, MY + S * 5 + 4))
sh.section_arrows((xa, MY + S * 5 + 4), (0, 1), (1, 0), "A")
sh.section_arrows((xa, MY - S * 5 - 4), (0, -1), (1, 0), "A")
# rugosidades
sh.ra(m(5.5, 2.5)[0], m(5.5, 2.5)[1], "Ra 0,8")
q0 = m(43.0, -4.0); kn = (q0[0] - 8, MY - 40)
sh.line([q0, kn, (kn[0] - 22, kn[1])], THIN); sh.arrow(q0, (q0[0] - kn[0], q0[1] - kn[1]))
sh.ra(kn[0] - 18, kn[1], "Ra 0,8")
sh.leader(m(X0C + 2 * PX, 7.25), (m(20.5, 0)[0] + 2, yt + 18), "flancos Ra 0,8", ha="left", shelf=26)
# referencias y tolerancias geometricas
sh.datum(m(4.0, -2.5), (0, -1), "A")
sh.datum(m(XS + 2.5, -4.0), (0, -1), "B")             # alineada con la cota Ø8 k5 -> eje
x_end = sh.frame_gdt(m(13.0, 0)[0] - 52, yt + 24, ["↗", "0,02", "A-B"])
sh.line([(x_end, yt + 27.5), (m(X0C + PX, 7.25)[0], yt + 27.5), m(X0C + PX, 7.25)], THIN)
sh.arrow(m(X0C + PX, 7.25), (0, -1))
p_face = m(XS, -4.6)
sh.line([p_face, (m(L, 0)[0] + 18, p_face[1])], THIN)
sh.arrow(p_face, (-1, 0))
sh.frame_gdt(m(L, 0)[0] + 18, p_face[1] - 3.5, ["↗", "0,01", "A-B"])

# ---------------------------------------------------------------- seccion A-A (D)
AX, AY_ = 358.0, 205.0
c = lambda u, v: (AX + S * u, AY_ + S * v)
th = lambda r, a0, a1, n=120: [(r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), r * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]
ring = th(5.0, 0, 360)
ad = math.degrees(math.acos(2.3 / 2.5))
dhole = th(2.5, 90 + ad, 450 - ad) + [(2.5 * math.cos(math.radians(90 - ad)), 2.3)]
dhole = dhole[::-1]
sh.hatch([[c(*p) for p in ring], [c(*p) for p in dhole]])
sh.line([c(*p) for p in ring]); sh.line([c(*p) for p in dhole + [dhole[0]]])
sh.centerline(c(-6.5, 0), c(6.5, 0)); sh.centerline(c(0, -6.5), c(0, 6.5))
sh.text(AX, AY_ + S * 5 + 10, "A–A", 5)
sh.vdim(c(0, -2.5)[1], c(0, 2.3)[1], c(0, -2.5)[0], c(1.0, 2.3)[0], AX + S * 5 + 12, "4,6 +0,05/0")
p = c(2.5 * math.cos(math.radians(-130)), 2.5 * math.sin(math.radians(-130)))
p = c(2.5 * math.cos(math.radians(150)), 2.5 * math.sin(math.radians(150)))
p = c(2.5 * math.cos(math.radians(-60)), 2.5 * math.sin(math.radians(-60)))
sh.leader(p, (AX + 14, AY_ - 38), "Ø5 F7", ha="left", shelf=16)
sh.ra(AX + 14 + 18, AY_ - 38, "Ra 1,6")

# ---------------------------------------------------------------- detalle B (10:1)
D10 = 10.0
BX0, BY0 = 205.0, 92.0
d = lambda x, r: (BX0 + D10 * (x - 44.6), BY0 + D10 * (r - 2.5))
outer_b = [(44.6, 4.0), (XG0, 4.0), (XG0, 3.8), (XG1, 3.8), (XG1, 4.0), (L - 0.5, 4.0), (L, 3.5), (L, 2.8), (L - 0.3, 2.5)]
w1 = wavy((44.6, 2.5), (44.6, 4.0), waves=1.5)
regb = outer_b + [(44.6, 2.5)]
sh.hatch([[d(*p) for p in regb]], spacing=2.5)
sh.line([d(*p) for p in outer_b]); sh.line([d(44.6, 2.5), d(L - 0.3, 2.5)]); sh.line([d(*p) for p in w1], THIN)
sh.text(d(46.5, 0)[0], d(0, 4.0)[1] + 16, "B (10:1)", 5)
sh.hdim(d(XG0, 0)[0], d(XG1, 0)[0], d(XG0, 4.0)[1], d(XG1, 4.0)[1], d(0, 4.0)[1] + 6, "0,9", inside=False,
        tx=d(XG0, 0)[0] - 7)
sh.hdim(d(XG1, 0)[0], d(L, 0)[0], d(XG1, 4.0)[1], d(L, 3.5)[1], d(0, 4.0)[1] + 6, "1,1", tx=d(XG1 + 0.55, 0)[0])
sh.leader(d(XG0 + 0.45, 3.8), (d(XG0, 0)[0] - 4, BY0 - 9), "Ø7,6 (DIN 471-8)", shelf=34)

# ---------------------------------------------------------------- cuadro DATOS
TX, TY = 288.0, 72.0
rows = [("DATOS", ""), ("módulo axial", "mₓ = 1"), ("nº de entradas", "z₁ = 1"), ("módulo normal", "mₙ = 0,997"), ("ángulo de avance", "γ = 4,574°"), ("ángulo de hélice", "β = 85,426°"),
        ("sentido de la hélice", "der."), ("paso axial", "pₓ = 3,1416"), ("ángulo de presión", "αₙ = 20°"),
        ("corona (plano O3)", "z₂ = 30"), ("distancia entre ejes", "a = 21,08")]
rh = 6.0
for i, (k, v) in enumerate(rows[::-1]):
    y0 = TY + i * rh
    sh.line([(TX, y0), (TX + 117, y0), (TX + 117, y0 + rh), (TX, y0 + rh), (TX, y0)], THIN)
    if k == "DATOS":
        sh.text(TX + 58.5, y0 + rh / 2, k, 3.5, va="center")
    else:
        sh.line([(TX + 70, y0), (TX + 70, y0 + rh)], THIN)
        sh.text(TX + 2, y0 + rh / 2, k, 2.5, ha="left", va="center")
        sh.text(TX + 93.5, y0 + rh / 2, v, 2.5, va="center")

sh.text(405, 282, "BORRADOR — no válido para fabricación", 3.5, ha="right", va="top", color="#c00000")
sh.notes([
    "NOTAS:",
    "1. Acero AISI 1045 sin tratamiento térmico; flancos pulidos. Cantidad: 1.",
    "2. Tolerancias generales ISO 2768-mK, salvo indicación.",
    "3. ISO 286: Ø5 k5 = +0,006 / +0,001; Ø8 k5 = +0,007 / +0,001; Ø5 F7 = +0,022 / +0,010.",
    "4. Agujero en D desde el fondo hasta 7,45 del extremo; el resto, Ø5 F7 redondo.",
    "   Fondo plano. Plano en D por electroerosión o mortajado.",
    "5. Ranura para anillo de retención DIN 471-8 (d2 = 7,6; m = 0,9; tolerancias s/ DIN 471).",
    "6. Referencias A (MR125ZZ) y B (F688-2RS): asientos de los rodamientos.",
    "7. Ajustes, rugosidades y tolerancias geométricas: valores propuestos.",
    "8. Aristas sin cota: matar filo 0,3 × 45°.",
], y=135)
sh.title_block("TORNILLO SIN FIN", "AISI 1045", "O2", "5:1", "Ra 3,2", fecha="30-11-2026")
sh.save(HERE / "O2_tornillo_sinfin_real_A3")
print("ok")
