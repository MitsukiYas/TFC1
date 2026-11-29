# Diagramas de cuerpo libre (DCL) y esquemas de movimiento de los subsistemas del capítulo 5.
# Estilo de las figuras existentes en Recursos/Imagenes/ImagenesDisenoMecanico: trazo negro, fuerzas y momentos en rojo,
# cotas en negro, letra Times. Se guardan en SVG y PNG. Los símbolos son los de las ecuaciones de cada sección.
#   502: Orient_Mov, Orient_DCL         503: Elev_Mov, Elev_DCL         504: Estr_DCL
#   505: Trac_DCL_v2, Dir_DCL_v2, Dir_KPI
# Las proporciones siguen las medidas del diseño, pero los dibujos son esquemáticos.
import os
import math
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Circle, Arc, FancyBboxPatch, Rectangle

plt.rcParams.update({'font.family': 'serif', 'font.serif': ['Times New Roman'], 'mathtext.fontset': 'stix',
                     'svg.fonttype': 'path'})
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'Recursos', 'Imagenes', 'ImagenesDisenoMecanico')
RED = '#e00000'; K = 'k'; GR = '#8a8a8a'
FS = 15


def rot(p, ang, c=(0, 0)):
    a = math.radians(ang); x, y = p[0] - c[0], p[1] - c[1]
    return (c[0] + x * math.cos(a) - y * math.sin(a), c[1] + x * math.sin(a) + y * math.cos(a))


def line(ax, pts, c=K, lw=1.6, ls='-', z=2):
    xs, ys = zip(*pts); ax.plot(xs, ys, color=c, lw=lw, ls=ls, zorder=z, solid_capstyle='butt')


def poly(ax, pts, fc='white', ec=K, lw=1.6, z=2, ls='-'):
    ax.add_patch(Polygon(pts, closed=True, fc=fc, ec=ec, lw=lw, zorder=z, ls=ls))


def bar(ax, p0, p1, w, ec=K, lw=1.3, z=2, center=True):
    """Barra rectangular de ancho w entre p0 y p1 (tubo o perfil), con línea media fina."""
    dx, dy = p1[0] - p0[0], p1[1] - p0[1]; L = math.hypot(dx, dy); nx, ny = -dy / L * w / 2, dx / L * w / 2
    poly(ax, [(p0[0] + nx, p0[1] + ny), (p1[0] + nx, p1[1] + ny), (p1[0] - nx, p1[1] - ny), (p0[0] - nx, p0[1] - ny)],
         ec=ec, lw=lw, z=z)
    if center:
        line(ax, [p0, p1], c='#b0b0b0' if ec == K else '#d0d0d0', lw=0.6, z=z + 0.1)


def force(ax, tail, head, txt=None, tpos=None, fs=FS, ha='left', va='center', lw=2.0):
    ax.annotate('', xy=head, xytext=tail, arrowprops=dict(arrowstyle='-|>', color=RED, lw=lw, mutation_scale=20,
                                                          shrinkA=0, shrinkB=0), zorder=8)
    if txt:
        ax.text(*tpos, txt, color=RED, fontsize=fs, ha=ha, va=va, zorder=9)


def moment(ax, c, r, a0, a1, txt=None, tpos=None, fs=FS, ha='left', va='center', color=RED, lw=1.9):
    """Momento: arco de a0 a a1 (grados, antihorario si a1 > a0) con punta en a1."""
    ax.add_patch(Arc(c, 2 * r, 2 * r, theta1=min(a0, a1), theta2=max(a0, a1), color=color, lw=lw, zorder=8))
    s = 1 if a1 > a0 else -1
    pe = (c[0] + r * math.cos(math.radians(a1)), c[1] + r * math.sin(math.radians(a1)))
    pb = (c[0] + r * math.cos(math.radians(a1 - s * 12)), c[1] + r * math.sin(math.radians(a1 - s * 12)))
    ax.annotate('', xy=pe, xytext=pb, arrowprops=dict(arrowstyle='-|>', color=color, lw=lw, mutation_scale=18,
                                                      shrinkA=0, shrinkB=0), zorder=8)
    if txt:
        ax.text(*tpos, txt, color=color, fontsize=fs, ha=ha, va=va, zorder=9)


def dim(ax, p1, p2, off, txt, fs=FS, tdist=None, ext=True, rot_text=True, color=K):
    """Cota entre p1 y p2 desplazada 'off' (escalar, a la izquierda del vector p1->p2)."""
    dx, dy = p2[0] - p1[0], p2[1] - p1[1]; L = math.hypot(dx, dy); nx, ny = -dy / L, dx / L
    q1 = (p1[0] + nx * off, p1[1] + ny * off); q2 = (p2[0] + nx * off, p2[1] + ny * off)
    if ext:
        e = math.copysign(min(abs(off) * 0.25, 18), off) if off else 0
        line(ax, [p1, (q1[0] + nx * e, q1[1] + ny * e)], c=color, lw=0.8)
        line(ax, [p2, (q2[0] + nx * e, q2[1] + ny * e)], c=color, lw=0.8)
    ax.annotate('', xy=q1, xytext=q2, arrowprops=dict(arrowstyle='<|-|>', color=color, lw=1.1, mutation_scale=14,
                                                      shrinkA=0, shrinkB=0), zorder=6)
    td = tdist if tdist is not None else math.copysign(14, off if off else 1)
    m = ((q1[0] + q2[0]) / 2 + nx * td, (q1[1] + q2[1]) / 2 + ny * td)
    ang = math.degrees(math.atan2(dy, dx)) if rot_text else 0
    if ang > 90: ang -= 180
    if ang < -90: ang += 180
    ax.text(*m, txt, fontsize=fs, ha='center', va='center', rotation=ang, color=color, zorder=9)


