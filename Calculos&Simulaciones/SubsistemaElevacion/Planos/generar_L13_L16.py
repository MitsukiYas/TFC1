"""Planos normalizados (borrador) de L13 casquillo de los resortes, L14 soporte en L, L15 varilla transversal
y L16 varilla de anclaje del mecanismo de elevacion, segun 1MTR03. Medidas del STEP MECANISMO_ELEVACION.
- L13: Ø22 x 120,5 con agujero Ø8,1 pasante (gira sobre el pasador Ø7,87). POM-C.
- L14: bloque en L invertida 18 x 18 x 34,4: pared vertical de 4,36 y cabeza de 9 (z 25,4..34,4);
  Ø5,5 horizontal en la pared (z = 12,7, centrado) y Ø6 vertical en la cabeza (a 9 / 9). Al 6061-T6 fresado.
- L15: Ø8 x 146 con extremos Ø6 x 7,5 (lisos, a presion en los Ø6 de L14).
- L16: Ø8 x 246,9 con extremos Ø6 x 6,5 (lisos, a presion en los Ø6 de las placas L11 y L12).
"""
import math, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "SubsistemaEstructura" / "Planos" / "Normalizados"))
from plano_pucp import Sheet, THICK, THIN
from dibujo_avanzado import wavy_paper

BORR = lambda sh: sh.text(25, 282, "BORRADOR — no válido para fabricación", 3.5, ha="left", va="top", color="#c00000")

# =================================================================== L13 casquillo (corte longitudinal, 1:1)
sh = Sheet()
L, D, d, CH = 120.5, 22.0, 8.1, 0.5
MX, MY = 150.0, 200.0
m = lambda s, r: (MX + 2 * s, MY + 2 * r)
for sg in (1, -1):
    reg = [(CH, sg * D / 2), (L - CH, sg * D / 2), (L, sg * (D / 2 - CH)), (L, sg * (d / 2 + CH)), (L - CH, sg * d / 2),
           (CH, sg * d / 2), (0, sg * (d / 2 + CH)), (0, sg * (D / 2 - CH))]
    sh.hatch([[m(*p) for p in reg]], spacing=2.0)
    sh.line([m(*p) for p in reg + [reg[0]]])
sh.line([m(CH, -d / 2), m(CH, d / 2)]); sh.line([m(L - CH, -d / 2), m(L - CH, d / 2)])
sh.centerline(m(-4, 0), m(L + 4, 0))
sh.text(MX + L, MY + D + 24, "A–A (2:1)", 5)
sh.hdim(m(0, 0)[0], m(L, 0)[0], MY + D, MY + D, MY + D + 12, "120,5")
for x, r, t in ((20, D, "Ø22"), (60, d, "Ø8,1 H9*")):
    xd = m(x, 0)[0]
    sh.line([(xd, MY - r), (xd, MY + r)], THIN); sh.arrow((xd, MY - r), (0, -1)); sh.arrow((xd, MY + r), (0, 1))
    sh.text(xd - 0.8, MY - (7 if r > 5 else 0) if False else MY, t, 2.5, rot=90, ha="right", va="center")
sh.leader(m(0.25, D / 2 - 0.25), (MX - 6, MY + 34), "0,5 × 45° (4×)", shelf=26)
# vista lateral (circulos)
EX, EY = 75.0, 200.0
sh.circle((EX, EY), 2 * D); sh.circle((EX, EY), 2 * d)
sh.centerline((EX - 26, EY), (EX + 26, EY)); sh.centerline((EX, EY - 26), (EX, EY + 26))
sh.section_arrows((EX, EY + 27), (0, 1), (1, 0), "A", gap=5); sh.section_arrows((EX, EY - 27), (0, -1), (1, 0), "A", gap=5)
BORR(sh)
sh.notes(["NOTAS:", "1. POM-C (acetal copolímero), torneado de barra Ø25. Cantidad: 1.",
          "2. ISO 2768-mK. * Ø8,1 H9 (0 / +0,036): gira sobre el pasador L5 (Ø7,87).",
          "3. Mandril de los resortes de torsión LTL135T 03 / LTR135T 03.",
          "4. Medidas tomadas del modelo CAD (borrador)."], y=70)
sh.title_block("CASQUILLO DE LOS RESORTES", "POM-C", "L13", "2:1", "Ra 3,2", fecha="01-12-2026", excepciones=False)
sh.save(HERE / "L13_casquillo_resortes_A3")

