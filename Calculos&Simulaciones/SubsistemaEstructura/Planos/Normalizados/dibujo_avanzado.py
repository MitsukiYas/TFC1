"""Utilidades para dibujar vistas proyectadas (HLR) en una hoja Sheet de plano_pucp.

- Transformacion de vista: escala, giro y traslado del modelo 2D al papel, con interrupcion
  opcional (vista interrumpida, clase 1): se elimina una banda vertical [b0, b1] del modelo y
  la parte superior se baja dejando una separacion `gap` en el papel.
- Recorte de polilineas y poligonos por rectangulos (para interrupciones y vistas de detalle).
- Achurado con cualquier angulo y separacion (piezas contiguas con achurado distinto, clase 2).
- Cota alineada con cualquier direccion (ISO 129).
"""
import math

from matplotlib.patches import PathPatch
from matplotlib.path import Path as MPath

from plano_pucp import THICK, THIN


class View:
    def __init__(self, ox, oy, scale, u0=0.0, v0=0.0, rot=0.0, brk=None, gap=6.0):
        """(u0, v0) del modelo se ubica en (ox, oy) del papel; rot en grados (antihorario);
        brk = (b0, b1) banda del modelo (en la coordenada vertical, antes de girar) a eliminar."""
        self.ox, self.oy, self.s, self.u0, self.v0 = ox, oy, scale, u0, v0
        self.c, self.sn = math.cos(math.radians(rot)), math.sin(math.radians(rot))
        self.brk, self.gap = brk, gap

    def shift(self, v):
        if self.brk and v >= self.brk[1]:
            return v - (self.brk[1] - self.brk[0]) + self.gap / self.s
        return v

    def __call__(self, u, v):
        v = self.shift(v)
        du, dv = u - self.u0, v - self.v0
        return (self.ox + self.s * (du * self.c - dv * self.sn), self.oy + self.s * (du * self.sn + dv * self.c))

    def pieces(self):
        """Bandas del modelo que se dibujan (lista de (vmin, vmax))."""
        if not self.brk:
            return [(-1e9, 1e9)]
        return [(-1e9, self.brk[0]), (self.brk[1], 1e9)]


def _clip_seg_band(p, q, lo, hi):
    """Recorta el segmento pq a lo <= v <= hi (coordenada 1). Devuelve None o el segmento."""
    (u1, v1), (u2, v2) = p, q
    t0, t1 = 0.0, 1.0
    dv = v2 - v1
    for bound, sign in ((lo, 1), (hi, -1)):
        if abs(dv) < 1e-12:
            if (v1 - bound) * sign < 0:
                return None
            continue
        t = (bound - v1) / dv
        if sign * dv > 0:
            t0 = max(t0, t)
        else:
            t1 = min(t1, t)
    if t0 > t1:
        return None
    return ((u1 + (u2 - u1) * t0, v1 + dv * t0), (u1 + (u2 - u1) * t1, v1 + dv * t1))


def clip_poly_band(poly, lo, hi):
    out = []
    for i in range(len(poly) - 1):
        seg = _clip_seg_band(poly[i], poly[i + 1], lo, hi)
        if seg is None:
            if out and out[-1]:
                out.append([])
            continue
        if not out or not out[-1]:
            out.append([seg[0], seg[1]])
        elif math.dist(out[-1][-1], seg[0]) < 1e-9:
            out[-1].append(seg[1])
        else:
            out.append([seg[0], seg[1]])
    return [o for o in out if len(o) >= 2]


def sh_clip(poly, inside, intersect):
    """Sutherland-Hodgman contra un semiplano."""
    out = []
    n = len(poly)
    for i in range(n):
        cur, prev = poly[i], poly[i - 1]
        if inside(cur):
            if not inside(prev):
                out.append(intersect(prev, cur))
            out.append(cur)
        elif inside(prev):
            out.append(intersect(prev, cur))
    return out


def clip_region_band(poly, lo, hi):
    def ix(bound):
        return lambda a, b: (a[0] + (b[0] - a[0]) * (bound - a[1]) / (b[1] - a[1]), bound)
    p = sh_clip(poly, lambda q: q[1] >= lo, ix(lo))
    if len(p) < 3:
        return []
    p = sh_clip(p, lambda q: q[1] <= hi, ix(hi))
    return p if len(p) >= 3 else []


