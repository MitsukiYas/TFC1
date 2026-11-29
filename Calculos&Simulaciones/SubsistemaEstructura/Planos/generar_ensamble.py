# Ensamble de la estructura optimizada (504): BOM y vistas con nombres descriptivos. Coordenadas en mm.
# Actualización 2026-11-19:
#   - Se elimina el travesaño trasero descolgado E5 (z = -20..0); se reemplaza por un travesaño interior
#     enrasado (360 mm, z = 0..20) + placas puente inferiores de 6 mm (z = -6..0) -> despeje trasero 53 mm.
#   - Soporte de motor en L compactado a 20 mm sobre el larguero inferior (brida en y = 20 / 380);
#     motores CHP-42GP-775-02 con encoder (158 mm de la punta del eje a la base según la ficha -> 88 mm libres entre ambos).
#   - Soportes de rodamientos traseros compactos (46 mm, fijo-libre) y ruedas PS200x50/2RS K12 N40.
#   - Perfil V-slot 2020 Alux (0.429 kg/m), longitud total de corte: 6320 mm (2.71 kg).
# x: 0 = cara trasera -> 500 delante; y: 0 = lado izquierdo -> 400; z: 0 = cara inferior del bastidor.
import os, csv, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

os.chdir(os.path.dirname(os.path.abspath(__file__)))

G = {
    'perfil': '#8a93a3',
    'puente': '#8e6fc1',
    'propia': '#1d9e75',
    'ref': '#e8b04b',
    'ref2': '#d9534f',
    'rueda': '#555555',
}
M = []  # (id, x0, x1, y0, y1, z0, z1, grupo, alpha)


def add(i, x0, x1, y0, y1, z0, z1, g, a=1.0):
    M.append((i, x0, x1, y0, y1, z0, z1, g, a))


# Largueros exteriores 500 (inferiores y superiores)
for z0 in (0, 240):
    for y0 in (0, 380):
        add('Larguero', 0, 500, y0, y0 + 20, z0, z0 + 20, 'perfil')
# Postes 220
for x0 in (0, 480):
    for y0 in (0, 380):
        add('Poste', x0, x0 + 20, y0, y0 + 20, 20, 240, 'perfil')
# Travesaños 360: extremos sup./inf. (4), batería (2 en x=150, 350) y eje trasero enrasado (1 en x=50)
for z0 in (0, 240):
    for x0 in (0, 480):
        add('Travesaño', x0, x0 + 20, 20, 380, z0, z0 + 20, 'perfil')
for x0 in (40, 140, 340):
    add('Travesaño', x0, x0 + 20, 20, 380, 0, 20, 'perfil')
# Largueros de elevación 460 (planos medios de la base en y = 80.5 y 319.5)
for yc in (80.5, 319.5):
    add('Larg. elev.', 20, 480, yc - 10, yc + 10, 240, 260, 'perfil')

# Placas puente inferiores traseras (6061-T6, 40 x 6 mm, z = -6..0) + soportes de rodamientos compactos (46 mm)
add('Puente tras.', 30, 70, -68, 80, -6, 0, 'puente')
add('Puente tras.', 30, 70, 320, 468, -6, 0, 'puente')
for y_base, y_w1, y_w2 in ((-68, -68, -32), (422, 422, 458)):
    add('Sop. rod.', 30, 70, y_base, y_base + 46, 0, 6, 'propia')
    add('Sop. rod.', 30, 70, y_w1, y_w1 + 10, 6, 61, 'propia')
    add('Sop. rod.', 30, 70, y_w2, y_w2 + 10, 6, 61, 'propia')

# Soportes de motor en L (izq. y der., 20 mm de apoyo sobre larguero inferior, ala vertical 4 mm en y = 16..20 / 380..384)
add('Sop. motor', 20, 86, 0, 20, 20, 24, 'propia'); add('Sop. motor', 20, 86, 16, 20, 24, 70, 'propia')
add('Sop. motor', 20, 86, 380, 400, 20, 24, 'propia'); add('Sop. motor', 20, 86, 380, 384, 24, 70, 'propia')

# Soportes de pivote delantero soldados en acero AISI 1018 HR (alma 24x6 hasta z = 230, 5 x M5x10, 390 g/lado)
for sg, y0 in ((1, 0), (-1, 400)):
    def yy(a, b):
        return (y0 + sg * a, y0 + sg * b) if sg == 1 else (y0 + sg * b, y0 + sg * a)
    add('Sop. pivote', 478, 502, *yy(-6, 0), -4, 230, 'propia')
    add('Sop. pivote', 478, 502, *yy(0, 20), -4, 0, 'propia')
    add('Sop. pivote', 482, 498, *yy(-50, -6), 137, 156, 'propia')
    add('Sop. pivote', 468, 512, *yy(-39, -4), 192, 207, 'propia')
    add('R', 470, 510, *yy(-35, -5), 216, 256, 'ref2', 0.35)