# =================================================================== L14 soporte en L (2:1)
sh = Sheet()
S = 2.0
W, H, TW, ZT = 18.0, 34.4, 4.36, 25.4
# corte A-A por el plano medio (c = 9): eje horizontal a (0..18), vertical z
CX, CY = 120.0, 150.0
c = lambda a, z: (CX + S * a, CY + S * z)
regs = [[(0, 0), (TW, 0), (TW, 12.7 - 2.75), (0, 12.7 - 2.75)],
        [(0, 12.7 + 2.75), (TW, 12.7 + 2.75), (TW, ZT), (6, ZT), (6, H), (0, H)],
        [(12, ZT), (W, ZT), (W, H), (12, H)]]
sh.hatch([[c(*p) for p in r] for r in regs], spacing=2.0)
for r in regs:
    sh.line([c(*p) for p in r + [r[0]]])
sh.line([c(6, ZT), c(12, ZT)]); sh.line([c(6, H), c(12, H)])
sh.centerline(c(-3, 12.7), c(TW + 3, 12.7)); sh.centerline(c(9, ZT - 3), c(9, H + 3))
sh.text(CX + S * W / 2, c(0, H)[1] + 16, "A–A", 5)
sh.vdim(c(0, 0)[1], c(0, H)[1], c(0, 0)[0], c(0, H)[0], c(0, 0)[0] - 18, "34,4")
sh.vdim(c(0, 0)[1], c(0, ZT)[1], c(TW, 0)[0], c(W, ZT)[0], c(W, 0)[0] + 10, "25,4")
sh.vdim(c(0, 0)[1], c(0, 12.7)[1], c(0, 0)[0], c(0, 12.7)[0] - 3, c(0, 0)[0] - 8, "12,7")
sh.hdim(c(0, 0)[0], c(TW, 0)[0], CY, CY, CY - 8, "4,36", inside=False, tx=c(TW, 0)[0] + 9)
sh.hdim(c(0, 0)[0], c(W, 0)[0], c(0, H)[1], c(W, H)[1], c(0, H)[1] + 8, "18")
sh.leader(c(TW, 12.7 + 2.75), (c(W, 0)[0] + 16, CY + 30), "Ø5,5", ha="left", shelf=14)
sh.leader(c(12, 30), (c(W, 0)[0] + 16, c(0, H)[1] + 4), "Ø6 H7* pasante", ha="left", shelf=30)
# vista superior (debajo, primer diedro): cuadrado 18 x 18 con Ø6
TX, TY = CX, 80.0
t = lambda a, cc: (TX + S * a, TY + S * cc)
sh.line([t(0, 0), t(W, 0), t(W, W), t(0, W), t(0, 0)])
sh.line([t(TW, 0), t(TW, W)], THIN) if False else None
sh.circle(t(9, 9), S * 6)
sh.centerline(t(4, 9), t(14, 9)); sh.centerline(t(9, 4), t(9, 14))
sh.vdim(TY, TY + S * W, t(W, 0)[0], t(W, W)[0], t(W, 0)[0] + 18, "18")
sh.hdim(t(0, 0)[0], t(9, 0)[0], TY, t(9, 6)[1], TY - 8, "9")
sh.vdim(TY, t(0, 9)[1], t(0, 0)[0], t(6, 9)[0], t(0, 0)[0] - 8, "9")
sh.section_arrows(t(-2, 9), (-1, 0), (0, 1), "A", gap=5); sh.section_arrows(t(W + 2, 9), (1, 0), (0, 1), "A", gap=5)
# vista lateral izquierda (a la derecha): cara de la pared con el Ø5,5
LX = 250.0
l = lambda cc, z: (LX + S * cc, CY + S * z)
sh.line([l(0, 0), l(W, 0), l(W, H), l(0, H), l(0, 0)])
sh.circle(l(9, 12.7), S * 5.5)
sh.centerline(l(4, 12.7), l(14, 12.7)); sh.centerline(l(9, 7), l(9, 18))
sh.hdim(l(0, 0)[0], l(9, 0)[0], CY, l(9, 10)[1], CY - 8, "9")
BORR(sh)
sh.notes(["NOTAS:", "1. Al 6061-T6, fresado de barra 20 × 35 (no es un perfil angular). Cantidad: 2.",
          "2. ISO 2768-mK. * Ø6 H7 (0 / +0,012): extremo de la varilla L15 a presión (Ø6 p6).",
          "3. Ø5,5: tornillo M5 al brazo inferior (agujero Ø5,5 de u = 51, pared superior).",
          "4. Medidas tomadas del modelo CAD (borrador). Matar filos 0,3 × 45°."], y=60)
sh.title_block("SOPORTE EN L DEL RESORTE", "Al 6061-T6", "L14", "2:1", "Ra 6,3", fecha="01-12-2026", excepciones=False)
sh.save(HERE / "L14_soporte_L_resorte_A3")

