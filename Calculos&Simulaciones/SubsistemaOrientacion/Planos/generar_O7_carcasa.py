"""Plano normalizado (borrador) de la carcasa de la caja del sin fin O7 (2 hojas), segun 1MTR03.

Vistas proyectadas del modelo del STEP (modelos/O7_carcasa_v_STEP.brep) con eliminacion de lineas ocultas.
Modelo: x a lo ancho (eje de la corona en x = 10), y vertical (base en y = 10), z en profundidad
(cara abierta hacia la tapa en z = -165; lengueta de la base hasta z = -131).
Eje del sin fin: y = 54,078, z = -156,5. Paso hacia el motor ya en Ø14 (opcion c).
Hoja 1: frontal desde la tapa (-z) + corte B-B (x = 10) a la derecha + detalle D (5:1) de la ranura del labio.
Hoja 2: corte A-A (y = 54,078, eje del sin fin) + vista C de la brida del motor (desde +x).
"""
import math, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "SubsistemaEstructura" / "Planos" / "Normalizados"))
import cadquery as cq
import matplotlib.patches as mpatches
from OCP.BRepTools import BRepTools
from OCP.TopoDS import TopoDS_Shape
from OCP.BRep import BRep_Builder
import proyeccion as pr
from plano_pucp import Sheet, THICK, THIN, CHAIN

s_ = TopoDS_Shape(); BRepTools.Read_s(s_, str(HERE / "modelos" / "O7_carcasa_v_STEP.brep"), BRep_Builder())
P = cq.Shape.cast(s_)
S = 2.0
AYW, AZW = 54.078, -156.5
DASH = (0, (3 * 72 / 25.4, 1.5 * 72 / 25.4))

def draw_proj(sh, shape, view, xdir, mapf):
    for l in pr.project(shape, view, xdir)["vis"]:
        sh.line([mapf(*q) for q in l])
def draw_sec(sh, origin, normal, view, xdir, mapf, spacing=2.5):
    draw_proj(sh, pr.half(P, origin, normal), view, xdir, mapf)
    regs = pr.section(P, origin, normal, view, xdir)
    polys = [[mapf(*q) for q in loop] for r in regs for loop in r]
    sh.hatch(polys, spacing=spacing)
    for poly in polys:
        sh.line(poly + [poly[0]])
    return regs
NOTAS = ["NOTAS:", "1. ABS impreso. Cantidad: 1.", "2. Tolerancias generales ISO 2768-mK.",
         "3. Eje del sin fin a 21,08 del eje de la corona.", "4. ** Ø10 del CAD = Ø del eje basculante:",
         "   dejar holgura (p. ej. Ø11). PENDIENTE.", "5. *** Ø5 del CAD; paso para M5: Ø5,5 (ISO 273).",
         "6. Asientos Ø12,05 y Ø14: rectificar en el montaje,", "   coaxiales con el eje del sin fin.",
         "7. Redondeos interiores sin cota: R3; aristas R0,4."]

# =================================================================== HOJA 1
sh = Sheet()
FX, FY = 112.0, 172.0
def f(x, y): return (FX - S * (x - 11), FY + S * (y - 41.25))          # frontal (desde -z): derecha = -x
BX = 250.0
def b(z, y): return (BX - S * (z + 148), FY + S * (y - 41.25))          # B-B (desde +x): derecha = -z
draw_proj(sh, P, (0, 0, -1), (-1, 0, 0), lambda u, v: f(-u, v))
regsB = draw_sec(sh, (10, 0, 0), (1, 0, 0), (1, 0, 0), (0, 0, -1), lambda u, v: b(-u, v))
# ejes
sh.centerline(f(10, 7), f(10, 75.5)); sh.centerline(f(-14, 33), f(34, 33)); sh.centerline(f(-14, AYW), f(34, AYW))
for (xh, yh) in ((-7, 16.5), (27, 16.5), (-7, 69.5), (27, 69.5)):
    sh.centerline(f(xh - 2.5, yh), f(xh + 2.5, yh)); sh.centerline(f(xh, yh - 2.5), f(xh, yh + 2.5))
