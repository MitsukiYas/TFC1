# Detalle acotado del eje del pivote delantero y del acople del servo RDS3225 (lado izquierdo; el derecho es simétrico).
# Genera:
#   SERVO_DETALLE.png      corte por el eje del pivote con todas las piezas numeradas y acotadas + lista de piezas + vista superior
#   SERVO_EXPLOSIONADO.png explosionado a lo largo del eje del pivote con la secuencia de montaje
# Coordenadas locales del pivote (mismas de generar_pivote.py):
#   u: a lo largo del eje del pivote (hacia arriba), u = 0 en el centro del cilindro inferior de F2.
#   v: dirección longitudinal del robot (x) en el plano del corte; el eje del pivote está en v = 0.
# Medidas: planos de F2, K1, K2, K3, K7 (generar_piezas.py, generar_pivote.py, generar_k2_k7_detallados.py),
# memoria_13 y la ficha del RDS3225 (cuerpo 40 x 20 x 40.5 mm, sin orejas de montaje).
# SUPOSICIÓN: horn 25T de disco Ø24 x 3 mm con 4 agujeros Ø3.2 en PCD 14 (medidas del plano anterior; medir el horn real).
# PROPUESTA: separadores M4 x 12 macho-hembra (rosca macho de 6 mm en el M4 roscado del puente de F2) y K7 fijada con 2 x M4 x 8.
# PENDIENTE: fijación del cuerpo del servo a K7 (la ficha no acota agujeros de la carcasa); el usuario la define junto con K7.
import os
import math
import textwrap
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Circle, FancyBboxPatch

os.chdir(os.path.dirname(os.path.abspath(__file__)))

C_K1 = '#2b937a'; C_F2 = '#4a7eb5'; C_ST = '#5a6672'; C_DP4 = '#2d6ea8'; C_FL = '#e8b04b'
C_KEY = '#f6ad55'; C_SCR = '#4a5568'; C_WSH = '#a0aec0'; C_HORN = '#9a9a9a'; C_K7 = '#8e6fc1'
C_SRV = '#d9534f'; C_SPC = '#c9c9c9'; C_PIN = '#e2e8f0'; INK = '#102a43'


def rect(ax, v0, v1, u0, u1, fc, a=0.85, ls='-', lw=0.8, z=2, ec='#1a202c', hatch=None):
    ax.add_patch(Polygon([(v0, u0), (v1, u0), (v1, u1), (v0, u1)], closed=True,
                         fc=fc if ls == '-' else 'none', ec=ec, lw=lw, alpha=a if ls == '-' else 1.0,
                         ls=ls, zorder=z, hatch=hatch))


def balloon(ax, xy, xyt, n, fs=7.6):
    ax.annotate('', xy=xy, xytext=xyt, arrowprops=dict(arrowstyle='-', color='#334e68', lw=0.6), zorder=20)
    ax.add_patch(Circle(xyt, 2.6, fc='white', ec=INK, lw=0.8, zorder=21))
    ax.text(xyt[0], xyt[1], str(n), ha='center', va='center', fontsize=fs, weight='bold', color=INK, zorder=22)
    ax.plot(*xy, 'o', ms=2.0, color='#334e68', zorder=20)


def vdim(ax, u0, u1, x, txt, fs=6.9, side='l', ext=None):
    ax.annotate('', xy=(x, u0), xytext=(x, u1), arrowprops=dict(arrowstyle='<->', lw=0.6, color='#1a202c',
                                                                shrinkA=0, shrinkB=0))
    if side == 'l':
        ax.text(x - 0.8, (u0 + u1) / 2, txt, ha='right', va='center', fontsize=fs, color=INK)
    else:
        ax.text(x + 0.8, (u0 + u1) / 2, txt, ha='left', va='center', fontsize=fs, color=INK)
    if ext is not None:
        for uu, xe in zip((u0, u1), ext):
            ax.plot([xe, x], [uu, uu], color='#9fb3c8', lw=0.4, zorder=1)


def hdim(ax, v0, v1, u, txt, fs=6.9, below=False):
    ax.annotate('', xy=(v0, u), xytext=(v1, u), arrowprops=dict(arrowstyle='<->', lw=0.6, color='#1a202c',
                                                               shrinkA=0, shrinkB=0))
    ax.text((v0 + v1) / 2, u + (-1.0 if below else 0.8), txt, ha='center', va='top' if below else 'bottom',
            fontsize=fs, color=INK)


