"""
Planos técnicos detallados (vistas ortogonales con cortes achurados, cotas ISO y vistas isométricas 3D sombreadas)
para las piezas K2 a K7 del conjunto delantero (505):
  - K2_pasador_inferior.png       (Pasador inferior corto Ø8 x 25.5, H7/js6 + f7, sin DIN 471, AISI 1045)
  - K3_eje_brida_superior.png     (Eje-brida escalonado Ø10 f7 / Ø8 h6 x 31.9 con chavetero 2x2x8 y M5, AISI 1045)
  - K5_espiga_fija.png            (Espiga fija Ø10/Ø14 x 67 con M10 y rosca trasera M5, AISI 1045)
  - K6_cubo_brida_delantero.png   (Cubo-brida delantero compacto 26 mm para 2x NTN 6800-2RS, 6061-T6)
  - K6b_casquillo_separador.png   (Casquillo separador interno Ø10.2 x Ø13 x 16 mm)
  - K7_placa_servo.png            (Placa del servo RDS3225 54 x 32 x 3 mm con 2xØ3 H7 guía, 6061-T6)
  - K2_K7_piezas.png              (Lámina resumen con las 6 vistas isométricas 3D y especificaciones)
"""
import os
import math
import numpy as np
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Polygon, Circle, Wedge, FancyBboxPatch, Arc
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

# Paleta técnica sobria estilo plano mecánico
C_STEEL = '#8fa0b2'
C_STEEL_LIGHT = '#cfd8e3'
C_AL = '#52a88a'
C_AL_LIGHT = '#c4e3d7'
C_BRASS = '#d9a441'
C_BRASS_LIGHT = '#f2deb3'
C_BEARING = '#3c7fc4'
C_DIM = '#1f2933'
C_CL = '#c0392b'
C_HID = '#4a5568'


# ==================== UTILIDADES 2D DE DIBUJO TÉCNICO ====================
def hdim(ax, x1, x2, y, txt, ext_y=None, above=True, fs=8.5, off=1.6):
    ax.annotate('', xy=(x1, y), xytext=(x2, y),
                arrowprops=dict(arrowstyle='<->', lw=0.85, color=C_DIM, shrinkA=0, shrinkB=0))
    va = 'bottom' if above else 'top'
    dy = off if above else -off
    ax.text((x1 + x2) / 2, y + dy, txt, ha='center', va=va, fontsize=fs, color=C_DIM, weight='medium')
    if ext_y is not None:
        if isinstance(ext_y, (int, float)):
            e1 = e2 = ext_y
        else:
            e1, e2 = ext_y
        s1 = 1 if y > e1 else -1
        s2 = 1 if y > e2 else -1
        ax.plot([x1, x1], [e1, y + s1 * 1.2], lw=0.5, color='#667085')
        ax.plot([x2, x2], [e2, y + s2 * 1.2], lw=0.5, color='#667085')


def vdim(ax, y1, y2, x, txt, ext_x=None, right=True, fs=8.5, off=1.6):
    ax.annotate('', xy=(x, y1), xytext=(x, y2),
                arrowprops=dict(arrowstyle='<->', lw=0.85, color=C_DIM, shrinkA=0, shrinkB=0))
    ha = 'left' if right else 'right'
    dx = off if right else -off
    ax.text(x + dx, (y1 + y2) / 2, txt, ha=ha, va='center', fontsize=fs, color=C_DIM, weight='medium')
    if ext_x is not None:
        if isinstance(ext_x, (int, float)):
            e1 = e2 = ext_x
        else:
            e1, e2 = ext_x
        s1 = 1 if x > e1 else -1
        s2 = 1 if x > e2 else -1
        ax.plot([e1, x + s1 * 1.2], [y1, y1], lw=0.5, color='#667085')
        ax.plot([e2, x + s2 * 1.2], [y2, y2], lw=0.5, color='#667085')


def centerline(ax, x1, y1, x2, y2):
    ax.plot([x1, x2], [y1, y2], color=C_CL, lw=0.7, ls=(0, (8, 2.5, 1.5, 2.5)))


def draw_hatched_poly(ax, pts, fc, hatch='////', lw=1.2, alpha=0.85):
    ax.add_patch(Polygon(pts, closed=True, fc=fc, ec='#1a202c', lw=lw, alpha=alpha, zorder=3))
    ax.add_patch(Polygon(pts, closed=True, fc='none', ec='#4a5568', lw=0.0, hatch=hatch, zorder=4))
    ax.add_patch(Polygon(pts, closed=True, fc='none', ec='#1a202c', lw=lw, zorder=5))


def draw_solid_poly(ax, pts, fc, lw=1.2, alpha=0.88):
    ax.add_patch(Polygon(pts, closed=True, fc=fc, ec='#1a202c', lw=lw, alpha=alpha, zorder=3))


def callout(ax, xy, xytext, txt, fs=8.0, ha='left'):
    ax.annotate(txt, xy=xy, xytext=xytext, fontsize=fs, color=C_DIM, ha=ha, va='center',
                arrowprops=dict(arrowstyle='->', lw=0.75, color='#2d3748', connectionstyle='arc3,rad=0.05'),
                bbox=dict(boxstyle='round,pad=0.22', fc='white', ec='#cbd5e0', lw=0.6, alpha=0.92), zorder=10)


def title_block(fig, code, name, material, qty, notes):
    fig.text(0.02, 0.965, f'{code}  |  {name}', fontsize=13, weight='bold', color='#102a43')
    fig.text(0.02, 0.935, f'Material: {material}   ·   Cantidad: {qty}   ·   Unidades: mm   ·   Tolerancia general: ISO 2768-mK',
             fontsize=9.2, color='#334e68')
    fig.text(0.02, 0.015, notes, fontsize=8.3, color='#243b53',
             bbox=dict(boxstyle='round,pad=0.35', fc='#f7fafc', ec='#cbd5e0', lw=0.8))


# ==================== MOTOR DE SOMBREADO 3D ISOMÉTRICO ====================
def hex_to_rgb(h):
    h = h.lstrip('#')
    return np.array([int(h[i:i+2], 16) / 255.0 for i in (0, 2, 4)])


def shade_faces(faces, base_hex, light_dir=np.array([0.45, -0.55, 0.70]), ambient=0.42):
    base = hex_to_rgb(base_hex)
    L = light_dir / np.linalg.norm(light_dir)
    colors = []
    for f in faces:
        p0 = np.asarray(f[0], dtype=float)
        p1 = np.asarray(f[1], dtype=float)
        p2 = np.asarray(f[2], dtype=float)
        n = np.cross(p1 - p0, p2 - p0)
        ln = np.linalg.norm(n)
        if ln < 1e-12:
            colors.append(np.clip(base * 0.7, 0, 1))
            continue
        n /= ln
        diff = abs(np.dot(n, L))
        val = ambient + (1.0 - ambient) * diff
        colors.append(np.clip(base * val, 0, 1))
    return colors


def add_revolved_3d(ax, profile_xr, base_hex, theta0=0.0, theta1=2*math.pi, n_th=48, axis='x',
                    cut_cap_hex=None, edge_alpha=0.18, lw=0.25):
    """Revoluciona un perfil cerrado/abierto (x, r) alrededor del eje X (o Z)."""
    th = np.linspace(theta0, theta1, n_th + 1)
    faces = []
    for i in range(len(profile_xr) - 1):
        x0, r0 = profile_xr[i]
        x1, r1 = profile_xr[i + 1]
        if abs(x1 - x0) < 1e-9 and abs(r1 - r0) < 1e-9:
            continue
        for j in range(n_th):
            t0, t1 = th[j], th[j + 1]
            c0, s0, c1, s1 = math.cos(t0), math.sin(t0), math.cos(t1), math.sin(t1)
            if axis == 'x':
                q = [(x0, r0*c0, r0*s0), (x1, r1*c0, r1*s0), (x1, r1*c1, r1*s1), (x0, r0*c1, r0*s1)]
            else:
                q = [(r0*c0, r0*s0, x0), (r1*c0, r1*s0, x1), (r1*c1, r1*s1, x1), (r0*c1, r0*s1, x0)]
            faces.append(q)
    cols = shade_faces(faces, base_hex)
    coll = Poly3DCollection(faces, facecolors=cols, edgecolors=(0.12, 0.16, 0.22, edge_alpha), linewidths=lw)
    ax.add_collection3d(coll)

    # Si es corte cutaway (< 2*pi), cerrar los dos planos de corte
    if cut_cap_hex is not None and (theta1 - theta0) < 2*math.pi - 1e-4:
        cap_faces = []
        for t_cap in (theta0, theta1):
            cc, ss = math.cos(t_cap), math.sin(t_cap)
            if axis == 'x':
                poly = [(x, r*cc, r*ss) for (x, r) in profile_xr]
            else:
                poly = [(r*cc, r*ss, x) for (x, r) in profile_xr]
            cap_faces.append(poly)
        cap_cols = shade_faces(cap_faces, cut_cap_hex)
        ax.add_collection3d(Poly3DCollection(cap_faces, facecolors=cap_cols, edgecolors='#1a202c', linewidths=0.7))


