"""
Rough sketch conceptual v2 (SIN dimensiones exactas) — Soporte de pivote y mangueta soldados:
  - Soporte de pivote (azul): placa base vertical + 2 brazos diagonales (perpendiculares al pivote)
    + 2 cilindros huecos torneados coaxiales al eje del pivote.
  - Mangueta (verde, misma filosofía): cilindro horizontal de espiga de rueda + barra vertical recta
    soldada a 90° + 2 brazos diagonales (perpendiculares al pivote) soldados a 2 cilindros huecos torneados.
"""
import math
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Circle
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

KPI = math.radians(15.1)
s_, c_, t_ = math.sin(KPI), math.cos(KPI), math.tan(KPI)

yax = lambda z: -100 + (z + 59) * t_
# U: a lo largo del eje del pivote (hacia arriba-adentro); V: perpendicular al pivote (hacia adentro-abajo)
U = np.array([s_, c_])
V = np.array([c_, -s_])


def rect_uv(center_yz, v0, v1, u0, u1):
    P = np.array(center_yz, dtype=float)
    return [P + v0*V + u0*U, P + v1*V + u0*U, P + v1*V + u1*U, P + v0*V + u1*U]


def arm_from_cyl_to_vertical(P_cyl, v_start, u_half, y_target):
    """Brazo diagonal perpendicular al pivote desde el borde del cilindro (v=v_start) hasta una cara vertical y=y_target."""
    p_a = P_cyl + v_start*V - u_half*U
    p_b = P_cyl + v_start*V + u_half*U
    t_a = (y_target - p_a[0]) / V[0]
    t_b = (y_target - p_b[0]) / V[0]
    return [p_a, p_a + t_a*V, p_b + t_b*V, p_b]


def weld_dot(ax, y, z, r=2.0):
    ax.add_patch(Circle((y, z), r, fc='#e53e3e', ec='#742a2a', lw=0.75, zorder=12))


def draw_poly(ax, pts, fc, ec='#1a202c', lw=1.2, alpha=0.85, z=3, ls='-'):
    ax.add_patch(Polygon(pts, closed=True, fc=fc, ec=ec, lw=lw, alpha=alpha, ls=ls, zorder=z))


def hex_to_rgb(h):
    h = h.lstrip('#')
    return np.array([int(h[i:i+2], 16) / 255.0 for i in (0, 2, 4)])


def shade(faces, hex_c):
    base = hex_to_rgb(hex_c)
    L = np.array([0.45, -0.55, 0.70]); L /= np.linalg.norm(L)
    cols = []
    for f in faces:
        p0, p1, p2 = np.asarray(f[0], float), np.asarray(f[1], float), np.asarray(f[2], float)
        n = np.cross(p1 - p0, p2 - p0)
        ln = np.linalg.norm(n)
        val = 0.45 + 0.55 * (abs(np.dot(n / ln, L)) if ln > 1e-9 else 0.5)
        cols.append(np.clip(base * val, 0, 1))
    return cols


def add_cyl_3d(ax, p0, p1, r_out, r_in, hex_c, n=28):
    p0, p1 = np.asarray(p0, float), np.asarray(p1, float)
    ax_v = p1 - p0; L = np.linalg.norm(ax_v); ez = ax_v / L
    ref = np.array([1.0, 0.0, 0.0]) if abs(ez[0]) < 0.9 else np.array([0.0, 1.0, 0.0])
    ex = np.cross(ref, ez); ex /= np.linalg.norm(ex)
    ey = np.cross(ez, ex)
    th = np.linspace(0, 2*math.pi, n + 1)
    faces = []
    for j in range(n):
        c0, s0, c1, s1 = math.cos(th[j]), math.sin(th[j]), math.cos(th[j+1]), math.sin(th[j+1])
        d0, d1 = c0*ex + s0*ey, c1*ex + s1*ey
        faces.append([p0 + r_out*d0, p1 + r_out*d0, p1 + r_out*d1, p0 + r_out*d1])
        faces.append([p1 + r_in*d0, p1 + r_out*d0, p1 + r_out*d1, p1 + r_in*d1])
        faces.append([p0 + r_in*d0, p0 + r_out*d0, p0 + r_out*d1, p0 + r_in*d1])
    ax.add_collection3d(Poly3DCollection(faces, facecolors=shade(faces, hex_c),
                                         edgecolors=(0.1, 0.15, 0.2, 0.2), linewidths=0.25))