# Soportes de gabinete en L (Cubo S) y placa base de batería (Cubo D)
add('Sop. gab.', 90, 340, 0, 123, 20, 23, 'propia'); add('Sop. gab.', 90, 340, 120, 123, 23, 206, 'propia', 0.55)
add('Sop. gab.', 90, 340, 277, 400, 20, 23, 'propia'); add('Sop. gab.', 90, 340, 277, 280, 23, 206, 'propia', 0.55)
add('Placa bat.', 135, 365, 130, 270, 20, 24, 'propia')

# Referencias (gabinetes, motores CHP-42GP-775-02 con encoder (158 mm desde la punta del eje), ruedas Ø200 x 40 mm)
add('R', 90, 340, 20, 120, 29, 204, 'ref', 0.25); add('R', 90, 340, 280, 380, 29, 204, 'ref', 0.25)
add('R', 150, 350, 140, 260, 24, 110, 'ref', 0.25)
add('R', 29, 71, 20, 156, 20, 62, 'ref2', 0.35); add('R', 29, 71, 244, 380, 20, 62, 'ref2', 0.35)
for xc, w in ((50, 40), (490, 40)):
    for yc in (-100, 500):
        add('W', xc - 100, xc + 100, yc - w / 2, yc + w / 2, -59, 141, 'rueda', 0.12)


def caras(x0, x1, y0, y1, z0, z1):
    v = [(x0, y0, z0), (x1, y0, z0), (x1, y1, z0), (x0, y1, z0), (x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)]
    f = [[0, 1, 2, 3], [4, 5, 6, 7], [0, 1, 5, 4], [2, 3, 7, 6], [1, 2, 6, 5], [0, 3, 7, 4]]
    return [[v[i] for i in q] for q in f]


fig = plt.figure(figsize=(13.5, 10)); ax = fig.add_subplot(111, projection='3d')
for i, x0, x1, y0, y1, z0, z1, g, a in M:
    ax.add_collection3d(Poly3DCollection(caras(x0, x1, y0, y1, z0, z1), facecolor=G[g],
                                         edgecolor='k' if (a == 1 or g in ('propia', 'puente')) else 'none', linewidths=0.3, alpha=a))
for t, x, y, z in [('Poste 2020', -65, -40, 140), ('Puente 6 mm\n+ sop. rod.', 50, -115, -38), ('Sop. pivote', 555, -80, 155)]:
    ax.text(x, y, z, t, fontsize=9.5, weight='bold', color='k')
ax.set_xlim(-80, 620); ax.set_ylim(-150, 550); ax.set_zlim(-70, 285)
ax.set_box_aspect((700, 700, 355)); ax.view_init(elev=24, azim=-58)
ax.set_xlabel('x [mm]'); ax.set_ylabel('y [mm]'); ax.set_zlabel('z [mm]')
ax.legend(handles=[Patch(color=G['perfil'], label='Perfil V-slot 2020 Alux (6.32 m, 2.71 kg)'),
                   Patch(color=G['puente'], label='Soporte monolítico trasero (puente 6 mm + rodamientos, despeje 53 mm)'),
                   Patch(color=G['propia'], label='Soportes propios (6061-T6 / 5052-H32 / AISI 1018 soldado)'),
                   Patch(color=G['ref'], alpha=.4, label='Gabinetes Ensto Cubo S y Cubo D DABP122009G (referencia)'),
                   Patch(color=G['ref2'], alpha=.4, label='Motores CHP-42GP-775-02 y servos RDS3225 (ref.)'),
                   Patch(color=G['rueda'], alpha=.2, label='Ruedas Ø200×40, núcleo 10 mm, 0.75 kg (ref.)')], loc='upper left', fontsize=8.8)
import os
TESIS = os.environ.get('TESIS') == '1'
if not TESIS: ax.set_title('Ensamble optimizado de la estructura (504). Origen: esquina trasera izquierda inferior del bastidor', fontsize=11)
plt.tight_layout(); plt.savefig(r'C:\Users\Mitsuki\Documents\TESIS\Recursos\Imagenes\ImagenesDisenoMecanico\Estr_Ensamble_ISO.png' if TESIS else 'ENSAMBLE_ISO.png', dpi=140, bbox_inches='tight' if TESIS else None); plt.close()


