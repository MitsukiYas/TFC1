import cadquery as cq, math, itertools
from OCP.BRepTools import BRepTools
from OCP.TopoDS import TopoDS_Shape
from OCP.BRep import BRep_Builder
def load(fn):
    s=TopoDS_Shape(); BRepTools.Read_s(s,fn,BRep_Builder()); return cq.Shape.cast(s)
AY, AZ = 54.078, -156.5                     # eje del sin fin (a lo largo de +x)
X = cq.Vector(1,0,0)
def cyl(d, x0, x1, y=AY, z=AZ):
    return cq.Solid.makeCylinder(d/2, x1-x0, cq.Vector(x0,y,z), X)
def ring(do, di, x0, x1, y=AY, z=AZ):
    return cyl(do,x0,x1,y,z).cut(cyl(di,x0-0.1,x1+0.1,y,z))
def box(x0,x1,y0,y1,z0,z1):
    return cq.Solid.makeBox(x1-x0,y1-y0,z1-z0,cq.Vector(x0,y0,z0))
FLAT = 2.0      # plano en D del motor: a 2,0 del eje (4,5 - 2,5), hacia +z
DM = 1.5        # el motor se aleja 1,5 mm respecto a v74
FACE = 41.5 + DM   # 43,0
SCREWS = [(y,z) for y in (38.578,69.578) for z in (-172.0,-141.0)]

# ---------------- sin fin nuevo
w = load("WORM_GEAR_ORIENTACIÓN_v21_1.brep")
w = w.fuse(cyl(5.0, 11.0, 18.7)).fuse(cyl(10.0, 18.6, 22.5))           # rellena agujero y prisioneros M2
w = w.cut(box(-20, -8.5, 0, 100, -200, -100))                           # muñón libre acortado a -8,5
w = w.fuse(cyl(10.0, 22.4, 33.0)).fuse(cyl(8.0, 32.9, 40.0))
w = w.cut(ring(8.2, 7.6, 38.0, 38.9))                                    # ranura DIN 471-8 (d2 7,6, m 0,9)
dbore = cyl(5.03, 18.0, 40.1).cut(box(17, 41, 0, 100, AZ+FLAT+0.05, AZ+10))
w = w.cut(dbore).clean().fix()
# ---------------- motor 17HS16-2004S1 (ficha): cara en FACE
m = box(FACE, FACE+39, AY-21.15, AY+21.15, AZ-21.15, AZ+21.15)
m = m.fuse(cyl(22.0, FACE-2, FACE+0.01))
sh = cyl(5.0, FACE-23, FACE+0.01).cut(box(FACE-24, FACE+1, 0, 100, AZ+FLAT, AZ+10))
m = m.fuse(sh)
for y,z in SCREWS: m = m.cut(cyl(3.0, FACE-0.1, FACE+4.5, y, z))       # 4-M3 prof. 4,5 min
# ---------------- placa del motor nueva (v12 alargada 1 mm en x = 38,5)
p0 = load("SOPORTE_WORM_GEAR_BOX_ORIENTACIÓN_v12_1.brep")
A = p0.cut(box(36.75, 200, -100, 200, -300, 0))
B = p0.cut(box(0, 36.75, -100, 200, -300, 0)).translate(cq.Vector(DM,0,0))
sec = p0.cut(box(0, 38.5, -100, 200, -300, 0)).cut(box(38.5+DM, 200, -100, 200, -300, 0)) if False else None
slab = p0.intersect(box(36.0, 37.5, -100, 200, -300, 0)).translate(cq.Vector(0.75,0,0))
# la rebanada de 1 mm se toma del tramo 38,5..39,5 de v12 (sección constante allí) y se coloca en 38,5..39,5
p = A.fuse(slab).fuse(B).clean()
p = p.fuse(cyl(17.0, 33.0, 40.5))                                         # rellena asiento/agujero viejos
p = p.cut(cyl(18.2, 32.9, 34.1)).cut(cyl(16.0, 34.0, 38.05)).cut(cyl(15.0, 38.0, 40.6))
p = p.cut(box(FACE, 120, AY-21.3, AY+21.3, AZ-21.3, AZ+21.3))   # holgura al cuerpo del motor (42,6)
for y,z in SCREWS: p = p.cut(cyl(3.4, 32.9, FACE+0.1, y, z))
p = p.clean()
# ---------------- carcasa: paso Ø14 y agujeros Ø3,4
c = load("CARCASA_WORM_GEAR_BOX_ORIENTACIÓN_v27_1.brep")
c = c.cut(cyl(14.0, 24.0, 33.1))
for y,z in SCREWS: c = c.cut(cyl(3.4, 30.5, 33.1, y, z))
c = c.clean()
# ---------------- comerciales
brg = ring(16.0, 13.2, 33.0, 38.0).fuse(ring(18.0, 15.9, 33.0, 34.1)).fuse(ring(12.0, 8.0, 33.0, 38.0))   # F688-2RS (aro interior Ø12 medido)
clip = ring(14.0, 7.6, 38.0, 38.8)                                         # DIN 471-8, s = 0,8
washers, screws = [], []
for y,z in SCREWS:
    screws.append(cyl(5.7, 29.35, 31.0, y, z).fuse(cyl(3.0, 31.0, 47.0, y, z)))   # ISO 7380 M3x16 (k 1,65)
mr125 = load("RODAMIENTO_MR125ZZ_v2_1.brep")
wheel = load("WORM_WHEEL_ORIENTACIÓN_v18_1.brep"); tapa = load("TAPA_CARCASA_GEAR_BOX_ORIENTACIÓN_v19_1.brep")
eje = load("EJE_ORIENTACIÓN_v16_1.brep")
parts = {"sinfin":w,"motor":m,"placa":p,"carcasa":c,"F688":brg,"anillo":clip,"MR125":mr125,"corona":wheel,"tapa":tapa,"eje":eje}
for i,(s) in enumerate(screws): parts[f"tornillo{i}"]=s
for i,(s) in enumerate(washers): parts[f"arandela{i}"]=s
for k,v in parts.items(): print(k, "valido", v.isValid(), "V=%.0f"%v.Volume())
print("--- interferencias (volumen comun > 0.01 mm3):")
names=list(parts)
for a,b in itertools.combinations(names,2):
    try:
        bb=parts[a].BoundingBox(); bb2=parts[b].BoundingBox()
        if bb.xmin>bb2.xmax or bb2.xmin>bb.xmax or bb.ymin>bb2.ymax or bb2.ymin>bb.ymax or bb.zmin>bb2.zmax or bb2.zmin>bb.zmax: continue
        v=parts[a].intersect(parts[b]).Volume()
        if v>0.01: print(f"  {a} x {b}: {v:.3f} mm3")
    except Exception as e: print("  err",a,b,e)
for k,v in parts.items():
    cq.exporters.export(cq.Workplane().add(v), f"nuevo_{k}.brep") if False else BRepTools.Write_s(v.wrapped, f"nuevo_{k}.brep")
print("hecho")
