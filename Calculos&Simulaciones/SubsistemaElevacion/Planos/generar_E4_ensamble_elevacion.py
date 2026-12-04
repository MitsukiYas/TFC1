"""Plano de ensamble (borrador) E4: mecanismo de elevacion, segun 1MTR03 (clases 1, 2, 7-8).

Hoja 1: lista de partes en hoja aparte (ISO 7573, encabezados arriba), version simplificada del curso.
Hoja 2: vistas generales (primer diedro, ISO-E) a 1:5, globos (ISO 6433) distribuidos en las tres vistas
        y cotas funcionales / envolventes.
Hoja 3: corte A-A por los ejes de los pivotes de la base (x = 108,8), a 1:2, con globos de las partes
        menores, ejes (04.1) y cero cruces de lineas de referencia.
Vistas y cortes proyectados desde las piezas BREP en modelos/ensamble (HLR de OpenCascade).
"""
import math, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "SubsistemaEstructura" / "Planos" / "Normalizados"))
import cadquery as cq
import matplotlib.patches as mpatches
from OCP.BRepTools import BRepTools
from OCP.TopoDS import TopoDS_Shape
from OCP.BRep import BRep_Builder
import proyeccion as pr
from plano_pucp import Sheet, THICK, THIN, CHAIN, MM2PT
from dibujo_avanzado import adim, wavy_paper
import partes_elevacion as pe

FECHA = "01-12-2026"
NOMBRE = "MECANISMO DE ELEVACIÓN (ENSAMBLE)"


def ld(f):
    s = TopoDS_Shape(); BRepTools.Read_s(s, str(pe.MOD / f), BRep_Builder()); return cq.Shape.cast(s)


INST = {r: [ld(f) for f in fs] for r, fs in pe.instancias().items()}
INFO = {p[0]: p for p in pe.PARTES}


def piezas(corte=True):
    out = []
    for r, ss in INST.items():
        p = INFO[r]
        for s in ss:
            out.append(dict(shape=s, ref=r, corte=p[5] and corte, ang=p[6], esp=p[7]))
    return out


def dibujar(sh, view, xdir, mapf, plano=None, clip=None):
    """Vista o corte del conjunto. plano = (origen, normal hacia el observador)."""
    n0l, n0p = len(sh.ax.lines), len(sh.ax.patches)
    sols, secs = [], []
    for p in piezas():
        s = p["shape"]
        if plano is not None:
            o, n = cq.Vector(*plano[0]), cq.Vector(*plano[1]).normalized()
            bb = s.BoundingBox()
            d = [(cq.Vector(x, y, z) - o).dot(n) for x in (bb.xmin, bb.xmax) for y in (bb.ymin, bb.ymax) for z in (bb.zmin, bb.zmax)]
            if min(d) > 0:
                continue
            if max(d) > 0:
                if p["corte"]:
                    secs.append((pr.section(s, plano[0], plano[1], view, xdir), p))
                    s = pr.half(s, plano[0], plano[1])
        sols.append(s)
    for l in pr.project(cq.Compound.makeCompound(sols), view, xdir)["vis"]:
        sh.line([mapf(*q) for q in l])
    for regs, p in secs:
        polys = [[mapf(*q) for q in loop] for r in regs for loop in r]
        if polys:
            sh.hatch(polys, spacing=p["esp"], angle=p["ang"])
            for poly in polys:
                sh.line(poly + [poly[0]])
    if clip is not None:
        cp = mpatches.Rectangle(clip[0], clip[1], clip[2], transform=sh.ax.transData, fill=False, lw=0)
        sh.ax.add_patch(cp)
        for a in sh.ax.lines[n0l:] + sh.ax.patches[n0p:]:
            if a is not cp and a.get_clip_path() is None:
                a.set_clip_path(cp)


