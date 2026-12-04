# -*- coding: utf-8 -*-
"""Genera el póster A1 (59,4 x 84,1 cm) de la Feria MTR 2026-2 en formato PPTX
para importarlo en Canva.  Ejecutar:  python build_poster.py
Reglas MTR: banner PUCP sin editar, Arial, paleta 5A1877 / FFFFFF / 8D5B87 / 1DE9B6,
fondo sin imágenes, formato de dos filas, textos de máx. 50 palabras."""
import os
from PIL import Image
from pptx import Presentation
from pptx.util import Cm, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR

HERE = os.path.dirname(os.path.abspath(__file__))
A = os.path.join(HERE, "assets")
OUT = os.path.join(HERE, "POSTER_TFC2_FeriaMTR_2026-2.pptx")

PURPLE = RGBColor(0x5A, 0x18, 0x77)
LPURPLE = RGBColor(0x8D, 0x5B, 0x87)
TURQ = RGBColor(0x1D, 0xE9, 0xB6)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
FONT = "Arial"

W, H = 59.4, 84.1
M = 1.5  # margen lateral

prs = Presentation()
prs.slide_width, prs.slide_height = Cm(W), Cm(H)
sl = prs.slides.add_slide(prs.slide_layouts[6])
sl.background.fill.solid()
sl.background.fill.fore_color.rgb = WHITE


# ---------------------------------------------------------------- helpers
def box(x, y, w, h, fill=None, line=None, lw=0, shape=MSO_SHAPE.RECTANGLE, radius=None, name=None):
    s = sl.shapes.add_shape(shape, Cm(x), Cm(y), Cm(w), Cm(h))
    if radius is not None:
        s.adjustments[0] = radius
    if fill is None:
        s.fill.background()
    else:
        s.fill.solid(); s.fill.fore_color.rgb = fill
    if line is None:
        s.line.fill.background()
    else:
        s.line.color.rgb = line; s.line.width = Pt(lw)
    s.shadow.inherit = False
    if name:
        s.name = name
    return s


def text(x, y, w, h, paras, size=24, color=PURPLE, bold=False, align=PP_ALIGN.LEFT,
         anchor=MSO_ANCHOR.TOP, spacing=1.0, after=0, name=None, shape=None):
    """paras: str | list of str | list of list[(txt, {opts})] runs."""
    s = shape or sl.shapes.add_textbox(Cm(x), Cm(y), Cm(w), Cm(h))
    if name:
        s.name = name
    tf = s.text_frame
    tf.word_wrap = True
    tf.auto_size = None
    tf.vertical_anchor = anchor
    tf.margin_left = tf.margin_right = Cm(0.15)
    tf.margin_top = tf.margin_bottom = Cm(0.05)
    if isinstance(paras, str):
        paras = [paras]
    for i, p in enumerate(paras):
        para = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        para.alignment = align
        para.line_spacing = spacing
        para.space_after = Pt(after)
        runs = p if isinstance(p, list) else [(p, {})]
        for t, o in runs:
            r = para.add_run(); r.text = t
            f = r.font; f.name = FONT
            f.size = Pt(o.get("size", size)); f.bold = o.get("bold", bold)
            f.color.rgb = o.get("color", color)
    return s


def pic(path, x, y, w, h, align="c", valign="m", name=None):
    """Inserta la imagen ajustada dentro de la caja (x,y,w,h) conservando proporción."""
    iw, ih = Image.open(path).size
    k = min(w / iw, h / ih)
    pw, ph = iw * k, ih * k
    px = x + {"l": 0, "c": (w - pw) / 2, "r": w - pw}[align]
    py = y + {"t": 0, "m": (h - ph) / 2, "b": h - ph}[valign]
    p = sl.shapes.add_picture(path, Cm(px), Cm(py), Cm(pw), Cm(ph))
    if name:
        p.name = name
    return p, (px, py, pw, ph)


def section_bar(x, y, w, title, h=1.7, size=34):
    box(x, y, w, h, fill=PURPLE, name=f"Barra {title}")
    box(x, y, 0.55, h, fill=TURQ, name=f"Acento {title}")
    text(x + 0.9, y, w - 1.0, h, title, size=size, color=WHITE, bold=True,
         anchor=MSO_ANCHOR.MIDDLE, name=f"Título {title}")


