# Pivote delantero SOLDADO EN ACERO AISI 1018 HR (lado izquierdo):
# conjunto, detalle del servo con chaveta 2x2x10, cubo-brida delantero (2 x NTN 6800-2RS)
# y plano completo con vista isométrica 3D de la mangueta soldada (K1).
# Nota: K2_K7_piezas.png y los planos individuales K2-K7 se generan en generar_k2_k7_detallados.py.
# Coordenadas globales: y negativo hacia afuera; z: 0 = cara inferior del bastidor; corte en x = 490.
import os
TESIS = os.environ.get('TESIS') == '1'   # figura para la tesis: sin recuadros de resultados ni títulos
import os
import math
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Circle, Rectangle, Wedge
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

os.chdir(os.path.dirname(os.path.abspath(__file__)))

KPI = 15.1
RAD = math.radians(KPI)
s_, c_, t_ = math.sin(RAD), math.cos(RAD), math.tan(RAD)
yax = lambda z: -100.0 + (z + 59.0) * t_
P0 = (yax(150.0), 150.0)  # Centro del cilindro inferior del soporte (u = 0)


def L2G(v, u):
    return (P0[0] + v * c_ + u * s_, P0[1] - v * s_ + u * c_)


def lrect(v0, v1, u0, u1):
    return [L2G(v0, u0), L2G(v1, u0), L2G(v1, u1), L2G(v0, u1)]


def v_at_y(y_plane, u):
    return (y_plane - P0[0] - u * s_) / c_


# Paleta sobria (acero soldado AISI 1018 azulado / verde técnico mangueta / soldadura naranja / bronce)
CK = '#2b937a'       # Mangueta AISI 1018 HR soldada
CF = '#4a7eb5'       # Soporte de pivote AISI 1018 HR soldado
CPOST = '#b8bec8'    # Perfil V-slot 2020
CS = '#d9534f'       # Servo RDS3225
CW = '#6f6f6f'       # Rueda Ø200x40
CB = '#2d6ea8'       # Rodamientos / bujes GGB-BP25
CA = '#e8b04b'       # Bronce SAE 660 / aluminio cubo / chaveta
CG = '#5a6672'       # Aceros AISI 1045 (K2, K3, K5)
CP = '#8e6fc1'       # Placa servo K7
CWELD = '#f08c2b'    # Cordones de soldadura AWS E70XX (h = 3 mm)


def poly(ax, pts, fc, a=0.75, lw=0.85, ls='-', z=2, ec='#1a202c'):
    ax.add_patch(Polygon(pts, closed=True, fc=fc if ls == '-' else 'none',
                         ec=ec, lw=lw, alpha=a if ls == '-' else 1.0, ls=ls, zorder=z))


def rr(ax, y0, y1, z0, z1, fc, a=0.75, ls='-', lw=0.85, z=2, ec='#1a202c'):
    poly(ax, [(y0, z0), (y1, z0), (y1, z1), (y0, z1)], fc, a, lw, ls, z, ec=ec)


def weld_tri(ax, p0, p1, p2, z=7):
    ax.add_patch(Polygon([p0, p1, p2], closed=True, fc=CWELD, ec='#8a4600', lw=0.65, zorder=z))


def hdim(ax, x1, x2, y, txt, fs=8.0, dy=1.2, ext_y=None):
    ax.annotate('', xy=(x1, y), xytext=(x2, y), arrowprops=dict(arrowstyle='<->', lw=0.75, color='#1a202c'))
    ax.text((x1 + x2) / 2, y + dy, txt, ha='center', va='bottom', fontsize=fs, color='#102a43')
    if ext_y is not None:
        ey = ext_y if isinstance(ext_y, tuple) else (ext_y, ext_y)
        for xi, yi in zip((x1, x2), ey):
            ax.plot([xi, xi], [yi, y], color='#627d98', lw=0.45)


def vdim(ax, y1, y2, x, txt, fs=8.0, left=False, dx=1.6, ext_x=None):
    ax.annotate('', xy=(x, y1), xytext=(x, y2), arrowprops=dict(arrowstyle='<->', lw=0.75, color='#1a202c'))
    ax.text(x + (-dx if left else dx), (y1 + y2) / 2, txt,
            ha='right' if left else 'left', va='center', fontsize=fs, color='#102a43')
    if ext_x is not None:
        ex = ext_x if isinstance(ext_x, tuple) else (ext_x, ext_x)
        for yi, xi in zip((y1, y2), ex):
            ax.plot([xi, x], [yi, yi], color='#627d98', lw=0.45)


def callout(ax, xy, xytext, txt, fs=7.8, ha='left'):
    ax.annotate(txt, xy=xy, xytext=xytext, fontsize=fs, ha=ha, va='center', color='#102a43',
                bbox=dict(boxstyle='round,pad=0.25', fc='white', ec='#bcccdc', lw=0.65, alpha=0.95),
                arrowprops=dict(arrowstyle='->', color='#334e68', lw=0.7, shrinkA=2, shrinkB=2), zorder=12)


# Helpers 3D sombreados (mismo estilo que generar_k2_k7_detallados.py)
LIGHT = np.array([0.45, -0.55, 0.70])
LIGHT = LIGHT / np.linalg.norm(LIGHT)


def hex2rgb(h):
    h = h.lstrip('#')
    return np.array([int(h[i:i + 2], 16) / 255.0 for i in (0, 2, 4)])


def shade_faces(faces, base_hex, ambient=0.42):
    base = hex2rgb(base_hex)
    cols = []
    for f in faces:
        p0, p1, p2 = np.asarray(f[0], dtype=float), np.asarray(f[1], dtype=float), np.asarray(f[2], dtype=float)
        n = np.cross(p1 - p0, p2 - p0)
        ln = np.linalg.norm(n)
        if ln > 1e-12:
            n = n / ln
        diff = abs(np.dot(n, LIGHT))
        inten = np.clip(ambient + (1.0 - ambient) * diff, 0.0, 1.0)
        cols.append(tuple(np.clip(base * inten, 0.0, 1.0)) + (1.0,))
    return cols


def add_mesh(ax3d, faces, color_hex, edge_alpha=0.14, lw=0.3, zorder=2):
    if not faces:
        return
    cols = shade_faces(faces, color_hex)
    poly3d = Poly3DCollection(faces, facecolors=cols, edgecolors=(0.12, 0.16, 0.22, edge_alpha), linewidths=lw)
    poly3d.set_zorder(zorder)
    ax3d.add_collection3d(poly3d)


