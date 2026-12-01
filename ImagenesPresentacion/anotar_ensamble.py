"""Anota ENSAMBLE COMPLETO.png con flechas a cada subsistema.

Uso: python anotar_ensamble.py <salida.png>
Cada flecha avanza desde su etiqueta hacia el punto objetivo y se detiene en el
primer píxel no blanco, de modo que la punta queda sobre fondo blanco.
"""
import math, sys
from PIL import Image, ImageDraw, ImageFont

SRC = r"C:\Users\Mitsuki\Documents\TESIS\Recursos\Imagenes\ImagenesDisenoMecanico\Ensamble_Completo.png"
OUT = sys.argv[1]
S = 2            # supersampling
GAP = 4          # separación punta-pieza [px, sin escalar]
UMBRAL = 235     # luminancia por debajo de la cual el píxel es «pieza»

im = Image.open(SRC).convert("RGBA")
bg = Image.new("RGBA", im.size, (255, 255, 255, 255))
bg.alpha_composite(im)
crop = (270, 60, 960, 745)
img = bg.crop(crop).convert("RGB")
PADL, PADR = 330, 330
W, H = img.size[0] + PADL + PADR, img.size[1]
canvas = Image.new("RGB", (W, H), "white")
canvas.paste(img, (PADL, 0))
canvas = canvas.resize((W * S, H * S), Image.LANCZOS)
lum = canvas.convert("L")          # copia limpia para detectar piezas
d = ImageDraw.Draw(canvas)
font = ImageFont.truetype(r"C:\Windows\Fonts\arial.ttf", 32 * S)


def P(x, y):  # coordenadas de la imagen original -> lienzo
    return ((x - crop[0] + PADL) * S, (y - crop[1]) * S)


def punta(p0, p1):
    """Primer punto de la semirrecta p0->p1 que toca una pieza, retrocedido GAP."""
    dx, dy = p1[0] - p0[0], p1[1] - p0[1]
    n = int(math.hypot(dx, dy))
    for i in range(3 * n):
        x, y = p0[0] + dx * i / n, p0[1] + dy * i / n
        if lum.getpixel((int(x), int(y))) < UMBRAL:
            k = max(i - GAP * S, 0) / n
            return (p0[0] + dx * k, p0[1] + dy * k)
    raise ValueError(f"La flecha {p0}->{p1} no toca ninguna pieza")


def flecha(p0, objetivo, col=(0, 0, 0)):
    p1 = punta(p0, P(*objetivo))
    d.line([p0, p1], fill=col, width=3 * S)
    a = math.atan2(p1[1] - p0[1], p1[0] - p0[0])
    L, w = 16 * S, 7 * S
    bx, by = p1[0] - L * math.cos(a), p1[1] - L * math.sin(a)
    d.polygon([p1, (bx + w * math.sin(a), by - w * math.cos(a)),
               (bx - w * math.sin(a), by + w * math.cos(a))], fill=col)


def etiqueta(texto, tx, ty, objetivos, lado):
    """tx, ty: posición del texto en el lienzo sin escalar.
    lado 'r': texto a la derecha de la flecha; 'l': a la izquierda.
    objetivos: lista de (x, y) en la imagen original; la flecha i sale de la
    línea i del texto (o de la central si hay una sola)."""
    lineas = texto.split("\n")
    lh = 37 * S
    x, y = tx * S, ty * S
    for i, t in enumerate(lineas):
        d.text((x, y + i * lh), t, font=font, fill="black",
               anchor="ls" if lado == "r" else "rs")
    xs = x - 8 * S if lado == "r" else x + 8 * S
    if len(objetivos) == 1:
        ys = [y - 11 * S + (len(lineas) - 1) * lh / 2]
    else:
        ys = [y - 11 * S + i * lh for i in range(len(objetivos))]
    for yy, obj in zip(ys, objetivos):
        flecha((xs, yy), obj)


R = PADL + img.size[0] + 20  # inicio del texto en el margen derecho
etiqueta("Subsistema de\norientación", R, 70, [(905, 150)], "r")
etiqueta("Subsistema de\nelevación", R, 250, [(862, 293)], "r")
etiqueta("Estructura\nde soporte", PADL - 20, 390, [(372, 455)], "l")
# Rueda trasera izquierda (con motorreductor) y rueda delantera izquierda (con servomotor)
etiqueta("Subsistema de\ntracción y dirección", PADL - 20, 600,
         [(330, 590), (600, 690)], "l")

canvas.save(OUT, dpi=(300, 300))
print(canvas.size)
