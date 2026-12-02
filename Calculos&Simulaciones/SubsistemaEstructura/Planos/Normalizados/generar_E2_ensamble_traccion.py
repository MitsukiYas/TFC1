"""Plano de ensamble (borrador) E2: subsistema de traccion trasera (lado izquierdo), segun 1MTR03.

Hoja 1: lista de partes en hoja aparte (clase 7-8, lista extensa), version simplificada del curso:
        REF, CANT, DENOMINACION, DESIGNACION Y DATOS TECNICOS, OBSERVACIONES.
Hoja 2: vistas generales en primer diedro (clase 1) a 1:2, con la traza del corte A-A y cotas funcionales.
Hoja 3: corte A-A por el plano vertical del eje, a 1:1, con globos (ISO 6433).
Vistas y cortes proyectados del STEP MECANISMO_TRACCION_V2 separado por piezas (HLR de OpenCascade).

Simplificaciones (decisiones propias, no del curso):
- Neumatico: anillo Ø200 / Ø128 x 40 con redondeos de 3 (el CAD trae 2212 caras del dibujo de la banda).
- Los 4 tornillos M3 internos del motorreductor (con rosca modelada) se omiten; el motorreductor es
  comercial y se dibuja sin cortar.
- Perfiles del bastidor (no estan en el STEP): piezas adyacentes en linea 05.1 (clase 1), 20 x 20,
  ubicados con las tuercas en T del modelo.
"""
import math
import pickle
from pathlib import Path

import cadquery as cq
import matplotlib.patches as mpatches
from OCP.BRep import BRep_Builder
from OCP.BRepTools import BRepTools
from OCP.TopoDS import TopoDS_Shape

import partes_traccion as pt
import proyeccion as pr
from dibujo_avanzado import wavy_paper
from plano_pucp import MM2PT, THICK, THIN, Sheet

HERE = Path(__file__).resolve().parent
FECHA = "02-12-2026"
NOMBRE = "SUBSISTEMA DE TRACCIÓN TRASERA"
EX, EY = pt.EJE
OMITIR = {"M3x10_91290A115"}
L051 = (0, (8 * MM2PT, 1 * MM2PT, 0.5 * MM2PT, 1 * MM2PT, 0.5 * MM2PT, 1 * MM2PT))   # 05.1
L041 = (0, (8 * MM2PT, 1 * MM2PT, 0.5 * MM2PT, 1 * MM2PT))                           # 04.1


def ld(f):
    s = TopoDS_Shape(); BRepTools.Read_s(s, str(pt.MOD / f), BRep_Builder()); return cq.Shape.cast(s)


NOMBRES = {d["file"]: d["name"] for d in pt.indice()}
INST = {}
for r, fs in pt.instancias().items():
    INST[r] = []
    for f in fs:
        if NOMBRES[f].split(":")[0] in OMITIR:
            continue
        if NOMBRES[f].startswith("Tire"):                    # neumatico simplificado
            s = (cq.Workplane("XY").circle(100).circle(64).extrude(40).edges("not %LINE").edges(">Z or <Z")
                 .fillet(3).translate((EX, EY, 261.5)).val())
            INST[r].append(dict(shape=s, ang=-45, esp=3.5))
        else:
            INST[r].append(dict(shape=ld(f)))
INFO = {p[0]: p for p in pt.PARTES}


def piezas():
    for r, ss in INST.items():
        p = INFO[r]
        for s in ss:
            yield dict(shape=s["shape"], ref=r, corte=p[5], ang=s.get("ang", p[6]), esp=s.get("esp", p[7]))


def dibujar(sh, view, xdir, mapf, plano=None, cache=None):
    """Vista o corte del conjunto. plano = (origen, normal hacia el observador)."""
    cf = HERE / "modelos" / "traccion" / f"cache_{cache}.pkl" if cache else None
    if cf is not None and cf.exists():
        vis, secs = pickle.load(open(cf, "rb"))
    else:
        sols, secs = [], []
        for p in piezas():
            s = p["shape"]
            if plano is not None:
                o, n = cq.Vector(*plano[0]), cq.Vector(*plano[1]).normalized()
                bb = s.BoundingBox()
                d = [(cq.Vector(x, y, z) - o).dot(n) for x in (bb.xmin, bb.xmax) for y in (bb.ymin, bb.ymax)
                     for z in (bb.zmin, bb.zmax)]
                if min(d) > 0:                     # parte retirada por el corte
                    continue
                if max(d) > 0 and p["corte"]:      # las piezas que no se cortan (clase 2) van enteras
                    secs.append((pr.section(s, plano[0], plano[1], view, xdir), p["ang"], p["esp"]))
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