def angle(ax, c, r, a0, a1, txt, tpos, fs=FS, color=K):
    ax.add_patch(Arc(c, 2 * r, 2 * r, theta1=min(a0, a1), theta2=max(a0, a1), color=color, lw=1.2, zorder=6))
    for aa, s in ((a1, 1 if a1 > a0 else -1), (a0, -1 if a1 > a0 else 1)):
        pe = (c[0] + r * math.cos(math.radians(aa)), c[1] + r * math.sin(math.radians(aa)))
        pb = (c[0] + r * math.cos(math.radians(aa - s * 8)), c[1] + r * math.sin(math.radians(aa - s * 8)))
        ax.annotate('', xy=pe, xytext=pb, arrowprops=dict(arrowstyle='-|>', color=color, lw=1.2, mutation_scale=13,
                                                          shrinkA=0, shrinkB=0), zorder=6)
    ax.text(*tpos, txt, fontsize=fs, ha='center', va='center', color=color, zorder=9)


def pin_support(ax, c, s=22, ang=0, hatch_side='down', z=3):
    """Apoyo articulado: bloque con cabeza redondeada, pasador y rayado de fijación."""
    pts = [(-s, -s), (s, -s), (s, 0)] + [(s * math.cos(t), s * math.sin(t)) for t in np.linspace(0, math.pi, 20)] + [(-s, 0)]
    pts = [rot((c[0] + x, c[1] + y), ang, c) for x, y in pts]
    poly(ax, pts, lw=1.3, z=z)
    ax.add_patch(Circle(c, s * 0.28, fc='white', ec=K, lw=1.1, zorder=z + 0.2))
    for i in range(6):
        x0 = -s + i * (2 * s / 5)
        a = rot((c[0] + x0, c[1] - s), ang, c); b = rot((c[0] + x0 - s * 0.35, c[1] - s * 1.35), ang, c)
        line(ax, [a, b], lw=1.0, z=z)


def ground_hatch(ax, p0, p1, n=14, d=14, ang_off=-135):
    line(ax, [p0, p1], lw=1.3)
    dx, dy = p1[0] - p0[0], p1[1] - p0[1]; L = math.hypot(dx, dy); ux, uy = dx / L, dy / L
    a = math.radians(math.degrees(math.atan2(dy, dx)) + ang_off)
    for i in range(n + 1):
        q = (p0[0] + ux * L * i / n, p0[1] + uy * L * i / n)
        line(ax, [q, (q[0] + d * math.cos(a), q[1] + d * math.sin(a))], lw=0.9)


def cg(ax, c, r=9):
    ax.add_patch(Circle(c, r, fc='white', ec=K, lw=1.1, zorder=7))
    ax.add_patch(matplotlib.patches.Wedge(c, r, 0, 90, fc=K, zorder=7.1))
    ax.add_patch(matplotlib.patches.Wedge(c, r, 180, 270, fc=K, zorder=7.1))


def axes_xy(ax, o, L=60, lx='x', ly='y', ang=0, fs=FS):
    ex = rot((o[0] + L, o[1]), ang, o); ey = rot((o[0], o[1] + L), ang, o)
    for e in (ex, ey):
        ax.annotate('', xy=e, xytext=o, arrowprops=dict(arrowstyle='-|>', color=K, lw=1.8, mutation_scale=18, shrinkA=0, shrinkB=0))
    ax.text(ex[0] + 6, ex[1], lx, fontsize=FS + 2, va='center')
    ax.text(ey[0], ey[1] + 8, ly, fontsize=FS + 2, ha='center')


def save(fig, ax, name, pad=0.15):
    ax.set_aspect('equal'); ax.axis('off')
    for ext in ('svg', 'png'):
        fig.savefig(os.path.join(OUT, f'{name}.{ext}'), dpi=200, bbox_inches='tight', pad_inches=pad, facecolor='white')
    plt.close(fig)
    print(name)


# =============================== 502 · ORIENTACIÓN ===============================
ZPL, LP, TP, DCM, ZS = 60, 380, 12, 70, 150     # esquema: plataforma a z_plat sobre el eje; sensor a d_cm y z_s


