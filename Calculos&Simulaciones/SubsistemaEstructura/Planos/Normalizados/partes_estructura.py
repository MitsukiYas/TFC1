"""Lista de partes del ensamble de la estructura (E1) y correspondencia con las piezas del STEP.

Fuente: modelos/estructura/SOPORTE_ELECTRONICA.step (Inventor, 2026-12-02), separado por piezas en
modelos/estructura/pNNN.brep + indice.json. Ejes del modelo: y vertical (arriba), x transversal,
z longitudinal. Incluye la base de la elevacion (2 x 2040 de 340 + 2 x 2020 de 50).
"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
MOD = HERE / "modelos" / "estructura"

# (REF, prefijos del nombre en el STEP, DENOMINACION, DESIGNACION Y DATOS TECNICOS, OBSERVACIONES, corte, angulo, espaciado)
PARTES = [
    (1, ("V2020 - 460",), "PERFIL V-SLOT 20 × 20", "Al 6063-T5, L = 460", "cortar a medida", True, 45, 3.5),
    (2, ("V2020 - 360",), "PERFIL V-SLOT 20 × 20", "Al 6063-T5, L = 360", "cortar a medida", True, -45, 3.5),
    (3, ("V2020 - 328",), "PERFIL V-SLOT 20 × 20", "Al 6063-T5, L = 328", "cortar a medida", True, 45, 3.5),
    (4, ("V2020 - 260",), "PERFIL V-SLOT 20 × 20", "Al 6063-T5, L = 260", "cortar a medida", True, -45, 3.5),
    (5, ("V2020 - 220",), "PERFIL V-SLOT 20 × 20", "Al 6063-T5, L = 220", "cortar a medida", True, 45, 3.5),
    (6, ("V2020 - 219",), "PERFIL V-SLOT 20 × 20", "Al 6063-T5, L = 218,9", "cortar a medida", True, -45, 3.5),
    (7, ("V2020 - 121",), "PERFIL V-SLOT 20 × 20", "Al 6063-T5, L = 121,1", "cortar a medida", True, 45, 3.5),
    (8, ("V-SLOT 2040 340",), "PERFIL V-SLOT 20 × 40", "Al 6063-T5, L = 340", "base de elevación", True, -45, 3.5),
    (9, ("V2020 - 50",), "PERFIL V-SLOT 20 × 20", "Al 6063-T5, L = 50", "base de elevación", True, 45, 3.5),
    (10, ("SOPORTE ENCLOSURE A",), "SOPORTE DE GABINETE EN L", "Al 5052-H32, e = 3", "VER PLANO F3", True, 45, 2.0),
    (11, ("PLACA BASE BATERÍA",), "PLACA BASE DE BATERÍA", "Al 5052-H32, e = 4", "VER PLANO F4", True, -45, 2.0),
    (12, ("SPCP182505B", "SPCG182505L"), "GABINETE (DERECHO)", "Ensto SPCP182510G", "comercial", False, 0, 0),
    (13, ("SABP182505B", "SABG182505L"), "GABINETE (IZQUIERDO)", "SABP182510G", "comercial", False, 0, 0),
    (14, ("DABP122007B", "DABG122002L"), "GABINETE DE LA BATERÍA", "Ensto DABP122009G", "comercial", False, 0, 0),
    (15, ("CORNER_JOINT",), "ESCUADRA DE UNIÓN INTERNA", "Al, serie 20, 20 × 20", "comercial", False, 0, 0),
    (16, ("CORNER FLAT FITTING",), "PLACA DE UNIÓN EN L", "60 × 60 × 2, serie 20", "comercial", False, 0, 0),
    (17, ("LOW PROFILE BOLT M5X8",), "TORNILLO CABEZA BAJA", "DIN 7984 – M5 × 8 – A2-70", "escuadras, placas, F4", False, 0, 0),
    (18, ("LOW PROFILE BOLT M5X10",), "TORNILLO CABEZA BAJA", "DIN 7984 – M5 × 10 – A2-70", "soportes F3", False, 0, 0),
    (19, ("T-NUT S20 M5",), "TUERCA EN T", "M5, ranura 6 (serie 20) – A2-70", "comercial", False, 0, 0),
    (20, ("ALLEN BOLT M4X70",), "TORNILLO CILÍNDRICO HEX. INT.", "ISO 4762 – M4 × 70 – A2-70", "gabinetes 12, 13", False, 0, 0),
    (21, ("NUT M4",), "TUERCA HEXAGONAL", "ISO 4032 – M4 – A2-70", "", False, 0, 0),
    (22, ("VARILLA ROSCADA M3X90",), "VARILLA ROSCADA", "DIN 975 – M3 × 90 – A2-70", "gabinete 14", False, 0, 0),
    (23, ("NUT M3",), "TUERCA HEXAGONAL", "ISO 4032 – M3 – A2-70", "", False, 0, 0),
]
SUBCONJ = {12, 13, 14}           # gabinetes: cuerpo + tapa = 1 unidad
TORNILLERIA = {17, 18, 19, 20, 21, 22, 23}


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
