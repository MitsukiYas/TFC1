# Conjunto de tracción trasera OPTIMIZADO (lado izquierdo) y planos de piezas con nombres descriptivos.
# Actualización final (rueda Ø200 x 40 mm, 0.75 kg, núcleo 10 mm, agujero Ø25, 4 x M4 en PCD 40):
#   - Travesaño interior enrasado (z = 0..20) + SOPORTE MONOLÍTICO de rodamientos y placa puente de 6 mm
#     mecanizado en una sola pieza de aluminio 6061-T6 (z = -6..61 -> despeje 53 mm).
#   - Acople flexible Ø25 x 30 mm (y = -19..+11; holgura +8.5 mm sobre larguero E1).
#   - Corrección de fatiga en semieje Ø12 (AISI 1045, 113 mm): SIN ranura DIN 471 exterior en el rodamiento
#     exterior. Eje liso Ø12 en toda la zona flectada; anillo DIN 471-12 en y = -24 (donde M = 0), casquillo
#     interior (26 mm) y exterior (23 mm), brida trasera chaveteada y tuerca M12 (enrasada en y = -119).
#   - Rodamientos SKF 6001-2RS (C = 5.4 kN, C0 = 2.36 kN, 19.5 g): s0 = 5.95 comb. lat., L10h > 790 000 h.
# Corte en x = 50 (eje trasero). y negativo hacia afuera; z: 0 = cara inferior del bastidor.
import math
import os
TESIS = os.environ.get('TESIS') == '1'   # figura para la tesis: sin recuadros de resultados ni títulos
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Circle, Rectangle

CK, CF, CM, CW, CB, CA, CP = '#1d9e75', '#b8bec8', '#d9534f', '#6f6f6f', '#3c7fc4', '#e8b04b', '#8e6fc1'


def rr(ax, y0, y1, z0, z1, fc, a=0.6, ls='-', lw=0.8, z=1):
    ax.add_patch(Polygon([(y0, z0), (y1, z0), (y1, z1), (y0, z1)], closed=True, fc=fc if ls == '-' else 'none',
                         ec='k', lw=lw, alpha=a if ls == '-' else 1, ls=ls, zorder=z))


def hdim(ax, x1, x2, y, txt, fs=8):
    ax.annotate('', xy=(x1, y), xytext=(x2, y), arrowprops=dict(arrowstyle='<->', lw=0.7))
    ax.text((x1 + x2) / 2, y + 1.5, txt, ha='center', va='bottom', fontsize=fs)


def vdim(ax, y1, y2, x, txt, fs=8, left=False):
    ax.annotate('', xy=(x, y1), xytext=(x, y2), arrowprops=dict(arrowstyle='<->', lw=0.7))
    ax.text(x + (-1.5 if left else 1.5), (y1 + y2) / 2, txt, ha='right' if left else 'left', va='center', fontsize=fs)


# ======================= CONJUNTO (corte y-z + planta) =======================
fig, axs = plt.subplots(2, 1, figsize=(14.5, 15.5), gridspec_kw={'height_ratios': [1.15, 1]})
ax = axs[0]
ax.axhline(-59, color='k', lw=1)
ax.text(135, -56, 'suelo (z = −59; despeje bajo puente = 53 mm)', fontsize=7.8, va='bottom')

# Rueda Ø200 x 40 mm (0.75 kg), núcleo de 10 mm (-105..-95), agujero Ø25, 4 x M4 en PCD 40
rr(ax, -120, -80, -59, 141, CW, 0.14); rr(ax, -105, -95, 16, 66, CW, 0.45)
ax.text(-100, -50, 'Rueda Ø200×40 (0.75 kg)\nnúcleo 10 mm, Ø25, 4×M4 PCD 40', ha='center', fontsize=7.8)

# Larguero inferior E1 + Travesaño interior enrasado (z = 0..20)
rr(ax, 0, 20, 0, 20, CF, 0.9); ax.text(10, 10, 'E1', ha='center', va='center', fontsize=7.5, weight='bold')
rr(ax, 20, 170, 0, 20, '#3c7fc4', 0.3); ax.text(95, 10, 'travesaño interior enrasado (z = 0..20)', ha='center', va='center', fontsize=7.5)

