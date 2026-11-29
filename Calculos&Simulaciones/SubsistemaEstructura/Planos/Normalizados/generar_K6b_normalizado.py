"""Plano normalizado (borrador) del casquillo separador K6b, segun el curso 1MTR03.

Medidas del plano original K6b_casquillo_separador.png: tubo Ø13 x Ø10,2 x 16,00 ± 0,05,
de acero AISI 1045 o aluminio 6061-T6 (el plano original deja ambas opciones).

Representacion: pieza simetrica de revolucion en media seccion (clase 2): mitad superior
cortada y mitad inferior en vista exterior; medias cotas de diametro (clase 3).
"""
from pathlib import Path

from plano_pucp import Sheet, THICK, THIN

S = 5.0
MX, MY = 170.0, 180.0
sh = Sheet()
m = lambda x, r: (MX + S * x, MY + S * r)
L, RO, RI = 16.0, 6.5, 5.1

sec = [(0, RI), (L, RI), (L, RO), (0, RO)]
sh.hatch([[m(*p) for p in sec]])
sh.line([m(*p) for p in sec + [sec[0]]])
sh.line([m(0, -RO), m(L, -RO), m(L, 0)])
sh.line([m(0, -RO), m(0, 0)])
sh.line([m(0, 0), m(0, RI)])
sh.line([m(L, 0), m(L, RI)])
sh.centerline(m(-2, 0), m(L + 2, 0))

sh.hdim(m(0, 0)[0], m(L, 0)[0], m(0, RO)[1], m(L, RO)[1], m(0, RO)[1] + 10, "16,00 ± 0,05")
sh.half_vdim(m(4, 0)[0], m(4, -RO)[1], MY, "Ø13")
sh.half_vdim(m(11, 0)[0], m(11, RI)[1], MY, "Ø10,2", ty=MY + 12)

sh.draft_mark()
sh.notes([
    "NOTAS:",
    "1. Casquillo torneado en tubo de acero AISI 1045 o de Al 6061-T6. Cantidad: 2.",
    "2. Tolerancias generales ISO 2768-mK, salvo indicación.",
    "3. Las caras frontales apoyan solo en los aros interiores de los NTN 6800-2RS.",
    "4. Aristas sin cota: matar filo 0,3 × 45°.",
], y=72)
sh.title_block("CASQUILLO SEPARADOR DEL CUBO", "VER NOTA 1", "K6b", "5:1", "Ra 3,2", excepciones=False)
sh.save(Path(__file__).resolve().parent / "K6b_casquillo_separador_A3")
print("ok")
