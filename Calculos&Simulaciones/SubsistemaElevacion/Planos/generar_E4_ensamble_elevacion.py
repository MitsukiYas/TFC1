"""Plano de ensamble (borrador) E4: mecanismo de elevacion, segun 1MTR03 (clase 1 y clase 7-8).

Hoja 1: lista de partes en hoja aparte (clase 7-8, p. 160-161: lista extensa), encabezados arriba (p. 159),
        version simplificada del curso (p. 157): REF, CANT, DENOMINACION, DESIGNACION Y DATOS TECNICOS, OBS.
Hoja 2: vistas generales (primer diedro) a 1:5, globos (ISO 6433) de las partes mayores y cotas funcionales.
Hoja 3: corte A-A por los ejes de los pivotes de la base, a 1:2, con globos de las partes menores.
Vistas y cortes proyectados del STEP MECANISMO_ELEVACION separado por piezas (HLR de OpenCascade).
"""
import math, sys, pickle
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "SubsistemaEstructura" / "Planos" / "Normalizados"))
import cadquery as cq
import matplotlib.patches as mpatches
from OCP.BRepTools import BRepTools
from OCP.TopoDS import TopoDS_Shape
from OCP.BRep import BRep_Builder
import proyeccion as pr
from plano_pucp import Sheet, THICK, THIN, MM2PT
from dibujo_avanzado import adim, wavy_paper
import partes_elevacion as pe

FECHA = "01-12-2026"
NOMBRE = "MECANISMO DE ELEVACIÓN (ENSAMBLE)"


def ld(f):
    s = TopoDS_Shape(); BRepTools.Read_s(s, str(pe.MOD / f), BRep_Builder()); return cq.Shape.cast(s)


INST = {r: [ld(f) for f in fs] for r, fs in pe.instancias().items()}
INFO = {p[0]: p for p in pe.PARTES}


def piezas(corte=True):
    out = []
    for r, ss in INST.items():
        p = INFO[r]
        for s in ss:
            out.append(dict(shape=s, ref=r, corte=p[5] and corte, ang=p[6], esp=p[7]))
    return out


def dibujar(sh, view, xdir, mapf, plano=None, clip=None):
    """Vista o corte del conjunto. plano = (origen, normal hacia el observador)."""
    n0l, n0p = len(sh.ax.lines), len(sh.ax.patches)
    sols, secs = [], []
    for p in piezas():
        s = p["shape"]
        if plano is not None:
            o, n = cq.Vector(*plano[0]), cq.Vector(*plano[1]).normalized()
            bb = s.BoundingBox()
            d = [(cq.Vector(x, y, z) - o).dot(n) for x in (bb.xmin, bb.xmax) for y in (bb.ymin, bb.ymax) for z in (bb.zmin, bb.zmax)]
            if min(d) > 0:
                continue
            if max(d) > 0:
                if p["corte"]:                     # las piezas que no se cortan (clase 2) se dibujan enteras
                    secs.append((pr.section(s, plano[0], plano[1], view, xdir), p))
                    s = pr.half(s, plano[0], plano[1])
        sols.append(s)
    for l in pr.project(cq.Compound.makeCompound(sols), view, xdir)["vis"]:
        sh.line([mapf(*q) for q in l])
    for regs, p in secs:
        polys = [[mapf(*q) for q in loop] for r in regs for loop in r]
        if polys:
            sh.hatch(polys, spacing=p["esp"], angle=p["ang"])
            for poly in polys:
                sh.line(poly + [poly[0]])
    if clip is not None:
        cp = mpatches.Rectangle(clip[0], clip[1], clip[2], transform=sh.ax.transData, fill=False, lw=0)
        sh.ax.add_patch(cp)
        for a in sh.ax.lines[n0l:] + sh.ax.patches[n0p:]:
            if a is not cp and a.get_clip_path() is None:      # el achurado ya va recortado a su region
                a.set_clip_path(cp)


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


def ancla(ref, view, xdir, mapf, k=0, desp=(0, 0, 0)):
    c = INST[ref][k].Center() + cq.Vector(*desp)
    return mapf(*pr.to2d(c, view, xdir))


BORR = lambda sh, y=282: sh.text(25, y, "BORRADOR — no válido para fabricación", 3.5, ha="left", va="top", color="#c00000")