def vista(ax, pi, pj, flip, titulo):
    for i, x0, x1, y0, y1, z0, z1, g, a in M:
        c = {'x': (x0, x1), 'y': (y0, y1), 'z': (z0, z1)}
        a0, a1 = c[pi]; b0, b1 = c[pj]
        ax.add_patch(plt.Rectangle((a0, b0), a1 - a0, b1 - b0, fc=G[g], ec='k' if a == 1 else 'none', lw=0.3,
                                   alpha=a if a < 1 else 0.85))
    ax.set_aspect('equal'); ax.set_title(titulo, fontsize=10)
    if flip:
        ax.invert_yaxis()


def cota(ax, p, q, off, txt, vert=False):
    if vert:
        ax.annotate('', xy=(off, p), xytext=(off, q), arrowprops=dict(arrowstyle='<->', lw=0.8))
        ax.text(off + 8, (p + q) / 2, txt, fontsize=8, va='center')
    else:
        ax.annotate('', xy=(p, off), xytext=(q, off), arrowprops=dict(arrowstyle='<->', lw=0.8))
        ax.text((p + q) / 2, off - 6, txt, fontsize=8, ha='center', va='bottom')


fig, axs = plt.subplots(1, 3, figsize=(18, 7))
vista(axs[0], 'x', 'y', False, 'Planta (x–y), y crece hacia abajo')
axs[0].set_xlim(-130, 690); axs[0].set_ylim(-175, 575)
cota(axs[0], 0, 500, -150, '500'); cota(axs[0], 50, 490, 545, 'ejes 440')
cota(axs[0], 0, 400, -110, '400', True); cota(axs[0], -100, 500, 630, 'vía 600', True)
axs[0].invert_yaxis()
vista(axs[1], 'x', 'z', False, 'Lateral (x–z)')
axs[1].set_xlim(-150, 640); axs[1].set_ylim(-95, 320)
cota(axs[1], 0, 260, -120, '260', True); cota(axs[1], 0, 500, 300, '500')
axs[1].axhline(-59, color='k', lw=1); axs[1].text(-120, -82, 'suelo: 59 mm bajo el bastidor, 53 mm bajo placa puente', fontsize=8)
vista(axs[2], 'y', 'z', False, 'Frontal (y–z)')
axs[2].set_xlim(-150, 560); axs[2].set_ylim(-95, 320)
cota(axs[2], -100, 500, 300, 'vía 600'); cota(axs[2], 0, 400, 275, '400')
axs[2].axhline(-59, color='k', lw=1)
for a in axs:
    a.grid(alpha=.2)
plt.tight_layout(); plt.savefig('ENSAMBLE_VISTAS.png', dpi=140); plt.close()

