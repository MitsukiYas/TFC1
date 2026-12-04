"""Plano de ensamble (borrador) E6: caja del sin fin del subsistema de orientacion, segun 1MTR03 (clases 1, 2, 7-8, 10).
Primer diedro (ISO-E):
- Corte A-A (2:1) por el eje del sin fin (z = -156,5, desde +z); sin fin sin cortar longitudinalmente,
  circunferencias/lineas primitivas en 04.1 (d1 = 12,5; d2 = 30), rodamientos segun ISO 8826-1.
- Corte B-B (1:1) por el eje de la corona (x = 10, desde -x), proyectado a la derecha de A-A:
  sin fin achurado en corte transversal (clase 2, p. 11) y prisionero M4 (12) visible en el cubo de la corona.
- Corte C-C (1:1) horizontal (y = 69,55, desde +y), indicado sobre A-A y proyectado directamente debajo de A-A
  (primer diedro sin giro), mostrando los tornillos autorroscantes (10, 11)."""
import math
import matplotlib.patches as mpatches
from ensamble_util import cargar, conjunto, globo, lista_partes, HERE
from plano_pucp import Sheet, THICK, THIN, CHAIN

P_base = dict(
    carcasa=dict(shape=cargar("CARCASA_WORM_GEAR_BOX_ORIENTACIÓN_1.brep"), ang=45, esp=2.5),
    tapa=dict(shape=cargar("TAPA_CARCASA_GEAR_BOX_ORIENTACIÓN_1.brep"), ang=-45, esp=2.5),
    soporte=dict(shape=cargar("SOPORTE_WORM_GEAR_BOX_ORIENTACIÓN_1.brep"), ang=-45, esp=2.5),
    corona=dict(shape=cargar("WORM_WHEEL_ORIENTACIÓN_1.brep"), ang=-45, esp=1.8),
    sinfin=dict(shape=cargar("nuevo_sinfin.brep"), corte=False),
    f688=dict(shape=cargar("RODAMIENTO_F688-2RS_1.brep"), rodamiento=True),
    mr125=dict(shape=cargar("RODAMIENTO_MR125ZZ_1.brep"), rodamiento=True),
    anillo=dict(shape=cargar("nuevo_anillo.brep"), negro=True),
    motor=dict(shape=cargar("NEMA17_17HS19-2004S1_1.brep"), corte=False),
)
for i in (3, 4, 5, 6):
    P_base[f"m3_{i}"] = dict(shape=cargar(f"SELF_TAPPING_SCREW_M3X16_{i}.brep"), corte=False)
for i in (5, 6, 7, 8):
    P_base[f"m25_{i}"] = dict(shape=cargar(f"SELF_TAPPING_SCREW_M2.5X8_{i}.brep"), corte=False)

piezas_A = list(P_base.values())
# En B-B el sin fin es cortado transversalmente -> SI se achura (clase 2, p. 11; clase 10, p. 67)
P_B = {k: dict(v) for k, v in P_base.items()}
P_B["sinfin"]["corte"] = True
P_B["sinfin"]["ang"] = 45
P_B["sinfin"]["esp"] = 1.6
piezas_B = list(P_B.values())

sh = Sheet()
AYW, AZW = 54.078, -156.5

# ---------------------------------------------------------------- corte A-A (2:1), arriba izquierda
S = 2.0
AX0, AY0 = 46.0, 134.0
def a(x, y): return (AX0 + S * (x + 11), AY0 + S * (y - 10))
conjunto(sh, piezas_A, (0, 0, 1), (1, 0, 0), lambda u, v: a(u, v), plano=((0, 0, AZW), (0, 0, 1)))
# ejes principales y lineas/circunferencias primitivas 04.1 (d1 = 12,5; d2 = 30,0)
sh.centerline(a(-14, AYW), a(93, AYW))
sh.centerline(a(10, 13), a(10, 53))
sh.centerline(a(-13, 33), a(32, 33))
sh.circle(a(10, 33), S * 30.0, THIN, CHAIN)
for sgn in (1, -1):
    sh.line([a(3.0, AYW + sgn * 6.25), a(19.0, AYW + sgn * 6.25)], THIN, CHAIN)
