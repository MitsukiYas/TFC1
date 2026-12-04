"""Plano de ensamble (borrador) E2: subsistema de traccion trasera (lado izquierdo), segun 1MTR03.

Hoja 1: lista de partes en hoja aparte (ISO 7573, encabezados arriba), version simplificada del curso.
Hoja 2: vistas generales en primer diedro (ISO-E) a 1:2, traza del corte A-A y cotas funcionales/envolventes.
Hoja 3: corte A-A por el plano vertical del eje, a 1:1, rodamientos segun ISO 8826-1 y globos ISO 6433.
"""
import math
import pickle
from pathlib import Path

import cadquery as cq
import matplotlib.patches as mpatches
from matplotlib.path import Path as MPath
from OCP.BRep import BRep_Builder
from OCP.BRepTools import BRepTools
from OCP.TopoDS import TopoDS_Shape

import partes_traccion as pt
import proyeccion as pr
from plano_pucp import MM2PT, THICK, THIN, Sheet

HERE = Path(__file__).resolve().parent
FECHA = "02-12-2026"
NOMBRE = "SUBSISTEMA DE TRACCIÓN TRASERA (ENSAMBLE)"
EX, EY = pt.EJE
OMITIR = {"M3x10_91290A115"}
L051 = (0, (8 * MM2PT, 1 * MM2PT, 0.5 * MM2PT, 1 * MM2PT, 0.5 * MM2PT, 1 * MM2PT))
L041 = (0, (8 * MM2PT, 1 * MM2PT, 0.5 * MM2PT, 1 * MM2PT))


def ld(f):
    s = TopoDS_Shape(); BRepTools.Read_s(s, str(pt.MOD / f), BRep_Builder()); return cq.Shape.cast(s)


NOMBRES = {d["file"]: d["name"] for d in pt.indice()}
INST = {}
for r, fs in pt.instancias().items():
    INST[r] = []
    for f in fs:
        if NOMBRES[f].split(":")[0] in OMITIR:
            continue
        if NOMBRES[f].startswith("Tire"):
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
            yield dict(shape=s["shape"], ref=r, corte=p[5], ang=s.get("ang", p[6]), esp=s.get("esp", p[7]),
                       rodamiento=(r in pt.RODAMIENTOS))


def _draw_bearing_section(sh, polys):
    """Representacion simplificada ISO 8826-1 de rodamiento en corte axial: blanco con cruz fina (X)."""
    for poly in polys:
        sh.ax.add_patch(mpatches.Polygon(poly, closed=True, fc="white", ec="none", zorder=2))
        xs = [q[0] for q in poly]
        ys = [q[1] for q in poly]
        x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
        verts = list(poly) + [poly[0]]
        codes = [MPath.MOVETO] + [MPath.LINETO] * (len(poly) - 1) + [MPath.CLOSEPOLY]
        clip = mpatches.PathPatch(MPath(verts, codes), facecolor="none", edgecolor="none")
        sh.ax.add_patch(clip)
        for p0, p1 in (((x0, y0), (x1, y1)), ((x0, y1), (x1, y0))):
            ln, = sh.ax.plot([p0[0], p1[0]], [p0[1], p1[1]], color="k", lw=THIN, zorder=3)
            ln.set_clip_path(clip)
        sh.line(poly + [poly[0]])


def dibujar(sh, view, xdir, mapf, plano=None, cache=None):
    cf = HERE / "modelos" / "traccion" / f"cache_{cache}.pkl" if cache else None
    if cf is not None and cf.exists():
        data = pickle.load(open(cf, "rb"))
        vis, secs = data
        if secs and len(secs[0]) < 4:
            cf = None                                # cache antiguo sin flag de rodamiento: recalcular
    if cf is None or not cf.exists():
        sols, secs = [], []
        for p in piezas():
            s = p["shape"]
            if plano is not None:
                o, n = cq.Vector(*plano[0]), cq.Vector(*plano[1]).normalized()
                bb = s.BoundingBox()
                d = [(cq.Vector(x, y, z) - o).dot(n) for x in (bb.xmin, bb.xmax) for y in (bb.ymin, bb.ymax)
                     for z in (bb.zmin, bb.zmax)]
                if min(d) > 0:
                    continue
                if max(d) > 0 and p["corte"]:
                    secs.append((pr.section(s, plano[0], plano[1], view, xdir), p["ang"], p["esp"], p["rodamiento"]))
                    s = pr.half(s, plano[0], plano[1])
            sols.append(s)
        vis = pr.project(cq.Compound.makeCompound(sols), view, xdir)["vis"]
        if cache:
            pickle.dump((vis, secs), open(HERE / "modelos" / "traccion" / f"cache_{cache}.pkl", "wb"))
    for l in vis:
        sh.line([mapf(*q) for q in l])
    for item in secs:
        regs, ang, esp = item[0], item[1], item[2]
        rod = item[3] if len(item) > 3 else False
        polys = [[mapf(*q) for q in loop] for r in regs for loop in r]
        if not polys:
            continue
        if rod:
            _draw_bearing_section(sh, polys)
        else:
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


