# Planos de las piezas propias de la estructura (504) con nombres descriptivos. Medidas en mm.
# Actualización consolidada v3 (acero soldado AISI 1018 HR en F2):
#   - Soporte de motor en L: ala de apoyo compactada a 20 mm (igual al larguero 2020; brida en y = 20 mm).
#   - Soporte de pivote delantero soldado (F2): acero AISI 1018 HR (390 g/lado), alma 24 x 6 x 234 mm,
#     5 x M5x10 estándar (z = 10, 60, 110, 175, 215), 2 brazos diag. 16 x 6 (inf. u=-3..3, sup. u=49.2..55.2),
#     2 cilindros (Ø14xØ8 H7 y Ø18xØ12 H7 para GGB BB1012DP4), puente servo 44 x 18 x 4 con 2xØ3 H7 guía
#     y 2 pestañas tope soldadas a ±36° (2 x M4x25 + tuerca). Mecanizado post-soldadura.
#   - Soportes de gabinete y placa de batería: referencias a Ensto Cubo S (SPCP182510G) y Cubo D DABP122009G.
import os
import math
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle, Polygon
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

os.chdir(os.path.dirname(os.path.abspath(__file__)))

C = '#1d9e75'


def hdim(ax, x1, x2, y, txt, ext_from=None):
    ax.annotate('', xy=(x1, y), xytext=(x2, y), arrowprops=dict(arrowstyle='<->', lw=0.7))
    ax.text((x1 + x2) / 2, y + 1.5, txt, ha='center', va='bottom', fontsize=8)
    if ext_from is not None:
        for x in (x1, x2):
            ax.plot([x, x], [ext_from, y], lw=0.4, color='0.4')


def vdim(ax, y1, y2, x, txt, ext_from=None):
    ax.annotate('', xy=(x, y1), xytext=(x, y2), arrowprops=dict(arrowstyle='<->', lw=0.7))
    ax.text(x + 1.5, (y1 + y2) / 2, txt, ha='left', va='center', fontsize=8)
    if ext_from is not None:
        for y in (y1, y2):
            ax.plot([ext_from, x], [y, y], lw=0.4, color='0.4')


def rect(ax, x, y, w, h, fc=C, alpha=0.35, ls='-'):
    ax.add_patch(Rectangle((x, y), w, h, fc=fc if ls == '-' else 'none', ec='k', lw=0.8, alpha=1, ls=ls))
    if ls == '-':
        ax.add_patch(Rectangle((x, y), w, h, fc=fc, ec='none', alpha=alpha))


def hole(ax, x, y, d):
    ax.add_patch(Circle((x, y), d / 2, fc='white', ec='k', lw=0.8))
    ax.plot([x - d * 0.7, x + d * 0.7], [y, y], lw=0.3, color='0.4', ls='-.')
    ax.plot([x, x], [y - d * 0.7, y + d * 0.7], lw=0.3, color='0.4', ls='-.')


def fin(ax, titulo, xl, yl):
    ax.set_title(titulo, fontsize=9); ax.set_aspect('equal'); ax.set_xlim(*xl); ax.set_ylim(*yl); ax.axis('off')


# ---------------- Soporte de motor en L (20 mm de apoyo sobre larguero inferior) ----------------
fig, axs = plt.subplots(1, 3, figsize=(15, 5.6), gridspec_kw={'width_ratios': [1.35, 1.35, 0.8]})
a = axs[0]  # vista frontal (cara de la brida), x-z
rect(a, 0, 0, 66, 50); a.plot([0, 66], [4, 4], 'k--', lw=0.5)
hole(a, 30, 21, 26)
for ang in (45, 135, 225, 315):
    hole(a, 30 + 17.5 * math.cos(math.radians(ang)), 21 + 17.5 * math.sin(math.radians(ang)), 4.5)
a.add_patch(Circle((30, 21), 17.5, fc='none', ec='0.5', lw=0.4, ls='-.'))
hdim(a, 0, 66, 58, '66', 50); vdim(a, 0, 50, 72, '50', 66)
hdim(a, 0, 30, -8, '30', 0); vdim(a, 0, 21, -12, '21', 0)
a.text(47, 41, 'Ø26 H7\n4 × Ø4.5 en Ø35\n(a 45°)', fontsize=7.5)
fin(a, 'Vista frontal (cara de la brida CHP-42GP-775-02)', (-22, 92), (-16, 66))
a = axs[1]  # vista superior, x-y
rect(a, 0, 0, 66, 20); rect(a, 0, 16, 66, 4, alpha=0.7)
for x in (10, 30, 50):
    hole(a, x, 10, 5.5)