def globo(sh, p_obj, centro, n, r=4.0, end="dot"):
    """Globo ISO 6433: punto dentro del contorno o flecha en borde/elemento fino."""
    dx, dy = p_obj[0] - centro[0], p_obj[1] - centro[1]
    L = math.hypot(dx, dy)
    sh.line([(centro[0] + dx / L * r, centro[1] + dy / L * r), p_obj], THIN)
    if end == "arrow":
        sh.arrow(p_obj, (dx, dy), size=2.6)
    else:
        sh.ax.add_patch(mpatches.Circle(p_obj, 0.55, color="k", zorder=5))
    sh.circle(centro, 2 * r, THIN)
    sh.text(centro[0], centro[1], str(n), 3.5 if n < 10 else 3.2, va="center")


def globos_apilados(sh, p_obj, centro, nums, r=4.0, direc=(1, 0), end="dot"):
    globo(sh, p_obj, centro, nums[0], r, end=end)
    for i, n in enumerate(nums[1:], 1):
        c = (centro[0] + direc[0] * 2 * r * i, centro[1] + direc[1] * 2 * r * i)
        sh.circle(c, 2 * r, THIN)
        sh.text(c[0], c[1], str(n), 3.5 if n < 10 else 3.2, va="center")


def ancla(ref, view, xdir, mapf, k=0, desp=(0, 0, 0)):
    c = INST[ref][k].Center() + cq.Vector(*desp)
    return mapf(*pr.to2d(c, view, xdir))


BORR = lambda sh, y=282: sh.text(25, y, "BORRADOR — no válido para fabricación", 3.5, ha="left", va="top", color="#c00000")