def rect051(sh, mapf, a0, a1, b0, b1):
    sh.line([mapf(a0, b0), mapf(a1, b0), mapf(a1, b1), mapf(a0, b1), mapf(a0, b0)], THIN, L051)


BORR = lambda sh, x=25, y=282: sh.text(x, y, "BORRADOR — no válido para fabricación", 3.5, ha="left", va="top",
                                       color="#c00000")

YP0, YP1 = -29.37, -9.37
ZL0, ZL1 = 90.0, 161.5
ZT0, ZT1 = 161.5, 181.5
XT0, XT1 = -60.0, 40.0


# =================================================================== HOJA 3: corte A-A 1:1
def hoja3():
    sh = Sheet()
    V, X = (-1, 0, 0), (0, 0, 1)
    m = lambda z, y: (35 + (z - 37.5), 176 + (y - EY))
    dibujar(sh, V, X, m, plano=((EX, 0, 0), (-1, 0, 0)), cache="corteAA_v2")
    sh.line([m(30, EY), m(310, EY)], THIN, L041)
    rect051(sh, m, ZL0, ZL1, YP0, YP1)
    rect051(sh, m, ZT0, ZT1, YP0, YP1)
    sh.text(m(40, 0)[0], m(0, -22)[1], "bastidor (05.1)", 2.5, ha="left", va="center")
    sh.text(172, 278, "A–A (1:1)", 5)

    # fila superior alineada (y = 254), separada limpiamente sin cruces
    top = [(5, m(95, 26), 56), (2, m(163.5, 36), 86), (14, m(176, 15.6), 116), (6, m(186, 20.0), 144),
           (7, m(204.5, 24.5), 172), (3, m(228, EY + 4.0), 200), (1, m(243, 29), 228)]
    for r, p, cx in top:
        globo(sh, p, (cx, 254), r)

    # columna derecha junto a la rueda (orden monotonico en Y -> CERO cruces; 8 dentro del neumatico!)
    globo(sh, m(282, 82), (332, 254), 8)                               # dentro del neumatico achurado (NO en hueco!)
    globo(sh, m(273.5, 42), (332, 226), 4)                             # brida de arrastre
    globos_apilados(sh, m(278, 31.6), (332, 208), [11, 12])            # tornillo M5x20 + tuerca (arriba de 9 y 10!)
    globo(sh, m(280, 17.5), (332, 190), 9)                             # chaveta
    globo(sh, m(292, EY + 5.0), (332, 172), 10)                        # tuerca hexagonal M12

    # fila inferior alineada (y = 110)
    globo(sh, m(141.5, -33), (96, 110), 16)
    globo(sh, m(166.5, -0.8), (126, 110), 13)
    globos_apilados(sh, m(171.5, -7.5), (156, 110), [15, 17])

    BORR(sh, 25, 96)
    sh.notes([
        "NOTAS:",
        "1. Ejes, chavetas, tornillos, tuercas, prisioneros y",
        "   motorreductor se representan sin cortar.",
        "2. Corte por el plano vertical del eje del semieje (ver hoja 2).",
        "3. Bastidor en línea 05.1: pieza adyacente, no pertenece al ensamble.",
        "4. Lista de partes: hoja 1.",
    ], x=25, y=84)
    sh.title_block(NOMBRE, "—", "E2", "1:1", "—", fecha=FECHA, excepciones=False, hoja="3 DE 3")
    sh.save(HERE / "E2_ensamble_traccion_hoja3_A3")


