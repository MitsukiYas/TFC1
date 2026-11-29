# Planos de las dos piezas estándar del acople del servo (lista de piezas de SERVO_DETALLE.png):
#   PASADOR_DIN6325.png   pieza 13: pasador guía DIN 6325 Ø3 × 18 (2 por lado)
#   SEPARADOR_M4.png      pieza 14: separador hexagonal M4 × 12 macho-hembra (2 por lado, PROPUESTA)
# Cada plano: vista principal acotada, vista de extremo, vista 3D y detalle de montaje.
# Medidas del diseño: pasador Ø3 × 18 (3 mm en el puente de F2, 12 libres, 3 en K7); separador entre caras 7,
# cuerpo 12, macho M4 × 6. SUPOSICIÓN: rosca hembra M4 de 6 mm de profundidad (confirmar con el proveedor).
import os
import math
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Circle, RegularPolygon, FancyBboxPatch
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

os.chdir(os.path.dirname(os.path.abspath(__file__)))
INK = '#102a43'; C_ST = '#8a96a3'; C_BR = '#c9a227'; C_F2 = '#4a7eb5'; C_K7 = '#8e6fc1'; C_SCR = '#4a5568'
LIGHT = np.array([0.45, -0.55, 0.70]); LIGHT /= np.linalg.norm(LIGHT)


def poly(ax, pts, fc, a=0.85, ls='-', lw=0.9, z=2, ec='#1a202c', hatch=None):
    ax.add_patch(Polygon(pts, closed=True, fc=fc if ls == '-' else 'none', ec=ec, lw=lw,
                         alpha=a if ls == '-' else 1.0, ls=ls, zorder=z, hatch=hatch))


