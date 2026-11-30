"""Corte esquematico a escala de la opcion c) del apoyo del sin fin: union deslizante en D (STEP v74; * = propuesta)."""
import math
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Circle, FancyArrowPatch

fig, ax = plt.subplots(figsize=(13.5, 14))
K = "k"
def poly(pts, fc="white", hatch=None, lw=1.2, z=2, ec=K, ls="-"):
    ax.add_patch(Polygon(pts, closed=True, fc=fc, ec=ec, lw=lw, hatch=hatch, zorder=z, ls=ls))
def both(x0, x1, r0, r1, **kw):
    poly([(x0, r0), (x1, r0), (x1, r1), (x0, r1)], **kw)
    poly([(x0, -r0), (x1, -r0), (x1, -r1), (x0, -r1)], **kw)
def label(xy, txt, xyt, ha="left", c="k", fs=10, bold=False):
    ax.annotate(txt, xy=xy, xytext=xyt, fontsize=fs, ha=ha, va="center", color=c,
                fontweight="bold" if bold else None,
                arrowprops=dict(arrowstyle="-", lw=0.8, color=c, shrinkA=0, shrinkB=0), zorder=20)
    ax.plot(*xy, "o", ms=2.5, color=c, zorder=21)
def bearing(x0, w, ri, rio, roi, ro):
    both(x0, x0 + w, ri, rio, fc="#cfcfcf", z=5)
    both(x0, x0 + w, roi, ro, fc="#cfcfcf", z=5)
    rb = (roi - rio) / 2 * 0.95
    for s in (1, -1):
        ax.add_patch(Circle((x0 + w / 2, s * (rio + roi) / 2), rb, fc="#555", ec=K, zorder=6))
        for x in (x0, x0 + w):
            ax.plot([x, x], [s * rio, s * roi], color=K, lw=0.6, zorder=6)

CAS = dict(fc="#e6e6e6", hatch="////")
PL = dict(fc="#f3e6c9", hatch="\\\\\\\\")
WH = dict(fc="#bdbdbd", hatch="xx")            # sin fin en corte local
# carcasa
poly([(-11, -10), (-9, -10), (-9, 10), (-11, 10)], **CAS)
both(-9, -5, 6.0, 10, **CAS)
both(25, 33, 5.0, 10, **CAS)
ax.text(-31, 12, "CARCASA (ABS)", fontsize=10, fontweight="bold")
# placa del motor (sin cambios de posicion)
both(33, 36.5, 6.0, 16, **PL)                  # asiento Ø12
both(36.5, 39, 5.5, 16, **PL)                  # cavidad Ø11* para el anillo
both(39, 41.5, 12.5, 16, **PL)                 # centrador Ø25 del motor (existente)
both(39, 41.5, 5.5, 11.0, **PL)
# motor (misma posicion que en v74: cara en x = 41,5)
poly([(41.5, -21), (60, -21), (60, 21), (41.5, 21)], fc="#9ecae1", z=1, ec="none")
ax.plot([60, 41.5, 41.5, 60], [21, 21, -21, -21], color=K, lw=1.2)
yy2 = [i / 30 * 42 - 21 for i in range(31)]
ax.plot([60 + 0.8 * math.sin(y / 3) for y in yy2], yy2, color=K, lw=0.8)
poly([(39.2, -11), (41.5, -11), (41.5, 11), (39.2, 11)], fc="#9ecae1", z=1)
ax.text(51.5, 12, "MOTOR\nNEMA 17\n(misma posición\nque en v74)", ha="center", va="center", fontsize=10, fontweight="bold")

# ---------------- sin fin: vista hasta x = 12, corte local desde x = 12
W = "#bdbdbd"
poly([(-8.5, 2.5), (-0.25, 2.5), (-0.25, 5), (12, 5), (12, -5), (-0.25, -5), (-0.25, -2.5), (-8.5, -2.5)], fc=W, z=4)
for xs in range(0, 18, 3):
    x = xs * math.pi / 3
    for s in (1, -1):
        poly([(x, s * 5), (x + 0.75, s * 7.25), (x + 2.0, s * 7.25), (x + 2.75, s * 5)], fc=W, z=4, lw=0.9)
