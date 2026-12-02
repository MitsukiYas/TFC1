"""Plano de ensamble (borrador) E1: estructura de soporte, segun 1MTR03 (clase 1, clase 2 y clase 7-8).

Hoja 1: lista de partes en hoja aparte (clase 7-8: lista extensa), encabezados arriba, version simplificada
        del curso: REF, CANT, DENOMINACION, DESIGNACION Y DATOS TECNICOS, OBSERVACIONES.
Hoja 2: vistas generales en primer diedro a 1:5 (lateral derecha como principal, superior debajo y posterior a
        la derecha), globos (ISO 6433) de las partes mayores y cotas de montaje. Tornilleria simplificada: no se
        dibuja en las vistas generales (decision del autor del plano, ver nota).
Hoja 3: corte A-A por x = 300 mm (plano de los tornillos de los soportes F3), a 1:2, con globos de las partes
        menores. Elementos comerciales y tornilleria sin cortar (clase 2).
Fuente: modelos/estructura/SOPORTE_ELECTRONICA.step separado en pNNN.brep (indice.json).
Coordenadas del .tex: x = -Z - 46.07 (adelante), y = X + 120.79 (derecha), z = Y + 73.14 (arriba).
Correccion: el tramo 121,1 inferior trasero esta desplazado 1,5 mm en el STEP; se dibuja en su posicion (x = 0).
"""
import math
import pickle
from pathlib import Path

import cadquery as cq
import matplotlib.patches as mpatches
from OCP.BRep import BRep_Builder
from OCP.BRepTools import BRepTools
from OCP.TopoDS import TopoDS_Shape

import partes_estructura as pe
import proyeccion as pr
from plano_pucp import MM2PT, THICK, THIN, Sheet

HERE = Path(__file__).resolve().parent
FECHA = "02-12-2026"
NOMBRE = "ESTRUCTURA DE SOPORTE (ENSAMBLE)"
L041 = (0, (8 * MM2PT, 1 * MM2PT, 0.5 * MM2PT, 1 * MM2PT))
TORN = {17, 18, 19, 20, 21, 22, 23}


def ld(f):
    s = TopoDS_Shape(); BRepTools.Read_s(s, str(pe.MOD / f), BRep_Builder()); return cq.Shape.cast(s)


NOMBRES = {d["file"]: d["name"] for d in pe.indice()}
INST = {}
for r, fs in pe.instancias().items():
    INST[r] = []
    for f in fs:
        s = ld(f)
        if NOMBRES[f].startswith("V2020 - 121") and s.BoundingBox().zmax > -47.0:   # tramo desplazado 1,5 mm
            s = s.translate(cq.Vector(0, 0, 1.5))
        if r in pe.SUBCONJ:                       # gabinete comercial: envolvente simplificada (cuerpo y tapa)
            b = s.BoundingBox()
            s = cq.Solid.makeBox(b.xlen, b.ylen, b.zlen, cq.Vector(b.xmin, b.ymin, b.zmin))
        INST[r].append(s)
INFO = {p[0]: p for p in pe.PARTES}

P = lambda x, y, z: cq.Vector(y - 120.79, z - 73.14, -x - 46.07)      # .tex -> STEP


def dibujar(sh, view, xdir, mapf, plano=None, cache=None, sin=()):
    cf = pe.MOD / f"cache_E1_{cache}.pkl" if cache else None
    if cf is not None and cf.exists():
        vis, secs = pickle.load(open(cf, "rb"))
    else:
        sols, secs = [], []
        for r, ss in INST.items():
            if r in sin:
                continue
            p = INFO[r]
            for s in ss:
                if plano is not None:
                    o, n = cq.Vector(*plano[0]), cq.Vector(*plano[1]).normalized()
                    bb = s.BoundingBox()
                    d = [(cq.Vector(x, y, z) - o).dot(n) for x in (bb.xmin, bb.xmax) for y in (bb.ymin, bb.ymax)
                         for z in (bb.zmin, bb.zmax)]
                    if min(d) > 0:
                        continue
                    if max(d) > 0 and p[5]:                      # piezas comerciales y tornilleria enteras
                        secs.append((pr.section(s, plano[0], plano[1], view, xdir), p[6], p[7]))
                        s = pr.half(s, plano[0], plano[1])
                sols.append(s)
        vis = pr.project(cq.Compound.makeCompound(sols), view, xdir)["vis"]
        if cf is not None:
            pickle.dump((vis, secs), open(cf, "wb"))
    for l in vis:
        sh.line([mapf(*q) for q in l])
    for regs, ang, esp in secs:
        polys = [[mapf(*q) for q in loop] for r in regs for loop in r]
        if polys:
            sh.hatch(polys, spacing=esp, angle=ang)
            for poly in polys:
                sh.line(poly + [poly[0]])


