"""
Genera los archivos STEP (ISO 10303-21 B-Rep exacto) individuales de la arquitectura consolidada (v3):
  1. K1_mangueta_soldada.step       (Mangueta soldada AISI 1018 HR, 6 subpiezas, cil. inf. Ø16xØ10 H7, chavetero 2x1.0)
  2. F2_soporte_pivote_soldado.step (Soporte pivote soldado AISI 1018 HR, 9 subpiezas incl. pestañas tope ±36° y guía Ø3 H7)

Sistema de coordenadas (lado izquierdo, consistente con los planos y memorias 09, 10 y 13):
  - x = 0: plano medio del pivote (en el robot global x = 490 mm)
  - y: negativo hacia afuera (rueda en y = -100 mm; cara exterior del poste en y = 0 mm)
  - z: 0 = cara inferior del bastidor; eje de la rueda en z = 41 mm
"""
import os
import math
import cadquery as cq

os.chdir(os.path.dirname(os.path.abspath(__file__)))

KPI = 15.1
RAD = math.radians(KPI)
s_, c_, t_ = math.sin(RAD), math.cos(RAD), math.tan(RAD)
yax = lambda z: -100.0 + (z + 59.0) * t_
P0 = (yax(150.0), 150.0)  # (-43.6075, 150.0)


def L2G(v, u):
    return (P0[0] + v * c_ + u * s_, P0[1] - v * s_ + u * c_)


def v_at_y(y_plane, u):
    return (y_plane - P0[0] - u * s_) / c_


# Plano local del eje del pivote: X = +x global, Y = +V (hacia chasis), Z = +U (a lo largo del eje del pivote)
kp_plane = cq.Plane(origin=(0.0, P0[0], P0[1]), xDir=(1.0, 0.0, 0.0), normal=(0.0, s_, c_))
# Plano YZ centrado en x = 0: X_local = +y global, Y_local = +z global, normal = +x global
yz_plane = cq.Plane(origin=(0.0, 0.0, 0.0), xDir=(0.0, 1.0, 0.0), normal=(1.0, 0.0, 0.0))


def extrude_yz_sym(pts_yz, width_x):
    return (
        cq.Workplane(yz_plane)
        .polyline(pts_yz)
        .close()
        .extrude(width_x / 2.0, both=True)
    )


def kp_cyl(r, u0, u1):
    return (
        cq.Workplane(kp_plane)
        .workplane(offset=u0)
        .circle(r)
        .extrude(u1 - u0)
    )


def kp_box(x0, x1, v0, v1, u0, u1):
    return (
        cq.Workplane(kp_plane)
        .workplane(offset=u0)
        .center((x0 + x1) / 2.0, (v0 + v1) / 2.0)
        .rect(x1 - x0, v1 - v0)
        .extrude(u1 - u0)
    )


# ==============================================================================
# 1. MANGUETA DE DIRECCIÓN SOLDADA K1 (AISI 1018 HR, 6 subpiezas, v3)
# ==============================================================================
# 1a) Cilindro horizontal de espiga Ø18 x 20 (y = -73..-53, z = 41)
spindle_plane = cq.Plane(origin=(0.0, -73.0, 41.0), xDir=(1.0, 0.0, 0.0), normal=(0.0, 1.0, 0.0))
k1_spindle_od = cq.Workplane(spindle_plane).circle(9.0).extrude(20.0)

# 1b) Barra vertical recta 14 x 8 mm (x = -7..7, y = -71..-63, z = 47..201)
k1_bar = extrude_yz_sym([(-71.0, 47.0), (-63.0, 47.0), (-63.0, 201.0), (-71.0, 201.0)], 14.0)

# 1c) Brazos diagonales 14 x 6 mm (inf u = 9..15, sup u = 37..43)
k1_arm_lo = extrude_yz_sym(
    [L2G(v_at_y(-67.0, 9.0), 9.0), L2G(-6.0, 9.0), L2G(-6.0, 15.0), L2G(v_at_y(-67.0, 15.0), 15.0)],
    14.0,
)
k1_arm_hi = extrude_yz_sym(
    [L2G(v_at_y(-67.0, 37.0), 37.0), L2G(-6.0, 37.0), L2G(-6.0, 43.0), L2G(v_at_y(-67.0, 43.0), 43.0)],
    14.0,
)