def box_faces(x0, x1, y0, y1, z0, z1):
    v = [(x0, y0, z0), (x1, y0, z0), (x1, y1, z0), (x0, y1, z0),
         (x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)]
    idx = [[0, 1, 2, 3], [4, 5, 6, 7], [0, 1, 5, 4], [2, 3, 7, 6], [1, 2, 6, 5], [0, 3, 7, 4]]
    return [[v[i] for i in q] for q in idx]


def prism_yz_faces(pts_yz, x0, x1):
    """Extruye un polígono convexo/cuadrilátero 2D (y, z) a lo largo de x in [x0, x1]."""
    n = len(pts_yz)
    f0 = [(x0, y, z) for y, z in pts_yz]
    f1 = [(x1, y, z) for y, z in pts_yz]
    faces = [f0, f1]
    for i in range(n):
        j = (i + 1) % n
        faces.append([f0[i], f0[j], f1[j], f1[i]])
    return faces


def hollow_cyl_3d(center_xyz, axis_u, dir_v, dir_w, r_in, r_out, u0, u1, n=36, key_slot=None):
    """Cilindro hueco orientado según base ortonormal (axis_u, dir_v, dir_w).
    key_slot = (w_half, r_key_top) si hay chavetero interior en dirección +dir_w."""
    c0 = np.asarray(center_xyz, dtype=float)
    au = np.asarray(axis_u, dtype=float)
    dv = np.asarray(dir_v, dtype=float)
    dw = np.asarray(dir_w, dtype=float)
    th = np.linspace(0, 2 * math.pi, n, endpoint=False)
    faces = []

    def pt_out(u, ang):
        return tuple(c0 + u * au + r_out * (math.cos(ang) * dv + math.sin(ang) * dw))

    def pt_in(u, ang):
        r = r_in
        if key_slot is not None:
            wh, rtop = key_slot
            # Dirección +dv en el cilindro para que el chavetero se vea bien en isométrica
            vx = r_in * math.cos(ang)
            wy = r_in * math.sin(ang)
            if vx > 0 and abs(wy) <= wh:
                r = rtop
        return tuple(c0 + u * au + r * (math.cos(ang) * dv + math.sin(ang) * dw))

    for i in range(n):
        j = (i + 1) % n
        a0, a1 = th[i], th[j]
        faces.append([pt_out(u0, a0), pt_out(u0, a1), pt_out(u1, a1), pt_out(u1, a0)])
        faces.append([pt_in(u0, a0), pt_in(u1, a0), pt_in(u1, a1), pt_in(u0, a1)])
        faces.append([pt_in(u0, a0), pt_out(u0, a0), pt_out(u0, a1), pt_in(u0, a1)])
        faces.append([pt_in(u1, a0), pt_in(u1, a1), pt_out(u1, a1), pt_out(u1, a0)])
    return faces


# ======================= 1. PIVOTE_CONJUNTO.png =======================
fig, ax = plt.subplots(figsize=(15.2, 13.0))
ax.axhline(-59, color='#1a202c', lw=1.1)

# Rueda Ø200 x 40 mm (0.75 kg), núcleo 10 mm (-105..-95), Ø25
rr(ax, -120, -80, -59, 141, CW, 0.13, z=1)
rr(ax, -105, -95, 16, 66, CW, 0.42, z=1)
ax.text(-100, -49, 'Rueda Ø200×40 (0.75 kg)\nnúcleo 10 mm · Ø25 · 4×M4 PCD 40', ha='center', fontsize=7.8, color='#243b53')

# Poste delantero + largueros 2020 (referencia)
rr(ax, 0, 20, 0, 260, CPOST, 0.40, z=1)
rr(ax, 0, 20, 240, 260, CPOST, 0.68, z=1)
rr(ax, 0, 20, 0, 20, CPOST, 0.68, z=1)
ax.text(10, 128, 'poste\n2020', ha='center', fontsize=7.8, color='#334e68')

# --- SOPORTE DE PIVOTE SOLDADO F2 EN ACERO AISI 1018 HR (390 g/lado, alma 6 mm) ---
poly(ax, [(-6, -4), (20, -4), (20, 0), (0, 0), (0, 230), (-6, 230)], CF, 0.78, z=2)
f2_arm_lo = [L2G(7, -3), L2G(v_at_y(-6, -3), -3), L2G(v_at_y(-6, 3), 3), L2G(7, 3)]
poly(ax, f2_arm_lo, CF, 0.82, z=2)
f2_arm_hi = [L2G(9, 49.2), L2G(v_at_y(-6, 49.2), 49.2), L2G(v_at_y(-6, 55.2), 55.2), L2G(9, 55.2)]
poly(ax, f2_arm_hi, CF, 0.82, z=2)
# Pestaña tope ±36° (u = -3..+3, v = -9.5..+12.5 fuera de x=±8) + tornillo M4x25
poly(ax, lrect(-9.5, 7, -3, 3), '#7aa4d0', 0.45, ls='--', lw=0.75, z=1.8)
poly(ax, lrect(-11.84, 15.0, -1.8, 1.8), '#4a5568', 0.75, ls='--', lw=0.65, z=1.9)
# Cilindros torneados del soporte: inf Ø14 x Ø8 H7 x 12 (u=-6..+6), sup Ø18 x Ø12 H7 x 12 (u=46.2..58.2)
poly(ax, lrect(-7, 7, -6, 6), CF, 0.90, z=3)
poly(ax, lrect(-9, 9, 46.2, 58.2), CF, 0.90, z=3)
# Puente superior soldado del servo 44 x 18 x 4 mm (u=54.2..58.2, v=-9..+9)
poly(ax, lrect(-9, 9, 54.2, 58.2), '#356699', 0.95, z=3.5)
for zb in (10, 60, 110, 175, 215):
    rr(ax, -9, 6, zb - 2.1, zb + 2.1, '#4a5568', 0.9, z=4)