def orient_plate(ax, ang, ec=K, lw=1.5, z=2):
    pts = [(-LP / 2, ZPL - TP / 2), (LP / 2, ZPL - TP / 2), (LP / 2, ZPL + TP / 2), (-LP / 2, ZPL + TP / 2)]
    poly(ax, [rot(p, ang) for p in pts], ec=ec, lw=lw, z=z)
    line(ax, [rot((-LP / 2, ZPL), ang), rot((LP / 2, ZPL), ang)], c='#c8c8c8', lw=0.5, z=z + .1)
    poly(ax, [rot(p, ang) for p in [(-10, 0), (10, 0), (10, ZPL - TP / 2), (-10, ZPL - TP / 2)]], ec=ec, lw=lw, z=z)  # soporte del eje
    base = [(DCM - 45, ZPL + TP / 2), (DCM + 45, ZPL + TP / 2), (DCM + 45, ZPL + 70), (DCM - 45, ZPL + 70)]
    poly(ax, [rot(p, ang) for p in base], ec=ec, lw=lw, z=z)
    dome = [(DCM + 40 * math.cos(t), ZPL + 70 + 40 * math.sin(t)) for t in np.linspace(0, math.pi, 30)]
    poly(ax, [rot(p, ang) for p in dome], ec=ec, lw=lw, z=z)


fig, ax = plt.subplots(figsize=(7.5, 6.5))
orient_plate(ax, -30, ec=GR, lw=1.2); orient_plate(ax, 30, ec=K, z=3)
pin_support(ax, (0, 0), s=22)
line(ax, [(-230, 0), (230, 0)], lw=0.6, ls=(0, (6, 4)))
angle(ax, (0, 0), 235, 30, -30, r'$\Delta\theta$', (275, 0))
e2 = rot((LP / 2, ZPL), 30); e1 = rot((LP / 2, ZPL), -30)
ax.text(e2[0] + 10, e2[1] + 10, '2', fontsize=FS + 14); ax.text(e1[0] - 40, e1[1] - 55, '1', fontsize=FS + 14, color=GR)
ax.text(e2[0] + 50, e2[1] + 18, r'$(+30^\circ)$', fontsize=FS); ax.text(e1[0] + 2, e1[1] - 45, r'$(-30^\circ)$', fontsize=FS, color=GR)
axes_xy(ax, (-300, -200), L=60, ly='z')
ax.set_xlim(-320, 390); ax.set_ylim(-215, 300)
save(fig, ax, 'Orient_Mov')

fig, ax = plt.subplots(figsize=(8.5, 7))
th = 25
orient_plate(ax, th)
ax.add_patch(Circle((0, 0), 9, fc='white', ec=K, lw=1.4, zorder=6))
c_plat = rot((0, ZPL), th); c_s = rot((DCM, ZS), th)
cg(ax, c_plat, 8); cg(ax, c_s, 8)
force(ax, c_s, (c_s[0], c_s[1] - 110), r'$m_{\mathrm{carga}}\,g$', (c_s[0] + 10, c_s[1] - 95))
force(ax, c_plat, (c_plat[0], c_plat[1] - 45), r'$m_{\mathrm{plat}}\,g$', (c_plat[0] - 12, c_plat[1] - 30), ha='right')
pv = rot((DCM, ZPL + 70), th)
force(ax, (pv[0] - 140, pv[1] + 40), (pv[0] - 18, pv[1] + 40), r'$F_v$', (pv[0] - 130, pv[1] + 56))
moment(ax, (0, 0), 34, 200, 330, r'$T_{\mathrm{out}}$', (-48, -48), ha='right')
force(ax, (0, -150), (0, -12), r'$R_y$', (10, -135))
force(ax, (170, -60), (12, -60), r'$R_x$', (120, -80))
line(ax, [(0, -60), (12, -60)], lw=0.6, ls=(0, (3, 3)))
line(ax, [(0, 0), (250, 0)], lw=0.6, ls=(0, (6, 4)))
line(ax, [rot((-LP / 2, 0), th), rot((LP / 2 + 40, 0), th)], lw=0.6, ls=(0, (6, 4)))
angle(ax, (0, 0), 240, 0, th, r'$\theta$', (255, 55))
line(ax, [rot((DCM, 0), th), rot((DCM, ZS), th)], lw=0.6, ls=(0, (4, 3)))
dim(ax, rot((0, ZS + 95), th), rot((DCM, ZS + 95), th), 0, r'$d_{\mathrm{cm}}$', tdist=18, ext=False)
line(ax, [(0, 0), rot((0, ZS + 110), th)], lw=0.6, ls=(0, (4, 3))); line(ax, [rot((DCM, ZS), th), rot((DCM, ZS + 110), th)], lw=0.6, ls=(0, (4, 3)))
dim(ax, rot((-LP / 2 - 20, 0), th), rot((-LP / 2 - 20, ZPL), th), 0, r'$z_{\mathrm{plat}}$', tdist=-26, ext=False)
dim(ax, rot((-LP / 2 - 70, 0), th), rot((-LP / 2 - 70, ZS), th), 0, r'$z_s$', tdist=-18, ext=False)
for zz in (0, ZPL, ZS):
    line(ax, [rot((-LP / 2 - 85, zz), th), rot((-LP / 2 + 10 if zz else -10, zz), th)], lw=0.5, ls=(0, (4, 3)))
axes_xy(ax, (-330, -170), L=60, ly='z')
ax.set_xlim(-350, 330); ax.set_ylim(-190, 400)
save(fig, ax, 'Orient_DCL')

# =============================== 503 · ELEVACIÓN ===============================
L, A, ZC, ZP = 600, 150, 179, 408.8
BASE_Z = 319 + 40