def tab(x, y, w, h, label, size=26, fill=TURQ, color=PURPLE):
    s = box(x, y, w, h, fill=fill, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.5, name=f"Etiqueta {label}")
    text(0, 0, 0, 0, label, size=size, color=color, bold=True, align=PP_ALIGN.CENTER,
         anchor=MSO_ANCHOR.MIDDLE, shape=s)
    return s


A_ = lambda f: os.path.join(A, f)

# ---------------------------------------------------------------- 1. Banner PUCP (no editar)
sl.shapes.add_picture(A_("banner_feriaMTR_2026-2.png"), 0, 0, Cm(W), Cm(268 / 72 * 2.54)).name = "Banner PUCP (NO EDITAR)"
y = 268 / 72 * 2.54  # 9.45 cm

# ---------------------------------------------------------------- 2. Título + autores
text(M, y + 0.75, W - 2 * M, 4.4,
     "DISEÑO DE ROBOT AUTÓNOMO PARA MEDICIÓN DE VARIABLES CLIMÁTICAS EN SISTEMAS FOTOVOLTAICOS",
     size=50, bold=True, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, spacing=0.95, name="Título del proyecto")
text(M, y + 5.25, W - 2 * M, 1.3,
     "Pedro Mitsuki Yasuda Larrea   |   Asesor: MSc. Arturo Berastain   |   1MTR02 – Trabajo de Fin de Carrera 2",
     size=26, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, name="Autor, asesor y curso")
ln = sl.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Cm(M), Cm(y + 6.85), Cm(W - M), Cm(y + 6.85))
ln.line.color.rgb = LPURPLE; ln.line.width = Pt(2.5)

# ---------------------------------------------------------------- 3. Resumen (<= 50 palabras)
ry = y + 7.9   # 17.35
rh = 5.3
box(M, ry, W - 2 * M, rh, line=PURPLE, lw=4.5, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.12, name="Marco resumen")
text(M + 1.0, ry + 0.95, W - 2 * M - 2.0, rh - 1.2,
     "Las estaciones meteorológicas fijas no capturan la variabilidad climática de las plantas solares en "
     "terreno irregular. Se diseñó un robot autónomo que recorre sus pasillos y mide irradiancia, temperatura, "
     "viento y humedad en múltiples puntos según la norma IEC 61724-1, transmitiendo los datos por LoRa a una "
     "estación base.",
     size=27, align=PP_ALIGN.JUSTIFY, anchor=MSO_ANCHOR.MIDDLE, spacing=1.05, name="Texto resumen")
tab(M + 1.0, ry - 0.85, 8.0, 1.7, "RESUMEN", size=28, fill=PURPLE, color=WHITE)

# ---------------------------------------------------------------- 4. Descripción del diseño (fila 1)
dy = ry + rh + 0.9   # 23.55
section_bar(M, dy, W - 2 * M, "DESCRIPCIÓN DEL DISEÑO")

top = dy + 2.3       # inicio de contenido
col_w = 12.6
card_h = 10.6
gap = 0.8
render_box = (M + col_w + 0.6, top, W - 2 * (M + col_w + 0.6), 2 * card_h + gap)

# Render principal (abarca ambas filas de tarjetas)
pic(A_("render_ensamble_hd.png"), *render_box, name="Render ensamble general")

