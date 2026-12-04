"""Plano de ensamble general (borrador) E0: ensamble completo, segun 1MTR03 (clases 1, 2, 3 y 7-8).

Hoja 1 (1 DE 2) en A3 a escala 1:10 (ISO 5455), proyeccion en primer diedro (ISO 5456-2):
- Vista principal (lateral izquierda), vista frontal (derecha) y vista superior (debajo).
- Cotas envolventes/funcionales, globos 1-6, circulos de detalle B y C, y BOM de 180 mm adosado al cajetin.

Hoja 2 (2 DE 2) en A3 a escala 1:1:
- Detalle B (1:1): union en corte E5 <-> E4 (viga V-Slot 2040 sobre acoplador en U con 4x DIN 7984 M5x8 + tuercas en T).
- Detalle C (1:1): union en corte E4 <-> E1 (base de elevacion sobre perfiles V-Slot 2040 con 4x DIN 7984 M5x12 + tuercas en T).
- Referencia cruzada a las uniones E2 <-> E1 (plano E2, hoja 3) y E3 <-> E1 (plano E3, hoja 3).
"""
import json, math, pickle
from pathlib import Path
import cadquery as cq
from matplotlib.patches import Circle, Polygon
from OCP.BRep import BRep_Builder
from OCP.BRepTools import BRepTools
from OCP.TopoDS import TopoDS_Shape

import plano_pucp as pp
import proyeccion as pr
from plano_pucp import Sheet, THICK, THIN, MM2PT

L041 = (0, (12, 3, 2, 3))
HERE = Path(__file__).resolve().parent
MOD = HERE / "modelos_E0"
NOMBRE = "ENSAMBLE GENERAL"
FECHA = "04-12-2026"
BORR = lambda sh, x, y: sh.text(x, y, "BORRADOR — no válido para fabricación", 3.8, ha="left", color="#a01818")

# Subconjuntos en orden de montaje e importancia (ISO 7573 / 1MTR03 clase 7-8)
BOM_ITEMS = [
    ("1", "1", "ESTRUCTURA DE SOPORTE",           "subconjunto",           "VER PLANO E1"),
    ("2", "2", "SUBSISTEMA DE TRACCIÓN TRASERA",  "1 izq. + 1 der. (sim.)", "VER PLANO E2"),
    ("3", "1", "MECANISMO DE DIRECCIÓN IZQUIERDO", "subconjunto",          "VER PLANO E3"),
    ("4", "1", "MECANISMO DE DIRECCIÓN DERECHO",  "subconjunto simétrico", "simétrico de E3"),
    ("5", "1", "MECANISMO DE ELEVACIÓN",          "subconjunto",           "VER PLANO E4"),
    ("6", "1", "MECANISMO DE ORIENTACIÓN",        "subconjunto (incl. E6)", "VER PLANO E5"),
]


def cargar_vistas():
    cf = MOD / "cache_E0_vistas.pkl"
    if cf.exists():
        return pickle.loads(cf.read_bytes())
    b = BRep_Builder()
    s = TopoDS_Shape()
    BRepTools.Read_s(s, str(MOD / "E0_prim.brep"), b)
    sh = cq.Shape.cast(s)
    vistas = {
        "VP": pr.project(sh, (-1, 0, 0), (0, 0, 1))["vis"],
        "VF": pr.project(sh, (0, 0, -1), (-1, 0, 0))["vis"],
        "VS": pr.project(sh, (0, 1, 0), (0, 0, 1))["vis"],
    }
    cf.write_bytes(pickle.dumps(vistas))
    return vistas


def dibujar_vista(sh, vis, m):
    for poly in vis:
        sh.line([m(u, v) for u, v in poly], THICK)