def add_prism_3d(ax, pts_yz, x0, x1, hex_c):
    pts = np.asarray(pts_yz, float)
    n = len(pts)
    faces = [[(x0, y, z) for y, z in pts], [(x1, y, z) for y, z in pts]]
    for i in range(n):
        y0, z0 = pts[i]; y1, z1 = pts[(i+1) % n]
        faces.append([(x0, y0, z0), (x1, y0, z0), (x1, y1, z1), (x0, y1, z1)])
    ax.add_collection3d(Poly3DCollection(faces, facecolors=shade(faces, hex_c),
                                         edgecolors='#1a202c', linewidths=0.45))


# ==================== FIGURA PRINCIPAL ====================
fig = plt.figure(figsize=(17.5, 9.6))
fig.suptitle('ROUGH SKETCH v2 (sin dimensiones exactas) — Soporte de pivote y mangueta con barras rectas + brazos diagonales + cilindros torneados soldados',
             fontsize=11.8, weight='bold', color='#102a43', y=0.97)
gs = fig.add_gridspec(2, 3, width_ratios=[1.25, 1.05, 1.15], height_ratios=[1, 1],
                      left=0.03, right=0.98, top=0.90, bottom=0.06, wspace=0.14, hspace=0.20)

# ---------- PANEL 1: CONJUNTO ARMADO LATERAL (y-z) ----------
ax = fig.add_subplot(gs[:, 0])
ax.axhline(-59, color='#2d3748', lw=1.1)
ax.text(-138, -68, 'Suelo (referencia)', fontsize=8, color='#4a5568')

# Rueda y poste en fantasma
draw_poly(ax, [(-120, -59), (-80, -59), (-80, 141), (-120, 141)], '#cbd5e0', ec='#718096', lw=0.8, alpha=0.28, z=1, ls='--')
ax.text(-100, -45, 'Rueda\n(ref.)', ha='center', fontsize=8, color='#4a5568')
draw_poly(ax, [(0, 0), (20, 0), (20, 260), (0, 260)], '#e2e8f0', ec='#718096', lw=0.8, alpha=0.55, z=1, ls='--')
ax.text(10, 118, 'Poste\n2020\n(ref.)', ha='center', fontsize=8, color='#4a5568')

# Eje del pivote
ax.plot([yax(-59), yax(270)], [-59, 270], color='#c0392b', lw=1.0, ls='-.', zorder=2)
ax.text(yax(268) + 4, 265, 'Eje del pivote\n(inclinado)', fontsize=8.4, color='#c0392b', weight='bold')

# --- A) SOPORTE DE PIVOTE SOLDADO (AZUL) ---
C_SUP = '#63b3ed'; C_SUP_CYL = '#2b6cb0'
draw_poly(ax, [(-6, -6), (20, -6), (20, 0), (0, 0), (0, 240), (-6, 240)], C_SUP, alpha=0.78, z=3)

P_sup_lo = np.array([yax(150), 150])
P_sup_hi = np.array([yax(205), 205])
cyl_sup_lo = rect_uv(P_sup_lo, -8, 8, -7, 7)
cyl_sup_hi = rect_uv(P_sup_hi, -10, 10, -7, 7)
draw_poly(ax, cyl_sup_lo, C_SUP_CYL, alpha=0.90, z=5)
draw_poly(ax, cyl_sup_hi, C_SUP_CYL, alpha=0.90, z=5)