# ------------------------------------------------------------------------------------------------
# Piezas en coordenadas locales (v, u). Cada pieza: lista de rectángulos (v0, v1, u0, u1, color, estilo)
# ------------------------------------------------------------------------------------------------
def k2(du=0):      # pasador corto K2: cabeza Ø12 x 3 + caña Ø8 x 22.5 (L = 25.5)
    return [(-6, 6, -9 + du, -6 + du, C_ST, '-'), (-4, 4, -6 + du, 16.5 + du, C_ST, '-')]


def f2_low(du=0):  # cilindro inferior de F2: Ø14 x Ø8 H7 x 12 (se dibuja hueco)
    return [(-7, -4, -6 + du, 6 + du, C_F2, '-'), (4, 7, -6 + du, 6 + du, C_F2, '-')]


def dp4_08(du=0):  # BB0810DP4: brida Ø15 x 1 (u 6..7), cuerpo Ø10 x Ø8 (u 7..15.5)
    return [(-7.5, 7.5, 6 + du, 7 + du, C_FL, '-'), (-5, -4, 7 + du, 15.5 + du, C_DP4, '-'),
            (4, 5, 7 + du, 15.5 + du, C_DP4, '-')]


def k1_low(du=0):  # cilindro inferior de K1: Ø16 x Ø10 H7 x 10 (u 7..17)
    return [(-8, -5, 7 + du, 17 + du, C_K1, '-'), (5, 8, 7 + du, 17 + du, C_K1, '-')]


def k1_up(du=0):   # cilindro superior de K1: Ø16 x Ø8 H7 x 10 con chavetero 2 x 1.0 (u 35..45)
    return [(-8, -4, 35 + du, 45 + du, C_K1, '-'), (4, 8, 35 + du, 45 + du, C_K1, '-')]


def m5(du=0):      # M5 x 8 DIN 7984 (cabeza Ø8.5 x 3.5) bajo la arandela Ø10 x 1
    return [(-4.25, 4.25, 30.5 + du, 34 + du, C_SCR, '-'), (-2.5, 2.5, 34 + du, 42 + du, C_SCR, '--')]


def washer(du=0):
    return [(-5, 5, 34 + du, 35 + du, C_WSH, '-')]


def key(du=0):     # chaveta DIN 6885-A 2 x 2 x 8 (u 36..44), alojada en K3 (t1 1.2) y en K1 (t2 1.0)
    return [(2.8, 4.8, 36 + du, 44 + du, C_KEY, '-')]


def k3(du=0):      # K3: Ø8 h6 (u 35.3..45) -> Ø10 f7 (45..60.2) -> brida Ø24 x 7 (60.2..67.2); L = 31.9
    return [(-4, 4, 35.3 + du, 45 + du, C_ST, '-'), (-5, 5, 45 + du, 60.2 + du, C_ST, '-'),
            (-12, 12, 60.2 + du, 67.2 + du, C_ST, '-')]


def dp4_10(du=0):  # BB1012DP4: brida Ø18 x 1 (u 45.2..46.2), cuerpo Ø12 x Ø10 (46.2..57.2)
    return [(-9, 9, 45.2 + du, 46.2 + du, C_FL, '-'), (-6, -5, 46.2 + du, 57.2 + du, C_DP4, '-'),
            (5, 6, 46.2 + du, 57.2 + du, C_DP4, '-')]


def f2_up(du=0):   # cilindro superior de F2 Ø18 x Ø12 H7 x 12 (46.2..58.2) + puente 44 x 18 x 4 (54.2..58.2)
    return [(-9, -6, 46.2 + du, 58.2 + du, C_F2, '-'), (6, 9, 46.2 + du, 58.2 + du, C_F2, '-'),
            (-22, -9, 54.2 + du, 58.2 + du, '#356699', '-'), (9, 22, 54.2 + du, 58.2 + du, '#356699', '-')]


def pins(du=0):    # 2 pasadores DIN 6325 Ø3 h6 x 18 (u 55.2..73.2), proyectados en v = ±18
    return [(-19.5, -16.5, 55.2 + du, 73.2 + du, C_PIN, '-'), (16.5, 19.5, 55.2 + du, 73.2 + du, C_PIN, '-')]