def globo(sh, p, c, n, r=4.2):
    """Globo ISO 6433 con punto dentro de area y linea inclinada."""
    d = math.hypot(c[0] - p[0], c[1] - p[1])
    q = (c[0] - (c[0] - p[0]) * r / d, c[1] - (c[1] - p[1]) * r / d)
    sh.line([p, q], THIN)
    sh.ax.add_patch(Circle(p, 0.55, fc="k", ec="none", zorder=5))
    sh.circle(c, 2 * r, THIN)
    sh.text(c[0], c[1], str(n), 3.2, va="center")


def nota_flecha(sh, p, q, texto, ha="left"):
    """Llamada tecnica con flecha/punto y linea inclinada + tramo horizontal."""
    sh.line([p, q], THIN)
    sh.ax.add_patch(Circle(p, 0.55, fc="k", ec="none", zorder=5))
    dx = 6.0 if ha == "left" else -6.0
    sh.line([q, (q[0] + dx, q[1])], THIN)
    sh.text(q[0] + (dx + 1.5 if ha == "left" else dx - 1.5), q[1], texto, 2.5, ha=ha, va="center")


def rect_achurado(sh, x0, y0, w, h, ang=45, esp=2.4):
    """Rectangulo en corte con achurado ISO 128-50 (clase 2) y contorno grueso."""
    pts = [(x0, y0), (x0 + w, y0), (x0 + w, y0 + h), (x0, y0 + h), (x0, y0)]
    poly = Polygon(pts[:-1], closed=True, fc="white", ec="none", zorder=1)
    sh.ax.add_patch(poly)
    # Lineas de achurado recortadas al poligono
    rad = math.radians(ang)
    cx, cy = x0 + w / 2, y0 + h / 2
    diag = math.hypot(w, h)
    ux, uy = math.cos(rad), math.sin(rad)
    nx, ny = -uy, ux
    kmax = int(diag / esp) + 2
    for k in range(-kmax, kmax + 1):
        ox, oy = cx + k * esp * nx, cy + k * esp * ny
        ln, = sh.ax.plot([ox - diag * ux, ox + diag * ux], [oy - diag * uy, oy + diag * uy],
                         color="k", lw=THIN, zorder=2)
        ln.set_clip_path(poly)
    sh.line(pts, THICK)


def perfil_vslot_2040_corte(sh, x0, y0, orient="H", ang=45, esp=2.4):
    """Seccion transversal normalizada de perfil V-Slot 20x40 en corte (clase 2).
    orient='H': 40 mm ancho x 20 mm alto (2 ranuras arriba y 2 abajo, 1 izq, 1 der).
    orient='V': 20 mm ancho x 40 mm alto (1 ranura arriba y 1 abajo, 2 izq, 2 der).
    """
    w, h = (40.0, 20.0) if orient == "H" else (20.0, 40.0)
    # Cuerpo exterior achurado
    rect_achurado(sh, x0, y0, w, h, ang=ang, esp=esp)
    # Cavidades internas (agujeros centrales Ø4.2 y cavidades de ranura T en blanco)
    cavs = []
    if orient == "H":
        # 2 nucleos en x0+10 y x0+30
        for cx in (x0 + 10.0, x0 + 30.0):
            # agujero central
            sh.ax.add_patch(Circle((cx, y0 + 10.0), 2.1, fc="white", ec="k", lw=THICK, zorder=3))
            # ranura inferior (abierta en y0)
            cavs.append((cx - 3.0, y0, 6.0, 2.0))         # boca 6 mm
            cavs.append((cx - 5.5, y0 + 2.0, 11.0, 4.0))  # canal T 11x4
            # ranura superior (abierta en y0+20)
            cavs.append((cx - 3.0, y0 + 18.0, 6.0, 2.0))
            cavs.append((cx - 5.5, y0 + 14.0, 11.0, 4.0))
        # ranuras laterales izq/der
        cavs.append((x0, y0 + 7.0, 2.0, 6.0))
        cavs.append((x0 + 2.0, y0 + 4.5, 4.0, 11.0))
        cavs.append((x0 + 38.0, y0 + 7.0, 2.0, 6.0))
        cavs.append((x0 + 34.0, y0 + 4.5, 4.0, 11.0))
    else:
        for cy in (y0 + 10.0, y0 + 30.0):
            sh.ax.add_patch(Circle((x0 + 10.0, cy), 2.1, fc="white", ec="k", lw=THICK, zorder=3))
            # ranuras laterales izq/der
            cavs.append((x0, cy - 3.0, 2.0, 6.0))
            cavs.append((x0 + 2.0, cy - 5.5, 4.0, 11.0))
            cavs.append((x0 + 18.0, cy - 3.0, 2.0, 6.0))
            cavs.append((x0 + 14.0, cy - 5.5, 4.0, 11.0))
        # ranura superior (abierta en y0+40) y ranura inferior (abierta en y0)
        cavs.append((x0 + 7.0, y0 + 38.0, 6.0, 2.0))
        cavs.append((x0 + 4.5, y0 + 34.0, 11.0, 4.0))
        cavs.append((x0 + 7.0, y0, 6.0, 2.0))
        cavs.append((x0 + 4.5, y0 + 2.0, 11.0, 4.0))

    for rx, ry, rw, rh in cavs:
        sh.ax.add_patch(Polygon([(rx, ry), (rx + rw, ry), (rx + rw, ry + rh), (rx, ry + rh)],
                                closed=True, fc="white", ec="k", lw=THICK * 0.85, zorder=3))


