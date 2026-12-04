"""Plano de ensamble (borrador) E1: estructura de soporte, segun 1MTR03 (clases 1, 2 y 7-8).

Hoja 1: lista de partes en hoja aparte (ISO 7573, encabezados arriba), version simplificada del curso.
Hoja 2: vistas generales en primer diedro (ISO-E) a 1:5 (lateral derecha como principal, superior debajo
        y posterior a la derecha), globos (ISO 6433) de los items 1-16 y cotas de montaje sin cruces.
Hoja 3: corte A-A por x = 300 mm a 1:2, con globos de la tornilleria (17-23) sin duplicar items de hoja 2.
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
        if NOMBRES[f].startswith("V2020 - 121") and s.BoundingBox().zmax > -47.0:
            s = s.translate(cq.Vector(0, 0, 1.5))
        if r in pe.SUBCONJ:
            b = s.BoundingBox()
            s = cq.Solid.makeBox(b.xlen, b.ylen, b.zlen, cq.Vector(b.xmin, b.ymin, b.zmin))
        INST[r].append(s)
INFO = {p[0]: p for p in pe.PARTES}

P = lambda x, y, z: cq.Vector(y - 120.79, z - 73.14, -x - 46.07)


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
                    if max(d) > 0 and p[5]:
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


def globo(sh, p_obj, centro, n, r=4.0, end="dot"):
    dx, dy = p_obj[0] - centro[0], p_obj[1] - centro[1]
    L = math.hypot(dx, dy)
    sh.line([(centro[0] + dx / L * r, centro[1] + dy / L * r), p_obj], THIN)
    if end == "arrow":
        sh.arrow(p_obj, (dx, dy), size=2.6)
    else:
        sh.ax.add_patch(mpatches.Circle(p_obj, 0.55, color="k", zorder=5))
    sh.circle(centro, 2 * r, THIN)
    sh.text(centro[0], centro[1], str(n), 3.5 if n < 10 else 3.2, va="center")


def globos_apilados(sh, p_obj, centro, nums, r=4.0, end="dot"):
    globo(sh, p_obj, centro, nums[0], r, end=end)
    for i, n in enumerate(nums[1:], 1):
        c = (centro[0] + 2 * r * i, centro[1])
        sh.circle(c, 2 * r, THIN)
        sh.text(c[0], c[1], str(n), 3.5 if n < 10 else 3.2, va="center")


BORR = lambda sh, x=25, y=282: sh.text(x, y, "BORRADOR — no válido para fabricación", 3.5, ha="left", va="top",
                                       color="#c00000")

# ------------------------------------------------------------------ vistas (STEP) y mapeo al papel (1:5)
S5 = 0.2
VP, XP = (1, 0, 0), (0, 0, -1)
VT, XT = (0, 1, 0), (0, 0, -1)
VR, XR = (0, 0, 1), (1, 0, 0)
OP, OT, OR = (65, 178), (65, 148), (215, 178)
Pm = lambda u, v: (OP[0] + S5 * (u - 46.07), OP[1] + S5 * (v + 73.14))
Tm = lambda u, v: (OT[0] + S5 * (u - 46.07), OT[1] - S5 * (120.79 - v))
Rm = lambda u, v: (OR[0] + S5 * (u + 120.79), OR[1] + S5 * (v + 73.14))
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
    # traza del corte A-A (x = 300) en la vista superior
    xa = pT(300, 0)[0]
    ytop, ybot = pT(0, -8)[1], pT(0, 408)[1]
    sh.line([(xa, ybot), (xa, ytop)], THIN, L041)
    sh.section_arrows((xa, ytop), (0, 1), (1, 0), "A", gap=5)
    sh.section_arrows((xa, ybot), (0, -1), (1, 0), "A", gap=5)
    # cotas: auxiliares (entre paréntesis) y de montaje — sin duplicar (500)
    sh.hdim(pP(0, 0)[0], pP(500, 0)[0], pP(0, 0)[1], pP(0, 0)[1], pP(0, 0)[1] - 7, "(500)")
    sh.vdim(pP(0, 0)[1], pP(0, 260)[1], pP(0, 0)[0], pP(0, 260)[0], pP(0, 0)[0] - 7, "(260)")
    sh.vdim(pP(0, 0)[1], pP(0, 174)[1], pP(500, 0)[0], pP(500, 174)[0], pP(500, 0)[0] + 6, "174")
    sh.vdim(pP(0, 0)[1], pP(0, 300)[1], pP(500, 0)[0], pP(90, 300)[0], pP(500, 0)[0] + 13, "(300)")
    sh.hdim(pP(0, 0)[0], pP(132, 0)[0], pP(0, 342)[1], pP(132, 260)[1], pP(0, 342)[1] + 7, "132")
    # superior: cota 66 abajo (sin repetir 500) y perfiles longitudinales a la izquierda
    yb = pT(0, 400)[1]
    sh.hdim(pT(0, 0)[0], pT(66, 0)[0], yb, yb, yb - 18, "66", inside=False)
    xl = pT(0, 0)[0]
    for i, (y, s) in enumerate(((84, "84"), (157, "157"), (223, "223"), (296, "296"), (400, "(400)"))):
        sh.vdim(pT(0, y)[1], pT(0, 0)[1], xl, xl, xl - 7 - 8 * i, s)
    # posterior: largueros de la elevación, poste intermedio y base (sin duplicar (400) ya acotada en planta)
    zt = pR(0, 342)[1]
    sh.hdim(pR(0, 0)[0], pR(238.9, 0)[0], pR(0, 260)[1], pR(238.9, 260)[1], zt + 5, "238,9")
    sh.hdim(pR(0, 0)[0], pR(320, 0)[0], pR(0, 260)[1], pR(320, 260)[1], zt + 13, "320")
    sh.vdim(pR(0, 260)[1], pR(0, 300)[1], pR(340, 0)[0], pR(340, 0)[0], pR(400, 0)[0] + 7, "40")

    # globos de los items 1-16 (sin cruzar cotas ni duplicar en hoja 3, lineas inclinadas)
    aP = lambda *p: ancla(VP, XP, Pm, *p)
    aT = lambda *p: ancla(VT, XT, Tm, *p)
    aR = lambda *p: ancla(VR, XR, Rm, *p)
    # En vista frontal: 9 y 8 a la izquierda (despejados de la cota 132), 5, 10, 1, 12, 4 arriba a la derecha de 132
    globo(sh, aP(45, 340, 290), (42, 256), 9)
    globo(sh, aP(80, 400, 290), (42, 240), 8)
    for r, p, cx in (
        (5, aP(142, 400, 200), 104),
        (10, aP(250, 400, 21.5), 120),
        (1, aP(300, 400, 250), 136),
        (12, aP(380, 400, 120), 152),
        (4, aP(490, 400, 100), 168),
    ):
        globo(sh, p, (cx, 274), r)
    # En vista superior: columna derecha (13, 2, 11, 14, 3) con lineas inclinadas
    for r, p, cy in (
        (13, aT(300, 70, 198), 144),
        (2, aT(490, 120, 250), 128),
        (11, aT(185, 135, 24), 112),
        (14, aT(290, 200, 110), 96),
        (3, aT(450, 233, 10), 80),
    ):
        globo(sh, p, (186, cy), r)
    # En vista posterior: 16 a la derecha (sin cruzar 238,9 ni 320), y 15, 6, 7 abajo (debajo de cota 400)
    globo(sh, aR(10, 230, 257.5), (312, 252), 16)
    for r, p, cx in (
        (15, aR(10, 31.5, 31.5), 226),
        (6, aR(0, 130, 10), 252),
        (7, aR(0, 320, 10), 278),
    ):
        globo(sh, p, (cx, 156), r)

    BORR(sh, 302, 186)
    sh.notes([
        "NOTAS:",
        "1. Primer diedro. Corte A–A: hoja 3.",
        "   Lista de partes: hoja 1.",
        "2. Tornillería y tuercas en T no se",
        "   dibujan en estas vistas; ver corte A–A.",
        "3. Cada escuadra (15) lleva 2 tornillos (17)",
        "   y 2 tuercas en T (19); cada placa (16),",
        "   4 de cada uno.",
        "4. Cotas de montaje a las caras de los",
        "   perfiles; cotas entre paréntesis son",
        "   auxiliares (ISO 129).",
        "5. El tramo (7) inferior va enrasado con",
        "   la cara trasera.",
        "6. Gabinetes (12, 13, 14) simplificados",
        "   a su envolvente.",
    ], x=312, y=174)
    sh.title_block(NOMBRE, "—", "E1", "1:5", "—", fecha=FECHA, excepciones=False, hoja="2 DE 3")
    sh.save(HERE / "E1_ensamble_estructura_hoja2_A3")


# =================================================================== HOJA 3: corte A-A 1:2
def hoja3():
    sh = Sheet()
    S = 0.5
    O3 = (48, 114)
    M = lambda u, v: (O3[0] + S * (u + 120.79), O3[1] + S * (v + 73.14))
    p3 = lambda y, z: (O3[0] + S * y, O3[1] + S * z)
    dibujar(sh, VR, XR, M, plano=(tuple(P(300, 0, 0)), (0, 0, 1)), cache="corteAA")
    sh.line([p3(200, -8), p3(200, 268)], THIN, L041)                      # eje de simetria (04.1)
    sh.text(p3(200, 0)[0], p3(0, 262)[1] + 9, "A–A (1:2)", 5)
    a = lambda x, y, z: M(*pr.to2d(P(x, y, z), VR, XR))

    def cerca(r, x, y, z):
        q = P(x, y, z)
        s = min(INST[r], key=lambda s_: (s_.Center() - q).Length)
        return M(*pr.to2d(s.Center(), VR, XR))

    # Solo tornilleria (items 17-23), sin duplicar los items 1-16 ya senalados en hoja 2, cero cruces!
    globo(sh, cerca(21, 417.5, 124.5, 190.5), (30, 232), 21)
    globos_apilados(sh, cerca(18, 300, 10, 19), (26, 152), [18, 19])
    globo(sh, cerca(17, 468.5, 72.5, 6), (30, 102), 17)
    globo(sh, a(417.5, 270, 190.5), (p3(400, 0)[0] + 18, 232), 20)
    globos_apilados(sh, cerca(23, 384, 254, 18.8), (p3(254, 0)[0] + 18, 96), [22, 23])

    BORR(sh, 290, 282)
    sh.notes([
        "NOTAS:",
        "1. Tornillos, tuercas, varillas y elementos comerciales",
        "   (gabinetes, escuadras, placas) se representan sin cortar.",
        "2. Corte por x = 300 mm, plano de los tornillos (18)",
        "   de los soportes (10); se mira hacia el frente.",
        "3. Las tuercas en T (19) de los soportes quedan dentro",
        "   de la ranura del larguero (1).",
        "4. Partes 1–16 indicadas en hoja 2. Lista de partes: hoja 1.",
    ], x=290, y=268)
    sh.title_block(NOMBRE, "—", "E1", "1:2", "—", fecha=FECHA, excepciones=False, hoja="3 DE 3")
    sh.save(HERE / "E1_ensamble_estructura_hoja3_A3")


# =================================================================== HOJA 1: lista de partes
def hoja1():
    sh = Sheet()
    cols = [("REF", 11), ("CANT", 11), ("DENOMINACIÓN", 64), ("DESIGNACIÓN Y DATOS TÉCNICOS", 78), ("OBSERVACIONES", 44)]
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
            base_h = 2.4 if i else 2.1
            if t:
                max_w = w - (1.4 if (i == 0 or c in ("REF", "CANT")) else 2.2)
                est_w = 0.62 * base_h * len(t)
                ht = min(base_h, base_h * max_w / est_w) if est_w > max_w else base_h
                ht = max(1.5, ht)
            else:
                ht = base_h
            if i == 0 or c in ("REF", "CANT"):
                sh.text(cx + w / 2, y - h / 2, t, ht, va="center")
            else:
                sh.text(cx + 1.2, y - h / 2, t, ht, ha="left", va="center")
            cx += w
    yb = ytop - len(filas) * h
    sh.line([(x0, yb), (x0 + W, yb)], 0.5 * MM2PT)
    cx = x0
    for _, w in cols + [("", 0)]:
        sh.line([(cx, ytop), (cx, yb)], 0.25 * MM2PT if 0 < cx - x0 < W else 0.5 * MM2PT)
        cx += w
    sh.notes([
        "NOTAS:",
        "1. Ensamble en 3 hojas: hoja 1 lista de partes,",
        "   hoja 2 vistas generales (1:5), hoja 3 corte A–A (1:2).",
        "2. Gabinetes (12, 13, 14): subconjuntos comerciales",
        "   (cuerpo y tapa), cantidad 1 cada uno.",
        "3. Tornillería en acero inoxidable A2-70.",
        "4. No pertenecen a este ensamble: soportes de motores (F1),",
        "   de pivote (F2) y monolíticos traseros (T1), ni el",
        "   mecanismo de elevación (E4) sobre la base (8, 9).",
    ], x=240, y=282)
    BORR(sh, 240, 212)
    sh.title_block(NOMBRE, "—", "E1", "—", "—", fecha=FECHA, excepciones=False, hoja="1 DE 3", tol_general="—")
    sh.save(HERE / "E1_ensamble_estructura_hoja1_A3")


if __name__ == "__main__":
    import sys as _s
    hojas = _s.argv[1:] or ["1", "2", "3"]
    if "1" in hojas: hoja1()
    if "2" in hojas: hoja2()
    if "3" in hojas: hoja3()
    print("ok E1")