def add_d_shaft_3d(ax, x0, x1, R, flat_y, base_hex, n_th=48):
    """Cilindro a lo largo de X con rebaje plano en D (z <= flat_y)."""
    # Ángulo donde R*sin(t) = flat_y
    a_cut = math.asin(flat_y / R)
    # Arco exterior desde pi - a_cut hasta 2*pi + a_cut
    th = np.linspace(math.pi - a_cut, 2*math.pi + a_cut, n_th)
    ys = R * np.cos(th)
    zs = R * np.sin(th)
    # Cerrar con el plano superior (flat_y)
    ys = np.append(ys, ys[0])
    zs = np.append(zs, zs[0])
    faces = []
    for j in range(len(ys) - 1):
        faces.append([(x0, ys[j], zs[j]), (x1, ys[j], zs[j]), (x1, ys[j+1], zs[j+1]), (x0, ys[j+1], zs[j+1])])
    # Tapas extremas
    faces.append([(x0, ys[j], zs[j]) for j in range(len(ys) - 1)])
    faces.append([(x1, ys[j], zs[j]) for j in reversed(range(len(ys) - 1))])
    cols = shade_faces(faces, base_hex)
    ax.add_collection3d(Poly3DCollection(faces, facecolors=cols, edgecolors=(0.12, 0.16, 0.22, 0.22), linewidths=0.25))


def setup_iso_ax(ax, xlim, ylim, zlim, elev=22, azim=-48, title='Vista isométrica 3D'):
    ax.set_xlim(*xlim); ax.set_ylim(*ylim); ax.set_zlim(*zlim)
    ax.set_box_aspect((xlim[1]-xlim[0], ylim[1]-ylim[0], zlim[1]-zlim[0]))
    ax.view_init(elev=elev, azim=azim)
    ax.set_axis_off()
    ax.set_title(title, fontsize=10, weight='bold', color='#102a43', pad=4)


# ==============================================================================
# 1. K2 — PASADOR INFERIOR CORTO DEL PIVOTE (Ø8 js6/f7 x 25.5 mm, sin DIN 471, AISI 1045)
# ==============================================================================
def draw_k2(ax_iso_out=None):
    fig = plt.figure(figsize=(15.5, 8.2))
    gs = fig.add_gridspec(2, 3, width_ratios=[1.55, 0.8, 1.15], height_ratios=[1.25, 0.95],
                          left=0.04, right=0.97, top=0.88, bottom=0.10, wspace=0.18, hspace=0.28)

    # Alzado principal: cabeza Ø12 (0..3), tramo fijo Ø8 js6 en F2 (3..15), muñón Ø8 f7 en BB0810DP4 (15..25.5)
    ax = fig.add_subplot(gs[0, 0])
    top = [(0, 5.5), (0.5, 6), (3, 6), (3, 4), (24.9, 4), (25.5, 3.4)]
    bot = [(x, -y) for (x, y) in reversed(top)]
    draw_solid_poly(ax, top + bot, C_STEEL_LIGHT)
    for xv, r in [(3, 4), (24.9, 4)]:
        ax.plot([xv, xv], [-r, r], color='#1a202c', lw=0.8, zorder=5)
    ax.plot([15.0, 15.0], [-4, 4], color='#2d3748', lw=0.7, ls='--', zorder=5)
    centerline(ax, -3, 0, 29, 0)

    hdim(ax, 0, 3, 9.5, '3', ext_y=6)
    hdim(ax, 3, 15.0, 9.5, '12 (Ø8 js6, F2)', ext_y=4)
    hdim(ax, 15.0, 25.5, 9.5, '10.5 (Ø8 f7, DP4)', ext_y=(4, 3.4))
    hdim(ax, 0, 25.5, 16.0, '25.5 ±0.1 total', ext_y=(6, 3.4))
    vdim(ax, -6, 6, -4.5, 'Ø12', ext_x=0, right=False)
    vdim(ax, -4, 4, 29.0, 'Ø8 js6/f7', ext_x=24.9, right=True)
    callout(ax, (9.0, -4.0), (8.0, -11.5), 'En F2 (Ø8 H7/js6)\n+ Loctite 638', fs=7.7, ha='center')
    callout(ax, (20.2, -4.0), (22.5, -11.5), 'En buje GGB\nBB0810DP4 (Ø8 f7)', fs=7.7, ha='center')
    callout(ax, (25.2, 3.7), (28.5, 11.5), 'Chaflán 0.6 × 45°\n(al ras −0.5 en K1)', fs=7.6, ha='left')
    ax.set_aspect('equal'); ax.set_xlim(-12, 41); ax.set_ylim(-16, 21); ax.axis('off')
    ax.set_title('Alzado (acotado ISO, sin ranura DIN 471)', fontsize=10, weight='bold', color='#102a43')

    # Vista lateral (extremo)
    ax2 = fig.add_subplot(gs[0, 1])
    ax2.add_patch(Circle((0, 0), 6, fc=C_STEEL_LIGHT, ec='#1a202c', lw=1.2))
    ax2.add_patch(Circle((0, 0), 4, fc='#dce3ec', ec='#1a202c', lw=1.0))
    centerline(ax2, -8, 0, 8, 0); centerline(ax2, 0, -8, 0, 8)
    vdim(ax2, -6, 6, 8.5, 'Ø12', ext_x=0)
    hdim(ax2, -4, 4, -9.0, 'Ø8 js6/f7', ext_y=0, above=False)
    ax2.set_aspect('equal'); ax2.set_xlim(-11, 16); ax2.set_ylim(-14, 12); ax2.axis('off')
    ax2.set_title('Vista de extremo', fontsize=10, weight='bold', color='#102a43')

    # Esquema de ajuste y montaje (P4) en lugar de ranura
    ax3 = fig.add_subplot(gs[1, 0:2])
    det = [(3.0, 4.0), (24.9, 4.0), (25.5, 3.4), (25.5, 2.0), (3.0, 2.0)]
    draw_hatched_poly(ax3, det, C_STEEL_LIGHT)
    ax3.add_patch(Rectangle((3.0, 4.0), 12.0, 1.8, fc='#4a7eb5', ec='#1a202c', lw=0.8, ls='--', alpha=0.35, zorder=5))
    ax3.text(9.0, 4.9, 'F2 cil. inf. (Ø8 H7, Loctite 638)', ha='center', va='center', fontsize=7.6, color='#102a43', weight='bold')
    ax3.add_patch(Rectangle((16.0, 4.0), 9.5, 1.3, fc=C_BRASS, ec='#8b5a00', lw=0.8, ls='--', alpha=0.45, zorder=5))
    ax3.text(20.75, 4.65, 'BB0810DP4', ha='center', va='center', fontsize=7.4, color='#744210', weight='bold')
    ax3.add_patch(Rectangle((15.0, 4.0), 1.0, 2.2, fc=C_BRASS, ec='#8b5a00', lw=0.8, ls='--', alpha=0.65, zorder=6))
    ax3.text(15.5, 6.7, 'brida 0.925', ha='center', va='bottom', fontsize=7.2, color='#744210')
    hdim(ax3, 3.0, 15.0, 7.6, 'Ø8 js6 (±0.0045) en F2', ext_y=5.8, fs=7.8, off=0.2)
    hdim(ax3, 15.0, 25.5, 7.6, 'Ø8 f7 (−0.013/−0.028) en DP4', ext_y=5.3, fs=7.8, off=0.2)
    ax3.set_aspect('equal'); ax3.set_xlim(1.0, 28.0); ax3.set_ylim(1.6, 9.2); ax3.axis('off')
    ax3.set_title('Detalle A — Zonas de ajuste en F2 (Loctite 638) y buje con brida BB0810DP4', fontsize=9.8, weight='bold', color='#102a43')

    # Vista 3D sombreada
    def render_3d(ax3d):
        prof = [(0, 0), (0, 5.5), (0.5, 6), (3, 6), (3, 4), (24.9, 4), (25.5, 3.4), (25.5, 0)]
        add_revolved_3d(ax3d, prof, C_STEEL, n_th=48)
        setup_iso_ax(ax3d, (-2, 28), (-9, 9), (-9, 9), elev=24, azim=-42, title='Vista isométrica 3D')

    ax3d = fig.add_subplot(gs[:, 2], projection='3d')
    render_3d(ax3d)
    if ax_iso_out is not None:
        render_3d(ax_iso_out)
        ax_iso_out.set_title('K2 · Pasador corto Ø8×25.5\n(AISI 1045 · 2 pzas)', fontsize=9.5, weight='bold', color='#102a43')

    title_block(fig, 'K2', 'Pasador inferior corto del pivote (sin anillo DIN 471)', 'Acero AISI 1045 rectificado', '2 piezas (izq. y der.)',
                'Acortado a 25.5 mm para liberar 18.5 mm en el centro del pivote (permite insertar y apretar el M5×8 DIN 7984 de K3). Inmovilizado en F2 por Ø8 H7/js6 + Loctite 638.\n'
                'Verificación (memoria_09 y 10): flexión combinada = 37.8 MPa (FS = 8.20); Lamé en F2 Ø14×Ø8 = 159.6 MPa (FS = 1.38); retención Loctite 638 = 4524 N (FS = 46).')
    fig.savefig('K2_pasador_inferior.png', dpi=160); plt.close(fig)