def tornillo_din7984_y_tuerca_t(sh, cx, y_contact, L, hacia_arriba=True):
    """Tornillo cabeza baja DIN 7984 M5xL + tuerca en T M5 (SIN achurar, clase 2).
    y_contact: plano de contacto entre chapa/soporte y el perfil V-Slot.
    Si hacia_arriba=True: la cabeza queda abajo de la chapa (espesor t=3) y el vastago entra hacia arriba en el perfil.
    Si hacia_arriba=False: la cabeza queda arriba de la brida (espesor t=8) y el vastago entra hacia abajo en el perfil.
    """
    sgn = 1.0 if hacia_arriba else -1.0
    # Tuerca en T dentro del canal (10 mm ancho x 4 mm alto, 2 mm dentro del perfil)
    yt0 = y_contact + sgn * 2.0
    yt1 = y_contact + sgn * 6.0
    ya, yb = min(yt0, yt1), max(yt0, yt1)
    sh.ax.add_patch(Polygon([(cx - 5.0, ya), (cx + 5.0, ya), (cx + 5.0, yb), (cx - 5.0, yb)],
                            closed=True, fc="white", ec="k", lw=THICK, zorder=4))
    # Cabeza cilindrica baja DIN 7984 M5 (Ø8.5 x h=3.5)
    t_plate = 3.0 if hacia_arriba else 8.0
    yh0 = y_contact - sgn * t_plate
    yh1 = yh0 - sgn * 3.5
    ha_, hb_ = min(yh0, yh1), max(yh0, yh1)
    sh.ax.add_patch(Polygon([(cx - 4.25, ha_), (cx + 4.25, ha_), (cx + 4.25, hb_), (cx - 4.25, hb_)],
                            closed=True, fc="white", ec="k", lw=THICK, zorder=5))
    # Vastago M5 (Ø5 x longitud L desde bajo cabeza)
    ys1 = yh0 + sgn * L
    sa, sb = min(yh0, ys1), max(yh0, ys1)
    sh.ax.add_patch(Polygon([(cx - 2.5, sa), (cx + 2.5, sa), (cx + 2.5, sb), (cx - 2.5, sb)],
                            closed=True, fc="white", ec="k", lw=THICK, zorder=5))
    # Lineas finas de fondo de rosca ISO 6410 (Ø4.1 -> ±2.05)
    sh.line([(cx - 2.05, sa), (cx - 2.05, sb)], THIN)
    sh.line([(cx + 2.05, sa), (cx + 2.05, sb)], THIN)
    # Eje del tornillo (linea 04.1)
    sh.line([(cx, min(ha_, sa) - 4), (cx, max(hb_, sb) + 4)], THIN, L041)


