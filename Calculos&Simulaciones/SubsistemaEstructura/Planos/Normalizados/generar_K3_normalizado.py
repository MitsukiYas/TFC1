"""Plano normalizado (borrador) del eje-brida superior K3, segun el curso 1MTR03.

Geometria tomada de K3_eje_brida_superior.png y de draw_k3() en ../generar_k2_k7_detallados.py:
Ø8 h6 (x = 0..9,7) con chavetero 2 x 1,2 x 8 (x = 0,7..8,7) y rosca axial M5 de 9 mm;
escalon R0,4; Ø10 f7 (x = 9,7..24,9); radio R0,4 al pie de la brida; brida Ø24 x 7
(x = 24,9..31,9) con chaflan 0,5 x 45 y 4 x M3 en PCD Ø14 a 45 grados;
los M3 se acortan a 3 mm de rosca (taladro Ø2,5 x 5,8, DIN 76-1) para no atravesar la brida;
chaflan 0,4 x 45 en el extremo del Ø8.

Representacion: los ejes no se cortan longitudinalmente (clase 2), asi que la vista
principal es exterior con dos secciones locales (M5 y un M3 girado al plano de la vista);
vista desde la derecha (primer diedro: a la izquierda) y seccion trasladada B-B.
"""
import math
from pathlib import Path

from plano_pucp import Sheet, THICK, THIN

S = 5.0
MX, MY = 190.0, 195.0            # vista principal: x = 0 y eje
EX, EY = 85.0, 195.0             # vista desde la derecha
BX, BY = 290.0, 100.0            # seccion B-B

sh = Sheet()
m = lambda x, r: (MX + S * x, MY + S * r)


def fillet(cx, cr, sgn=1, n=8):
    """Puntos de un radio R0,4 concavo con centro (cx, cr); sgn = -1 para la mitad inferior."""
    return [(cx + 0.4 * math.cos(math.radians(t)), sgn * (cr + 0.4 * math.sin(math.radians(t))))
            for t in [270 + 90 * i / n for i in range(n + 1)]]


TIP = 13.2 + 2.1 / math.tan(math.radians(59))      # punta del taladro Ø4,2 a 118 grados

# ---------------------------------------------------------------- vista exterior
# Los ejes no se cortan longitudinalmente (clase 2): vista exterior con dos secciones
# locales (mordeduras, limite 01.1 a mano alzada) para la rosca M5 y para un M3.
KW = math.sqrt(15)                                                 # arista del chavetero (r = 3,873)
top = ([(0, 0), (0, 3.6), (0.4, 4.0), (0.7, 4.0), (0.7, KW), (8.7, KW), (8.7, 4.0)]
       + fillet(9.3, 4.4) + [(9.7, 5.0)] + fillet(24.5, 5.4)
       + [(24.9, 12.0), (31.4, 12.0), (31.9, 11.5), (31.9, 0)])
bot = [(x, -r) for x, r in top if not (0.7 <= x <= 8.7 and abs(r - KW) < 1e-9)]
bot = [(x, -4.0) if (abs(x - 0.7) < 1e-9 or abs(x - 8.7) < 1e-9) else (x, r) for x, r in bot]
sh.line([m(*p) for p in top])
sh.line([m(*p) for p in bot])
for x, r0, r1 in ((0.4, 2.6, 4.0), (0.4, -4.0, -4.0), (9.7, 2.6, 5.0), (24.9, -12.0, 12.0),
                  (31.4, -11.5, 4.6), (31.4, 9.6, 11.5)):
    if r0 != r1:
        sh.line([m(x, r0), m(x, r1)])
sh.centerline(m(-2, 0), m(34, 0))


def wavy(p0, p1, amp=0.18, n=60, waves=2.5):
    """Linea a mano alzada (01.1) para el limite de una seccion local."""
    pts = []
    dx, dr = p1[0] - p0[0], p1[1] - p0[1]
    L = math.hypot(dx, dr)
    nx, nr = -dr / L, dx / L
    for i in range(n + 1):
        t = i / n
        w = amp * math.sin(2 * math.pi * waves * t)
        pts.append((p0[0] + dx * t + nx * w, p0[1] + dr * t + nr * w))
    return pts


# seccion local 1: rosca M5 (x = 0..15,5; r = -contorno..2,6)
TIP = 13.2 + 2.1 / math.tan(math.radians(59))      # punta del taladro Ø4,2 a 118 grados
w_right = wavy((15.5, -5.0), (15.5, 2.6))
w_top = wavy((15.5, 2.6), (0.0, 2.6), waves=4)
reg1 = [(0, 2.6), (0, -3.6), (0.4, -4.0)] + fillet(9.3, 4.4, -1) + [(9.7, -5.0)] + w_right + w_top[1:]
hole1 = [(0, -2.1), (13.2, -2.1), (TIP, 0), (13.2, 2.1), (0, 2.1)][::-1]
sh.hatch([[m(*p) for p in reg1], [m(*p) for p in hole1]])
sh.line([m(*p) for p in w_right + w_top[1:]], THIN)
sh.line([m(0, 2.1), m(13.2, 2.1), m(TIP, 0), m(13.2, -2.1), m(0, -2.1)])   # cresta (taladro) gruesa
for r in (2.5, -2.5):
    sh.line([m(0, r), m(9.0, r)], THIN)                            # fondo de rosca fino