hdim(a, 0, 66, 26, '66', 20); vdim(a, 0, 20, 72, '20', 66)
hdim(a, 0, 10, -6, '10', 0); hdim(a, 10, 30, -6, '20'); hdim(a, 30, 50, -6, '20')
vdim(a, 0, 10, -8, '10', 0)
a.text(0, -16, '3 × Ø5.5 (M5 ISO 4762 a ranura superior del larguero; holgura cabeza 1.75 mm)', fontsize=7.3)
a.text(0, 22, 'ala vertical (4 mm, en y = 16..20)', fontsize=7)
fin(a, 'Vista superior (ala de apoyo)', (-14, 92), (-20, 36))
a = axs[2]  # vista lateral, y-z
a.add_patch(Polygon([(0, 0), (20, 0), (20, 50), (16, 50), (16, 4), (0, 4)], fc=C, ec='k', lw=0.8, alpha=0.5))
hdim(a, 0, 20, 56, '20', 50); vdim(a, 0, 50, 26, '50', 20); vdim(a, 0, 4, -6, '4', 0)
hdim(a, 16, 20, -6, '4', 0)
a.text(-4, -14, 'Radio interior R1', fontsize=7)
fin(a, 'Vista lateral', (-14, 40), (-18, 66))
fig.suptitle('Soporte de motor en L · 6061-T6, mecanizado de 4 mm · 2 piezas (izquierda y derecha, simétricas)\n'
             'Montaje: ala de apoyo sobre el larguero inferior en x = 20 a 86 mm (y = 0 a 20); eje del motor en x = 50, z = 41', fontsize=10)
plt.tight_layout(); plt.savefig('F1_soporte_motor.png', dpi=150); plt.close()

# ---------------- Soporte de gabinete en L ----------------
fig, axs = plt.subplots(1, 3, figsize=(16, 6), gridspec_kw={'width_ratios': [1.6, 1.6, 0.8]})
a = axs[0]
rect(a, 0, 0, 250, 123); rect(a, 0, 120, 250, 3, alpha=0.7)
for x in (25, 125, 225):
    hole(a, x, 10, 5.5)
rect(a, 0, 20, 250, 100, ls='--')
a.text(150, 70, 'apoyo del Ensto Cubo S\nSPCP182510G (250 × 100)', fontsize=7.5, ha='center')
hdim(a, 0, 250, 132, '250', 123); vdim(a, 0, 123, 258, '123', 250)
hdim(a, 0, 25, -10, '25', 0); hdim(a, 25, 125, -10, '100'); hdim(a, 125, 225, -10, '100')
vdim(a, 0, 10, -12, '10', 0)
a.text(0, -38, '3 × Ø5.5 al larguero inferior (y = 10). La base apoya sin tornillos sobre los travesaños de batería (x = 150 y 350)', fontsize=7.5)
fin(a, 'Vista superior (base)', (-22, 285), (-44, 150))
a = axs[1]
rect(a, 0, 0, 250, 186); rect(a, 0, 0, 250, 3, alpha=0.7)
rect(a, 0, 9, 250, 175, ls='--')
for x in (7.5, 242.5):
    for z in (16.5, 176.5):
        hole(a, x, z, 4.5)