def spacers(du=0): # 2 separadores hex. M4 x 12 macho-hembra (cuerpo 58.2..70.2, macho 52.2..58.2) en v = ±17
    return [(-20.5, -13.5, 58.2 + du, 70.2 + du, C_SPC, '-'), (-19, -15, 52.2 + du, 58.2 + du, C_SPC, '--'),
            (13.5, 20.5, 58.2 + du, 70.2 + du, C_SPC, '-'), (15, 19, 52.2 + du, 58.2 + du, C_SPC, '--')]


def horn(du=0):    # horn 25T: disco Ø24 x 3 (67.2..70.2) [SUPOSICIÓN]
    return [(-12, 12, 67.2 + du, 70.2 + du, C_HORN, '-')]


def m3(du=0):      # 4 x M3 x 8 ISO 7380: cabeza Ø5.7 x 1.65 (70.2..71.85), caña hasta 62.2 (proyectadas 2 en v = ±5)
    out = []
    for vx in (-5, 5):
        out += [(vx - 2.85, vx + 2.85, 70.2 + du, 71.85 + du, C_SCR, '-'), (vx - 1.5, vx + 1.5, 62.2 + du, 70.2 + du, C_SCR, '--')]
    return out


def k7(du=0):      # placa K7 54 x 32 x 3 (70.2..73.2), agujero central Ø26; ocupa v = -32..22
    return [(-32, -13, 70.2 + du, 73.2 + du, C_K7, '-'), (13, 22, 70.2 + du, 73.2 + du, C_K7, '-')]


def m4(du=0):      # 2 x M4 x 8 ISO 10642 avellanados (cabeza Ø8.96 x 2.48) a ras de la cara superior de K7, en v = ±17
    return [(-21.5, -12.5, 70.7 + du, 73.2 + du, C_SCR, '-'), (12.5, 21.5, 70.7 + du, 73.2 + du, C_SCR, '-')]


def servo(du=0):   # RDS3225 40 x 20 x 40.5; salida a 10 mm de un extremo -> cuerpo v = -30..10 (u 73.2..113.7)
    return [(-30, 10, 73.2 + du, 113.7 + du, C_SRV, '-')]


def draw(ax, parts, a=0.85, z=3):
    for (v0, v1, u0, u1, c, ls) in parts:
        rect(ax, v0, v1, u0, u1, c, a=a if ls == '-' else 1.0, ls=ls, lw=0.8 if ls == '-' else 0.6, z=z)


