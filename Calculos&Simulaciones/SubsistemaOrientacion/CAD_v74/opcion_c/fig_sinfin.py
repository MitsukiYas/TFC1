import math, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Circle
from secutil import ld
from render3d import render, frame
K="k"; THK=1.4; THN=0.6
fig=plt.figure(figsize=(16,12.5))
# ---------- 3D
ax3=fig.add_axes([0.0,0.55,0.42,0.42],projection="3d")
w=ld("nuevo_sinfin.brep"); V=render(ax3,w,color=(0.72,0.74,0.78)); frame(ax3,V,pad=1); ax3.view_init(elev=22,azim=-58)
ax3.set_title("Tornillo sin fin nuevo (AISI 1045) — vista 3D", fontsize=12, fontweight="bold", loc="left")
# ---------- vista principal 2:1 aprox (unidades mm del dibujo = mm de la pieza)
ax=fig.add_axes([0.02,0.02,0.96,0.52]); ax.set_aspect("equal"); ax.axis("off")
def L(pts,lw=THK,ls="-",c=K,z=3): ax.plot([p[0] for p in pts],[p[1] for p in pts],color=c,lw=lw,ls=ls,zorder=z,solid_capstyle="butt")
def P(pts,**kw): ax.add_patch(Polygon(pts,closed=True,**kw))
def arrowh(x,y,dx,dy,s=1.2):
    n=math.hypot(dx,dy); dx/=n; dy/=n; px,py=-dy,dx
    P([(x,y),(x-s*dx+0.3*s*px,y-s*dy+0.3*s*py),(x-s*dx-0.3*s*px,y-s*dy-0.3*s*py)],fc=K,ec=K,zorder=6)
def hdim(x1,x2,y,yf1,yf2,t,fs=10,tx=None):
    for x,yf in ((x1,yf1),(x2,yf2)): L([(x,yf+(0.6 if y>yf else -0.6)),(x,y+(0.8 if y>yf else -0.8))],THN)
    L([(x1,y),(x2,y)],THN); arrowh(x1,y,-1,0); arrowh(x2,y,1,0)
    ax.text(tx if tx is not None else (x1+x2)/2,y+0.35,t,ha="center",va="bottom",fontsize=fs)
def vdia(x,r,t,fs=10,dy=0):
    L([(x,-r),(x,r)],THN); arrowh(x,r,0,1); arrowh(x,-r,0,-1)
    ax.text(x-0.35,dy,t,rotation=90,ha="right",va="center",fontsize=fs)
# perfil (x de la pieza: 0 = extremo libre; en el ensamble x_pieza = x + 8,5)
o=8.5
prof=[(-8.5,2.2),(-8.2,2.5),(-0.25,2.5),(-0.25,5),(3.5,5),(3.5,5),(18.5,5),(22.5,5),(22.5,4.75),(33,4.75),(33,4),(37.99,4),(38.0,3.8),(38.9,3.8),(38.9,4),(39.6,4),(40,3.6)]
pr=[(x+o,r) for x,r in prof]
up=pr; lo=[(x,-r) for x,r in pr]
L(up); L(lo)
for x,r in pr:
    if x in (o-8.5+0.3, ): pass
for x in (-0.25,22.5,33,38.0,38.9):
    r=dict(prof)[x] if x in dict(prof) else 4
L([(0.0,-2.2),(0.0,2.2)]); L([(0.3,-2.5),(0.3,2.5)],THN)   # chaflan extremo libre
L([(48.5,-3.6),(48.5,3.6)]); L([(48.1,-4),(48.1,4)],THN)
for x in (8.25,31.0,41.5):
    pass