def mechanism(ax, th, ec=K, lw=1.3, dome=True, coupler=True):
    p0 = (0, ZP); p1 = (0, ZP + A)
    q0 = (L * math.cos(math.radians(th)), ZP + L * math.sin(math.radians(th))); q1 = (q0[0], q0[1] + A)
    bar(ax, p0, q0, 28, ec=ec, lw=lw); bar(ax, p1, q1, 28, ec=ec, lw=lw)
    if coupler:
        bar(ax, (q0[0] + 0, q0[1]), (q1[0], q1[1] + 10), 20, ec=ec, lw=lw, center=False)
        poly(ax, [(q1[0] - 70, q1[1] + 10), (q1[0] + 70, q1[1] + 10), (q1[0] + 70, q1[1] + 30), (q1[0] - 70, q1[1] + 30)], ec=ec, lw=lw)
        if dome:
            dz = q1[1] + 30
            poly(ax, [(q1[0] - 30, dz), (q1[0] + 30, dz), (q1[0] + 30, dz + 60), (q1[0] - 30, dz + 60)], ec=ec, lw=lw)
            poly(ax, [(q1[0] + 45 * math.cos(t), dz + 60 + 45 * math.sin(t)) for t in np.linspace(0, math.pi, 30)], ec=ec, lw=lw)
    for q in (q0, q1):
        ax.add_patch(Circle(q, 6, fc='white', ec=ec, lw=1.0, zorder=4))
    return q0, q1


fig, ax = plt.subplots(figsize=(9, 9))
ground_hatch(ax, (-150, 0), (750, 0), n=30)
poly(ax, [(-60, 59), (440, 59), (440, 319), (-60, 319)], ec=GR, lw=1.1)       # chasis (referencia)
ax.text(190, 190, 'chasis', fontsize=FS - 1, color=GR, ha='center')
poly(ax, [(-45, 319), (45, 319), (45, 359), (-45, 359)], ec=K, lw=1.2)          # base de 40 mm
line(ax, [(-12, 359), (-12, ZP + A + 20)], lw=1.2); line(ax, [(-22, 359), (-22, ZP + A + 20)], lw=1.2)
qa0, qa1 = mechanism(ax, 15, ec=GR, lw=1.0)
qb0, qb1 = mechanism(ax, 70.31, ec=K)
for p in ((0, ZP), (0, ZP + A)):
    pin_support(ax, p, s=18, ang=-90)
# trayectoria del acoplador
ts = np.linspace(15, 70.31, 40)
pts = [(L * math.cos(math.radians(t)), ZP + A + 230 + L * math.sin(math.radians(t))) for t in ts]
line(ax, pts, lw=1.5, ls=(0, (6, 5)))
ax.annotate('', xy=pts[-1], xytext=pts[-3], arrowprops=dict(arrowstyle='-|>', color=K, lw=1.5, mutation_scale=16))
ax.text(qa1[0] - 40, qa1[1] + 290, '1', fontsize=FS + 12, color=GR); ax.text(qb1[0] - 140, qb1[1] + 240, '2', fontsize=FS + 12)
angle(ax, (0, ZP), 230, 15, 70.31, r'$\theta$', (190, ZP + 170))
line(ax, [(0, ZP), (260, ZP)], lw=0.6, ls=(0, (6, 4)))
dim(ax, (0, ZP), qb0, -55, r'$L$', tdist=-18)
dim(ax, (qb0[0], qb0[1]), (qb1[0], qb1[1]), -40, r'$A$', tdist=-16)
dim(ax, (-120, 0), (-120, ZP), 0, r'$z_p$', tdist=-22, ext=False)
line(ax, [(-130, ZP), (-30, ZP)], lw=0.7)
dim(ax, (qb1[0] + 70, qb1[1]), (qb1[0] + 70, qb1[1] + ZC), -30, r'$z_c$', tdist=-18)
top_b = qb1[1] + ZC
dim(ax, (720, 0), (720, top_b), 0, r'$H(\theta_{\mathrm{máx}})$', tdist=-26, ext=False)
line(ax, [(qb1[0], top_b), (740, top_b)], lw=0.7, ls=(0, (4, 3)))
top_a = qa1[1] + ZC
dim(ax, (640, 0), (640, top_a), 0, r'$H(\theta_{\mathrm{mín}})$', tdist=26, ext=False)
line(ax, [(qa1[0], top_a), (665, top_a)], lw=0.7, ls=(0, (4, 3)), c=GR)
axes_xy(ax, (-140, -110), L=70, lx='x', ly='z')
ax.set_xlim(-180, 820); ax.set_ylim(-130, 1420)
save(fig, ax, 'Elev_Mov')

fig, ax = plt.subplots(figsize=(9, 10))
th = 45
q0, q1 = mechanism(ax, th, dome=True)
for p in ((0, ZP), (0, ZP + A)):
    ax.add_patch(Circle(p, 9, fc='white', ec=K, lw=1.4, zorder=6))
mid0 = (q0[0] / 2, (ZP + q0[1]) / 2); mid1 = (q1[0] / 2, (ZP + A + q1[1]) / 2)
for m_ in (mid0, mid1):
    ax.add_patch(Circle(m_, 4, color=RED, zorder=9))
    force(ax, m_, (m_[0], m_[1] - 90), r'$m_b\,g$', (m_[0] - 12, m_[1] - 70), ha='right')