# =================================================================== HOJA 2: vistas generales 1:5
def hoja2():
    sh = Sheet()
    S = 0.2
    F = lambda x, y: (46 + S * (x - 30), 130 + S * (y + 117))       # frontal (desde +z)
    Lf = lambda z, y: (218 + S * (z + 62), 130 + S * (y + 117))     # lateral izq. (desde -x), a la derecha
    T = lambda x, v: (46 + S * (x - 30), 34 + S * (v + 285))        # superior (desde +y), debajo
    VF, XF = (0, 0, 1), (1, 0, 0)
    VL, XL = (-1, 0, 0), (0, 0, 1)
    VT, XT = (0, 1, 0), (1, 0, 0)
    dibujar(sh, VF, XF, F); dibujar(sh, VL, XL, Lf); dibujar(sh, VT, XT, T)

    aF = lambda r, k=0, d=(0, 0, 0): ancla(r, VF, XF, F, k, d)
    aL = lambda r, k=0, d=(0, 0, 0): ancla(r, VL, XL, Lf, k, d)
    aT = lambda r, k=0, d=(0, 0, 0): ancla(r, VT, XT, T, k, d)

    # ejes de pivotes (04.1) en frontal, lateral y superior
    p0, p1 = F(108.8, -22.8), F(108.8, 127.2)
    p2, p3 = F(549.3, 384.6), F(549.3, 534.6)
    for pc in (p0, p1, p2, p3):
        sh.centerline((pc[0] - 5, pc[1]), (pc[0] + 5, pc[1]))
        sh.centerline((pc[0], pc[1] - 5), (pc[0], pc[1] + 5))
    sh.centerline(T(108.8, -288), T(108.8, 66))
    sh.centerline(T(549.3, -195), T(549.3, 55))
    sh.centerline(Lf(-65, -22.8), Lf(288, -22.8))
    sh.centerline(Lf(-56, 127.2), Lf(198, 127.2))

    # plano de corte A-A (hoja 3) en vista frontal
    xa = F(108.8, 0)[0]
    sh.line([(xa, F(0, -117)[1] - 2), (xa, F(0, 180)[1])], THIN, CHAIN)
    sh.section_arrows((xa, F(0, 180)[1]), (0, 1), (1, 0), "A", gap=4.5)
    sh.section_arrows((xa, F(0, -117)[1] - 2), (0, -1), (1, 0), "A", gap=4.5)

    # cotas funcionales y envolventes (sin cruzar el motorreductor ni globos)
    bb = cq.Compound.makeCompound([s for v in INST.values() for s in v]).BoundingBox()
    sh.vdim(p0[1], p1[1], p0[0] - 4, p1[0] - 4, 38.0, "150")
    sh.vdim(F(0, bb.ymin)[1], F(0, bb.ymax)[1], F(bb.xmin, 0)[0], F(549.3, bb.ymax)[0], 29.0, "(700)")
    adim(sh, p1, p3, 20, "600")                                      # arriba de los brazos -> cero cruces con A ni reductor
    sh.hdim(T(bb.xmin, 0)[0], T(bb.xmax, 0)[0], T(bb.xmin, -62)[1], T(bb.xmax, -180)[1], 18.0, "(548)")
    sh.hdim(Lf(bb.zmin, 0)[0], Lf(bb.zmax, 0)[0], Lf(bb.zmin, bb.ymin)[1], Lf(bb.zmax, -72.6)[1], 118.0, "(347)")

    # --- GLOBOS ISO 6433 repartidos limpiamente en las 3 vistas (paso >= 12 mm, cero cruces, todos dentro de pieza) ---
    # 1) Vista frontal (zona despejada a la derecha: 6, 3, 1)
    globo(sh, aF(6, 0), (144, 178), 6)
    globo(sh, aF(3, 0), (112, 134), 3)
    globo(sh, aF(1, 0, (12, 20, 0)), (112, 120), 1)

    # 2) Vista superior (abajo izquierda — despeja la vista lateral):
    # arriba de la vista superior: 18, 23, 24, 17, 8
    globo(sh, aT(18, 0, (0, 0, -10)), (44, 108), 18)
    globo(sh, aT(23, 0), (60, 108), 23)
    globo(sh, aT(24, 0), (76, 108), 24)
    globo(sh, aT(17, 0), (92, 108), 17)
    globo(sh, aT(8, 0), (108, 108), 8)
    # abajo derecha de la vista superior (espacio libre entre motor y cota 548): 19, 20
    globo(sh, aT(19, 0), (106, 33), 19)
    globo(sh, aT(20, 0), (126, 33), 20)

    # 3) Vista lateral izquierda (2 columnas bien espaciadas >= 12 mm, orden monotonico en Y -> cero cruces)
    # Columna izquierda de la vista lateral (x = 192)
    globos_apilados(sh, aL(48, 1), (176, 274), [48, 47, 43])
    globo(sh, aL(4, 0), (192, 218), 4)
    globo(sh, aL(31, 1), (192, 204), 31)
    globo(sh, aL(11, 0), (192, 190), 11)
    globo(sh, aL(30, 0), (192, 176), 30)
    globo(sh, aL(16, 0), (192, 162), 16)
    globo(sh, aL(9, 1), (192, 148), 9)
    globo(sh, aL(38, 1), (192, 134), 38)

    # Columna derecha de la vista lateral (x = 302)
    globo(sh, aL(13, 1), (302, 272), 13)
    globo(sh, Lf(180.5, 495.0), (302, 258), 10)                      # pared derecha solida del acoplador en U (NO en hueco)
    globo(sh, aL(22, 2), (302, 244), 22)
    globo(sh, aL(7, 1), (302, 224), 7)
    globo(sh, aL(5, 0), (302, 204), 5)
    globos_apilados(sh, aL(37, 11), (302, 190), [37, 45])
    globo(sh, aL(29, 0), (302, 176), 29)
    globo(sh, aL(39, 0), (302, 162), 39)
    globo(sh, aL(2, 0), (302, 146), 2)

    BORR(sh)
    sh.notes([
        "NOTAS:",
        "1. Posición representada: brazos a 42,8°",
        "   (recorrido angular de 15° a 70°).",
        "2. Cotas entre paréntesis: dimensiones",
        "   auxiliares en la posición mostrada.",
        "3. Lista de partes: hoja 1; corte A–A: hoja 3.",
    ], x=290, y=112)
    sh.title_block(NOMBRE, "—", "E4", "1:5", "—", fecha=FECHA, excepciones=False, hoja="2 DE 3")
    sh.save(HERE / "E4_ensamble_elevacion_hoja2_A3")