for (vw_a, u_a, du) in [(v_at_y(-6, -3), -3, -3), (v_at_y(-6, 3), 3, 3),
                        (v_at_y(-6, 49.2), 49.2, -3), (v_at_y(-6, 55.2), 55.2, 3)]:
    p_corner = L2G(vw_a, u_a)
    weld_tri(ax, p_corner, (p_corner[0], p_corner[1] + du), L2G(vw_a - 3.0, u_a))
for (vc, uc, du) in [(7, -3, -2.5), (7, 3, 2.5), (9, 49.2, -2.5), (9, 55.2, 2.5)]:
    weld_tri(ax, L2G(vc, uc), L2G(vc + 2.5, uc), L2G(vc, uc + du))

# --- MANGUETA SOLDADA K1 EN ACERO AISI 1018 HR (209 g/lado) ---
rr(ax, -73, -53, 32, 50, CK, 0.85, z=2.5)
rr(ax, -71, -63, 49, 201, CK, 0.78, z=2)
k1_arm_lo = [L2G(v_at_y(-63, 9), 9), L2G(-8, 9), L2G(-8, 15), L2G(v_at_y(-63, 15), 15)]
k1_arm_hi = [L2G(v_at_y(-63, 37), 37), L2G(-8, 37), L2G(-8, 43), L2G(v_at_y(-63, 43), 43)]
poly(ax, k1_arm_lo, CK, 0.82, z=2)
poly(ax, k1_arm_hi, CK, 0.82, z=2)
# Cilindros torneados de pivote: inf Ø16 x Ø10 H7 x 10 (u=7..17), sup Ø16 x Ø8 H7 x 10 (u=35..45)
poly(ax, lrect(-8, 8, 7, 17), CK, 0.90, z=3)
poly(ax, lrect(-8, 8, 35, 45), CK, 0.90, z=3)
weld_tri(ax, (-71, 50), (-71, 53), (-73, 50))
weld_tri(ax, (-63, 50), (-63, 53), (-60, 50))
for (vc, uc, du) in [(-8, 9, -2.5), (-8, 15, 2.5), (-8, 37, -2.5), (-8, 43, 2.5)]:
    weld_tri(ax, L2G(vc, uc), L2G(vc - 2.5, uc), L2G(vc, uc + du))

# --- ELEMENTOS DEL EJE DEL PIVOTE (K2 corto, K3 escalonado, chaveta 2x2x8, GGB DP4, K7, RDS3225) ---
# Bujes con brida GGB DP4: BB0810DP4 (brida u=6..7 Ø15, cuerpo u=7..15.5) y BB1012DP4 (brida u=45.2..46.2 Ø18, cuerpo u=46.2..57.2)
poly(ax, lrect(-7.5, 7.5, 6.0, 7.0), CA, 0.95, z=4.2)
poly(ax, lrect(-5.0, 5.0, 7.0, 15.5), CB, 0.92, z=4)
poly(ax, lrect(-9.0, 9.0, 45.2, 46.2), CA, 0.95, z=4.2)
poly(ax, lrect(-6.0, 6.0, 46.2, 57.2), CB, 0.92, z=4)
# Pasador inferior corto K2 (25.5 mm, cabeza Ø12x3 u=-9..-6, Ø8 u=-6..16.5, sin DIN 471)
poly(ax, lrect(-6, 6, -9, -6), CG, 0.95, z=5)
poly(ax, lrect(-4, 4, -6, 16.5), CG, 0.95, z=5)
# Eje-brida K3 escalonado Ø8 h6 (u=35.3..45) -> Ø10 f7 (u=45..60.2) -> brida Ø24x7 (u=60.2..67.2) + chaveta 2x2x8 (36..44) + M5x8 (30.5..35)
poly(ax, lrect(-4, 4, 35.3, 45.0), CG, 0.95, z=5)
poly(ax, lrect(-5, 5, 45.0, 60.2), CG, 0.95, z=5)
poly(ax, lrect(-12, 12, 60.2, 67.2), CG, 0.90, z=5)
poly(ax, lrect(-5, 5, 34.0, 35.0), '#999999', 0.95, z=5)
poly(ax, lrect(-4.25, 4.25, 30.5, 34.0), '#666666', 0.95, z=5)
poly(ax, lrect(2.8, 4.8, 36.0, 44.0), '#f6ad55', 1.0, lw=0.75, z=6, ec='#7b341e')
# Horn Ø24x3 (u=67.2..70.2), placa K7 (3 mm, u=70.2..73.2), servo RDS3225 (u=73.2..113.7, v=-10..10)
poly(ax, lrect(-16, 16, 70.2, 73.2), CP, 0.42, z=3)
poly(ax, lrect(-12, 12, 67.2, 70.2), '#999999', 0.92, z=5)
poly(ax, lrect(-10, 10, 73.2, 113.7), CS, 0.48, z=3)

# --- ESPIGA FIJA K5 (Ø10/Ø14, 67 mm) + TORNILLO M5 TRASERO + CUBO K6 + 2xNTN 6800 ---
rr(ax, -73, -53, 36, 46, CG, 0.95, z=4)
rr(ax, -53, -51.5, 33, 49, '#999999', 0.95, z=4)
rr(ax, -51.5, -46.5, 36.75, 45.25, '#666666', 0.95, z=4)
rr(ax, -82, -73, 34, 48, CG, 0.95, z=4)
rr(ax, -120, -82, 36, 46, CG, 0.95, z=4)
rr(ax, -95, -89, 13, 69, CA, 0.80, z=3)
rr(ax, -108, -82, 28.5, 53.5, CA, 0.80, z=3)
rr(ax, -87, -82, 31.5, 50.5, CB, 0.92, z=5)
rr(ax, -108, -103, 31.5, 50.5, CB, 0.92, z=5)
rr(ax, -120, -108, 33, 49, '#777777', 0.92, z=5)

ax.plot([yax(-59), yax(285)], [-59, 285], 'k-.', lw=0.85, zorder=1)
ax.text(yax(280) + 4, 282, 'Eje del pivote (KPI 15.1°)', fontsize=8.3, color='#102a43')
ax.plot(-100, -59, 'o', color='k', ms=5, zorder=8)
ax.text(-97, -70, 'Centro de la huella (e = 0)', fontsize=8.2, color='#102a43')

hdim(ax, -80, -71, 146, '+9.0', fs=7.6, dy=1.2)
ax.text(-75.5, 154, 'holgura\nneumático', ha='center', fontsize=6.9, color='#1b4332')