# corte local (paredes rayadas alrededor del agujero en D)
prof = [(12, 5), (22.5, 5), (22.5, 4.5), (33, 4.5), (33, 4.0), (36.9, 4.0), (36.9, 3.8), (37.7, 3.8), (37.7, 4.0), (38.5, 4.0)]
top = prof + [(38.5, 2.5), (17.0, 2.5), (17.0, 0.0), (12, 0.0)]
poly(top, **WH, z=4)
bot = [(x, -r) for x, r in prof] + [(38.5, -2.5), (17.0, -2.5), (17.0, 0.0), (12, 0.0)]
poly(bot, **WH, z=4)
# limite del corte local (linea a mano alzada)
yy = [i / 20 * 14 - 7 for i in range(21)]
ax.plot([12 + 0.6 * math.sin(3 * y) for y in yy], yy, color=K, lw=0.8, zorder=7)
# eje del motor dentro del agujero (sin cortar) con su plano en D (arriba)
poly([(17.5, -2.5), (41.5, -2.5), (41.5, 2.0), (17.5, 2.0)], fc="#d9d9d9", z=5)
ax.plot([17.5, 41.5], [2.0, 2.0], color=K, lw=1.0, zorder=6)
poly([(17.0, 2.0), (38.5, 2.0), (38.5, 2.5), (17.0, 2.5)], fc="white", ec="white", lw=0, z=5)  # agujero plano en D (se ve la pared)
poly([(17.0, 2.0), (38.5, 2.0), (38.5, 2.5), (17.0, 2.5)], **WH, z=5)
ax.plot([-13, 62], [0, 0], color=K, lw=0.6, ls=(0, (12, 2, 2, 2)), zorder=9)
# rodamientos
bearing(-9.0, 4.0, 2.5, 3.25, 5.25, 6.0)                       # MR125ZZ libre (modelo del STEP)
bearing(33.0, 3.5, 4.0, 4.6, 5.4, 6.0)                         # 8 x 12 x 3,5* (aros esquematicos)
for s in (1, -1):                                              # anillo DIN 471-8
    poly([(36.9, s * 3.8), (37.6, s * 3.8), (37.6, s * 5.3), (36.9, s * 5.3)], fc="k", z=7)

# corona y eje basculante
cx, cy = 8.6, 21.08
teeth = []
for i in range(30):
    a0 = 2 * math.pi * i / 30
    for da, r in ((-0.05, 13.75), (0.02, 16.0), (0.085, 16.0), (0.155, 13.75)):
        teeth.append((cx + r * math.cos(a0 + da), cy + r * math.sin(a0 + da)))
poly(teeth, fc="#e9c46a", hatch="////", z=1, lw=0.9)
ax.add_patch(Circle((cx, cy), 5.0, fc="#cfcfcf", ec=K, hatch="\\\\\\\\", lw=1.2, zorder=3))
ax.plot([cx - 22, cx + 22], [cy, cy], color=K, lw=0.6, ls=(0, (12, 2, 2, 2)))
ax.plot([cx, cx], [cy - 18, cy + 19], color=K, lw=0.6, ls=(0, (12, 2, 2, 2)))

# etiquetas
label((cx - 3, cy + 1), "eje basculante Ø10", (-31, 25))
label((cx - 11, cy + 9), "corona m = 1, z = 30 (bronce)", (-12, 39))
label((-7, -4.25), "MR125ZZ LIBRE\n(sin cambios)", (-12, -27), c="#1f4e79", bold=True)
label((-8.5, 1.5), "muñón Ø5 acortado a x = −8,5\n(holgura axial ≥ 0,5*)", (-31, -37))
label((6, -6.5), "sin fin AISI 1045\nDe 14,5 / raíz Ø10", (2, -44))
label((28, -4.5), "tramo Ø9* (hombro del\naro interior)", (14, -52))
label((34.75, -4.3), "rodamiento FIJO 8 × 12 × 3,5*\n(p. ej. MR128ZZ) en el\nmismo asiento Ø12 de la placa", (38, -29), c="#006400", bold=True)
label((35.5, 3.0), "manguito Ø8* del sin fin", (40, 28))
label((37.2, 5.0), "anillo DIN 471-8*", (40, 34))
label((29, 8), "pared de la carcasa: paso Ø10*, aprieta solo\nel aro EXTERIOR; retén o laberinto", (14, 52))
label((37.8, 14), "placa del motor (ABS): asiento Ø12,\ncavidad Ø11* para el anillo y centrador Ø25", (34, 43))
label((30, -2.6), "agujero Ø5 en D (deslizante, con\nholgura*), sin prisioneros", (38, -41))
label((36, -1.5), "eje Ø5 del motor con plano en D\n(confirmar en la ficha del 17HS19)", (38, -50))

ax.add_patch(FancyArrowPatch((3, -12), (31, -12), arrowstyle="<|-|>", mutation_scale=16, lw=2.2, color="#006400", zorder=15))
ax.text(17, -15.5, "Fa = 55 N (ambos sentidos)", ha="center", fontsize=9.5, color="#006400", fontweight="bold", zorder=15)
ax.text(-31, -55, "Torque: plano en D del eje del motor → sin fin.\nEmpuje: sin fin → hombro Ø9 o anillo DIN 471-8 → rodamiento FIJO → "
        "placa / carcasa → tornillos.\nEl eje del motor desliza dentro del agujero en D y tiene holgura radial: no recibe el empuje ni la carga "
        "radial del engrane.", fontsize=10, color="#006400", va="top")
ax.text(-31, 63, "Opción c): sin fin con unión deslizante en D al eje del motor\ncorte por el eje del sin fin (esquema a escala)",
        fontsize=14, fontweight="bold")
ax.text(-31, 56.5, "Medidas del STEP v74; * = propuesta a definir en el CAD (rodamiento de 8 mm y anillo\nDIN 471-8: verificar con su ficha y la tabla de la norma). Corte local en el cubo del sin fin.", fontsize=10, color="#555")
ax.set_xlim(-33, 64); ax.set_ylim(-64, 66); ax.set_aspect("equal"); ax.axis("off")
plt.tight_layout(); plt.savefig("opcion_c_sinfin.png", dpi=150)
print("ok")
