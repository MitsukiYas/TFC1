"""Utilidades para planos de ensamble (1MTR03, clase 7-8): cortes de conjunto con HLR,
achurado por pieza, globos (ISO 6433) y lista de partes junto al cajetin (ISO 7573, version del curso)."""
import math, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "SubsistemaEstructura" / "Planos" / "Normalizados"))
import cadquery as cq
import matplotlib.patches as mpatches
from OCP.BRepTools import BRepTools
from OCP.TopoDS import TopoDS_Shape
from OCP.BRep import BRep_Builder
import proyeccion as pr
from plano_pucp import THIN, THICK, MM2PT

MOD = HERE / "modelos" / "ensamble"


def cargar(nombre):
    s = TopoDS_Shape(); BRepTools.Read_s(s, str(MOD / nombre), BRep_Builder())
    return cq.Shape.cast(s)


def conjunto(sh, piezas, view, xdir, mapf, plano=None, hidden_parts=()):
    """piezas: lista de dict(shape, corte(bool), ang, esp). plano = (origen, normal hacia el observador).
    Las piezas que se cortan pierden la mitad del lado del observador; las que no se cortan se dibujan
    enteras salvo que esten completas delante del plano (se omiten)."""
    sols = []
    secciones = []
    for p in piezas:
        s = p["shape"]
        if plano is not None:
            o, n = cq.Vector(*plano[0]), cq.Vector(*plano[1]).normalized()
            bb = s.BoundingBox()
            corners = [cq.Vector(x, y, z) for x in (bb.xmin, bb.xmax) for y in (bb.ymin, bb.ymax) for z in (bb.zmin, bb.zmax)]
            d = [(c - o).dot(n) for c in corners]
            if min(d) > 0:                       # pieza entera delante del plano: no se dibuja
                continue
            if p.get("corte", True) and max(d) > 0:
                secciones.append((pr.section(s, plano[0], plano[1], view, xdir), p))
                s = pr.half(s, plano[0], plano[1])
        sols.append(s)
    comp = cq.Compound.makeCompound(sols)
    for l in pr.project(comp, view, xdir)["vis"]:
        sh.line([mapf(*q) for q in l])
    for regs, p in secciones:
        polys = [[mapf(*q) for q in loop] for r in regs for loop in r]
        if not polys:
            continue
        if p.get("negro"):
            for poly in polys:
                sh.ax.add_patch(mpatches.Polygon(poly, closed=True, fc="k", ec="k", lw=0.3, zorder=3))
            continue
        sh.ax.add_patch(mpatches.Polygon(polys[0], closed=True, fc="white", ec="none", zorder=1)) if False else None
        sh.hatch(polys, spacing=p.get("esp", 2.5), angle=p.get("ang", 45))
        for poly in polys:
            sh.line(poly + [poly[0]])


def globo(sh, p_obj, centro, n, r=4.0):
    """Globo ISO 6433: circulo fino con el numero, linea fina terminada en punto dentro de la pieza."""
    dx, dy = p_obj[0] - centro[0], p_obj[1] - centro[1]
    L = math.hypot(dx, dy)
    sh.line([(centro[0] + dx / L * r, centro[1] + dy / L * r), p_obj], THIN)
    sh.ax.add_patch(mpatches.Circle(p_obj, 0.6, color="k", zorder=5))
    sh.circle(centro, 2 * r, THIN)
    sh.text(centro[0], centro[1], str(n), 5 if len(str(n)) == 1 else 4, va="center")


def globos_apilados(sh, p_obj, centro, nums, r=4.0, direc=(1, 0)):
    """Varias piezas en una misma linea de referencia (tornillo, tuerca, arandela): globos adyacentes."""
    globo(sh, p_obj, centro, nums[0], r)
    for i, n in enumerate(nums[1:], 1):
        c = (centro[0] + direc[0] * 2 * r * i, centro[1] + direc[1] * 2 * r * i)
        sh.circle(c, 2 * r, THIN)
        sh.text(c[0], c[1], str(n), 5 if len(str(n)) == 1 else 4, va="center")


COLS = [("REF", 12), ("CANT", 12), ("DENOMINACIÓN", 62), ("DESIGNACIÓN Y DATOS TÉCNICOS", 88), ("OBSERVACIONES", 56)]


def lista_partes(sh, filas, x0=180.0, y0=66.0, h=6.0):
    """Lista de partes sobre el cajetin, mismo ancho, encabezados abajo, REF 1 en la fila inferior."""
    lw = 0.35 * MM2PT
    W = sum(w for _, w in COLS)
    filas_todas = [[c for c, _ in COLS]] + filas
    for i, fila in enumerate(filas_todas):
        y = y0 + i * h
        sh.line([(x0, y + h), (x0 + W, y + h)], lw if i else 0.5 * MM2PT)
        cx = x0
        for (col, w), txt in zip(COLS, fila):
            ht = 2.5 if i else 2.2
            if i == 0 or col in ("REF", "CANT"):
                sh.text(cx + w / 2, y + h / 2, txt, ht, va="center")
            else:
                sh.text(cx + 1.2, y + h / 2, txt, ht if len(txt) < 46 else 2.0, ha="left", va="center")
            cx += w
    ytop = y0 + len(filas_todas) * h
    cx = x0
    for _, w in COLS + [("", 0)]:
        sh.line([(cx, y0), (cx, ytop)], lw)
        cx += w
    return ytop