sh.centerline(b(-129, 33), b(-168, 33)); sh.centerline(b(-140, AYW), b(-168, AYW))
sh.section_arrows(f(10, 76.0), (0, 1), (1, 0), "B"); sh.section_arrows(f(10, 6.5), (0, -1), (1, 0), "B")
sh.section_arrows(f(34.5, AYW), (-1, 0), (0, -1), "A"); sh.section_arrows(f(-12.5, AYW), (1, 0), (0, -1), "A")
sh.text(b(-148, 0)[0], b(0, 72.5)[1] + 22, "B–B", 5)
# cotas frontal (derecha del papel = x = -11)
yt = f(0, 72.5)[1]
sh.hdim(f(31, 0)[0], f(-11, 0)[0], yt, yt, yt + 16, "42", tx=f(0, 0)[0])
sh.hdim(f(10, 0)[0], f(-11, 0)[0], f(10, 75.5)[1], yt, yt + 8, "21")
sh.hdim(f(25, 0)[0], f(-5, 0)[0], f(25, 65.5)[1], f(-5, 65.5)[1], f(0, 65.5)[1] + 4, "30", tx=f(18, 0)[0])
xr = f(-11, 0)[0]
sh.vdim(f(0, 10)[1], f(0, 72.5)[1], xr, xr, xr + 30, "62,5")
sh.vdim(f(0, 10)[1], f(0, 33)[1], xr, f(-14, 33)[0], xr + 8, "23")
sh.vdim(f(0, 33)[1], f(0, AYW)[1], f(-14, 33)[0], f(-14, AYW)[0], xr + 8, "21,08")
sh.vdim(f(0, 10)[1], f(0, 65.5)[1], f(-5, 10)[0], f(-5, 65.5)[0], xr + 22, "55,5")
sh.vdim(f(0, 16.5)[1], f(0, 69.5)[1], f(-7, 16.5)[0], f(-7, 69.5)[0], xr + 15, "53")
sh.hdim(f(27, 0)[0], f(-7, 0)[0], f(27, 16.5)[1] - 3, f(-7, 16.5)[1] - 3, f(0, 10)[1] - 10, "34", tx=f(2, 0)[0])
sh.hdim(f(-7, 0)[0], f(-11, 0)[0], f(-7, 16.5)[1] - 3, f(-11, 10)[1], f(0, 10)[1] - 10, "4", inside=False, tx=xr + 8)
sh.leader(f(10 + 17 * math.cos(math.radians(220)), 33 + 17 * math.sin(math.radians(220))), (FX - 52, FY - 74), "Ø34", shelf=12)
sh.leader(f(10 + 5 * math.cos(math.radians(235)), 33 + 5 * math.sin(math.radians(235))), (FX - 12, FY - 74), "Ø10**", shelf=16)
sh.leader(f(27 + 0.7, 69.5 + 0.7), (FX - 40, yt + 16), "4 × Ø2,1 × 5", shelf=26)
sh.text(FX - 66, yt + 11, "(M2,5 autorroscante)", 2.5, ha="left")
sh.circle(b(-164.5, 14.5), 2 * 7, THIN)
sh.text(b(-164.5, 0)[0] + 9, b(0, 14.5)[1] + 5, "D", 5, ha="left")
# cotas B-B
sh.hdim(b(-131, 0)[0], b(-165, 0)[0], b(-131, 10)[1], b(-165, 10)[1], b(0, 10)[1] - 10, "34")
sh.hdim(b(-144, 0)[0], b(-165, 0)[0], b(-144, 72.5)[1], b(-165, 72.5)[1], b(0, 72.5)[1] + 14, "21")
sh.hdim(b(-148, 0)[0], b(-165, 0)[0], b(-148, 65.5)[1], b(-165, 72.5)[1], b(0, 72.5)[1] + 6, "17")
sh.vdim(b(0, 10)[1], b(0, 13)[1], b(-131, 10)[0], b(-131, 13)[0], b(-131, 0)[0] - 8, "3", inside=False)
sh.leader(b(-146, 39.5), (b(-131, 0)[0] - 2, b(0, 52)[1]), "ranura Ø13 × 2", shelf=30)
sh.text(b(-131, 0)[0] - 32, b(0, 52)[1] - 5, "(centrada en la pared de 4)", 2.5, ha="left")
# detalle D (5:1): ranura del labio en el corte B-B
D5 = 5.0
DX, DY = 345.0, 165.0
def d(z, y): return (DX - D5 * (z + 164.5), DY + D5 * (y - 14.5))
art0 = len(sh.ax.lines) + len(sh.ax.patches)
polys = [[d(-q[0], q[1]) for q in loop] for r in regsB for loop in r]
clip = mpatches.Circle((DX, DY), 19, transform=sh.ax.transData, fill=False, lw=0)
sh.ax.add_patch(clip)
n_l, n_p = len(sh.ax.lines), len(sh.ax.patches)
sh.hatch(polys, spacing=2.5)
for poly in polys:
    sh.line(poly + [poly[0]])