a.text(125, 96, 'Ensto Cubo S SPCP182510G (250 × 175)\nelevado 6 mm sobre la base\n4 × Ø4.5 en 235 × 160 (plantilla de la base)', fontsize=8, ha='center')
hdim(a, 0, 250, 194, '250', 186); vdim(a, 0, 186, 258, '186', 250)
hdim(a, 0, 7.5, -10, '7.5', 0); hdim(a, 7.5, 242.5, -10, '235'); vdim(a, 0, 16.5, -12, '16.5', 0); vdim(a, 16.5, 176.5, -12, '160')
a.text(0, -30, 'Los agujeros inferiores quedan a 14.25 mm del borde de la base (fuera del plegado R6 + 2t = 12 mm).\nTornillos M4 con tuerca por el lado interior (diámetro de agujero no acotado en la plantilla: confirmar en el catálogo Ensto).', fontsize=7.3)
fin(a, 'Vista desde el interior (pared)', (-10, 285), (-40, 205))
a = axs[2]
a.add_patch(Polygon([(0, 0), (123, 0), (123, 186), (120, 186), (120, 3), (0, 3)], fc=C, ec='k', lw=0.8, alpha=0.5))
hdim(a, 0, 123, 194, '123', 186); vdim(a, 0, 186, 130, '186', 123); vdim(a, 0, 3, -8, '3', 0)
a.text(30, 20, 'Plegado a 90°\nradio interior 6 (2t)', fontsize=7.5)
fin(a, 'Vista lateral', (-20, 165), (-10, 205))
fig.suptitle('Soporte de gabinete en L · 5052-H32, chapa de 3 mm plegada · 2 piezas (izquierda y derecha, simétricas)\n'
             'Montaje: base sobre el larguero inferior y travesaños de batería en x = 90 a 340 mm; pared en y = 120 a 123', fontsize=10)
plt.tight_layout(); plt.savefig('F3_soporte_gabinete.png', dpi=150); plt.close()

# ---------------- Placa base de batería ----------------
fig, a = plt.subplots(figsize=(10, 6.5))
rect(a, 0, 0, 230, 140)
for x in (15, 215):
    for y in (45, 95):
        hole(a, x, y, 5.5)
rect(a, 15, 10, 200, 120, ls='--')
for x in (21, 209):
    for y in (25, 115):
        hole(a, x, y, 3.3)
a.text(115, 70, 'Ensto Cubo D DABP122009G (200 × 120)\n4 × M4 roscados en 188 × 90 (plantilla de la base)', fontsize=8, ha='center')
hdim(a, 0, 230, 150, '230', 140); vdim(a, 0, 140, 240, '140', 230)
hdim(a, 0, 15, -10, '15', 0); hdim(a, 15, 215, -10, '200'); vdim(a, 0, 45, -12, '45', 0); vdim(a, 45, 95, -12, '50')
hdim(a, 21, 209, 146, '188 (Cubo D)', 140); vdim(a, 25, 115, 256, '90', 230)
a.text(0, -26, '4 × Ø5.5 avellanados a 90° para M5 ISO 10642 a los travesaños de batería (x = 150 y 350), en y = 45 y 95 para no cruzarse con el Cubo D.\n4 × M4 roscados (Ø3.3) para el Cubo D: caen sobre los travesaños, por eso van roscados en la placa (sin tuerca).\nDiámetro de agujero del Cubo D no acotado en la plantilla: confirmar en el catálogo Ensto.', fontsize=7.6)
fin(a, 'Placa base de batería · 5052-H32, 4 mm · 1 pieza\nMontaje: x = 135 a 365, y = 130 a 270, sobre los travesaños de batería', (-25, 265), (-40, 165))
plt.tight_layout(); plt.savefig('F4_placa_bateria.png', dpi=150); plt.close()

# ---------------- Soporte de pivote delantero soldado F2 en acero AISI 1018 HR (v3: 290 g B-Rep) ----------------
KPI = 15.1
RAD = math.radians(KPI)
s15, c15, t15 = math.sin(RAD), math.cos(RAD), math.tan(RAD)
yb = lambda z: -100.0 + (z + 59.0) * t15
P0 = (yb(150.0), 150.0)
L2G = lambda v, u: (P0[0] + v * c15 + u * s15, P0[1] - v * s15 + u * c15)
v_web = lambda u: (-6.0 - P0[0] - u * s15) / c15
lrect = lambda v0, v1, u0, u1: [L2G(v0, u0), L2G(v1, u0), L2G(v1, u1), L2G(v0, u1)]

CF = '#4a7eb5'
CWELD = '#f08c2b'
arm_lo_pts = [L2G(7, -3), L2G(v_web(-3), -3), L2G(v_web(3), 3), L2G(7, 3)]
arm_hi_pts = [L2G(9, 49.2), L2G(v_web(49.2), 49.2), L2G(v_web(55.2), 55.2), L2G(9, 55.2)]