# =================================================================== HOJA 2: vistas generales 1:5
def hoja2():
    sh = Sheet()
    S = 0.2
    F = lambda x, y: (40 + S * (x - 30), 125 + S * (y + 117))       # frontal (desde +z)
    Lf = lambda z, y: (182 + S * (z + 62), 125 + S * (y + 117))     # lateral izq. (desde -x), a la derecha
    T = lambda x, v: (40 + S * (x - 30), 38 + S * (v + 285))        # superior (desde +y), debajo
    VF, XF = (0, 0, 1), (1, 0, 0)
    VL, XL = (-1, 0, 0), (0, 0, 1)
    dibujar(sh, VF, XF, F); dibujar(sh, VL, XL, Lf); dibujar(sh, (0, 1, 0), (1, 0, 0), T)
    aF = lambda r, k=0, d=(0, 0, 0): ancla(r, VF, XF, F, k, d)
    aL = lambda r, k=0, d=(0, 0, 0): ancla(r, VL, XL, Lf, k, d)
    # globos: columna derecha de la vista lateral, columna entre vistas y fila inferior (alineados, clase 7-8)
    for r, k, y in ((13, 1, 270), (10, 0, 258), (22, 2, 246), (7, 1, 226), (5, 0, 202), (29, 0, 176), (39, 0, 164), (2, 0, 152),
                    (20, 0, 138), (19, 0, 124)):
        globo(sh, aL(r, k), (262, y), r)
    for r, k, y in ((6, 0, 206), (4, 0, 198), (11, 0, 190), (31, 1, 182), (30, 0, 166), (3, 0, 158), (1, 0, 150),
                    (8, 0, 142), (17, 0, 134), (16, 0, 126), (9, 1, 118), (38, 1, 110)):
        globo(sh, aL(r, k), (168, y), r)
    for r, k, x in ((23, 0, 198), (18, 0, 212), (24, 0, 226)):
        globo(sh, aL(r, k), (x, 100), r)
    globos_apilados(sh, aL(48, 1), (160, 274), [48, 47, 43])
    globos_apilados(sh, aL(37, 11), (262, 188), [37, 45])
    xa = F(108.8, 0)[0]                                       # plano de corte A-A (hoja 3)
    sh.line([(xa, F(0, -117)[1] - 2), (xa, F(0, 195)[1])], THIN, (0, (8 * MM2PT, 1 * MM2PT, 0.5 * MM2PT, 1 * MM2PT)))
    sh.section_arrows((xa, F(0, 195)[1]), (0, 1), (1, 0), "A", gap=5)
    sh.section_arrows((xa, F(0, -117)[1] - 2), (0, -1), (1, 0), "A", gap=5)
    # cotas funcionales
    p0, p1, p2 = F(108.8, -22.8), F(108.8, 127.2), F(549.3, 384.6)
    sh.vdim(p0[1], p1[1], p0[0] - 3, p1[0] - 3, 34, "150")
    adim(sh, p0, p2, -12, "600")
    bb = cq.Compound.makeCompound([s for v in INST.values() for s in v]).BoundingBox()
    sh.vdim(F(0, bb.ymin)[1], F(0, bb.ymax)[1], F(bb.xmin, 0)[0], F(bb.xmin, 0)[0], 26, "(700)")
    sh.hdim(Lf(bb.zmin, 0)[0], Lf(bb.zmax, 0)[0], Lf(0, bb.ymin)[1], Lf(0, bb.ymin)[1], 116, "(347)", tx=Lf(bb.zmax, 0)[0] - 10)
    BORR(sh)
    sh.text(300, 112, "Posición representada: brazos a 42,8°", 2.5, ha="left")
    sh.text(300, 107, "(recorrido de 15° a 70°). Lista de partes: hoja 1.", 2.5, ha="left")
    sh.title_block(NOMBRE, "—", "E4", "1:5", "", fecha=FECHA, excepciones=False, hoja="2 DE 3")
    sh.save(HERE / "E4_ensamble_elevacion_hoja2_A3")