callout(ax, L2G(8, 92), (35, 250), 'Servo RDS3225 (+5.40 mm al alma;\n+4.33 mm al larguero sup. E1)', fs=7.8)
callout(ax, L2G(12, 71), (35, 224), 'Placa K7 (2×Ø3 guía) + horn\n+ 4×M3×8 ISO 7380 desde arriba', fs=7.7)
callout(ax, L2G(5, 42), (35, 196), 'K3 escalonado Ø10/Ø8 + chaveta 2×2×8\n+ BB1012DP4 (tope axial en K1)', fs=7.7)
callout(ax, (-4, 173), (35, 166), 'Soporte F2 soldado · AISI 1018 HR (390 g)\nAlma 24×6 mm (z = −4..230), 5×M5×10', fs=7.7)
callout(ax, L2G(-5, -4), (35, 133), 'K2 corto Ø8×25.5 (H7/js6 + Loctite 638)\n+ BB0810DP4 + topes M4±36° (ref.)', fs=7.6)
callout(ax, (-71, 118), (-138, 172), 'Mangueta K1 soldada\nAISI 1018 HR (209 g)\nbarra 14×8 + brazos 14×6\n+ cil. inf. Ø16×Ø10×10', fs=7.7, ha='left')
callout(ax, (-104, 53), (-142, 86), 'Espiga K5 Ø10/Ø14 + M5 tras.\nCubo K6 (26 mm) · 2×NTN 6800\nTuerca M10 enrasada en −120', fs=7.5, ha='left')

if not TESIS: ax.text(35, 108,
        'Arquitectura consolidada soldada (AISI 1018 HR · 29.0 kg unificados · E70XX h = 3 mm):\n'
        '• Bujes con brida GGB DP4 (p_din = 140 MPa, osc. en seco): BB0810DP4 + BB1012DP4\n'
        '  (sep. 40.45 mm -> p_comb = 5.67 MPa, FS_din = 24.7; holgura axial P6 = 0.35 mm nom.).\n'
        '• K3 escalonado Ø10 f7 / Ø8 h6 + M5×8 DIN 7984: apriete cerrado en K1 (cero trabamiento);\n'
        '  K3 FS_Kt = 2.62; chaveta 2×2×8 FS = 3.65 / 2.25; 4×M3×8 ISO 7380 dentro de K7 Ø26.\n'
        '• K2 corto (25.5 mm, H7/js6 + Loctite 638, sin DIN 471): libera 18.5 mm de montaje.\n'
        '• K7 centrado con 2×pasadores guía Ø3 h6×18; topes mecánicos M4 a ±36° (FS = 7.78).\n'
        '• K5 en H7/j6 + tornillo M5×10 trasero (FS = 131); F2 alma 6 mm, 5×M5 FS_adm = 1.18 (FS_ult = 2.30).\n'
        '• Holguras B-Rep (±35°): 0.000 mm³ interferencia; neumático +9.0 mm; servo +5.40 / +4.33 mm.',
        fontsize=7.7, va='top', color='#102a43',
        bbox=dict(boxstyle='round,pad=0.55', fc='#f8fafc', ec='#bcccdc', lw=0.85))

ax.set_aspect('equal')
ax.set_xlim(-148, 272 if not TESIS else 215)
ax.set_ylim(-80, 298)
ax.grid(alpha=0.14)
ax.set_xlabel('y [mm] (negativo hacia afuera)', fontsize=9)
ax.set_ylabel('z [mm]', fontsize=9)
if not TESIS: ax.set_title('Conjunto del pivote delantero izquierdo soldado v3 (AISI 1018 HR, GGB DP4, K3 escalonado, chaveta 2×2×8, topes ±36°)',
             fontsize=10.6, weight='bold', color='#102a43')
plt.tight_layout()
plt.savefig(r'C:\Users\Mitsuki\Documents\TESIS\Recursos\Imagenes\ImagenesDisenoMecanico\Dir_Pivote_Conjunto.png' if TESIS else 'PIVOTE_CONJUNTO.png', dpi=150)
plt.close()

# ======================= 2. SERVO_DETALLE.png =======================
# Origen vertical u_rel = u - 45.0 (u_rel = 0 = cara superior del cilindro K1 donde apoya el escalón Ø10->Ø8 de K3)
fig, axs = plt.subplots(1, 2, figsize=(16.5, 9.8), gridspec_kw={'width_ratios': [1.30, 1.0]})
a = axs[0]
# K1 cil. sup. Ø16xØ8 H7x10 (u_rel = -10..0)
rr(a, -8, 8, -10, 0, CK, 0.65, z=2)
# Buje con brida BB1012DP4: brida Ø18 (0.2..1.2), cuerpo Ø12xØ10 (1.2..12.2)
rr(a, -9, 9, 0.2, 1.2, CA, 0.95, z=3)
rr(a, -6, -5, 1.2, 12.2, CB, 0.92, z=3)
rr(a, 5, 6, 1.2, 12.2, CB, 0.92, z=3)
# F2 cil. sup. Ø18xØ12 H7x12 (u_rel = 1.2..13.2) + puente servo 44x18x4 (9.2..13.2)
rr(a, -9, 9, 1.2, 13.2, CF, 0.85, z=2)
rr(a, -22, -9, 9.2, 13.2, '#356699', 0.90, z=2)
rr(a, 9, 22, 9.2, 13.2, '#356699', 0.90, z=2)
weld_tri(a, (-9, 9.2), (-12, 9.2), (-9, 6.2))
weld_tri(a, (9, 9.2), (12, 9.2), (9, 6.2))
# Separadores M4x12 (x=±17, u_rel=13.2..25.2) + pasadores guía Ø3 h6 x 18 (proyectados en x=±18, u_rel=10.2..28.2)
for vx in (-17, 17):
    rr(a, vx - 3.5, vx + 3.5, 13.2, 25.2, '#c9c9c9', 0.92, z=2)
for vp in (-18, 18):
    rr(a, vp - 1.5, vp + 1.5, 10.2, 28.2, '#e2e8f0', 0.75, ls='--', lw=0.75, z=2.5)
