"""Ayudas para dibujar vistas y cortes proyectados (HLR) de un .brep en una hoja Sheet."""
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "SubsistemaEstructura" / "Planos" / "Normalizados"))
import cadquery as cq
from OCP.BRepTools import BRepTools
from OCP.TopoDS import TopoDS_Shape
from OCP.BRep import BRep_Builder
import proyeccion as pr
from plano_pucp import THIN


def cargar(nombre):
    s = TopoDS_Shape(); BRepTools.Read_s(s, str(HERE / "modelos" / nombre), BRep_Builder())
    return cq.Shape.cast(s)


def vista(sh, shape, view, xdir, mapf):
    for l in pr.project(shape, view, xdir)["vis"]:
        sh.line([mapf(*q) for q in l])


def corte(sh, shape, origin, normal, view, xdir, mapf, spacing=2.5):
    """Corte con el observador del lado de `normal` (se quita esa mitad)."""
    vista(sh, pr.half(shape, origin, normal), view, xdir, mapf)
    regs = pr.section(shape, origin, normal, view, xdir)
    polys = [[mapf(*q) for q in loop] for r in regs for loop in r]
    sh.hatch(polys, spacing=spacing)
    for poly in polys:
        sh.line(poly + [poly[0]])
    return regs