# Lista de piezas: n, nombre, cantidad por lado, material o norma, medidas, unión y montaje
PIEZAS = [
    (1, 'Pasador inferior K2', '1', 'AISI 1045',
     'Ø8 js6 × 22.5 + cabeza Ø12 × 3; L = 25.5', 'Ø8 H7/js6 + Loctite 638 en el cilindro inferior de F2; gira en el buje 3'),
    (2, 'Cilindro inferior de F2', '—', 'AISI 1018 (soldado)', 'Ø14 × Ø8 H7 × 12', 'Parte del soporte soldado F2'),
    (3, 'Buje con brida BB0810DP4', '1', 'GGB DP4', 'Ø8 × Ø10 × 9.5; brida Ø15 × 1', 'A presión en el cilindro 4; brida entre 2 y 4'),
    (4, 'Cilindro inferior de K1', '—', 'AISI 1018 (soldado)', 'Ø16 × Ø10 H7 × 10', 'Parte de la mangueta soldada K1'),
    (5, 'Cilindro superior de K1', '—', 'AISI 1018 (soldado)', 'Ø16 × Ø8 H7 × 10; chavetero 2 × 1.0', 'Parte de K1; recibe la chaveta 8'),
    (6, 'Tornillo M5 × 8 DIN 7984', '1', 'A2-70', 'Cabeza baja Ø8.5 × 3.5', 'Desde abajo en la rosca M5 de K3 (prof. 9); aprieta K1 entre 7 y el escalón de 9'),
    (7, 'Arandela Ø10', '1', 'Acero', 'Ø5.3 × Ø10 × 1', 'Bajo la cabeza de 6, contra la cara inferior de 5'),
    (8, 'Chaveta DIN 6885-A', '1', 'C45K', '2 × 2 × 8 (l_ef = 6)', 'En K3 (t1 = 1.2) y en K1 (t2 = 1.0); pasa el par de 9 a K1'),
    (9, 'Eje-brida superior K3', '1', 'AISI 1045',
     'Ø8 h6 × 9.7 → Ø10 f7 × 15.2 → brida Ø24 × 7; L = 31.9', 'Escalón R0.4 apoyado en 5; Ø10 gira en 10; 4 × M3 ciegos prof. 5.5 en PCD 14'),
    (10, 'Buje con brida BB1012DP4', '1', 'GGB DP4', 'Ø10 × Ø12 × 12; brida Ø18 × 0.925', 'A presión en 11; la brida recibe el empuje vertical de K1'),
    (11, 'Cilindro superior de F2', '—', 'AISI 1018 (soldado)', 'Ø18 × Ø12 H7 × 12', 'Parte de F2; caras de apoyo a 40.20 ± 0.05 de 2'),
    (12, 'Puente del servo (en F2)', '—', 'AISI 1018 (soldado)', '44 × 18 × 4', '2 × M4 roscados en v = ±17; 2 × Ø3 H7 en (−18, +6) y (+18, −6)'),
    (13, 'Pasador guía DIN 6325', '2', 'Acero templado', 'Ø3 h6 × 18', '3 mm en 12, 12 mm libres, 3 mm en 18 (a ras)'),
    (14, 'Separador hexagonal M4', '2', 'Acero o latón', 'M4 macho-hembra, cuerpo 12, entre caras 7, macho 6', 'PROPUESTA: macho en el M4 de 12; sostiene 18'),
    (15, 'Horn metálico 25T', '1', 'Aluminio (del servo)', 'Disco Ø24 × 3; 4 × Ø3.2 en PCD 14 (SUPOSICIÓN)', 'Estriado 25T en la salida del servo'),
    (16, 'Tornillo M3 × 8 ISO 7380', '4', 'A2-70', 'Cabeza alomada Ø5.7 × 1.65', 'Desde arriba, dentro del Ø26 de 18: une 15 a la brida de 9'),
    (17, 'Tornillo avellanado M4 × 8 ISO 10642', '2', 'A2-70', 'Cabeza Ø8.96 × 2.48 (avellanado 90° en K7)', 'PROPUESTA: une 18 a la rosca hembra de 14, a ras para no tocar el servo'),
    (18, 'Placa del servo K7', '1', '6061-T6', '54 × 32 × 3; Ø26 central; 2 × Ø4.5 avellanados 90° × Ø9 en ±17; 2 × Ø3 H7; 4 × R3',
     'Centrada por 13 y apoyada en 14'),
    (19, 'Servomotor RDS3225', '1', 'Comercial', 'Cuerpo 40 × 20 × 40.5; salida a 10 de un extremo',
     'PENDIENTE: fijación del cuerpo a 18 (la ficha no acota agujeros de la carcasa)'),
]


def tabla(ax, x0, y0, filas, anchos, fs=6.7, lh=2.45):
    cols = ['N.º', 'Pieza', 'Cant.', 'Material / norma', 'Medidas [mm]', 'Unión y montaje']
    wraps = [4, 22, 5, 15, 30, 44]
    x = x0
    xs = []
    for w in anchos:
        xs.append(x); x += w
    y = y0
    for i, c in enumerate(cols):
        ax.text(xs[i] + 0.8, y, c, fontsize=fs + 0.3, weight='bold', color=INK, va='top')
    y -= lh * 1.25
    ax.plot([x0, x], [y + lh * 0.55, y + lh * 0.55], color=INK, lw=0.7)
    for k, f in enumerate(filas):
        celdas = [str(f[0])] + list(f[1:])
        lines = [textwrap.wrap(c, wraps[i]) or [''] for i, c in enumerate(celdas)]
        nl = max(len(l) for l in lines)
        if k % 2 == 0:
            ax.add_patch(Polygon([(x0, y + lh * 0.55), (x, y + lh * 0.55), (x, y - lh * (nl - 0.45)),
                                  (x0, y - lh * (nl - 0.45))], closed=True, fc='#f0f4f8', ec='none', zorder=0))
        for i, l in enumerate(lines):
            for j, t in enumerate(l):
                ax.text(xs[i] + 0.8, y - j * lh, t, fontsize=fs, color=INK, va='top',
                        weight='bold' if i == 0 else 'normal')
        y -= lh * nl + lh * 0.1
    return y