# Brazos diagonales del soporte (desde cilindro hacia placa base y = -6)
arm_sup_lo = arm_from_cyl_to_vertical(P_sup_lo, +7.0, 5.5, -6.0)
arm_sup_hi = arm_from_cyl_to_vertical(P_sup_hi, +9.0, 5.5, -6.0)
draw_poly(ax, arm_sup_lo, C_SUP, alpha=0.85, z=4)
draw_poly(ax, arm_sup_hi, C_SUP, alpha=0.85, z=4)

# Placa/base superior del servo perpendicular al pivote
draw_poly(ax, rect_uv(P_sup_hi, -14, 16, 7, 10), '#90cdf4', alpha=0.88, z=4)
draw_poly(ax, rect_uv(P_sup_hi, -10, 10, 20, 58), '#fc8181', ec='#9b2c2c', lw=0.8, alpha=0.25, z=2, ls='--')
ax.text(*(P_sup_hi + 16*V + 42*U), 'Servo\n(ref.)', fontsize=8, color='#9b2c2c')

for pt in [arm_sup_lo[0], arm_sup_lo[1], arm_sup_lo[2], arm_sup_lo[3],
           arm_sup_hi[0], arm_sup_hi[1], arm_sup_hi[2], arm_sup_hi[3]]:
    weld_dot(ax, pt[0], pt[1])

# --- B) MANGUETA SOLDADA (VERDE — MISMA FILOSOFÍA EN ESPEJO) ---
C_KN = '#68d391'; C_KN_CYL = '#276749'
P_kn_lo = np.array([yax(167), 167])
P_kn_hi = np.array([yax(188), 188])
cyl_kn_lo = rect_uv(P_kn_lo, -9, 9, -6, 6)
cyl_kn_hi = rect_uv(P_kn_hi, -8, 8, -6, 6)
draw_poly(ax, cyl_kn_lo, C_KN_CYL, alpha=0.90, z=5)
draw_poly(ax, cyl_kn_hi, C_KN_CYL, alpha=0.90, z=5)

# Brazos diagonales de la mangueta (perpendiculares al eje del pivote, salen desde barra vertical y = -63 hasta cilindros!)
y_bar_in = -63.0; y_bar_out = -73.0
arm_kn_lo = arm_from_cyl_to_vertical(P_kn_lo, -8.0, 5.2, y_bar_in)
arm_kn_hi = arm_from_cyl_to_vertical(P_kn_hi, -7.0, 5.2, y_bar_in)
draw_poly(ax, arm_kn_lo, C_KN, alpha=0.86, z=4)
draw_poly(ax, arm_kn_hi, C_KN, alpha=0.86, z=4)

# Altura exacta superior de la barra vertical = punto más alto del brazo diagonal superior en y = -63
z_bar_top = max(arm_kn_hi[1][1], arm_kn_hi[2][1]) + 2.0
# Cilindro horizontal inferior para la espiga de rueda (z = 31..51, y = -74..-52)
cyl_sp = [(-74, 31), (-52, 31), (-52, 51), (-74, 51)]
draw_poly(ax, cyl_sp, C_KN_CYL, alpha=0.90, z=5)
# Barra vertical recta soldada a 90° directamente sobre el cilindro de la espiga (z = 50 hasta z_bar_top)!
bar_vert = [(y_bar_out, 49.0), (y_bar_in, 49.0), (y_bar_in, z_bar_top), (y_bar_out, z_bar_top)]
draw_poly(ax, bar_vert, C_KN, alpha=0.86, z=4)
# Espiga en fantasma
draw_poly(ax, [(-115, 36), (-74, 36), (-74, 46), (-115, 46)], '#a0aec0', ec='#4a5568', lw=0.7, alpha=0.5, z=3, ls='--')