L([(8.25,-5),(8.25,5)]); L([(31.0,-5),(31.0,5)]); L([(31,4.75),(31,5)])
L([(41.5,-4.75),(41.5,4.75)]); L([(46.5,-3.8),(46.5,3.8)],THN); L([(47.4,-3.8),(47.4,3.8)],THN)
# filetes: cresta (gruesa) y raiz (fina)
L([(12.0,7.25),(27.0,7.25)]); L([(12.0,-7.25),(27.0,-7.25)])
L([(12.0,5),(12.0,7.25)]); L([(27.0,5),(27.0,7.25)]); L([(12.0,-5),(12.0,-7.25)]); L([(27.0,-5),(27.0,-7.25)])
L([(12.0,6.25),(27.0,6.25)],THN,ls=(0,(14,2,2,2)))     # linea de paso Ø12,5
L([(12.0,-6.25),(27.0,-6.25)],THN,ls=(0,(14,2,2,2)))
# corte local en el cubo (mitad superior, x_pieza 25 -> 48,5): agujero en D
xb0=26.5; xb1=48.5; XS=26.0
P([(25.2,5),(25.2,2.05),(xb0,2.05),(xb0,0.6),(xb0,2.05)],fc="none",ec="none")
hatch_poly=[(XS,5),(31,5),(31,4.75),(41.5,4.75),(41.5,4),(46.5,4),(46.5,3.8),(47.4,3.8),(47.4,4),(48.1,4),(48.5,3.6),(48.5,2.05),(xb0,2.05),(xb0,0),(XS,0)]
P(hatch_poly,fc="white",ec="none",hatch="////",zorder=2)
L([(xb0,0),(xb0,2.05),(48.5,2.05)])
ys=[i*0.25 for i in range(21)]; L([(XS+0.25*math.sin(3*y),y) for y in ys],THN)
L([(xb0,-2.5),(48.5,-2.5)],THN,ls=(0,(3,2)))            # agujero oculto en la mitad inferior
L([(xb0,-2.5),(xb0,0)],THN,ls=(0,(3,2)))
L([(-3,0),(52,0)],THN,ls=(0,(14,2,2,2)))
# cotas de longitud (desde el extremo libre)
yb=-12.5
hdim(0,8.25,yb,-2.5,-5,"8,25"); hdim(8.25,12.0,yb,-5,-7.25,"3,75",tx=10.1); hdim(12.0,27.0,yb,-7.25,-7.25,"15 (filetes)")
hdim(27.0,31.0,yb,-7.25,-5,"4"); hdim(31.0,41.5,yb,-5,-4.75,"10,5"); hdim(41.5,48.5,yb,-4.75,-4,"7")
hdim(0,48.5,yb-5,-2.5,-4,"48,5")
hdim(41.5,46.5,10.0,4,4,"5 (= ancho F688)",fs=9); hdim(46.5,47.4,13.5,3.8,3.8,"",fs=9)
ax.text(46.95,14.0,"0,9",ha="center",va="bottom",fontsize=9)
hdim(xb0,48.5,17.5,2.05,2.05,"22 (prof. agujero en D)",fs=9)
# diametros
vdia(4.0,2.5,"Ø5 k5*",9); vdia(10.0,5,"Ø10",9); vdia(17,7.25,"De 14,5",9); vdia(36,4.75,"Ø9,5",9,dy=-2.3); vdia(44,4,"Ø8 k5*",9,dy=-2)
ax.text(52.5,3.0,"ranura DIN 471-8:\nØ7,6 × 0,9 (n ≥ 0,6 → 1,1)",fontsize=9,va="center")
L([(47.0,3.8),(52.3,3.0)],THN)
L([(44,6.0),(44,7.6)],THK); L([(44,7.6),(45.6,7.6)],THK); arrowh(46.4,7.6,1,0,0.9); ax.text(43.6,7.0,"A",fontsize=12,fontweight="bold",ha="right")
L([(44,-6.0),(44,-7.6)],THK); L([(44,-7.6),(45.6,-7.6)],THK); arrowh(46.4,-7.6,1,0,0.9); ax.text(43.6,-7.0,"A",fontsize=12,fontweight="bold",ha="right",va="top")
ax.text(-3,22,"Vista con corte local (escala aprox. 1:1 del dibujo; cotas en mm). * = ajuste propuesto",fontsize=11,fontweight="bold")
# seccion A-A
cx,cy=66,0; R=4
th=[i*2*math.pi/200 for i in range(201)]
P([(cx+R*math.cos(t),cy+R*math.sin(t)) for t in th],fc="white",ec=K,lw=THK,hatch="////")
a=math.acos(2.05/2.5)
dpts=[(cx+2.5*math.cos(t),cy+2.5*math.sin(t)) for t in [math.pi/2+a+(2*math.pi-2*a)*i/120 for i in range(121)]]
P(dpts,fc="white",ec=K,lw=THK,zorder=4)
L([(cx-3,cy),(cx+3,cy)],THN,ls=(0,(8,2,2,2))); L([(cx,cy-5.5),(cx,cy+5.5)],THN,ls=(0,(8,2,2,2)))
ax.text(cx,6.6,"A–A (2:1 respecto a la vista)",ha="center",fontsize=10,fontweight="bold")
L([(cx+5,cy+2.05),(cx+8,cy+2.05)],THN); L([(cx+5,cy-2.5),(cx+8,cy-2.5)],THN); L([(cx+7,cy-2.5),(cx+7,cy+2.05)],THN)
arrowh(cx+7,cy+2.05,0,1,0.9); arrowh(cx+7,cy-2.5,0,-1,0.9); ax.text(cx+7.4,cy-0.2,"4,55 +0,05/0*",fontsize=9,va="center")
ax.text(cx-6,cy-6.2,"agujero Ø5 F7*\n(eje del motor: Ø5 0/−0,012,\nplano en D 4,5 ± 0,1)",fontsize=9,va="top")
ax.set_xlim(-6,82); ax.set_ylim(-20,24)
# ---------- tabla de datos
tx=fig.add_axes([0.45,0.57,0.53,0.4]); tx.axis("off")
rows=[("Material","AISI 1045, flancos pulidos (como en el .tex)"),("Módulo axial / entradas","m = 1 / Z1 = 1 (sentido de hélice: igual que en v74)"),
("Diámetros","De 14,5 · paso 12,5 · raíz 10"),("Paso axial / avance","px = π = 3,14 mm · λ = 4,574°"),
("Apoyo libre","muñón Ø5 k5*: MR125ZZ (5×12×4) con el aro exterior\ndeslizante en el asiento Ø12,05 de la carcasa"),
("Apoyo fijo","asiento Ø8 k5*: F688-2RS (8×16×5, pestaña Ø18×1,1);\nhombro Ø9,5 + anillo DIN 471-8"),
("Unión con el motor","agujero Ø5 F7* en D (4,55*), 22 de profundidad,\nsin prisioneros: transmite torque, desliza axialmente"),
("Cambios respecto a v74","sin agujero Ø5 ni prisioneros M2 en el cubo; muñón libre\nacortado 0,5; nuevo tramo Ø9,5 + asiento Ø8 con ranura"),
("Pendiente","* ajustes propuestos; sentido de hélice y chaflanes\nen el plano mecánico")]
y=0.98
tx.text(0,y,"Datos del sin fin (opción c)",fontsize=12,fontweight="bold",va="top"); y-=0.09
for a,b in rows:
    tx.text(0,y,a,fontsize=10,fontweight="bold",va="top"); tx.text(0.33,y,b,fontsize=10,va="top"); y-=0.085 if "\n" not in b else 0.115
plt.savefig("../esquema/sinfin_opcion_c.png",dpi=140); print("ok")