# ================================== 1. SERVO_DETALLE.png ==================================
fig = plt.figure(figsize=(21, 14.5))
ax = fig.add_axes([0.0, 0.18, 0.49, 0.76])
TODAS = [k2(), f2_low(), dp4_08(), k1_low(), k1_up(), m5(), washer(), key(), k3(), dp4_10(), f2_up(),
         pins(), spacers(), horn(), m3(), k7(), m4(), servo()]
for p in TODAS:
    draw(ax, p)
# Brazos de K1 y F2 fuera del plano del corte (referencia)
for (u0, u1, c, t) in ((9, 15, C_K1, 'brazo inferior de K1'), (37, 43, C_K1, 'brazo superior de K1'),
                       (-3, 3, C_F2, 'brazo inferior de F2'), (49.2, 55.2, C_F2, 'brazo superior de F2')):
    rect(ax, 22.5, 30, u0, u1, c, a=0.25, z=1)
ax.text(31, 6, 'Brazos de K1 y F2:\nsalen hacia el poste,\nfuera del plano del corte', fontsize=6.6, color='#486581', va='center')
ax.plot([0, 0], [-16, 120], 'k-.', lw=0.7, zorder=1)
ax.text(0.8, 118, 'Eje del pivote (inclinado 15.1° en el robot)', fontsize=7.0, color=INK)
ax.text(-10, 93.5, 'RDS3225\n40 × 20 × 40.5\n(bloque, según ficha)', ha='center', va='center', fontsize=7.4, weight='bold', color='#742a2a')

# Globos
for n, xy, xyt in [(1, (-5, -7.5), (-44, -7.5)), (2, (-6, 0), (-44, 0)), (3, (-4.5, 11), (-44, 11.5)),
                   (4, (-7, 15), (-44, 18)), (5, (-7, 40), (-44, 39)), (6, (-3, 31.5), (-44, 31)),
                   (7, (-4, 34.5), (-44, 25)), (8, (3.8, 40), (31, 41)), (9, (-4.5, 52), (-44, 47)),
                   (10, (5.5, 51), (31, 50)), (11, (7.5, 48), (31, 57.5)), (12, (15, 56.2), (31, 64)),
                   (13, (18, 64), (36, 70.5)), (14, (-17, 64), (-44, 56)), (15, (-9, 68.7), (-44, 64)),
                   (16, (5, 71), (31, 77)), (17, (17, 75.5), (31, 83.5)), (18, (-25, 71.7), (-44, 72)),
                   (19, (-25, 100), (-44, 100))]:
    balloon(ax, xy, xyt, n)

# Cotas axiales (cadena izquierda, desde la cabeza de K2)
X1 = -60
for (u0, u1, t) in [(-9, -6, '3'), (-6, 6, '12'), (6, 7, '1'), (7, 17, '10'), (35, 45, '10'), (45, 46.2, '1.2'),
                    (46.2, 58.2, '12'), (58.2, 60.2, '2.0'), (60.2, 67.2, '7'), (67.2, 70.2, '3*'), (70.2, 73.2, '3'),
                    (73.2, 113.7, '40.5')]:
    vdim(ax, u0, u1, X1, t, fs=6.6)
vdim(ax, 6, 46.2, -104, '40.20 ± 0.05\n(F2)', fs=6.6, ext=(-7, -9))
vdim(ax, 7, 45, -72, '38.00 ± 0.05\n(K1)', fs=6.6, ext=(-8, -8))
X3 = -90
vdim(ax, -9, 16.5, X3, '25.5\n(K2)', fs=6.6, ext=(-6, -4))
vdim(ax, 35.3, 67.2, X3, '31.9\n(K3)', fs=6.6, ext=(-4, -12))
vdim(ax, 54.2, 58.2, 42, '4 (puente)', fs=6.6, side='r', ext=(22, 22))
vdim(ax, 58.2, 70.2, 50, '12 (separador)', fs=6.6, side='r', ext=(20.5, 20.5))
vdim(ax, 55.2, 73.2, 66, '18 (pasador)', fs=6.6, side='r', ext=(19.5, 19.5))
# Cotas transversales
hdim(ax, -12, 12, 64.0, 'Ø24 (brida K3)', fs=6.3, below=True)
hdim(ax, -32, 22, 116.5, '54 (K7)', fs=6.6)
hdim(ax, -30, 10, 79.5, '40 (servo)', fs=6.5)
hdim(ax, 0, 10, 109.5, '10 (salida)', fs=6.3)
hdim(ax, -17, 17, -14.5, '34 (separadores M4)', fs=6.6, below=True)
hdim(ax, -22, 22, -20.5, '44 (puente de F2)', fs=6.6, below=True)
ax.text(-115, -27, '* SUPOSICIÓN: horn Ø24 × 3 mm (medida del plano anterior; medir el horn real).\n'
        'Holguras: brida de K3 a 2.0 mm sobre F2; cabezas M3 a 1.35 mm bajo el servo; holgura axial del pivote 0.35 mm nominal\n'
        '[0.10, 0.60] en el peor caso. Pasadores 13 y separadores 14 se dibujan proyectados sobre el plano del corte.',
        fontsize=6.9, color=INK, va='top')