# Soporte MONOLÍTICO de rodamientos y placa puente (6061-T6, UNA SOLA PIEZA: y = -68..+80, z = -6..61)
mono_pts = [(-68, -6), (80, -6), (80, 0), (-22, 0), (-22, 61), (-32, 61), (-32, 6), (-58, 6), (-58, 61), (-68, 61)]
ax.add_patch(Polygon(mono_pts, closed=True, fc=CK, ec='k', lw=0.9, alpha=0.72, zorder=2))
ax.text(5, -15, 'Soporte monolítico 6061-T6 (placa puente 6 mm + alojamiento, 1 pieza)', ha='center', fontsize=7.8, weight='bold')
for yb in (10, 40, 70):
    rr(ax, yb - 2.5, yb + 2.5, -11, 8, '#555555', 0.9, z=3)
ax.text(70, -18, '3 × M5 (tuerca en T)', ha='center', fontsize=7.2)

# Soporte de motor en L (y = 0..20 horizontal, y = 16..20 vertical)
rr(ax, 0, 20, 20, 24, CP, 0.75); rr(ax, 16, 20, 24, 70, CP, 0.75)
ax.text(18, 73, 'Soporte\nde motor', ha='center', fontsize=8, weight='bold')

# Motorreductor CHP-42GP-775-02 con encoder: 158 mm de la punta del eje a la base (ficha: eje 22 + caja 53.5 + motor 66.5 + encoder 16; punta en y = -2, base en y = +156)
rr(ax, 20, 73.5, 20, 62, CM, 0.45)
rr(ax, 73.5, 140, 21, 61, CM, 0.3)
rr(ax, 140, 156, 19.5, 62.5, '#8a2be2', 0.35)
rr(ax, 18, 20, 28, 54, CM, 0.6)
ax.text(84, 72, 'CHP-42GP-775-02 (24 V, 67:1)\n0.8 kg · 158 mm de la punta a la base\n(88 mm libres al motor opuesto)', ha='center', va='bottom', fontsize=7.8)
ax.text(148, 66, 'encoder', ha='center', fontsize=7.2)
rr(ax, -2, 20, 37, 45, '#555555', 0.9, z=2)

# Acople flexible STEPPERONLINE MH2530-8-12 Ø25 x 30 (y = -19..+11, z = 28.5..53.5 -> +8.5 mm sobre E1)
rr(ax, -19, 11, 28.5, 53.5, CA, 0.8, z=2)
ax.text(-4, 56, 'Acople MH2530-8-12\nØ25×30 (6 / 12 N·m)\n(+8.5 mm sobre E1)', ha='center', fontsize=7.3)

# Rodamientos SKF 6001-2RS (12x28x8): interior libre (-32..-24), exterior fijo (-66..-58)
rr(ax, -32, -24, 27, 55, CB, 0.9, z=3)
rr(ax, -66, -58, 27, 55, CB, 0.9, z=3)
ax.text(-45, 66, 'Alojamiento monolítico (46 mm)\n2 × SKF 6001-2RS (fijo-libre)', ha='center', fontsize=8, weight='bold')
ax.text(-62, 16, 'FIJO', ha='center', fontsize=7, weight='bold', color='#1b4f72')
ax.text(-28, 16, 'LIBRE', ha='center', fontsize=7, weight='bold', color='#1b4f72')

# Semieje trasero liso Ø12 (y = -119..-6 = 113 mm) + 2 casquillos separadores (-58..-32 y -89..-66) + brida (-105..-89) + M12 (-119..-105)
rr(ax, -119, -6, 35, 47, '#555555', 0.9, z=3)
rr(ax, -58, -32, 33, 49, '#c9c9c9', 0.85, z=2)  # casquillo separador interior 26 mm
rr(ax, -89, -66, 33, 49, '#c9c9c9', 0.85, z=2)  # casquillo separador exterior 23 mm (sin ranura DIN 471!)
rr(ax, -95, -89, 13, 69, CA, 0.85, z=2)         # disco brida Ø56 x 6
rr(ax, -105, -95, 28.5, 53.5, CA, 0.85, z=2)    # centrador Ø25 g6 x 10
for zz in (21, 61):
    rr(ax, -105, -89, zz - 2, zz + 2, '#555555', 0.9, z=4)
rr(ax, -107, -105, 30, 52, '#999999', 0.9, z=4) # arandela M12
rr(ax, -119, -107, 32, 50, '#777777', 0.9, z=4) # tuerca DIN 985 M12 (enrasada en y=-119 < -120)
ax.text(-102, 76, 'Brida trasera (centrador Ø25×10)\nchaveta 4×4×16 + 4×M4 (PCD 40)', ha='center', fontsize=7.6)
ax.text(-146, 20, 'Semieje liso Ø12\n(113 mm, M12\nenrasada en −119)', fontsize=7.6, ha='left')