sh.text(a(54, 0)[0], 279.0, "A–A (2:1)", 5)

# cotas en A-A: distancia entre ejes (21,08), altura total (65,23) y largo total (101,45)
sh.vdim(a(0, 33)[1], a(0, AYW)[1], a(-11, 33)[0], a(-11, AYW)[0], a(-11, 0)[0] - 8.0, "21,08")
sh.vdim(a(0, 10)[1], a(0, 75.23)[1], a(-11, 10)[0], a(42, 75.23)[0], a(-11, 0)[0] - 18.0, "65,23")
sh.hdim(a(-11, 0)[0], a(90.45, 0)[0], a(-11, 10)[1], a(90.45, 33)[1], 116.0, "101,45")

# planos de corte indicados sobre A-A: B-B (vertical en x = 10) y C-C (horizontal en y = 69,55, mirando hacia abajo)
sh.section_arrows(a(10, 75.0), (0, 1), (1, 0), "B", gap=5.0)
sh.section_arrows(a(10, 8.0), (0, -1), (1, 0), "B", gap=5.0)
sh.section_arrows(a(-13.0, 69.55), (-1, 0), (0, -1), "C", gap=4.5)
sh.section_arrows(a(92.0, 69.55), (1, 0), (0, -1), "C", gap=4.5)

# ---------------------------------------------------------------- corte B-B (1:1), derecha de A-A (primer diedro)
S2 = 1.0
BX0, BY0 = 318.0, 186.0
def b(z, y): return (BX0 + S2 * (z + 201), BY0 + S2 * (y - 10))
conjunto(sh, piezas_B, (-1, 0, 0), (0, 0, 1), lambda u, v: b(u, v), plano=((10, 0, 0), (-1, 0, 0)))
sh.centerline(b(-204, 33), b(-128, 33))
sh.centerline(b(-204, AYW), b(-128, AYW))
# primitiva del sin fin (Ø12,5) y de la corona (y = 33 +- 15) en B-B
sh.circle(b(AZW, AYW), S2 * 12.5, THIN, CHAIN)
for sgn in (1, -1):
    sh.line([b(-162.0, 33 + sgn * 15.0), b(-151.0, 33 + sgn * 15.0)], THIN, CHAIN)
# prisionero punta copa M4 x 3 (item 12) montado sin cortar en el cubo de la corona (z = -165,5; y = 38..40,8)
z_pr = -165.5
sh.ax.add_patch(mpatches.Rectangle(b(z_pr - 2.0, 38.0), 4.0, 2.7, fc="white", ec="k", lw=THICK, zorder=4))
sh.line([b(z_pr - 1.55, 38.0), b(z_pr - 1.55, 40.7)], THIN)
sh.line([b(z_pr + 1.55, 38.0), b(z_pr + 1.55, 40.7)], THIN)
sh.centerline(b(z_pr, 36.5), b(z_pr, 42.5))
sh.text(b(-166, 0)[0], 273.0, "B–B (1:1)", 5)
# plano de corte A-A en B-B (mira hacia la izquierda -> A-A a la izquierda, primer diedro)
sh.section_arrows(b(AZW, 77.5), (0, 1), (-1, 0), "A", gap=5.0)
sh.section_arrows(b(AZW, 7.0), (0, -1), (-1, 0), "A", gap=5.0)
# cota envolvente de profundidad total (70) bien debajo de la letra A
sh.hdim(b(-201, 0)[0], b(-131, 0)[0], b(-201, 18)[1], b(-131, 10)[1], 162.0, "70")