# ==============================================================================
# 2. K3 — EJE-BRIDA SUPERIOR ESCALONADO Ø10 f7 / Ø8 h6 x 31.9 mm (AISI 1045)
# ==============================================================================
def draw_k3(ax_iso_out=None):
    fig = plt.figure(figsize=(16.2, 8.8))
    gs = fig.add_gridspec(2, 3, width_ratios=[1.52, 0.95, 1.15], height_ratios=[1.12, 1.0],
                          left=0.04, right=0.97, top=0.88, bottom=0.10, wspace=0.22, hspace=0.26)

    # Semicorte axial: Ø8 h6 (0..9.7, chavetero 2x1.2x8 en 0.7..8.7, M5 prof. 9) -> escalón R0.4 -> Ø10 f7 (9.7..24.9) -> brida Ø24x7 (24.9..31.9, 4xM3 ciego prof. 5.5)
    ax = fig.add_subplot(gs[0, 0])
    # Parte superior cortada: rosca M5 r=2.1 en 0..9.0; chavetero x=0.7..8.7 fondo r=2.8; Ø8 en 0..9.7; Ø10 f7 en 9.7..24.9; brida 24.9..31.9; M3 ciego 26.4..31.9
    draw_hatched_poly(ax, [(0, 2.1), (0, 4.0), (0.7, 4.0), (0.7, 2.8), (8.7, 2.8), (8.7, 4.0), (9.5, 4.0),
                           (9.7, 4.2), (9.7, 5.0), (24.5, 5.0), (24.9, 5.4), (24.9, 5.75),
                           (26.4, 5.75), (26.4, 0), (10.5, 0), (9.0, 2.1)], C_STEEL_LIGHT)
    draw_hatched_poly(ax, [(24.9, 8.25), (24.9, 12.0), (31.4, 12.0), (31.9, 11.5), (31.9, 8.25), (26.4, 8.25), (26.4, 5.75)], C_STEEL_LIGHT)
    # Contorno Ø8 sobre el chavetero en trazos
    ax.plot([0.7, 8.7], [4.0, 4.0], color='#1a202c', lw=0.75, ls='--', zorder=6)
    # Rosca axial M5 (0..9.0)
    ax.plot([0, 9.0], [2.5, 2.5], color='#1a202c', lw=0.65, zorder=6)
    ax.plot([9.0, 9.0], [2.1, 2.5], color='#1a202c', lw=0.65, zorder=6)
    # Agujero roscado ciego M3 desde cara derecha (26.4..31.9)
    ax.add_patch(Rectangle((26.4, 5.75), 5.5, 2.5, fc='white', ec='#1a202c', lw=0.8, zorder=4))
    ax.plot([26.4, 31.9], [5.5, 5.5], color='#1a202c', lw=0.6, zorder=6)
    ax.plot([26.4, 31.9], [8.5, 8.5], color='#1a202c', lw=0.6, zorder=6)
    centerline(ax, 24.5, 7.0, 33.5, 7.0)

    # Media vista inferior exterior
    draw_solid_poly(ax, [(0, 0), (0, -3.5), (0.5, -4.0), (9.7, -4.0), (9.7, -5.0),
                         (24.9, -5.0), (24.9, -12.0), (31.4, -12.0), (31.9, -11.5), (31.9, 0)], '#dde4ec')
    ax.plot([9.7, 9.7], [-5.0, 0], color='#1a202c', lw=0.85, zorder=5)
    ax.plot([24.9, 24.9], [-5.0, 0], color='#1a202c', lw=0.85, zorder=5)
    centerline(ax, -3.5, 0, 35.5, 0)

    # Cotas
    hdim(ax, 0, 9.7, 14.5, '9.7 (Ø8 h6)', ext_y=4.0)
    hdim(ax, 9.7, 24.9, 14.5, '15.2 (Ø10 f7)', ext_y=5.0)
    hdim(ax, 24.9, 31.9, 14.5, '7.0', ext_y=12.0)
    hdim(ax, 0, 31.9, 20.5, '31.9 total', ext_y=(4.0, 12.0))
    vdim(ax, -4.0, 2.8, -5.0, '6.8\n(t1=1.2)', ext_x=0, right=False)
    vdim(ax, -12.0, 12.0, 36.0, 'Ø24.0', ext_x=31.9, right=True)
    callout(ax, (4.7, 2.8), (4.5, 9.8), 'Chav. 2×1.2×8', fs=7.4, ha='center')
    callout(ax, (4.5, 2.1), (-1.5, -14.8), 'Rosca axial M5 × 0.8\nprof. 9.0 mm', fs=7.4, ha='center')
    callout(ax, (29.0, 8.5), (32.0, -16.8), '4 × M3 rosca ciega prof. 5.5\ndesde arriba (ISO 7380)', fs=7.4, ha='center')
    callout(ax, (9.6, -4.5), (14.5, -11.0), 'Escalón Ø10→Ø8 (R0.4)\ntope axial en K1', fs=7.4, ha='center')
    ax.set_aspect('equal'); ax.set_xlim(-16, 48); ax.set_ylim(-22, 25); ax.axis('off')
    ax.set_title('Semicorte axial (escalón Ø10 f7 / Ø8 h6 + chavetero 2 × 1.2 × 8 mm)', fontsize=9.6, weight='bold', color='#102a43')

    # Vista inferior (sección Ø8 con chavetero 2 x 1.2 + anillo Ø10 escalón + brida Ø24)
    ax_d = fig.add_subplot(gs[1, 0])
    ax_d.add_patch(Circle((0, 0), 12, fc='#eef2f7', ec='#9aa5b1', lw=0.8, ls='--'))
    ax_d.add_patch(Circle((0, 0), 5.0, fc='#e2e8f0', ec='#4a5568', lw=0.8, ls='--'))
    a_k = math.asin(1.0 / 4.0)
    th = np.linspace(math.pi/2 + a_k, 5*math.pi/2 - a_k, 90)
    k_pts = list(zip(4*np.cos(th), 4*np.sin(th))) + [(1.0, 2.8), (-1.0, 2.8)]
    draw_solid_poly(ax_d, k_pts, C_STEEL_LIGHT)
    ax_d.add_patch(Rectangle((-1.0, 2.8), 2.0, 2.0, fc=C_BRASS, ec='#8b5a00', lw=0.8, ls='--', alpha=0.55, zorder=6))
    ax_d.add_patch(Circle((0, 0), 2.1, fc='white', ec='#1a202c', lw=1.0, zorder=5))
    ax_d.add_patch(Arc((0, 0), 5.0, 5.0, angle=0, theta1=30, theta2=310, color='#1a202c', lw=0.65, zorder=5))
    centerline(ax_d, -14, 0, 14, 0); centerline(ax_d, 0, -14, 0, 14)
    vdim(ax_d, -4.0, 2.8, 7.8, '6.8 ±0.05\n(t1 = 1.2)', ext_x=(0, 1.0))
    hdim(ax_d, -1.0, 1.0, 7.6, '2.0 N9', ext_y=4.8, fs=8.0)
    callout(ax_d, (0, -2.1), (-11.5, -10), 'M5 × 0.8', fs=7.8, ha='center')
    callout(ax_d, (-5.0, 0), (-13.5, 4.5), 'Escalón Ø10', fs=7.5, ha='center')
    callout(ax_d, (1.0, 4.3), (12.5, 8.8), 'Chaveta 2×2×8\nDIN 6885-A (ref.)', fs=7.5, ha='center')
    ax_d.set_aspect('equal'); ax_d.set_xlim(-21, 21); ax_d.set_ylim(-15, 14); ax_d.axis('off')
    ax_d.set_title('Vista inferior (muñón Ø8 h6 + escalón Ø10)', fontsize=9.8, weight='bold', color='#102a43')

    # Vista superior (brida Ø24 con 4 x M3 ciegos desde arriba)
    ax_top = fig.add_subplot(gs[:, 1])
    ax_top.add_patch(Circle((0, 0), 12, fc=C_STEEL_LIGHT, ec='#1a202c', lw=1.2))
    ax_top.add_patch(Circle((0, 0), 7.0, fc='none', ec=C_CL, lw=0.65, ls='-.'))
    ax_top.add_patch(Circle((0, 0), 5.0, fc='none', ec=C_HID, lw=0.75, ls='--'))
    for ang in (45, 135, 225, 315):
        xc, yc = 7*math.cos(math.radians(ang)), 7*math.sin(math.radians(ang))
        ax_top.add_patch(Circle((xc, yc), 1.25, fc='white', ec='#1a202c', lw=0.9, zorder=5))
        ax_top.add_patch(Arc((xc, yc), 3.0, 3.0, angle=0, theta1=30, theta2=310, color='#1a202c', lw=0.6, zorder=5))
    centerline(ax_top, -15, 0, 15, 0); centerline(ax_top, 0, -15, 0, 15)
    hdim(ax_top, -12, 12, 15.0, 'Ø24.0', ext_y=0)
    hdim(ax_top, -7, 7, -15.5, 'PCD Ø14 (r = 7*)', ext_y=0, above=False)
    callout(ax_top, (7*math.cos(math.radians(45)), 7*math.sin(math.radians(45))), (13, 10), '4 × M3 ciega\nprof. 5.5 mm', fs=8.0)
    ax_top.text(0, -21.5, '*Confirmar PCD exacto\nen el horn 25T físico', ha='center', fontsize=7.6, style='italic', color='#4a5568')
    ax_top.set_aspect('equal'); ax_top.set_xlim(-16, 24); ax_top.set_ylim(-24, 20); ax_top.axis('off')
    ax_top.set_title('Vista superior (cara de brida)', fontsize=9.8, weight='bold', color='#102a43')

    # Vista 3D sombreada con escalón Ø10/Ø8 + chaveta 2x2x8
    def render_3d(ax3d):
        ax3d.computed_zorder = False
        prof = [(0, 0), (0, 3.6), (0.4, 4.0), (9.7, 4.0), (9.7, 5.0), (24.5, 5.0),
                (24.9, 5.4), (24.9, 12.0), (31.4, 12.0), (31.9, 11.5), (31.9, 0)]
        add_revolved_3d(ax3d, prof, C_STEEL, n_th=48)
        kx0, kx1, ky0, ky1, kz0, kz1 = 0.7, 8.7, -1.0, 1.0, 2.8, 4.8
        kfaces = [
            [(kx0, ky0, kz1), (kx1, ky0, kz1), (kx1, ky1, kz1), (kx0, ky1, kz1)],
            [(kx0, ky0, kz0), (kx1, ky0, kz0), (kx1, ky0, kz1), (kx0, ky0, kz1)],
            [(kx0, ky1, kz0), (kx1, ky1, kz0), (kx1, ky1, kz1), (kx0, ky1, kz1)],
            [(kx0, ky0, kz0), (kx0, ky1, kz0), (kx0, ky1, kz1), (kx0, ky0, kz1)],
            [(kx1, ky0, kz0), (kx1, ky1, kz0), (kx1, ky1, kz1), (kx1, ky0, kz1)],
        ]
        ax3d.add_collection3d(Poly3DCollection(kfaces, facecolors=shade_faces(kfaces, C_BRASS),
                                               edgecolors='#5a3900', linewidths=0.6, zorder=9))
        for ang in (45, 135, 225, 315):
            yc, zc = 7*math.cos(math.radians(ang)), 7*math.sin(math.radians(ang))
            t = np.linspace(0, 2*math.pi, 24)
            pts = [(31.95, yc + 1.5*math.cos(a), zc + 1.5*math.sin(a)) for a in t]
            ax3d.add_collection3d(Poly3DCollection([pts], facecolors='#1e293b', edgecolors='#0f172a', linewidths=0.7, zorder=10))
        setup_iso_ax(ax3d, (-2, 34), (-14, 14), (-14, 14), elev=24, azim=-40, title='Vista isométrica 3D (escalón Ø10/Ø8 + chaveta)')

    ax3d = fig.add_subplot(gs[:, 2], projection='3d')
    render_3d(ax3d)
    if ax_iso_out is not None:
        render_3d(ax_iso_out)
        ax_iso_out.set_title('K3 · Eje-brida Ø10/Ø8 + chaveta 2×2\n(AISI 1045 · 1 pieza · 2 pzas)', fontsize=9.3, weight='bold', color='#102a43')

    title_block(fig, 'K3', 'Eje-brida superior escalonado Ø10 f7 / Ø8 h6 con chavetero 2 × 2 × 8 mm', 'Acero AISI 1045', '2 piezas (izq. y der.)',
                'El escalón Ø10→Ø8 apoya en la cara superior de K1 (apriete M5×8 DIN 7984 sin comprimir F2). Brida Ø24×7 roscada M3 desde arriba (4×M3×8 ISO 7380 dentro del paso Ø26 de K7).\n'
                'Verificación (memoria_10): escalón Ø8 = 63.0 MPa nom. (FS = 4.92) / 113.1 MPa con Kt (FS = 2.74); chaveta corte = 49.0 MPa (FS = 3.65); aplast. K1 = 97.9 MPa (FS = 2.25); asiento = 100.5 MPa (FS = 2.19).')
    fig.savefig('K3_eje_brida_superior.png', dpi=160); plt.close(fig)


