"""Plano de ensamble (borrador) E5: mecanismo de orientacion del piranometro, segun 1MTR03 (clases 1, 2, 7-8).
Primer diedro (ISO-E): vista desde +z (izquierda) y corte longitudinal A-A por el eje basculante (x = 10) a 1:2;
corte transversal parcial B-B (z = -23) a 1:1 mostrando las uniones atornilladas (11-15);
detalle C (2:1) del extremo con el soporte del IMU (9), modulo IMU (10) y prisioneros M2 (16).
Ejes (en corte longitudinal), tornillos, tuercas, prisioneros y piranometro no se cortan; rodamientos segun ISO 8826-1."""
import math
import cadquery as cq
from ensamble_util import cargar, conjunto, globo, globos_apilados, lista_partes, HERE
from plano_pucp import Sheet, THICK, THIN

def L(n, **k):
    d = dict(shape=cargar(n)); d.update(k); return d

gb = ["CARCASA_WORM_GEAR_BOX_ORIENTACIÓN_1", "TAPA_CARCASA_GEAR_BOX_ORIENTACIÓN_1", "SOPORTE_WORM_GEAR_BOX_ORIENTACIÓN_1",
      "NEMA17_17HS19-2004S1_1", "nuevo_sinfin", "WORM_WHEEL_ORIENTACIÓN_1", "RODAMIENTO_F688-2RS_1", "RODAMIENTO_MR125ZZ_1"] + \
     [f"SELF_TAPPING_SCREW_M3X16_{i}" for i in (3, 4, 5, 6)] + [f"SELF_TAPPING_SCREW_M2.5X8_{i}" for i in (5, 6, 7, 8)]

P = [L("VIGA_V-SLOT_2040_181_1.brep", ang=45, esp=2.5),
     L("COJINETE_MR2010ZZ_1.brep", ang=-45, esp=2.0), L("COJINETE_MR2010ZZ_2.brep", ang=-45, esp=2.0),
     L("RODAMIENTO_MR2010ZZ_1.brep", rodamiento=True), L("RODAMIENTO_MR2010ZZ_2.brep", rodamiento=True),
     L("EJE_ORIENTACIÓN_1.brep", corte=False),
     L("SOPORTE_PLATAFORMA_ORIENTACIÓN_1.brep", ang=45, esp=2.0), L("SOPORTE_PLATAFORMA_ORIENTACIÓN_2.brep", ang=45, esp=2.0),
     L("PLATAFORMA_MONTAJE_PIRANÓMETRO_1.brep", ang=-45, esp=1.8),
     L("SOPORTE_IMU_EN_EJE_1.brep", ang=-45, esp=2.0), L("GY-521_1.brep", corte=False),
     L("PIRANÓMETRO_MS_80_1.brep", corte=False)]
P += [L(f"LOW_PROFILE_BOLT_M5X8_{i}.brep", corte=False) for i in range(1, 9)]
P += [L(f"T-NUT_S20_M5_{i}.brep", corte=False) for i in range(1, 9)]
P += [L(f"ALLEN_BOLT_M3X10_{i}.brep", corte=False) for i in range(1, 5)]
P += [L(f"NUT_M3_{i}.brep", corte=False) for i in range(1, 5)]
P += [L(f"GRUB_SCREW_M4X3_{i}.brep", corte=False) for i in range(1, 5)]
P += [L(f"GRUB_SCREW_M2X2_{i}.brep", corte=False) for i in (1, 2)]

CORTE_GB = {
    "CARCASA_WORM_GEAR_BOX_ORIENTACIÓN_1": dict(ang=45, esp=2.5),
    "TAPA_CARCASA_GEAR_BOX_ORIENTACIÓN_1": dict(ang=-45, esp=2.5),
    "SOPORTE_WORM_GEAR_BOX_ORIENTACIÓN_1": dict(ang=-45, esp=2.5),
    "WORM_WHEEL_ORIENTACIÓN_1": dict(ang=45, esp=2.2),
    "RODAMIENTO_F688-2RS_1": dict(rodamiento=True),
    "RODAMIENTO_MR125ZZ_1": dict(rodamiento=True),
}
P += [L(n + ".brep", **CORTE_GB[n]) if n in CORTE_GB else L(n + ".brep", corte=False) for n in gb]

sh = Sheet()
S = 0.5