def clip_region_box(poly, box):
    """Recorta un poligono a la caja (umin, vmin, umax, vmax) en coordenadas del modelo."""
    umin, vmin, umax, vmax = box
    p = clip_region_band(poly, vmin, vmax)
    if not p:
        return []
    sw = [(v, u) for u, v in p]
    q = clip_region_band(sw, umin, umax)
    return [(u, v) for v, u in q] if q else []


def clip_poly_box(poly, box):
    umin, vmin, umax, vmax = box
    res = []
    for part in clip_poly_band(poly, vmin, vmax):
        sw = [(v, u) for u, v in part]
        for q in clip_poly_band(sw, umin, umax):
            res.append([(u, v) for v, u in q])
    return res


def draw_lines(sh, lines, view, lw=THICK, ls="-", box=None):
    for l in lines:
        segs = [l] if box is None else clip_poly_box(l, box)
        for seg in segs:
            for lo, hi in view.pieces():
                for part in clip_poly_band(seg, lo, hi):
                    sh.line([view(*p) for p in part], lw, ls)


def hatch_regions(sh, regions, view, angle=45, spacing=2.5, box=None):
    """regions: lista de [exterior, agujeros...] en coordenadas del modelo."""
    paper_regions = []
    for reg in regions:
        for lo, hi in view.pieces():
            polys = []
            for k, poly in enumerate(reg):
                p = clip_region_band(poly, lo, hi)
                if box is not None and p:
                    p = clip_region_box(p, box)
                if p:
                    polys.append([view(*q) for q in p])
                elif k == 0:
                    break
            if polys:
                paper_regions.append(polys)
    for polys in paper_regions:
        _hatch_paper(sh, polys, angle, spacing)


def _signed_area(poly):
    return 0.5 * sum(poly[i - 1][0] * poly[i][1] - poly[i][0] * poly[i - 1][1] for i in range(len(poly)))