def rect051(sh, mapf, a0, a1, b0, b1):
    sh.line([mapf(a0, b0), mapf(a1, b0), mapf(a1, b1), mapf(a0, b1), mapf(a0, b0)], THIN, L051)


BORR = lambda sh, x=25, y=282: sh.text(x, y, "BORRADOR — no válido para fabricación", 3.5, ha="left", va="top",
                                       color="#c00000")

# Perfiles del bastidor (piezas adyacentes, 05.1): Y = -29,37..-9,37
YP0, YP1 = -29.37, -9.37
ZL0, ZL1 = 90.0, 161.5            # perfil a lo largo del eje (x = -19,32..0,68), interrumpido en z = 90
ZT0, ZT1 = 161.5, 181.5           # perfil transversal (a lo largo de x), interrumpido en x = -60 y +40
XT0, XT1 = -60.0, 40.0


# =================================================================== HOJA 3: corte A-A 1:1
def hoja3():
    sh = Sheet()
    V, X = (-1, 0, 0), (0, 0, 1)                         # observador en -x; z a la derecha, y arriba
    m = lambda z, y: (35 + (z - 37.5), 176 + (y - EY))
    dibujar(sh, V, X, m, plano=((EX, 0, 0), (-1, 0, 0)), cache="corteAA")
    sh.line([m(30, EY), m(310, EY)], THIN, L041)                       # eje del semieje
    # bastidor (05.1): perfil a lo largo del eje cortado por su plano medio y perfil transversal en seccion
    rect051(sh, m, ZL0, ZL1, YP0, YP1)
    rect051(sh, m, ZT0, ZT1, YP0, YP1)
    sh.text(m(40, 0)[0], m(0, -22)[1], "bastidor (05.1)", 2.5, ha="left", va="center")
    sh.text(m(37.5, 0)[0] + 60, 278, "A–A (1:1)", 5)
    c = lambda r, k=0: m(*pr.to2d(INST[r][k]["shape"].Center(), V, X))
    # globos: fila superior sobre el motor, columna derecha junto a la rueda (alineados, clase 7-8)
    top = [(5, m(95, 26)), (2, m(163.5, 30)), (14, m(176, 15.6)), (6, m(183, 20.0)), (7, m(204.5, 24.5)),
           (3, m(230, EY + 5.92)), (1, m(243, 29))]
    for i, (r, p) in enumerate(top):
        globo(sh, p, (60 + 25 * i, 250), r)
    globo(sh, m(293, 60), (330, 250), 8)
    globo(sh, m(273.5, 30), (330, 222), 4)
    globo(sh, m(280, 17.5), (330, 206), 9)
    globo(sh, m(291.5, EY + 9), (330, 190), 10)
    globos_apilados(sh, m(278, 11.6 + 20), (330, 174), [11, 12])
    globo(sh, m(141.5, -33), (100, 110), 16)
    globo(sh, m(166.5, -0.8), (130, 110), 13)
    globos_apilados(sh, m(171.5, -7.5), (155, 110), [15, 17])
    BORR(sh, 25, 96)
    sh.notes(["NOTAS:",
              "1. Ejes, chavetas, tornillos, tuercas y prisioneros no se cortan (clase 2).",
              "   El motorreductor (comercial) se dibuja sin cortar.",
              "2. Corte por el plano vertical del eje del semieje (ver hoja 2).",
              "3. Bastidor en línea 05.1: pieza adyacente, no pertenece al ensamble.",
              "4. Lista de partes: hoja 1."], x=25, y=84)
    sh.title_block(NOMBRE, "—", "E2", "1:1", "", fecha=FECHA, excepciones=False, hoja="3 DE 3")
    sh.save(HERE / "E2_ensamble_traccion_hoja3_A3")