# ==============================================================================
# 3. K5 — ESPIGA FIJA ESCALONADA Ø10/Ø14 x 67 mm + ROSCA TRASERA M5 (AISI 1045)
# ==============================================================================
def draw_k5(ax_iso_out=None):
    fig = plt.figure(figsize=(16, 8.2))
    gs = fig.add_gridspec(2, 3, width_ratios=[1.65, 0.75, 1.1], height_ratios=[1.25, 0.95],
                          left=0.04, right=0.97, top=0.88, bottom=0.10, wspace=0.18, hspace=0.28)

    # Alzado principal (x = 0 punta trasera con M5x10 -> x = 67 extremo roscado M10)
    ax = fig.add_subplot(gs[0, 0])
    top = [(0, 4.3), (0.7, 5.0), (20.0, 5.0), (20.0, 7.0), (29.0, 7.0), (29.0, 5.0), (66.0, 5.0), (67.0, 4.0)]
    bot = [(x, -y) for (x, y) in reversed(top)]
    draw_solid_poly(ax, top + bot, C_STEEL_LIGHT)
    for xv, r in [(20.0, 5.0), (29.0, 5.0), (55.0, 5.0), (66.0, 4.0)]:
        ax.plot([xv, xv], [-r, r], color='#1a202c', lw=0.85, zorder=5)
    # Rosca axial trasera M5 x 0.8 prof. 10 mm en x = 0..10 (líneas ocultas)
    for sg in (1, -1):
        ax.plot([0, 10.0], [sg*2.1, sg*2.1], color='#1a202c', lw=0.75, ls='--', zorder=5)
        ax.plot([0, 10.0], [sg*2.5, sg*2.5], color='#4a5568', lw=0.6, ls='--', zorder=5)
    ax.plot([10.0, 11.2], [2.1, 0], color='#1a202c', lw=0.7, ls='--', zorder=5)
    ax.plot([10.0, 11.2], [-2.1, 0], color='#1a202c', lw=0.7, ls='--', zorder=5)
    # Rosca M10 x 1.5 en x = 55..67 (líneas finas en raíz r = 4.1 mm)
    ax.plot([55.0, 66.2], [4.1, 4.1], color='#1a202c', lw=0.65, zorder=5)
    ax.plot([55.0, 66.2], [-4.1, -4.1], color='#1a202c', lw=0.65, zorder=5)
    for xr in np.arange(55.5, 66.0, 1.5):
        ax.plot([xr, xr + 0.5], [-4.9, 4.9], color='#667085', lw=0.35, alpha=0.55, zorder=4)
    centerline(ax, -4, 0, 71, 0)

    # Cotas
    hdim(ax, 0, 20, 11.0, '20 (en mangueta)', ext_y=5.0)
    hdim(ax, 20, 29, 11.0, '9', ext_y=7.0)
    hdim(ax, 29, 55, 11.0, '26 (2×NTN 6800)', ext_y=5.0)
    hdim(ax, 55, 67, 11.0, '12 (M10)', ext_y=(5.0, 4.0))
    hdim(ax, 0, 67, 17.5, '67.0 total', ext_y=(5.0, 4.0))
    vdim(ax, -5, 5, -5.0, 'Ø10 j6', ext_x=0, right=False)
    vdim(ax, -7, 7, 24.5, 'Ø14', ext_x=29.0, right=True, fs=8.2, off=6.5)
    callout(ax, (5.0, -2.5), (5.0, -20.5), 'Rosca trasera M5×0.8 prof. 10\n(retención K5 en K1 + arandela Ø16)', fs=7.4, ha='center')
    callout(ax, (42, -5.0), (42, -20.5), 'Muñón Ø10 g6 (2×NTN 6800-2RS)', fs=7.7, ha='center')
    callout(ax, (61, -5.0), (65, -13.0), 'Rosca M10 × 1.5\n(DIN 985 en −120)', fs=7.7, ha='center')
    callout(ax, (29.0, -5.2), (14, -11.5), 'Resalte Ø14 (NTN da,min=12)\nRadio R0.3 máx. (Detalle B)', fs=7.5, ha='center')
    ax.set_aspect('equal'); ax.set_xlim(-17, 78); ax.set_ylim(-25, 23); ax.axis('off')
    ax.set_title('Alzado (acotado ISO)', fontsize=10, weight='bold', color='#102a43')

    # Vista lateral (extremo roscado M10)
    ax2 = fig.add_subplot(gs[0, 1])
    ax2.add_patch(Circle((0, 0), 7.0, fc=C_STEEL_LIGHT, ec='#1a202c', lw=1.2))
    ax2.add_patch(Circle((0, 0), 5.0, fc='#dce3ec', ec='#1a202c', lw=1.0))
    ax2.add_patch(Arc((0, 0), 8.2, 8.2, angle=0, theta1=30, theta2=310, color='#1a202c', lw=0.7))
    centerline(ax2, -9.5, 0, 9.5, 0); centerline(ax2, 0, -9.5, 0, 9.5)
    vdim(ax2, -7, 7, 9.5, 'Ø14', ext_x=0)
    hdim(ax2, -5, 5, -10.5, 'M10', ext_y=0, above=False)
    ax2.set_aspect('equal'); ax2.set_xlim(-12, 17); ax2.set_ylim(-15, 13); ax2.axis('off')
    ax2.set_title('Vista extremo M10', fontsize=10, weight='bold', color='#102a43')

    # Detalle B del escalón Ø14 -> Ø10 + apoyo pista interior NTN 6800
    ax3 = fig.add_subplot(gs[1, 0:2])
    det = [(25.5, 7.0), (29.0, 7.0), (29.0, 5.3), (29.3, 5.0), (34.5, 5.0), (34.5, 3.0), (25.5, 3.0)]
    draw_hatched_poly(ax3, det, C_STEEL_LIGHT)
    ax3.add_patch(Rectangle((29.0, 5.0), 5.0, 2.2, fc=C_BEARING, ec='#1b4f72', lw=0.9, ls='--', alpha=0.35, zorder=6))
    ax3.text(31.5, 6.1, 'NTN 6800-2RS\n(aro int.)', ha='center', va='center', fontsize=7.8, color='#1b4f72', weight='bold')
    callout(ax3, (29.15, 5.15), (27.0, 8.0), 'Radio R0.3 máx.\n(NTN ra,max = 0.3 mm)', fs=8.0, ha='right')
    vdim(ax3, 5.0, 7.0, 24.5, '2.0\n(Ø14)', ext_x=25.5, right=False, fs=8.0, off=0.3)
    ax3.set_aspect('equal'); ax3.set_xlim(22.0, 36.5); ax3.set_ylim(2.7, 9.0); ax3.axis('off')
    ax3.set_title('Detalle B (escala 4:1) — Asiento del rodamiento interior NTN 6800-2RS', fontsize=10, weight='bold', color='#102a43')

    # Vista 3D sombreada
    def render_3d(ax3d):
        prof = [(0, 0), (0, 4.3), (0.7, 5.0), (20.0, 5.0), (20.0, 7.0), (29.0, 7.0), (29.0, 5.0),
                (55.0, 5.0), (55.0, 4.6), (66.0, 4.6), (67.0, 3.8), (67.0, 0)]
        add_revolved_3d(ax3d, prof, C_STEEL, n_th=48)
        setup_iso_ax(ax3d, (-2, 69), (-11, 11), (-11, 11), elev=22, azim=-44, title='Vista isométrica 3D')

    ax3d = fig.add_subplot(gs[:, 2], projection='3d')
    render_3d(ax3d)
    if ax_iso_out is not None:
        render_3d(ax_iso_out)
        ax_iso_out.set_title('K5 · Espiga fija Ø10/Ø14×67\n(AISI 1045 · 2 pzas)', fontsize=9.5, weight='bold', color='#102a43')

    title_block(fig, 'K5', 'Espiga fija escalonada de rueda delantera (no rotativa, retención M5 trasera)', 'Acero AISI 1045', '2 piezas (izq. y der.)',
                'Ajuste Ø10 H7/j6 + Loctite 638 en cilindro de mangueta soldada K1 (y = −73..−53 mm) + tornillo trasero M5×10 + arandela Ø16×1.5 mm contra carga lateral (FS = 139).\n'
                'Verificación (memoria_13, 29.0 kg): escalón Ø10 = 61.1 MPa (FS = 5.07); raíz Ø10 = 68.1 MPa (FS = 4.55); asiento 1018 = 10.4 MPa (FS = 21.1); Lamé H7/j6 = 127.5 MPa (FS = 1.73).')
    fig.savefig('K5_espiga_fija.png', dpi=160); plt.close(fig)


