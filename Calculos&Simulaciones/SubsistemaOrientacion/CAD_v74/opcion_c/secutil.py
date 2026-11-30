import cadquery as cq, math
import matplotlib.path as mpath, matplotlib.patches as mpatches
from OCP.BRepTools import BRepTools
from OCP.TopoDS import TopoDS_Shape
from OCP.BRep import BRep_Builder
from OCP.BRepAdaptor import BRepAdaptor_Curve
from OCP.TopExp import TopExp_Explorer
from OCP.TopAbs import TopAbs_EDGE
from OCP.TopoDS import TopoDS
def ld(fn):
    s=TopoDS_Shape(); BRepTools.Read_s(s,fn,BRep_Builder()); return cq.Shape.cast(s)
def wire_pts(w, proj, n=24):
    pts=[]
    for e in w.Edges():
        ad=BRepAdaptor_Curve(e.wrapped); u0,u1=ad.FirstParameter(),ad.LastParameter()
        k = 2 if e.geomType()=="LINE" else n
        ps=[ad.Value(u0+(u1-u0)*i/k) for i in range(k+1)]
        if e.wrapped.Orientation().name=="TopAbs_REVERSED": ps=ps[::-1]
        pts.append([proj(p) for p in ps])
    # encadenar
    chain=pts.pop(0)
    while pts:
        last=chain[-1]; best=None
        for i,s in enumerate(pts):
            for rev in (False,True):
                q=s[::-1] if rev else s
                d=(q[0][0]-last[0])**2+(q[0][1]-last[1])**2
                if best is None or d<best[0]: best=(d,i,rev)
        _,i,rev=best; s=pts.pop(i); chain+= (s[::-1] if rev else s)[1:]
    return chain
def section_faces(shape, plane, proj):
    """plane: cq.Face grande. Devuelve lista de (outer, [inners]) en 2D."""
    com = shape.intersect(plane)
    out=[]
    for f in com.Faces():
        o=wire_pts(f.outerWire(),proj); ins=[wire_pts(w,proj) for w in f.innerWires()]
        out.append((o,ins))
    return out
def draw_faces(ax, faces, fc="white", hatch=None, lw=1.1, z=2, ec="k", alpha=1):
    for o,ins in faces:
        verts=[];codes=[]
        for loop in [o]+ins:
            verts+=loop+[loop[0]]; codes+=[mpath.Path.MOVETO]+[mpath.Path.LINETO]*(len(loop)-1)+[mpath.Path.CLOSEPOLY]
        ax.add_patch(mpatches.PathPatch(mpath.Path(verts,codes),fc=fc,ec=ec,lw=lw,hatch=hatch,zorder=z,alpha=alpha))
def plane_z(z0, size=400):
    return cq.Face.makePlane(size,size,cq.Vector(0,50,z0),cq.Vector(0,0,1))
def plane_x(x0, size=400):
    return cq.Face.makePlane(size,size,cq.Vector(x0,50,-150),cq.Vector(1,0,0))