# =================================================================== HOJA 2: vistas generales 1:2
def hoja2():
    sh = Sheet()
    S = 0.5
    VF, XF = (-1, 0, 0), (0, 0, 1)                        # frontal: desde -x (igual que el corte)
    VL, XL = (0, 0, -1), (-1, 0, 0)                       # desde el motor (-z): primer diedro, a la derecha
    VT, XT = (0, 1, 0), (0, 0, 1)                         # superior (desde +y): primer diedro, debajo
    F = lambda z, y: (45 + S * (z - 37.5), 222 + S * (y - EY))
    Lv = lambda u, y: (260 + S * (u - (-EX)), 222 + S * (y - EY))    # u = -x
    T = lambda z, v: (45 + S * (z - 37.5), 113 + S * (v - pr.to2d(cq.Vector(EX, 0, 0), VT, XT)[1]))
    dibujar(sh, VF, XF, F, cache="frontal")
    dibujar(sh, VL, XL, Lv, cache="lateral")
    dibujar(sh, VT, XT, T, cache="superior")
    # bastidor (05.1) en las tres vistas
    rect051(sh, F, ZL0, ZL1, YP0, YP1); rect051(sh, F, ZT0, ZT1, YP0, YP1)
    rect051(sh, Lv, -XT1, -XT0, YP0, YP1)
    tv = lambda x: pr.to2d(cq.Vector(x, 0, 0), VT, XT)[1]
    rect051(sh, T, ZL0, ZL1, tv(-19.32), tv(0.68))
    rect051(sh, T, ZT0, ZT1, tv(XT0), tv(XT1))
    # ejes
    sh.line([F(30, EY), F(310, EY)], THIN, L041)
    sh.line([T(30, tv(EX)), T(310, tv(EX))], THIN, L041)
    for a, b in (((-EX - 106, EY), (-EX + 106, EY)), ((-EX, EY - 106), (-EX, EY + 106))):
        sh.line([Lv(*a), Lv(*b)], THIN, L041)
    # traza del corte A-A (plano x = EX) en la vista desde el motor: 04.2 en los extremos y flechas
    xa = Lv(-EX, 0)[0]
    ytop, ybot = Lv(0, EY + 104)[1], Lv(0, EY - 104)[1]
    sh.line([(xa, ybot), (xa, ytop)], THIN, L041)
    sh.section_arrows((xa, ytop), (0, 1), (-1, 0), "A", gap=6)
    sh.section_arrows((xa, ybot), (0, -1), (-1, 0), "A", gap=6)
    # cotas funcionales
    xd = F(20, 0)[0]                                   # a la izquierda, sin cruzar la rueda
    sh.vdim(F(0, YP0)[1], F(0, EY)[1], F(98.5, 0)[0], F(37.5, 0)[0], xd, "41")
    sh.vdim(F(0, EY - 100)[1], F(0, YP0 - 6)[1], F(261.5, 0)[0], F(98.5, 0)[0], xd, "(53)")
    sh.hdim(F(37.5, 0)[0], F(303.5, 0)[0], F(0, 40)[1], F(0, 111.6)[1], F(0, 111.6)[1] + 8, "(266)")
    BORR(sh, 250, 140)
    sh.notes(["NOTAS:",
              "1. Primer diedro. Corte A–A: hoja 3. Lista de partes: hoja 1.",
              "2. Bastidor en línea 05.1 (pieza adyacente).",
              "3. Neumático simplificado (sin dibujo de la banda).",
              "4. (53): despeje entre el suelo y la cara inferior del soporte (1)."], x=25, y=58)
    sh.title_block(NOMBRE, "—", "E2", "1:2", "", fecha=FECHA, excepciones=False, hoja="2 DE 3")
    sh.save(HERE / "E2_ensamble_traccion_hoja2_A3")


# =================================================================== HOJA 1: lista de partes
def hoja1():
    sh = Sheet()
    cols = [("REF", 12), ("CANT", 12), ("DENOMINACIÓN", 72), ("DESIGNACIÓN Y DATOS TÉCNICOS", 78), ("OBSERVACIONES", 40)]
    x0, ytop, h = 25.0, 282.0, 5.0
    W = sum(w for _, w in cols)
    cant = {r: len(pt.instancias()[r]) for r in INFO}
    cant[5], cant[8] = 1, 1                                   # subconjuntos comerciales
    filas = [[c for c, _ in cols]] + [[str(p[0]), str(cant[p[0]]), p[2], p[3], p[4]] for p in pt.PARTES]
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
              "1. Ensamble en 3 hojas: 1 lista de partes, 2 vistas generales (1:2), 3 corte A–A (1:1).",
              "2. Lado izquierdo; el lado derecho es simétrico. El soporte en L (2) es el mismo para",
              "   ambos lados.",
              "3. Numeración según el orden de montaje y la importancia (clase 7-8): piezas",
              "   fabricadas, comerciales y, al final, los elementos de unión.",
              "4. Motorreductor (5) y rueda (8): subconjuntos comerciales, cantidad 1 cada uno.",
              "5. Datos de designación tomados del modelo CAD (MECANISMO TRACCIÓN V2)."], x=25, y=182)
    BORR(sh, 25, 105)
    sh.title_block(NOMBRE, "—", "E2", "—", "", fecha=FECHA, excepciones=False, hoja="1 DE 3")
    sh.save(HERE / "E2_ensamble_traccion_hoja1_A3")


if __name__ == "__main__":
    import sys as _s
    hojas = _s.argv[1:] or ["1", "2", "3"]
    if "1" in hojas: hoja1()
    if "2" in hojas: hoja2()
    if "3" in hojas: hoja3()
    print("ok")