pts = [(110, 41), (10, 41), (-8, 41), (-45, 41), (-100, 41), (-100, 0)]
for i in range(len(pts) - 1):
    ax.annotate('', xy=pts[i + 1], xytext=pts[i], arrowprops=dict(arrowstyle='->', color='#d9534f', lw=1.7), zorder=10)

if not TESIS: ax.text(28, 136, 'Tracción trasera optimizada (rueda Ø200×40 mm, soporte monolítico):\n'
        '1. Soporte de rodamientos y placa puente de 6 mm en UNA SOLA PIEZA 6061-T6 (despeje 53 mm).\n'
        '2. Semieje Ø12 liso en zona flectada (SIN ranura DIN 471 exterior): anillo DIN 471-12 en y = −24 (M = 0),\n'
        '   casquillos interior (26 mm) y exterior (23 mm), brida chaveteada y tuerca M12 (nf = 2.24 comb. lat.).\n'
        '3. SKF 6001-2RS (C = 5.4 kN, C0 = 2.36 kN): s0 = 5.95 comb. lat., L10h > 790 000 h.\n'
        '4. Acople MH2530-8-12 Ø25×30 (T_nom=6, T_max=12 N·m, +8.5 mm sobre E1); M12 enrasada en −119.', fontsize=8.0, va='top')
ax.plot([-100, -100], [-59, 141], 'k-.', lw=0.5)
ax.set_aspect('equal'); ax.set_xlim(-150, 235); ax.set_ylim(-68, 145); ax.grid(alpha=.15)
ax.set_xlabel('y [mm] (negativo hacia afuera)'); ax.set_ylabel('z [mm]')
ax.set_title('' if TESIS else 'Tracción trasera izquierda optimizada: corte en x = 50 (el lado derecho es simétrico)', fontsize=11)
ax_corte = ax

# ======================= PLANTA de la esquina =======================
ax = axs[1]
rr(ax, 0, 160, 0, 20, CF, 0.8); rr(ax, 0, 20, 0, 160, CF, 0.8)
rr(ax, 40, 60, 20, 160, '#3c7fc4', 0.3)
rr(ax, 30, 70, -68, 80, CK, 0.32)
rr(ax, 20, 86, 0, 20, CP, 0.65); rr(ax, 20, 86, 16, 20, CP, 0.9)
rr(ax, 29, 71, 20, 156, CM, 0.4)
rr(ax, 37.5, 62.5, -19, 11, CA, 0.8)
rr(ax, 30, 70, -32, -22, CK, 0.85); rr(ax, 30, 70, -68, -58, CK, 0.85)
rr(ax, 44, 56, -119, -6, '#555555', 0.9)
rr(ax, -50, 150, -120, -80, CW, 0.18); rr(ax, 22, 78, -95, -89, CA, 0.85); rr(ax, 37.5, 62.5, -105, -95, CA, 0.85)
rr(ax, 90, 160, 20, 120, '#e8b04b', 0.25); ax.text(112, 70, 'gabinete\nCubo S', fontsize=8)
for yb in (10, 40, 70):
    ax.add_patch(Circle((50, yb), 2.75, fc='white', ec='k', lw=0.6, zorder=5))
for t, x, y in (('E1', 100, 6), ('E3 trasero', 2, 140), ('travesaño\nenrasado', 62, 130), ('soporte\nmotor', 73, 18),
                ('CHP-42GP\n+ encoder', 31, 102), ('acople\nØ25×30', 65, -8), ('soporte\nmonolítico', 73, -44),
                ('semieje\n(113)', 59, -128), ('brida', 82, -92), ('rueda\nØ200×40', -44, -100)):
    ax.text(x, y, t, fontsize=7.6)
ax.set_aspect('equal'); ax.set_xlim(-60, 175); ax.set_ylim(162, -148); ax.grid(alpha=.15)
ax.set_xlabel('x [mm]'); ax.set_ylabel('y [mm] (negativo hacia afuera)')
ax.set_title('Planta de la esquina trasera izquierda (acople Ø25×30 y soporte monolítico con puente de 6 mm)', fontsize=11)
plt.tight_layout()
if TESIS:
    ax_corte.set_ylim(-68, 90)
    fig_ = plt.gcf(); fig_.canvas.draw()
    bb = ax_corte.get_tightbbox(fig_.canvas.get_renderer()).transformed(fig_.dpi_scale_trans.inverted())
    plt.savefig(r'C:\Users\Mitsuki\Documents\TESIS\Recursos\Imagenes\ImagenesDisenoMecanico\Trac_Conjunto.png', dpi=170, bbox_inches=bb.padded(0.05))