subs = [  # (archivo, etiqueta, descripción, columna, fila)
    ("sub_orientacion.png", "Orientación", "Sinfín–corona autobloqueante\ninclinación ±0,5° (IEC 61724-1)", 0, 0),
    ("sub_traccion.png", "Tracción", "2 motorreductores 24 V con\nencoder · pendientes de 16°", 0, 1),
    ("sub_elevacion.png", "Elevación", "Brazos\nparalelos:\nsensor a\n1,30 m\n\nResortes\nreducen el\ntorque 22 %", 1, 0),
    ("sub_direccion.png", "Dirección", "Servomotores\ny geometría\nAckermann\n\nRadio de\ngiro mínimo\n0,86 m", 1, 1),
]
for f, lab, desc, c, r in subs:
    cx = M if c == 0 else W - M - col_w
    cy = top + r * (card_h + gap)
    box(cx, cy + 0.85, col_w, card_h - 0.85, line=LPURPLE, lw=2, shape=MSO_SHAPE.ROUNDED_RECTANGLE,
        radius=0.06, name=f"Tarjeta {lab}")
    iw, ih = Image.open(A_(f)).size
    if ih > 1.3 * iw:  # imagen vertical: imagen a la izquierda, texto a la derecha
        img_w = col_w * 0.52
        pic(A_(f), cx + 0.5, cy + 1.95, img_w, card_h - 2.5, name=f"Render {lab}")
        text(cx + img_w + 0.7, cy + 1.95, col_w - img_w - 1.0, card_h - 2.5, desc.split("\n"), size=21,
             align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, name=f"Descripción {lab}")
    else:
        pic(A_(f), cx + 0.6, cy + 1.95, col_w - 1.2, card_h - 4.75, name=f"Render {lab}")
        text(cx + 0.3, cy + card_h - 2.7, col_w - 0.6, 2.5, desc.split("\n"), size=21,
             align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, name=f"Descripción {lab}")
    tab(cx + (col_w - 8.4) / 2, cy, 8.4, 1.7, lab, size=28)

# Etiqueta de estructura (esquina inferior derecha del render, con línea guía al bastidor)
rx, ry2, rw, rh2 = render_box
lx, ly = rx + rw - 11.0, ry2 + rh2 - 1.6
guide = sl.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Cm(lx + 5.5), Cm(ly), Cm(rx + rw * 0.66), Cm(ry2 + rh2 * 0.80))
guide.line.color.rgb = PURPLE; guide.line.width = Pt(3); guide.name = "Guía estructura"
tab(lx, ly, 11.0, 1.6, "Estructura V-Slot", size=24, fill=PURPLE, color=WHITE)

# Franja de características principales
ky = top + 2 * card_h + gap + 0.8
kh = 4.3
box(M, ky, W - 2 * M, kh, fill=PURPLE, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.15, name="Franja características")
kpis = [("ruler", "1,30 m", "altura del sensor"), ("mountain", "16°", "pendiente máxima"),
        ("clock", "80 min", "de autonomía"), ("antenna", "> 200 m", "enlace LoRa 915 MHz"),
        ("stop", "< 0,1 s", "parada de emergencia")]
kw = (W - 2 * M) / len(kpis)
for i, (ic, val, lab) in enumerate(kpis):
    kx = M + i * kw
    pic(A_(f"icon_{ic}_turq.png"), kx + 0.6, ky + 0.9, 2.8, 2.8, name=f"Ícono {lab}")
    text(kx + 3.5, ky + 0.75, kw - 3.7, 1.7, val, size=36, bold=True, color=WHITE, anchor=MSO_ANCHOR.BOTTOM,
         name=f"Valor {lab}")
    text(kx + 3.5, ky + 2.45, kw - 3.7, 1.6, lab, size=19, color=WHITE, anchor=MSO_ANCHOR.TOP, name=f"Etiqueta {lab}")

# Ventajas vs. sistemas existentes / propuestas de mejora (<= 50 palabras c/u)
vy = ky + kh + 0.8
vh = 7.6
half = (W - 2 * M - 1.0) / 2
blocks = [
    ("Frente a sistemas existentes", [
        "Un solo equipo móvil mide en múltiples puntos, en vez de pocas estaciones fijas.",
        "Eleva el piranómetro a 1,30 m y lo alinea con los paneles (±0,5°).",
        "Opera en pendientes de 16° con 80 min de autonomía y parada de emergencia por hardware.",
    ]),
    ("Propuestas de mejora", [
        "Detección y evasión de obstáculos (LiDAR o visión).",
        "Suspensión para no descargar ruedas en terreno irregular.",
        "Estación de carga autónoma.",
        "Más protocolos y sensores meteorológicos compatibles.",
        "Construcción y validación en campo del prototipo.",
    ]),
]
for i, (ttl, items) in enumerate(blocks):
    bx = M + i * (half + 1.0)
    box(bx, vy + 0.85, half, vh - 0.85, line=LPURPLE, lw=2, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.06,
        name=f"Marco {ttl}")
    text(bx + 0.8, vy + 2.0, half - 1.4, vh - 2.4, [[("•  ", {"bold": True, "color": LPURPLE}), (t, {})] for t in items],
         size=22, spacing=1.0, after=6 if len(items) < 5 else 2, anchor=MSO_ANCHOR.MIDDLE, name=f"Texto {ttl}")
    tab(bx + 0.8, vy, len(ttl) * 0.5 + 2.4, 1.7, ttl, size=25, fill=TURQ)

