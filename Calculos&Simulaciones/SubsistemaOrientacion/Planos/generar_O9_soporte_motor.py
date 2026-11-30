"""Plano normalizado (borrador) del soporte del motor O9 (opcion c), segun 1MTR03 (vistas del modelo del STEP).
Modelo: placa x 33..43 (cara de la carcasa en x = 33), eje del sin fin en y = 54,078, z = -156,5;
pared inferior y rieles hasta x = 73,5. Asiento del F688-2RS con avellanado de la pestana.
Vistas: desde la carcasa (-x) y corte A-A por el eje del sin fin (z = -156,5) a la derecha."""
import math
from vistas_modelo import cargar, vista, corte, HERE
from plano_pucp import Sheet, THICK, THIN

P = cargar("O9_soporte_motor.brep")
AY, AZ = 54.078, -156.5
S = 2.0
sh = Sheet()
FX, FY = 105.0, 185.0
def f(z, y): return (FX + S * (z - AZ), FY + S * (y - AY))        # vista desde -x: derecha = +z
CX = 215.0
def c(x, y): return (CX + S * (x - 33), FY + S * (y - AY))         # corte A-A: derecha = +x
vista(sh, P, (-1, 0, 0), (0, 0, 1), lambda u, v: f(u, v))
corte(sh, P, (0, 0, AZ), (0, 0, 1), (0, 0, 1), (1, 0, 0), lambda u, v: c(u, v))
sh.centerline(f(AZ - 26, AY), f(AZ + 26, AY)); sh.centerline(f(AZ, AY - 26), f(AZ, AY + 23))
for z in (-172, -141):
    for y in (38.578, 69.578):
        sh.centerline(f(z - 3, y), f(z + 3, y)); sh.centerline(f(z, y - 3), f(z, y + 3))
sh.centerline(c(30, AY), c(77, AY))
sh.section_arrows(f(AZ, 77), (0, 1), (-1, 0), "A"); sh.section_arrows(f(AZ, 29), (0, -1), (-1, 0), "A")
sh.text(c(53, 0)[0], c(0, 75)[1] + 12, "A–A", 5)
# cotas vista
sh.hdim(f(-179.5, 0)[0], f(-133.5, 0)[0], f(-179.5, 70)[1], f(-133.5, 70)[1], f(0, 75)[1] + 14, "46", tx=f(-165, 0)[0])
sh.hdim(f(-172, 0)[0], f(-141, 0)[0], f(-172, 69.578)[1] + 3, f(-141, 69.578)[1] + 3, f(0, 75)[1] + 6, "31", tx=f(-165, 0)[0])
xl = f(-179.5, 0)[0]
sh.vdim(f(0, 30.778)[1], f(0, 74.978)[1], xl, xl, xl - 18, "44,2")
sh.vdim(f(0, 38.578)[1], f(0, 69.578)[1], f(-172, 38.578)[0] - 3, f(-172, 69.578)[0] - 3, xl - 10, "31")
sh.vdim(f(0, 30.778)[1], f(0, AY)[1], f(-133.5, 30.778)[0], f(-133.5, AY)[0] + 50, f(-133.5, 0)[0] + 10, "23,3")
sh.leader(f(-141 + 1.1, 69.578 + 1.1), (FX + 40, f(0, 75)[1] + 22), "4 × Ø3 pasantes", ha="left", shelf=34)
sh.text(FX + 40, f(0, 75)[1] + 17, "(M3 autorroscantes al motor)", 2.5, ha="left")
# cotas corte
yb = c(0, 30.778)[1]
sh.hdim(c(33, 0)[0], c(73.5, 0)[0], c(33, 30.778)[1], c(73.5, 30.778)[1], yb - 18, "40,5")
sh.hdim(c(33, 0)[0], c(43, 0)[0], c(33, 30.778)[1], c(43, 32.98)[1], yb - 10, "10")
yt = c(0, 74.978)[1]
sh.hdim(c(33, 0)[0], c(34.05, 0)[0], yt, c(34.05, 63.18)[1], yt + 6, "1,05", inside=False, tx=c(33, 0)[0] - 9)
sh.hdim(c(34.05, 0)[0], c(37.95, 0)[0], c(34.05, 63.18)[1], c(37.95, 62.08)[1], yt + 6, "3,9", inside=False, tx=c(37.95, 0)[0] + 9)
sh.hdim(c(37.95, 0)[0], c(40.45, 0)[0], c(37.95, 62.08)[1], c(40.45, 66.58)[1], yt + 14, "2,5", inside=False, tx=c(40.45, 0)[0] + 9)
xr = c(43, 0)[0]
for (xq, rq, s_, yk) in ((36.0, 8.0, "Ø16 (asiento F688)", 30), (39.2, 7.5, "Ø15 (anillo DIN 471-8)", 22),
                         (41.7, 12.5, "Ø25 (centrador del motor)", 14)):
    sh.leader(c(xq, AY + rq), (c(52, 0)[0], FY + yk), s_, ha="left", shelf=58)
sh.leader(c(33.5, AY + 9.1), (c(52, 0)[0], FY + 38), "Ø18,2 (pestaña del F688)", ha="left", shelf=58)
sh.vdim(c(0, 30.778)[1], c(0, 32.98)[1], c(73.5, 30.778)[0], c(73.5, 32.98)[0], c(73.5, 0)[0] + 8, "2,2", inside=False)
sh.text(405, 282, "BORRADOR — no válido para fabricación", 3.5, ha="right", va="top", color="#c00000")
sh.notes(["NOTAS:", "1. ABS impreso. Cantidad: 1.", "2. Tolerancias generales ISO 2768-mK.",
          "3. Asiento Ø16 del F688-2RS; la pestaña queda apretada entre la placa",
          "   y la carcasa (avellanado de 1,05 para pestaña de 1,1).",
          "4. Ø15: paso del anillo DIN 471-8. Ø25: centrador del motor 17HS16.",
          "5. Holgura al cuerpo del motor ≥ 0,15 (ver revisión del CAD).",
          "6. Chaflanes de las esquinas según modelo CAD (borrador)."], y=66)
sh.title_block("SOPORTE DEL MOTOR", "ABS", "O9", "2:1", "Ra 12,5", fecha="30-11-2026", excepciones=False)
sh.save(HERE / "O9_soporte_motor_A3")
print("ok")