# 1d) Cilindros torneados del pivote (inf Ø16 x 10 en u=7..17; sup Ø16 x 10 en u=35..45)
k1_cyl_lo_od = kp_cyl(8.0, 7.0, 17.0)
k1_cyl_hi_od = kp_cyl(8.0, 35.0, 45.0)

k1 = (
    k1_spindle_od
    .union(k1_bar)
    .union(k1_arm_lo)
    .union(k1_arm_hi)
    .union(k1_cyl_lo_od)
    .union(k1_cyl_hi_od)
)

# Cortes limpios finales:
# - Taladro espiga Ø10 H7
k1_spindle_bore = cq.Workplane(spindle_plane).workplane(offset=-1.0).circle(5.0).extrude(22.0)
# - Taladro cil. inf. Ø10 H7 (para BB0810DP4) y cil. sup. Ø8 H7 (para K3)
k1_cyl_lo_bore = kp_cyl(5.0, 6.0, 18.0)
k1_cyl_hi_bore = kp_cyl(4.0, 34.0, 46.0)
# - Chaflán superior 0.5x45° en Ø8 H7 (tronco de cono u = 44.5..45.0 de r=4.0 a r=4.5)
k1_top_chamfer = (
    cq.Workplane(kp_plane).workplane(offset=44.5).circle(4.0)
    .workplane(offset=0.5).circle(4.5).loft()
)
# - Chavetero DIN 6885-1 2.0 N9 x t2=1.0 mm en cil. sup.
k1_keyway = (
    cq.Workplane(kp_plane)
    .workplane(offset=34.0)
    .center(0.0, 2.5)
    .rect(2.0, 5.0)
    .extrude(12.0)
)

k1 = k1.cut(k1_spindle_bore).cut(k1_cyl_lo_bore).cut(k1_cyl_hi_bore).cut(k1_top_chamfer).cut(k1_keyway)

# ==============================================================================
# 2. SOPORTE DE PIVOTE DELANTERO SOLDADO F2 (AISI 1018 HR, 9 subpiezas, v3)
# ==============================================================================
# 2a) Alma vertical 24 x 6 x 234 mm (y = -6..0, z = -4..230) + labio inferior 24 x 20 x 4 mm
f2_web_lip = extrude_yz_sym(
    [(-6.0, -4.0), (20.0, -4.0), (20.0, 0.0), (0.0, 0.0), (0.0, 230.0), (-6.0, 230.0)],
    24.0,
)

# 2b) Brazos diagonales 16 x 6 mm (inf u = -3..+3; sup u = 49.2..55.2)
f2_arm_lo = extrude_yz_sym(
    [L2G(5.0, -3.0), L2G(v_at_y(-4.0, -3.0), -3.0), L2G(v_at_y(-4.0, 3.0), 3.0), L2G(5.0, 3.0)],
    16.0,
)
f2_arm_hi = extrude_yz_sym(
    [L2G(7.0, 49.2), L2G(v_at_y(-4.0, 49.2), 49.2), L2G(v_at_y(-4.0, 55.2), 55.2), L2G(7.0, 55.2)],
    16.0,
)

# 2c) Pestañas tope de dirección regulables ±36° (u = -3..+3, solapadas a lados x=±8 del brazo inf.)
f2_tab_p_back = kp_box(7.8, 21.0, 4.0, 12.5, -3.0, 3.0)
f2_tab_p_nose = kp_box(12.0, 21.0, -9.5, 4.5, -3.0, 3.0)
f2_tab_m_back = kp_box(-21.0, -7.8, 4.0, 12.5, -3.0, 3.0)
f2_tab_m_nose = kp_box(-21.0, -12.0, -9.5, 4.5, -3.0, 3.0)

