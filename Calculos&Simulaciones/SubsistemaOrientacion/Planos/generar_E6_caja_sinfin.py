"""Plano de ensamble (borrador) E6: caja del sin fin del subsistema de orientacion, segun 1MTR03 (clase 7-8).
Modelos: STEP del ensamble (opcion c) separado por piezas; sin fin y anillo del modelo corregido.
Corte A-A por el eje del sin fin (plano z = -156,5, desde +z) a 2:1 y corte B-B por el eje de la corona
(plano x = 10) a 1:1. El sin fin, los tornillos y los prisioneros no se cortan longitudinalmente."""
import math
from ensamble_util import cargar, conjunto, globo, globos_apilados, lista_partes, HERE
from plano_pucp import Sheet, THICK, THIN

P = dict(
    carcasa=dict(shape=cargar("CARCASA_WORM_GEAR_BOX_ORIENTACIÓN_1.brep"), ang=45, esp=2.5),
    tapa=dict(shape=cargar("TAPA_CARCASA_GEAR_BOX_ORIENTACIÓN_1.brep"), ang=-45, esp=2.5),
    soporte=dict(shape=cargar("SOPORTE_WORM_GEAR_BOX_ORIENTACIÓN_1.brep"), ang=-45, esp=2.5),
    corona=dict(shape=cargar("WORM_WHEEL_ORIENTACIÓN_1.brep"), ang=-45, esp=1.5),
    sinfin=dict(shape=cargar("nuevo_sinfin.brep"), corte=False),
    f688=dict(shape=cargar("RODAMIENTO_F688-2RS_1.brep"), ang=45, esp=1.0),
    mr125=dict(shape=cargar("RODAMIENTO_MR125ZZ_1.brep"), ang=-45, esp=1.0),
    anillo=dict(shape=cargar("nuevo_anillo.brep"), negro=True),
    motor=dict(shape=cargar("NEMA17_17HS19-2004S1_1.brep"), corte=False),
)
for i in (3, 4, 5, 6):
    P[f"m3_{i}"] = dict(shape=cargar(f"SELF_TAPPING_SCREW_M3X16_{i}.brep"), corte=False)
for i in (5, 6, 7, 8):
    P[f"m25_{i}"] = dict(shape=cargar(f"SELF_TAPPING_SCREW_M2.5X8_{i}.brep"), corte=False)
piezas = list(P.values())

sh = Sheet()
AYW, AZW = 54.078, -156.5
S = 2.0
AX0, AY0 = 27.0, 140.0
def a(x, y): return (AX0 + S * (x + 11), AY0 + S * (y - 10))
conjunto(sh, piezas, (0, 0, 1), (1, 0, 0), lambda u, v: a(u, v), plano=((0, 0, AZW), (0, 0, 1)))
sh.centerline(a(-14, AYW), a(86, AYW)); sh.centerline(a(10, 13), a(10, 53)); sh.centerline(a(-12, 33), a(32, 33))
sh.text(150, 122, "A–A (2:1)", 5)