# ---------------------------------------------------------------- corte C-C (1:1), directamente debajo de A-A (primer diedro)
CX0, CY0 = 46.0, 20.0
def c(x, w): return (CX0 + (x + 11), CY0 + (w - 131))
conjunto(sh, piezas_A, (0, 1, 0), (1, 0, 0), lambda u, v: c(u, v), plano=((0, 69.55, 0), (0, 1, 0)))
sh.centerline(c(-14, 156.5), c(93, 156.5))
sh.text(c(32, 0)[0], c(0, 201)[1] + 7.0, "C–C (1:1)", 5)

# ---------------------------------------------------------------- globos ISO 6433 (alineados, inclinados, sin colisiones)
yt = 274.5
globo(sh, a(-7.0, 57.5), (38, yt), 6)
globo(sh, a(11.0, 56.5), (68, yt), 4)
globo(sh, a(35.5, 59.5), (108, yt), 7)
globo(sh, a(38.4, 61.1), (128, yt), 8, end="arrow")
globo(sh, a(40.0, 68.5), (148, yt), 3)
globo(sh, a(70.0, 62.0), (176, yt), 9)

yb = 125.0
globo(sh, a(-5.0, 15.0), (52, yb), 1)
globo(sh, a(18.0, 25.0), (112, yb), 5)

# en B-B: tapa (2) y prisionero M4 (12) alineados verticalmente a la izquierda
globo(sh, b(-199.5, 42.0), (298, 232), 2)
globo(sh, b(z_pr, 40.2), (298, 256), 12, end="arrow")

# en C-C: tornillos autorroscantes (11 y 10) alineados horizontalmente arriba sin chocar con el titulo
globo(sh, c(-7.0, 165.0), (34, 88), 11)
globo(sh, c(35.0, 172.0), (122, 88), 10)

# ---------------------------------------------------------------- lista de partes (180 mm exact, ISO 7573)
y_bom = lista_partes(sh, [
    ["1", "1", "CARCASA DE LA CAJA DEL SIN FIN", "ABS impreso", "VER PLANO O7"],
    ["2", "1", "TAPA DE LA CARCASA", "ABS impreso", "VER PLANO O8"],
    ["3", "1", "SOPORTE DEL MOTOR", "ABS impreso", "VER PLANO O9"],
    ["4", "1", "TORNILLO SIN FIN", "AISI 1045 · m = 1 · z₁ = 1", "VER PLANO O2"],
    ["5", "1", "CORONA", "SAE 660 · m = 1 · z = 30", "VER PLANO O3"],
    ["6", "1", "RODAMIENTO", "MR125ZZ · 5 × 12 × 4", "apoyo libre"],
    ["7", "1", "RODAMIENTO CON PESTAÑA", "F688-2RS · 8 × 16 × 5", "apoyo fijo"],
    ["8", "1", "ANILLO DE RETENCIÓN", "DIN 471 – 8 × 0,8", ""],
    ["9", "1", "MOTOR PASO A PASO", "NEMA 17 · 17HS16-2004S1", "STEPPERONLINE"],
    ["10", "4", "TORNILLO AUTORROSCANTE", "ISO 1478 – ST2,9 × 16 – A2-70", "motor–soporte–carcasa"],
    ["11", "4", "TORNILLO AUTORROSCANTE", "ISO 1478 – ST2,2 × 8 – A2-70", "tapa–carcasa"],
    ["12", "2", "PRISIONERO PUNTA COPA", "ISO 4029 – M4 × 3 – A2-70", "corona–eje"],
])

sh.notes([
    "NOTAS:",
    "1. Subconjunto del mecanismo de",
    "   orientación (ver plano E5).",
    "2. El eje basculante no pertenece",
    "   a este subconjunto (ver E5).",
], x=156, y=104)

sh.text(408, y_bom + 2.5, "BORRADOR — no válido para fabricación", 3.5, ha="right", va="bottom", color="#c00000")
sh.title_block("CAJA DEL SIN FIN (ENSAMBLE)", "—", "E6", "2:1", "—", fecha="30-11-2026", excepciones=False)
sh.save(HERE / "E6_caja_sinfin_A3")
print("ok E6")