# ==============================================================================
# 4. K6 — CUBO-BRIDA DELANTERO COMPACTO (26 mm, 2 x NTN 6800-2RS, 6061-T6)
# ==============================================================================
def draw_k6(ax_iso_out=None):
    fig = plt.figure(figsize=(16.2, 8.8))
    gs = fig.add_gridspec(1, 3, width_ratios=[1.25, 1.15, 1.15],
                          left=0.04, right=0.97, top=0.87, bottom=0.11, wspace=0.18)

    # Corte axial A-A (eje horizontal X = 0 cara int. y=-82 -> X = 26 cara ext. y=-108)
    ax = fig.add_subplot(gs[0, 0])
    # Semisección superior (r >= 0) con agujero pasante Ø4.5 en r = 20 (x = 7..13)
    # Parte baja (de r = 8.25/9.5 hasta r = 17.75 en disco) y oreja superior (r = 22.25..28 en x = 7..13)
    poly_up_1 = [(0, 9.5), (5, 9.5), (5, 8.25), (21, 8.25), (21, 9.5), (26, 9.5),
                 (26, 12.5), (13, 12.5), (13, 17.75), (7, 17.75), (7, 12.5), (0, 12.5)]
    poly_up_2 = [(7, 22.25), (13, 22.25), (13, 28.0), (7, 28.0)]
    draw_hatched_poly(ax, poly_up_1, C_AL_LIGHT)
    draw_hatched_poly(ax, poly_up_2, C_AL_LIGHT)
    # Simétrico inferior
    draw_hatched_poly(ax, [(x, -y) for (x, y) in poly_up_1], C_AL_LIGHT)
    draw_hatched_poly(ax, [(x, -y) for (x, y) in poly_up_2], C_AL_LIGHT)
    # Líneas de paso de pernos M4 (r = ±20)
    for sg in (1, -1):
        ax.plot([7, 13], [sg*17.75, sg*17.75], color='#1a202c', lw=0.9, zorder=6)
        ax.plot([7, 13], [sg*22.25, sg*22.25], color='#1a202c', lw=0.9, zorder=6)
        centerline(ax, 4.5, sg*20, 15.5, sg*20)
    # Rodamientos NTN 6800-2RS en fantasma (x=0..5 y x=21..26, r=5..9.5)
    for x0 in (0, 21):
        for sg in (1, -1):
            ax.add_patch(Rectangle((x0, sg*5.0 if sg > 0 else -9.5), 5.0, 4.5,
                                   fc=C_BEARING, ec='#1b4f72', lw=0.75, ls='--', alpha=0.28, zorder=2))
    centerline(ax, -4, 0, 31, 0)

    # Cotas
    hdim(ax, 0, 7, 32.5, '7', ext_y=(12.5, 28))
    hdim(ax, 7, 13, 32.5, '6', ext_y=28)
    hdim(ax, 13, 26, 32.5, '13', ext_y=(28, 12.5))
    hdim(ax, 0, 26, 39.0, '26.0 total', ext_y=12.5)
    hdim(ax, 5, 21, -33.0, '16 (hombro)', ext_y=-8.25, above=False)
    hdim(ax, 2.5, 23.5, -39.5, '21.0 (entre centros 6800)', ext_y=-9.5, above=False)
    vdim(ax, -28, 28, -6.5, 'Ø56.0', ext_x=7, right=False)
    vdim(ax, -12.5, 12.5, 31.0, 'Ø25 g6', ext_x=26)
    vdim(ax, -9.5, 9.5, 39.5, 'Ø19 H7', ext_x=26)
    callout(ax, (13, 8.25), (30, -21), 'Hombro int. Ø16.5\n(NTN Da,max = 17)\npared barril = 3.0 mm', fs=7.7)
    callout(ax, (2.5, 7.2), (-5, -24), '2 × NTN 6800-2RS\n(10×19×5, ref.)', fs=7.7, ha='center')
    ax.set_aspect('equal'); ax.set_xlim(-17, 50); ax.set_ylim(-45, 45); ax.axis('off')
    ax.set_title('Corte axial A–A', fontsize=10, weight='bold', color='#102a43')

    # Vista frontal (cara de la brida)
    ax2 = fig.add_subplot(gs[0, 1])
    ax2.add_patch(Circle((0, 0), 28, fc=C_AL_LIGHT, ec='#1a202c', lw=1.2))
    ax2.add_patch(Circle((0, 0), 12.5, fc='#a8d6c5', ec='#1a202c', lw=1.0))
    ax2.add_patch(Circle((0, 0), 9.5, fc='#eef6f3', ec='#1a202c', lw=1.0))
    ax2.add_patch(Circle((0, 0), 8.25, fc='white', ec='#1a202c', lw=0.9))
    ax2.add_patch(Circle((0, 0), 20.0, fc='none', ec=C_CL, lw=0.65, ls='-.'))
    for ang in (0, 90, 180, 270):
        xc, yc = 20*math.cos(math.radians(ang)), 20*math.sin(math.radians(ang))
        ax2.add_patch(Circle((xc, yc), 2.25, fc='white', ec='#1a202c', lw=0.9, zorder=5))
        centerline(ax2, xc-3.8, yc, xc+3.8, yc); centerline(ax2, xc, yc-3.8, xc, yc+3.8)
    centerline(ax2, -32, 0, 32, 0); centerline(ax2, 0, -32, 0, 32)
    hdim(ax2, -20, 20, 33.5, 'PCD Ø40.0', ext_y=0)
    hdim(ax2, -28, 28, -34.5, 'Ø56.0', ext_y=0, above=False)
    callout(ax2, (20, 0), (26, 22), '4 × Ø4.5 pasantes\na 90° (M4 al núcleo)', fs=7.8)
    ax2.set_aspect('equal'); ax2.set_xlim(-35, 45); ax2.set_ylim(-41, 41); ax2.axis('off')
    ax2.set_title('Vista frontal (cara de la brida)', fontsize=10, weight='bold', color='#102a43')

    # Vista 3D sombreada en CORTE 3/4 (270°) para ver interior y hombro Ø16.5!
    def render_3d(ax3d):
        prof = [(0, 9.5), (5, 9.5), (5, 8.25), (21, 8.25), (21, 9.5), (26, 9.5),
                (26, 12.5), (13, 12.5), (13, 28.0), (7, 28.0), (7, 12.5), (0, 12.5), (0, 9.5)]
        add_revolved_3d(ax3d, prof, C_AL, theta0=math.radians(20), theta1=math.radians(290),
                        n_th=44, cut_cap_hex='#2c7a62')
        setup_iso_ax(ax3d, (-4, 30), (-30, 30), (-30, 30), elev=24, azim=-40, title='Isométrica 3D (corte 3/4)')

    ax3d = fig.add_subplot(gs[0, 2], projection='3d')
    render_3d(ax3d)
    if ax_iso_out is not None:
        render_3d(ax_iso_out)
        ax_iso_out.set_title('K6 · Cubo-brida delantero (26 mm)\n(6061-T6 · corte 3/4 · 2 pzas)', fontsize=9.5, weight='bold', color='#102a43')

    title_block(fig, 'K6', 'Cubo-brida delantero compacto para 2 × NTN 6800-2RS', 'Aluminio 6061-T6 torneado', '2 piezas (izq. y der.)',
                'El barril Ø25 g6 atraviesa el núcleo de 10 mm de la rueda Ø200×40 y aloja 2 rodamientos NTN 6800-2RS (10×19×5) separados 21 mm entre centros (s0 = 3.36 comb. lateral, L10h > 3.34M h).\n'
                'Tuerca DIN 985 M10 + arandela quedan enrasadas en y = −120 mm. Fijación al núcleo de la rueda con 4 × M4 en PCD 40.')
    fig.savefig('K6_cubo_brida_delantero.png', dpi=160); plt.close(fig)