# ---------------------------------------------------------------- vista desde +z (izquierda, 1:2)
EX0, EY0 = 62.0, 196.0
def e(x, y): return (EX0 + S * (x - 10), EY0 + S * (y + 10))
conjunto(sh, P, (0, 0, 1), (1, 0, 0), lambda u, v: e(u, v))
sh.centerline(e(-44, 33), e(68, 33))
sh.centerline(e(10, -13), e(10, 141))
sh.section_arrows(e(10, 142), (0, 1), (1, 0), "A", gap=5.0)
sh.section_arrows(e(10, -12), (0, -1), (1, 0), "A", gap=5.0)
# cotas envolventes en vista izquierda: altura total (148) y ancho total (131,45) bien debajo de la letra A
sh.vdim(e(0, -10)[1], e(0, 138)[1], e(-10, -10)[0], e(10, 138)[0], 29.0, "148")
sh.hdim(e(-41, 0)[0], e(90.45, 0)[0], e(-41, 95)[1], e(90.45, 25)[1], 172.0, "131,45")

# ---------------------------------------------------------------- corte A-A (plano x = 10, desde -x, 1:2)
MX0, MY0 = 132.0, 196.0
def m(z, y): return (MX0 + S * (z + 201), MY0 + S * (y + 10))
conjunto(sh, P, (-1, 0, 0), (0, 0, 1), lambda u, v: m(u, v), plano=((10, 0, 0), (-1, 0, 0)))
sh.centerline(m(-204, 33), m(3, 33))
sh.text(m(-122, 0)[0], 270.0, "A–A", 5)
# cota envolvente longitudinal total (201) bien debajo de la letra B
sh.hdim(m(-201, 0)[0], m(0, 0)[0], m(-201, 18)[1], m(0, -10)[1], 172.0, "201")
# plano de corte B-B en z = -23 (soporte plataforma 1, prisioneros 15, tornillos 11-14), extremos fuera del conjunto
sh.section_arrows(m(-23, 126), (0, 1), (-1, 0), "B", gap=4.5)
sh.section_arrows(m(-23, -12), (0, -1), (-1, 0), "B", gap=4.5)

# ---------------------------------------------------------------- detalle C (2:1) del extremo IMU (circunferencia fina, clase 1 p. 52)
CZ, CY, CR = -176.5, 34.0, 19.5
sh.circle(m(CZ, CY), 2 * S * CR, THIN)
sh.text(m(CZ, CY)[0] - S * CR - 2.0, m(CZ, CY)[1] + S * CR + 1.0, "C", 5, ha="right")

# Recorte 3D cilindrico exacto de radio CR alrededor de (CY, CZ) para que el achurado respete el contorno de cada pieza
cil_c = cq.Solid.makeCylinder(CR, 200, cq.Vector(-100, CY, CZ), cq.Vector(1, 0, 0))
PC = []
for p_ in P:
    bb = p_["shape"].BoundingBox()
    if bb.zmax < CZ - CR or bb.zmin > CZ + CR or bb.ymax < CY - CR or bb.ymin > CY + CR:
        continue
    inter = p_["shape"].intersect(cil_c)
    if inter.Volume() < 1e-6:
        continue
    q = dict(p_)
    q["shape"] = inter
    if q.get("esp"):
        q["esp"] = max(2.2, q["esp"])
    PC.append(q)

DXC, DYC = 330.0, 224.0
def d(z, y): return (DXC + 2.0 * (z - CZ), DYC + 2.0 * (y - CY))
conjunto(sh, PC, (-1, 0, 0), (0, 0, 1), lambda u, v: d(u, v), plano=((10, 0, 0), (-1, 0, 0)),
         clip_circle=(DXC, DYC, 2.0 * CR))
sh.centerline(d(CZ - CR + 1, 33), d(CZ + CR - 1, 33))
sh.text(DXC, DYC + 2.0 * CR + 4.5, "C (2:1)", 5)