def dibujar_bom_adosado(sh):
    """Lista de partes (ISO 7573) de 180 mm adosada sobre el cajetin (encabezados abajo)."""
    cols = [
        ("REF", 11),
        ("CANT", 11),
        ("DENOMINACIÓN", 64),
        ("DESIGNACIÓN Y DATOS TÉCNICOS", 56),
        ("OBSERVACIONES", 38),
    ]
    W = sum(w for _, w in cols)
    x0 = 410.0 - W               # 230.0 mm
    yb = 66.0                    # borde superior exacto del cajetin (10 + 56)
    h = 5.2
    filas = [[c for c, _ in cols]] + [list(it) for it in BOM_ITEMS]
    n = len(filas)
    ytop = yb + n * h

    for i, f in enumerate(filas):
        y0 = yb + i * h
        sh.line([(x0, y0), (x0 + W, y0)], (0.5 if i in (0, 1) else 0.25) * MM2PT)
        cx = x0
        for (c, w), t in zip(cols, f):
            base_h = 2.1 if i == 0 else 2.25
            max_w = w - (1.4 if (i == 0 or c in ("REF", "CANT")) else 2.0)
            est_w = 0.62 * base_h * len(t) if t else 0.0
            ht = max(1.5, min(base_h, base_h * max_w / est_w)) if est_w > max_w else base_h
            if i == 0 or c in ("REF", "CANT"):
                sh.text(cx + w / 2, y0 + h / 2, t, ht, va="center")
            else:
                sh.text(cx + 1.0, y0 + h / 2, t, ht, ha="left", va="center")
            cx += w
    sh.line([(x0, ytop), (x0 + W, ytop)], 0.5 * MM2PT)
    cx = x0
    for _, w in cols + [("", 0)]:
        sh.line([(cx, yb), (cx, ytop)], 0.25 * MM2PT if 0 < cx - x0 < W else 0.5 * MM2PT)
        cx += w
    return x0, ytop