bom = [
    ('Larguero exterior', 'Perfil V-slot 2020 (Alux 6063-T66 / 6063-T5), corte 500 mm', 'Largueros inferiores y superiores (y = 0 y 380)', 4, 'Alux Profile 2020 (0.429 kg/m)', 'Estándar, corte'),
    ('Poste de esquina', 'Perfil V-slot 2020, corte 220 mm', 'Cuatro esquinas verticales (z = 20 a 240)', 4, 'Alux Profile 2020', 'Estándar, corte'),
    ('Travesaño interior', 'Perfil V-slot 2020, corte 360 mm', 'Extremos sup./inf. (4), batería en x = 150 y 350 (2), eje trasero enrasado en x = 50 (1)', 7, 'Alux Profile 2020', 'Estándar, corte'),
    ('Larguero de elevación', 'Perfil V-slot 2020, corte 460 mm', 'Base del subsistema de elevación (y = 80.5 y 319.5)', 2, 'Alux Profile 2020', 'Estándar, corte'),
    ('Soporte de motor en L', 'Aluminio 6061-T6 mecanizado, 4 mm (66 × 20 × 50 mm)', 'Brida del CHP-42GP-775-02 sobre el larguero inferior (izq. y der., simétricos)', 2, 'Propia', 'Plano F1_soporte_motor'),
    ('Soporte monolítico trasero', 'Aluminio 6061-T6 monolítico (puente 148×40×6 + alojamiento 46×40×61)', 'Una sola pieza: aloja 2 × SKF 6001-2RS y ancla al larguero inferior y travesaño trasero enrasado', 2, 'Propia', 'Plano T1_soporte_rodamientos'),
    ('Soporte de pivote delantero soldado', 'Acero AISI 1018 HR soldado (alma 24×6×234, brazos diag. 16×6, pestañas tope ±36°, cil. Ø14/Ø18, puente 44×18×4 + 2×Ø3 H7; 390 g/lado)', 'Cara exterior del poste delantero (z = −4..230): K2 corto (Loctite 638), GGB BB1012DP4, topes ±36° y base servo (5 × M5×10 por lado)', 2, 'Propia', 'Plano F2_soporte_pivote'),
    ('Soporte de gabinete en L', 'Chapa aluminio 5052-H32 plegada, 3 mm (250 × 123 × 186 mm); 4 × Ø4.5 en 235 × 160', 'Soporte de gabinetes Ensto Cubo S (SPCP182510G, PC, 0.745 kg), elevado 6 mm sobre la base, izq. y der.', 2, 'Propia', 'Plano F3_soporte_gabinete'),
    ('Placa base de batería', 'Chapa aluminio 5052-H32, 4 mm (230 × 140 mm); 4 × M4 roscados en 188 × 90', 'Soporte de gabinete Ensto Cubo D (DABP122009G) sobre travesaños de batería', 1, 'Propia', 'Plano F4_placa_bateria'),
    ('Escuadra L interna', 'Escuadra L universal simple 20×20×14.5, 3 mm', 'Uniones internas: 3 por esquina (24), 2 por extremo de travesaños interiores (12), largueros elevación (8) postes del mecanismo de elevación sobre la base 2040 (3 por poste, 6) y base 2040 a los largueros (3)', 53, 'Naylamp (ID 467)', 'Estándar'),
    ('Placa de unión L externa', 'Placa L de 4 agujeros 60×60×2, 6063-T5, 40 g', 'Refuerzo exterior en caras delantera/trasera (8 esquinas del bastidor)', 8, 'Probots (PRO5665)', 'Estándar'),
    ('Tornillo M5×8 bajo perfil', 'M5 × 8 mm de cabeza baja', 'Escuadras internas (2 por escuadra)', 106, 'Naylamp (ID 474)', 'Estándar'),
    ('Tornillo M5×10', 'M5 × 10 mm ISO 4762 / cabeza cilíndrica', 'Placas L externas (32), soportes de pivote soldados (10), soportes de motor (6), soportes de gabinete (6)', 54, 'Naylamp (ID 475) / ISO 4762', 'Estándar'),
    ('Tornillo M5×12 ISO 4762', 'M5 × 12 mm cabeza cilíndrica, A2-70', 'Soportes monolíticos traseros (3 por lado)', 6, 'ISO 4762', 'Estándar'),
    ('Tornillo M5×10 avellanado', 'M5 × 10 mm avellanado, ISO 10642', 'Placa base de batería a los travesaños de batería', 4, 'ISO 10642', 'Estándar'),
    ('Tuerca en T M5', 'Tuerca en T de inserción M5, acero niquelado (684 N)', 'Una por tornillo M5 del bastidor y soportes', 170, 'Ooznest / Naylamp', 'Estándar'),
    ('Tornillo M4×8 ISO 4762', 'M4 × 8 mm cabeza cilíndrica, A2-70', 'Brida de los motores CHP-42GP-775-02 al soporte de motor (4 por motor)', 8, 'ISO 4762', 'Estándar'),
    ('Fijación Cubo S', 'Tornillo M4 ISO 4762 + arandela + tuerca DIN 934 (largo según espesor de la base del gabinete)', 'Cubo S a la pared del soporte en L (plantilla 235 × 160)', 8, 'ISO 4762 / DIN 934', 'Estándar'),
    ('Fijación del reductor de elevación', 'Tornillo M6 ISO 4762 + tuerca en T M6 (mismas propiedades que la M5, 684 N)', 'Motorreductor de elevación a los perfiles 2040 de la base de elevación', 4, 'ISO 4762', 'Estándar'),
    ('Fijación Cubo D', 'Tornillo M4 ISO 4762 + arandela (roscado en la placa de 4 mm)', 'Cubo D a la placa base de batería (plantilla 188 × 90)', 4, 'ISO 4762', 'Estándar'),
]
with open('BOM_estructura.csv', 'w', newline='', encoding='utf-8-sig') as f:
    w = csv.writer(f); w.writerow(['Pieza', 'Descripción', 'Uso', 'Cantidad', 'Fuente', 'Tipo']); w.writerows(bom)
L = 4 * 500 + 4 * 220 + 7 * 360 + 2 * 460
print('Longitud total de perfil: %d mm (%.2f kg a 0.429 kg/m)' % (L, L * 0.429 / 1000))