for art in sh.ax.lines[n_l:] + sh.ax.patches[n_p:]:
    art.set_clip_path(clip)
sh.circle((DX, DY), 38, THIN)
sh.text(DX, DY + 22, "D (5:1)", 5)
sh.vdim(d(0, 13.35)[1], d(0, 15.0)[1], d(-165, 13.35)[0] + 1, d(-165, 15.0)[0] + 1, DX + 26, "1,65")
sh.vdim(d(0, 15.0)[1], d(0, 16.0)[1], d(-165, 15.0)[0] + 1, d(-165, 16.0)[0] + 1, DX + 33, "1", inside=False)
sh.hdim(d(-163.95, 0)[0], d(-165, 0)[0], d(-163.95, 13.35)[1] - 1, d(-165, 13.35)[1] - 1, DY - 24, "1,05")
sh.notes(NOTAS, x=290, y=272)
sh.text(405, 282, "BORRADOR — no válido para fabricación", 3.5, ha="right", va="top", color="#c00000")
sh.title_block("CARCASA DE LA CAJA DEL SIN FIN", "ABS", "O7", "2:1", "Ra 12,5", fecha="30-11-2026",
               excepciones=False, hoja="1 DE 2")
sh.save(HERE / "O7_carcasa_sinfin_hoja1_A3")

# =================================================================== HOJA 2
sh = Sheet()
AX0, AY0 = 112.0, 175.0
def a(x, z): return (AX0 - S * (x - 11), AY0 + S * (z + 153))           # A-A (desde +y): arriba = +z
CX0, CY0 = 300.0, 175.0
def cc(z, y): return (CX0 - S * (z + 156.5), CY0 + S * (y - AYW))       # vista C (desde +x)
draw_sec(sh, (0, AYW, 0), (0, 1, 0), (0, 1, 0), (-1, 0, 0), lambda u, v: a(-u, v))
brida = P.intersect(cq.Solid.makeBox(3, 60, 60, cq.Vector(30.9, 30, -180)))
draw_proj(sh, brida, (1, 0, 0), (0, 0, -1), lambda u, v: cc(-u, v))
sh.text(AX0, a(0, -131)[1] + 14, "A–A", 5)
sh.text(CX0, cc(0, 72.5)[1] + 14, "C", 5)
sh.text(CX0, cc(0, 72.5)[1] + 8, "(brida del motor, vista desde el motor)", 2.5)
sh.centerline(a(-14, AZW), a(36, AZW)); sh.centerline(a(10, -168), a(10, -128))
for xh in (0, 20):
    sh.centerline(a(xh, -132), a(xh, -143)); sh.centerline(a(xh - 5.5, -137.5), a(xh + 5.5, -137.5))
sh.centerline(cc(-156.5, 32.5), cc(-156.5, 75)); sh.centerline(cc(-135, AYW), cc(-178, AYW))
for (zz, yy) in ((-141, 38.578), (-172, 38.578), (-141, 69.578), (-172, 69.578)):
    sh.centerline(cc(zz - 2.5, yy), cc(zz + 2.5, yy)); sh.centerline(cc(zz, yy - 2.5), cc(zz, yy + 2.5))