cc = (q1[0], q1[1] + 60)
cg(ax, cc, 8)
force(ax, cc, (cc[0], cc[1] - 120), r'$m_c\,g$', (cc[0] + 14, cc[1] - 100))
force(ax, (cc[0] - 170, cc[1] + 85), (cc[0] - 45, cc[1] + 85), r'$F_{\mathrm{blk},x}$', (cc[0] - 170, cc[1] + 104))
moment(ax, (0, ZP), 44, 60, 140, r'$T$', (-40, ZP + 56), ha='right')
moment(ax, (0, ZP), 70, 190, 252, r'$M_s$', (-80, ZP - 78), ha='right')
for p, lab, dy in (((0, ZP), '1', 140), ((0, ZP + A), '2', 85)):
    force(ax, (p[0] - 190, p[1]), (p[0] - 12, p[1]), rf'$R_{{{lab}x}}$', (p[0] - 185, p[1] + 17))
    force(ax, (p[0] + 0, p[1] - dy), (p[0], p[1] - 12), rf'$R_{{{lab}y}}$', (p[0] + 10, p[1] - dy + 18))
angle(ax, (0, ZP), 170, 0, th, r'$\theta$', (190, ZP + 70))
line(ax, [(0, ZP), (300, ZP)], lw=0.6, ls=(0, (6, 4)))
dim(ax, (0, ZP), q0, -110, r'$L$', tdist=-18)
dim(ax, (-240, ZP), (-240, ZP + A), 0, r'$A$', tdist=-20, ext=False)
for y in (ZP, ZP + A):
    line(ax, [(-255, y), (-200, y)], lw=0.7)
dim(ax, (0, ZP - 200), (q0[0] / 2, ZP - 200), 0, r'$\frac{L}{2}\cos\theta$', tdist=-26, ext=False)
for x in (0, q0[0] / 2):
    line(ax, [(x, ZP - 215), (x, ZP - 160 if x == 0 else mid0[1] - 95)], lw=0.6, ls=(0, (4, 3)))
g0 = (560, ZP - 60)
gp = rot((g0[0], g0[1] - 170), 16, g0)
ax.annotate('', xy=gp, xytext=g0, arrowprops=dict(arrowstyle='-|>', color=K, lw=1.6, mutation_scale=16))
line(ax, [g0, (g0[0], g0[1] - 180)], lw=0.7, ls=(0, (4, 3)))
ax.text(gp[0] + 10, gp[1] - 10, r'$g$', fontsize=FS + 1)
angle(ax, g0, 140, 270, 286, r'$\varphi$', (g0[0] + 22, g0[1] - 160), fs=FS)
ax.text(g0[0] - 10, g0[1] + 20, 'pendiente', fontsize=FS - 3, ha='center')
axes_xy(ax, (-280, ZP - 260), L=70, lx='x', ly='z')
ax.set_xlim(-300, 680); ax.set_ylim(ZP - 280, ZP + A + 760)
save(fig, ax, 'Elev_DCL')

# =============================== 504 · ESTRUCTURA ===============================
fig, (a1, a2) = plt.subplots(1, 2, figsize=(15, 6.2), gridspec_kw={'width_ratios': [1.05, 1]})
# Vista lateral (x-z): bastidor 500 x 260 a 59 mm del suelo, ruedas en x = 50 y 490
ax = a1
ground_hatch(ax, (-120, 0), (620, 0), n=26)
poly(ax, [(0, 59), (500, 59), (500, 319), (0, 319)], lw=1.8)
for x in (10, 490):
    line(ax, [(x, 69), (x, 309)], c=GR, lw=0.7)
line(ax, [(0, 79), (500, 79)], c=GR, lw=0.7); line(ax, [(0, 299), (500, 299)], c=GR, lw=0.7)
for x in (50, 490):
    ax.add_patch(Circle((x, 100), 100, fc='none', ec=K, lw=1.4, ls=(0, (6, 4)), zorder=1))
    ax.add_patch(Circle((x, 100), 5, fc=K, zorder=3))
# cargas
for x, z, lab, dy in ((82, 319, r'$W_{\mathrm{el}}$', 1), (215, 176, r'$W_{\mathrm{gab}}$', 0), (250, 122, r'$W_{\mathrm{bat}}$', 0),
                      (50, 141, r'$W_{\mathrm{mot}}$', 0), (490, 210, r'$W_{\mathrm{dir}}$', 0)):
    force(ax, (x, z + (150 if dy else 95)), (x, z), lab, (x - 8, z + 140) if dy else (x + 8, z + 80), ha='right' if dy else 'left')
force(ax, (230, 400), (100, 400), r'$F_{x,\mathrm{el}}$', (170, 420))
for xx in np.linspace(30, 470, 9):
    ax.annotate('', xy=(xx, 319), xytext=(xx, 355), arrowprops=dict(arrowstyle='-|>', color=RED, lw=1.0, mutation_scale=10))
line(ax, [(30, 355), (470, 355)], c=RED, lw=1.0); ax.text(300, 362, r'$q$', color=RED, fontsize=FS)
for x, lab in ((50, r'$R_{z,R}$'), (490, r'$R_{z,F}$')):
    force(ax, (x, -95), (x, 0), lab, (x + 10, -80))
