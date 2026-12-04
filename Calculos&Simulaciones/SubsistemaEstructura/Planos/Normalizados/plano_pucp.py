"""Utilidades comunes para planos normalizados en formato A3 con el sello PUCP MTR.

Reglas del curso 1MTR03 (Representacion grafica, PUCP) que se aplican aqui:
- A3 horizontal (ISO 216); marco con margen izquierdo de 20 mm y 10 mm en el resto (ISO 5457).
- Bloque de titulo abajo a la derecha con los campos del sello PUCP MTR (ISO 7200).
- Lineas ISO 128-24, grupo 0,5: gruesa 01.2 = 0,5 mm; fina 01.1 y cadena 04.1 = 0,25 mm.
- Escritura ISO 3098 tipo B aproximada con DejaVu Sans (h = 2,5 / 3,5 / 5 mm).
- Acotado ISO 129, metodo 1; flechas cerradas de 30 grados.
- Achurado 45 grados, 2,5 mm (ISO 128-50); rugosidad ISO 1302.
- Proyeccion del primer diedro (ISO 5456-2), simbolo segun la lamina del curso.
"""
import math

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, PathPatch
from matplotlib.path import Path as MPath

plt.rcParams["lines.scale_dashes"] = False
plt.rcParams["font.family"] = "DejaVu Sans"

MM2PT = 72 / 25.4
CAP = 0.729
THICK = 0.5 * MM2PT
THIN = 0.25 * MM2PT
CHAIN = (0, (8 * MM2PT, 1 * MM2PT, 0.5 * MM2PT, 1 * MM2PT))


def fs(h):
    return h * MM2PT / CAP