# =================================================================== HOJA 3: corte A-A 1:2
def hoja3():
    sh = Sheet()
    S3 = lambda z, y: (55 + 0.5 * (z + 62), 100 + 0.5 * (y + 117))
    V, X = (-1, 0, 0), (0, 0, 1)
    YT = 195.0
    dibujar(sh, V, X, S3, plano=((108.8, 0, 0), (-1, 0, 0)), clip=((45, 95), 195, S3(0, YT)[1] - 95))
    sh.line(wavy_paper((S3(-62, 0)[0] - 3, S3(0, YT)[1]), (S3(285, 0)[0] + 3, S3(0, YT)[1]), amp=1.2, waves=8), THIN)
    sh.text(S3(110, 0)[0], S3(0, YT)[1] + 8, "A–A (1:2)", 5)
    m = lambda x, y, z: S3(z, y)
    a = lambda r, k=0: S3(*pr.to2d(INST[r][k].Center(), V, X))
    def izq(r):                       # instancia visible mas a la izquierda (detras del plano de corte)
        c = [s_ for s_ in INST[r] if s_.BoundingBox().xmax > 108.8]
        return S3(*pr.to2d(min(c, key=lambda s_: s_.Center().z).Center(), V, X))
    for r, p, y in ((12, m(108.8, -22.8, 49.5), 160), (15, m(108.8, -30.4, 70), 146), (34, a(34, 0), 132)):
        globo(sh, p, (30, y), r)
    globos_apilados(sh, izq(33), (26, 176), [33, 40])
    globos_apilados(sh, (89.5, 178.0), (26, 194), [32, 28, 46, 41])     # grupo de tornillos de la cartela
    for r, p, y in ((21, m(108.8, -8, 185), 172), (26, m(108.8, -13.8, 242), 162), (25, m(108.8, -15.5, 188), 152),
                    (14, m(108.8, -22.8, 230), 142), (27, m(108.8, -34, 281.6), 132), (49, a(49, 1), 112)):
        globo(sh, p, (243, y), r)
    globos_apilados(sh, a(36, 3), (243, 122), [36, 44])
    globos_apilados(sh, a(35, 0), (243, 190), [35, 42])
    BORR(sh)
    sh.notes(["NOTAS:", "1. Ejes, pasadores, varillas, chavetas, tornillos, tuercas,",
              "   arandelas y prisioneros no se cortan (clase 2).",
              "   Motor, chumaceras y resortes",
              "   (comerciales) se dibujan sin cortar.",
              "2. Corte por el plano de los ejes de los pivotes",
              "   de la base (ver hoja 2).",
              "3. Lista de partes: hoja 1."], x=262, y=270)
    sh.title_block(NOMBRE, "—", "E4", "1:2", "", fecha=FECHA, excepciones=False, hoja="3 DE 3")
    sh.save(HERE / "E4_ensamble_elevacion_hoja3_A3")


# =================================================================== HOJA 1: lista de partes
def hoja1():
    sh = Sheet()
    cols = [("REF", 12), ("CANT", 12), ("DENOMINACIÓN", 70), ("DESIGNACIÓN Y DATOS TÉCNICOS", 84), ("OBSERVACIONES", 52)]
    x0, ytop, h = 25.0, 282.0, 4.2
    W = sum(w for _, w in cols)
    filas = [[c for c, _ in cols]] + [[str(p[0]), str(len(INST[p[0]])), p[2], p[3], p[4]] for p in pe.PARTES]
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
              "1. Ensamble en 3 hojas: 1 lista de partes,",
              "   2 vistas generales (1:5), 3 corte A–A (1:2).",
              "2. Numeración según el orden de montaje y la",
              "   importancia (clase 7-8): piezas fabricadas,",
              "   comerciales y, al final, la tornillería.",
              "3. Perillas (48): roscan en los pasadores M8;",
              "   en el CAD figuran como «M6».",
              "4. La viga V-Slot 2040 del subsistema de",
              "   orientación (plano E5) no es de este ensamble.",
              "5. Tornillería de acero inoxidable A2-70",
              "   (según el capítulo 503 de la tesis)."], x=262, y=282)
    sh.text(262, 196, "BORRADOR — no válido para fabricación", 3.5, ha="left", va="top", color="#c00000")
    sh.title_block(NOMBRE, "—", "E4", "—", "", fecha=FECHA, excepciones=False, hoja="1 DE 3")
    sh.save(HERE / "E4_ensamble_elevacion_hoja1_A3")


if __name__ == "__main__":
    import sys as _s
    hojas = _s.argv[1:] or ["1", "2", "3"]
    if "1" in hojas: hoja1()
    if "2" in hojas: hoja2()
    if "3" in hojas: hoja3()
    print("ok")