force(ax, (180, 0), (55, 0), r'$F_{\mathrm{trac}}$', (130, -24))
dim(ax, (50, -130), (490, -130), 0, r'$L$', tdist=-18, ext=False)
for x in (50, 490):
    line(ax, [(x, -140), (x, -100)], lw=0.8)
dim(ax, (610, 0), (610, 59), 0, r'$59$', tdist=22, ext=False)
dim(ax, (610, 59), (610, 319), 0, r'$260$', tdist=26, ext=False)
for z in (0, 59, 319):
    line(ax, [(500, z), (625, z)], lw=0.6, ls=(0, (4, 3)))
axes_xy(ax, (-110, -140), L=60, lx='x', ly='z')
ax.set_xlim(-130, 680); ax.set_ylim(-170, 520); ax.set_aspect('equal'); ax.axis('off')
ax.set_title('Vista lateral', fontsize=FS + 1)
# Vista superior (x-y): bastidor 500 x 400, ruedas a 100 mm de cada cara, largueros de elevación
ax = a2
poly(ax, [(0, 0), (500, 0), (500, 400), (0, 400)], lw=1.8)
for y in (80.5, 319.5):
    line(ax, [(0, y), (460, y)], c=GR, lw=1.0)
for x in (150, 350):
    line(ax, [(x, 0), (x, 400)], c=GR, lw=0.7)
for x, y, lab in ((50, 500, 'RI'), (50, -100, 'RD'), (490, 500, 'FI'), (490, -100, 'FD')):
    ax.add_patch(FancyBboxPatch((x - 100, y - 20), 200, 40, boxstyle='round,pad=0,rounding_size=12', fc='white', ec=K, lw=1.3, zorder=2))
    ax.add_patch(Circle((x, y), 7, fc=RED, zorder=4))
    ax.text(x, y + (-48 if y < 0 else 40), lab, ha='center', fontsize=FS, color=RED)
    line(ax, [(x, y), (x, 0 if y < 0 else 400)], lw=0.8, ls=(0, (5, 4)))
for y, s in ((80.5, -1), (319.5, 1)):
    ax.add_patch(Circle((82, y), 13, fc='white', ec=RED, lw=1.6, zorder=5))
    if s > 0:
        ax.add_patch(Circle((82, y), 4, fc=RED, zorder=6))
    else:
        line(ax, [(73, y - 9), (91, y + 9)], c=RED, lw=1.5, z=6); line(ax, [(73, y + 9), (91, y - 9)], c=RED, lw=1.5, z=6)
ax.text(105, 300, r'$+\Delta V$', color=RED, fontsize=FS); ax.text(105, 100, r'$-\Delta V$', color=RED, fontsize=FS)
force(ax, (230, 330), (230, 220), r'$F_{\mathrm{lat}}$', (242, 300))
dim(ax, (-40, 0), (-40, 400), 0, r'$400$', tdist=-24, ext=False)
dim(ax, (600, -100), (600, 500), 0, r'$b_w = 600$', tdist=34, ext=False)
dim(ax, (0, 600), (500, 600), 0, r'$500$', tdist=18, ext=False)
ax.annotate('', xy=(-110, -230), xytext=(-110, -170), arrowprops=dict(arrowstyle='-|>', color=K, lw=1.8, mutation_scale=18))
ax.annotate('', xy=(-50, -170), xytext=(-110, -170), arrowprops=dict(arrowstyle='-|>', color=K, lw=1.8, mutation_scale=18))
ax.text(-40, -170, 'x', fontsize=FS + 2, va='center'); ax.text(-110, -255, 'y', fontsize=FS + 2, ha='center')
ax.text(300, -300, r'Apoyos en la huella de cada rueda; $\odot$/$\otimes$: par vertical del viento sobre la elevación', ha='center', fontsize=FS - 3)
ax.set_xlim(-130, 680); ax.set_ylim(-320, 640); ax.set_aspect('equal'); ax.axis('off')
ax.set_title('Vista superior', fontsize=FS + 1)
for ext in ('svg', 'png'):
    fig.savefig(os.path.join(OUT, f'Estr_DCL.{ext}'), dpi=200, bbox_inches='tight', pad_inches=0.15, facecolor='white')
plt.close(fig); print('Estr_DCL')

# =============================== 505 · TRACCIÓN (lateral en pendiente) ===============================
fig, ax = plt.subplots(figsize=(11, 6.5))
B = 16
G = lambda p: rot(p, B)
ground_hatch(ax, G((-140, 0)), G((700, 0)), n=34, d=14)
line(ax, [(-140, 0), (760, 0)], lw=0.8, ls=(0, (6, 4)))
r_w = 100
poly(ax, [G(p) for p in [(0, 59), (500, 59), (500, 319), (0, 319)]], lw=2.0)
for x in (50, 490):
    ax.add_patch(Circle(G((x, r_w)), r_w, fc='white', ec=K, lw=2.0, zorder=3))
