"""Corte esquematico a escala de la opcion b) del apoyo del sin fin (medidas del STEP v74; * = propuesta)."""
import math
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Circle, Rectangle

fig, ax = plt.subplots(figsize=(16.5, 10.5))
K = "k"
def poly(pts, fc="white", hatch=None, lw=1.2, z=2, ec=K):
    ax.add_patch(Polygon(pts, closed=True, fc=fc, ec=ec, lw=lw, hatch=hatch, zorder=z))
def both(x0, x1, r0, r1, **kw):          # pieza de revolucion cortada: arriba y abajo
    poly([(x0, r0), (x1, r0), (x1, r1), (x0, r1)], **kw)
    poly([(x0, -r0), (x1, -r0), (x1, -r1), (x0, -r1)], **kw)
def label(xy, txt, xyt, ha="left", c="k", fs=10, bold=False):
    ax.annotate(txt, xy=xy, xytext=xyt, fontsize=fs, ha=ha, va="center", color=c,
                fontweight="bold" if bold else None,
                arrowprops=dict(arrowstyle="-", lw=0.8, color=c, shrinkA=0, shrinkB=0), zorder=20)
    ax.plot(*xy, "o", ms=2.5, color=c, zorder=21)

def bearing(xc, tag):
    w = 4.0
    both(xc - w / 2, xc + w / 2, 2.5, 3.25, fc="#cfcfcf", z=5)      # aro interior (Ø5 / Ø6,5)
    both(xc - w / 2, xc + w / 2, 5.25, 6.0, fc="#cfcfcf", z=5)      # aro exterior (Ø10,5 / Ø12)
    for s in (1, -1):
        ax.add_patch(Circle((xc, s * 4.25), 1.0, fc="#555", ec=K, zorder=6))
        ax.plot([xc - w / 2, xc - w / 2], [s * 3.25, s * 5.25], color=K, lw=0.6, zorder=6)
        ax.plot([xc + w / 2, xc + w / 2], [s * 3.25, s * 5.25], color=K, lw=0.6, zorder=6)

# ---------------- carcasa (ABS): fondo con asiento del rodamiento libre y pared del lado motor
CAS = dict(fc="#e6e6e6", hatch="////")
poly([(-11, -10), (-9, -10), (-9, 10), (-11, 10)], **CAS)                        # tapa del fondo
both(-9, -5, 6.0, 10, **CAS)                                                      # asiento Ø12
both(25, 33, 4.5, 10, **CAS)                                                      # pared lado motor, paso Ø9*
ax.text(-31, 12, "CARCASA (ABS)", fontsize=10, fontweight="bold")
# ---------------- placa del motor (ABS): asiento del rodamiento fijo
PL = dict(fc="#f3e6c9", hatch="\\\\\\\\")
both(33, 37, 6.0, 16, **PL)
both(37, 41.5, 4.5, 16, **PL)
# separadores y motor
for s in (1, -1):
    poly([(41.5, s * 13), (79, s * 13), (79, s * 15.5), (41.5, s * 15.5)], fc="#d9d9d9", z=1)
ax.text(64, 17.3, "separadores* (M3 largos: aprietan placa + rodamiento)", fontsize=9, ha="center")
poly([(79, -21), (110, -21), (110, 21), (79, 21)], fc="#9ecae1", z=1)
ax.text(94.5, 0, "MOTOR\nNEMA 17", ha="center", va="center", fontsize=11, fontweight="bold")
poly([(77, -2.5), (79.2, -2.5), (79.2, 2.5), (77, 2.5)], fc="#9ecae1", z=1)       # centrador

# ---------------- tornillo sin fin (eje, sin rayado) - medidas del STEP v74 y propuesta (*)
W = "#bdbdbd"
prof = [(-8.5, 2.5), (-0.25, 2.5), (-0.25, 5.0), (22.5, 5.0), (22.5, 3.0), (33, 3.0), (33, 2.5),
        (37.2, 2.5), (37.2, 2.4), (37.9, 2.4), (37.9, 2.5), (56, 2.5)]
up = prof + [(56, 0)] + [(x, 0) for x, _ in reversed(prof)][:-1]
poly([(x, r) for x, r in prof] + [(56, -2.5)] + [(x, -r) for x, r in reversed(prof)], fc=W, z=4)
for xs in range(0, 18, 3):                                  # filetes (paso axial 3,14)
    x = xs * math.pi / 3
    for s in (1, -1):
        poly([(x, s * 5), (x + 0.75, s * 7.25), (x + 2.0, s * 7.25), (x + 2.75, s * 5)], fc=W, z=4, lw=0.9)