def globo(sh, p_obj, centro, n, r=4.0):
    dx, dy = p_obj[0] - centro[0], p_obj[1] - centro[1]
    L = math.hypot(dx, dy)
    sh.line([(centro[0] + dx / L * r, centro[1] + dy / L * r), p_obj], THIN)
    sh.ax.add_patch(mpatches.Circle(p_obj, 0.6, color="k", zorder=5))
    sh.circle(centro, 2 * r, THIN)
    sh.text(centro[0], centro[1], str(n), 3.5 if n < 10 else 3.2, va="center")


def globos_apilados(sh, p_obj, centro, nums, r=4.0):
    globo(sh, p_obj, centro, nums[0], r)
    for i, n in enumerate(nums[1:], 1):
        c = (centro[0] + 2 * r * i, centro[1])
        sh.circle(c, 2 * r, THIN)
        sh.text(c[0], c[1], str(n), 3.5 if n < 10 else 3.2, va="center")


BORR = lambda sh, x=25, y=282: sh.text(x, y, "BORRADOR — no válido para fabricación", 3.5, ha="left", va="top",
                                       color="#c00000")

# ------------------------------------------------------------------ vistas (STEP) y mapeo al papel (1:5)
S5 = 0.2
VP, XP = (1, 0, 0), (0, 0, -1)          # principal: desde el lado derecho del robot, frente a la derecha
VT, XT = (0, 1, 0), (0, 0, -1)          # superior: debajo de la principal (primer diedro)
VR, XR = (0, 0, 1), (1, 0, 0)           # posterior: desde atras, a la derecha de la principal (primer diedro)
OP, OT, OR = (65, 178), (65, 150), (215, 178)
Pm = lambda u, v: (OP[0] + S5 * (u - 46.07), OP[1] + S5 * (v + 73.14))          # (x, z) del .tex
Tm = lambda u, v: (OT[0] + S5 * (u - 46.07), OT[1] - S5 * (120.79 - v))        # (x, y)
Rm = lambda u, v: (OR[0] + S5 * (u + 120.79), OR[1] + S5 * (v + 73.14))        # (y, z)
pP = lambda x, z: (OP[0] + S5 * x, OP[1] + S5 * z)
pT = lambda x, y: (OT[0] + S5 * x, OT[1] - S5 * y)
pR = lambda y, z: (OR[0] + S5 * y, OR[1] + S5 * z)


def ancla(view, xdir, mapf, x, y, z):
    return mapf(*pr.to2d(P(x, y, z), view, xdir))