# K3 escalonado: Ø8 h6 (-9.7..0), Ø10 f7 (0..15.2), brida Ø24x7 (15.2..22.2) + chaveta 2x2x8 (-9..-1)
rr(a, -4, 4, -9.7, 0.0, CG, 0.95, z=3)
rr(a, -5, 5, 0.0, 15.2, CG, 0.95, z=3)
rr(a, -12, 12, 15.2, 22.2, CG, 0.88, z=3)
rr(a, 2.8, 4.8, -9.0, -1.0, '#f6ad55', 1.0, lw=0.8, z=5, ec='#7b341e')
# Tornillo M5x8 DIN 7984 + arandela Ø10x1 (aprieta en K1 u_rel=-10)
rr(a, -5.0, 5.0, -11.0, -10.0, '#999999', 0.95, z=4)
rr(a, -4.25, 4.25, -14.5, -11.0, '#666666', 0.95, z=4)
# Horn Ø24x3 (22.2..25.2) + placa K7 (3 mm, 25.2..28.2) + 4 x M3x8 ISO 7380 (cabeza alomada 25.2..26.85) + RDS3225 (28.2..68.7)
rr(a, -12, 12, 22.2, 25.2, '#999999', 0.92, z=3)
for xm3 in (-5.0, 5.0):
    rr(a, xm3 - 2.8, xm3 + 2.8, 25.2, 26.85, '#4a5568', 0.95, z=5)
    rr(a, xm3 - 1.5, xm3 + 1.5, 19.7, 25.2, '#4a5568', 0.75, ls='--', lw=0.65, z=4)
rr(a, -32, -13, 25.2, 28.2, CP, 0.45, z=2)
rr(a, 13, 22, 25.2, 28.2, CP, 0.45, z=2)
rr(a, -30, 10, 28.2, 68.7, CS, 0.44, z=2)
a.text(-10, 48, 'RDS3225\n(40×20×40.5)', ha='center', va='center', fontsize=8.2, weight='bold', color='#742a2a')
a.plot([0, 0], [-19, 75], 'k-.', lw=0.65)

callout(a, (-8, -5), (-80, -6), 'Cil. sup. K1 Ø16×Ø8×10\n(chavetero 2×1.0, escalón = 0)', fs=7.4, ha='left')
callout(a, (4.8, -5), (27, -7), 'Chaveta 2×2×8 DIN 6885-A\n(l_ef = 6 mm, t1=1.2, t2=1.0)', fs=7.4, ha='left')
callout(a, (9, 0.7), (27, 2), 'Brida BB1012DP4 (0.925)\n+ holgura axial 0.35 nom.', fs=7.4, ha='left')
callout(a, (6, 7.5), (27, 10), 'Buje GGB BB1012DP4\nen F2 Ø18×Ø12 H7×12', fs=7.4, ha='left')
callout(a, (-18, 11.2), (-80, 12), 'Puente 44×18×4 + pasador guía\nØ3×18 (en (−18,+6) y (+18,−6))', fs=7.4, ha='left')
callout(a, (20.5, 19.2), (27, 19.5), '2× separador hex. M4 × 12', fs=7.4, ha='left')
callout(a, (-12, 18.7), (-80, 22), 'K3 escalonado Ø10 f7 / Ø8 h6\n(2.0 mm libre sobre F2)', fs=7.4, ha='left')
callout(a, (5.5, 26.2), (27, 29.5), '4×M3×8 ISO 7380 desde arriba\ndentro de K7 Ø26 (+1.35 libre)', fs=7.4, ha='left')
callout(a, (-4.25, -12.7), (27, -15.5), 'M5×8 DIN 7984 + arandela Ø10\n(cierra apriete en K1)', fs=7.4, ha='left')

vdim(a, -10, 0, -90, '10', fs=7.5)
vdim(a, 1.2, 13.2, -90, '12', fs=7.5)
vdim(a, 13.2, 25.2, -90, '12', fs=7.5)
vdim(a, 25.2, 28.2, -90, '3', fs=7.5)
vdim(a, 28.2, 68.7, -90, '40.5', fs=7.5)
vdim(a, -9.7, 22.2, -100, '31.9', fs=7.7, left=True)
hdim(a, -32, 22, 73, '54 (placa K7)', fs=7.8)
hdim(a, -22, 22, -26, '44 (puente soldado del servo)', fs=7.6)
hdim(a, -17, 17, -36, '34 (separadores M4)', fs=7.6)

a.text(-108, -44, 'Eje del pivote vertical en esta vista (inclinado 15.1° en el robot).\n'
       'K3 apoya su escalón Ø10→Ø8 sobre la cara superior de K1 (sin comprimir F2); el horn monta sobre la brida Ø24×7\n'
       'con 4×M3×8 ISO 7380 desde arriba alojados en el paso Ø26 de K7 (+1.35 mm libres bajo el servo).',
       fontsize=7.7, va='top', color='#102a43')
a.set_aspect('equal')
a.set_xlim(-118, 98)
a.set_ylim(-64, 83)
a.axis('off')
a.set_title('Corte axial (plano del eje del pivote y dirección x)', fontsize=10, weight='bold', color='#102a43')

b = axs[1]
rr(b, -30, 10, -10, 10, CS, 0.28, z=2)
rr(b, -22, 22, -9, 9, CF, 0.22, ls='--', lw=0.75, z=1)
b.add_patch(Circle((0, 0), 12, fc='#999999', ec='k', lw=0.8, alpha=0.72, zorder=3))
b.add_patch(Circle((0, 0), 5, fc=CG, ec='k', lw=0.6, zorder=4))
poly(b, [(-32, -16), (22, -16), (22, 16), (-32, 16)], CP, 0.18, ls='-', z=2)
b.add_patch(Circle((0, 0), 13, fc='none', ec='k', lw=0.65, ls='--', zorder=4))
for xs in (-17, 17):
    b.add_patch(Circle((xs, 0), 2.25, fc='white', ec='k', lw=0.7, zorder=4))
for xd, vd in ((-18, 6), (18, -6)):
    b.add_patch(Circle((xd, vd), 1.50, fc='#cbd5e0', ec='#102a43', lw=0.8, zorder=5))
for ang in (45, 135, 225, 315):
    b.add_patch(Circle((7*math.cos(math.radians(ang)), 7*math.sin(math.radians(ang))), 2.5, fc='#4a5568', ec='k', lw=0.6, zorder=5))