ax.set_aspect('equal'); ax.set_xlim(-118, 84); ax.set_ylim(-37, 122); ax.axis('off')
ax.set_title('Corte por el eje del pivote delantero izquierdo y acople del servo', fontsize=11, weight='bold', color=INK)

# Vista superior (desde el servo hacia abajo)
b = fig.add_axes([0.47, 0.02, 0.21, 0.30])
rect(b, -22, 22, -9, 9, '#356699', a=0.30, z=1)
b.add_patch(Circle((0, 0), 9, fc=C_F2, ec='k', lw=0.6, alpha=0.5, zorder=2))
b.add_patch(Polygon([(-29, -16), (19, -16), (22, -13), (22, 13), (19, 16), (-29, 16), (-32, 13), (-32, -13)],
                    closed=True, fc=C_K7, ec='k', lw=0.8, alpha=0.25, zorder=3))
b.add_patch(Circle((0, 0), 13, fc='white', ec='k', lw=0.8, zorder=4))
b.add_patch(Circle((0, 0), 12, fc=C_HORN, ec='k', lw=0.6, alpha=0.8, zorder=5))
for ang in (45, 135, 225, 315):
    b.add_patch(Circle((7 * math.cos(math.radians(ang)), 7 * math.sin(math.radians(ang))), 2.85, fc=C_SCR, ec='k',
                       lw=0.5, zorder=6))
b.add_patch(Circle((0, 0), 2.5, fc='#2d3748', ec='k', lw=0.5, zorder=6))
for xs in (-17, 17):
    b.add_patch(Circle((xs, 0), 3.5, fc=C_SCR, ec='k', lw=0.6, zorder=6))
for (xd, yd) in ((-18, 6), (18, -6)):
    b.add_patch(Circle((xd, yd), 1.5, fc=C_PIN, ec=INK, lw=0.7, zorder=6))
rect(b, -30, 10, -10, 10, C_SRV, a=0.18, ls='--', lw=0.9, z=7, ec='#9b2c2c')
b.text(-29, 11, 'contorno del servo (40 × 20)', fontsize=6.0, color='#9b2c2c')
hdim(b, -32, 22, -21, '54', fs=6.6, below=True)
vdim(b, -16, 16, 26, '32', fs=6.6, side='r')
hdim(b, -17, 17, 18.5, '34', fs=6.6)
hdim(b, -7 * 0.7071, 7 * 0.7071, -3.5, '', fs=6)
b.text(0, -27.5, 'Ø26 en K7 · 4 × M3 en PCD 14 · pasadores en (−18, +6) y (+18, −6)\nseparadores y M4 en ±17 · puente de F2 44 × 18 (debajo)',
       ha='center', va='top', fontsize=6.4, color=INK)
b.set_aspect('equal'); b.set_xlim(-40, 36); b.set_ylim(-36, 24); b.axis('off')
b.set_title('Vista superior (sin el servo)', fontsize=9.5, weight='bold', color=INK)

# Lista de piezas
t = fig.add_axes([0.49, 0.33, 0.50, 0.60])
t.set_xlim(0, 125); t.set_ylim(0, 100); t.axis('off')
yfin = tabla(t, 0, 99, PIEZAS, [5, 22, 5, 15, 30, 48], fs=6.6, lh=2.15)
t.set_title('Lista de piezas del eje del pivote (por lado)', fontsize=10.5, weight='bold', color=INK)