cgp = G((230, 290))
line(ax, [G((230, 0)), G((230, 330))], lw=0.6, ls=(0, (4, 3)))
cg(ax, cgp, 9)
force(ax, cgp, (cgp[0], cgp[1] - 170), r'$W = m\,g$', (cgp[0] + 10, cgp[1] - 150))
force(ax, cgp, G((230 - 140, 290)), r'$m\,a$', (G((120, 330))[0], G((120, 330))[1]))
cr, cf = G((50, 0)), G((490, 0))
force(ax, G((50 - 150, 0)), cr, r'$F_{\mathrm{trac}}$', G((-90, -30)))
force(ax, G((50 + 110, 0)), G((50 + 6, 0)), r'$F_{rr,r}$', G((120, -32)))
force(ax, G((490 + 110, 0)), G((490 + 6, 0)), r'$F_{rr,f}$', G((560, -32)))
force(ax, G((50, -130)), cr, r'$N_r$', G((65, -110)))
force(ax, G((490, -130)), cf, r'$N_f$', G((505, -110)))
dim(ax, G((50, 0)), G((230, 0)), -175, r'$L_{cm}$', tdist=-18)
dim(ax, G((50, 0)), G((490, 0)), -245, r'$L$', tdist=-18)
dim(ax, G((-60, 0)), G((-60, 290)), 0, r'$h_{cm}$', tdist=22, ext=False)
line(ax, [G((-75, 290)), cgp], lw=0.6, ls=(0, (4, 3)))
angle(ax, (-100, 0), 760, 0, B, r'$\beta$', (680, 110))
axes_xy(ax, (-200, -230), L=70, lx='x', ly='z')
axes_xy(ax, (-200, 330), L=70, lx=r'$x_r$', ly=r'$z_r$', ang=B)
ax.set_xlim(-230, 790); ax.set_ylim(-280, 560)
save(fig, ax, 'Trac_DCL_v2')

# =============================== 505 · DIRECCIÓN (planta, Ackermann) ===============================
Lw, bp, bw, R = 440, 546, 600, 901
di = math.degrees(math.atan(Lw / (R - bp / 2))); do = math.degrees(math.atan(Lw / (R + bp / 2))); dv = math.degrees(math.atan(Lw / R))
fig, ax = plt.subplots(figsize=(10, 9.5))
# Coordenadas: x hacia adelante (vertical en el dibujo), y hacia la izquierda (horizontal negativo en el dibujo)
P = lambda x, y: (-y, x)      # punto del robot -> dibujo
poly(ax, [P(0, -200), P(500, -200), P(500, 200), P(0, 200)], ec=GR, lw=1.3)
line(ax, [P(-60, 0), P(600, 0)], lw=1.0, ls=(0, (8, 5)))
ax.text(*P(610, 10), 'Eje de avance', fontsize=FS, ha='right', va='bottom')


def wheel(xc, yc, ang, ec=K):
    w, l = 40, 200
    pts = [(-l / 2, -w / 2), (l / 2, -w / 2), (l / 2, w / 2), (-l / 2, w / 2)]
    pts = [rot(p, ang) for p in pts]
    ax.add_patch(Polygon([P(xc + p[0], yc + p[1]) for p in pts], closed=True, fc='white', ec=ec, lw=1.8, zorder=3))
    a, b = rot((-l / 2 - 30, 0), ang), rot((l / 2 + 30, 0), ang)
    line(ax, [P(xc + a[0], yc + a[1]), P(xc + b[0], yc + b[1])], lw=0.6, ls=(0, (4, 3)), z=4)


# Ruedas traseras con su motorreductor (sin eje vivo)
for s in (1, -1):
    wheel(50, s * bw / 2, 0)
    poly(ax, [P(30, s * 200), P(70, s * 200), P(70, s * (200 - 158)), P(30, s * (200 - 158))], ec=K, lw=1.2)
line(ax, [P(50, -bw / 2 - 60), P(50, R + 60)], lw=0.6, ls=(0, (6, 4)))
# Ruedas delanteras: viraje a la izquierda (CIR en y = +R); interior = izquierda. El pivote está 27 mm hacia
# adentro del centro de la rueda a la altura del eje (pivote inclinado), y la rueda gira alrededor de él.
cir = P(50, R)
ax.add_patch(Circle(cir, 7, fc=K, zorder=5)); ax.text(cir[0] - 10, cir[1] + 18, 'CIR', fontsize=FS, ha='right')
off = (bw - bp) / 2
for yp, d, lab, sg in ((bp / 2, di, r'$\delta_i$', 1), (-bp / 2, do, r'$\delta_o$', -1)):
    ox, oy = rot((0, sg * off), d)
    wheel(490 + ox, yp + oy, d)
    c = P(490, yp)
    ax.add_patch(Circle(c, 6, fc=K, zorder=6))
    line(ax, [c, cir], lw=0.6, ls=(0, (6, 4)))
    moment(ax, c, 30, 30, 150, None)
    line(ax, [c, (c[0], c[1] + 175)], lw=0.6, ls=(0, (4, 3)))
    angle(ax, c, 150, 90, 90 + d, lab, (c[0] - (45 if sg > 0 else 30), c[1] + 175))
    ax.text(c[0] + (-170 if sg > 0 else 150), c[1] - 50, r'$T_{\mathrm{servo}},\ \tau_{\mathrm{piv}}$', color=RED, fontsize=FS - 1,
            ha='center')
dim(ax, P(420, -bp / 2), P(420, bp / 2), 0, '', tdist=-16, ext=False)
ax.text(*P(432, -60), r'$b$', fontsize=FS, ha='center', va='bottom')
for yy in (bp / 2, -bp / 2):
    line(ax, [P(490, yy), P(405, yy)], lw=0.6, ls=(0, (4, 3)))
