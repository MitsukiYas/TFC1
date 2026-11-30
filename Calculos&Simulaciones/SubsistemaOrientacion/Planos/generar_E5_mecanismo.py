"""Plano de ensamble (borrador) E5: mecanismo de orientacion del piranometro, segun 1MTR03 (clase 7-8).
Corte A-A por el eje basculante (plano x = 10, desde -x) y vista desde el extremo del eje (+z), a 1:2;
detalle D (1:1) del extremo con la caja del sin fin y el soporte del IMU. La caja del sin fin (E6) se corta
para mostrar la corona y el soporte del IMU, que quedan dentro de la tapa. El eje, los tornillos, los prisioneros y el piranometro no se cortan."""
import math
from ensamble_util import cargar, conjunto, globo, lista_partes, HERE
from plano_pucp import Sheet, THICK, THIN

def L(n, **k):
    d = dict(shape=cargar(n)); d.update(k); return d
gb = ["CARCASA_WORM_GEAR_BOX_ORIENTACIÓN_1", "TAPA_CARCASA_GEAR_BOX_ORIENTACIÓN_1", "SOPORTE_WORM_GEAR_BOX_ORIENTACIÓN_1",
      "NEMA17_17HS19-2004S1_1", "nuevo_sinfin", "WORM_WHEEL_ORIENTACIÓN_1", "RODAMIENTO_F688-2RS_1", "RODAMIENTO_MR125ZZ_1"] + \
     [f"SELF_TAPPING_SCREW_M3X16_{i}" for i in (3, 4, 5, 6)] + [f"SELF_TAPPING_SCREW_M2.5X8_{i}" for i in (5, 6, 7, 8)]
P = [L("VIGA_V-SLOT_2040_181_1.brep", ang=45, esp=2.5),
     L("COJINETE_MR2010ZZ_1.brep", ang=-45, esp=1.5), L("COJINETE_MR2010ZZ_2.brep", ang=-45, esp=1.5),
     L("RODAMIENTO_MR2010ZZ_1.brep", ang=45, esp=0.8), L("RODAMIENTO_MR2010ZZ_2.brep", ang=45, esp=0.8),
     L("EJE_ORIENTACIÓN_1.brep", corte=False),
     L("SOPORTE_PLATAFORMA_ORIENTACIÓN_1.brep", ang=45, esp=1.2), L("SOPORTE_PLATAFORMA_ORIENTACIÓN_2.brep", ang=45, esp=1.2),
     L("PLATAFORMA_MONTAJE_PIRANÓMETRO_1.brep", ang=-45, esp=1.2),
     L("SOPORTE_IMU_EN_EJE_1.brep", ang=-45, esp=1.0), L("GY-521_1.brep", corte=False),
     L("PIRANÓMETRO_MS_80_1.brep", corte=False)]
P += [L(f"LOW_PROFILE_BOLT_M5X8_{i}.brep", corte=False) for i in range(1, 9)]
P += [L(f"T-NUT_S20_M5_{i}.brep", corte=False) for i in range(1, 9)]
P += [L(f"ALLEN_BOLT_M3X10_{i}.brep", corte=False) for i in range(1, 5)]
P += [L(f"NUT_M3_{i}.brep", corte=False) for i in range(1, 5)]
P += [L(f"GRUB_SCREW_M4X3_{i}.brep", corte=False) for i in range(1, 5)]
P += [L(f"GRUB_SCREW_M2X2_{i}.brep", corte=False) for i in (1, 2)]
CORTE_GB = {"CARCASA_WORM_GEAR_BOX_ORIENTACIÓN_1": (45, 2.5), "TAPA_CARCASA_GEAR_BOX_ORIENTACIÓN_1": (-45, 2.5),
            "SOPORTE_WORM_GEAR_BOX_ORIENTACIÓN_1": (-45, 2.5), "WORM_WHEEL_ORIENTACIÓN_1": (45, 1.2),
            "RODAMIENTO_F688-2RS_1": (45, 0.8), "RODAMIENTO_MR125ZZ_1": (-45, 0.8)}
P += [L(n + ".brep", ang=CORTE_GB[n][0], esp=CORTE_GB[n][1]) if n in CORTE_GB else L(n + ".brep", corte=False) for n in gb]

sh = Sheet()
S = 0.5
EX0, EY0 = 58.0, 196.0                       # vista desde +z (izquierda, primer diedro)
def e(x, y): return (EX0 + S * (x - 10), EY0 + S * (y + 10))
conjunto(sh, P, (0, 0, 1), (1, 0, 0), lambda u, v: e(u, v))
MX0, MY0 = 112.0, 196.0                      # corte A-A (plano x = 10, desde -x): derecha = +z
def m(z, y): return (MX0 + S * (z + 201), MY0 + S * (y + 10))
conjunto(sh, P, (-1, 0, 0), (0, 0, 1), lambda u, v: m(u, v), plano=((10, 0, 0), (-1, 0, 0)))
sh.centerline(m(-204, 33), m(3, 33)); sh.centerline(e(-45, 33), e(65, 33)); sh.centerline(e(10, -14), e(10, 142))
sh.section_arrows(e(10, 143), (0, 1), (1, 0), "A"); sh.section_arrows(e(10, -13), (0, -1), (1, 0), "A")
sh.text(106, 268, "A–A", 5, ha="right")
# detalle D (2:1) del extremo: piezas recortadas a la zona del detalle
import cadquery as cq
Z0, Z1, Y0, Y1 = -201.0, -142.0, 14.0, 52.0
caja = cq.Solid.makeBox(200, Y1 - Y0, Z1 - Z0, cq.Vector(-100, Y0, Z0))
PD = []
for p_ in P:
    bb = p_["shape"].BoundingBox()
    if bb.zmax < Z0 or bb.zmin > Z1 or bb.ymax < Y0 or bb.ymin > Y1:
        continue
    q = dict(p_); q["shape"] = p_["shape"].intersect(caja); PD.append(q)
