import math, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
from secutil import *
from render3d import render, frame
AY, AZ = 54.078, -156.5
p=ld("nuevo_placa.brep")
fig=plt.figure(figsize=(16,13))
for i,(el,az,t) in enumerate(((20,-135,"lado de la carcasa"),(20,45,"lado del motor"))):
    a=fig.add_axes([0.0+0.25*i,0.6,0.25,0.37],projection="3d"); V=render(a,p,color=(0.93,0.85,0.68)); frame(a,V,pad=1); a.view_init(elev=el,azim=az)
    a.set_title(f"Soporte del motor nuevo — {t}",fontsize=10.5,fontweight="bold",loc="left")
K="k"; THN=0.6
def arrowh(ax,x,y,dx,dy,s=1.0):
    from matplotlib.patches import Polygon
    n=math.hypot(dx,dy); dx/=n; dy/=n; px,py=-dy,dx
    ax.add_patch(Polygon([(x,y),(x-s*dx+0.3*s*px,y-s*dy+0.3*s*py),(x-s*dx-0.3*s*px,y-s*dy-0.3*s*py)],fc=K,ec=K,zorder=9))
def hdim(ax,x1,x2,y,t,fs=9,tx=None):
    ax.plot([x1,x2],[y,y],color=K,lw=THN,zorder=9); arrowh(ax,x1,y,-1,0); arrowh(ax,x2,y,1,0)
    ax.text(tx if tx is not None else (x1+x2)/2,y+0.3,t,ha="center",va="bottom",fontsize=fs,zorder=9)
def vdim(ax,x,y1,y2,t,fs=9,ha="right"):
    ax.plot([x,x],[y1,y2],color=K,lw=THN,zorder=9); arrowh(ax,x,y1,0,-1); arrowh(ax,x,y2,0,1)
    ax.text(x-0.3 if ha=="right" else x+0.3,(y1+y2)/2,t,rotation=90,ha=ha,va="center",fontsize=fs,zorder=9)
# ---------- vista frontal desde la carcasa: corte a x = 33,05 (cara de apoyo)
ax=fig.add_axes([0.5,0.5,0.5,0.48]); ax.set_aspect("equal"); ax.axis("off")
pr=lambda q:(-(q.Z()-AZ), q.Y()-AY)       # mirando hacia +x desde la carcasa: derecha = -z, arriba = +y
draw_faces(ax, section_faces(p, plane_x(33.05), pr), fc="#f3e6c9", hatch="\\\\\\\\")
ax.set_title("Vista desde la carcasa (cara de apoyo, x = 33)",fontsize=10.5,fontweight="bold",loc="left")
for (y,z) in [(38.578,-172.0),(38.578,-141.0),(69.578,-172.0),(69.578,-141.0)]:
    u,v=-(z-AZ),y-AY
    ax.plot([u-3,u+3],[v,v],color=K,lw=THN,ls=(0,(8,2,2,2))); ax.plot([u,u],[v-3,v+3],color=K,lw=THN,ls=(0,(8,2,2,2)))
ax.plot([-12,12],[0,0],color=K,lw=THN,ls=(0,(8,2,2,2))); ax.plot([0,0],[-12,12],color=K,lw=THN,ls=(0,(8,2,2,2)))
ax.add_patch(Circle((0,0),8.0,fill=False,ec=K,lw=0.9,ls=(0,(3,2))))  # asiento Ø16 (oculto)
ax.annotate("avellanado Ø18,2 × 1,05* (pestaña del F688)\ny asiento Ø16 (oculto)",xy=(-6.4,6.4),xytext=(-29,28),fontsize=9,arrowprops=dict(arrowstyle="-",lw=0.7))
ax.annotate("4 × Ø3,4 pasantes (M3), 31 × 31",xy=(-15.5-1.2,15.5+1.2),xytext=(12,29),fontsize=9,arrowprops=dict(arrowstyle="-",lw=0.7))
hdim(ax,-15.5,15.5,-28,"31"); vdim(ax,-27,-15.5,15.5,"31")
ax.set_xlim(-30,40); ax.set_ylim(-31,34)
# ---------- corte axial por el eje (plano z = AZ)
ax=fig.add_axes([0.02,0.02,0.96,0.52]); ax.set_aspect("equal"); ax.axis("off")
pr2=lambda q:(q.X(), q.Y()-AY)
draw_faces(ax, section_faces(p, plane_z(AZ), pr2), fc="#f3e6c9", hatch="\\\\\\\\")
ax.plot([28,80],[0,0],color=K,lw=THN,ls=(0,(12,2,2,2)))
ax.set_title("Corte por el eje del sin fin (plano medio) — cotas nuevas; * = propuesta",fontsize=10.5,fontweight="bold",loc="left")
top=12
hdim(ax,33,43,24,"10 (antes 8,5)"); 
for x in (33,43): ax.plot([x,x],[13,24.8],color=K,lw=THN)
hdim(ax,33,34.1,8.6,"",tx=31.6); ax.text(32.4,11.2,"1,05*",ha="right",va="center",fontsize=9)

hdim(ax,34.1,38.0,5.0,"3,9",tx=36.0)
hdim(ax,38.0,40.5,2.0,"2,5",tx=39.25)
vdim(ax,31.0,-9.1,9.1,"Ø18,2"); 
for yy in (9.1,-9.1): ax.plot([31.0,33.6],[yy,yy],color=K,lw=THN)
vdim(ax,35.8,-8.0,8.0,"Ø16 (ajuste en ABS*)",ha="left")
vdim(ax,39.3,-7.5,7.5,"Ø15",ha="left")
vdim(ax,42.0,-12.5,12.5,"Ø25 (centrador del motor, existente)",ha="left")
ax.text(47,-21,"Pared interior a 42,6 × 42,6 (el motor mide 42,3 máx.);\nlas paredes laterales se alargan 1,5 mm.",fontsize=9.5)
ax.text(47,-6,"Montaje: F688 desde la carcasa (pestaña en el avellanado);\nanillo DIN 471-8 desde el lado del motor por el Ø25 / Ø15;\nla carcasa aprieta la pestaña al ajustar los 4 tornillos.",fontsize=9.5)
ax.set_xlim(26,108); ax.set_ylim(-26,28)
plt.savefig("../esquema/soporte_motor_opcion_c.png",dpi=140); print("ok")