# Cordones de soldadura en la mangueta (todos en uniones reales y visibles!)
for pt in [arm_kn_lo[0], arm_kn_lo[1], arm_kn_lo[2], arm_kn_lo[3],
           arm_kn_hi[0], arm_kn_hi[1], arm_kn_hi[2], arm_kn_hi[3],
           (y_bar_out, 51), (y_bar_in, 51)]:
    weld_dot(ax, pt[0], pt[1])

# Etiquetas conceptuales
ax.annotate('Cilindros huecos torneados\n(coaxiales al pivote:\ncero taladros en ángulo)', xy=(P_sup_hi[0]+7, P_sup_hi[1]),
            xytext=(30, 226), fontsize=8.3, weight='bold', color='#1a365d',
            arrowprops=dict(arrowstyle='->', color='#2b6cb0', lw=1.0),
            bbox=dict(boxstyle='round,pad=0.3', fc='#ebf8ff', ec='#90cdf4'))
ax.annotate('Brazos diagonales del soporte\n(perpendiculares al pivote,\nsoldados a placa base y cilindros)', xy=(-14, 145),
            xytext=(30, 145), fontsize=8.2, color='#1a365d',
            arrowprops=dict(arrowstyle='->', color='#2b6cb0', lw=1.0),
            bbox=dict(boxstyle='round,pad=0.3', fc='#ebf8ff', ec='#90cdf4'))
ax.annotate('Brazos diagonales de la mangueta\n(perpendiculares al pivote,\nmisma filosofía que el soporte)',
            xy=(-52, 195), xytext=(-146, 224), fontsize=8.2, weight='bold', color='#1c4532',
            arrowprops=dict(arrowstyle='->', color='#276749', lw=1.0),
            bbox=dict(boxstyle='round,pad=0.3', fc='#f0fff4', ec='#9ae6b4'))
ax.annotate('Barra vertical recta\nsoldada a 90° sobre\nel cilindro de espiga',
            xy=(-73, 105), xytext=(-146, 152), fontsize=8.2, color='#1c4532',
            arrowprops=dict(arrowstyle='->', color='#276749', lw=1.0),
            bbox=dict(boxstyle='round,pad=0.3', fc='#f0fff4', ec='#9ae6b4'))
ax.annotate('Cilindro hueco horizontal\n(espiga de rueda)',
            xy=(-73, 41), xytext=(-146, -6), fontsize=8.2, color='#1c4532',
            arrowprops=dict(arrowstyle='->', color='#276749', lw=1.0),
            bbox=dict(boxstyle='round,pad=0.3', fc='#f0fff4', ec='#9ae6b4'))
ax.scatter([], [], c='#e53e3e', s=35, label='Cordón de soldadura (TIG / MIG)')
ax.legend(loc='lower right', fontsize=8.3, framealpha=0.95)
ax.set_aspect('equal'); ax.set_xlim(-150, 128); ax.set_ylim(-75, 285); ax.axis('off')
ax.set_title('1. Concepto armado (vista lateral y–z)', fontsize=10.5, weight='bold', color='#102a43')

# ---------- PANEL 2a: SUBPIEZAS DEL SOPORTE (AZUL) ----------
ax2 = fig.add_subplot(gs[0, 1])
ax2.text(0.02, 0.94, 'A) Soporte de pivote (5 piezas simples soldadas):', fontsize=9.4, weight='bold', color='#1a365d', transform=ax2.transAxes)
draw_poly(ax2, [(5, 10), (14, 10), (14, 82), (5, 82)], C_SUP, alpha=0.82)
draw_poly(ax2, [(5, 5), (26, 5), (26, 10), (5, 10)], C_SUP, alpha=0.82)
ax2.text(10, 86, 'Placa base\n(plana)', ha='center', fontsize=8)
draw_poly(ax2, [(34, 58), (64, 58), (68, 67), (34, 67)], C_SUP, alpha=0.82)
draw_poly(ax2, [(34, 30), (68, 30), (72, 39), (34, 39)], C_SUP, alpha=0.82)
ax2.text(52, 71, '2 brazos planos\n(corte simple a 15° en base)', ha='center', fontsize=8)
for yc, lbl in [(62, 'Cilindro sup.\n(buje)'), (32, 'Cilindro inf.\n(pasador)')]:
    draw_poly(ax2, [(84, yc-7), (98, yc-7), (98, yc+7), (84, yc+7)], C_SUP_CYL, alpha=0.88)
    draw_poly(ax2, [(88, yc-7), (94, yc-7), (94, yc+7), (88, yc+7)], 'white', alpha=1.0, lw=0.8)
    ax2.text(101, yc, lbl, ha='left', va='center', fontsize=7.8)
