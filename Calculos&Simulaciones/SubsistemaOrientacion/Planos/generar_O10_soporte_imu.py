"""Plano normalizado (borrador) del soporte del IMU en el eje O10, segun 1MTR03 (vistas del modelo del STEP).
Modelo: cubo Ø14 x 5 (z -169,5..-174,5) con agujero ciego Ø10 x 5 para el extremo del eje (x = 10, y = 33);
2 agujeros M2 radiales a 90 grados a 2,5 de la cara; transicion y chapa 20 x 6 x 1,4 (y 32,3..33,7,
z -176,5..-182,5) con 2 x Ø3 para la tarjeta GY-521.
Vistas: corte A-A por el plano medio de la chapa (y = 33), visto desde -y, y vista axial desde +z debajo."""
from vistas_modelo import cargar, vista, corte, HERE
from plano_pucp import Sheet, THICK, THIN

P = cargar("O10_soporte_imu.brep")
S = 5.0
sh = Sheet()
AX0, AY0 = 150.0, 212.0
def a(x, z): return (AX0 + S * (x - 10), AY0 + S * (z + 176))          # corte: derecha +x, arriba +z
TX0, TY0 = 150.0, 113.0
def t(x, y): return (TX0 + S * (x - 10), TY0 + S * (y - 33))          # desde +z: derecha +x, arriba +y
corte(sh, P, (0, 33, 0), (0, -1, 0), (0, -1, 0), (1, 0, 0), lambda u, v: a(u, v))
vista(sh, P, (0, 0, 1), (1, 0, 0), lambda u, v: t(u, v))
sh.centerline(a(10, -168), a(10, -184)); sh.centerline(a(1.5, -172), a(18.5, -172))
for xh in (2.5, 17.5):
    sh.centerline(a(xh, -177), a(xh, -183))
sh.centerline(t(1.5, 33), t(18.5, 33)); sh.centerline(t(10, 24.5), t(10, 41.5))
sh.text(AX0, a(0, -169.5)[1] + 22, "A–A", 5)
sh.section_arrows(t(-1.5, 33), (-1, 0), (0, 1), "A"); sh.section_arrows(t(21.5, 33), (1, 0), (0, 1), "A")
# cotas del corte
sh.hdim(a(0, 0)[0], a(20, 0)[0], a(0, -182.5)[1], a(20, -182.5)[1], a(0, -182.5)[1] - 10, "20")
sh.hdim(a(2.5, 0)[0], a(17.5, 0)[0], a(2.5, -182.5)[1], a(17.5, -182.5)[1], a(0, -182.5)[1] - 18, "15")
sh.hdim(a(3, 0)[0], a(17, 0)[0], a(3, -169.5)[1], a(17, -169.5)[1], a(0, -169.5)[1] + 12, "Ø14")
xl = a(0, 0)[0]
sh.vdim(a(0, -182.5)[1], a(0, -169.5)[1], xl, a(3, -169.5)[0], xl - 22, "13")
sh.vdim(a(0, -174.5)[1], a(0, -169.5)[1], a(3, -174.5)[0], a(3, -169.5)[0], xl - 12, "5")
sh.vdim(a(0, -182.5)[1], a(0, -176.5)[1], xl, xl, xl - 12, "6")
xr = a(20, 0)[0]
sh.vdim(a(0, -182.5)[1], a(0, -179.8)[1], xr, xr, xr + 10, "2,7", inside=False)
sh.vdim(a(0, -172)[1], a(0, -169.5)[1], a(17, -172)[0], a(17, -169.5)[0], xr + 10, "2,5", inside=False)
sh.leader(a(10 + 3.5, -174.5), (xr + 26, a(0, -165)[1]), "Ø10 × 5 (ciego, para el eje)", ha="left", shelf=56)
sh.leader(a(4.2, -172.6), (xl - 10, a(0, -165)[1] + 6), "M2 (2×, a 90°)", shelf=32)
sh.leader(a(17.5 + 1.1, -179.8 - 1.1), (xr + 26, a(0, -186)[1]), "2 × Ø3 (GY-521)", ha="left", shelf=36)
# cotas de la vista axial
sh.vdim(t(0, 32.3)[1], t(0, 33.7)[1], t(20, 32.3)[0], t(20, 33.7)[0], t(20, 0)[0] + 10, "1,4", inside=False)
sh.leader(t(10 + 5.6, 33 + 5.6), (t(20, 0)[0] + 20, TY0 + 40), "cubo Ø14", ha="left", shelf=22)
sh.text(405, 282, "BORRADOR — no válido para fabricación", 3.5, ha="right", va="top", color="#c00000")
sh.notes(["NOTAS:", "1. ABS impreso (100 % de relleno en el cubo). Cantidad: 1.",
          "2. Tolerancias generales ISO 2768-mK.",
          "3. Ø10: ajuste con el extremo del eje O1; M2 para prisioneros de punta copa",
          "   sobre los asientos de 2 × 2 del eje (insertos o rosca en el ABS).",
          "4. Transición cubo–chapa según modelo CAD (borrador)."], y=66)
sh.title_block("SOPORTE DEL IMU EN EL EJE", "ABS", "O10", "5:1", "Ra 12,5", fecha="30-11-2026", excepciones=False)
sh.save(HERE / "O10_soporte_imu_A3")
print("ok")