sh.line([m(9.0, -2.5), m(9.0, 2.5)])                               # limite de rosca

# seccion local 2: un M3 girado al plano de la vista (x = 25,1..31,9; r = 4,6..9,6)
w_l = wavy((31.9, 9.6), (25.1, 9.6), waves=2)
w_b = wavy((25.1, 9.6), (25.1, 4.6), waves=2)
w_bb = wavy((25.1, 4.6), (31.9, 4.6), waves=2)
reg2 = w_l + w_b[1:] + w_bb[1:]
hole2 = [(31.9, 8.25), (26.1, 8.25), (25.349, 7.0), (26.1, 5.75), (31.9, 5.75)][::-1]
sh.hatch([[m(*p) for p in reg2], [m(*p) for p in hole2]])
sh.line([m(*p) for p in reg2], THIN)
sh.line([m(31.9, 8.25), m(26.1, 8.25), m(25.349, 7.0), m(26.1, 5.75), m(31.9, 5.75)])
for r in (5.5, 8.5):
    sh.line([m(28.9, r), m(31.9, r)], THIN)
sh.line([m(28.9, 5.5), m(28.9, 8.5)])
sh.centerline(m(24.4, 7.0), m(33.5, 7.0))

# cotas de longitud (chavetero: tolerancia de longitud +0,2, tabla DIN 6885 de la clase 10)
sh.hdim(m(0, 0)[0], m(0.7, 0)[0], m(0, 4)[1], m(0.7, 4)[1], MY + 67, "0,7", inside=False, tx=MX - 7)
sh.hdim(m(0.7, 0)[0], m(8.7, 0)[0], m(0.7, 4)[1], m(8.7, 4)[1], MY + 67, r"$8^{+0{,}2}$")
sh.hdim(m(0, 0)[0], m(9.7, 0)[0], m(0, 4)[1], m(9.7, 5)[1], MY + 76, "9,7")
sh.hdim(m(9.7, 0)[0], m(24.9, 0)[0], m(9.7, 5)[1], m(24.9, 12)[1], MY + 76, "(15,2)")
sh.hdim(m(24.9, 0)[0], m(31.9, 0)[0], m(24.9, 12)[1], m(31.9, 11.5)[1], MY + 76, "7")
sh.hdim(m(0, 0)[0], m(31.9, 0)[0], m(0, 4)[1], m(31.9, 11.5)[1], MY + 85, "31,9")

# cotas de diametro (Ø8 h6 se acota en la seccion B-B)
sh.vdim(m(17, -5)[1], m(17, 5)[1], m(17, -5)[0], m(17, 5)[0], m(17, 0)[0] - 0.01, "Ø10 f7")
sh.vdim(m(31.4, -12)[1], m(31.4, 12)[1], m(31.4, -12)[0], m(31.4, 12)[0], m(31.9, 0)[0] + 12, "Ø24")

# chaflanes y radios
sh.leader(m(0.2, 3.8), (176, 232), "0,4 × 45°", shelf=20)
sh.leader(m(31.65, 11.75), (362, 262), "0,5 × 45°", ha="left", shelf=20)
p = (24.5 + 0.4 * math.cos(math.radians(315)), 5.4 + 0.4 * math.sin(math.radians(315)))
sh.leader(m(*p), (302, 240), "R0,4 (2×)", shelf=20)

# rugosidad
sh.ra(m(13, 5)[0], m(13, 5)[1], "Ra 1,6")

# plano de corte B-B (x = 4,7), vista hacia +x
xb = m(4.7, 0)[0]
sh.centerline((xb, MY - 23), (xb, MY + 23))
sh.section_arrows((xb, MY + 23), (0, 1), (1, 0), "B")
sh.section_arrows((xb, MY - 23), (0, -1), (1, 0), "B")

# ---------------------------------------------------------------- vista desde la derecha
e = lambda u, v: (EX + S * u, EY + S * v)
sh.circle(e(0, 0), S * 24)
sh.circle(e(0, 0), S * 23)
sh.circle(e(0, 0), S * 14, THIN, "-")
sh.ax.lines[-1].set_linestyle((0, (8 * 72 / 25.4, 1 * 72 / 25.4, 0.5 * 72 / 25.4, 1 * 72 / 25.4)))
for k in range(4):
    a = math.radians(45 + 90 * k)
    c = e(7 * math.cos(a), 7 * math.sin(a))
    sh.circle(c, S * 2.5)                                          # cresta (taladro) gruesa
    sh.arc(c, S * 1.5, 100, 370, THIN)                             # fondo de rosca 3/4
    ra_ = 7 * math.cos(a), 7 * math.sin(a)
    sh.centerline(e(ra_[0] * 0.55, ra_[1] * 0.55), e(ra_[0] * 1.35, ra_[1] * 1.35))
