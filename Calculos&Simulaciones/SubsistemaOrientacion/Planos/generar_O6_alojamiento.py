"""Plano normalizado (borrador) del alojamiento del rodamiento del eje O6 (2 piezas), segun 1MTR03.

Vistas proyectadas del modelo del STEP (modelos/O6_alojamiento.brep, HLR de OpenCascade).
Ejes del modelo: x a lo ancho (eje del basculante en x = 10), y vertical (eje en y = 33, apoyo en y = 10),
z a lo largo del eje (cara trasera z = -131, frente de la base z = -103).
Vistas (primer diedro): frontal desde el lado del asiento (+z), corte A-A por el eje (plano x = 10)
visto desde la izquierda y colocado a la derecha, y vista superior debajo.
"""
import math, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
NORM = HERE.parents[1] / "SubsistemaEstructura" / "Planos" / "Normalizados"
sys.path.insert(0, str(NORM))
import cadquery as cq
from OCP.BRepTools import BRepTools
from OCP.TopoDS import TopoDS_Shape
from OCP.BRep import BRep_Builder
import proyeccion as pr
from plano_pucp import Sheet, THICK, THIN, CHAIN

s_ = TopoDS_Shape(); BRepTools.Read_s(s_, str(HERE / "modelos" / "O6_alojamiento.brep"), BRep_Builder())
P = cq.Shape.cast(s_)
S = 2.0
sh = Sheet()
# ---------------------------------------------------------------- vista frontal (desde +z)
FX, FY = 95.0, 200.0                      # papel de (x = 10, y = 33)
VF, XF = (0, 0, 1), (1, 0, 0)
def f(x, y): return (FX + S * (x - 10), FY + S * (y - 33))
for l in pr.project(P, VF, XF)["vis"]:
    sh.line([f(*q) for q in l])
sh.centerline(f(-9, 33), f(29, 33)); sh.centerline(f(10, 6), f(10, 51))
for xh in (0, 20):
    sh.centerline(f(xh, 8), f(xh, 15))
# ---------------------------------------------------------------- corte A-A (plano x = 10), desde -x, a la derecha
CX, CY = 225.0, 200.0                     # papel de (z = -117, y = 33)
VA, XA = (-1, 0, 0), (0, 0, 1)
def c(z, y): return (CX + S * (z + 117), CY + S * (y - 33))
for l in pr.project(pr.half(P, (10, 0, 0), (-1, 0, 0)), VA, XA)["vis"]:
    sh.line([c(q[0], q[1]) for q in l])
regs = pr.section(P, (10, 0, 0), (1, 0, 0), VA, XA)
polys = [[c(q[0], q[1]) for q in loop] for r in regs for loop in r]
sh.hatch(polys)
for poly in polys:
    sh.line(poly + [poly[0]])
sh.centerline(c(-133, 33), c(-101, 33))
sh.text(c(-117, 0)[0], CY + S * 15 + 10, "A–A", 5)
# plano de corte en la vista frontal (x = 10), mirando hacia +x? -> vista desde la izquierda: flechas hacia +x
for yy, sg in ((51.5, 1), (7.0, -1)):
    sh.section_arrows(f(10, yy), (0, sg), (1, 0), "A", gap=5)
# ---------------------------------------------------------------- vista superior (desde +y), debajo
TX, TY = 95.0, 106.0                       # papel de (x = 10, z = -117)
VT, XT = (0, 1, 0), (1, 0, 0)
def t(x, z): return (TX + S * (x - 10), TY + S * (-(z + 117)))
for l in pr.project(P, VT, XT)["vis"]:
    sh.line([t(q[0], -q[1]) for q in l])
for xh in (0, 20):
    sh.centerline(t(xh - 6, -109.5), t(xh + 6, -109.5)); sh.centerline(t(xh, -115.5), t(xh, -103.5))
sh.centerline(t(10, -133), t(10, -101))