n = fig.add_axes([0.70, 0.02, 0.29, 0.30]); n.axis('off')
n.text(0, 1, 'Notas', fontsize=9.5, weight='bold', color=INK, va='top', transform=n.transAxes)
notas = [
    'Las caras de apoyo de los cilindros de F2 (2 y 11) quedan a 40.20 ± 0.05 mm y las de K1 (4 y 5) a 38.00 ± 0.05 mm; '
    'se mecanizan después de soldar.',
    'El empuje vertical de la rueda sube por K1 y entra a F2 por la brida del buje 10; el servo solo transmite par.',
    'El tornillo 6 aprieta K1 entre la arandela 7 y el escalón de K3: K3 gira con K1 sin comprimir F2.',
    'Los separadores 14 y los tornillos 17 son una propuesta para completar la unión; el plano de F2 indica 2 × M4 en el puente. El tornillo 17 izquierdo queda bajo el cuerpo del servo, por eso es avellanado y K7 lleva los Ø4.5 avellanados.',
    'PENDIENTE: fijación del cuerpo del RDS3225 a la placa K7; la ficha del servo no tiene orejas ni acota agujeros de la carcasa.',
    'Topes mecánicos: 2 × M4 × 25 ISO 4762 con contratuerca en las pestañas de F2, regulados a ±36°.',
]
yy = 0.88
for k, s in enumerate(notas):
    w = textwrap.wrap(f'{k + 1}. {s}', 70)
    n.text(0, yy, '\n'.join(w), fontsize=6.9, color=INK, va='top', transform=n.transAxes)
    yy -= 0.042 * len(w) + 0.035
fig.suptitle('Eje del pivote de dirección y acople del servo RDS3225 · lado izquierdo (el derecho es simétrico) · medidas en mm',
             fontsize=12, weight='bold', color=INK, y=0.995)
plt.savefig('SERVO_DETALLE.png', dpi=140)
plt.close()

# ================================== 2. SERVO_EXPLOSIONADO.png ==================================
fig = plt.figure(figsize=(20, 14))
ax = fig.add_axes([0.01, 0.03, 0.62, 0.90])
# Columna A (junta inferior) en v desplazado -70; columna B (junta superior y servo) en v = 0
VA = -75


def shift(parts, dv):
    return [(v0 + dv, v1 + dv, u0, u1, c, ls) for (v0, v1, u0, u1, c, ls) in parts]


# Junta inferior: K2 baja 28, F2 inferior fija, buje 0810 sube 22, K1 inferior sube 40
colA = [(k2(-26), 1), (f2_low(), 2), (dp4_08(14), 3), (k1_low(30), 4)]
for p, _ in colA:
    draw(ax, shift(p, VA))
ax.plot([VA, VA], [-40, 60], 'k-.', lw=0.6, zorder=1)
ax.text(VA, -44, 'A · junta inferior', ha='center', fontsize=9, weight='bold', color=INK)
for n_, (xy, xyt) in {1: ((VA - 4, -20), (VA - 24, -20)), 2: ((VA - 6.5, 0), (VA - 24, 2)),
                      3: ((VA - 4.5, 26), (VA - 24, 26)), 4: ((VA - 7, 42), (VA - 24, 44))}.items():
    balloon(ax, xy, xyt, n_)
def flecha(x, u, sube, L=8):
    u0, u1 = (u - L / 2, u + L / 2) if sube else (u + L / 2, u - L / 2)
    ax.annotate('', xy=(x, u1), xytext=(x, u0), arrowprops=dict(arrowstyle='->', color='#c53030', lw=1.3))


flecha(VA + 12, -26, True)          # K2 sube desde abajo
flecha(VA + 12, 24, True)           # buje 3 entra en K1 desde abajo

# Junta superior y servo: separaciones crecientes hacia arriba
colB = [(m5(-22), 6), (washer(-16), 7), (k1_up(), 5), (key(14), 8), (dp4_10(18), 10), (f2_up(30), 11),
        (k3(60), 9), (pins(70), 13), (spacers(76), 14), (horn(86), 15), (m3(94), 16), (k7(100), 18),
        (m4(108), 17), (servo(118), 19)]
for p, _ in colB:
    draw(ax, p)
ax.plot([0, 0], [-5, 240], 'k-.', lw=0.6, zorder=1)
ax.text(0, -12, 'B · junta superior y acople del servo', ha='center', fontsize=9, weight='bold', color=INK)
lab = {6: ((-3, 10), (-40, 10)), 7: ((-4, 18.5), (-40, 19)), 5: ((-7, 40), (-40, 40)), 8: ((3.8, 54), (32, 54)),
       10: ((5.5, 70), (32, 68)), 11: ((7.5, 82), (32, 82)), 12: ((15, 86), (32, 90)), 9: ((-5, 112), (-40, 112)),
       13: ((18, 130), (32, 132)), 14: ((-17, 140), (-40, 140)), 15: ((-9, 154.7), (-40, 154)),
       16: ((5, 165), (32, 164)), 18: ((-25, 171.7), (-40, 172)), 17: ((17, 183), (32, 183)),
       19: ((-25, 210), (-40, 210))}