# 2d) Cilindros torneados (inf Ø14 x 12 en u=-6..+6; sup Ø18 x 12 en u=46.2..58.2)
f2_cyl_lo_od = kp_cyl(7.0, -6.0, 6.0)
f2_cyl_hi_od = kp_cyl(9.0, 46.2, 58.2)

# 2e) Puente superior soldado del servo 44 x 18 x 4 mm (u = 54.2..58.2)
f2_bridge = kp_box(-22.0, 22.0, -9.0, 9.0, 54.2, 58.2)

f2 = (
    f2_web_lip
    .union(f2_arm_lo)
    .union(f2_arm_hi)
    .union(f2_tab_p_back)
    .union(f2_tab_p_nose)
    .union(f2_tab_m_back)
    .union(f2_tab_m_nose)
    .union(f2_cyl_lo_od)
    .union(f2_cyl_hi_od)
    .union(f2_bridge)
)

# Cortes limpios finales:
# - 5 x Ø5.5 en el alma (z = 10, 60, 110, 175, 215)
web_hole_plane = cq.Plane(origin=(0.0, -7.0, 0.0), xDir=(1.0, 0.0, 0.0), normal=(0.0, 1.0, 0.0))
for zb in (10.0, 60.0, 110.0, 175.0, 215.0):
    f2 = f2.cut(cq.Workplane(web_hole_plane).center(0.0, zb).circle(2.75).extrude(8.0))

# - Taladros coaxiales Ø8 H7 (inf) y Ø12 H7 (sup, para BB1012DP4)
f2 = f2.cut(kp_cyl(4.0, -7.0, 7.0)).cut(kp_cyl(6.0, 45.0, 59.5))

# - 2 x Ø3.3 (rosca M4) a x = ±17, v = 0 y 2 x Ø3.0 (pasadores guía Ø3 H7) a (-18, +6) y (+18, -6) en puente servo
for xm in (-17.0, 17.0):
    f2 = f2.cut(cq.Workplane(kp_plane).workplane(offset=53.5).center(xm, 0.0).circle(1.65).extrude(5.5))
for xd, vd in ((-18.0, 6.0), (18.0, -6.0)):
    f2 = f2.cut(cq.Workplane(kp_plane).workplane(offset=53.5).center(xd, vd).circle(1.50).extrude(5.5))

# - 2 x Ø3.3 (rosca M4 para tornillos tope) en pestañas tope (x = ±17.5, u = 0, eje a lo largo de V)
stop_plane = cq.Plane(origin=(0.0, P0[0], P0[1]), xDir=(1.0, 0.0, 0.0), normal=(0.0, c_, -s_))
for xs in (-17.5, 17.5):
    f2 = f2.cut(cq.Workplane(stop_plane).workplane(offset=-11.0).center(xs, 0.0).circle(1.65).extrude(25.0))

# ==============================================================================
# EXPORTACIÓN STEP Y VERIFICACIÓN B-REP
# ==============================================================================
k1_path = os.path.abspath('K1_mangueta_soldada.step')
f2_path = os.path.abspath('F2_soporte_pivote_soldado.step')
cq.exporters.export(k1, k1_path, exportType='STEP')
cq.exporters.export(f2, f2_path, exportType='STEP')

rho = 7.85e-3  # g/mm^3 (AISI 1018 HR)
for name, path in [('K1_mangueta_soldada.step', k1_path), ('F2_soporte_pivote_soldado.step', f2_path)]:
    imp = cq.importers.importStep(path)
    solids = imp.solids().vals()
    val = imp.val()
    vol = val.Volume()
    bb = val.BoundingBox()
    print(f'{name}: solids={len(solids)}, valid={val.isValid()}, '
          f'vol={vol:.1f} mm^3, mass={vol*rho:.1f} g, '
          f'bbox=({bb.xmin:.1f}..{bb.xmax:.1f}, {bb.ymin:.1f}..{bb.ymax:.1f}, {bb.zmin:.1f}..{bb.zmax:.1f})')