b.text(-21, 13.5, 'puente F2 (44×18) debajo', fontsize=7.1, color='#2b547e')
hdim(b, -32, 22, -24, '54 (placa K7)', fs=7.8)
vdim(b, -16, 16, 26, '32', fs=7.8)
hdim(b, -30, 10, 19, '40 (servo)', fs=7.6)
hdim(b, 0, 10, 11.5, '10*', fs=7.4)
b.text(-35, -36, 'Cuerpo del servo: 40 × 20 mm (hoja de datos); salida a 10 mm* de un extremo.\n'
       'Agujero central Ø26 aloja el horn y 4×M3×8 ISO 7380 en PCD Ø14;\n'
       '2×Ø4.5 a ±17 (M4×12) + 2×pasadores guía Ø3 h6×18 en (−18,+6) y (+18,−6).',
       fontsize=7.5, va='top', color='#102a43')
b.set_aspect('equal')
b.set_xlim(-40, 44)
b.set_ylim(-56, 34)
b.axis('off')
b.set_title('Vista superior del servo, K7, puente y pasadores guía Ø3', fontsize=10, weight='bold', color='#102a43')
fig.suptitle('Detalle del accionamiento v3 (GGB BB1012DP4, K3 escalonado Ø10/Ø8, M3×8 desde arriba, pasadores guía Ø3)',
             fontsize=10.4, weight='bold', color='#102a43')
plt.tight_layout()
# SERVO_DETALLE.png lo genera ahora generar_servo_detalle.py (detalle acotado + lista de piezas)
plt.close()

# ======================= 3. CUBO_DELANTERO_DETALLE.png =======================
fig, ax = plt.subplots(figsize=(14.0, 7.2))
rr(ax, -120, -80, -10, 92, CW, 0.13, z=1)
rr(ax, -105, -95, 16, 66, CW, 0.42, z=1)
ax.text(-119, 86, 'neumático (40)', fontsize=7.6, color='#243b53')
ax.text(-104, 69, 'núcleo 10', fontsize=7.6, color='#243b53')

rr(ax, -73, -53, 32, 50, CK, 0.72, z=2)
rr(ax, -71, -63, 49, 92, CK, 0.60, z=2)
weld_tri(ax, (-71, 50), (-71, 53), (-73, 50))
weld_tri(ax, (-63, 50), (-63, 53), (-60, 50))
ax.text(-67, 84, 'barra\n14×8', ha='center', va='center', fontsize=7.2, weight='bold', color='#0b3d2e')
ax.text(-63, 25, 'cil. espiga\nØ18×Ø10×20', ha='center', va='top', fontsize=7.2, color='#0b3d2e')

rr(ax, -73, -53, 36, 46, CG, 0.95, z=3)
# Rosca trasera M5 y tornillo M5x10 + arandela Ø16x1.5 mm en y = -53..-46.5 mm (P8)
rr(ax, -63, -53, 38.5, 43.5, '#dde4ec', 0.45, ls='--', lw=0.7, z=3.5)
rr(ax, -53, -51.5, 33.0, 49.0, '#999999', 0.95, z=4)
rr(ax, -51.5, -46.5, 36.75, 45.25, '#666666', 0.95, z=4)
rr(ax, -82, -73, 34, 48, CG, 0.95, z=3)
rr(ax, -120, -82, 36, 46, CG, 0.95, z=3)
rr(ax, -95, -89, 13, 69, CA, 0.80, z=2)
rr(ax, -108, -82, 28.5, 53.5, CA, 0.80, z=2)
rr(ax, -87, -82, 31.5, 50.5, CB, 0.92, z=4)
rr(ax, -108, -103, 31.5, 50.5, CB, 0.92, z=4)
rr(ax, -103, -87, 34.5, 47.5, '#c9c9c9', 0.88, z=3)
rr(ax, -110, -108, 32, 50, '#999999', 0.92, z=4)
rr(ax, -120, -110, 33, 49, '#777777', 0.92, z=4)
for zz in (21, 61):
    rr(ax, -105, -89, zz - 2, zz + 2, '#555555', 0.92, z=5)

ax.text(-119, 2, '4 × M4 al núcleo (PCD 40)', fontsize=7.6)
ax.plot([-100, -100], [-10, 92], 'k-.', lw=0.55)
ax.text(-99, -8, 'plano de la rueda', fontsize=7.5)
ax.plot([-73, -73], [-10, 92], 'k:', lw=0.6)
hdim(ax, -100, -73, 96, '27 (voladizo espiga)', fs=7.8)
hdim(ax, -80, -71, 78, '+9.0', fs=7.6)
hdim(ax, -73, -53, 56, '20', fs=7.5)
hdim(ax, -82, -73, 66, '9', fs=7.5)
hdim(ax, -108, -82, 74, '26 (cubo K6)', fs=7.6)
hdim(ax, -120, -108, 74, '12 (M10)', fs=7.5)
hdim(ax, -105.5, -84.5, 10, '21 (entre centros NTN 6800-2RS)', fs=7.6)
vdim(ax, 36, 46, -42, 'Ø10 j6', fs=7.6)
callout(ax, (-77.5, 48), (-55, 68), 'resalte Ø14×9\n(NTN da,min=12)', fs=7.3)
callout(ax, (-48, 45), (-32, 30), 'M5×10 + arandela Ø16\n(retención K5, FS = 131)', fs=7.4)
callout(ax, (-105.5, 31.5), (-142, 16), '2 × NTN 6800-2RS\n(10×19×5)', fs=7.5)

ax.text(-35, 88, 'Cubo-brida delantero K6 (6061-T6, 26 mm, 29.0 kg unificados):\n'
        '• Disco Ø56 × 6 (−95..−89, 4×M4 PCD 40) + barril Ø25 g6 (−108..−82).\n'
        '• 2 × NTN 6800-2RS sep. 21 mm: s0 = 12.02 vert. din. / 3.15 comb. lat.,\n'
        '  L10h > 3.20 × 10⁶ h; hombro interior Ø16.5 + casquillo K6b de 16 mm.\n'
        '• Arandela + tuerca DIN 985 M10 ENRASADAS en y = −120 mm.\n'
        '• Espiga K5 Ø10/Ø14 (67 mm): FS = 4.78 en escalón, FS = 4.29 en raíz;\n'
        '  ajuste Ø10 H7/j6 (Lamé 127.5 MPa, FS 1.73) + Loctite 638 + tornillo trasero M5×10 (FS = 131).\n'
        '• Asiento en cilindro K1 AISI 1018 (Ø18×Ø10×20): 11.1 MPa (FS = 19.9).',
        fontsize=7.7, va='top', color='#102a43',
        bbox=dict(boxstyle='round,pad=0.5', fc='#f8fafc', ec='#bcccdc', lw=0.8))
