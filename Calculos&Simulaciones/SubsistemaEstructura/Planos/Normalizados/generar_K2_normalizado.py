"""Plano normalizado (borrador) del pasador inferior del pivote K2, segun el curso 1MTR03.

Medidas del plano original K2_pasador_inferior.png: cabeza Ø12 x 3 con chaflan 0,5 x 45;
tramo Ø8 js6 de 12 (fijo en F2 con Loctite 638); tramo Ø8 f7 de 10,5 (gira en el buje GGB
BB0810DP4); chaflan 0,6 x 45 en el extremo; largo total 25,5 ± 0,1. AISI 1045 rectificado.

Representacion: pasador (pieza de revolucion que no se corta, clase 2), una sola vista con
cotas de diametro (clase 1). El cambio de zona de tolerancia se marca con linea fina 01.1.
"""
from pathlib import Path

from plano_pucp import Sheet, THICK, THIN

S = 5.0
MX, MY = 150.0, 185.0
sh = Sheet()
m = lambda x, r: (MX + S * x, MY + S * r)

top = [(0, 5.5), (0.5, 6.0), (3, 6.0), (3, 4.0), (24.9, 4.0), (25.5, 3.4)]
bot = [(x, -r) for x, r in top]
sh.line([m(*p) for p in top] + [m(*p) for p in bot[::-1]] + [m(*top[0])])
for x, r in ((0.5, 6.0), (3, 6.0), (24.9, 4.0)):
    sh.line([m(x, -r), m(x, r)])
sh.line([m(15, -4), m(15, 4)], THIN)                              # limite entre zonas js6 y f7
sh.centerline(m(-2, 0), m(28, 0))

y1 = MY + S * 6 + 9
sh.hdim(m(0, 0)[0], m(3, 0)[0], m(0, 6)[1], m(3, 6)[1], y1, "3", inside=False, tx=m(0, 0)[0] - 6)
sh.hdim(m(3, 0)[0], m(15, 0)[0], m(3, 6)[1], m(15, 4)[1], y1, "12")
sh.hdim(m(15, 0)[0], m(25.5, 0)[0], m(15, 4)[1], m(25.5, 3.4)[1], y1, "(10,5)")
sh.hdim(m(0, 0)[0], m(25.5, 0)[0], m(0, 6)[1], m(25.5, 3.4)[1], y1 + 10, "25,5 ± 0,1")
for x, R, s in ((1.75, 6, "Ø12"), (9, 4, "Ø8 js6"), (20.5, 4, "Ø8 f7")):
    xd = m(x, 0)[0]
    sh.line([(xd, m(0, -R)[1]), (xd, m(0, R)[1])], THIN)
    sh.arrow((xd, m(0, -R)[1]), (0, -1))
    sh.arrow((xd, m(0, R)[1]), (0, 1))
    sh.text(xd - 0.8, MY, s, rot=90, ha="right", va="center")
sh.leader(m(0.25, 5.75), (MX - 12, MY + 20), "0,5 × 45°", shelf=22)
sh.leader(m(25.2, 3.7), (m(25.5, 0)[0] + 14, MY + S * 6 + 2), "0,6 × 45°", ha="left", shelf=22)
for x in (8.0, 19.0):                                               # rugosidad de los tramos de ajuste
    p = m(x + 2, -4)
    knee = (p[0] - 6, p[1] - 14)
    sh.line([p, knee], THIN)
    sh.arrow(p, (p[0] - knee[0], p[1] - knee[1]))
    sh.line([knee, (knee[0] - 20, knee[1])], THIN)
    sh.ra(knee[0] - 14, knee[1], "Ra 1,6", h=2.5)

sh.draft_mark()
sh.notes([
    "NOTAS:",
    "1. Pasador de acero AISI 1045 rectificado. Cantidad: 2.",
    "2. Tolerancias generales ISO 2768-mK, salvo indicación.",
    "3. Ajustes ISO 286: Ø8 js6 = ±0,0045; Ø8 f7 = −0,013 / −0,028.",
    "4. Ø8 js6: fijo en F2 (Ø8 H7/js6) con Loctite 638; Ø8 f7: gira en GGB BB0810DP4.",
    "5. Aristas sin cota: matar filo 0,3 × 45°.",
], y=72)
sh.title_block("PASADOR INFERIOR DEL PIVOTE", "AISI 1045", "K2", "5:1", "Ra 3,2")
sh.save(Path(__file__).resolve().parent / "K2_pasador_inferior_A3")
print("ok")
