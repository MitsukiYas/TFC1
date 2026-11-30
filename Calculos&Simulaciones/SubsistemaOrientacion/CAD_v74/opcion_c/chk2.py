import cadquery as cq
exec(open('nuevo.py').read().split("# ---------------- sin fin nuevo")[0])
from OCP.BRepTools import BRepTools
def ld(n):
    s=TopoDS_Shape(); BRepTools.Read_s(s,f"nuevo_{n}.brep",BRep_Builder()); return cq.Shape.cast(s)
# sin fin simplificado: envolvente de filetes Ø14,5 entre 3,5 y 18,5
ws = cyl(5,-8.5,-0.25).fuse(cyl(10,-0.25,22.5)).fuse(cyl(14.5,3.5,18.5)).fuse(cyl(9.5,22.4,33)).fuse(cyl(8,32.9,40))
ws = ws.cut(ring(8.2,7.6,38.0,38.9)).cut(cyl(5.03,18.0,40.1).cut(box(17,41,0,100,AZ+FLAT+0.05,AZ+10))).clean()
print("simplificado valido", ws.isValid())
for n in ["motor","placa","carcasa","F688","anillo","MR125","tapa"]+[f"tornillo{i}" for i in range(4)]:
    v=ws.intersect(ld(n)).Volume()
    print(f"sinfin_simpl x {n}: {v:.3f}")
# holguras minimas radiales/axiales relevantes
from OCP.BRepExtrema import BRepExtrema_DistShapeShape
def dist(a,b):
    d=BRepExtrema_DistShapeShape(a.wrapped,b.wrapped); d.Perform(); return d.Value()
print("dist sinfin-carcasa", round(dist(ws,ld('carcasa')),3))
print("dist sinfin-motor(cuerpo/centrador)", round(dist(ws,ld('motor').cut(cyl(5.2,10,43.1))),3))
print("dist anillo-placa", round(dist(ld('anillo'),ld('placa')),3))
print("dist anillo-motor", round(dist(ld('anillo'),ld('motor')),3))
print("dist F688-carcasa", round(dist(ld('F688'),ld('carcasa')),3), " F688 aro int - carcasa", round(dist(ring(10.6,8,33,38),ld('carcasa')),3))
print("dist sinfin-placa", round(dist(ws,ld('placa')),3))
for i in range(4): print("dist tornillo%d-placa"%i, round(dist(ld(f'tornillo{i}').cut(cyl(10,40,48,0,0)),ld('placa')),3) if False else round(dist(ld(f'tornillo{i}'),ld('placa')),3))