for n_, (xy, xyt) in lab.items():
    balloon(ax, xy, xyt, n_)
for (u, sube) in [(13, True), (68, True), (112, False), (133, False), (140, False), (154, False), (162, False),
                  (172, False), (180, False), (214, False)]:
    flecha(26 if u not in (112, 214) else 16, u, sube)
ax.text(VA, 205, 'Flechas rojas: sentido de\ninserción de cada pieza', fontsize=7.5, color='#c53030', ha='center')
ax.set_aspect('equal'); ax.set_xlim(-110, 50); ax.set_ylim(-48, 240); ax.axis('off')
ax.set_title('Explosionado a lo largo del eje del pivote (corte, lado izquierdo)', fontsize=11, weight='bold', color=INK)

s = fig.add_axes([0.62, 0.03, 0.37, 0.90]); s.axis('off')
s.text(0, 1, 'Secuencia de montaje (por lado)', fontsize=10.5, weight='bold', color=INK, va='top', transform=s.transAxes)
pasos = [
    'Prensar el buje 3 (BB0810DP4) en el cilindro inferior de K1 (4), con la brida hacia abajo.',
    'Prensar el buje 10 (BB1012DP4) en el cilindro superior de F2 (11), desde abajo, con la brida hacia abajo.',
    'Colocar la mangueta K1 entre los dos cilindros de F2, con los agujeros alineados con el eje del pivote.',
    'Introducir el pasador K2 (1) desde abajo por el cilindro inferior de F2 (2) hasta el buje 3, con Loctite 638 en el '
    'asiento de F2 (Ø8 H7/js6). Dejar curar antes de cargar.',
    'Colocar la chaveta 8 en K3 (9) e introducir K3 desde arriba por el buje 10 hasta que su escalón apoye en la cara '
    'superior de K1 y la chaveta entre en el chavetero de K1 (5).',
    'Desde abajo, por el espacio libre entre K2 y K1, colocar la arandela 7 y el tornillo M5 × 8 DIN 7984 (6) en la rosca '
    'de K3, y apretar. Comprobar que la mangueta gira sin trabarse (holgura axial 0.10 a 0.60 mm).',
    'Montar los topes M4 × 25 con contratuerca en las pestañas de F2, sin apretar.',
    'Insertar los dos pasadores guía 13 en el puente de F2 (12) y roscar los dos separadores 14 en el M4 del puente.',
    'Con la rueda recta, colocar el horn 15 sobre la brida de K3 y fijarlo con los 4 tornillos M3 × 8 ISO 7380 (16) desde '
    'arriba.',
    'Colocar la placa K7 (18) sobre los pasadores y los separadores y fijarla con los 2 tornillos avellanados M4 × 8 ISO 10642 (17).',
    'Llevar el servo a su posición neutra (1500 µs), encajar su estriado en el horn a través del agujero Ø26 de K7 y '
    'fijar el cuerpo a K7 (PENDIENTE: medio de fijación).',
    'Girar la dirección con el servo hasta ±35° y regular los topes a ±36°; apretar las contratuercas.',
]
yy = 0.95
for k, p_ in enumerate(pasos):
    w = textwrap.wrap(f'{k + 1}. {p_}', 66)
    s.text(0, yy, '\n'.join(w), fontsize=7.6, color=INK, va='top', transform=s.transAxes)
    yy -= 0.0235 * len(w) + 0.016
s.text(0, yy - 0.01, 'Los números en círculo son los de la lista de piezas de SERVO_DETALLE.png.\n'
       'Piezas de la junta inferior a la izquierda (A); junta superior y servo a la derecha (B).',
       fontsize=7.2, color='#486581', va='top', transform=s.transAxes)
fig.suptitle('Montaje del eje del pivote de dirección y del acople del servo RDS3225', fontsize=12, weight='bold', color=INK)
plt.savefig('SERVO_EXPLOSIONADO.png', dpi=140)
plt.close()
print('SERVO_DETALLE.png y SERVO_EXPLOSIONADO.png generados')