# =================================================================== HOJA 3: corte A-A 1:2
def hoja3():
    sh = Sheet()
    S3 = lambda z, y: (60 + 0.5 * (z + 62), 104 + 0.5 * (y + 117))
    V, X = (-1, 0, 0), (0, 0, 1)
    YT = 195.0
    dibujar(sh, V, X, S3, plano=((108.8, 0, 0), (-1, 0, 0)), clip=((45, 95), 205, S3(0, YT)[1] - 95))
    # linea de rotura fina acotada al ancho de los brazos (clase 1, p. 46-48)
    sh.line(wavy_paper((S3(-42, 0)[0], S3(0, YT)[1]), (S3(190, 0)[0], S3(0, YT)[1]), amp=1.2, waves=7), THIN)
    sh.text(S3(110, 0)[0], S3(0, YT)[1] + 9, "A–A (1:2)", 5)

    # ejes principales (04.1) en corte A-A
    sh.centerline(S3(-66, -22.8), S3(290, -22.8))                     # eje pivote inferior / eje conector
    sh.centerline(S3(-66, 127.2), S3(204, 127.2))                     # eje pivote superior base
    sh.centerline(S3(224, 17.2), S3(260, 17.2))                       # eje sin fin del NMRVS40 (a = 40 sobre -22,8)
    sh.centerline(S3(242, -1), S3(242, 36))

    m = lambda z, y: S3(z, y)
    a = lambda r, k=0: S3(*pr.to2d(INST[r][k].Center(), V, X))
    def izq(r):
        c = [s_ for s_ in INST[r] if s_.BoundingBox().xmax > 108.8]
        return S3(*pr.to2d(min(c, key=lambda s_: s_.Center().z).Center(), V, X))

    # --- Columna izquierda (x = 30, apilados hacia la derecha desde x = 26, cero cruces, lineas inclinadas) ---
    globos_apilados(sh, (94.5, 182.0), (26, 204), [32, 28, 46, 41])   # pernos/separador/arandela/tuerca cartela
    globos_apilados(sh, izq(33), (26, 184), [33, 40])                 # tornillo M5x12 + tuerca soporte en L
    globo(sh, m(4.5, -22.8), (30, 162), 12)                           # pasador motor (tramo despejado entre brazo y resorte)
    globo(sh, a(34, 0), (30, 126), 34)                                # tornillo M5x10 chumacera

    # --- Fila superior despejada a la derecha de la placa motor (y = 216, cero cruces!) ---
    globo(sh, m(188.0, -15.5), (212, 216), 25)                        # chaveta 5x5x20 (en zona abierta, sin tocar placa!)
    globos_apilados(sh, a(35, 1), (236, 216), [35, 42])               # tornillo M6x25 + tuerca motorreductor

    # --- Columna derecha del motorreductor (x = 252, paso 18 mm, cero cruces!) ---
    globo(sh, m(242.0, -13.8), (252, 174), 26)                        # chaveta 6x6x40
    globo(sh, m(234.0, -22.8), (252, 156), 14)                        # eje conector
    globo(sh, m(281.7, -33.0), (252, 136), 27, end="arrow")           # anillo DIN 471 (flecha por espesor fino 1,2 mm)

    # --- Fila inferior despejada debajo de resortes, chumacera derecha y cubo (y = 92, cero cruces!) ---
    globo(sh, m(71.0, -31.5), (112, 92), 15)                          # casquillo POM-C (zona libre central entre resortes)
    globo(sh, a(49, 1), (148, 92), 49, end="arrow")                   # prisionero M2x2 chumacera derecha
    globos_apilados(sh, a(36, 1), (174, 92), [36, 44])                # tornillo M3x8 + tuerca cubo con brida
    globo(sh, m(186.0, -32.0), (206, 92), 21)                         # cubo con brida (DENTRO de la pared inferior achurada!)

    BORR(sh)
    sh.notes([
        "NOTAS:",
        "1. Ejes, pasadores, varillas, chavetas, anillo de",
        "   retención, tornillería, motor, chumaceras y",
        "   resortes se representan sin cortar.",
        "2. Corte por el plano de los ejes de los pivotes",
        "   de la base (ver hoja 2).",
        "3. Lista de partes: hoja 1.",
    ], x=270, y=272)
    sh.title_block(NOMBRE, "—", "E4", "1:2", "—", fecha=FECHA, excepciones=False, hoja="3 DE 3")
    sh.save(HERE / "E4_ensamble_elevacion_hoja3_A3")


