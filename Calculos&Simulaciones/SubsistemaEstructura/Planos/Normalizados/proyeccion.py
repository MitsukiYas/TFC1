"""Proyeccion ortogonal con eliminacion de lineas ocultas (HLR de OpenCascade) y cortes planos.

Convenciones: `view` es la direccion desde la pieza hacia el observador; `xdir` es la direccion
del modelo que aparece hacia la derecha en el papel; la vertical del papel es view x xdir.
Las funciones devuelven polilineas 2D en mm del modelo (sin escalar ni trasladar).
"""
import cadquery as cq
from OCP.BRepLib import BRepLib
from OCP.gp import gp_Ax2, gp_Dir, gp_Pnt
from OCP.HLRAlgo import HLRAlgo_Projector
from OCP.HLRBRep import HLRBRep_Algo, HLRBRep_HLRToShape


def _basis(view, xdir):
    v = cq.Vector(*view).normalized()
    x = cq.Vector(*xdir).normalized()
    y = v.cross(x)
    return v, x, y


def to2d(p, view, xdir):
    _, x, y = _basis(view, xdir)
    p = cq.Vector(*p) if not isinstance(p, cq.Vector) else p
    return (p.dot(x), p.dot(y))


def project(shape, view, xdir, hidden=False, smooth=False, tol=0.05):
    """Aristas visibles (y opcionalmente ocultas) de `shape` como polilineas 2D."""
    sh = shape.val() if isinstance(shape, cq.Workplane) else shape
    hlr = HLRBRep_Algo()
    hlr.Add(sh.wrapped)
    hlr.Projector(HLRAlgo_Projector(gp_Ax2(gp_Pnt(0, 0, 0), gp_Dir(*view), gp_Dir(*xdir))))
    hlr.Update()
    hlr.Hide()
    h = HLRBRep_HLRToShape(hlr)
    groups = {"vis": [h.VCompound(), h.OutLineVCompound()] + ([h.Rg1LineVCompound()] if smooth else []),
              "hid": [h.HCompound(), h.OutLineHCompound()] if hidden else []}
    out = {}
    for key, comps in groups.items():
        lines = []
        for c in comps:
            if c.IsNull():
                continue
            BRepLib.BuildCurves3d_s(c, 1e-6)
            for e in cq.Shape.cast(c).Edges():
                n = max(2, int(e.Length() / tol / 20) + 2) if e.geomType() != "LINE" else 2
                pts = e.positions([i / (n - 1) for i in range(n)]) if n > 2 else [e.startPoint(), e.endPoint()]
                lines.append([(p.x, p.y) for p in pts])
        out[key] = lines
    return out


def section(part, origin, normal, view, xdir, n=120):
    """Regiones de corte de `part` con el plano (origin, normal) como listas de poligonos 2D.
    Cada region es [contorno_exterior, agujero1, ...]."""
    sh = part.val() if isinstance(part, cq.Workplane) else part
    big = cq.Face.makePlane(2000, 2000, cq.Vector(*origin), cq.Vector(*normal))
    sec = sh.intersect(big)
    regions = []
    for f in sec.Faces():
        loops = [f.outerWire()] + f.innerWires()
        polys = []
        for w in loops:
            ps = w.positions([i / (n * 4 - 1) for i in range(n * 4)])
            polys.append([to2d(p, view, xdir) for p in ps])
        regions.append(polys)
    return regions


def half(shape, origin, normal):
    """Conserva la parte de `shape` detras del plano (lado opuesto a `normal`)."""
    sh = shape.val() if isinstance(shape, cq.Workplane) else shape
    o = cq.Vector(*origin)
    nrm = cq.Vector(*normal).normalized()
    box = cq.Solid.makeBox(2000, 2000, 2000, o - cq.Vector(1000, 1000, 1000))
    cutter = box.translate(nrm * 1000)
    return sh.cut(cutter)