def weld_tri(ax, p0, p1, p2):
    ax.add_patch(Polygon([p0, p1, p2], closed=True, fc=CWELD, ec='#8a4600', lw=0.6, zorder=7))


def callout_f2(ax, xy, xytext, txt, fs=7.4, ha='left'):
    ax.annotate(txt, xy=xy, xytext=xytext, fontsize=fs, ha=ha, va='center', color='#102a43',
                bbox=dict(boxstyle='round,pad=0.22', fc='white', ec='#bcccdc', lw=0.6, alpha=0.95),
                arrowprops=dict(arrowstyle='->', color='#334e68', lw=0.65, shrinkA=2, shrinkB=2), zorder=10)


fig = plt.figure(figsize=(17.0, 10.2))
gs = fig.add_gridspec(2, 3, width_ratios=[1.35, 0.80, 1.15], height_ratios=[1.15, 0.95],
                      left=0.04, right=0.97, top=0.88, bottom=0.11, wspace=0.18, hspace=0.26)

# Panel 1 (columna izquierda): Vista lateral (y-z)
a = fig.add_subplot(gs[:, 0])
a.add_patch(Rectangle((0, 0), 20, 260, fc='0.90', ec='0.55', lw=0.55, ls='--', zorder=1))
a.text(10, 128, 'poste +\nlargueros\n(ref.)', ha='center', va='center', fontsize=6.8, color='0.4')
a.add_patch(Polygon([(-6, -4), (20, -4), (20, 0), (0, 0), (0, 230), (-6, 230)], fc=CF, ec='k', lw=0.85, alpha=0.72, zorder=2))
a.add_patch(Polygon(arm_lo_pts, fc=CF, ec='k', lw=0.85, alpha=0.78, zorder=2))
a.add_patch(Polygon(arm_hi_pts, fc=CF, ec='k', lw=0.85, alpha=0.78, zorder=2))
# Pestañas tope laterales (v = -9.5..+12.5, u = -3..+3) + tornillo M4x25 + contratuerca
a.add_patch(Polygon(lrect(-9.5, 12.5, -3, 3), fc='#7aa4d0', ec='#1a202c', lw=0.75, ls='--', alpha=0.55, zorder=2.5))
a.add_patch(Polygon(lrect(-11.84, 17.5, -1.8, 1.8), fc='#5a6672', ec='#1a202c', lw=0.65, ls='--', alpha=0.75, zorder=2.6))
# Cilindros torneados (inf Ø14xØ8x12 u=-6..+6, sup Ø18xØ12x12 u=46.2..58.2) + puente servo 44x18x4 (u=54.2..58.2)
a.add_patch(Polygon(lrect(-7, 7, -6, 6), fc=CF, ec='k', lw=0.85, alpha=0.90, zorder=3))
a.add_patch(Polygon(lrect(-9, 9, 46.2, 58.2), fc=CF, ec='k', lw=0.85, alpha=0.90, zorder=3))
a.add_patch(Polygon(lrect(-9, 9, 54.2, 58.2), fc='#2c5282', ec='k', lw=0.85, alpha=0.95, zorder=3.5))
for (u0, u1, rin) in [(-6, 6, 4.0), (46.2, 58.2, 6.0)]:
    p1, p2 = L2G(-rin, u0), L2G(-rin, u1)
    p3, p4 = L2G(rin, u0), L2G(rin, u1)
    a.plot([p1[0], p2[0]], [p1[1], p2[1]], 'k--', lw=0.7, zorder=5)
    a.plot([p3[0], p4[0]], [p3[1], p4[1]], 'k--', lw=0.7, zorder=5)
a.plot([yb(125), yb(232)], [125, 232], 'k-.', lw=0.7, zorder=1)
for (vw_a, u_a, du) in [(v_web(-3), -3, -3), (v_web(3), 3, 3), (v_web(49.2), 49.2, -3), (v_web(55.2), 55.2, 3)]:
    pc = L2G(vw_a, u_a)
    weld_tri(a, pc, (pc[0], pc[1] + du), L2G(vw_a - 2.8, u_a))