ax.plot([-13, 112], [0, 0], color=K, lw=0.6, ls=(0, (12, 2, 2, 2)), zorder=9)
bearing(-7, "libre"); bearing(35, "fijo")
# anillo DIN 471-5 (esquematico)
for s in (1, -1):
    poly([(37.2, s * 2.4), (37.8, s * 2.4), (37.8, s * 4.1), (37.2, s * 4.1)], fc="k", z=7)
# acoplamiento flexible
poly([(45, -9.5), (71, -9.5), (71, 9.5), (45, 9.5)], fc="#f4a261", z=3)
for x in (52, 55, 58, 61, 64): ax.plot([x, x], [-9.5, 9.5], color=K, lw=0.6, zorder=3)
poly([(57, -2.5), (79.2, -2.5), (79.2, 2.5), (57, 2.5)], fc="#c7c7c7", z=2)        # eje del motor
ax.plot([56, 56], [-2.5, 2.5], color=K, lw=1.2, zorder=5)

# ---------------- corona (cortada por su plano medio) y eje basculante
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

# ---------------- etiquetas
label((cx - 3, cy + 1), "eje basculante Ø10", (-31, 25))
label((cx - 11, cy + 9), "corona m = 1, z = 30 (bronce)", (-12, 39))
label((-7, -4.25), "MR125ZZ LIBRE\naro ext. en su asiento;\naro int. desliza en el muñón", (-12, -28), c="#1f4e79", bold=True)
label((-8.5, 1.5), "muñón Ø5 (ajuste deslizante*)\nholgura axial al fondo ≥ 0,5*", (-30, -38))
label((10, -6.5), "sin fin AISI 1045\nDe 14,5 / raíz Ø10", (6, -40))
label((28, -3.0), "tramo Ø6* (hombro: apoya solo\nen el aro interior, Ø < 6,5)", (14, -49))
label((35, -4.25), "MR125ZZ FIJO", (41, -27), c="#006400", bold=True)
label((37.5, 3.8), "anillo DIN 471-5\n(ranura Ø4,8*)", (46, 30))
label((31, 8), "pared de la carcasa: paso Ø9* + retén o laberinto;\naprieta el aro EXTERIOR (Ø10,5–12), no el interior", (20, 50))
label((39, 12), "placa del motor (ABS):\nasiento Ø12 + fondo Ø9*", (52, 40))
label((50, -2.5), "muñón Ø5 al acoplamiento", (44, -35))
label((63, -9.5), "acoplamiento flexible 5–5\n(comercial, largo según ficha)", (64, -45))
label((83, -21), "el motor se aleja ≈ largo del acoplamiento", (76, -30))

# camino del empuje
from matplotlib.patches import FancyArrowPatch
for (p0, p1) in (((3, -12), (31, -12)),):
    ax.add_patch(FancyArrowPatch(p0, p1, arrowstyle="<|-|>", mutation_scale=16, lw=2.2, color="#006400", zorder=15))
ax.text(17, -15.5, "Fa = 55 N (ambos sentidos)", ha="center", fontsize=9.5, color="#006400", fontweight="bold", zorder=15)
ax.text(-12, -58, "Camino del empuje: sin fin → hombro Ø6 (hacia la carcasa) o anillo DIN 471-5 (hacia el motor) → aro interior → bolas → "
        "aro exterior → carcasa / placa → tornillos.\nEl acoplamiento solo transmite torque; el rodamiento libre solo toma carga radial.",
        fontsize=10, color="#006400", va="top")
ax.text(-12, 63, "Opción b): apoyo del tornillo sin fin — corte por el eje del sin fin (esquema a escala, medidas del STEP v74)",
        fontsize=14, fontweight="bold")
ax.text(-12, 58.5, "Ejes sin cortar (ISO 128-50). * = medida propuesta, a definir en el CAD (ranura y anillo: verificar con la tabla DIN 471; "
        "acoplamiento: con su ficha).", fontsize=10, color="#555")
ax.set_xlim(-32, 113); ax.set_ylim(-66, 66); ax.set_aspect("equal"); ax.axis("off")
plt.tight_layout(); plt.savefig("opcion_b_sinfin.png", dpi=150)
print("ok")