# =================================================================== HOJA 2: vistas generales 1:2
def hoja2():
    sh = Sheet()
    S = 0.5
    VF, XF = (-1, 0, 0), (0, 0, 1)
    VL, XL = (0, 0, -1), (-1, 0, 0)
    VT, XT = (0, 1, 0), (0, 0, 1)
    F = lambda z, y: (45 + S * (z - 37.5), 222 + S * (y - EY))
    Lv = lambda u, y: (260 + S * (u - (-EX)), 222 + S * (y - EY))
    T = lambda z, v: (45 + S * (z - 37.5), 113 + S * (v - pr.to2d(cq.Vector(EX, 0, 0), VT, XT)[1]))
    dibujar(sh, VF, XF, F, cache="frontal")
    dibujar(sh, VL, XL, Lv, cache="lateral")
    dibujar(sh, VT, XT, T, cache="superior")
    rect051(sh, F, ZL0, ZL1, YP0, YP1); rect051(sh, F, ZT0, ZT1, YP0, YP1)
    rect051(sh, Lv, -XT1, -XT0, YP0, YP1)
    tv = lambda x: pr.to2d(cq.Vector(x, 0, 0), VT, XT)[1]
    rect051(sh, T, ZL0, ZL1, tv(-19.32), tv(0.68))
    rect051(sh, T, ZT0, ZT1, tv(XT0), tv(XT1))
    sh.line([F(30, EY), F(310, EY)], THIN, L041)
    sh.line([T(30, tv(EX)), T(310, tv(EX))], THIN, L041)
    for a, b in (((-EX - 106, EY), (-EX + 106, EY)), ((-EX, EY - 106), (-EX, EY + 106))):
        sh.line([Lv(*a), Lv(*b)], THIN, L041)
    xa = Lv(-EX, 0)[0]
    ytop, ybot = Lv(0, EY + 104)[1], Lv(0, EY - 104)[1]
    sh.line([(xa, ybot), (xa, ytop)], THIN, L041)
    sh.section_arrows((xa, ytop), (0, 1), (-1, 0), "A", gap=6)
    sh.section_arrows((xa, ybot), (0, -1), (-1, 0), "A", gap=6)
    # cotas funcionales y envolventes (incluye Ø200 y ancho 40 de rueda)
    xd = F(20, 0)[0]
    sh.vdim(F(0, YP0)[1], F(0, EY)[1], F(98.5, 0)[0], F(37.5, 0)[0], xd, "41")
    sh.vdim(F(0, EY - 100)[1], F(0, YP0 - 6)[1], F(261.5, 0)[0], F(98.5, 0)[0], xd, "(53)")
    sh.hdim(F(37.5, 0)[0], F(303.5, 0)[0], F(0, 40)[1], F(0, 111.6)[1], F(0, 111.6)[1] + 9, "(266)")
    sh.hdim(F(261.5, 0)[0], F(301.5, 0)[0], F(0, EY - 100)[1], F(0, EY - 100)[1], F(0, EY - 100)[1] - 8, "40")
    sh.vdim(Lv(0, EY - 100)[1], Lv(0, EY + 100)[1], Lv(-EX, EY - 100)[0], Lv(-EX, EY + 100)[0], Lv(-EX + 100, 0)[0] + 10, "Ø200")
    BORR(sh, 250, 140)
    sh.notes([
        "NOTAS:",
        "1. Primer diedro. Corte A–A: hoja 3. Lista de partes: hoja 1.",
        "2. Bastidor en línea 05.1 (pieza adyacente).",
        "3. Neumático simplificado (sin dibujo de la banda).",
        "4. (53): despeje entre el suelo y la cara inferior del soporte (1).",
    ], x=25, y=58)
    sh.title_block(NOMBRE, "—", "E2", "1:2", "—", fecha=FECHA, excepciones=False, hoja="2 DE 3")
    sh.save(HERE / "E2_ensamble_traccion_hoja2_A3")


# =================================================================== HOJA 1: lista de partes
def hoja1():
    sh = Sheet()
    cols = [("REF", 11), ("CANT", 11), ("DENOMINACIÓN", 68), ("DESIGNACIÓN Y DATOS TÉCNICOS", 86), ("OBSERVACIONES", 42)]
    x0, ytop, h = 25.0, 282.0, 5.0
    W = sum(w for _, w in cols)
    cant = {r: len(pt.instancias()[r]) for r in INFO}
    cant[5], cant[8] = 1, 1
    filas = [[c for c, _ in cols]] + [[str(p[0]), str(cant[p[0]]), p[2], p[3], p[4]] for p in pt.PARTES]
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
        "   hoja 2 vistas generales (1:2), hoja 3 corte A–A (1:1).",
        "2. Lado izquierdo; el lado derecho es simétrico.",
        "   El soporte en L (2) es idéntico en ambos lados.",
        "3. Motorreductor (5) y rueda (8): subconjuntos comerciales,",
        "   cantidad 1 cada uno.",
        "4. Tornillería en acero inoxidable A2-70.",
    ], x=25, y=182)
    BORR(sh, 25, 118)
    sh.title_block(NOMBRE, "—", "E2", "—", "—", fecha=FECHA, excepciones=False, hoja="1 DE 3", tol_general="—")
    sh.save(HERE / "E2_ensamble_traccion_hoja1_A3")


if __name__ == "__main__":
    import sys as _s
    hojas = _s.argv[1:] or ["1", "2", "3"]
    if "1" in hojas: hoja1()
    if "2" in hojas: hoja2()
    if "3" in hojas: hoja3()
    print("ok E2")