# =================================================================== HOJA 2: vistas generales 1:5
def hoja2():
    sh = Sheet()
    dibujar(sh, VP, XP, Pm, cache="principal", sin=TORN)
    dibujar(sh, VT, XT, Tm, cache="superior", sin=TORN)
    dibujar(sh, VR, XR, Rm, cache="posterior", sin=TORN)
    # traza del corte A-A (x = 300) en la vista superior; el observador mira hacia adelante
    xa = pT(300, 0)[0]
    ytop, ybot = pT(0, -8)[1], pT(0, 408)[1]
    sh.line([(xa, ybot), (xa, ytop)], THIN, L041)
    sh.section_arrows((xa, ytop), (0, 1), (1, 0), "A", gap=5)
    sh.section_arrows((xa, ybot), (0, -1), (1, 0), "A", gap=5)
    # cotas: auxiliares (entre paréntesis) y de montaje
    sh.hdim(pP(0, 0)[0], pP(500, 0)[0], pP(0, 0)[1], pP(0, 0)[1], pP(0, 0)[1] - 7, "(500)")
    sh.vdim(pP(0, 0)[1], pP(0, 260)[1], pP(0, 0)[0], pP(0, 260)[0], pP(0, 0)[0] - 7, "(260)")
    sh.vdim(pP(0, 0)[1], pP(0, 174)[1], pP(500, 0)[0], pP(500, 174)[0], pP(500, 0)[0] + 6, "174")
    sh.vdim(pP(0, 0)[1], pP(0, 300)[1], pP(500, 0)[0], pP(90, 300)[0], pP(500, 0)[0] + 13, "(300)")
    sh.hdim(pP(0, 0)[0], pP(132, 0)[0], pP(0, 342)[1], pP(132, 260)[1], pP(0, 342)[1] + 7, "132")
    # superior: travesaños del piso (abajo) y perfiles longitudinales (a la izquierda)
    yb = pT(0, 400)[1]
    sh.hdim(pT(0, 0)[0], pT(66, 0)[0], yb, yb, yb - 20, "66", inside=False)
    sh.hdim(pT(0, 0)[0], pT(500, 0)[0], yb, yb, yb - 28, "(500)")
    xl = pT(0, 0)[0]
    for i, (y, s) in enumerate(((84, "84"), (157, "157"), (223, "223"), (296, "296"), (400, "(400)"))):
        sh.vdim(pT(0, y)[1], pT(0, 0)[1], xl, xl, xl - 7 - 8 * i, s)
    # posterior: largueros de la elevación, poste intermedio y base
    zt = pR(0, 342)[1]
    sh.hdim(pR(0, 0)[0], pR(238.9, 0)[0], pR(0, 260)[1], pR(238.9, 260)[1], zt + 5, "238,9")
    sh.hdim(pR(0, 0)[0], pR(320, 0)[0], pR(0, 260)[1], pR(320, 260)[1], zt + 13, "320")
    sh.hdim(pR(0, 0)[0], pR(400, 0)[0], pR(0, 0)[1], pR(400, 0)[1], pR(0, 0)[1] - 7, "(400)")
    sh.vdim(pR(0, 260)[1], pR(0, 300)[1], pR(340, 0)[0], pR(340, 0)[0], pR(400, 0)[0] + 7, "40")
    # globos de las partes mayores: alineados y ordenados según su pieza para que no se crucen (clase 7-8)
    aP = lambda *p: ancla(VP, XP, Pm, *p)
    aT = lambda *p: ancla(VT, XT, Tm, *p)
    aR = lambda *p: ancla(VR, XR, Rm, *p)
    fila = sorted(((4, aP(490, 400, 100)), (1, aP(300, 400, 250)), (5, aP(142, 400, 200)), (8, aP(80, 400, 290)),
                   (9, aP(45, 340, 290)), (10, aP(250, 400, 21.5)), (12, aP(380, 400, 120))), key=lambda e: e[1][0])
    for i, (r, p) in enumerate(fila):
        globo(sh, p, (60 + 15 * i, 274), r)
    col = sorted(((2, aT(490, 120, 250)), (3, aT(450, 233, 10)), (11, aT(185, 135, 24)), (14, aT(290, 200, 110)),
                  (13, aT(300, 70, 198))), key=lambda e: -e[1][1])
    for i, (r, p) in enumerate(col):
        globo(sh, p, (186, 146 - 14 * i), r)
    fila = sorted(((6, aR(0, 130, 10)), (7, aR(0, 320, 10)), (16, aR(-1, 22.5, 257.5)), (15, aR(10, 31.5, 31.5))),
                  key=lambda e: e[1][0])
    for i, (r, p) in enumerate(fila):
        globo(sh, p, (222 + 18 * i, 276), r)
    BORR(sh, 296, 184)
    sh.notes(["NOTAS:",
              "1. Primer diedro. Corte A–A: hoja 3.",
              "   Lista de partes: hoja 1.",
              "2. Tornillería y tuercas en T no se",
              "   dibujan en estas vistas (representación",
              "   simplificada); ver el corte A–A.",
              "3. Cada escuadra (15) lleva 2 tornillos (17)",
              "   y 2 tuercas en T (19); cada placa (16),",
              "   4 de cada uno.",
              "4. Cotas de montaje a las caras de los",
              "   perfiles; las cotas entre paréntesis",
              "   son auxiliares (ISO 129).",
              "5. El tramo (7) inferior va enrasado con",
              "   la cara trasera.",
              "6. Gabinetes (12, 13, 14) simplificados",
              "   a su envolvente."], x=310, y=174)
    sh.title_block(NOMBRE, "—", "E1", "1:5", "", fecha=FECHA, excepciones=False, hoja="2 DE 3")
    sh.save(HERE / "E1_ensamble_estructura_hoja2_A3")


