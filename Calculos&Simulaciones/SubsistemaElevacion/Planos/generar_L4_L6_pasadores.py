"""Planos normalizados (borrador) de los pasadores L4 (base), L5 (motor) y L6 (libre), segun 1MTR03.

STEP MECANISMO_ELEVACION: barras Ø7,87 de AISI 4140 de 267,8 (base), 196,5 (motor) y 239,8 (libre).
Roscas de los extremos: el modelo no las tiene; se deducen de las tuercas M8 del ensamble (tuerca +
arandela contra el brazo y perilla en el extremo): la rosca debe llegar al menos a 18,4 del extremo
(17,0 en el lado del separador del pasador base) -> rosca M8 x 1,25 de 20. El pasador motor solo
tiene rosca en el extremo de la base (el otro termina en la pared del brazo motor).
M8 6g: diametro exterior 7,760 - 7,972, compatible con la barra de 7,87.
"""
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "SubsistemaEstructura" / "Planos" / "Normalizados"))
from plano_pucp import Sheet, THICK, THIN

D, D3, LR, CH = 7.87, 6.47, 20.0, 1.0


def plano(numero, nombre, L, cant, roscas):
    sh = Sheet()
    S = 1.0
    MX, MY = 205.0 - L / 2, 200.0
    m = lambda s, r: (MX + S * s, MY + S * r)
    R = D / 2
    top = [(0, R - (CH if "izq" in roscas else 0.5)), (CH if "izq" in roscas else 0.5, R),
           (L - (CH if "der" in roscas else 0.5), R), (L, R - (CH if "der" in roscas else 0.5))]
    sh.line([m(*p) for p in top]); sh.line([m(x, -r) for x, r in top])
    sh.line([m(0, -top[0][1]), m(0, top[0][1])]); sh.line([m(L, -top[-1][1]), m(L, top[-1][1])])
    sh.centerline(m(-4, 0), m(L + 4, 0))
    for lado in roscas:
        a, b = (0, LR) if lado == "izq" else (L - LR, L)
        for sg in (1, -1):
            sh.line([m(a if lado == "der" else CH * 0.5, sg * D3 / 2), m(b if lado == "izq" else L - CH * 0.5, sg * D3 / 2)], THIN)
        xl = b if lado == "izq" else a
        sh.line([m(xl, -R), m(xl, R)])                               # limite de rosca (01.2)
    # cotas
    sh.hdim(m(0, 0)[0], m(L, 0)[0], m(0, R)[1], m(L, R)[1], MY + 22, f"{L:g}".replace(".", ","))
    for lado in roscas:
        a, b = (0, LR) if lado == "izq" else (L - LR, L)
        sh.hdim(m(a, 0)[0], m(b, 0)[0], m(a, R)[1], m(b, R)[1], MY + 12, "20")
    xd = m(L / 2, 0)[0]
    sh.line([(xd, MY - R), (xd, MY + R)], THIN); sh.arrow((xd, MY - R), (0, -1)); sh.arrow((xd, MY + R), (0, 1))
    sh.leader((xd, MY - R), (xd + 12, MY - 20), "Ø7,87 h6*", ha="left", shelf=24)
    sh.ra(xd + 40, MY - 20, "Ra 0,8")
    for lado in roscas:
        xx = m(LR / 2 if lado == "izq" else L - LR / 2, 0)[0]
        sh.leader((xx, MY - R), (xx + (-8 if lado == "izq" else 8), MY - 34), "M8 × 1,25 – 6g",
                  ha="right" if lado == "izq" else "left", shelf=30)
    # detalle Z (5:1) de un extremo roscado
    lado = roscas[0]
    D5 = 5.0
    ZX, ZY = 130.0, 120.0
    sgn = 1 if lado == "izq" else -1
    z = lambda s, r: (ZX + D5 * s * sgn, ZY + D5 * r)
    pts = [(28, R), (CH, R), (0, R - CH), (0, -(R - CH)), (CH, -R), (28, -R)]
    sh.line([z(*p) for p in pts])
    for sg in (1, -1):
        sh.line([z(CH * 0.5, sg * D3 / 2), z(LR, sg * D3 / 2)], THIN)
    sh.line([z(LR, -R), z(LR, R)])
    from dibujo_avanzado import wavy_paper
    sh.line(wavy_paper(z(28, -R - 0.4), z(28, R + 0.4), amp=1.2, waves=1.5), THIN)
    sh.centerline(z(-2, 0), z(30, 0))
    sh.text(ZX + sgn * D5 * 14, ZY + D5 * R + 16, "Z (5:1)", 5)
    x0, x1 = sorted((z(0, 0)[0], z(LR, 0)[0]))
    sh.hdim(x0, x1, z(0, R)[1], z(LR, R)[1], ZY + D5 * R + 8, "20 (rosca útil ≥ 18,4)")
    sh.leader(z(0.5, R - 0.5), (z(-2, 0)[0] - sgn * 6, ZY + D5 * R + 2), "1 × 45°", ha="right" if sgn > 0 else "left", shelf=16)
    xd3 = z(LR * 0.6, 0)[0]
    sh.line([(xd3, z(0, -D3 / 2)[1]), (xd3, z(0, D3 / 2)[1])], THIN)
    sh.arrow((xd3, z(0, -D3 / 2)[1]), (0, -1)); sh.arrow((xd3, z(0, D3 / 2)[1]), (0, 1))
    sh.text(xd3 - 0.8, ZY, "Ø6,47 (d3)", 2.5, rot=90, ha="right", va="center")
    p = m(LR / 2 if lado == "izq" else L - LR / 2, 0)
    sh.circle(p, 30, THIN); sh.text(p[0] + (-15 if lado == "izq" else 15), p[1] - 18, "Z", 5, ha="center")
    sh.text(25, 282, "BORRADOR — no válido para fabricación", 3.5, ha="left", va="top", color="#c00000")
    lados = "ambos extremos" if len(roscas) == 2 else "solo el extremo de la base"
    sh.notes(["NOTAS:",
              f"1. Barra rectificada de acero AISI 4140. Cantidad: {cant}.",
              "2. ISO 2768-mK, salvo indicación.",
              f"3. Rosca M8 × 1,25 – 6g en {lados}; no está en el CAD: largo deducido",
              "   de las tuercas M8, arandelas y perillas (rosca útil ≥ 18,4).",
              "4. * Ø7,87 según CAD (el .tex dice Ø8 h6): confirmar el ajuste con el agujero Ø8 de la",
              "   chumacera KFL08. Las perillas del CAD se llaman «M6»: deben ser M8.",
              "5. Chaflanes sin cota: 0,5 × 45°."], y=72)
    sh.title_block(nombre, "AISI 4140", numero, "1:1", "Ra 3,2", fecha="01-12-2026")
    sh.save(HERE / f"{numero}_{nombre.lower().replace(' ', '_')}_A3")


plano("L4", "PASADOR BASE", 267.8, 1, ["izq", "der"])
plano("L5", "PASADOR MOTOR", 196.5, 1, ["izq"])
plano("L6", "PASADOR LIBRE", 239.8, 2, ["izq", "der"])
print("ok")
