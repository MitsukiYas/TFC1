"""Plano normalizado (borrador) de la tapa de la carcasa O8, segun 1MTR03 (vistas del modelo del STEP).
Modelo: placa 42 x 62,5 x 3 (z -165..-168), ala de la base (y 10..13) hasta z = -181, copa ovalada
(R14,5 exterior, centros en y = 33 y 40,5, x = 10) hasta z = -201 con pared y fondo de 3.
Vistas: exterior desde -z (frontal) y corte B-B por x = 10 a la derecha (primer diedro)."""
import math
from vistas_modelo import cargar, vista, corte, HERE
from plano_pucp import Sheet, THICK, THIN

P = cargar("O8_tapa.brep")
S = 2.0
sh = Sheet()
FX, FY = 110.0, 180.0
def f(x, y): return (FX - S * (x - 10), FY + S * (y - 41.25))
BX = 250.0
def b(z, y): return (BX - S * (z + 183), FY + S * (y - 41.25))
vista(sh, P, (0, 0, -1), (-1, 0, 0), lambda u, v: f(-u, v))
corte(sh, P, (10, 0, 0), (1, 0, 0), (1, 0, 0), (0, 0, -1), lambda u, v: b(-u, v))
sh.centerline(f(10, 15), f(10, 58)); sh.centerline(f(-8, 33), f(28, 33)); sh.centerline(f(-8, 40.5), f(28, 40.5))
for xh, yh in ((-7, 16.5), (27, 16.5), (-7, 69.5), (27, 69.5)):
    sh.centerline(f(xh - 2.5, yh), f(xh + 2.5, yh)); sh.centerline(f(xh, yh - 2.5), f(xh, yh + 2.5))
sh.centerline(b(-162, 33), b(-204, 33)); sh.centerline(b(-162, 40.5), b(-204, 40.5))
sh.section_arrows(f(10, 75.5), (0, 1), (1, 0), "B"); sh.section_arrows(f(10, 7.0), (0, -1), (1, 0), "B")

sh.text(b(-183, 0)[0], b(0, 72.5)[1] + 14, "B–B", 5)
# cotas vista exterior
yt = f(0, 72.5)[1]
sh.hdim(f(31, 0)[0], f(-11, 0)[0], yt, yt, yt + 16, "42", tx=f(0, 0)[0])
sh.hdim(f(27, 0)[0], f(-7, 0)[0], f(27, 69.5)[1] + 3, f(-7, 69.5)[1] + 3, yt + 8, "34", tx=f(0, 0)[0])
sh.hdim(f(24.5, 0)[0], f(-4.5, 0)[0], f(24.5, 40.5)[1], f(-4.5, 40.5)[1], f(0, 58)[1] + 6, "29")
xr = f(-11, 0)[0]
sh.vdim(f(0, 10)[1], f(0, 72.5)[1], xr, xr, xr + 24, "62,5")
sh.vdim(f(0, 16.5)[1], f(0, 69.5)[1], f(-7, 16.5)[0], f(-7, 69.5)[0], xr + 16, "53")
sh.vdim(f(0, 10)[1], f(0, 33)[1], xr, f(-14.5, 33)[0], xr + 8, "23")
sh.vdim(f(0, 33)[1], f(0, 40.5)[1], f(-4.5, 33)[0], f(-4.5, 40.5)[0], xr + 8, "7,5", inside=False)
sh.leader(f(10 + 14.5 * math.cos(math.radians(225)), 33 + 14.5 * math.sin(math.radians(225))), (FX - 56, FY - 60), "R14,5 (2×)", shelf=26)
sh.leader(f(27 + 0.9, 69.5 + 0.9), (FX - 56, yt + 14), "4 × Ø2,5", shelf=22)
sh.text(FX - 78, yt + 9, "(tornillos M2,5 a la carcasa)", 2.5, ha="left")
# cotas corte B-B
sh.hdim(b(-165, 0)[0], b(-201, 0)[0], b(-165, 72.5)[1], b(-201, 52)[1], b(0, 72.5)[1] + 6, "36")
sh.hdim(b(-165, 0)[0], b(-181, 0)[0], b(-165, 10)[1], b(-181, 10)[1], b(0, 10)[1] - 8, "16")
sh.hdim(b(-165, 0)[0], b(-168, 0)[0], b(-165, 10)[1], b(-168, 13)[1], b(0, 10)[1] - 16, "3", inside=False, tx=b(-165, 0)[0] - 8)
sh.hdim(b(-198, 0)[0], b(-201, 0)[0], b(-198, 21.5)[1], b(-201, 21.5)[1], b(0, 10)[1] - 8, "3", inside=False, tx=b(-201, 0)[0] + 8)
sh.vdim(b(0, 10)[1], b(0, 13)[1], b(-181, 10)[0], b(-181, 13)[0], b(-181, 0)[0] + 8, "3", inside=False)
sh.vdim(b(0, 52)[1], b(0, 55)[1], b(-190, 52)[0], b(-190, 55)[0], b(-201, 0)[0] + 10, "3", inside=False)
# vista C (desde abajo, -y): agujeros de fijacion del ala de la base
CX, CY = 352.0, 120.0
def cv(u, v): return (CX + S * (u + 10), CY + S * (v - 173))       # u = -x, v = -z
vista(sh, P, (0, -1, 0), (-1, 0, 0), lambda u, v: cv(u, v))
for xh in (0, 20):
    sh.centerline(cv(-xh - 6, 174.5), cv(-xh + 6, 174.5)); sh.centerline(cv(-xh, 168), cv(-xh, 179))
sh.text(CX, cv(0, 201)[1] + 6, "C", 5)
sh.hdim(cv(-20, 0)[0], cv(0, 0)[0], cv(-20, 181)[1], cv(0, 181)[1], cv(0, 165)[1] - 8, "20", inside=True)
sh.hdim(cv(0, 0)[0], cv(11, 0)[0], cv(0, 165)[1], cv(11, 165)[1], cv(0, 165)[1] - 16, "11", tx=cv(5.5, 0)[0])
sh.vdim(cv(0, 165)[1], cv(0, 174.5)[1], cv(11, 165)[0], cv(11, 174.5)[0], cv(11, 0)[0] + 8, "9,5")
sh.vdim(cv(0, 165)[1], cv(0, 181)[1], cv(11, 165)[0], cv(11, 181)[0], cv(11, 0)[0] + 16, "16")
sh.leader(cv(-20 + 2.5 * 0.7, 174.5 - 2.5 * 0.7), (CX - 40, CY - 40), "2 × Ø5 / Ø9 × 1", shelf=36)
# flecha de la vista C bajo la vista exterior (mira hacia +y)
pc = f(-3, 10)
sh.line([(pc[0], pc[1] - 14), (pc[0], pc[1] - 4)], THIN); sh.arrow((pc[0], pc[1] - 1), (0, 1), size=4)
sh.text(pc[0] + 3, pc[1] - 10, "C", 5, ha="left", va="center")
sh.text(405, 282, "BORRADOR — no válido para fabricación", 3.5, ha="right", va="top", color="#c00000")
sh.notes(["NOTAS:", "1. ABS impreso. Cantidad: 1.", "2. Tolerancias generales ISO 2768-mK.",
          "3. La copa aloja la corona: interior R11,5 (pared y fondo de 3).",
          "4. Medidas tomadas del modelo CAD (borrador)."], y=66)
sh.title_block("TAPA DE LA CARCASA", "ABS", "O8", "2:1", "Ra 12,5", fecha="30-11-2026", excepciones=False)
sh.save(HERE / "O8_tapa_carcasa_A3")
print("ok")