dim(ax, P(-40, -bw / 2), P(-40, bw / 2), 0, r'$b_w$', tdist=-20, ext=False)
for yy in (bw / 2, -bw / 2):
    line(ax, [P(50, yy), P(-50, yy)], lw=0.6, ls=(0, (4, 3)))
dim(ax, P(50, -bw / 2 - 90), P(490, -bw / 2 - 90), 0, r'$L$', tdist=20, ext=False)
for x in (50, 490):
    line(ax, [P(x, -bw / 2 - 30), P(x, -bw / 2 - 105)], lw=0.8)
ax.annotate('', xy=cir, xytext=P(50, 0), arrowprops=dict(arrowstyle='<|-|>', color=K, lw=1.1, mutation_scale=14))
ax.text(*P(78, R / 2), r'$R$', fontsize=FS, ha='center')
for s, lab in ((1, r'$\omega_{r,i}$'), (-1, r'$\omega_{r,o}$')):
    ax.text(*P(-120, s * bw / 2), lab, fontsize=FS, color=RED, ha='center')
o_ = P(-140, -bw / 2 - 170)
ax.annotate('', xy=(o_[0] - 60, o_[1]), xytext=o_, arrowprops=dict(arrowstyle='-|>', color=K, lw=1.8, mutation_scale=18))
ax.annotate('', xy=(o_[0], o_[1] + 60), xytext=o_, arrowprops=dict(arrowstyle='-|>', color=K, lw=1.8, mutation_scale=18))
ax.text(o_[0] - 75, o_[1], r'$y_r$', fontsize=FS + 2, ha='right', va='center'); ax.text(o_[0], o_[1] + 75, r'$x_r$', fontsize=FS + 2, ha='center')
ax.set_xlim(-R - 150, bw / 2 + 300); ax.set_ylim(-210, 760)
save(fig, ax, 'Dir_DCL_v2')

# =============================== 505 · DIRECCIÓN (vista frontal del pivote) ===============================
lam = 15.1
fig, ax = plt.subplots(figsize=(7.5, 8))
ground_hatch(ax, (-260, 0), (170, 0), n=20)
c_w = (0, 100)
poly(ax, [(-20, 0), (20, 0), (20, 200), (-20, 200)], lw=1.8)                        # rueda de 40 mm (vista frontal)
line(ax, [(0, -10), (0, 210)], lw=0.6, ls=(0, (4, 3)))
ax_dir = (math.sin(math.radians(lam)), math.cos(math.radians(lam)))
p_lo = (0 + ax_dir[0] * 0, 0)
top = (ax_dir[0] * 380, ax_dir[1] * 380)
line(ax, [(ax_dir[0] * -20, ax_dir[1] * -20), top], lw=1.2, ls=(0, (10, 4, 2, 4)))
# brazos de la mangueta y bujes sobre el eje
kn_lo = (ax_dir[0] * 150, ax_dir[1] * 150); kn_hi = (ax_dir[0] * 250, ax_dir[1] * 250)
poly(ax, [(-24, 92), (40, 92), (40, 108), (-24, 108)], lw=1.3)                   # espiga
line(ax, [(40, 100), (40, 250)], lw=1.3)                                          # barra de la mangueta (esquema)
for kn in (kn_lo, kn_hi):
    line(ax, [(40, kn[1]), kn], lw=1.3)
    ax.add_patch(Circle(kn, 9, fc='white', ec=K, lw=1.3, zorder=4))
    pin_support(ax, (kn[0] + 95, kn[1]), s=15, ang=90)
    line(ax, [kn, (kn[0] + 80, kn[1])], lw=1.3)
poly(ax, [rot((top[0] - 22, top[1] - 75), -lam, top), rot((top[0] + 22, top[1] - 75), -lam, top),
          rot((top[0] + 22, top[1] - 15), -lam, top), rot((top[0] - 22, top[1] - 15), -lam, top)], lw=1.3)
ax.text(top[0] + 30, top[1] - 50, 'servo', fontsize=FS - 1)
ax.add_patch(Circle((0, 0), 6, fc=K, zorder=6))
force(ax, (0, -120), (0, -2), r'$N_{\mathrm{rueda},f}$', (10, -105))
moment(ax, (ax_dir[0] * 205, ax_dir[1] * 205), 30, 200, 340, r'$\tau_{\mathrm{piv}}$', (ax_dir[0] * 205 + 40, ax_dir[1] * 205 - 40), ha='left')
line(ax, [(0, 0), (0, 330)], lw=0.6, ls=(0, (4, 3)))
angle(ax, (0, 0), 300, 90 - lam, 90, r'$\lambda$', (40, 320))
dim(ax, (-120, 0), (-120, 100), 0, r'$r$', tdist=-16, ext=False)
for y in (0, 100):
    line(ax, [(-135, y), (-20, y)], lw=0.6, ls=(0, (4, 3)))
ax.text(-10, -38, r'$e = 0$', fontsize=FS, ha='right')
axes_xy(ax, (-240, -120), L=60, lx='y', ly='z')
ax.set_xlim(-260, 260); ax.set_ylim(-140, 420)
save(fig, ax, 'Dir_KPI')