for (vc, uc, du) in [(7, -3, -2.5), (7, 3, 2.5), (9, 49.2, -2.5), (9, 55.2, 2.5)]:
    weld_tri(a, L2G(vc, uc), L2G(vc + 2.5, uc), L2G(vc, uc + du))
weld_tri(a, (0, 0), (3, 0), (0, 3))

vdim(a, -4, 0, 23, '4', 20)
vdim(a, 0, 150, 32, '150\n(z_inf)', 20)
vdim(a, 0, 200.4, 52, '200.4\n(z_sup)', 20)
vdim(a, -4, 230, 72, '234\ntotal', 20)
hdim(a, -6, 0, -16, '6', -4)
hdim(a, 0, 20, -16, '20', -4)
callout_f2(a, L2G(0, 57), (-118, 250), 'Puente 44×18×4 (2×M4 a ±17\n+ 2×Ø3 H7 pasadores guía)', fs=7.3)
callout_f2(a, L2G(-9, 52), (-118, 214), 'Cil. sup. Ø18×Ø12 H7×12\n(buje GGB BB1012DP4)', fs=7.3)
callout_f2(a, L2G(16, 52), (-118, 174), 'Brazo sup. 16×6 (L = 15.9)\nraíz en alma z = 193.4 mm', fs=7.3)
callout_f2(a, L2G(-7, 0), (-118, 134), 'Cil. inf. Ø14×Ø8 H7×12\n(K2 Ø8 H7/js6 + Loctite 638)', fs=7.3)
callout_f2(a, L2G(-10, 0), (-118, 96), '2×pestaña tope ±36° (6 mm)\n+ M4×25 + tuerca en x=±17.5', fs=7.3)
callout_f2(a, (-6, 136), (-118, 56), 'Soldadura filete h = 3 mm\nAWS E70XX / ER70S-6\n(brazo inf. L = 32.0 mm)', fs=7.3)
a.text(-118, 24, 'Mecanizado POST-SOLDADURA (P6/P7): escariar\nØ8 H7 / Ø12 H7 en línea y refrentar entre\ncaras a 40.20 ±0.05 mm. Holgura servo: +5.40 mm.', fontsize=7.3, va='top', color='#102a43')
fin(a, 'Vista lateral (y–z · cota interior 40.20 ±0.05)', (-124, 92), (-26, 272))

# Panel 2 (arriba centro): Vista frontal (alma 24 x 234 con 5 x Ø5.5)
b = fig.add_subplot(gs[0, 1])
rect(b, 0, -4, 24, 234, fc=CF, alpha=0.45)
for zb in (10, 60, 110, 175, 215):
    hole(b, 12, zb, 5.5)
b.add_patch(Rectangle((4, 136), 16, 7, fc='none', ec='k', lw=0.6, ls='--'))
b.add_patch(Rectangle((4, 190), 16, 7, fc='none', ec='k', lw=0.6, ls='--'))
b.add_patch(Rectangle((-10, 197), 44, 6, fc='none', ec='#2c5282', lw=0.65, ls='--'))
hdim(b, 0, 24, 242, '24', 230)
for z0, z1, tx in ((-4, 10, '14'), (10, 60, '50'), (60, 110, '50'), (110, 175, '65'), (175, 215, '40')):
    vdim(b, z0, z1, 30, tx)
b.text(-14, -22, '5 × Ø5.5 para M5×10 ISO 4762\n(z = 10, 60, 110, 175, 215 mm).\nTuerca más cargada: z = 215\n(283.2 N, FS_adm = 1.24).', fontsize=7.1, va='top', color='#102a43')
fin(b, 'Vista frontal (alma 24×6)', (-16, 52), (-54, 256))

# Panel 3 (abajo centro): Vista normal al puente servo (con 2 x Ø3 H7 pasadores guía)
c_ax = fig.add_subplot(gs[1, 1])
rect(c_ax, -22, -9, 44, 18, fc='#2c5282', alpha=0.55)
c_ax.add_patch(Circle((0, 0), 9.0, fc=CF, ec='k', lw=0.85, alpha=0.85, zorder=3))
c_ax.add_patch(Circle((0, 0), 6.0, fc='white', ec='k', lw=0.85, zorder=4))
for xm in (-17, 17):
    hole(c_ax, xm, 0, 3.3)