# ==============================================================================
# 5. K6b — CASQUILLO SEPARADOR INTERNO (Ø10.2 x Ø13 x 16 mm)
# ==============================================================================
def draw_k6b(ax_iso_out=None):
    fig = plt.figure(figsize=(15.5, 7.6))
    gs = fig.add_gridspec(1, 3, width_ratios=[1.2, 0.9, 1.1],
                          left=0.04, right=0.97, top=0.86, bottom=0.12, wspace=0.20)

    # Corte axial + esquema de apilamiento
    ax = fig.add_subplot(gs[0, 0])
    # Casquillo achurado (x = 5..21, r = 5.1..6.5)
    draw_hatched_poly(ax, [(5, 5.1), (21, 5.1), (21, 6.5), (5, 6.5)], C_BRASS_LIGHT)
    draw_hatched_poly(ax, [(5, -6.5), (21, -6.5), (21, -5.1), (5, -5.1)], C_BRASS_LIGHT)
    # Pistas interiores de los dos 6800-2RS en fantasma (x=0..5 y x=21..26)
    for x0 in (0, 21):
        for sg in (1, -1):
            ax.add_patch(Rectangle((x0, 5.0 if sg > 0 else -9.5), 5.0, 4.5,
                                   fc=C_BEARING, ec='#1b4f72', lw=0.8, ls='--', alpha=0.25, zorder=2))
    centerline(ax, -3, 0, 29, 0)
    hdim(ax, 5, 21, 11.5, '16.00 ±0.05', ext_y=6.5)
    vdim(ax, -5.1, 5.1, -3.5, 'Ø10.2', ext_x=5, right=False)
    vdim(ax, -6.5, 6.5, 29.0, 'Ø13.0', ext_x=21)
    callout(ax, (2.5, -7.2), (13, -13.5), 'Apoya exclusivamente en las pistas interiores\nde los 2 × NTN 6800-2RS (sin tocar el sello)', fs=7.9, ha='center')
    ax.set_aspect('equal'); ax.set_xlim(-11, 37); ax.set_ylim(-17, 16); ax.axis('off')
    ax.set_title('Corte axial (con rodamientos de referencia)', fontsize=10, weight='bold', color='#102a43')

    # Vista frontal
    ax2 = fig.add_subplot(gs[0, 1])
    ax2.add_patch(Circle((0, 0), 6.5, fc=C_BRASS_LIGHT, ec='#1a202c', lw=1.2))
    ax2.add_patch(Circle((0, 0), 5.1, fc='white', ec='#1a202c', lw=1.1))
    centerline(ax2, -9, 0, 9, 0); centerline(ax2, 0, -9, 0, 9)
    hdim(ax2, -6.5, 6.5, 9.0, 'Ø13.0', ext_y=0)
    hdim(ax2, -5.1, 5.1, -9.2, 'Ø10.2', ext_y=0, above=False)
    ax2.set_aspect('equal'); ax2.set_xlim(-11, 11); ax2.set_ylim(-13, 13); ax2.axis('off')
    ax2.set_title('Vista frontal', fontsize=10, weight='bold', color='#102a43')

    # Vista 3D en corte 3/4
    def render_3d(ax3d):
        prof = [(0, 5.1), (16, 5.1), (16, 6.5), (0, 6.5), (0, 5.1)]
        add_revolved_3d(ax3d, prof, C_BRASS, theta0=math.radians(20), theta1=math.radians(290),
                        n_th=40, cut_cap_hex='#a8771e')
        setup_iso_ax(ax3d, (-2, 18), (-8.5, 8.5), (-8.5, 8.5), elev=24, azim=-40, title='Isométrica 3D (corte 3/4)')

    ax3d = fig.add_subplot(gs[0, 2], projection='3d')
    render_3d(ax3d)
    if ax_iso_out is not None:
        render_3d(ax_iso_out)
        ax_iso_out.set_title('K6b · Casquillo separador 16 mm\n(Acero/6061 · 2 pzas)', fontsize=9.5, weight='bold', color='#102a43')

    title_block(fig, 'K6b', 'Casquillo separador interno del cubo-brida delantero', 'Acero AISI 1045 o Aluminio 6061-T6 (tubo torneado)', '2 piezas (izq. y der.)',
                'Mantiene la distancia de 16.00 mm (igual al hombro interior del cubo-brida) entre los aros interiores de ambos NTN 6800-2RS,\n'
                'permitiendo apretar la tuerca DIN 985 M10 contra el resalte Ø14 de la espiga fija sin inducir precarga axial dañina en las bolas.')
    fig.savefig('K6b_casquillo_separador.png', dpi=160); plt.close(fig)