# =================================================================== L15 / L16 varillas (1:1 + detalle 5:1)
def varilla(numero, nombre, Lt, le, uso):
    sh = Sheet()
    MX, MY = 205.0 - Lt / 2, 200.0
    m = lambda s, r: (MX + s, MY + r)
    prof = [(0, 2.5), (0.5, 3), (le, 3), (le, 3.5), (le + 0.5, 4), (Lt - le - 0.5, 4), (Lt - le, 3.5), (Lt - le, 3),
            (Lt - 0.5, 3), (Lt, 2.5)]
    sh.line([m(*p) for p in prof]); sh.line([m(x, -r) for x, r in prof])
    sh.line([m(0, -2.5), m(0, 2.5)]); sh.line([m(Lt, -2.5), m(Lt, 2.5)])
    for x in (le, Lt - le):
        sh.line([m(x, -3), m(x, 3)])
    sh.centerline(m(-4, 0), m(Lt + 4, 0))
    sh.hdim(m(0, 0)[0], m(Lt, 0)[0], MY + 4, MY + 4, MY + 22, f"{Lt:g}".replace(".", ","))
    sh.hdim(m(0, 0)[0], m(le, 0)[0], MY + 3, MY + 3, MY + 12, f"{le:g}".replace(".", ","), inside=False, tx=m(0, 0)[0] - 8)
    sh.hdim(m(Lt - le, 0)[0], m(Lt, 0)[0], MY + 3, MY + 3, MY + 12, f"{le:g}".replace(".", ","), inside=False, tx=m(Lt, 0)[0] + 8)
    xd = m(Lt / 2, 0)[0]
    sh.line([(xd, MY - 4), (xd, MY + 4)], THIN); sh.arrow((xd, MY - 4), (0, -1)); sh.arrow((xd, MY + 4), (0, 1))
    sh.leader((xd, MY - 4), (xd + 12, MY - 20), "Ø8 h9", ha="left", shelf=16)
    # detalle Z (5:1)
    D5, ZX, ZY = 5.0, 150.0, 120.0
    z = lambda s, r: (ZX + D5 * s, ZY + D5 * r)
    pz = [(16, 4), (le + 0.5, 4), (le, 3.5), (le, 3), (0.5, 3), (0, 2.5), (0, -2.5), (0.5, -3), (le, -3), (le, -3.5),
          (le + 0.5, -4), (16, -4)]
    sh.line([z(*p) for p in pz]); sh.line([z(le, -3), z(le, 3)]); sh.line([z(0.5, -3), z(0.5, 3)], THIN)
    sh.line(wavy_paper(z(16, -4.4), z(16, 4.4), amp=1.2, waves=1.5), THIN)
    sh.centerline(z(-2, 0), z(18, 0))
    sh.text(ZX + D5 * 8, ZY + D5 * 4 + 16, "Z (5:1)", 5)
    sh.hdim(z(0, 0)[0], z(le, 0)[0], z(0, 3)[1], z(le, 3.5)[1], ZY + D5 * 4 + 8, f"{le:g}".replace(".", ","))
    xd3 = z(le * 0.55, 0)[0]
    sh.line([(xd3, z(0, -3)[1]), (xd3, z(0, 3)[1])], THIN); sh.arrow((xd3, z(0, -3)[1]), (0, -1)); sh.arrow((xd3, z(0, 3)[1]), (0, 1))
    sh.text(xd3 - 0.8, ZY, "Ø6 p6*", 2.5, rot=90, ha="right", va="center")
    sh.ra(z(le * 0.4, 3)[0] - 12, z(0, 3)[1], "Ra 0,8") if False else sh.ra(z(1.5, 3)[0], z(0, 3)[1] + 0.01, "Ra 0,8")
    sh.leader(z(le + 0.25, 3.75), (z(le + 6, 0)[0], ZY - D5 * 4 - 12), "0,5 × 45° (todas las aristas)", ha="left", shelf=50)
    p = m(le / 2, 0); sh.circle(p, 24, THIN); sh.text(p[0] - 14, p[1] - 14, "Z", 5)
    BORR(sh)
    sh.notes(["NOTAS:", "1. Barra calibrada estirada en frío AISI 1045 (h9), zincada. Cantidad: 1.",
              "2. ISO 2768-mK. * Ø6 p6 (+0,020 / +0,012): extremos lisos, sin rosca, a presión",
              f"   en {uso} (agujeros Ø6 H7). Fijación por forma y por el propio montaje.",
              "3. Medidas tomadas del modelo CAD (borrador)."], y=70)
    sh.title_block(nombre, "AISI 1045", numero, "1:1", "Ra 3,2", fecha="01-12-2026")
    sh.save(HERE / f"{numero}_{nombre.lower().replace(' ', '_')}_A3")


varilla("L15", "VARILLA TRANSVERSAL", 146.0, 7.5, "los soportes en L L14")
varilla("L16", "VARILLA DE ANCLAJE", 246.9, 6.5, "las placas base L11 y motor L12")
print("ok")