def _hatch_paper(sh, polys, angle, spacing):
    verts, codes = [], []
    for k, poly in enumerate(polys):
        p = list(poly)
        if (_signed_area(p) > 0) == (k > 0):           # exterior antihorario, agujeros horario
            p = p[::-1]
        verts += p + [p[0]]
        codes += [MPath.MOVETO] + [MPath.LINETO] * (len(p) - 1) + [MPath.CLOSEPOLY]
    clip = PathPatch(MPath(verts, codes), facecolor="none", edgecolor="none")
    sh.ax.add_patch(clip)
    xs = [q[0] for q in polys[0]]
    ys = [q[1] for q in polys[0]]
    cx, cy = (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2
    R = math.hypot(max(xs) - min(xs), max(ys) - min(ys)) / 2 + 1
    d = (math.cos(math.radians(angle)), math.sin(math.radians(angle)))
    nrm = (-d[1], d[0])
    k = -R
    while k <= R:
        p0 = (cx + nrm[0] * k - d[0] * R, cy + nrm[1] * k - d[1] * R)
        p1 = (cx + nrm[0] * k + d[0] * R, cy + nrm[1] * k + d[1] * R)
        ln, = sh.ax.plot([p0[0], p1[0]], [p0[1], p1[1]], color="k", lw=THIN)
        ln.set_clip_path(clip)
        k += spacing


def adim(sh, p1, p2, off, s, inside=True, h=3.5, tpos=0.5, ext_from=None):
    """Cota alineada entre p1 y p2 (papel). off: desplazamiento perpendicular (signo = lado).
    ext_from: puntos de origen de las lineas auxiliares (por defecto p1 y p2)."""
    dx, dy = p2[0] - p1[0], p2[1] - p1[1]
    L = math.hypot(dx, dy)
    ux, uy = dx / L, dy / L
    nx, ny = -uy, ux
    q1 = (p1[0] + nx * off, p1[1] + ny * off)
    q2 = (p2[0] + nx * off, p2[1] + ny * off)
    sg = 1 if off > 0 else -1
    for a, q in zip(ext_from or (p1, p2), (q1, q2)):
        e0 = (a[0] + nx * sg * 1.0, a[1] + ny * sg * 1.0) if math.dist(a, q) > 1.5 else a
        sh.line([e0, (q[0] + nx * sg * 2, q[1] + ny * sg * 2)], THIN)
    if inside:
        sh.line([q1, q2], THIN)
        sh.arrow(q1, (-ux, -uy))
        sh.arrow(q2, (ux, uy))
    else:
        sh.line([(q1[0] - ux * 7, q1[1] - uy * 7), (q2[0] + ux * 7, q2[1] + uy * 7)], THIN)
        sh.arrow(q1, (ux, uy))
        sh.arrow(q2, (-ux, -uy))
    ang = math.degrees(math.atan2(uy, ux))
    if ang > 90.01 or ang <= -90:
        ang -= 180
    tx = q1[0] + (q2[0] - q1[0]) * tpos
    ty = q1[1] + (q2[1] - q1[1]) * tpos
    # cifra del lado exterior de la linea de cota (arriba o a la izquierda segun su orientacion)
    a = math.radians(ang)
    px, py = -math.sin(a), math.cos(a)
    sh.ax.text(tx + px * 0.8, ty + py * 0.8, s, fontsize=sh_fs(h), rotation=ang, ha="center", va="bottom",
               rotation_mode="anchor")


def sh_fs(h):
    from plano_pucp import fs
    return fs(h)


def wavy_paper(p0, p1, amp=0.8, waves=1.5, n=40):
    dx, dy = p1[0] - p0[0], p1[1] - p0[1]
    L = math.hypot(dx, dy)
    nx, ny = -dy / L, dx / L
    return [(p0[0] + dx * i / n + nx * amp * math.sin(2 * math.pi * waves * i / n),
             p0[1] + dy * i / n + ny * amp * math.sin(2 * math.pi * waves * i / n)) for i in range(n + 1)]


def weld_symbol(sh, arrows, knee, length=26, z="z3", around=True, tail="A", side="arrow", direction=1):
    """Simbolo de soldadura ISO 2553, sistema B (clase 6): filete del lado de la flecha (debajo
    de la linea de referencia), garganta/lado a la izquierda, simbolo de soldadura perimetral en el
    quiebre y cola cerrada con referencia a la nota del procedimiento."""
    for a in arrows:
        sh.line([a, knee], THIN)
        sh.arrow(a, (a[0] - knee[0], a[1] - knee[1]), size=3)
    x0, y0 = knee
    d = direction
    xe = x0 + d * length
    sh.line([(x0, y0), (xe, y0)], THIN)
    if around:
        sh.circle((x0, y0), 3.0, THIN)
    # triangulo de filete bajo la linea (lado de la flecha), cateto vertical a la izquierda;
    # la cota del lado (z3) va a la izquierda del simbolo
    xl, xr = min(x0, xe), max(x0, xe)
    tx = xl + (12 if d > 0 else 14)
    sh.line([(tx, y0), (tx, y0 - 3.5), (tx + 3.5, y0), (tx, y0)], THIN)
    sh.text(tx - 1.2, y0 - 3.6, z, 2.5, ha="right", va="bottom")
    # cola cerrada con referencia al procedimiento (nota)
    k = d
    sh.line([(xe, y0), (xe + k * 3.5, y0 + 3), (xe + k * 9.5, y0 + 3), (xe + k * 9.5, y0 - 3),
             (xe + k * 3.5, y0 - 3), (xe, y0)], THIN)
    sh.text(xe + k * 6.5, y0, tail, 2.5, va="center")


def balloon(sh, p_obj, center, n, r=4.0):
    """Globo de referencia de subpieza (circulo fino con numero) y linea de referencia con punto."""
    dx, dy = p_obj[0] - center[0], p_obj[1] - center[1]
    L = math.hypot(dx, dy)
    sh.line([(center[0] + dx / L * r, center[1] + dy / L * r), p_obj], THIN)
    sh.ax.add_patch(__import__("matplotlib").patches.Circle(p_obj, 0.6, color="k"))
    sh.circle(center, 2 * r, THIN)
    sh.text(center[0], center[1], str(n), 3.5, va="center")


def table(sh, x, y_top, cols, rows, h=2.5, row_h=6.0, title=None):
    """Tabla simple (lista de subpiezas). cols = [(titulo, ancho)], rows = listas de textos."""
    from plano_pucp import MM2PT
    lw = 0.35 * MM2PT
    W = sum(w for _, w in cols)
    y = y_top
    if title:
        sh.text(x, y + 1.5, title, 3.5, ha="left", va="bottom")
    allrows = [[c for c, _ in cols]] + rows
    for i, r in enumerate(allrows):
        y1 = y - row_h
        sh.line([(x, y), (x + W, y)], lw)
        cx = x
        for (c, w), txt in zip(cols, r):
            sh.text(cx + 1.2, (y + y1) / 2, txt, h, ha="left", va="center")
            cx += w
        y = y1
    sh.line([(x, y), (x + W, y)], lw)
    cx = x
    for _, w in cols + [("", 0)]:
        sh.line([(cx, y_top), (cx, y)], lw)
        cx += w
    return y
