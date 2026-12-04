"""Lista de partes del ensamble del mecanismo de direccion izquierdo (E3) y correspondencia con el STEP.

Fuente: modelos/direccion/MECANISMO_DIRECCION_IZQUIERDO_V2.step (Inventor, 2026-12-02), separado por
piezas en modelos/direccion/pNNN.brep + indice.json. Ejes del modelo: y vertical, z hacia la rueda.
Eje del pivote en el plano x = 0, por (0; 15,70; 160,76), direccion (0; -0,965; 0,261) -> 15,1 grados.
Eje de la rueda: (x, y) = (0; -97,60), paralelo a z.
"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
MOD = HERE / "modelos" / "direccion"
EJE_RUEDA = (0.0, -97.60)
PIVOTE_P = (0.0, 15.70, 160.76)
PIVOTE_D = (0.0, -0.965, 0.261)

# (REF, prefijos del nombre en el STEP, DENOMINACION, DESIGNACION Y DATOS TECNICOS, OBSERVACIONES, corte, angulo, espaciado)
PARTES = [
    (1, ("SOPORTE PIVOTE",), "SOPORTE DE PIVOTE SOLDADO", "AISI 1018 HR, soldado", "VER PLANO F2", True, 45, 2.5),
    (2, ("MANGUETA",), "MANGUETA SOLDADA", "AISI 1018 HR, soldada", "VER PLANO K1", True, -45, 2.5),
    (3, ("PASADOR INFERIOR",), "PASADOR INFERIOR", "AISI 1045, Ø8", "VER PLANO K2", False, 0, 0),
    (4, ("PASADOR SUPERIOR",), "EJE-BRIDA SUPERIOR", "AISI 1045, Ø10 / Ø8", "VER PLANO K3", False, 0, 0),
    (5, ("ESPIGA FIJA",), "ESPIGA FIJA", "AISI 1045, Ø14 / Ø10", "VER PLANO K5", False, 0, 0),
    (6, ("CUBO-BRIDA",), "CUBO-BRIDA DELANTERO", "Al 6061-T6", "VER PLANO K6", True, 45, 1.8),
    (7, ("PLACA DE MONTAJE SERVO",), "PLACA DE MONTAJE DEL SERVO", "Al 6061-T6", "VER PLANO K7", True, -45, 1.8),
    (8, ("SERVO RDS",), "SERVOMOTOR", "Dsservo RDS3225", "comercial", False, 0, 0),
    (9, ("Rim", "Tire"), "RUEDA", "Ø200 × 40, núcleo 10, agujero Ø25", "comercial", True, -45, 2.5),
    (10, ("BUJE 10X12X12",), "BUJE CON BRIDA", "GGB BB1012DP4", "comercial", True, -45, 1.8),
    (11, ("BUJE 8X10X9.5",), "BUJE CON BRIDA", "GGB BB0810DP4", "comercial", True, 45, 1.8),
    (12, ("RODAMIENTO 6800",), "RODAMIENTO RÍGIDO DE BOLAS", "NTN 6800-2RS (10 × 19 × 5)", "comercial", True, -45, 1.8),
    (13, ("CHAVETA 2X2X8",), "CHAVETA", "DIN 6885 A 2 × 2 × 8", "", False, 0, 0),
    (14, ("PASADOR 3X18",), "PASADOR CILÍNDRICO", "DIN 6325 – Ø3 × 18", "", False, 0, 0),
    (15, ("SEPARADOR HEXAGONAL",), "SEPARADOR HEXAGONAL", "M4 × 12, macho-hembra", "comercial", False, 0, 0),
    (16, ("ISO-10642 BOLT M4X8",), "TORNILLO AVELLANADO", "ISO 10642 – M4 × 8 – A2-70", "", False, 0, 0),
    (17, ("SELF TAPPING SCREW M3X8",), "TORNILLO AUTORROSCANTE", "ISO 1478 – ST2,9 × 8 – A2-70", "fija el horn a ref. 4", False, 0, 0),
    (18, ("ALLEN BOLT M3X8",), "TORNILLO CILÍNDRICO HEX. INT.", "ISO 4762 – M3 × 8 – A2-70", "", False, 0, 0),
    (19, ("NUT M3",), "TUERCA HEXAGONAL", "ISO 4032 – M3 – A2-70", "", False, 0, 0),
    (20, ("ALLEN BOLT M5X10",), "TORNILLO CILÍNDRICO HEX. INT.", "ISO 4762 – M5 × 10 – A2-70", "", False, 0, 0),
    (21, ("ARANDELA M5",), "ARANDELA", "DIN 125 A – 5,3 – A2", "", False, 0, 0),
    (22, ("ALLEN BOLT M5X20",), "TORNILLO CILÍNDRICO HEX. INT.", "ISO 4762 – M5 × 20 – A2-70", "", False, 0, 0),
    (23, ("NUT M5",), "TUERCA HEXAGONAL", "ISO 4032 – M5 – A2-70", "", False, 0, 0),
    (24, ("LOW PROFILE BOLT M5X10",), "TORNILLO CABEZA BAJA", "DIN 7984 – M5 × 10 – A2-70", "", False, 0, 0),
    (25, ("T-NUT S20 M5",), "TUERCA EN T", "M5, ranura 6 (serie 20) – A2-70", "comercial", False, 0, 0),
]
RODAMIENTOS = {12}


def indice():
    return json.load(open(MOD / "indice.json", encoding="utf-8"))


def instancias():
    out = {p[0]: [] for p in PARTES}
    for d in indice():
        for p in PARTES:
            if d["name"].startswith(p[1]):
                out[p[0]].append(d["file"]); break
        else:
            raise ValueError("pieza sin REF: " + d["name"])
    return out