# ---------------------------------------------------------------- cotas
# frontal
sh.hdim(f(-5, 0)[0], f(25, 0)[0], f(-5, 33)[1], f(25, 33)[1], FY + S * 15 + 14, "30", tx=f(18, 0)[0])
sh.hdim(f(-8, 0)[0], f(28, 0)[0], f(-8, 13)[1], f(28, 13)[1], FY + S * 15 + 22, "36", tx=f(18, 0)[0])
sh.hdim(t(0, 0)[0], t(20, 0)[0], t(0, -109.5)[1] - 3, t(20, -109.5)[1] - 3, TY - S * 14 - 8, "20")
sh.vdim(f(0, 10)[1], f(0, 33)[1], f(-8, 10)[0], f(-5, 33)[0] - 2, f(-8, 0)[0] - 10, "23")
sh.vdim(f(0, 10)[1], f(0, 13)[1], f(-8, 10)[0], f(-8, 13)[0], f(-8, 0)[0] - 3, "3", inside=False)
sh.leader(f(10 + 15 * math.cos(math.radians(130)), 33 + 15 * math.sin(math.radians(130))), (FX - 50, FY + 52), "R15", shelf=14)
sh.leader(f(10 + 10 * math.cos(math.radians(40)), 33 + 10 * math.sin(math.radians(40))), (FX + 44, FY + 50), "Ø20 (MR2010ZZ)*", ha="left", shelf=40)
sh.leader(f(10 + 5 * math.cos(math.radians(-50)), 33 + 5 * math.sin(math.radians(-50))), (FX + 44, FY - 14), "Ø10**", ha="left", shelf=16)
# corte A-A
sh.hdim(c(-131, 0)[0], c(-103, 0)[0], c(-131, 10)[1], c(-103, 10)[1], CY - S * 23 - 10, "28")
sh.hdim(c(-131, 0)[0], c(-116, 0)[0], c(-131, 48)[1], c(-116, 47)[1], CY + S * 15 + 20, "15")
sh.hdim(c(-131, 0)[0], c(-124, 0)[0], c(-131, 33)[1], c(-124, 43)[1], CY + S * 10 + 12, "7")
sh.vdim(c(0, 23)[1], c(0, 43)[1], c(-116.5, 23)[0], c(-116.5, 43)[0], c(-103, 0)[0] + 10, "Ø20*")
# superior
sh.vdim(t(0, -131)[1], t(0, -103)[1], t(28, -131)[0], t(28, -103)[0], t(28, 0)[0] + 10, "28")
sh.vdim(t(0, -116)[1], t(0, -103)[1], t(28, -116)[0], t(28, -103)[0], t(28, 0)[0] + 3, "13", inside=False)
sh.vdim(t(0, -109.5)[1], t(0, -103)[1], t(-8, -109.5)[0], t(-8, -103)[0], t(-8, 0)[0] - 8, "6,5", inside=False)
sh.leader(t(0 - 2.5 * 0.7, -109.5 - 2.5 * 0.7), (TX - 16, TY - S * 14 - 14), "2 × Ø5*** / Ø9 × 1", shelf=50)
sh.leader(t(-6.35, -117.65), (TX - 40, TY + 24), "3 × 45° (2×)", shelf=28)

sh.text(405, 282, "BORRADOR — no válido para fabricación", 3.5, ha="right", va="top", color="#c00000")
sh.notes([
    "NOTAS:",
    "1. ABS impreso. Cantidad: 2 (iguales).",
    "2. Tolerancias generales ISO 2768-mK. Redondeos sin cota: R1.",
    "3. * Asiento Ø20 del MR2010ZZ: rectificar en el montaje para lograr",
    "   la perpendicularidad del eje (ver .tex, sección del eje basculante).",
    "4. ** Ø10 del CAD = Ø del eje: dejar holgura (p. ej. Ø11) para que",
    "   el eje no roce el ABS. PENDIENTE de decisión.",
    "5. *** Ø5 del CAD; el paso normal para M5 es Ø5,5 (ISO 273).",
], y=58, x=25)
sh.title_block("ALOJAMIENTO DEL RODAMIENTO DEL EJE", "ABS", "O6", "2:1", "Ra 12,5", fecha="30-11-2026",
               excepciones=False)
sh.save(HERE / "O6_alojamiento_rodamiento_A3")
print("ok")