else:
    plt.savefig('TRACCION_CONJUNTO.png', dpi=140)
plt.close()

# ======================= SOPORTE MONOLÍTICO DE RODAMIENTOS Y PUENTE =======================
fig, axs = plt.subplots(1, 3, figsize=(16, 6), gridspec_kw={'width_ratios': [1.45, 1, 1]})
a = axs[0]
mono_draw = [(0, -6), (148, -6), (148, 61), (138, 61), (138, 6), (112, 6), (112, 61), (102, 61), (102, 0), (0, 0)]
a.add_patch(Polygon(mono_draw, closed=True, fc=CK, ec='k', lw=0.9, alpha=0.5))
for x0 in (102, 138):
    a.plot([x0, x0 + 10], [27, 27], 'k--', lw=0.5); a.plot([x0, x0 + 10], [55, 55], 'k--', lw=0.5)
for xb in (10, 40, 70):
    a.plot([xb - 2.75, xb - 2.75], [-6, 0], 'k', lw=0.6); a.plot([xb + 2.75, xb + 2.75], [-6, 0], 'k', lw=0.6)
hdim(a, 0, 148, 72, '148 (total monolítico: y = +80 a −68)')
hdim(a, 102, 148, 64, '46 (alojamiento)')
hdim(a, 102, 112, -15, '10'); hdim(a, 112, 138, -15, '26'); hdim(a, 138, 148, -15, '10')
hdim(a, 10, 40, -15, '30'); hdim(a, 40, 70, -15, '30')
vdim(a, -6, 0, -6, '6', left=True); vdim(a, -6, 61, 152, '67'); vdim(a, 0, 41, 86, '41 (eje)')
a.text(0, -33, 'PIEZA MONOLÍTICA 6061-T6 (sin costura entre puente y alojamiento; FS_adm = 2.27 en puente, 3.8 en pared).\n'
       'Ø28 H7 en ambas paredes (SKF 6001-2RS): exterior FIJA (hombro Ø25 + DIN 472-28), interior LIBRE. 3 × Ø5.5 (y = +10, +40, +70).', fontsize=7.4)
a.set_aspect('equal'); a.set_xlim(-18, 175); a.set_ylim(-44, 82); a.axis('off'); a.set_title('Vista lateral (pieza monolítica)', fontsize=9)
a = axs[1]
rr(a, 0, 40, -6, 61, CK, 0.5)
a.add_patch(Circle((20, 41), 14, fc='white', ec='k', lw=0.8))
hdim(a, 0, 40, 65, '40'); vdim(a, 27, 55, 44, 'Ø28 H7'); vdim(a, 0, 41, -5, '41', left=True)
a.set_aspect('equal'); a.set_xlim(-16, 62); a.set_ylim(-14, 75); a.axis('off'); a.set_title('Vista frontal de pared (x–z)', fontsize=9)
a = axs[2]
rr(a, 0, 40, 0, 148, CK, 0.32); rr(a, 0, 40, 102, 112, CK, 0.72); rr(a, 0, 40, 138, 148, CK, 0.72)
for xb in (10, 40, 70):
    a.add_patch(Circle((20, xb), 2.75, fc='white', ec='k', lw=0.6))
hdim(a, 0, 40, 152, '40'); vdim(a, 0, 148, 44, '148')
a.set_aspect('equal'); a.set_xlim(-10, 62); a.set_ylim(-10, 165); a.axis('off'); a.set_title('Vista superior (x–y)', fontsize=9)
fig.suptitle('Soporte monolítico de rodamientos y placa puente trasera · 6061-T6 (1 pieza por lado) · 2 piezas', fontsize=10)
plt.tight_layout(); plt.savefig('T1_soporte_rodamientos.png', dpi=150); plt.close()

# ======================= SEMIEJE TRASERO LISO Ø12 (113 mm, SIN RANURA EXTERIOR) =======================
fig, ax = plt.subplots(figsize=(14.5, 5.0))
x = 0
for L, d, lbl in ((13, 12, 'acople'), (5, 12, 'DIN 471\n(M=0)'), (8, 12, '6001 libre'), (26, 12, 'casquillo int.\n(Ø12.2×Ø16)'),
                  (8, 12, '6001 fijo'), (23, 12, 'casquillo ext.\n(sin ranura)'), (16, 12, 'brida\n(chav. 4×4×16)'), (14, 12, 'M12×1.75')):
    rr(ax, x, x + L, -d / 2, d / 2, '#9aa5b1', 0.6)
    if L >= 6:
        hdim(ax, x, x + L, d / 2 + 3, '%g' % L)
    ax.text(x + L / 2, -d / 2 - 4, lbl, ha='center', va='top', fontsize=7.2)
    x += L