class Sheet:
    def __init__(self):
        self.fig = plt.figure(figsize=(420 / 25.4, 297 / 25.4))
        ax = self.fig.add_axes([0, 0, 1, 1])
        ax.set_xlim(0, 420)
        ax.set_ylim(0, 297)
        ax.set_aspect("equal")
        ax.axis("off")
        self.ax = ax
        self.line([(0, 0), (420, 0), (420, 297), (0, 297), (0, 0)], THIN)
        self.line([(20, 10), (410, 10), (410, 287), (20, 287), (20, 10)], 0.7 * MM2PT)

    # ------------------------------------------------------------ primitivas
    def line(self, pts, lw=THICK, ls="-"):
        xs, ys = zip(*pts)
        self.ax.plot(xs, ys, color="k", lw=lw, ls=ls, solid_capstyle="butt")

    def arc(self, c, r, a0, a1, lw=THICK, ls="-", n=None):
        n = n or max(8, int(abs(a1 - a0) / 2))
        pts = [(c[0] + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)),
                c[1] + r * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]
        self.line(pts, lw, ls)

    def circle(self, c, d, lw=THICK, ls="-"):
        self.arc(c, d / 2, 0, 360, lw, ls, n=180)

    def text(self, x, y, s, h=3.5, rot=0, ha="center", va="bottom", **kw):
        self.ax.text(x, y, s, fontsize=fs(h), rotation=rot, ha=ha, va=va, **kw)

    def arrow(self, tip, direction, size=3.0):
        ux, uy = direction
        n = math.hypot(ux, uy)
        ux, uy = ux / n, uy / n
        w = size * math.tan(math.radians(15))
        b = (tip[0] - ux * size, tip[1] - uy * size)
        self.ax.add_patch(Polygon([tip, (b[0] - uy * w, b[1] + ux * w), (b[0] + uy * w, b[1] - ux * w)],
                                  closed=True, color="k", lw=0))

    def centerline(self, p0, p1):
        self.line([p0, p1], THIN, CHAIN)

    # ------------------------------------------------------------ cotas
    def hdim(self, x1, x2, yf1, yf2, yd, s, inside=True, tx=None):
        sgn = 1 if yd > max(yf1, yf2) else -1
        for x, yf in ((x1, yf1), (x2, yf2)):
            self.line([(x, yf + sgn * 1.0), (x, yd + sgn * 2.0)], THIN)
        if inside:
            self.line([(x1, yd), (x2, yd)], THIN)
            self.arrow((x1, yd), (-1, 0))
            self.arrow((x2, yd), (1, 0))
        else:
            self.line([(x1 - 7, yd), (x2 + 7, yd)], THIN)
            self.arrow((x1, yd), (1, 0))
            self.arrow((x2, yd), (-1, 0))
        self.text(tx if tx is not None else (x1 + x2) / 2, yd + 0.8, s)

    def vdim(self, y1, y2, xf1, xf2, xd, s, inside=True, ty=None):
        sgn = 1 if xd > max(xf1, xf2) else -1
        for y, xf in ((y1, xf1), (y2, xf2)):
            self.line([(xf + sgn * 1.0, y), (xd + sgn * 2.0, y)], THIN)
        if inside:
            self.line([(xd, y1), (xd, y2)], THIN)
            self.arrow((xd, y1), (0, -1))
            self.arrow((xd, y2), (0, 1))
        else:
            self.line([(xd, y1 - 7), (xd, y2 + 7)], THIN)
            self.arrow((xd, y1), (0, 1))
            self.arrow((xd, y2), (0, -1))
        self.text(xd - 0.8, ty if ty is not None else (y1 + y2) / 2, s, rot=90, ha="right", va="center")

    def half_vdim(self, x, y_edge, y_axis, s, over=6.0, ty=None):
        """Cota de diametro en media seccion: una sola flecha y la linea pasa el eje."""
        d = 1 if y_axis > y_edge else -1
        y_end = y_axis + d * over
        self.line([(x, y_edge), (x, y_end)], THIN)
        self.arrow((x, y_edge), (0, -d))
        self.text(x - 0.8, ty if ty is not None else (y_edge + y_axis) / 2, s, rot=90, ha="right", va="center")

    def leader(self, p_obj, p_knee, s, h=3.5, ha="right", shelf=None, end="arrow"):
        self.line([p_obj, p_knee], THIN)
        if end == "arrow":
            self.arrow(p_obj, (p_obj[0] - p_knee[0], p_obj[1] - p_knee[1]))
        else:
            self.ax.add_patch(plt.Circle(p_obj, 0.6, color="k"))
        w = shelf if shelf is not None else 0.62 * h * len(s.split("\n")[0]) + 2
        x2 = p_knee[0] + (w if ha == "left" else -w)
        self.line([p_knee, (x2, p_knee[1])], THIN)
        self.text(min(p_knee[0], x2) + 0.5, p_knee[1] + 0.8, s, h, ha="left")
        return min(p_knee[0], x2), max(p_knee[0], x2)

    def ra(self, x, y, value, h=2.5, bar=None, rot=0):
        """Simbolo ISO 1302 con arranque de material; (x, y) es el vertice sobre la superficie."""
        h1, h2 = 1.4 * h, 2.9 * h
        t = math.tan(math.radians(30))
        pts = {"l": (-h1 * t, h1), "r": (h2 * t, h2), "c": (h1 * t, h1)}
        c, s_ = math.cos(math.radians(rot)), math.sin(math.radians(rot))
        P = lambda p: (x + p[0] * c - p[1] * s_, y + p[0] * s_ + p[1] * c)
        self.line([P(pts["l"]), (x, y), P(pts["r"])], THIN)
        self.line([P(pts["l"]), P(pts["c"])], THIN)
        if value:
            w = bar if bar is not None else 0.62 * h * len(value) + 1.5
            e = (pts["r"][0] + w, pts["r"][1])
            self.line([P(pts["r"]), P(e)], THIN)
            tp = P((pts["r"][0] + 0.8, pts["r"][1] - 0.8))
            self.ax.text(tp[0], tp[1], value, fontsize=fs(h), rotation=rot, ha="left", va="top",
                         rotation_mode="anchor")

    def hatch(self, regions, spacing=2.5, angle=45):
        verts, codes = [], []
        for poly in regions:
            verts += list(poly) + [poly[0]]
            codes += [MPath.MOVETO] + [MPath.LINETO] * (len(poly) - 1) + [MPath.CLOSEPOLY]
        clip = PathPatch(MPath(verts, codes), facecolor="none", edgecolor="none")
        self.ax.add_patch(clip)
        xs = [p[0] for r in regions for p in r]
        ys = [p[1] for r in regions for p in r]
        x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
        k = 0.0
        sgn = 1 if angle == 45 else -1
        while k <= (x1 - x0) + (y1 - y0) + spacing:
            if sgn > 0:
                a, b = (x0 - (y1 - y0) + k, y0), (x0 + k + 1, y1 + 1)
            else:
                a, b = (x1 + (y1 - y0) - k, y0), (x1 - k - 1, y1 + 1)
            ln, = self.ax.plot([a[0], b[0]], [a[1], b[1]], color="k", lw=THIN)
            ln.set_clip_path(clip)
            k += spacing

    def section_arrows(self, p_end, d_out, d_view, letter, gap=7.0):
        """Extremo grueso del plano de corte (04.2), flecha 01.2 hacia la vista y letra."""
        p1 = (p_end[0] + d_out[0] * 5, p_end[1] + d_out[1] * 5)
        self.line([p_end, p1], THICK)
        tip = (p1[0] + d_view[0] * gap, p1[1] + d_view[1] * gap)
        self.line([p1, (p1[0] + d_view[0] * (gap - 3), p1[1] + d_view[1] * (gap - 3))], THICK)
        self.arrow(tip, d_view, size=4)
        lx = tip[0] + d_out[0] * 5 - d_view[0] * 1.5
        ly = tip[1] + d_out[1] * 5 - d_view[1] * 1.5
        self.text(lx, ly, letter, 5, ha="center", va="center")

    def frame_gdt(self, x, y, cells, h=3.5):
        """Marco de control de tolerancia geometrica; x, y = esquina inferior izquierda."""
        hgt = 2 * h
        cx = x
        for s in cells:
            w = max(hgt, 0.62 * h * len(s) + 3)
            self.line([(cx, y), (cx + w, y), (cx + w, y + hgt), (cx, y + hgt), (cx, y)], THIN)
            self.text(cx + w / 2, y + hgt / 2, s, h, va="center")
            cx += w
        return cx

    def datum(self, p_surf, normal, letter, h=3.5):
        """Triangulo de referencia relleno sobre la superficie y recuadro con la letra."""
        nx, ny = normal
        tx, ty = -ny, nx
        a = 2.0
        base = [(p_surf[0] + tx * a, p_surf[1] + ty * a), (p_surf[0] - tx * a, p_surf[1] - ty * a)]
        apex = (p_surf[0] + nx * a * 1.7, p_surf[1] + ny * a * 1.7)
        self.ax.add_patch(Polygon(base + [apex], closed=True, color="k", lw=0))
        q = (apex[0] + nx * 5, apex[1] + ny * 5)
        self.line([apex, q], THIN)
        s = 2 * h
        cx, cy = q[0] + nx * s / 2, q[1] + ny * s / 2
        self.line([(cx - s / 2, cy - s / 2), (cx + s / 2, cy - s / 2), (cx + s / 2, cy + s / 2),
                   (cx - s / 2, cy + s / 2), (cx - s / 2, cy - s / 2)], THIN)
        self.text(cx, cy, letter, h, va="center")

    # ------------------------------------------------------------ bloques
    def notes(self, lines, x=25, y=70):
        for i, s in enumerate(lines):
            self.text(x, y - 6.2 * i, s, 2.5 if i else 3.5, ha="left", va="top")

    def draft_mark(self, x=25, y=78):
        self.text(x, y, "BORRADOR — no válido para fabricación", 3.5, ha="left", va="bottom", color="#c00000")

    def title_block(self, nombre, material, numero, escala, ra_general, fecha="29-11-2026", excepciones=True, hoja="1 DE 1", tol_general="ISO 2768 mK"):
        X0, Y0 = 180.0, 10.0
        g = lambda x, y: (X0 + x, Y0 + y)
        lw = 0.35 * MM2PT

        def box(x0, y0, x1, y1):
            self.line([g(x0, y0), g(x1, y0), g(x1, y1), g(x0, y1), g(x0, y0)], lw)

        def cell(x0, y0, x1, y1, s, h=2.5, bold=False, color="k"):
            cx, cy = g((x0 + x1) / 2, (y0 + y1) / 2)
            self.ax.text(cx, cy, s, fontsize=fs(h), ha="center", va="center",
                         fontweight="bold" if bold else "normal", color=color)

        box(0, 0, 50, 9); cell(0, 0, 50, 9, tol_general, 3.5)
        box(0, 9, 50, 18); cell(0, 9, 50, 18, "TOLERANCIA GENERAL")
        box(0, 18, 50, 32)
        if ra_general in ("—", "-", None):
            cell(0, 18, 50, 32, "—", 3.5)
        else:
            self.ra(X0 + 9, Y0 + 19.5, ra_general, h=2.5, bar=13)
            if excepciones:                                   # (√): hay rugosidades distintas en el dibujo
                self.text(X0 + 33, Y0 + 22, "(", 3.5)
                self.ra(X0 + 37, Y0 + 22.5, "", h=1.8)
                self.text(X0 + 42, Y0 + 22, ")", 3.5)
        box(0, 32, 50, 39); cell(0, 32, 50, 39, "ACABADO SUPERFICIAL")
        rows = [(0, 9, ["REVISADO POR:", "", "FECHA:", fecha, "FORMATO:", "A3", "N° DE HOJA:", hoja]),
                (9, 18, ["ELABORADO POR:", "", "CÓDIGO:", "", "ESCALA:", escala, "UNIDADES:", "MM"])]
        cols = [50, 80, 118, 135, 160, 178, 190, 215, 230]
        for y0, y1, vals in rows:
            for i, v in enumerate(vals):
                box(cols[i], y0, cols[i + 1], y1)
                cell(cols[i], y0, cols[i + 1], y1, v, 2.0 if i % 2 == 0 else 2.5)
        for x0, x1, head, val in [(50, 160, "NOMBRE DE PARTE", nombre), (160, 195, "MATERIAL", material),
                                  (195, 230, "NÚMERO DE PARTE", numero)]:
            box(x0, 18, x1, 32); cell(x0, 18, x1, 32, val, 3.5 if len(val) < 30 else 3.0)
            box(x0, 32, x1, 38); cell(x0, 32, x1, 38, head, 2.5)
        box(50, 38, 80, 56)
        cell(50, 51.5, 80, 56, "MÉTODO DE PROYECCIÓN", 1.4)
        self.line([g(50, 51.5), g(80, 51.5)], lw)
        hs = 3.0
        cxs, cys = X0 + 58, Y0 + 44.7
        self.line([(cxs, cys - hs / 2), (cxs + 2 * hs, cys - hs), (cxs + 2 * hs, cys + hs),
                   (cxs, cys + hs / 2), (cxs, cys - hs / 2)], THIN)
        self.centerline((cxs - 1, cys), (cxs + 2 * hs + 1, cys))
        cc = (X0 + 72.5, cys)
        self.circle(cc, 2 * hs, THIN)
        self.circle(cc, hs, THIN)
        self.line([(cc[0] - hs - 1.5, cc[1]), (cc[0] + hs + 1.5, cc[1])], THIN)
        self.line([(cc[0], cc[1] - hs - 1.5), (cc[0], cc[1] + hs + 1.5)], THIN)
        box(80, 46, 205, 56); cell(80, 46, 205, 56, "PONTIFICIA UNIVERSIDAD CATÓLICA DEL PERÚ", 3.5)
        box(80, 38, 165, 46); cell(80, 38, 165, 46, "FACULTAD DE CIENCIAS E INGENIERÍA", 2.5)
        box(165, 38, 205, 46); cell(165, 38, 205, 46, "ING. MECATRÓNICA", 2.5)
        box(205, 38, 230, 56); cell(205, 38, 230, 56, "PUCP", 5, bold=True, color="#c00000")

    def save(self, path_stem):
        self.fig.savefig(f"{path_stem}.pdf")
        self.fig.savefig(f"{path_stem}.png", dpi=200)
