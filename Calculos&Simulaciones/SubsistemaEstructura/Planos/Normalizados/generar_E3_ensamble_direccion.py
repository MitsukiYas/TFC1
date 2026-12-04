"""Plano de ensamble (borrador) E3: mecanismo de direccion izquierdo (pivote delantero), segun 1MTR03.

Hoja 1: lista de partes en hoja aparte (ISO 7573, encabezados arriba), version simplificada del curso.
Hoja 2: vistas generales en primer diedro (ISO-E) a 1:2, traza del corte A-A y cotas funcionales/envolventes.
Hoja 3: corte A-A por el plano del eje del pivote y de la rueda (x = 0) a 1:1, vista parcial limitada
        por linea de rotura dentro del marco, rodamientos ISO 8826-1 y globos ISO 6433 sin cruces.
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

import partes_direccion as pt
import proyeccion as pr
from dibujo_avanzado import clip_region_box, wavy_paper
from plano_pucp import MM2PT, THICK, THIN, Sheet

HERE = Path(__file__).resolve().parent
FECHA = "02-12-2026"
NOMBRE = "MECANISMO DE DIRECCIÓN IZQUIERDO (ENSAMBLE)"
RX, RY = pt.EJE_RUEDA
L051 = (0, (8 * MM2PT, 1 * MM2PT, 0.5 * MM2PT, 1 * MM2PT, 0.5 * MM2PT, 1 * MM2PT))
L041 = (0, (8 * MM2PT, 1 * MM2PT, 0.5 * MM2PT, 1 * MM2PT))
KPI = math.degrees(math.atan2(pt.PIVOTE_D[2], -pt.PIVOTE_D[1]))


def ld(f):
    s = TopoDS_Shape(); BRepTools.Read_s(s, str(pt.MOD / f), BRep_Builder()); return cq.Shape.cast(s)


NOMBRES = {d["file"]: d["name"] for d in pt.indice()}
INST = {}
for r, fs in pt.instancias().items():
    INST[r] = []
    for f in fs:
        if NOMBRES[f].startswith("Tire"):
            s = (cq.Workplane("XY").circle(100).circle(64).extrude(40).edges("not %LINE").edges(">Z or <Z")
                 .fillet(3).translate((RX, RY, 198.3)).val())
            INST[r].append(dict(shape=s, ang=45, esp=3.5))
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


def dibujar(sh, view, xdir, mapf, plano=None, cache=None, clip=None):
    n0l, n0p = len(sh.ax.lines), len(sh.ax.patches)
    cf = pt.MOD / f"cache_{cache}.pkl" if cache else None
    if cf is not None and cf.exists():
        vis, secs = pickle.load(open(cf, "rb"))
        if secs and len(secs[0]) < 4:
            cf = None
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
            pickle.dump((vis, secs), open(pt.MOD / f"cache_{cache}.pkl", "wb"))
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
            continue
        hp = polys
        if clip is not None:
            (cx0, cy0), cw, chh = clip
            hp = [q for q in (clip_region_box(pl, (cx0, cy0, cx0 + cw, cy0 + chh)) for pl in polys) if q]
        if hp:
            sh.hatch(hp, spacing=esp, angle=ang)
        for poly in polys:
            sh.line(poly + [poly[0]])
    if clip is not None:
        cp = mpatches.Rectangle(clip[0], clip[1], clip[2], transform=sh.ax.transData, fill=False, lw=0)
        sh.ax.add_patch(cp)
        for a in sh.ax.lines[n0l:] + sh.ax.patches[n0p:]:
            if a is not cp and a.get_clip_path() is None:
                a.set_clip_path(cp)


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


def angdim(sh, c, r, a0, a1, s):
    """Cota angular (ISO 129): arco 01.1 con flechas y cifra debajo del arco sin chocar con contornos."""
    sh.arc(c, r, a0, a1, THIN)
    for a, sg in ((a0, -1), (a1, 1)):
        t = math.radians(a)
        sh.arrow((c[0] + r * math.cos(t), c[1] + r * math.sin(t)), (-sg * math.sin(t), sg * math.cos(t)))
    am = math.radians((a0 + a1) / 2)
    sh.text(c[0] + (r + 4.5) * math.cos(am), c[1] + (r + 4.5) * math.sin(am), s, 3.2, ha="center", va="top")


BORR = lambda sh, x=25, y=282: sh.text(x, y, "BORRADOR — no válido para fabricación", 3.5, ha="left", va="top",
                                       color="#c00000")

ZP0, ZP1, XP0, XP1 = 98.5, 118.5, -10.0, 10.0
YP0, YP1 = -139.4, 100.0


def pivote(y):
    p, d = pt.PIVOTE_P, pt.PIVOTE_D
    return p[2] + (y - p[1]) * d[2] / d[1]


# =================================================================== HOJA 3: corte A-A 1:1 (vista parcial)
def hoja3():
    sh = Sheet()
    V, X = (-1, 0, 0), (0, 0, 1)
    YC = -127.0
    m = lambda z, y: (40 + (z - 98.5), 25 + (y - YC))
    dibujar(sh, V, X, m, plano=((0, 0, 0), (-1, 0, 0)), cache="corteAA_v2",
            clip=((22, m(0, YC)[1]), 156, 260))
    # linea de rotura estrictamente DENTRO del marco izquierdo (x >= 34) y ANTES del cajetin (x <= 178)
    sh.line(wavy_paper((m(ZP0 - 4, 0)[0], m(0, YC)[1]), (m(236, 0)[0], m(0, YC)[1]), amp=1.2, waves=9), THIN)
    # ejes: pivote y rueda (04.1)
    sh.line([m(pivote(-6), -6), m(pivote(128), 128)], THIN, L041)
    sh.line([m(160, RY), m(245, RY)], THIN, L041)
    # bastidor (05.1)
    sh.line([m(ZP0, YC), m(ZP0, YP1), m(ZP1, YP1), m(ZP1, YC)], THIN, L051)
    sh.text(m(ZP0, 0)[0] - 1.5, m(0, -60)[1], "bastidor (05.1)", 2.5, rot=90, ha="right", va="center")
    # inclinacion del pivote (15,1°) bien despejada debajo del arco (lineas terminan a r=24, texto a r=28)
    yv = 0.0
    c = m(pivote(yv), yv)
    sh.line([m(pivote(-6), -6), m(pivote(-24), -24)], THIN, L041)
    sh.line([c, (c[0], c[1] - 24)], THIN)
    angdim(sh, c, 21, 270, 270 + KPI, f"{KPI:.1f}°".replace(".", ","))
    sh.text(206, 274, "A–A (1:1)", 5)
    BORR(sh, 240, 178)
    sh.notes([
        "NOTAS:",
        "1. Ejes, pasadores, chavetas, tornillos, tuercas, arandelas",
        "   y servomotor se representan sin cortar.",
        "2. Corte por el plano de los ejes del pivote y de la rueda",
        "   (ver hoja 2).",
        "3. Vista parcial: la rueda se interrumpe bajo el cubo.",
        "4. Bastidor en línea 05.1: pieza adyacente. Lista de partes: hoja 1.",
    ], x=240, y=166)
    sh.title_block(NOMBRE, "—", "E3", "1:1", "—", fecha=FECHA, excepciones=False, hoja="3 DE 3")
    return sh, m


def guardar3(sh):
    sh.save(HERE / "E3_ensamble_direccion_hoja3_A3")


# =================================================================== HOJA 2: vistas generales 1:2
def hoja2(depurar=False):
    sh = Sheet()
    S = 0.5
    VF, XF = (-1, 0, 0), (0, 0, 1)
    VL, XL = (0, 0, 1), (1, 0, 0)
    VT, XT = (0, 1, 0), (0, 0, 1)
    F = lambda z, y: (154 + S * (z - 98.5), 200 + S * y)
    Lv = lambda x, y: (78 + S * x, 200 + S * y)
    tv = lambda x: pr.to2d(cq.Vector(x, 0, 0), VT, XT)[1]
    T = lambda z, v: (298 + S * (z - 98.5), 198 + S * v)
    dibujar(sh, VF, XF, F, cache="frontal")
    dibujar(sh, VL, XL, Lv, cache="lateral_ext")
    dibujar(sh, VT, XT, T, cache="superior")
    # bastidor (05.1)
    sh.line([F(ZP0, YP0), F(ZP1, YP0), F(ZP1, YP1), F(ZP0, YP1), F(ZP0, YP0)], THIN, L051)
    sh.line([Lv(XP0, YP0), Lv(XP1, YP0), Lv(XP1, YP1), Lv(XP0, YP1), Lv(XP0, YP0)], THIN, L051)
    sh.line([T(ZP0, tv(XP0)), T(ZP1, tv(XP0)), T(ZP1, tv(XP1)), T(ZP0, tv(XP1)), T(ZP0, tv(XP0))], THIN, L051)
    # ejes (04.1) incluyendo eje del pivote en vista B
    sh.line([F(pivote(-6), -6), F(pivote(128), 128)], THIN, L041)
    sh.line([F(160, RY), F(245, RY)], THIN, L041)
    sh.line([Lv(-106, RY), Lv(106, RY)], THIN, L041)
    sh.line([T(160, tv(0)), T(245, tv(0))], THIN, L041)
    sh.line([T(pivote(15.7), tv(-42)), T(pivote(15.7), tv(42))], THIN, L041)
    # traza del corte A-A (plano x = 0) en vista izquierda
    xa = Lv(0, 0)[0]
    ytop, ybot = Lv(0, 136)[1], Lv(0, -203)[1]
    sh.line([(xa, ybot), (xa, ytop)], THIN, L041)
    sh.section_arrows((xa, ytop), (0, 1), (1, 0), "A", gap=6)
    sh.section_arrows((xa, ybot), (0, -1), (1, 0), "A", gap=6)
    # flecha de vista B sobre vista frontal
    xb = F(pivote(120), 0)[0]
    sh.line([(xb, F(0, 150)[1]), (xb, F(0, 138)[1] + 3)], THICK)
    sh.arrow((xb, F(0, 138)[1]), (0, -1), size=4)
    sh.text(xb + 3, F(0, 146)[1], "B", 5, ha="left", va="center")
    sh.text(T(170, 0)[0], T(0, tv(-100))[1] + 8 if tv(-100) > tv(100) else T(0, tv(100))[1] + 8, "B", 5)

    # cotas funcionales y envolventes: 100 (radio), Ø200 (rueda), (324) altura total y (120) alcance lateral
    xd = F(245, 0)[0] + 6
    sh.vdim(F(0, RY - 100)[1], F(0, RY)[1], F(238, 0)[0], F(245, 0)[0], xd, "100")
    sh.vdim(Lv(0, RY - 100)[1], Lv(0, RY + 100)[1], Lv(-100, RY - 100)[0], Lv(-100, RY + 100)[0], 28.0, "Ø200")
    sh.hdim(F(ZP1, 0)[0], F(238.3, 0)[0], F(ZP1, YP0)[1], F(238.3, RY - 100)[1], F(0, RY - 100)[1] - 10, "(120)")
    bb_y = max(s_["shape"].BoundingBox().ymax for v in INST.values() for s_ in v)
    htot = round(bb_y - (RY - 100))
    sh.vdim(F(0, RY - 100)[1], F(0, bb_y)[1], F(238, 0)[0], F(pivote(bb_y), 0)[0], xd + 11, f"({htot})")

    BORR(sh, 250, 136)
    sh.notes([
        "NOTAS:",
        "1. Primer diedro; vista B según flecha (ISO 128-30).",
        "   Corte A–A: hoja 3. Lista de partes: hoja 1.",
        "2. Bastidor en línea 05.1 (pieza adyacente).",
        "3. Neumático simplificado (sin dibujo de la banda).",
    ], x=250, y=124)
    if depurar:
        for vw, xd_, mp in ((VL, XL, Lv), (VT, XT, T)):
            for r in (14, 15, 16, 18, 19):
                for k, s_ in enumerate(INST[r]):
                    q = mp(*pr.to2d(s_["shape"].Center(), vw, xd_))
                    sh.ax.plot(*q, "ro", ms=2); sh.text(q[0] + 1, q[1], f"{r}.{k}", 1.8, color="r", ha="left")
    else:
        import globos_E3
        globos_E3.poner_h2(sh, Lv)
    sh.title_block(NOMBRE, "—", "E3", "1:2", "—", fecha=FECHA, excepciones=False, hoja="2 DE 3")
    sh.save(HERE / "E3_ensamble_direccion_hoja2_A3")


# =================================================================== HOJA 1: lista de partes
def hoja1():
    sh = Sheet()
    cols = [("REF", 11), ("CANT", 11), ("DENOMINACIÓN", 68), ("DESIGNACIÓN Y DATOS TÉCNICOS", 86), ("OBSERVACIONES", 44)]
    x0, ytop, h = 25.0, 282.0, 5.0
    W = sum(w for _, w in cols)
    cant = {r: len(pt.instancias()[r]) for r in INFO}
    cant[9] = 1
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
        "3. Rueda (9): subconjunto comercial, cantidad 1.",
        "4. Tornillería en acero inoxidable A2-70.",
    ], x=25, y=yb - 10)
    BORR(sh, 25, yb - 56)
    sh.title_block(NOMBRE, "—", "E3", "—", "—", fecha=FECHA, excepciones=False, hoja="1 DE 3", tol_general="—")
    sh.save(HERE / "E3_ensamble_direccion_hoja1_A3")


if __name__ == "__main__":
    import sys as _s
    hojas = _s.argv[1:] or ["1", "2", "3"]
    if "1" in hojas: hoja1()
    if "2" in hojas: hoja2()
    if "2d" in hojas: hoja2(True)
    if "3" in hojas:
        import globos_E3
        sh, m = hoja3(); globos_E3.poner(sh, m); guardar3(sh)
    print("ok E3")
