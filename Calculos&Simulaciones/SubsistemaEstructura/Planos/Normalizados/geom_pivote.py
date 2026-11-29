"""Geometria de K1 (mangueta soldada) y F2 (soporte de pivote soldado) por subpiezas.

Reproduce exactamente las operaciones de ../generar_step_pivote_mangueta.py (fuente de los STEP),
pero conserva cada subpieza por separado (ya mecanizada) para poder achurarlas con direcciones
distintas en los cortes. No exporta ni sobrescribe los STEP.

Sistema de coordenadas del script: x = 0 plano medio del pivote; y negativo hacia afuera
(rueda en y = -100, cara exterior del poste en y = 0); z = 0 cara inferior del bastidor.
"""
import math

import cadquery as cq

KPI = 15.1
RAD = math.radians(KPI)
s_, c_ = math.sin(RAD), math.cos(RAD)
t_ = math.tan(RAD)
yax = lambda z: -100.0 + (z + 59.0) * t_
P0 = (yax(150.0), 150.0)


def L2G(v, u):
    return (P0[0] + v * c_ + u * s_, P0[1] - v * s_ + u * c_)


def v_at_y(y_plane, u):
    return (y_plane - P0[0] - u * s_) / c_


kp_plane = cq.Plane(origin=(0.0, P0[0], P0[1]), xDir=(1.0, 0.0, 0.0), normal=(0.0, s_, c_))
yz_plane = cq.Plane(origin=(0.0, 0.0, 0.0), xDir=(0.0, 1.0, 0.0), normal=(1.0, 0.0, 0.0))


def extrude_yz_sym(pts_yz, width_x):
    return cq.Workplane(yz_plane).polyline(pts_yz).close().extrude(width_x / 2.0, both=True)


def kp_cyl(r, u0, u1):
    return cq.Workplane(kp_plane).workplane(offset=u0).circle(r).extrude(u1 - u0)


def kp_box(x0, x1, v0, v1, u0, u1):
    return (cq.Workplane(kp_plane).workplane(offset=u0).center((x0 + x1) / 2.0, (v0 + v1) / 2.0)
            .rect(x1 - x0, v1 - v0).extrude(u1 - u0))


def k1_parts():
    sp = cq.Plane(origin=(0.0, -73.0, 41.0), xDir=(1.0, 0.0, 0.0), normal=(0.0, 1.0, 0.0))
    parts = {
        "1 Cilindro de espiga": cq.Workplane(sp).circle(9.0).extrude(20.0),
        "2 Barra vertical": extrude_yz_sym([(-71.0, 47.0), (-63.0, 47.0), (-63.0, 201.0), (-71.0, 201.0)], 14.0),
        "3 Brazo inferior": extrude_yz_sym(
            [L2G(v_at_y(-67.0, 9.0), 9.0), L2G(-6.0, 9.0), L2G(-6.0, 15.0), L2G(v_at_y(-67.0, 15.0), 15.0)], 14.0),
        "4 Brazo superior": extrude_yz_sym(
            [L2G(v_at_y(-67.0, 37.0), 37.0), L2G(-6.0, 37.0), L2G(-6.0, 43.0), L2G(v_at_y(-67.0, 43.0), 43.0)], 14.0),
        "5 Cilindro inferior": kp_cyl(8.0, 7.0, 17.0),
        "6 Cilindro superior": kp_cyl(8.0, 35.0, 45.0),
    }
    cuts = (cq.Workplane(sp).workplane(offset=-1.0).circle(5.0).extrude(22.0)
            .union(kp_cyl(5.0, 6.0, 18.0)).union(kp_cyl(4.0, 34.0, 46.0))
            .union(cq.Workplane(kp_plane).workplane(offset=44.5).circle(4.0).workplane(offset=0.5).circle(4.5).loft())
            .union(cq.Workplane(kp_plane).workplane(offset=34.0).center(0.0, 2.5).rect(2.0, 5.0).extrude(12.0)))
    return order_and_cut(parts, cuts)


def f2_parts():
    parts = {
        "1 Alma": extrude_yz_sym([(-6.0, -4.0), (0.0, -4.0), (0.0, 230.0), (-6.0, 230.0)], 24.0),
        "2 Labio inferior": extrude_yz_sym([(0.0, -4.0), (20.0, -4.0), (20.0, 0.0), (0.0, 0.0)], 24.0),
        "3 Brazo inferior": extrude_yz_sym(
            [L2G(5.0, -3.0), L2G(v_at_y(-4.0, -3.0), -3.0), L2G(v_at_y(-4.0, 3.0), 3.0), L2G(5.0, 3.0)], 16.0),
        "4 Brazo superior": extrude_yz_sym(
            [L2G(7.0, 49.2), L2G(v_at_y(-4.0, 49.2), 49.2), L2G(v_at_y(-4.0, 55.2), 55.2), L2G(7.0, 55.2)], 16.0),
        "5 Pestaña de tope (+x)": kp_box(7.8, 21.0, 4.0, 12.5, -3.0, 3.0).union(kp_box(12.0, 21.0, -9.5, 4.5, -3.0, 3.0)),
        "6 Pestaña de tope (-x)": kp_box(-21.0, -7.8, 4.0, 12.5, -3.0, 3.0).union(kp_box(-21.0, -12.0, -9.5, 4.5, -3.0, 3.0)),
        "7 Cilindro inferior": kp_cyl(7.0, -6.0, 6.0),
        "8 Cilindro superior": kp_cyl(9.0, 46.2, 58.2),
        "9 Puente del servo": kp_box(-22.0, 22.0, -9.0, 9.0, 54.2, 58.2),
    }
    whp = cq.Plane(origin=(0.0, -7.0, 0.0), xDir=(1.0, 0.0, 0.0), normal=(0.0, 1.0, 0.0))
    cuts = kp_cyl(4.0, -7.0, 7.0).union(kp_cyl(6.0, 45.0, 59.5))
    for zb in (10.0, 60.0, 110.0, 175.0, 215.0):
        cuts = cuts.union(cq.Workplane(whp).center(0.0, zb).circle(2.75).extrude(8.0))
    for xm in (-17.0, 17.0):
        cuts = cuts.union(cq.Workplane(kp_plane).workplane(offset=53.5).center(xm, 0.0).circle(1.65).extrude(5.5))
    for xd, vd in ((-18.0, 6.0), (18.0, -6.0)):
        cuts = cuts.union(cq.Workplane(kp_plane).workplane(offset=53.5).center(xd, vd).circle(1.50).extrude(5.5))
    stp = cq.Plane(origin=(0.0, P0[0], P0[1]), xDir=(1.0, 0.0, 0.0), normal=(0.0, c_, -s_))
    for xs in (-17.5, 17.5):
        cuts = cuts.union(cq.Workplane(stp).workplane(offset=-11.0).center(xs, 0.0).circle(1.65).extrude(25.0))
    return order_and_cut(parts, cuts)


def order_and_cut(parts, cuts):
    """Asigna cada volumen solapado a una sola subpieza (la de mayor prioridad) y aplica los cortes."""
    out, taken = {}, None
    prio = sorted(parts, key=lambda k: ("Cilindro" not in k, k))   # los cilindros conservan su volumen completo
    for k in prio:
        p = parts[k]
        if taken is not None:
            p = p.cut(taken)
        p = p.cut(cuts)
        out[k] = p
        taken = parts[k] if taken is None else taken.union(parts[k])
    return dict(sorted(out.items(), key=lambda kv: int(kv[0].split()[0])))


def union_all(parts):
    it = iter(parts.values())
    u = next(it)
    for p in it:
        u = u.union(p)
    return u