# ---------------------------------------------------------------- corte transversal parcial B-B (z = -23, escala 1:1)
# Muestra claramente prisioneros M4 (15) en soporte (5)-eje (4), tornillos M3 + tuerca (13, 14) y M5 + tuerca en T (11, 12).
# En corte transversal el eje (4) SI se achura (clase 2, p. 11).
BX0, BY0 = 86.0, 74.0
def b(x, y): return (BX0 + 1.0 * (x - 10), BY0 + 1.0 * (y + 10))
caja_b = cq.Solid.makeBox(64, 72, 18, cq.Vector(-22, -12, -31.5))
PB = []
for p_ in P:
    bb = p_["shape"].BoundingBox()
    if bb.zmax < -31.5 or bb.zmin > -13.5 or bb.ymax < -12 or bb.ymin > 60 or bb.xmax < -22 or bb.xmin > 42:
        continue
    if bb.ymax > 100:
        continue
    q = dict(p_)
    if abs(bb.xmin - 5.0) < 0.2 and abs(bb.xmax - 15.0) < 0.2 and abs(bb.ymin - 28.0) < 0.2 and abs(bb.ymax - 38.0) < 0.2:
        q["corte"] = True; q["ang"] = -45; q["esp"] = 1.8
    q["shape"] = p_["shape"].intersect(caja_b)
    PB.append(q)

conjunto(sh, PB, (0, 0, 1), (1, 0, 0), lambda u, v: b(u, v), plano=((0, 0, -23.0), (0, 0, 1)))
sh.centerline(b(-20, 33), b(40, 33))
sh.centerline(b(10, -13), b(10, 58))
sh.text(b(10, 0)[0], b(0, 58)[1] + 4.0, "B–B (1:1)", 5)

# ---------------------------------------------------------------- globos ISO 6433 (alineados, lineas inclinadas, sin cruces)
yt = 281.0
for n, obj, cx in (
    (8, m(-189, 52), 124),
    (7, m(-96, 108), 144),
    (6, m(-52, 49.5), 184),
    (5, m(-25, 43), 200),
    (3, m(-10, 40.5), 236),
    (2, m(-3.5, 45), 252),
):
    globo(sh, obj, (cx, yt), n)

yb = 160.0
for n, obj, cx in (
    (1, m(-135, -3), 148),
    (4, m(-75, 33), 184),
):
    globo(sh, obj, (cx, yb), n)

# En Detalle C (2:1) — cero cruces, punto exacto dentro de cada pieza
globo(sh, d(-186, 35.2), (275, 250), 10)
globo(sh, d(-172.0, 39.0), (384, 252), 16)
globo(sh, d(-172.0, 27.5), (384, 210), 9)

# En Corte B-B (1:1) — columna alineada a la derecha con lineas inclinadas (≠ 0° y 90°)
globos_apilados(sh, b(21.0, 52.2), (144, 146), [13, 14])
globo(sh, b(16.5, 33.0), (144, 126), 15)
globos_apilados(sh, b(20.0, 7.2), (144, 82), [11, 12])

# ---------------------------------------------------------------- lista de partes (180 mm exact, ISO 7573)
y_bom = lista_partes(sh, [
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
    ["11", "8", "TORNILLO CABEZA BAJA", "DIN 7984 – M5 × 8 – A2-70", "alojamientos y caja al perfil"],
    ["12", "8", "TUERCA EN T", "M5, ranura 6 (serie 20) – A2-70", ""],
    ["13", "4", "TORNILLO CILÍNDRICO HEX. INT.", "ISO 4762 – M3 × 10 – A2-70", "placa–soportes"],
    ["14", "4", "TUERCA HEXAGONAL", "ISO 4032 – M3 – A2-70", ""],
    ["15", "4", "PRISIONERO PUNTA COPA", "ISO 4029 – M4 × 3 – A2-70", "soportes–eje"],
    ["16", "2", "PRISIONERO PUNTA COPA", "ISO 4029 – M2 × 2 – A2-70", "IMU–eje"],
])

sh.notes([
    "NOTAS:",
    "1. El piranómetro (7) se representa sin cortar.",
    "2. Los prisioneros (15) roscan en insertos roscados",
    "   PEM IPFC-M4 en los soportes (5), aún no modelados.",
    "3. La caja del sin fin (8) se corta en A–A y C para",
    "   mostrar la interfaz con el eje (4) y el IMU (9, 10).",
], x=25, y=52)

sh.text(408, y_bom + 2.5, "BORRADOR — no válido para fabricación", 3.5, ha="right", va="bottom", color="#c00000")
sh.title_block("MECANISMO DE ORIENTACIÓN (ENSAMBLE)", "—", "E5", "1:2", "—", fecha="30-11-2026", excepciones=False)
sh.save(HERE / "E5_mecanismo_orientacion_A3")
print("ok E5")