# =================================================================== HOJA 3: corte A-A 1:2
def hoja3():
    sh = Sheet()
    S = 0.5
    O3 = (42, 112)
    M = lambda u, v: (O3[0] + S * (u + 120.79), O3[1] + S * (v + 73.14))        # (y, z) del .tex
    p3 = lambda y, z: (O3[0] + S * y, O3[1] + S * z)
    dibujar(sh, VR, XR, M, plano=(tuple(P(300, 0, 0)), (0, 0, 1)), cache="corteAA")
    sh.text(p3(200, 0)[0], p3(0, 262)[1] + 6, "A–A (1:2)", 5)
    a = lambda x, y, z: M(*pr.to2d(P(x, y, z), VR, XR))

    def cerca(r, x, y, z):
        """Centro de la instancia de `r` más cercana al punto (x, y, z) del .tex, en el papel."""
        q = P(x, y, z)
        s = min(INST[r], key=lambda s_: (s_.Center() - q).Length)
        return M(*pr.to2d(s.Center(), VR, XR))

    grupos = [([13], a(300, 40, 150)), ([10], a(300, 60, 21.5)), ([1], a(300, 4, 6)), ([18, 19], cerca(18, 300, 10, 19)),
              ([21], cerca(21, 417.5, 124.5, 190.5)), ([14], a(300, 200, 60)), ([22, 23], cerca(23, 384, 254, 18.8)),
              ([11], a(300, 266, 22)), ([3], a(300, 306, 4)), ([20], a(417.5, 270, 190.5)), ([12], a(300, 360, 150)),
              ([15], cerca(15, 468.5, 72.5, 10)), ([17], cerca(17, 468.5, 72.5, 6))]
    xmid = p3(200, 0)[0]
    lados = {"izq": [g for g in grupos if g[1][0] < xmid], "der": [g for g in grupos if g[1][0] >= xmid]}
    for lado, gs in lados.items():
        gs.sort(key=lambda g: -g[1][1])
        y0, paso = 236, (236 - 104) / max(1, len(gs) - 1)
        for k, (refs, pt) in enumerate(gs):
            cx = 26 if lado == "izq" else p3(400, 0)[0] + 16
            if len(refs) > 1 and lado == "izq":
                cx = 26
            globos_apilados(sh, pt, (cx, y0 - paso * k), refs)
    BORR(sh, 290, 282)
    sh.notes(["NOTAS:",
              "1. Tornillos, tuercas, varillas y elementos comerciales",
              "   (gabinetes, escuadras, placas) no se cortan (clase 2).",
              "2. Corte por x = 300 mm, plano de los tornillos (18)",
              "   de los soportes (10); se mira hacia el frente.",
              "3. Las tuercas en T (19) de los soportes quedan dentro",
              "   de la ranura del larguero (1).",
              "4. Lista de partes: hoja 1."], x=290, y=268)
    sh.title_block(NOMBRE, "—", "E1", "1:2", "", fecha=FECHA, excepciones=False, hoja="3 DE 3")
    sh.save(HERE / "E1_ensamble_estructura_hoja3_A3")


# =================================================================== HOJA 1: lista de partes
def hoja1():
    sh = Sheet()
    cols = [("REF", 12), ("CANT", 12), ("DENOMINACIÓN", 62), ("DESIGNACIÓN Y DATOS TÉCNICOS", 66), ("OBSERVACIONES", 42)]
    x0, ytop, h = 25.0, 282.0, 5.0
    W = sum(w for _, w in cols)
    cant = {r: len(v) for r, v in INST.items()}
    for r in pe.SUBCONJ:
        cant[r] = 1
    filas = [[c for c, _ in cols]] + [[str(p[0]), str(cant[p[0]]), p[2], p[3], p[4]] for p in pe.PARTES]
    for i, f in enumerate(filas):
        y = ytop - i * h
        sh.line([(x0, y), (x0 + W, y)], (0.5 if i in (0, 1) else 0.25) * MM2PT)
        cx = x0
        for (c, w), t in zip(cols, f):
            if i == 0 or c in ("REF", "CANT"):
                sh.text(cx + w / 2, y - h / 2, t, 2.5 if i else 2.2, va="center")
            else:
                sh.text(cx + 1.2, y - h / 2, t, 2.5, ha="left", va="center")
            cx += w
    yb = ytop - len(filas) * h
    sh.line([(x0, yb), (x0 + W, yb)], 0.5 * MM2PT)
    cx = x0
    for _, w in cols + [("", 0)]:
        sh.line([(cx, ytop), (cx, yb)], 0.25 * MM2PT if 0 < cx - x0 < W else 0.5 * MM2PT)
        cx += w
    sh.notes(["NOTAS:",
              "1. Ensamble en 3 hojas: 1 lista de partes, 2 vistas generales (1:5), 3 corte A–A (1:2).",
              "2. Numeración según el orden de montaje y la importancia (clase 7-8): perfiles,",
              "   piezas fabricadas, gabinetes comerciales y, al final, los elementos de unión.",
              "3. Gabinetes (12, 13, 14): subconjuntos comerciales (cuerpo y tapa), cantidad 1 cada uno.",
              "4. Tornillería de acero inoxidable A2-70 (Sección 504 de la tesis).",
              "5. No pertenecen a este ensamble: soportes de los motores (F1), de pivote (F2) y",
              "   monolíticos traseros (T1), ni el mecanismo de elevación (E4) sobre la base (8, 9)."],
             x=232, y=282)
    BORR(sh, 232, 225)
    sh.title_block(NOMBRE, "—", "E1", "—", "", fecha=FECHA, excepciones=False, hoja="1 DE 3")
    sh.save(HERE / "E1_ensamble_estructura_hoja1_A3")


if __name__ == "__main__":
    import sys as _s
    hojas = _s.argv[1:] or ["1", "2", "3"]
    if "1" in hojas: hoja1()
    if "2" in hojas: hoja2()
    if "3" in hojas: hoja3()
    print("ok")
