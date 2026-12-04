"""Utilidades para planos de ensamble (1MTR03, clase 7-8): cortes de conjunto con HLR,
achurado por pieza, representacion simplificada de rodamientos (ISO 8826-1), globos (ISO 6433)
y lista de partes de 180 mm junto al cajetin (ISO 7573 / ISO 7200, version del curso)."""
import math, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "SubsistemaEstructura" / "Planos" / "Normalizados"))
import cadquery as cq
import matplotlib.patches as mpatches
from matplotlib.path import Path as MPath
from OCP.BRepTools import BRepTools
from OCP.TopoDS import TopoDS_Shape
from OCP.BRep import BRep_Builder
import proyeccion as pr
from plano_pucp import THIN, THICK, MM2PT

MOD = HERE / "modelos" / "ensamble"


def cargar(nombre):
    s = TopoDS_Shape(); BRepTools.Read_s(s, str(MOD / nombre), BRep_Builder())
    return cq.Shape.cast(s)


def _draw_bearing_section(sh, polys):
    """Representacion simplificada ISO 8826-1 de rodamiento en corte axial: contorno blanco con cruz fina (X)."""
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


def conjunto(sh, piezas, view, xdir, mapf, plano=None, hidden_parts=(), clip_circle=None):
    """piezas: lista de dict(shape, corte(bool), ang, esp, negro(bool), rodamiento(bool)).
    plano = (origen, normal hacia el observador).
    Las piezas que se cortan pierden la mitad del lado del observador; las que no se cortan se dibujan
    enteras salvo que esten completas delante del plano (se omiten)."""
    n_l0, n_p0 = len(sh.ax.lines), len(sh.ax.patches)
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
        if p.get("rodamiento"):
            _draw_bearing_section(sh, polys)
            continue
        sh.hatch(polys, spacing=p.get("esp", 2.5), angle=p.get("ang", 45))
        for poly in polys:
            sh.line(poly + [poly[0]])
    if clip_circle is not None:
        cx, cy, cr = clip_circle
        sh.circle((cx, cy), 2 * cr, THIN)


def globo(sh, p_obj, centro, n, r=4.0, end="dot"):
    """Globo ISO 6433: circulo fino con el numero, linea fina terminada en punto (interior) o flecha (borde)."""
    dx, dy = p_obj[0] - centro[0], p_obj[1] - centro[1]
    L = math.hypot(dx, dy)
    sh.line([(centro[0] + dx / L * r, centro[1] + dy / L * r), p_obj], THIN)
    if end == "arrow":
        sh.arrow(p_obj, (dx, dy), size=2.6)
    else:
        sh.ax.add_patch(mpatches.Circle(p_obj, 0.55, color="k", zorder=5))
    sh.circle(centro, 2 * r, THIN)
    sh.text(centro[0], centro[1], str(n), 4.5 if len(str(n)) == 1 else 3.8, va="center")


def globos_apilados(sh, p_obj, centro, nums, r=4.0, direc=(1, 0), end="dot"):
    """Varias piezas en una misma linea de referencia (tornillo, tuerca, arandela): globos adyacentes."""
    globo(sh, p_obj, centro, nums[0], r, end=end)
    for i, n in enumerate(nums[1:], 1):
        c = (centro[0] + direc[0] * 2 * r * i, centro[1] + direc[1] * 2 * r * i)
        sh.circle(c, 2 * r, THIN)
        sh.text(c[0], c[1], str(n), 4.5 if len(str(n)) == 1 else 3.8, va="center")


# Ancho exacto 180 mm (ISO 7200 / ISO 7573), alineado sobre el bloque principal PUCP (x = 230..410)
COLS = [("REF", 9), ("CANT", 10), ("DENOMINACIÓN", 52), ("DESIGNACIÓN Y DATOS TÉCNICOS", 67), ("OBSERVACIONES", 42)]


def lista_partes(sh, filas, x0=230.0, y0=66.0, h=5.5):
    """Lista de partes de 180 mm sobre el bloque principal del cajetin, encabezados abajo, REF 1 abajo."""
    lw = 0.35 * MM2PT
    lw_hdr = 0.5 * MM2PT
    W = sum(w for _, w in COLS)
    filas_todas = [[c for c, _ in COLS]] + filas
    sh.line([(x0, y0), (x0 + W, y0)], lw_hdr)
    for i, fila in enumerate(filas_todas):
        y = y0 + i * h
        sh.line([(x0, y + h), (x0 + W, y + h)], lw if i else lw_hdr)
        cx = x0
        for (col, w), txt in zip(COLS, fila):
            base_h = 2.1 if i else 1.85
            if txt:
                max_w = w - (1.4 if (i == 0 or col in ("REF", "CANT")) else 2.2)
                est_w = 0.62 * base_h * len(txt)
                ht = min(base_h, base_h * max_w / est_w) if est_w > max_w else base_h
                ht = max(1.35, ht)
            else:
                ht = base_h
            if i == 0 or col in ("REF", "CANT"):
                sh.text(cx + w / 2, y + h / 2, txt, ht, va="center")
            else:
                sh.text(cx + 1.1, y + h / 2, txt, ht, ha="left", va="center")
            cx += w
    ytop = y0 + len(filas_todas) * h
    cx = x0
    for _, w in COLS + [("", 0)]:
        sh.line([(cx, y0), (cx, ytop)], lw)
        cx += w
    return ytop