def rect(ax, x0, x1, y0, y1, fc, **k):
    poly(ax, [(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fc, **k)


def hdim(ax, x0, x1, y, t, fs=8.5, below=False):
    ax.annotate('', xy=(x0, y), xytext=(x1, y), arrowprops=dict(arrowstyle='<->', lw=0.7, color='#1a202c',
                                                               shrinkA=0, shrinkB=0))
    ax.text((x0 + x1) / 2, y + (-0.25 if below else 0.2), t, ha='center', va='top' if below else 'bottom',
            fontsize=fs, color=INK)


def vdim(ax, y0, y1, x, t, fs=8.5, left=True):
    ax.annotate('', xy=(x, y0), xytext=(x, y1), arrowprops=dict(arrowstyle='<->', lw=0.7, color='#1a202c',
                                                               shrinkA=0, shrinkB=0))
    ax.text(x + (-0.25 if left else 0.25), (y0 + y1) / 2, t, ha='right' if left else 'left', va='center',
            fontsize=fs, color=INK)


def ext(ax, pts):
    for (x0, y0, x1, y1) in pts:
        ax.plot([x0, x1], [y0, y1], color='#9fb3c8', lw=0.5, zorder=1)


def note(ax, xy, xyt, t, fs=8.0, ha='left'):
    ax.annotate(t, xy=xy, xytext=xyt, fontsize=fs, color=INK, ha=ha, va='center',
                bbox=dict(boxstyle='round,pad=0.25', fc='white', ec='#bcccdc', lw=0.6),
                arrowprops=dict(arrowstyle='->', color='#334e68', lw=0.7), zorder=10)


def shade(faces, hexc, amb=0.42):
    base = np.array([int(hexc[i:i + 2], 16) / 255 for i in (1, 3, 5)])
    out = []
    for f in faces:
        p0, p1, p2 = (np.asarray(f[i], float) for i in range(3))
        n = np.cross(p1 - p0, p2 - p0); ln = np.linalg.norm(n)
        n = n / ln if ln > 1e-12 else n
        out.append(tuple(np.clip(base * (amb + (1 - amb) * abs(n @ LIGHT)), 0, 1)) + (1.0,))
    return out


def mesh(ax, faces, c):
    pc = Poly3DCollection(faces, facecolors=shade(faces, c), edgecolors=(0.1, 0.15, 0.2, 0.12), linewidths=0.25)
    ax.add_collection3d(pc)


def revolve(prof, n=48):   # prof: [(z, r)], eje z
    th = np.linspace(0, 2 * math.pi, n + 1)
    f = []
    for i in range(len(prof) - 1):
        (z0, r0), (z1, r1) = prof[i], prof[i + 1]
        for j in range(n):
            a, b = th[j], th[j + 1]
            f.append([(r0 * math.cos(a), r0 * math.sin(a), z0), (r0 * math.cos(b), r0 * math.sin(b), z0),
                      (r1 * math.cos(b), r1 * math.sin(b), z1), (r1 * math.cos(a), r1 * math.sin(a), z1)])
    return f


def hex_prism(s, z0, z1):
    R = s / math.sqrt(3)
    v = [(R * math.cos(math.radians(30 + 60 * k)), R * math.sin(math.radians(30 + 60 * k))) for k in range(6)]
    f = [[(x, y, z0) for x, y in v], [(x, y, z1) for x, y in v]]
    for k in range(6):
        (xa, ya), (xb, yb) = v[k], v[(k + 1) % 6]
        f.append([(xa, ya, z0), (xb, yb, z0), (xb, yb, z1), (xa, ya, z1)])
    return f


def setup3d(ax, lim):
    ax.set_xlim(-lim, lim); ax.set_ylim(-lim, lim); ax.set_zlim(*lim if isinstance(lim, tuple) else (0, 2 * lim))
    ax.set_box_aspect((1, 1, 1)); ax.view_init(elev=22, azim=-55); ax.axis('off')


def cajetin(fig, code, nombre, mat, cant, notas):
    fig.text(0.02, 0.965, f'{code}  |  {nombre}', fontsize=15, weight='bold', color=INK)
    fig.text(0.02, 0.935, f'Material: {mat}   ·   Cantidad: {cant}   ·   Unidades: mm', fontsize=10, color='#334e68')
    fig.patches.append(FancyBboxPatch((0.015, 0.012), 0.97, 0.085, boxstyle='round,pad=0.004', transform=fig.transFigure,
                                      fc='#f5f8fb', ec='#c8d4e0', lw=0.8))
    fig.text(0.025, 0.088, notas, fontsize=8.6, color=INK, va='top', linespacing=1.45)


# ========================= 1. PASADOR GUÍA DIN 6325 Ø3 × 18 =========================
fig = plt.figure(figsize=(16, 9.5))
cajetin(fig, 'Pieza 13', 'Pasador guía cilíndrico DIN 6325 Ø3 × 18 (posiciona K7 sobre el puente de F2)',
        'acero templado y rectificado (comercial)', '2 por lado (4 en total)',
        'Pieza comercial según DIN 6325: un extremo achaflanado (entrada) y el otro abombado; la forma exacta de los extremos la fija la norma.\n'
        'Se inserta a presión por el extremo achaflanado en el Ø3 H7 del puente de F2 (3 mm) y entra 3 mm en el Ø3 H7 de K7, a ras de su cara superior.\n'
        'Tolerancia del diámetro: el diseño indica h6; la norma DIN 6325 lo fabrica en m6. Confirmar con el proveedor y ajustar los agujeros (H7) si se quiere K7 desmontable.')

a = fig.add_axes([0.03, 0.42, 0.50, 0.46])
L, d, c = 18.0, 3.0, 0.4
pin = [(0, -d / 2 + c), (c, -d / 2), (L - 0.6, -d / 2)]
pin += [(L - 0.6 + 0.6 * math.sin(t), -d / 2 * math.cos(t)) for t in np.linspace(0, math.pi / 2, 8)][1:]
pin += [(L - 0.6 + 0.6 * math.sin(t), d / 2 * math.cos(t)) for t in np.linspace(math.pi / 2, 0, 8)][1:]
pin += [(c, d / 2), (0, d / 2 - c)]
poly(a, pin, C_ST, a=0.9)
a.plot([-1, L + 1], [0, 0], '-.', color='#c53030', lw=0.6)
hdim(a, 0, L, 3.2, '18'); ext(a, [(0, d / 2 - c, 0, 3.4), (L, 0.3, L, 3.4)])
vdim(a, -d / 2, d / 2, -1.6, 'Ø3 h6\n(m6 en DIN 6325)', fs=8.2)
ext(a, [(-1.8, -d / 2, c, -d / 2), (-1.8, d / 2, c, d / 2)])
for (x0, x1, t, y) in [(0, 3, '3 en el puente de F2', -3.0), (3, 15, '12 libres', -3.0), (15, 18, '3 en K7', -3.0)]:
    hdim(a, x0, x1, y, t, fs=7.8, below=True)
note(a, (0.2, -1.2), (-2.5, -5.2), 'Extremo achaflanado\n(entra primero en F2)', fs=7.8)
note(a, (17.9, 0.9), (16.0, 5.5), 'Extremo abombado', fs=7.8)
a.set_aspect('equal'); a.set_xlim(-6, 22); a.set_ylim(-7, 7); a.axis('off')
a.set_title('Vista lateral', fontsize=11, weight='bold', color=INK)

b = fig.add_axes([0.53, 0.50, 0.14, 0.32])
b.add_patch(Circle((0, 0), 1.5, fc=C_ST, ec='k', lw=0.9, alpha=0.9))
b.add_patch(Circle((0, 0), 1.1, fc='none', ec='k', lw=0.6, ls='--'))
hdim(b, -1.5, 1.5, 2.0, 'Ø3'); b.plot([-2.2, 2.2], [0, 0], '-.', color='#c53030', lw=0.5); b.plot([0, 0], [-2.2, 2.2], '-.', color='#c53030', lw=0.5)
b.set_aspect('equal'); b.set_xlim(-3, 3); b.set_ylim(-3, 3.5); b.axis('off')
b.set_title('Vista de extremo', fontsize=10, weight='bold', color=INK)

c3 = fig.add_axes([0.70, 0.44, 0.28, 0.46], projection='3d')
prof = [(0, 0), (0, 1.1), (0.4, 1.5), (17.4, 1.5)] + [(17.4 + 0.6 * math.sin(t), 1.5 * math.cos(t)) for t in np.linspace(0, math.pi / 2, 7)][1:]
mesh(c3, revolve(prof), C_ST)
c3.set_xlim(-6, 6); c3.set_ylim(-6, 6); c3.set_zlim(0, 18.5); c3.set_box_aspect((1, 1, 1.6)); c3.view_init(22, -55); c3.axis('off')
c3.set_title('Vista 3D', fontsize=10, weight='bold', color=INK)

m = fig.add_axes([0.18, 0.11, 0.64, 0.30])
# Montaje (corte por el pasador): puente de F2 (4 mm), K7 (3 mm) a 12 mm, pasador vertical
rect(m, -10, 10, 0, 4, C_F2, a=0.55, hatch='///'); rect(m, -10, 10, 16, 19, C_K7, a=0.45, hatch='\\\\\\')
rect(m, -1.5, 1.5, 1, 19, C_ST, a=0.95, z=4)
rect(m, -1.5, 1.5, 0, 1, 'white', a=1, z=4, lw=0.6)
m.text(10.6, 2, 'Puente de F2 (4 mm), Ø3 H7', fontsize=8, va='center', color=INK)
m.text(10.6, 17.5, 'Placa K7 (3 mm), Ø3 H7', fontsize=8, va='center', color=INK)
m.text(10.6, 10, '12 mm libres: el pasador centra K7\nmientras los separadores la sostienen', fontsize=8, va='center', color='#486581')
vdim(m, 1, 4, -12, '3'); vdim(m, 4, 16, -12, '12'); vdim(m, 16, 19, -12, '3')
vdim(m, 1, 19, -17, '18')
m.set_aspect('equal'); m.set_xlim(-22, 34); m.set_ylim(-1, 20.5); m.axis('off')
m.set_title('Montaje (corte por el eje del pasador)', fontsize=10, weight='bold', color=INK)
plt.savefig('PASADOR_DIN6325.png', dpi=150); plt.close()

# ========================= 2. SEPARADOR HEXAGONAL M4 × 12 MACHO-HEMBRA =========================
fig = plt.figure(figsize=(16, 9.5))
cajetin(fig, 'Pieza 14', 'Separador hexagonal M4 × 12 macho-hembra (sostiene K7 sobre el puente de F2) · PROPUESTA',
        'acero cincado o latón niquelado (comercial)', '2 por lado (4 en total)',
        'Pieza comercial. Cuerpo hexagonal de 7 mm entre caras y 12 mm de largo; espiga roscada macho M4 × 6 y rosca hembra M4 en el otro extremo.\n'
        'El macho se rosca en el M4 pasante del puente de F2 (4 mm) y sobresale 2 mm por debajo; K7 apoya en la cara superior y se fija con un M4 × 8 ISO 10642\n'
        'avellanado, que entra 5 mm en la rosca hembra. SUPOSICIÓN: rosca hembra de 6 mm de profundidad; confirmar con el proveedor.')

a = fig.add_axes([0.03, 0.42, 0.50, 0.46])
AF = 7.0; AC = AF / math.cos(math.radians(30))
# vista lateral mostrando dos caras (ancho = entre aristas 8.08)
rect(a, 0, 12, -AC / 2, AC / 2, C_ST, a=0.9)
a.plot([0, 12], [-AC / 4, -AC / 4], color='k', lw=0.6); a.plot([0, 12], [AC / 4, AC / 4], color='k', lw=0.6)
# chaflanes de las caras
for x in (0, 12):
    a.plot([x, x], [-AC / 2, AC / 2], color='k', lw=0.9)
# espiga macho M4 x 6 (izquierda)
rect(a, -6, 0, -2.0, 2.0, '#a9b4bf', a=0.95)
for xx in np.arange(-5.6, 0, 0.7):
    a.plot([xx, xx + 0.35], [-2.0, 2.0], color='#5f6b77', lw=0.4)
a.plot([-6, 0], [-1.68, -1.68], color='k', lw=0.4, ls='--'); a.plot([-6, 0], [1.68, 1.68], color='k', lw=0.4, ls='--')
# rosca hembra (derecha), oculta
a.plot([6, 12], [-2.0, -2.0], color='k', lw=0.6, ls='--'); a.plot([6, 12], [2.0, 2.0], color='k', lw=0.6, ls='--')
a.plot([6, 12], [-1.68, -1.68], color='k', lw=0.4, ls=':'); a.plot([6, 12], [1.68, 1.68], color='k', lw=0.4, ls=':')
a.plot([6, 6], [-1.68, 1.68], color='k', lw=0.6, ls='--')
a.plot([-7, 13.5], [0, 0], '-.', color='#c53030', lw=0.6)
hdim(a, 0, 12, AC / 2 + 1.3, '12'); ext(a, [(0, AC / 2, 0, AC / 2 + 1.5), (12, AC / 2, 12, AC / 2 + 1.5)])
hdim(a, -6, 0, AC / 2 + 1.3, '6'); ext(a, [(-6, 2.0, -6, AC / 2 + 1.5)])
hdim(a, 6, 12, -AC / 2 - 1.4, 'rosca hembra 6*', fs=8, below=True); ext(a, [(6, -1.7, 6, -AC / 2 - 1.6), (12, -AC / 2, 12, -AC / 2 - 1.6)])
vdim(a, -AC / 2, AC / 2, 14.5, '8.08\n(entre aristas)', left=False, fs=8)
ext(a, [(12, -AC / 2, 14.7, -AC / 2), (12, AC / 2, 14.7, AC / 2)])
note(a, (-3, -2.0), (-9, -6.5), 'Espiga M4 × 0.7 macho', fs=8)
note(a, (9, 1.9), (8.5, 7.8), 'Rosca hembra M4 × 0.7', fs=8)
a.set_aspect('equal'); a.set_xlim(-11, 21); a.set_ylim(-9, 9.5); a.axis('off')
a.set_title('Vista lateral (rosca hembra en trazos)', fontsize=11, weight='bold', color=INK)

b = fig.add_axes([0.53, 0.48, 0.16, 0.36])
b.add_patch(RegularPolygon((0, 0), 6, radius=AC / 2, orientation=0, fc=C_ST, ec='k', lw=0.9, alpha=0.9))
b.add_patch(Circle((0, 0), 2.0, fc='white', ec='k', lw=0.8)); b.add_patch(Circle((0, 0), 1.68, fc='none', ec='k', lw=0.5, ls=':'))
hdim(b, -AF / 2, AF / 2, -AC / 2 - 0.8, '7 entre caras', fs=8, below=True)
b.plot([-AF / 2, -AF / 2], [-AC / 2 - 0.9, -1.0], color='#9fb3c8', lw=0.5); b.plot([AF / 2, AF / 2], [-AC / 2 - 0.9, -1.0], color='#9fb3c8', lw=0.5)
b.text(0, AC / 2 + 0.5, 'M4 hembra', ha='center', fontsize=8, color=INK)
b.set_aspect('equal'); b.set_xlim(-6, 6); b.set_ylim(-7.5, 6); b.axis('off')
b.set_title('Vista desde el extremo hembra', fontsize=10, weight='bold', color=INK)

c3 = fig.add_axes([0.70, 0.44, 0.28, 0.46], projection='3d')
mesh(c3, hex_prism(AF, 0, 12), C_ST)
mesh(c3, revolve([(-6, 0), (-6, 1.7), (-5.7, 2.0), (0, 2.0)]), '#a9b4bf')
c3.set_xlim(-9, 9); c3.set_ylim(-9, 9); c3.set_zlim(-6, 13); c3.set_box_aspect((1, 1, 1.05)); c3.view_init(24, -55); c3.axis('off')
c3.set_title('Vista 3D', fontsize=10, weight='bold', color=INK)

m = fig.add_axes([0.14, 0.11, 0.72, 0.30])
rect(m, -12, 12, 0, 4, C_F2, a=0.55, hatch='///')
rect(m, -12, 12, 16, 19, C_K7, a=0.45, hatch='\\\\\\')
rect(m, -AC / 2, AC / 2, 4, 16, C_ST, a=0.9, z=4)
rect(m, -2, 2, -2, 4, '#a9b4bf', a=0.95, z=4)
rect(m, -2, 2, 10, 16, 'white', a=1, z=4.5, ls='--', lw=0.6)
# tornillo avellanado M4 x 8: cabeza en K7 (cono 16.52..19), caña hasta 11
poly(m, [(-4.48, 19), (4.48, 19), (2, 16.52), (-2, 16.52)], C_SCR, a=0.95, z=5)
rect(m, -2, 2, 11, 16.52, C_SCR, a=0.95, z=5)
m.text(12.6, 2, 'Puente de F2 (4 mm), M4 pasante', fontsize=8, va='center', color=INK)
m.text(12.6, 17.5, 'K7 (3 mm), Ø4.5 avellanado 90° × Ø9', fontsize=8, va='center', color=INK)
m.text(12.6, 11.5, 'M4 × 8 ISO 10642: 5 mm de rosca\nen el separador, cabeza a ras de K7', fontsize=8, va='center', color='#486581')
m.text(12.6, -1.2, 'La espiga sobresale 2 mm bajo el puente', fontsize=8, va='center', color='#486581')
vdim(m, 4, 16, -14, '12'); vdim(m, -2, 4, -14, '6'); vdim(m, 11, 16, 7, '5', left=False)
m.set_aspect('equal'); m.set_xlim(-20, 40); m.set_ylim(-3.5, 20.5); m.axis('off')
m.set_title('Montaje (corte por el eje del separador)', fontsize=10, weight='bold', color=INK)
plt.savefig('SEPARADOR_M4.png', dpi=150); plt.close()
print('PASADOR_DIN6325.png y SEPARADOR_M4.png generados')