# =================================================================== HOJA 1: vistas generales 1:10 + BOM
def hoja1():
    vistas = cargar_vistas()

    X0, X1 = -242.3, 400.7
    Y0, Y1 = -132.2, 790.9
    Z0, Z1 = -752.5, -12.4
    XC = 0.5 * (X0 + X1)
    Z_FRONT, Z_REAR = -532.1, -122.1
    Y_AXLE = -32.2
    X_WL, X_WR = -222.3, 380.7

    S = 0.1
    VP_X0, VP_Y0 = 52.0, 152.0
    mP = lambda u, v: (VP_X0 + S * (u - Z0), VP_Y0 + S * (v - Y0))

    VF_X0 = VP_X0 + S * (Z1 - Z0) + 32.0
    mF = lambda u, v: (VF_X0 + S * (u - (-X1)), VP_Y0 + S * (v - Y0))

    VS_Y0 = VP_Y0 - 26.0 - S * (X1 - X0)
    mS = lambda u, v: (VP_X0 + S * (u - Z0), VS_Y0 + S * (v - X0))

    sh = Sheet()
    dibujar_vista(sh, vistas["VP"], mP)
    dibujar_vista(sh, vistas["VF"], mF)
    dibujar_vista(sh, vistas["VS"], mS)

    # Ejes (04.1)
    for z_ax in (Z_FRONT, Z_REAR):
        sh.line([mP(z_ax, Y0 - 35), mP(z_ax, Y_AXLE + 130)], THIN, L041)
    sh.line([mP(Z_FRONT - 130, Y_AXLE), mP(Z_REAR + 130, Y_AXLE)], THIN, L041)
    sh.line([mF(-XC, Y0 - 35), mF(-XC, Y1 + 35)], THIN, L041)
    for x_w in (X_WL, X_WR):
        sh.line([mF(-x_w, Y0 - 35), mF(-x_w, Y_AXLE + 130)], THIN, L041)
    sh.line([mF(-X1 - 30, Y_AXLE), mF(-X0 + 30, Y_AXLE)], THIN, L041)
    sh.line([mS(Z0 - 35, XC), mS(Z1 + 35, XC)], THIN, L041)
    for z_ax in (Z_FRONT, Z_REAR):
        sh.line([mS(z_ax, X0 - 30), mS(z_ax, X1 + 30)], THIN, L041)

    # Cotas generales envolventes y funcionales (ISO 129, sin duplicados)
    sh.hdim(mS(Z0, X0)[0], mS(Z1, X0)[0], mS(Z0, 0)[1], mS(Z1, 0)[1], mS(0, X0)[1] - 10, "(740)")
    sh.vdim(mP(Z0, Y0)[1], mP(Z0, Y1)[1], mP(Z_FRONT, Y0)[0], mP(-660, Y1)[0], mP(Z0, 0)[0] - 11, "(923)")
    sh.hdim(mP(Z_FRONT, Y0)[0], mP(Z_REAR, Y0)[0], mP(Z_FRONT, Y0)[1], mP(Z_REAR, Y0)[1], mP(0, Y0)[1] - 9, "410")
    sh.hdim(mF(-X_WR, Y0)[0], mF(-X_WL, Y0)[0], mF(-X_WR, Y0)[1], mF(-X_WL, Y0)[1], mF(0, Y0)[1] - 9, "603")
    sh.hdim(mF(-X1, Y0)[0], mF(-X0, Y0)[0], mF(-X1, Y0)[1], mF(-X0, Y0)[1], mF(0, Y0)[1] - 18, "(643)")

    # Circulos de vista de detalle (linea fina continua 01.1, ISO 128-24 / 1MTR03 clase 1)
    cB = mP(-665, 645)
    sh.circle(cB, 14.0, THIN)
    sh.text(cB[0] - 8.5, cB[1] - 6.0, "B", 4.0, ha="right", va="top")

    cC = mP(-95, 225)
    sh.circle(cC, 16.0, THIN)
    sh.text(cC[0] + 10.0, cC[1] + 9.5, "C", 4.0, ha="left", va="bottom")

    # Globos ISO 6433 (items 1 a 6, sin cruces)
    globo(sh, mP(-660, 725), (140, 250), 6)
    globo(sh, mP(-430, 520), (140, 226), 5)
    globo(sh, mP(-300, 120), (140, 192), 1)
    globo(sh, mP(-122, -32), (140, 148), 2)
    globo(sh, mF(-330, 120), (154, 200), 4)
    globo(sh, mF(180, 120), (228, 200), 3)

    # BOM adosado al cajetin + NOTAS + BORRADOR
    dibujar_bom_adosado(sh)
    x_not = 248.0
    BORR(sh, x_not, 278)
    sh.notes([
        "NOTAS:",
        "1. Ensamble general en 2 hojas: hoja 1 vistas generales (1:10)",
        "   y lista de partes; hoja 2 detalles de unión B y C (1:1).",
        "2. Proyección en primer diedro (ISO 5456-2).",
        "3. Posición representada: brazos de elevación a 42,8°",
        "   (recorrido angular de 15° a 70°; ver plano E4).",
        "4. Cotas entre paréntesis son auxiliares (ISO 129).",
        "5. Despeje mínimo al suelo bajo soportes traseros: 53 mm.",
        "6. La tornillería de unión entre subsistemas está contabilizada",
        "   en los planos E2, E3 y E4 para evitar duplicidad en compras.",
    ], x=x_not, y=266)

    sh.title_block(NOMBRE, "—", "E0", "1:10", "—", fecha=FECHA, excepciones=False, hoja="1 DE 2")
    sh.save(HERE / "E0_ensamble_general_hoja1_A3")