# =================================================================== HOJA 1: lista de partes
def hoja1():
    sh = Sheet()
    cols = [("REF", 11), ("CANT", 11), ("DENOMINACIÓN", 68), ("DESIGNACIÓN Y DATOS TÉCNICOS", 94), ("OBSERVACIONES", 46)]
    x0, ytop, h = 25.0, 282.0, 4.2
    W = sum(w for _, w in cols)
    filas = [[c for c, _ in cols]] + [[str(p[0]), str(len(INST[p[0]])), p[2], p[3], p[4]] for p in pe.PARTES]
    for i, f in enumerate(filas):
        y = ytop - i * h
        sh.line([(x0, y), (x0 + W, y)], (0.5 if i in (0, 1) else 0.25) * MM2PT)
        cx = x0
        for (c, w), t in zip(cols, f):
            base_h = 2.3 if i else 2.1
            if t:
                max_w = w - (1.4 if (i == 0 or c in ("REF", "CANT")) else 2.2)
                est_w = 0.62 * base_h * len(t)
                ht = min(base_h, base_h * max_w / est_w) if est_w > max_w else base_h
                ht = max(1.5, ht)
            else:
                ht = base_h
            if i == 0 or c in ("REF", "CANT"):
                sh.text(cx + w / 2, y - h / 2, t, ht, va="center")
            else:
                sh.text(cx + 1.2, y - h / 2, t, ht, ha="left", va="center")
            cx += w
    yb = ytop - len(filas) * h
    sh.line([(x0, yb), (x0 + W, yb)], 0.5 * MM2PT)
    cx = x0
    for _, w in cols + [("", 0)]:
        sh.line([(cx, ytop), (cx, yb)], 0.25 * MM2PT if 0 < cx - x0 < W else 0.5 * MM2PT)
        cx += w
    sh.notes([
        "NOTAS:",
        "1. Ensamble en 3 hojas: hoja 1 lista de partes,",
        "   hoja 2 vistas generales (1:5), hoja 3 corte A–A (1:2).",
        "2. Perillas (48): rosca M8 para montaje en pasadores",
        "   (11, 12, 13); en el modelo CAD figuran como «M6».",
        "3. La viga V-Slot 2040 del subsistema de orientación",
        "   (plano E5) no pertenece a este ensamble.",
        "4. Tornillería en acero inoxidable A2-70.",
    ], x=262, y=282)
    sh.text(262, 212, "BORRADOR — no válido para fabricación", 3.5, ha="left", va="top", color="#c00000")
    sh.title_block(NOMBRE, "—", "E4", "—", "—", fecha=FECHA, excepciones=False, hoja="1 DE 3", tol_general="—")
    sh.save(HERE / "E4_ensamble_elevacion_hoja1_A3")


if __name__ == "__main__":
    import sys as _s
    hojas = _s.argv[1:] or ["1", "2", "3"]
    if "1" in hojas: hoja1()
    if "2" in hojas: hoja2()
    if "3" in hojas: hoja3()
    print("ok E4")