# flecha de la vista C sobre A-A (observador en +x = izquierda del papel, mira hacia la derecha)
pc = a(36, -156.5)
sh.line([(pc[0] - 16, pc[1]), (pc[0] - 4, pc[1])], THIN); sh.arrow((pc[0] - 1, pc[1]), (1, 0), size=4)
sh.text(pc[0] - 14, pc[1] + 2, "C", 5, ha="right")
# cotas A-A
zb = a(0, -175)[1]
sh.hdim(a(33, 0)[0], a(-11, 0)[0], a(33, -175)[1], a(-11, -165)[1], zb - 10, "44")
sh.hdim(a(33, 0)[0], a(31, 0)[0], a(33, -175)[1], a(31, -165)[1], zb - 3, "2", inside=False, tx=a(33, 0)[0] - 7)
sh.hdim(a(-5.25, 0)[0], a(-9, 0)[0], a(-5.25, AZW - 6)[1], a(-9, AZW - 6)[1], zb + 2, "3,75", inside=False,
        tx=a(-9, 0)[0] + 9)
sh.hdim(a(20, 0)[0], a(0, 0)[0], a(20, -131)[1], a(0, -131)[1], a(0, -131)[1] + 8, "20")
sh.hdim(a(0, 0)[0], a(-11, 0)[0], a(0, -131)[1], a(-11, -131)[1], a(0, -131)[1] + 8, "11", inside=False, tx=a(-11, 0)[0] + 8)
xl = a(33, 0)[0]
sh.vdim(a(0, -175)[1], a(0, -138)[1], xl, xl, xl - 22, "37")
sh.vdim(a(0, -165)[1], a(0, AZW)[1], a(31, -165)[1] and xl, xl, xl - 14, "8,5")
sh.vdim(a(0, -137.5)[1], a(0, -131)[1], xl + 4, xl + 4, xl - 8, "6,5", inside=False)
xr = a(-11, 0)[0]
sh.vdim(a(0, -165)[1], a(0, -131)[1], xr, xr, xr + 10, "34")
sh.leader(a(20 + 2.5 * 0.7, -137.5 + 2.5 * 0.7), (AX0 + 40, a(0, -131)[1] + 22), "2 × Ø5*** / Ø9 × 1", ha="left", shelf=46)
sh.leader(a(-7.1, AZW + 6.02), (AX0 + 46, a(0, -131)[1] - 2), "Ø12,05 (MR125ZZ)", ha="left", shelf=40)
sh.leader(a(29.0, AZW - 7.0), (AX0 - 30, zb - 22), "Ø14", shelf=12)
# cotas C
sh.hdim(cc(-141, 0)[0], cc(-172, 0)[0], cc(-141, 35.66)[1], cc(-172, 35.66)[1], cc(0, 35.66)[1] - 10, "31")
sh.hdim(cc(-138, 0)[0], cc(-175, 0)[0], cc(-138, 35.66)[1], cc(-175, 35.66)[1], cc(0, 35.66)[1] - 18, "37")
sh.vdim(cc(0, 38.578)[1], cc(0, 69.578)[1], cc(-172, 38.578)[0], cc(-172, 69.578)[0], cc(-175, 0)[0] + 10, "31")
sh.vdim(cc(0, 35.66)[1], cc(0, 72.5)[1], cc(-175, 35.66)[0], cc(-175, 72.5)[0], cc(-175, 0)[0] + 18, "36,84")
sh.leader(cc(-141 + 0.9, 69.578 + 0.9), (CX0 - 50, cc(0, 72.5)[1] + 4), "4 × Ø2,5", shelf=20)
sh.text(CX0 - 70, cc(0, 72.5)[1] - 1, "(M3 autorroscante)", 2.5, ha="left")
sh.notes(NOTAS, x=25, y=70)
sh.text(405, 282, "BORRADOR — no válido para fabricación", 3.5, ha="right", va="top", color="#c00000")
sh.title_block("CARCASA DE LA CAJA DEL SIN FIN", "ABS", "O7", "2:1", "Ra 12,5", fecha="30-11-2026",
               excepciones=False, hoja="2 DE 2")
sh.save(HERE / "O7_carcasa_sinfin_hoja2_A3")
print("ok")