# ---------------------------------------------------------------- 5. Fila 2: Extras + Conclusiones
ey = vy + vh + 0.9
ex_w = 36.0
cx0 = M + ex_w + 1.0
cw = W - M - cx0
section_bar(M, ey, ex_w, "EXTRAS")
section_bar(cx0, ey, cw, "CONCLUSIONES")

gy = ey + 2.2
bottom = H - 1.0
gh = bottom - gy
cellw = (ex_w - 1.0) / 2
h_big = (gh - 0.8) * 0.62
h_small = (gh - 0.8) - h_big
h_half = (gh - 0.8) / 2
extras = [  # (archivo, leyenda, x, y, w, h)
    ("x_diagrama_bloques.png", "Diagrama de bloques de la arquitectura eléctrica", M, gy, cellw, h_big),
    ("x_navegacion_trayectoria.png", "EKF + Pure Pursuit: error lateral 0,18 m RMS", M, gy + h_big + 0.8, cellw, h_small),
    ("x_pcb_potencia.png", "PCB de potencia 4 capas · Li-ion 25,2 V / 9 Ah", M + cellw + 1.0, gy, cellw, h_half),
    ("x_fea_elevacion.png", "FEA elevación: σmáx 106 MPa · FS 1,95", M + cellw + 1.0, gy + h_half + 0.8, cellw, h_half),
]
for f, cap, gx, gyy, cellw_, cellh in extras:
    cellw = cellw_
    box(gx, gyy, cellw, cellh, line=LPURPLE, lw=2, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.05, name=f"Marco {cap}")
    if f == "x_fea_elevacion.png":
        iw = cellw - 3.4
        pic(A_(f), gx + 0.4, gyy + 0.4, iw, cellh - 2.6, name="FEA elevación")
        pic(A_("x_fea_colorbar.png"), gx + 0.4 + iw, gyy + 0.4, 2.4, cellh - 2.6, name="Escala FEA")
    else:
        pic(A_(f), gx + 0.4, gyy + 0.4, cellw - 0.8, cellh - 2.6, name=f"Figura {cap}")
    text(gx + 0.3, gyy + cellh - 2.15, cellw - 0.6, 1.9, cap, size=19, bold=True, align=PP_ALIGN.CENTER,
         anchor=MSO_ANCHOR.MIDDLE, name=f"Leyenda {cap}")

concl = [  # <= 50 palabras en total
    ("Sensor en posición", "1,30 m e inclinación ±0,5°, dentro de la IEC 61724-1."),
    ("Movilidad", "sube pendientes de 16° con 80 min de autonomía."),
    ("Datos en tiempo real", "el enlace LoRa supera los 200 m requeridos."),
    ("Diseño validado", "FEA y simulaciones de control respaldan construir el prototipo."),
]
ch = (gh - 0.6 * (len(concl) - 1)) / len(concl)
for i, (h1, t1) in enumerate(concl):
    yy = gy + i * (ch + 0.6)
    box(cx0, yy, cw, ch, fill=PURPLE, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.1, name=f"Conclusión {i+1}")
    pic(A_("icon_check_turq.png"), cx0 + 0.6, yy + (ch - 2.6) / 2, 2.6, 2.6, name=f"Check {i+1}")
    text(cx0 + 3.6, yy + 0.3, cw - 4.0, ch - 0.6,
         [[(h1, {"bold": True, "size": 26, "color": TURQ})], [(t1, {})]],
         size=22, color=WHITE, anchor=MSO_ANCHOR.MIDDLE, spacing=1.0, after=4, name=f"Texto conclusión {i+1}")

prs.save(OUT)
print("OK ->", OUT, "| extras top:", round(ey, 2), "| bottom:", bottom)