DX0, DY0 = 250.0, 196.0
def d(z, y): return (DX0 + 2 * (z - Z0), DY0 + 2 * (y - Y0))
conjunto(sh, PD, (-1, 0, 0), (0, 0, 1), lambda u, v: d(u, v), plano=((10, 0, 0), (-1, 0, 0)))
sh.line([m(Z0, Y0), m(Z1, Y0), m(Z1, Y1), m(Z0, Y1), m(Z0, Y0)], THIN)
sh.text(m(Z1, 0)[0] + 1, m(0, Y1)[1] + 1, "D", 5, ha="left")
sh.text(d((Z0 + Z1) / 2, 0)[0], d(0, Y1)[1] + 3, "D (2:1)", 5)
sh.centerline(d(Z0 - 2, 33), d(Z1 + 2, 33))
from ensamble_util import globo, globos_apilados, lista_partes
yt, yb = 283.0, 181.0
for n, obj, cx in ((8, m(-188, 62), 118), (7, m(-90, 110), 140), (6, m(-35, 49.5), 182), (5, m(-24, 44), 198),
                   (2, m(-3, 46), 214), (3, m(-10, 41), 230)):
    globo(sh, obj, (cx, yt), n)
globos_apilados(sh, m(-40, 53), (156, yt), [13, 14])
for n, obj, cx in ((1, m(-90, -3), 132), (4, m(-80, 33), 182), (15, m(-25, 33), 204)):
    globo(sh, obj, (cx, yb), n)
globos_apilados(sh, m(-110, 8), (150, yb), [11, 12])
for n, obj, cy in ((9, d(-174, 25), 262), (10, d(-186, 33.5), 248), (16, d(-173, 38.5), 234)):
    globo(sh, obj, (392, cy), n)
lista_partes(sh, [
    ["1", "1", "PERFIL V-SLOT 2040", "Al 6063-T5 · L = 181", "cortar a medida"],
    ["2", "2", "ALOJAMIENTO DEL RODAMIENTO", "ABS impreso", "VER PLANO O6"],
    ["3", "2", "RODAMIENTO", "MR2010ZZ · 10 × 20 × 6", ""],
    ["4", "1", "EJE BASCULANTE", "AISI 1045 · Ø10 h6", "VER PLANO O1"],
    ["5", "2", "SOPORTE DE LA PLATAFORMA", "ABS impreso", "VER PLANO O4"],
    ["6", "1", "PLACA DEL PIRANÓMETRO", "Al 6061-T6 · e = 3", "VER PLANO O5"],
    ["7", "1", "PIRANÓMETRO", "EKO MS-80", "comercial"],
    ["8", "1", "CAJA DEL SIN FIN", "subconjunto", "VER PLANO E6"],
    ["9", "1", "SOPORTE DEL IMU", "ABS impreso", "VER PLANO O10"],
    ["10", "1", "MÓDULO IMU", "GY-521 (MPU-6050)", "comercial"],
    ["11", "8", "TORNILLO CABEZA BAJA", "M5 × 8", "alojamientos y caja al perfil"],
    ["12", "8", "TUERCA EN T", "M5, ranura 6 (serie 20)", ""],
    ["13", "4", "TORNILLO ALLEN", "ISO 4762 – M3 × 10", "placa–soportes"],
    ["14", "4", "TUERCA HEXAGONAL", "ISO 4032 – M3", ""],
    ["15", "4", "PRISIONERO PUNTA COPA", "ISO 4029 – M4 × 3", "soportes–eje (no visible)"],
    ["16", "2", "PRISIONERO PUNTA COPA", "ISO 4029 – M2 × 2", "IMU–eje"],
])
sh.notes(["NOTAS:", "1. Ejes, tornillos, prisioneros y el piranómetro",
          "   no se cortan (clase 2).", "2. La caja del sin fin (8) se corta en el",
          "   detalle D para ver el soporte del IMU.",
          "3. Prisioneros de los soportes en insertos",
          "   PEM IPFC-M4 (ver .tex); no modelados.",
          "4. Rodamientos 3: rectificar los asientos de",
          "   los alojamientos 2 (perpendicularidad)."], x=25, y=168)
sh.text(405, 182, "BORRADOR — no válido para fabricación", 3.5, ha="right", va="bottom", color="#c00000")
sh.title_block("MECANISMO DE ORIENTACIÓN (ENSAMBLE)", "—", "E5", "1:2", "", fecha="30-11-2026", excepciones=False)
sh.save(HERE / "E5_mecanismo_orientacion_A3")
print("ok")