ax2.plot([91, 91], [14, 82], color='#c0392b', lw=1.2, ls='-.')
ax2.text(91, 84, 'Mandril guía\n(coaxialidad)', ha='center', fontsize=7.6, color='#c0392b', weight='bold')
ax2.set_xlim(0, 122); ax2.set_ylim(0, 100); ax2.axis('off')
ax2.set_title('2a. Subpiezas del soporte (torno + corte plano)', fontsize=10, weight='bold', color='#102a43')

# ---------- PANEL 2b: SUBPIEZAS DE LA MANGUETA (VERDE — ESPEJO EXACTO) ----------
ax3 = fig.add_subplot(gs[1, 1])
ax3.text(0.02, 0.94, 'B) Mangueta soldada (6 piezas simples, misma lógica):', fontsize=9.4, weight='bold', color='#1c4532', transform=ax3.transAxes)
# Barra vertical recta + cilindro horizontal de espiga en la base (unión 90°)
draw_poly(ax3, [(9, 22), (18, 22), (18, 82), (9, 82)], C_KN, alpha=0.82)
ax3.text(13.5, 86, 'Barra vertical\nrecta', ha='center', fontsize=8)
draw_poly(ax3, [(4, 6), (25, 6), (25, 20), (4, 20)], C_KN_CYL, alpha=0.88)
draw_poly(ax3, [(4, 10), (25, 10), (25, 16), (4, 16)], 'white', alpha=1.0, lw=0.8)
ax3.text(28, 13, 'Cilindro espiga\n(torno normal,\nsoldado a 90°)', ha='left', va='center', fontsize=7.8)
# 2 brazos diagonales planos (corte simple a 15° donde llegan a la barra vertical!)
draw_poly(ax3, [(34, 58), (64, 58), (64, 67), (38, 67)], C_KN, alpha=0.82)
draw_poly(ax3, [(34, 34), (60, 34), (60, 43), (38, 43)], C_KN, alpha=0.82)
ax3.text(50, 71, '2 brazos planos\n(corte a 15° contra barra)', ha='center', fontsize=8)
# 2 cilindros torneados del pivote (con mandril)
for yc, lbl in [(62, 'Cilindro sup.\n(acople servo)'), (38, 'Cilindro inf.\n(buje)')]:
    draw_poly(ax3, [(76, yc-6), (90, yc-6), (90, yc+6), (76, yc+6)], C_KN_CYL, alpha=0.88)
    draw_poly(ax3, [(80, yc-6), (86, yc-6), (86, yc+6), (80, yc+6)], 'white', alpha=1.0, lw=0.8)
    ax3.text(93, yc, lbl, ha='left', va='center', fontsize=7.8)
ax3.plot([83, 83], [22, 78], color='#c0392b', lw=1.2, ls='-.')
ax3.text(83, 81, 'Mandril guía\n(coaxialidad)', ha='center', fontsize=7.6, color='#c0392b', weight='bold')
ax3.set_xlim(0, 122); ax3.set_ylim(0, 100); ax3.axis('off')
ax3.set_title('2b. Subpiezas de la mangueta (torno + corte plano)', fontsize=10, weight='bold', color='#102a43')