ax.set_aspect('equal')
ax.set_xlim(-146, 92)
ax.set_ylim(-14, 105)
ax.grid(alpha=0.14)
ax.set_xlabel('y [mm]', fontsize=9)
ax.set_ylabel('z [mm]', fontsize=9)
ax.set_title('Cubo-brida delantero K6 (2 × NTN 6800-2RS) y espiga K5 con retención M5 trasera en K1 soldada',
             fontsize=10.2, weight='bold', color='#102a43')
plt.tight_layout()
plt.savefig('CUBO_DELANTERO_DETALLE.png', dpi=150)
plt.close()

# ======================= 4. K1_mangueta.png (v3: cil. inf. Ø16xØ10 H7, notas post-soldadura, B-Rep 209 g) =======================
fig = plt.figure(figsize=(16.5, 10.2))
gs = fig.add_gridspec(2, 3, width_ratios=[1.45, 0.82, 1.15], height_ratios=[1.15, 0.95],
                      left=0.04, right=0.97, top=0.88, bottom=0.11, wspace=0.18, hspace=0.26)

a = fig.add_subplot(gs[:, 0])
rr(a, -73, -53, 32, 50, CK, 0.72, z=2)
a.plot([-73, -53], [41, 41], 'k-.', lw=0.6)
a.plot([-73, -53], [36, 36], 'k--', lw=0.7)
a.plot([-73, -53], [46, 46], 'k--', lw=0.7)
rr(a, -71, -63, 49, 201, CK, 0.62, z=2)
poly(a, k1_arm_lo, CK, 0.68, z=2)
poly(a, k1_arm_hi, CK, 0.68, z=2)
# Cilindros torneados de pivote: inf Ø16 x Ø10 H7 x 10 (u=7..17), sup Ø16 x Ø8 H7 x 10 (u=35..45)
poly(a, lrect(-8, 8, 7, 17), CK, 0.85, z=3)
poly(a, lrect(-8, 8, 35, 45), CK, 0.85, z=3)
for (u0, u1, r_in) in [(7, 17, 5.0), (35, 45, 4.0)]:
    p1, p2 = L2G(-r_in, u0), L2G(-r_in, u1)
    p3, p4 = L2G(r_in, u0), L2G(r_in, u1)
    a.plot([p1[0], p2[0]], [p1[1], p2[1]], 'k--', lw=0.75, zorder=5)
    a.plot([p3[0], p4[0]], [p3[1], p4[1]], 'k--', lw=0.75, zorder=5)
pk1, pk2 = L2G(5.0, 35), L2G(5.0, 45)
a.plot([pk1[0], pk2[0]], [pk1[1], pk2[1]], color='#c05621', lw=1.0, ls=':', zorder=6)
a.plot([yax(125), yax(215)], [125, 215], 'k-.', lw=0.75, zorder=1)
weld_tri(a, (-71, 50), (-71, 53), (-73, 50))
weld_tri(a, (-63, 50), (-63, 53), (-60, 50))
for (vc, uc, du) in [(-8, 9, -2.5), (-8, 15, 2.5), (-8, 37, -2.5), (-8, 43, 2.5)]:
    weld_tri(a, L2G(vc, uc), L2G(vc - 2.5, uc), L2G(vc, uc + du))
for (u_b, dz_b) in [(9, -3), (15, 3), (37, -3), (43, 3)]:
    pb = L2G(v_at_y(-63, u_b), u_b)
    weld_tri(a, pb, (-63, pb[1] + dz_b), L2G(v_at_y(-63, u_b) + 2.8, u_b))

vdim(a, 32, 201, -104, '169 total', fs=8.0, left=True, ext_x=-73)
vdim(a, 49, 201, -82, '152\n(barra)', fs=7.6, left=True, ext_x=-71)
vdim(a, 32, 50, -45, 'Ø18', fs=7.8, ext_x=-53)
hdim(a, -73, -53, 22, '20', fs=8.0, ext_y=32)
hdim(a, -71, -63, 208, '8', fs=8.0, ext_y=201)

callout(a, L2G(8, 40), (-12, 202), 'Cilindro sup. Ø16×Ø8 H7×10\n+ chaflán 0.5 + chavetero 2×1.0', fs=7.4)
callout(a, L2G(8, 12), (-12, 166), 'Cilindro inf. Ø16×Ø10 H7×10\n(buje GGB BB0810DP4)', fs=7.4)
callout(a, L2G(-15, 40), (-12, 132), 'Brazos diag. 14×6 a 90° del eje\nL_sup = 22.9 · L_inf = 15.6 mm', fs=7.4)
callout(a, (-61.5, 51.5), (-12, 92), 'Soldadura filete h = 3 mm\nAWS E70XX / ER70S-6\n(todas las uniones)', fs=7.4)
callout(a, (-53, 41), (-12, 46), 'Cilindro espiga Ø18×Ø10 H7×20\n(espiga Ø10 j6 + M5 trasero)', fs=7.4)

a.text(-110, 14, 'Mecanizado POST-SOLDADURA (P6/P7): tras punteado con mandril\n'
       'y soldadura simétrica, escariar Ø10 H7 / Ø8 H7 en línea,\n'
       'refrentar caras exteriores a 38.00 ±0.05 mm y tallar chavetero.', fontsize=7.4, va='top', color='#102a43')
a.set_aspect('equal')
a.set_xlim(-132, 62)
a.set_ylim(-5, 222)
a.axis('off')
a.set_title('Vista lateral (plano y–z · KPI = 15.1° · cota axial 38.00 ±0.05)', fontsize=9.6, weight='bold', color='#102a43')