# =================================================================== HOJA 2: detalles de union B y C (1:1)
def hoja2():
    sh = Sheet()

    # ----- DETALLE B (1:1): Union E5 (V-Slot 2040) <-> E4 (Acoplador en U) -----
    # Corte transversal en plano X-Y (Z = -655,5 mm) mostrando 2 de los 4 tornillos DIN 7984 M5x8 + tuercas en T
    bx, by = 78.0, 182.0   # esquina inferior izquierda del perfil V-Slot 2040 (40x20 mm)
    # Acoplador en U (e = 3 mm, Al 5052-H32, ref. 10 de E4) debajo de la viga
    rect_achurado(sh, bx - 16.0, by - 3.0, 72.0, 3.0, ang=-45, esp=2.0)
    # Alas laterales parciales del acoplador en U (con linea de rotura abajo)
    rect_achurado(sh, bx - 16.0, by - 22.0, 3.0, 19.0, ang=-45, esp=2.0)
    rect_achurado(sh, bx + 53.0, by - 22.0, 3.0, 19.0, ang=-45, esp=2.0)
    # Perfil V-Slot 2040 (40x20, ref. 1 de E5) encima del acoplador
    perfil_vslot_2040_corte(sh, bx, by, orient="H", ang=45, esp=2.4)
    # 2 tornillos visibles DIN 7984 M5x8 + tuercas en T (sin achurar, clase 2) en x = bx+10 y bx+30 (patron 20x20)
    tornillo_din7984_y_tuerca_t(sh, bx + 10.0, by, L=8.0, hacia_arriba=True)
    tornillo_din7984_y_tuerca_t(sh, bx + 30.0, by, L=8.0, hacia_arriba=True)

    # Titulo, cotas de montaje y llamadas de Detalle B
    sh.text(bx + 20.0, by + 36.0, "DETALLE B (1:1)", 5.0)
    sh.text(bx + 20.0, by + 29.5, "Unión mecanismo de orientación (E5) – elevación (E4)", 2.7)
    sh.hdim(bx + 10.0, bx + 30.0, by - 11.0, by - 11.0, by - 26.0, "20")
    sh.vdim(by - 3.0, by, bx - 16.0, bx - 16.0, bx - 24.0, "3", inside=False)

    globo(sh, (bx + 20.0, by + 11.0), (bx + 62.0, by + 23.0), 6)
    globo(sh, (bx + 54.5, by - 12.0), (bx + 76.0, by - 20.0), 5)
    nota_flecha(sh, (bx + 30.0, by + 4.0), (bx + 62.0, by + 11.0), "4× TUERCA EN T M5 (ver E4)", ha="left")
    nota_flecha(sh, (bx + 30.0, by - 4.5), (bx + 62.0, by - 9.0), "4× DIN 7984 – M5 × 8 – A2-70 (ver E4)", ha="left")

    # ----- DETALLE C (1:1): Union E4 (Base de elevacion / NMRVS40) <-> E1 (Base V-Slot 2040) -----
    # Corte longitudinal en plano Z-Y (X = 153,1 mm) mostrando los dos perfiles V-Slot 2040 (20x40, paso 70 mm)
    # y la brida de apoyo de E4 fijada con 4x DIN 7984 M5x12 + tuercas en T
    cx, cy = 62.0, 52.0    # esquina inferior izquierda del primer perfil V-Slot 20x40 (20 ancho x 40 alto)
    # Dos perfiles V-Slot 20x40 (ref. 8 de E1) separados 70 mm entre centros (50 mm libres entre caras)
    perfil_vslot_2040_corte(sh, cx, cy, orient="V", ang=45, esp=2.4)
    perfil_vslot_2040_corte(sh, cx + 70.0, cy, orient="V", ang=45, esp=2.4)
    # Tramo intermedio V2020-50 (ref. 9 de E1) entre los dos 2040 (Y superior alineado)
    rect_achurado(sh, cx + 20.0, cy + 20.0, 50.0, 20.0, ang=135, esp=3.2)
    # Brida base del motorreductor / soporte de E4 (e = 8 mm) apoyada sobre Y = cy + 40
    rect_achurado(sh, cx - 2.0, cy + 40.0, 94.0, 8.0, ang=-45, esp=2.2)
    # 2 tornillos visibles DIN 7984 M5x12 + tuercas en T (sin achurar, clase 2) en cx+10 y cx+80 (paso 70 mm)
    tornillo_din7984_y_tuerca_t(sh, cx + 10.0, cy + 40.0, L=12.0, hacia_arriba=False)
    tornillo_din7984_y_tuerca_t(sh, cx + 80.0, cy + 40.0, L=12.0, hacia_arriba=False)

    # Titulo, cotas de montaje y llamadas de Detalle C
    sh.text(cx + 45.0, cy + 66.0, "DETALLE C (1:1)", 5.0)
    sh.text(cx + 45.0, cy + 59.5, "Unión mecanismo de elevación (E4) – estructura (E1)", 2.7)
    sh.hdim(cx + 10.0, cx + 80.0, cy, cy, cy - 12.0, "70")
    sh.vdim(cy, cy + 40.0, cx, cx, cx - 10.0, "40")

    globo(sh, (cx + 45.0, cy + 44.0), (cx + 108.0, cy + 56.0), 5)
    globo(sh, (cx + 84.0, cy + 12.0), (cx + 108.0, cy + 4.0), 1)
    nota_flecha(sh, (cx + 80.0, cy + 49.5), (cx + 108.0, cy + 42.0), "4× DIN 7984 – M5 × 12 – A2-70 (ver E4)", ha="left")
    nota_flecha(sh, (cx + 80.0, cy + 36.0), (cx + 108.0, cy + 30.0), "4× TUERCA EN T M5 (ver E4)", ha="left")

    # ----- Panel derecho: BORRADOR + NOTAS de resumen de las 4 interfaces -----
    BORR(sh, 246, 278)
    sh.notes([
        "NOTAS SOBRE UNIONES ENTRE SUBSISTEMAS:",
        "1. Tornillos y tuercas en T se representan sin cortar (clase 2).",
        "2. Detalle B (E5 ↔ E4): patrón cuadrado de 20 × 20 mm",
        "   (4 tornillos DIN 7984 M5 × 8 + 4 tuercas en T M5",
        "   contabilizados en el plano E4).",
        "3. Detalle C (E4 ↔ E1): patrón rectangular de 60 × 70 mm",
        "   (4 tornillos DIN 7984 M5 × 12 + 4 tuercas en T M5",
        "   contabilizados en E4); las columnas V-Slot 20×20 de E4",
        "   se fijan además con placas en L (ref. 16 de E1).",
        "4. Unión E2 ↔ E1 (tracción trasera al bastidor):",
        "   detallada en corte A–A del plano E2 (hoja 3).",
        "5. Unión E3 ↔ E1 (dirección delantera al bastidor):",
        "   detallada en corte A–A del plano E3 (hoja 3).",
        "6. Lista de partes y vistas generales: hoja 1.",
    ], x=246, y=264)

    sh.title_block(NOMBRE, "—", "E0", "1:1", "—", fecha=FECHA, excepciones=False, hoja="2 DE 2")
    sh.save(HERE / "E0_ensamble_general_hoja2_A3")


if __name__ == "__main__":
    import sys as _s
    hojas = _s.argv[1:] or ["1", "2"]
    if "1" in hojas: hoja1()
    if "2" in hojas: hoja2()
    print("ok E0 (2 hojas)")
