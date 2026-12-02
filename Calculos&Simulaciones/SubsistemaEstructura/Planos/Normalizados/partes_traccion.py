"""Lista de partes del ensamble de traccion trasera (E2) y correspondencia con las piezas del STEP.

Fuente: modelos/traccion/MECANISMO_TRACCION_V2.step (Inventor, 2026-12-02), separado por piezas en
modelos/traccion/pNNN.brep + indice.json. Eje del semieje: x = -9,32, y = 11,63, paralelo a z.
"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
MOD = HERE / "modelos" / "traccion"
EJE = (-9.32, 11.63)            # (x, y) del eje del semieje

# (REF, prefijos del nombre en el STEP, DENOMINACION, DESIGNACION Y DATOS TECNICOS, OBSERVACIONES, corte, angulo, espaciado)
# Orden (clase 7-8): subconjunto comercial -> partes propias mayores -> comerciales -> elementos de union.
PARTES = [
    (1, ("SOPORTE RODAMIENTO SEMIEJE",), "SOPORTE DE RODAMIENTOS", "Al 6061-T6", "VER PLANO T1", True, 45, 2.5),
    (2, ("SOPORTE MOTOR L",), "SOPORTE DE MOTOR EN L", "Al 6061-T6, e = 4", "VER PLANO F1", True, -45, 2.0),
    (3, ("SEMIEJE",), "SEMIEJE", "AISI 1045, Ø12 × 112", "VER PLANO T2", False, 0, 0),
    (4, ("BRIDA RUEDA",), "BRIDA DE ARRASTRE", "Al 6061-T6", "VER PLANO T3", True, -45, 1.5),
    (5, ("CHP-42GP-775",), "MOTORREDUCTOR CON ENCODER", "CHP-42GP-775-02, 24 V, i = 67", "comercial", False, 0, 0),
    (6, ("ACOPLE",), "ACOPLE RÍGIDO", "Ø20 × 30, agujeros Ø8 / Ø12", "comercial", True, 45, 1.0),
    (7, ("RODAMIENTO 6001",), "RODAMIENTO RÍGIDO DE BOLAS", "SKF 6001-2RS (12 × 28 × 8)", "comercial", True, -45, 1.0),
    (8, ("Rim", "Tire"), "RUEDA", "Ø200 × 40, núcleo 10, agujero Ø25", "comercial", True, 45, 2.5),
    (9, ("CHAVETA",), "CHAVETA", "DIN 6885 A 4 × 4 × 16", "", False, 0, 0),
    (10, ("NUT M12",), "TUERCA HEXAGONAL", "M12, m = 10", "", False, 0, 0),
    (11, ("ALLEN BOLT M5X20",), "TORNILLO ALLEN", "ISO 4762 M5 × 20", "", False, 0, 0),
    (12, ("NUT M5",), "TUERCA HEXAGONAL", "M5, s = 8, m = 4", "", False, 0, 0),
    (13, ("SELF TAPPING SCREW M4X12",), "TORNILLO AUTORROSCANTE", "M4 × 12", "", False, 0, 0),
    (14, ("GRUB SCREW M4X3",), "PRISIONERO", "M4 × 3", "incluido con ref. 6", False, 0, 0),
    (15, ("LOW PROFILE BOLT M5X10",), "TORNILLO DE CABEZA BAJA", "M5 × 10", "", False, 0, 0),
    (16, ("LOW PROFILE BOLT M5X12",), "TORNILLO DE CABEZA BAJA", "M5 × 12", "", False, 0, 0),
    (17, ("T-NUT S20 M5",), "TUERCA EN T", "M5, serie 20", "comercial", False, 0, 0),
]


def indice():
    return json.load(open(MOD / "indice.json", encoding="utf-8"))


def instancias():
    """REF -> lista de archivos .brep. Las piezas internas del motorreductor van con la ref. 5."""
    out = {p[0]: [] for p in PARTES}
    for d in indice():
        if "CHP-42GP-775-02" in d["path"]:
            out[5].append(d["file"]); continue
        for p in PARTES:
            if d["name"].startswith(p[1]):
                out[p[0]].append(d["file"]); break
        else:
            raise ValueError("pieza sin REF: " + d["name"])
    return out
