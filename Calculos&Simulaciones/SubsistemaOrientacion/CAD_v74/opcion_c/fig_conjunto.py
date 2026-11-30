import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
import cadquery as cq
from matplotlib.patches import Circle, FancyArrowPatch, Polygon
from secutil import *
AY, AZ = 54.078, -156.5
P0 = {n: ld(f"nuevo_{n}.brep") for n in ["sinfin","motor","placa","carcasa","F688","anillo","MR125","corona","tapa","eje"]+[f"tornillo{i}" for i in range(4)]}
P = dict(P0); P["MR125"] = P0["MR125"].translate(cq.Vector(0.5,0,0))
fig, axs = plt.subplots(2, 1, figsize=(15, 19), gridspec_kw=dict(height_ratios=[1.35, 1]))
def setup(ax, title):
    ax.set_title(title, loc="left", fontsize=13, fontweight="bold"); ax.set_aspect("equal"); ax.axis("off")
STY = {"carcasa":dict(fc="#e6e6e6",hatch="////"), "tapa":dict(fc="#eeeeaa",hatch="////"),
       "placa":dict(fc="#f3e6c9",hatch="\\\\\\\\"), "corona":dict(fc="#e9c46a",hatch="\\\\\\\\"),
       "eje":dict(fc="#cfcfcf",hatch="////"), "F688":dict(fc="#bfbfbf",hatch="xxxx"), "MR125":dict(fc="#bfbfbf",hatch="xxxx"),
       "anillo":dict(fc="#222"), "motor":dict(fc="#9ecae1"), "sinfin":dict(fc="#c9c9c9")}
# ---------------- (a) corte por el eje del sin fin: plano z = AZ, vista desde +z (x a la derecha, y arriba)
ax=axs[0]; setup(ax,"(a) Corte por el eje del sin fin (plano medio de la caja) — modelo nuevo, escala real")
pr=lambda p:(p.X(),p.Y())
for n in ["carcasa","placa","corona","eje","F688","MR125","anillo","motor"]:
    draw_faces(ax, section_faces(P[n], plane_z(AZ), pr), **STY[n], z=3 if n!="motor" else 1)
# sin fin: vista (sin rayar) + corte local en el agujero en D (x > 16)
sf = section_faces(P["sinfin"], plane_z(AZ), pr)
draw_faces(ax, sf, fc="#c9c9c9", z=4)
import cadquery as cq
local = P["sinfin"].intersect(cq.Solid.makeBox(40,40,40,cq.Vector(16.5,AY-20,AZ-20)))
draw_faces(ax, section_faces(local, plane_z(AZ), pr), fc="#c9c9c9", hatch="xx", z=5)
ys=[AY-7+i*0.35 for i in range(41)]
ax.plot([16.5+0.35*math.sin(3*(y-AY)) for y in ys], ys, color="k", lw=0.8, zorder=6)
ax.plot([-14, 86], [AY, AY], color="k", lw=0.6, ls=(0,(12,2,2,2)), zorder=8)
# rodamientos: bolas (representacion)
for xc, rb, r in ((-6.5, 1.2, 4.25), (35.5, 1.5, 5.95)):
    for s in (1,-1): ax.add_patch(Circle((xc, AY+s*r), rb, fc="#555", ec="k", zorder=6))
def lab(xy, t, xyt, c="k", b=False, ha="left"):
    ax.annotate(t, xy=xy, xytext=xyt, fontsize=9.5, color=c, fontweight="bold" if b else None, ha=ha, va="center",
                arrowprops=dict(arrowstyle="-", lw=0.7, color=c), zorder=20); ax.plot(*xy,"o",ms=2.5,color=c,zorder=21)
lab((-9, 66), "CARCASA (ABS): solo cambia\nel paso del eje a Ø14", (-31, 86))
lab((29, AY+7.2), "paso Ø14 (antes Ø5 + ranura Ø7,1)", (2, 96))
lab((38, 72), "SOPORTE DEL MOTOR nuevo (ABS)", (40, 102))
lab((33.5, AY+8.6), "F688-2RS FIJO: pestaña Ø18 × 1,1 apretada\nentre la placa y la carcasa", (52, 93), c="#006400", b=True)
lab((38.4, AY+5.2), "anillo DIN 471-8 (ranura Ø7,6 × 0,9)", (60, 84))
lab((-6.5, AY-4.25), "MR125ZZ LIBRE: el aro exterior\ndesliza en su asiento Ø12,05", (-31, 38), c="#1f4e79", b=True)
lab((6, 44), "corona", (-31, 48))
lab((10, 33), "eje basculante", (-31, 26))
lab((21, AY-1.5), "eje Ø5 del motor\n(plano en D de 4,5)", (2, 1))
lab((30, AY-2.6), "agujero Ø5 en D,\nsin prisioneros", (30, 1))
lab((70, 40), "MOTOR 17HS16-2004S1\n(1,5 mm más lejos que en v74)", (62, 1))
ax.add_patch(FancyArrowPatch((3, 65), (31, 65), arrowstyle="<|-|>", mutation_scale=15, lw=2, color="#006400", zorder=15))
ax.text(12, 66.3, "Fa = 55 N", ha="center", va="bottom", fontsize=9.5, color="#006400", fontweight="bold", zorder=15)
ax.set_xlim(-32, 100); ax.set_ylim(-4, 106)
# ---------------- (b) corte por los tornillos: plano z = -141 (dos tornillos superiores)
ax=axs[1]; setup(ax,"(b) Corte por dos tornillos del motor (plano z = −141): los agujeros pasan por carcasa y placa")
for n in ["carcasa","placa","tapa","motor"]:
    draw_faces(ax, section_faces(P[n], plane_z(-141.0), pr), **STY[n], z=3 if n!="motor" else 1)
for i in range(4):
    draw_faces(ax, section_faces(P[f"tornillo{i}"], plane_z(-141.0), pr), fc="#d62828", z=6)
for yv in (38.578, 69.578):
    ax.plot([26, 52], [yv, yv], color="k", lw=0.6, ls=(0,(12,2,2,2)), zorder=8)
    ax.annotate("", xy=(43.0, yv+3.0), xytext=(47.0, yv+3.0), arrowprops=dict(arrowstyle="<->", lw=0.8), zorder=12)
    ax.text(45, yv+3.5, "4,0", ha="center", va="bottom", fontsize=9, zorder=12)
lab((30.2, 69.578+2.85), "ISO 7380 M3 × 16 (4×), sin arandela", (-10, 82))
lab((32, 38.578+1.7), "carcasa: agujero Ø3,4 (antes Ø2,5)", (-10, 28))
lab((37, 69.578-1.7), "placa: agujero Ø3,4", (-10, 60))
lab((45.5, 69.578+1.5), "rosca M3 del motor: prof. 4,5 mín.\n(el tornillo entra 4,0 mm)", (72, 82))
lab((60, 34.5), "pared del soporte: interior 42,6\n(el motor mide 42,3 máx.)", (72, 22))
ax.set_xlim(-12, 100); ax.set_ylim(15, 88)
plt.tight_layout(); plt.savefig("../esquema/conjunto_opcion_c.png", dpi=140); print("ok")