S2 = 1.0
BX0, BY0 = 305.0, 192.0
def b(z, y): return (BX0 + S2 * (z + 201), BY0 + S2 * (y - 10))
conjunto(sh, piezas, (-1, 0, 0), (0, 0, 1), lambda u, v: b(u, v), plano=((10, 0, 0), (-1, 0, 0)))
sh.centerline(b(-204, 33), b(-128, 33)); sh.centerline(b(-204, AYW), b(-128, AYW))
sh.text(b(-201, 0)[0] - 6, 279, "B–B (1:1)", 5, ha="left")
CX0, CY0 = 40.0, 30.0
def c(x, w): return (CX0 + (x + 11), CY0 + (w - 131))
conjunto(sh, piezas, (0, 1, 0), (1, 0, 0), lambda u, v: c(u, v), plano=((0, 69.55, 0), (0, 1, 0)))
sh.centerline(c(-14, 156.5), c(86, 156.5))
sh.text(c(-11, 0)[0], c(0, 203)[1] + 4, "C–C (1:1)", 5, ha="left")
from ensamble_util import lista_partes
from plano_pucp import THIN as _T
# planos de corte
sh.section_arrows(a(10, 75.8), (0, 1), (1, 0), "B", gap=5); sh.section_arrows(a(10, 8.5), (0, -1), (1, 0), "B")
sh.section_arrows(b(-156.5, 78), (0, 1), (-1, 0), "A"); sh.section_arrows(b(-156.5, 7), (0, -1), (-1, 0), "A")
sh.section_arrows(b(-204, 69.55), (-1, 0), (0, -1), "C"); sh.section_arrows(b(-128, 69.55), (1, 0), (0, -1), "C")
sh.vdim(a(0, 33)[1], a(0, AYW)[1], a(-11, 33)[0], a(-11, AYW)[0], a(-11, 0)[0] - 3, "21,08", inside=False)
# globos (ISO 6433): alineados en filas horizontales, lineas inclinadas
yt, yb = 281.0, 125.0
for n, obj, cx in ((6, a(-7, 59.5), 32), (4, a(9, 62.5), 96), (7, a(35.5, 61.5), 112), (8, a(38.4, 57.8), 128),
                   (3, a(38, 70), 144), (9, a(65, 68), 175)):
    globo(sh, obj, (cx, yt), n)
for n, obj, cx in ((1, a(-6, 15), 50), (5, a(22, 26), 90)):
    globo(sh, obj, (cx, yb), n)
globo(sh, b(-199.5, 40), (288, 232), 2)
globo(sh, c(-7, 165), (28, 96), 11)
globo(sh, c(30.5, 172), (152, 84), 10)
lista_partes(sh, [
    ["1", "1", "CARCASA DE LA CAJA DEL SIN FIN", "ABS impreso", "VER PLANO O7"],
    ["2", "1", "TAPA DE LA CARCASA", "ABS impreso", "VER PLANO O8"],
    ["3", "1", "SOPORTE DEL MOTOR", "ABS impreso", "VER PLANO O9"],
    ["4", "1", "TORNILLO SIN FIN", "AISI 1045 · m = 1 · z₁ = 1", "VER PLANO O2"],
    ["5", "1", "CORONA", "SAE 660 · m = 1 · z = 30", "VER PLANO O3"],
    ["6", "1", "RODAMIENTO", "MR125ZZ · 5 × 12 × 4", "apoyo libre"],
    ["7", "1", "RODAMIENTO CON PESTAÑA", "F688-2RS · 8 × 16 × 5", "apoyo fijo"],
    ["8", "1", "ANILLO DE RETENCIÓN", "DIN 471 – 8 × 0,8", ""],
    ["9", "1", "MOTOR PASO A PASO", "NEMA 17 · 17HS16-2004S1", "STEPPERONLINE"],
    ["10", "4", "TORNILLO AUTORROSCANTE", "M3 × 16", "motor–soporte–carcasa"],
    ["11", "4", "TORNILLO AUTORROSCANTE", "M2,5 × 8", "tapa–carcasa"],
    ["12", "2", "PRISIONERO PUNTA COPA", "ISO 4029 – M4 × 3", "corona–eje (no visible)"],
])
sh.notes(["NOTAS:", "1. Subconjunto del mecanismo de orientación (plano E5).",
          "2. Distancia entre ejes sin fin–corona: 21,08.",
          "3. El sin fin (4) y los tornillos (10, 11) no se cortan.",
          "4. El eje basculante no pertenece a este subconjunto (ver E5)."], x=232, y=186)
sh.text(405, 152, "BORRADOR — no válido para fabricación", 3.5, ha="right", va="bottom", color="#c00000")
sh.title_block("CAJA DEL SIN FIN (ENSAMBLE)", "—", "E6", "2:1", "", fecha="30-11-2026", excepciones=False)
sh.save(HERE / "E6_caja_sinfin_A3")
print("ok")