# ==============================================================================
# 6. K7 — PLACA DE MONTAJE DEL SERVOMOTOR RDS3225 (54 x 32 x 3 mm, 6061-T6)
# ==============================================================================
def draw_k7(ax_iso_out=None):
    fig = plt.figure(figsize=(15.8, 8.2))
    gs = fig.add_gridspec(2, 2, width_ratios=[1.35, 1.05], height_ratios=[1.3, 0.65],
                          left=0.05, right=0.97, top=0.87, bottom=0.11, wspace=0.16, hspace=0.28)

    # Planta principal (origen en centro del agujero Ø26; x = -32..+22, y = -16..+16)
    ax = fig.add_subplot(gs[0, 0])
    # Contorno exterior con esquinas redondeadas R3
    ax.add_patch(FancyBboxPatch((-32, -16), 54, 32, boxstyle='round,pad=0,rounding_size=3.0',
                                fc=C_AL_LIGHT, ec='#1a202c', lw=1.25, zorder=3))
    # Agujero central Ø26 para paso libre del horn 25T
    ax.add_patch(Circle((0, 0), 13.0, fc='white', ec='#1a202c', lw=1.1, zorder=4))
    # 2 x Ø4.5 a x = ±17 para separadores M4
    for xs in (-17, 17):
        ax.add_patch(Circle((xs, 0), 2.25, fc='white', ec='#1a202c', lw=1.0, zorder=5))
        centerline(ax, xs, -5, xs, 5)
    # 2 x Ø3 H7 para pasadores guía DIN 6325 Ø3 h6 x 18 en (-18, +6) y (+18, -6) (coordenada v en dibujo arriba -> +6/-6)
    for xd, yd in ((-18, 6), (18, -6)):
        ax.add_patch(Circle((xd, yd), 1.50, fc='#e2e8f0', ec='#102a43', lw=1.0, zorder=5))
        centerline(ax, xd - 3, yd, xd + 3, yd); centerline(ax, xd, yd - 3, xd, yd + 3)
    # Contorno del cuerpo del RDS3225 (40 x 20) en línea fantasma
    ax.add_patch(Rectangle((-30, -10), 40, 20, fc='#d9534f', ec='#9b2c2c', lw=0.9, ls='--', alpha=0.16, zorder=4))
    ax.text(-28.5, -8.5, 'RDS3225 (40×20, ref.)', fontsize=7.5, color='#9b2c2c', weight='bold', zorder=6)
    centerline(ax, -36, 0, 26, 0); centerline(ax, 0, -20, 0, 20)

    # Cotas
    hdim(ax, -32, 22, 22.5, '54.0', ext_y=16)
    hdim(ax, -17, 17, -21.5, '34.0 (separadores M4)', ext_y=0, above=False)
    hdim(ax, 0, 22, 18.0, '22.0', ext_y=16, fs=8.0)
    vdim(ax, -16, 16, 27.0, '32.0', ext_x=22)
    callout(ax, (9.2, 9.2), (25, 13.5), 'Ø26.0 pasante\n(aloja 4×M3×8 ISO 7380)', fs=7.7)
    callout(ax, (18, -6), (25, -9.5), '2 × Ø3 H7 pasadores guía\n(−18, +6) y (+18, −6)', fs=7.5)
    callout(ax, (-17, -2.25), (-31, -23.5), '2 × Ø4.5 avellanados 90° × Ø9\n(M4 × 8 ISO 10642 a separadores M4 × 12)', fs=7.6, ha='center')
    callout(ax, (21.2, -15.2), (25, -16.5), '4 × R3', fs=7.6)
    ax.set_aspect('equal'); ax.set_xlim(-40, 44); ax.set_ylim(-29, 28); ax.axis('off')
    ax.set_title('Vista en planta (con envolvente del servo RDS3225)', fontsize=10, weight='bold', color='#102a43')

    # Corte A-A (espesor 3 mm)
    ax2 = fig.add_subplot(gs[1, 0])
    # 4 tramos sólidos achurados entre x=-32..-19.25, -14.75..-13, +13..+14.75, +19.25..+22
    for x0, x1 in [(-32, -19.25), (-14.75, -13.0), (13.0, 14.75), (19.25, 22.0)]:
        draw_hatched_poly(ax2, [(x0, 0), (x1, 0), (x1, 3.0), (x0, 3.0)], C_AL_LIGHT)
    ax2.plot([-32, 22], [0, 0], color='#1a202c', lw=0.8)
    ax2.plot([-32, 22], [3, 3], color='#1a202c', lw=0.8)
    for xc in (-17, 0, 17):
        centerline(ax2, xc, -2.5, xc, 5.5)
    vdim(ax2, 0, 3.0, 26.0, 'e = 3.0 mm', ext_x=22, fs=8.3)
    hdim(ax2, -13, 13, 6.2, 'Ø26.0', ext_y=3.0, fs=8.2)
    ax2.set_aspect('equal'); ax2.set_xlim(-40, 44); ax2.set_ylim(-4.5, 11.5); ax2.axis('off')
    ax2.set_title('Corte longitudinal A–A (espesor 3 mm)', fontsize=10, weight='bold', color='#102a43')

    # Vista 3D sombreada de la placa con agujeros reales (zorder explícito)
    def render_3d(ax3d):
        ax3d.computed_zorder = False
        x0, x1, y0, y1, z0, z1 = -32, 22, -16, 16, 0, 3.0
        # Paredes laterales visibles + cara superior
        side_faces = [
            [(x0, y0, z0), (x1, y0, z0), (x1, y0, z1), (x0, y0, z1)],
            [(x1, y0, z0), (x1, y1, z0), (x1, y1, z1), (x1, y0, z1)],
            [(x0, y1, z0), (x1, y1, z0), (x1, y1, z1), (x0, y1, z1)],
            [(x0, y0, z0), (x0, y1, z0), (x0, y1, z1), (x0, y0, z1)],
        ]
        top_face = [[(x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)]]
        ax3d.add_collection3d(Poly3DCollection(side_faces, facecolors=shade_faces(side_faces, C_AL),
                                               edgecolors='#1a202c', linewidths=0.6, zorder=1))
        ax3d.add_collection3d(Poly3DCollection(top_face, facecolors=shade_faces(top_face, C_AL),
                                               edgecolors='#1a202c', linewidths=0.7, zorder=2))
        # Agujeros Ø26, 2×Ø4.5 y 2×Ø3 H7 bien visibles con pared interna sombreada (efecto profundidad 3 mm)
        for cx, cy, r in [(0, 0, 13.0), (-17, 0, 2.25), (17, 0, 2.25), (-18, 6, 1.50), (18, -6, 1.50)]:
            t = np.linspace(0, 2*math.pi, 48)
            # Fondo blanco (pasante)
            hole_top = [(cx + r*math.cos(a), cy + r*math.sin(a), z1) for a in t]
            ax3d.add_collection3d(Poly3DCollection([hole_top], facecolors='#ffffff', edgecolors='#1a202c',
                                                   linewidths=0.9, zorder=4))
            # Pared trasera visible dentro del agujero (arco superior izquierdo para azim=-48)
            a_arc = np.linspace(math.radians(35), math.radians(225), 28)
            inner = []
            for j in range(len(a_arc) - 1):
                a0, a1 = a_arc[j], a_arc[j+1]
                inner.append([(cx+r*math.cos(a0), cy+r*math.sin(a0), z0), (cx+r*math.cos(a0), cy+r*math.sin(a0), z1),
                              (cx+r*math.cos(a1), cy+r*math.sin(a1), z1), (cx+r*math.cos(a1), cy+r*math.sin(a1), z0)])
            ax3d.add_collection3d(Poly3DCollection(inner, facecolors='#2c6e58', edgecolors='none', zorder=5))
            # Contorno superior del agujero
            ax3d.plot([cx + r*math.cos(a) for a in t], [cy + r*math.sin(a) for a in t], [z1]*len(t),
                      color='#1a202c', lw=0.85, zorder=6)
        setup_iso_ax(ax3d, (-36, 26), (-22, 22), (-10, 16), elev=32, azim=-48, title='Vista isométrica 3D')

    ax3d = fig.add_subplot(gs[:, 1], projection='3d')
    render_3d(ax3d)
    if ax_iso_out is not None:
        render_3d(ax_iso_out)
        ax_iso_out.set_title('K7 · Placa del servo 54×32×3\n(6061-T6 · 2 pzas)', fontsize=9.5, weight='bold', color='#102a43')

    title_block(fig, 'K7', 'Placa de montaje del servomotor RDS3225 (con pasadores guía Ø3 H7)', 'Chapa Aluminio 6061-T6, e = 3 mm', '2 piezas (izq. y der.)',
                'Sobre 2 separadores M4×12 macho-hembra con 2 × M4×8 ISO 10642 a ras (el izquierdo queda bajo el servo); centrada con 2 pasadores DIN 6325 Ø3 h6 × 18.\n'
                'El horn queda bajo K7, dentro del Ø26, fijado a K3 con 4 × M3×8 ISO 7380. Ver SERVO_DETALLE.png y SERVO_EXPLOSIONADO.png.\n'
                'PENDIENTE: fijación del cuerpo del RDS3225 a K7 (la ficha no tiene orejas ni acota agujeros de la carcasa); se define junto con el rediseño de K7.')
    fig.savefig('K7_placa_servo.png', dpi=160); plt.close(fig)


