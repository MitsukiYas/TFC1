"""Lista de partes del ensamble de elevacion (E4) y correspondencia con las piezas del STEP."""
import json, re
from pathlib import Path
HERE = Path(__file__).resolve().parent
MOD = HERE / "modelos" / "ensamble"

# (REF, prefijo del nombre en el STEP, DENOMINACION, DESIGNACION Y DATOS TECNICOS, OBSERVACIONES, corte, angulo, espaciado)
# Orden (clase 7-8, p. 152): subconjuntos -> partes mayores -> partes menores, siguiendo el orden de montaje.
PARTES = [
    (1, "PLACA BASE ELEVACIÓN", "PLACA BASE", "Al 6061-T6, e = 5", "VER PLANO L11", True, 45, 2.5),
    (2, "PLACA MOTOR ELEVACIÓN", "PLACA MOTOR", "Al 6061-T6, e = 5", "VER PLANO L12", True, -45, 2.5),
    (3, "V2020 - 246", "PERFIL V-SLOT 20 × 20", "Al, L = 246", "cortar a medida", True, -45, 3.5),
    (4, "V2020 - 218.9", "PERFIL V-SLOT 20 × 20", "Al, L = 218,9", "cortar a medida", True, 45, 3.5),
    (5, "BRAZO MOTOR INFERIOR", "BRAZO MOTOR INFERIOR", "Al 6061-T6, tubo 31,75 × 25,4 × 2", "VER PLANO L1", True, 45, 1.5),
    (6, "BRAZO LIBRE INFERIOR", "BRAZO LIBRE INFERIOR", "Al 6061-T6, tubo 31,75 × 25,4 × 2", "VER PLANO L2", True, 45, 1.5),
    (7, "BRAZO LIBRE SUPERIOR", "BRAZO LIBRE SUPERIOR", "Al 6061-T6, tubo 31,75 × 25,4 × 2", "VER PLANO L3", True, 45, 1.5),
    (8, "BARRA CONEXION BRAZOS", "TRAVESAÑO", "Al 6061-T6, tubo 31,75 × 25,4 × 2", "VER PLANO L9", True, -45, 1.5),
    (9, "CARTELA T", "CARTELA EN T", "Al 6061-T6, e = 3", "VER PLANO L10", True, 45, 1.0),
    (10, "ACOPLADOR BLOQUE ORIENTACION", "ACOPLADOR EN U", "Al 5052-H32, e = 3", "VER PLANO L8", True, -45, 1.5),
    (11, "PASADOR BASE", "PASADOR BASE", "AISI 4140, Ø7,87", "VER PLANO L4", False, 0, 0),
    (12, "PASADOR MOTOR", "PASADOR MOTOR", "AISI 4140, Ø7,87", "VER PLANO L5", False, 0, 0),
    (13, "PASADOR LIBRE", "PASADOR LIBRE", "AISI 4140, Ø7,87", "VER PLANO L6", False, 0, 0),
    (14, "EJE CONECTOR", "EJE CONECTOR", "AISI 1045", "VER PLANO L7", False, 0, 0),
    (15, "CASQUILLO RESORTES", "CASQUILLO DE LOS RESORTES", "POM-C", "VER PLANO L13", True, -45, 1.0),
    (16, "L SOPORTE BRAZO RESORTE", "SOPORTE EN L DEL RESORTE", "Al 6061-T6", "VER PLANO L14", True, -45, 1.0),
    (17, "VARILLA TRANSVERSAL", "VARILLA TRANSVERSAL", "AISI 1045 zincado, Ø8", "VER PLANO L15", False, 0, 0),
    (18, "VARILLA DE ANCLAJE", "VARILLA DE ANCLAJE", "AISI 1045 zincado, Ø8", "VER PLANO L16", False, 0, 0),
    (19, "NMRVS40-G50-D14", "MOTORREDUCTOR SIN FIN", "NMRVS40, i = 50, salida Ø14", "comercial", True, 45, 3.0),
    (20, "34HS31-6004S", "MOTOR PASO A PASO", "NEMA 34, 34HS31-6004S", "comercial", False, 0, 0),
    (21, "FLANGED HUB 14MM", "CUBO CON BRIDA", "agujero Ø14", "comercial", True, -45, 1.0),
    (22, "CHUMACERA KFL08", "CHUMACERA DE BRIDA", "KFL08 (Ø8)", "comercial", False, 0, 0),
    (23, "SPRING LTL135T 03", "RESORTE DE TORSIÓN IZQ.", "LTL135T 03", "comercial", False, 0, 0),
    (24, "SPRING LTR135T 03", "RESORTE DE TORSIÓN DER.", "LTR135T 03", "comercial", False, 0, 0),
    (25, "CHAVETA 5X5X20", "CHAVETA", "DIN 6885 A 5 × 5 × 20", "", False, 0, 0),
    (26, "CHAVETA 6X6X40", "CHAVETA", "DIN 6885 A 6 × 6 × 40", "", False, 0, 0),
    (27, "DIN471 D18", "ANILLO DE RETENCIÓN", "DIN 471 – 18 × 1,2", "", False, 0, 0),
    (28, "SEPARADOR 27.75", "SEPARADOR", "Ø8 / Ø5,4 × 8", "comercial", False, 0, 0),
    (29, "SEPARADOR M8X26", "SEPARADOR", "Ø12 / Ø8,5 × 26", "comercial", False, 0, 0),
    (30, "BRACKET ESQUINA 20X20X17", "ESCUADRA DE ESQUINA", "20 × 20 × 17, serie 20", "comercial", False, 0, 0),
    (31, "CORNER FLAT FITTING", "ESCUADRA PLANA", "60 × 60 × 2, serie 20", "comercial", False, 0, 0),
    (32, "ALLEN BOLT M5X45", "TORNILLO ALLEN", "ISO 4762 – M5 × 45", "cartelas", False, 0, 0),
    (33, "ALLEN BOLT M5X12", "TORNILLO ALLEN", "ISO 4762 – M5 × 12", "soportes en L", False, 0, 0),
    (34, "ALLEN BOLT M5X10", "TORNILLO ALLEN", "ISO 4762 – M5 × 10", "chumaceras", False, 0, 0),
    (35, "ALLEN BOLT M6X25", "TORNILLO ALLEN", "ISO 4762 – M6 × 25", "motorreductor", False, 0, 0),
    (36, "ALLEN BOLT M3X8", "TORNILLO ALLEN", "ISO 4762 – M3 × 8", "cubo con brida", False, 0, 0),
    (37, "LOW PROFILE BOLT M5X8", "TORNILLO CABEZA BAJA", "M5 × 8", "perfiles / escuadras", False, 0, 0),
    (38, "LOW PROFILE BOLT M5X10", "TORNILLO CABEZA BAJA", "M5 × 10", "placas", False, 0, 0),
    (39, "LOW PROFILE BOLT M5X12", "TORNILLO CABEZA BAJA", "M5 × 12", "placas", False, 0, 0),
    (40, "NUT M5", "TUERCA HEXAGONAL", "ISO 4032 – M5", "", False, 0, 0),
    (41, "LOCK NUT M5", "TUERCA AUTOBLOCANTE", "ISO 10511 – M5", "cartelas", False, 0, 0),
    (42, "NUT M6", "TUERCA HEXAGONAL", "ISO 4032 – M6", "motorreductor", False, 0, 0),
    (43, "NUT M8", "TUERCA HEXAGONAL", "ISO 4032 – M8", "pasadores", False, 0, 0),
    (44, "NUT M3", "TUERCA HEXAGONAL", "ISO 4032 – M3", "cubo con brida", False, 0, 0),
    (45, "T-NUT S20 M5", "TUERCA EN T", "M5, ranura 6 (serie 20)", "", False, 0, 0),
    (46, "ARANDELA M5 DIN 125A", "ARANDELA", "DIN 125 A – 5,3", "", False, 0, 0),
    (47, "ARANDELA M8 DIN 125 A", "ARANDELA", "DIN 125 A – 8,4", "", False, 0, 0),
    (48, "HANDLE NUT M6", "PERILLA ROSCADA", "M8 (ver nota 3)", "comercial", False, 0, 0),
    (49, "GRUB SCREW M2X2", "PRISIONERO", "ISO 4029 – M2 × 2", "chumaceras", False, 0, 0),
]
EXCLUIR = ("VIGA V-SLOT 2040",)          # pertenece al subsistema de orientacion (E5)


def instancias():
    idx = json.load(open(MOD / "indice.json"))
    out = {}
    for x in idx:
        base = re.sub(r":\d+$", "", x["name"])
        if base.startswith(EXCLUIR):
            continue
        ref = next(p[0] for p in PARTES if p[1] == base)
        out.setdefault(ref, []).append(x["file"])
    return out