# ---------- PANEL 3a: ISOMÉTRICA 3D SOPORTE SOLDADO ----------
ax3d_1 = fig.add_subplot(gs[0, 2], projection='3d')
add_prism_3d(ax3d_1, [(-6, -6), (20, -6), (20, 0), (0, 0), (0, 240), (-6, 240)], -14, 14, C_SUP)
add_prism_3d(ax3d_1, arm_sup_lo, -9, 9, C_SUP)
add_prism_3d(ax3d_1, arm_sup_hi, -14, 14, C_SUP)
add_cyl_3d(ax3d_1, (0, *(P_sup_lo - 7*U)), (0, *(P_sup_lo + 7*U)), 9, 4.5, C_SUP_CYL)
add_cyl_3d(ax3d_1, (0, *(P_sup_hi - 7*U)), (0, *(P_sup_hi + 7*U)), 11, 6.5, C_SUP_CYL)
ax3d_1.set_xlim(-35, 35); ax3d_1.set_ylim(-65, 35); ax3d_1.set_zlim(-10, 245)
ax3d_1.set_box_aspect((70, 100, 255)); ax3d_1.view_init(elev=18, azim=-45); ax3d_1.set_axis_off()
ax3d_1.set_title('3a. Croquis 3D — Soporte de pivote soldado', fontsize=10, weight='bold', color='#1a365d')

# ---------- PANEL 3b: ISOMÉTRICA 3D MANGUETA SOLDADA (100% UNIDA) ----------
ax3d_2 = fig.add_subplot(gs[1, 2], projection='3d')
# Cilindro horizontal inferior de la espiga (a lo largo de Y!)
add_cyl_3d(ax3d_2, (0, -75, 41), (0, -51, 41), 11, 5.5, C_KN_CYL)
# Barra vertical recta bajando hasta embeberse limpiamente en la parte alta del cilindro (z = 48..z_bar_top)
add_prism_3d(ax3d_2, [(y_bar_out, 48.0), (y_bar_in, 48.0), (y_bar_in, z_bar_top), (y_bar_out, z_bar_top)], -10, 10, C_KN)
# Dos brazos diagonales soldados desde la barra vertical hasta los dos cilindros torneados del pivote
add_prism_3d(ax3d_2, arm_kn_lo, -9, 9, C_KN)
add_prism_3d(ax3d_2, arm_kn_hi, -9, 9, C_KN)
# Dos cilindros huecos del pivote a 15.1°
add_cyl_3d(ax3d_2, (0, *(P_kn_lo - 6*U)), (0, *(P_kn_lo + 6*U)), 10, 6.0, C_KN_CYL)
add_cyl_3d(ax3d_2, (0, *(P_kn_hi - 6*U)), (0, *(P_kn_hi + 6*U)), 9, 4.5, C_KN_CYL)
ax3d_2.set_xlim(-35, 35); ax3d_2.set_ylim(-85, -15); ax3d_2.set_zlim(25, 220)
ax3d_2.set_box_aspect((70, 70, 195)); ax3d_2.view_init(elev=18, azim=-40); ax3d_2.set_axis_off()
ax3d_2.set_title('3b. Croquis 3D — Mangueta soldada (todo unido)', fontsize=10, weight='bold', color='#1c4532')

fig.text(0.03, 0.012,
         'Misma lógica constructiva en ambas piezas: barra vertical recta + 2 brazos diagonales perpendiculares al pivote (corte plano simple a 15°) + cilindros torneados en torno convencional.\n'
         'La unión barra vertical <-> cilindro de espiga queda a 90° exactos; ambos pares de cilindros del pivote se puntean atravesados por un único mandril guía para asegurar coaxialidad.',
         fontsize=8.2, color='#243b53', bbox=dict(boxstyle='round,pad=0.32', fc='#f7fafc', ec='#cbd5e0', lw=0.8))

fig.savefig('SKETCH_pivote_mangueta_soldados.png', dpi=150)
plt.close(fig)
print('sketch v2 ok')