for xd, vd in ((-18, 6), (18, -6)):
    c_ax.add_patch(Circle((xd, vd), 1.5, fc='#e2e8f0', ec='#102a43', lw=0.85, zorder=5))
    c_ax.plot([xd - 2.6, xd + 2.6], [vd, vd], lw=0.35, color='0.3', ls='-.')
    c_ax.plot([xd, xd], [vd - 2.6, vd + 2.6], lw=0.35, color='0.3', ls='-.')
hdim(c_ax, -22, 22, 13, '44', 9)
hdim(c_ax, -17, 17, -16, '34 (2 × M4)', -9)
vdim(c_ax, -9, 9, 26, '18', 22)
c_ax.text(0, -22, 'Puente 44×18×4 sobre cil. Ø18×Ø12 H7\n+ 2×Ø3 H7 guía en (−18,+6) y (+18,−6)', ha='center', va='top', fontsize=7.1, color='#102a43')
fin(c_ax, 'Vista normal al puente servo', (-28, 36), (-32, 20))

# Panel 4 (columna derecha): Vista isométrica 3D sombreada de F2 soldado v3 (con pestañas tope)
ax3d = fig.add_subplot(gs[:, 2], projection='3d')
ax3d.computed_zorder = False
LIGHT = np.array([0.45, -0.55, 0.70]); LIGHT /= np.linalg.norm(LIGHT)


def hex2rgb_f2(h):
    h = h.lstrip('#')
    return np.array([int(h[i:i + 2], 16) / 255.0 for i in (0, 2, 4)])


def add_mesh_f2(faces, col_hex, zord=2):
    base = hex2rgb_f2(col_hex)
    cols = []
    for f in faces:
        p0, p1, p2 = np.asarray(f[0], dtype=float), np.asarray(f[1], dtype=float), np.asarray(f[2], dtype=float)
        n = np.cross(p1 - p0, p2 - p0)
        ln = np.linalg.norm(n)
        if ln > 1e-12:
            n /= ln
        inten = np.clip(0.42 + 0.58 * abs(np.dot(n, LIGHT)), 0, 1)
        cols.append(tuple(np.clip(base * inten, 0, 1)) + (1.0,))
    p3 = Poly3DCollection(faces, facecolors=cols, edgecolors=(0.12, 0.16, 0.22, 0.14), linewidths=0.3)
    p3.set_zorder(zord)
    ax3d.add_collection3d(p3)


def box3(x0, x1, y0, y1, z0, z1):
    v = [(x0, y0, z0), (x1, y0, z0), (x1, y1, z0), (x0, y1, z0),
         (x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)]
    return [[v[i] for i in q] for q in [[0, 1, 2, 3], [4, 5, 6, 7], [0, 1, 5, 4], [2, 3, 7, 6], [1, 2, 6, 5], [0, 3, 7, 4]]]


def prism_yz3(pts, x0, x1):
    f0 = [(x0, y, z) for y, z in pts]; f1 = [(x1, y, z) for y, z in pts]
    fs = [f0, f1]
    for i in range(len(pts)):
        j = (i + 1) % len(pts)
        fs.append([f0[i], f0[j], f1[j], f1[i]])
    return fs


def hcyl3(c0, au, dv, dw, rin, rout, u0, u1, n=32):
    c0, au, dv, dw = [np.asarray(v, dtype=float) for v in (c0, au, dv, dw)]
    th = np.linspace(0, 2 * math.pi, n, endpoint=False)
    fs = []
    pt = lambda u, r, ang: tuple(c0 + u * au + r * (math.cos(ang) * dv + math.sin(ang) * dw))
    for i in range(n):
        j = (i + 1) % n; a0, a1 = th[i], th[j]
        fs.append([pt(u0, rout, a0), pt(u0, rout, a1), pt(u1, rout, a1), pt(u1, rout, a0)])
        fs.append([pt(u0, rin, a0), pt(u1, rin, a0), pt(u1, rin, a1), pt(u0, rin, a1)])
        fs.append([pt(u0, rin, a0), pt(u0, rout, a0), pt(u0, rout, a1), pt(u0, rin, a1)])
        fs.append([pt(u1, rin, a0), pt(u1, rin, a1), pt(u1, rout, a1), pt(u1, rout, a0)])
    return fs