# ==============================================================================
# 7. LÁMINA RESUMEN 3D DE LAS 6 PIEZAS (reemplaza K2_K7_piezas.png)
# ==============================================================================
def generar_todo():
    fig_sum = plt.figure(figsize=(16, 10.5))
    fig_sum.suptitle('Catálogo 3D de piezas mecanizadas del pivote y cubo delantero (K2 – K7)\n'
                     'Planos individuales detallados: K2_pasador_inferior · K3_eje_brida_superior · K5_espiga_fija · '
                     'K6_cubo_brida_delantero · K6b_casquillo_separador · K7_placa_servo',
                     fontsize=11.5, weight='bold', color='#102a43', y=0.97)
    gs = fig_sum.add_gridspec(2, 3, left=0.03, right=0.97, top=0.88, bottom=0.06, wspace=0.08, hspace=0.18)

    ax_k2 = fig_sum.add_subplot(gs[0, 0], projection='3d')
    ax_k3 = fig_sum.add_subplot(gs[0, 1], projection='3d')
    ax_k5 = fig_sum.add_subplot(gs[0, 2], projection='3d')
    ax_k6 = fig_sum.add_subplot(gs[1, 0], projection='3d')
    ax_k6b = fig_sum.add_subplot(gs[1, 1], projection='3d')
    ax_k7 = fig_sum.add_subplot(gs[1, 2], projection='3d')

    draw_k2(ax_k2)
    draw_k3(ax_k3)
    draw_k5(ax_k5)
    draw_k6(ax_k6)
    draw_k6b(ax_k6b)
    draw_k7(ax_k7)

    # Pies técnicos breves bajo cada miniatura 3D
    pies = [
        (0.18, 0.49, 'Ø8 js6/f7 × 25.5 · Loctite 638 · sin DIN 471 · FS = 8.20'),
        (0.50, 0.49, 'Ø10 f7 / Ø8 h6 / Ø24×7 · chaveta 2×2×8 · FS_Kt = 2.74'),
        (0.82, 0.49, 'Ø10 j6/g6 / resalte Ø14 / rosca M5 · FS = 4.57'),
        (0.18, 0.025, 'Ø56×6 / barril Ø25 g6 · 2×NTN 6800 (sep. 21) · s0 = 3.36'),
        (0.50, 0.025, 'Ø10.2 × Ø13 × 16 mm · entre pistas interiores 6800-2RS'),
        (0.82, 0.025, '54 × 32 × 3 mm · paso Ø26 · 2×Ø4.5 avellanados · 2×Ø3 H7 guía'),
    ]
    for x, y, txt in pies:
        fig_sum.text(x, y, txt, ha='center', fontsize=8.3, color='#334e68',
                     bbox=dict(boxstyle='round,pad=0.25', fc='#f7fafc', ec='#cbd5e0', lw=0.6))

    fig_sum.savefig('K2_K7_piezas.png', dpi=160)
    plt.close(fig_sum)
    print('K2-K7 detallados ok')


if __name__ == '__main__':
    generar_todo()