b = fig.add_subplot(gs[0, 1])
rr(b, -9, 9, 32, 50, CK, 0.72, z=2)
b.add_patch(Circle((0, 41), 5.0, fc='white', ec='#1a202c', lw=0.85, zorder=4))
rr(b, -7, 7, 49, 201, CK, 0.62, z=2)
rr(b, -8, 8, 155, 168, CK, 0.35, ls='--', z=1)
rr(b, -8, 8, 182, 195, CK, 0.35, ls='--', z=1)
hdim(b, -7, 7, 209, '14 (barra y brazos)', fs=7.6, ext_y=201)
hdim(b, -9, 9, 21, 'Ø18', fs=7.6, ext_y=32)
b.plot([0, 0], [26, 205], 'k-.', lw=0.55)
b.set_aspect('equal')
b.set_xlim(-22, 22)
b.set_ylim(14, 222)
b.axis('off')
b.set_title('Vista frontal (x–z)', fontsize=9.8, weight='bold', color='#102a43')

c_ax = fig.add_subplot(gs[1, 1])
c_ax.add_patch(Circle((0, 0), 8.0, fc=CK, ec='#1a202c', lw=1.0, alpha=0.65, zorder=2))
c_ax.add_patch(Circle((0, 0), 4.0, fc='white', ec='#1a202c', lw=0.9, zorder=3))
c_ax.add_patch(Rectangle((-1.0, 3.6), 2.0, 1.4, fc='white', ec='#1a202c', lw=0.9, zorder=3.5))
c_ax.add_patch(Rectangle((-1.0, 2.8), 2.0, 2.2, fc='#f6ad55', ec='#7b341e', lw=0.75, alpha=0.75, zorder=4))
c_ax.plot([-10, 10], [0, 0], 'r-.', lw=0.55)
c_ax.plot([0, 0], [-10, 10], 'r-.', lw=0.55)
hdim(c_ax, -1.0, 1.0, 9.8, '2.0 N9', fs=7.6, ext_y=5.0)
vdim(c_ax, -4.0, 5.0, 10.5, '9.0 ±0.05\n(t2 = 1.0)', fs=7.4, ext_x=1.0)
hdim(c_ax, -8.0, 8.0, -11.5, 'Ø16.0', fs=7.6, ext_y=0)
c_ax.text(0, -14.8, 'Ø8 H7 + chavetero DIN 6885-1\n(chaveta 2×2×8 en dorado)', ha='center', va='top', fontsize=7.3, color='#102a43')
c_ax.set_aspect('equal')
c_ax.set_xlim(-13, 21)
c_ax.set_ylim(-18, 13.5)
c_ax.axis('off')
c_ax.set_title('Detalle A · Cilindro sup. (escala 2:1)', fontsize=9.5, weight='bold', color='#102a43')

ax3d = fig.add_subplot(gs[:, 2], projection='3d')
ax3d.computed_zorder = False
U3 = np.array([0.0, s_, c_])
V3 = np.array([0.0, c_, -s_])
W3 = np.array([1.0, 0.0, 0.0])
P0_3 = np.array([0.0, P0[0], P0[1]])

f_spindle = hollow_cyl_3d((0, -73, 41), (0, 1, 0), (1, 0, 0), (0, 0, 1), 5.0, 9.0, 0, 20, n=32)
add_mesh(ax3d, f_spindle, CK, zorder=2)
add_mesh(ax3d, box_faces(-7, 7, -71, -63, 49, 201), '#34a88d', zorder=3)
add_mesh(ax3d, prism_yz_faces(k1_arm_lo, -7, 7), '#34a88d', zorder=4)
add_mesh(ax3d, prism_yz_faces(k1_arm_hi, -7, 7), '#34a88d', zorder=4)
f_cyl_lo = hollow_cyl_3d(P0_3, U3, V3, W3, 5.0, 8.0, 7, 17, n=32)
f_cyl_hi = hollow_cyl_3d(P0_3, U3, V3, W3, 4.0, 8.0, 35, 45, n=36, key_slot=(1.0, 5.0))
add_mesh(ax3d, f_cyl_lo, '#207a65', zorder=5)
add_mesh(ax3d, f_cyl_hi, '#207a65', zorder=6)

ax3d.set_xlim(-35, 35)
ax3d.set_ylim(-95, -15)
ax3d.set_zlim(25, 215)
ax3d.set_box_aspect((70, 80, 190))
ax3d.view_init(elev=20, azim=-40)
ax3d.axis('off')
ax3d.set_title('Vista isométrica 3D (subconjunto soldado)', fontsize=9.8, weight='bold', color='#102a43')

fig.text(0.04, 0.955, 'K1 | Mangueta de dirección soldada en acero AISI 1018 HR (6 subpiezas · 209 g B-Rep)',
         fontsize=12.5, weight='bold', color='#102a43')
fig.text(0.04, 0.923, 'Material: Acero soldable AISI 1018 HR (Sy = 220 MPa, Sut = 400 MPa)  ·  Soldadura: filete h = 3 mm AWS E70XX / ER70S-6  ·  Cantidad: 2 piezas simétricas  ·  Unidades: mm',
         fontsize=8.6, color='#334e68')
fig.text(0.04, 0.025,
         'Subpiezas: (1) Cilindro espiga Ø18×Ø10 H7×20 · (2) Barra vertical 14×8×152 · (3) Brazo inf. 14×6×15.6 · (4) Brazo sup. 14×6×22.9 · (5) Cil. inf. Ø16×Ø10 H7×10 (BB0810DP4) · (6) Cil. sup. Ø16×Ø8 H7×10 (chav. 2×1.0).\n'
         'Fabricación post-soldadura: escariado coaxial Ø10 H7 / Ø8 H7, refrentado exterior a 38.00 ±0.05 mm y chavetero tras soldar. Espacio libre entre cilindros: 18.0 mm (M5×8 DIN 7984).\n'
         'Verificación (memoria_10, 29.0 kg): barra 98.1 MPa (FS = 2.24); brazos FS >= 9.67; soldaduras h = 3 mm 27.2 MPa máx. (FS = 3.24 vs 88 MPa); aplastamiento chaveta 2×2×8 FS = 2.25.',
         fontsize=7.8, color='#102a43',
         bbox=dict(boxstyle='round,pad=0.45', fc='#f8fafc', ec='#bcccdc', lw=0.8))

plt.savefig('K1_mangueta.png', dpi=150)
plt.close()
print('pivote ok (4 planos: PIVOTE_CONJUNTO, SERVO_DETALLE, CUBO_DELANTERO_DETALLE, K1_mangueta)')