U3 = np.array([0.0, s15, c15]); V3 = np.array([0.0, c15, -s15]); W3 = np.array([1.0, 0.0, 0.0])
P0_3 = np.array([0.0, P0[0], P0[1]])

add_mesh_f2(box3(-12, 12, -6, 0, -4, 230), '#5b8ec2', zord=2)
add_mesh_f2(box3(-12, 12, 0, 20, -4, 0), '#5b8ec2', zord=2)
add_mesh_f2(prism_yz3(arm_lo_pts, -8, 8), '#4a7eb5', zord=3)
add_mesh_f2(prism_yz3(arm_hi_pts, -8, 8), '#4a7eb5', zord=3)
# Pestañas tope soldadas en lados del brazo inferior (x=±8..±21)
tab_back = lrect(4.0, 12.5, -3.0, 3.0)
tab_nose = lrect(-9.5, 4.5, -3.0, 3.0)
for sgn in (-1, 1):
    xb0, xb1 = (8, 21) if sgn == 1 else (-21, -8)
    xn0, xn1 = (12, 21) if sgn == 1 else (-21, -12)
    add_mesh_f2(prism_yz3(tab_back, xb0, xb1), '#3c71a8', zord=3.5)
    add_mesh_f2(prism_yz3(tab_nose, xn0, xn1), '#3c71a8', zord=3.5)
add_mesh_f2(hcyl3(P0_3, U3, V3, W3, 4.0, 7.0, -6, 6), '#356699', zord=4)
add_mesh_f2(hcyl3(P0_3, U3, V3, W3, 6.0, 9.0, 46.2, 58.2), '#356699', zord=4)
bridge_pts = lrect(-9, 9, 54.2, 58.2)
add_mesh_f2(prism_yz3(bridge_pts, -22, -9), '#2c5282', zord=5)
add_mesh_f2(prism_yz3(bridge_pts, 9, 22), '#2c5282', zord=5)

ax3d.set_xlim(-38, 38); ax3d.set_ylim(-68, 32); ax3d.set_zlim(-15, 240)
ax3d.set_box_aspect((76, 100, 255)); ax3d.view_init(elev=20, azim=-46); ax3d.axis('off')
ax3d.set_title('Vista isométrica 3D (con pestañas tope ±36°)', fontsize=9.8, weight='bold', color='#102a43')

fig.text(0.04, 0.955, 'F2 | Soporte de pivote delantero soldado en acero AISI 1018 HR (9 subpiezas · 390 g)',
         fontsize=12.5, weight='bold', color='#102a43')
fig.text(0.04, 0.923, 'Material: Acero soldable AISI 1018 HR (Sy = 220 MPa, Sut = 400 MPa)  ·  Soldadura: filete h = 3 mm AWS E70XX  ·  Cantidad: 2 piezas simétricas  ·  Unidades: mm',
         fontsize=8.6, color='#334e68')
fig.text(0.04, 0.025,
         'Subpiezas: (1) Alma 24×6×234 (5×Ø5.5) · (2) Labio 24×20×4 · (3) Brazo inf. 16×6×32.0 · (4) Brazo sup. 16×6×15.9 · (5–6) 2×Pestaña tope 6 mm (M4) · (7–8) Cil. Ø14×Ø8 / Ø18×Ø12 (BB1012DP4) · (9) Puente 44×18×4 (2×M4 + 2×Ø3 H7).\n'
         'Post-soldadura: punteado con mandril guía; escariado Ø8 H7 / Ø12 H7, refrentado interior 40.20 ±0.05 mm y taladro Ø3 H7 tras soldar.\n'
         'Verificación (memoria_09, 29.0 kg, empuje vertical por el brazo superior): 5×M5 182.8 N vert. (FS_adm = 1.92) / 283.2 N comb. (FS_adm = 1.24); brazos FS >= 5.90; soldaduras FS >= 4.79; topes M4 FS = 7.78; K2 Lamé FS = 2.14 (H7/js6).',
         fontsize=7.8, color='#102a43',
         bbox=dict(boxstyle='round,pad=0.45', fc='#f8fafc', ec='#bcccdc', lw=0.8))

plt.savefig('F2_soporte_pivote.png', dpi=150)
plt.close()
print('piezas ok')