sh.centerline(e(-13.5, 0), e(13.5, 0))
sh.centerline(e(0, -13.5), e(0, 13.5))
r_arc = S * 9.5
sh.arc(e(0, 0), r_arc, 0, 45, THIN)
sh.arrow(e(9.5, 0), (0, -1), 2.5)
sh.arrow(e(9.5 * math.cos(math.radians(45)), 9.5 * math.sin(math.radians(45))),
         (-math.sin(math.radians(45)), math.cos(math.radians(45))), 2.5)
sh.text(e(0, 0)[0] + (r_arc + 1.5) * math.cos(math.radians(22)),
        e(0, 0)[1] + (r_arc + 1.5) * math.sin(math.radians(22)), "45°", ha="left", va="center")
a = math.radians(100)
sh.leader(e(7 * math.cos(a), 7 * math.sin(a)), (62, 266), "Ø14 (*)", ha="left", shelf=22)
c = e(7 * math.cos(math.radians(315)), 7 * math.sin(math.radians(315)))
sh.leader((c[0] + S * 1.25 * math.cos(math.radians(315)), c[1] + S * 1.25 * math.sin(math.radians(315))),
          (150, 140), "M3 × 3 / Ø2,5 × 5,8 (4×)", ha="left", shelf=54)

# ---------------------------------------------------------------- seccion B-B
b = lambda u, v: (BX + S * u, BY + S * v)
a0 = 90 + math.degrees(math.asin(0.25))
outer = [(4 * math.cos(math.radians(t)), 4 * math.sin(math.radians(t)))
         for t in [a0 + (360 - 2 * (a0 - 90)) * i / 120 for i in range(121)]]
outer += [(1.0, 2.8), (-1.0, 2.8)]
hole = [(2.1 * math.cos(math.radians(t)), 2.1 * math.sin(math.radians(t))) for t in range(360, 0, -4)]
sh.hatch([[b(*p) for p in outer], [b(*p) for p in hole]])
sh.line([b(*p) for p in outer + [outer[0]]])
sh.circle(b(0, 0), S * 4.2)
sh.arc(b(0, 0), S * 2.5, 100, 370, THIN)
sh.centerline(b(-5.5, 0), b(5.5, 0))
sh.centerline(b(0, -5.5), b(0, 5.5))
sh.text(BX + 6, BY + 36, "B–B", 5)
p = b(4 * math.cos(math.radians(200)), 4 * math.sin(math.radians(200)))
sh.leader(p, (262, 80), "Ø8 h6", shelf=36)
sh.ra(246.5, 80, "Ra 1,6", h=2.5)
sh.vdim(b(0, -4)[1], b(0, 2.8)[1], b(0, -4)[0], b(1, 2.8)[0], BX + 30, r"$6{,}8^{\,0}_{-0{,}1}$")
sh.hdim(b(-1, 0)[0], b(1, 0)[0], b(-1, 2.8)[1], b(1, 2.8)[1], BY + 27, "2 N9", inside=False, tx=BX - 14)
p = b(2.1 * math.cos(math.radians(-45)), 2.1 * math.sin(math.radians(-45)))
sh.leader(p, (330, 80), "M5 × 9 / Ø4,2 × 13,2", ha="left", shelf=52)

# ---------------------------------------------------------------- notas y cajetin
sh.draft_mark()
sh.notes([
    "NOTAS:",
    "1. Pieza torneada en barra de acero AISI 1045. Cantidad: 2.",
    "2. Tolerancias generales ISO 2768-mK, salvo indicación.",
    "3. Ajustes ISO 286: Ø8 h6 = 0 / −0,009; Ø10 f7 = −0,013 / −0,028.",
    "4. Chavetero DIN 6885-1 para chaveta A 2 × 2 × 8: t1 = 1,2 (+0,1), r2 = 0,08–0,16.",
    "5. (*) PCD Ø14 por confirmar con el disco estriado 25T del servo.",
    "6. Taladro M5 según DIN 76-1 (e1 = 4,2): Ø4,2 × 13,2.",
    "7. M3: taladro según DIN 76-1 (e1 = 2,8). Secciones locales: M5 y un M3 girado.",
    "8. Aristas sin cota: matar filo 0,3 × 45°.",
], y=72)
sh.title_block("EJE-BRIDA SUPERIOR DEL PIVOTE", "AISI 1045", "K3", "5:1", "Ra 3,2")
sh.save(Path(__file__).resolve().parent / "K3_eje_brida_superior_A3")
print("ok")
