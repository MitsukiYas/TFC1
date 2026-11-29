"""Planos normalizados (borrador) de los casquillos separadores traseros T4 (26) y T5 (23).

Medidas de BOM_traccion_trasera.md y TRACCION_CONJUNTO.png: tubo Ø16 x Ø12,2 de acero o de
Al 6061-T6, de 26 (interior, entre las pistas interiores de los dos SKF 6001) y de 23 (exterior,
entre la brida de arrastre y la pista interior del rodamiento exterior). El plano original no
les asigna numero de parte; se usan T4 y T5.

Representacion: media seccion (clase 2) con medias cotas de diametro (clase 3). Escala 5:1.
"""
from pathlib import Path

from plano_pucp import Sheet, THICK, THIN

S = 5.0
RO, RI = 8.0, 6.1
for num, L, nombre, uso in (("T4", 26.0, "CASQUILLO INTERIOR DEL SEMIEJE",
                             "entre las pistas interiores de los dos SKF 6001-2RS"),
                            ("T5", 23.0, "CASQUILLO EXTERIOR DEL SEMIEJE",
                             "entre la brida de arrastre y la pista interior del rodamiento exterior")):
    sh = Sheet()
    MX, MY = 210.0 - S * L / 2, 175.0
    m = lambda x, r: (MX + S * x, MY + S * r)
    sec = [(0, RI), (L, RI), (L, RO), (0, RO)]
    sh.hatch([[m(*p) for p in sec]])
    sh.line([m(*p) for p in sec + [sec[0]]])
    sh.line([m(0, -RO), m(L, -RO), m(L, RI)])
    sh.line([m(0, -RO), m(0, RI)])
    sh.centerline(m(-2, 0), m(L + 2, 0))
    sh.hdim(m(0, 0)[0], m(L, 0)[0], m(0, RO)[1], m(L, RO)[1], m(0, RO)[1] + 10, f"{L:.0f}")
    sh.half_vdim(m(L * 0.25, 0)[0], m(0, -RO)[1], MY, "Ø16")
    sh.half_vdim(m(L * 0.7, 0)[0], m(0, RI)[1], MY, "Ø12,2", ty=MY + 15)
    sh.draft_mark()
    sh.notes([
        "NOTAS:",
        "1. Casquillo torneado en tubo de acero o de Al 6061-T6. Cantidad: 2.",
        "2. Tolerancias generales ISO 2768-mK, salvo indicación.",
        f"3. Montaje: {uso}.",
        "4. Aristas sin cota: matar filo 0,3 × 45°.",
    ], y=72)
    sh.title_block(nombre, "VER NOTA 1", num, "5:1", "Ra 3,2", excepciones=False)
    sh.save(Path(__file__).resolve().parent / f"{num}_casquillo_{int(L)}_A3")
print("ok")