ax.plot([18, 18], [-7.5, 7.5], 'r-', lw=1.6)  # marca ranura DIN 471-12 en zona M=0
hdim(ax, 0, x, 18, 'total %g mm' % x)
ax.text(0, -23, 'AISI 1045, Ø12 k5/h6 LISO en toda la zona de flexión (se elimina la ranura DIN 471 exterior para fatiga: nf = 2.24 comb. lat.).\n'
        'Anillo DIN 471-12 únicamente en y = −24 mm (M = 0); dos casquillos tubulares Ø12.2×Ø16 (26 y 23 mm) transmiten el apriete de la tuerca DIN 985 M12.', fontsize=7.7, va='top')
ax.set_aspect('equal'); ax.set_xlim(-5, 124); ax.set_ylim(-36, 26); ax.axis('off')
ax.set_title('Semieje trasero liso Ø12 (montaje fijo-libre sin entalla exterior, 113 mm) · AISI 1045 · 2 piezas', fontsize=10)
plt.tight_layout(); plt.savefig('T2_semieje.png', dpi=150); plt.close()

# ======================= BRIDA TRASERA (centrador Ø25 x 10 + 4 x M4 en PCD 40) =======================
fig, axs = plt.subplots(1, 2, figsize=(13, 6.5))
a = axs[0]
rr(a, 0, 6, -28, 28, CA, 0.6); rr(a, 6, 16, -12.5, 12.5, CA, 0.6); rr(a, 0, 16, -6, 6, 'white', 1)
for zz in (-20, 20):
    rr(a, 0, 6, zz - 2.25, zz + 2.25, 'white', 1)
hdim(a, 0, 6, 31, '6'); hdim(a, 6, 16, 31, '10'); hdim(a, 0, 16, 38, '16')
vdim(a, -28, 28, -8, 'Ø56', left=True); vdim(a, -12.5, 12.5, 19, 'Ø25 g6')
a.annotate('agujero Ø12 H7\ncon chavetero 4 × 1.8', xy=(11, -4), xytext=(24, -24), fontsize=7.8, arrowprops=dict(arrowstyle='-', lw=0.5))
a.text(-10, -40, 'El centrador Ø25 g6 × 10 mm entra en el agujero Ø25 del núcleo de 10 mm;\nel disco Ø56 × 6 apoya contra el núcleo y se fija con 4 × M4 (PCD 40).', fontsize=7.6, va='top')
a.set_aspect('equal'); a.set_xlim(-18, 64); a.set_ylim(-54, 46); a.axis('off'); a.set_title('Corte axial', fontsize=9)
a = axs[1]
a.add_patch(Circle((0, 0), 28, fc=CA, ec='k', lw=0.8, alpha=0.6))
a.add_patch(Circle((0, 0), 20, fc='none', ec='0.4', lw=0.5, ls='-.'))
a.add_patch(Circle((0, 0), 6, fc='white', ec='k', lw=0.8))
for ang in (0, 90, 180, 270):
    a.add_patch(Circle((20 * math.cos(math.radians(ang)), 20 * math.sin(math.radians(ang))), 2.25, fc='white', ec='k', lw=0.6))
a.add_patch(Rectangle((-2, 5), 4, 2.5, fc='white', ec='k', lw=0.6))
hdim(a, -20, 20, 33, 'PCD 40'); a.text(31, 0, '4 × Ø4.5 a 90°\n(M4 al núcleo)', fontsize=7.8, va='center')
a.set_aspect('equal'); a.set_xlim(-34, 62); a.set_ylim(-36, 42); a.axis('off'); a.set_title('Vista frontal', fontsize=9)
fig.suptitle('Brida de arrastre trasera · 6061-T6 · 2 piezas\nCentrador Ø25 g6 × 10 mm, agujero Ø12 H7 con chaveta 4 × 4 × 16 mm (l_ef = 12) y 4 × M4 en PCD 40', fontsize=10)
plt.tight_layout(); plt.savefig('BRIDAS_rueda.png', dpi=150); plt.close()
print('traccion ok')
