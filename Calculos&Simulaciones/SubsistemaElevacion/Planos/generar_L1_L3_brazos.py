"""Planos normalizados (borrador) de los brazos del mecanismo de elevacion L1, L2 y L3, segun 1MTR03.

Medidas del STEP MECANISMO_ELEVACION (BRAZO MOTOR INFERIOR, BRAZO LIBRE INFERIOR, BRAZO LIBRE SUPERIOR):
tubo rectangular Al 6061-T6 de 31,75 x 25,4 x 2, largo 650. Coordenadas: u a lo largo (0 = extremo de la
base), v en el plano del mecanismo (31,75; v = 31,75 = pared superior), w perpendicular (25,4; w = 0 = cara
interior, donde se atornillan las chumaceras KFL08).
- Pivotes Ø8,1 en u = 25 y 625 (v = 15,875), en ambas caras w; en L1 el de u = 25 solo en la cara interior.
- Chumaceras: 2 x Ø5 a 18,25 de cada pivote (u = 6,75 / 43,25 / 606,75 / 643,25), solo cara interior.
- L1 y L2 (cartelas): Ø5,5 en u = 70 y 110 en ambas paredes v; Ø5,5 en u = 51 solo en la pared superior.
- L1 (brida del cubo): 4 x Ø3 sobre Ø30 a 45 grados, centrados en el pivote u = 25, solo cara exterior (w = 25,4).
Representacion: vista frontal y superior con rotura (1:1), corte A-A por el pivote de la base y vista parcial X
de la cara exterior (L1). Ejes y planos a ISO 128; agujeros segun CAD.
"""
import math, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "SubsistemaEstructura" / "Planos" / "Normalizados"))
from plano_pucp import Sheet, THICK, THIN
from dibujo_avanzado import wavy_paper

L, H, W, T = 650.0, 31.75, 25.4, 2.0
UB = 125.0                                    # tramo izquierdo visible (0..UB) y derecho (U2..L)
U2 = 590.0
GAP = 14.0


def plano(numero, nombre, cant, motor=False, cartelas=False):
    sh = Sheet()
    FX, FY = 45.0, 205.0
    def X(u): return FX + (u if u <= UB else UB + GAP + (u - U2))
    f = lambda u, v: (X(u), FY + v)
    TY = 150.0
    t = lambda u, w: (X(u), TY + w)               # vista superior (debajo): w = 0 abajo
    # ---------------------------------------------------------------- contornos con rotura
    for m, hh in (((f, H), (t, W)) if cartelas else ((f, H),)):
        sh.line([m(UB, 0), m(0, 0), m(0, hh), m(UB, hh)])
        sh.line([m(U2, 0), m(L, 0), m(L, hh), m(U2, hh)])
        sh.line(wavy_paper(m(UB, -0.0), m(UB, hh), amp=1.2, waves=1.5), THIN)
        sh.line(wavy_paper(m(U2, 0), m(U2, hh), amp=1.2, waves=1.5), THIN)
        # aristas interiores del tubo no se dibujan (ocultas)
    for yc in ((FY + H / 2, TY + W / 2) if cartelas else (FY + H / 2,)):
        sh.centerline((FX - 3, yc), (X(UB) + 3, yc)); sh.centerline((X(U2) - 3, yc), (X(L) + 3, yc))
    # ---------------------------------------------------------------- agujeros en la vista frontal (cara interior)
    for up in (25.0, 625.0):
        sh.circle(f(up, H / 2), 8.1)
        sh.centerline(f(up, H / 2 - 6), f(up, H / 2 + 6))
        for du in (-18.25, 18.25):
            sh.circle(f(up + du, H / 2), 5.0)
            sh.centerline(f(up + du, H / 2 - 4.5), f(up + du, H / 2 + 4.5))
    # ---------------------------------------------------------------- vista superior: agujeros de la pared superior
    if cartelas:
        for uh in (51.0, 70.0, 110.0):
            sh.circle(t(uh, W / 2), 5.5)
            sh.centerline(t(uh, W / 2 - 5), t(uh, W / 2 + 5))
    # ---------------------------------------------------------------- cotas
    yt = FY + H
    sh.hdim(f(0, 0)[0], f(L, 0)[0], yt, yt, yt + 30, "650")
    sh.hdim(f(25, 0)[0], f(625, 0)[0], yt - H / 2 + 4.05, yt - H / 2 + 4.05, yt + 22, r"$600 \pm 0{,}1$")
    sh.hdim(f(0, 0)[0], f(25, 0)[0], yt, yt - H / 2 + 4.05, yt + 14, "25", tx=f(8, 0)[0])
    sh.hdim(f(6.75, 0)[0], f(43.25, 0)[0], FY + H / 2 - 2.5, FY + H / 2 - 2.5, FY - 15, "36,5", tx=f(37, 0)[0])
    sh.hdim(f(606.75, 0)[0], f(643.25, 0)[0], FY + H / 2 - 2.5, FY + H / 2 - 2.5, FY - 15, "36,5")
    sh.vdim(FY, FY + H, f(L, 0)[0], f(L, H)[0], f(L, 0)[0] + 10, "31,75")
    sh.leader(f(625 + 2.9, H / 2 + 2.9), (f(L, 0)[0] + 18, yt + 12), "2 × Ø8,1", ha="left", shelf=24)
    sh.text(f(L, 0)[0] + 18, yt + 7, "(pivotes; ver nota 3)", 2.5, ha="left")
    sh.leader(f(643.25 + 1.8, H / 2 - 1.8), (f(L, 0)[0] + 18, FY - 6), "4 × Ø5*", ha="left", shelf=18)
    sh.text(f(L, 0)[0] + 18, FY - 11, "(chumaceras KFL08,", 2.5, ha="left")
    sh.text(f(L, 0)[0] + 18, FY - 15.5, "solo cara interior)", 2.5, ha="left")
    if cartelas:
        sh.vdim(TY, TY + W, t(L, 0)[0], t(L, W)[0], t(L, 0)[0] + 10, "25,4")
    if cartelas:
        for i, uh in enumerate((51.0, 70.0, 110.0)):
            sh.hdim(t(0, 0)[0], t(uh, 0)[0], TY, TY + W / 2 - 2.75, TY - 8 - 8 * i, f"{uh:g}")
        sh.leader(t(110 + 1.9, W / 2 - 1.9), (t(UB, 0)[0] + 14, TY - 12), "3 × Ø5,5", ha="left", shelf=20)
        sh.text(t(UB, 0)[0] + 14, TY - 17, "(en 70 y 110: ambas paredes;", 2.5, ha="left")
        sh.text(t(UB, 0)[0] + 14, TY - 21.5, " en 51: solo pared superior)", 2.5, ha="left")
    # ---------------------------------------------------------------- corte A-A por el pivote de la base (u = 25)
    xa = f(25, 0)[0]
    sh.centerline((xa, FY - 2), (xa, FY + H + 2))
    sh.section_arrows((xa, FY + H + 2), (0, 1), (-1, 0), "A", gap=5)
    sh.section_arrows((xa, FY - 2), (0, -1), (-1, 0), "A", gap=5)
    AX, AY = 318.0, 192.0
    S = 2.0
    a = lambda w, v: (AX + S * (W - w), AY + S * v)     # mirando hacia -u: w = 0 a la derecha
    hw = 8.1 / 2
    walls = []
    # paredes v (inferior y superior), enteras
    walls.append([(0, 0), (W, 0), (W, T), (0, T)])
    walls.append([(0, H - T), (W, H - T), (W, H), (0, H)])
    # paredes w: interior (w 0..T) y exterior (w W-T..W), con el agujero del pivote
    for w0, w1, con in ((0, T, True), (W - T, W, not motor)):
        if con:
            walls.append([(w0, T), (w1, T), (w1, H / 2 - hw), (w0, H / 2 - hw)])
            walls.append([(w0, H / 2 + hw), (w1, H / 2 + hw), (w1, H - T), (w0, H - T)])
        else:
            walls.append([(w0, T), (w1, T), (w1, H - T), (w0, H - T)])
    sh.hatch([[a(*p) for p in r] for r in walls], spacing=2.0)
    for r in walls:
        sh.line([a(*p) for p in r + [r[0]]])
    sh.centerline(a(-4, H / 2), a(W + 4, H / 2)); sh.centerline(a(W / 2, -3), a(W / 2, H + 3))
    sh.text(AX + S * W / 2, AY + S * H + 10, "A–A (2:1)", 5)
    sh.hdim(a(W, 0)[0], a(0, 0)[0], AY, AY, AY - 9, "25,4")
    sh.vdim(AY, AY + S * H, a(W, 0)[0], a(W, H)[0], a(W, 0)[0] - 9, "31,75")
    sh.hdim(a(T, 0)[0], a(0, 0)[0], AY + S * H, AY + S * H, AY + S * H + 3, "2", inside=False, tx=a(0, 0)[0] + 7)
    sh.text(a(0, 0)[0] + 3, AY + S * H / 2 - 22, "cara interior", 2.5, ha="left", rot=90)
    # ---------------------------------------------------------------- L1: vista parcial X (cara exterior)
    if motor:
        XX, XY = 318.0, 118.0
        x = lambda du, dv: (XX + 2 * du, XY + 2 * dv)     # 2:1, centro en el pivote u = 25
        sh.line([x(-25, -H / 2), x(18, -H / 2)]); sh.line([x(-25, H / 2), x(18, H / 2)])
        sh.line([x(-25, -H / 2), x(-25, H / 2)])
        sh.line(wavy_paper(x(18, -H / 2), x(18, H / 2), amp=1.2, waves=1.5), THIN)
        for k in range(4):
            ang = math.radians(45 + 90 * k)
            c = x(15 * math.cos(ang), 15 * math.sin(ang))
            sh.circle(c, 2 * 3.0)
            sh.centerline((c[0] - 4, c[1]), (c[0] + 4, c[1])); sh.centerline((c[0], c[1] - 4), (c[0], c[1] + 4))
        sh.circle(x(0, 0), 2 * 30.0, THIN); sh.ax.lines[-1].set_linestyle((0, (8 * 72 / 25.4, 1 * 72 / 25.4, 0.5 * 72 / 25.4, 1 * 72 / 25.4)))
        sh.centerline(x(-20, 0), x(20, 0)); sh.centerline(x(0, -18), x(0, 18))
        sh.text(XX, XY + 2 * H / 2 + 8, "X (2:1)", 5)
        sh.leader(x(15 * math.cos(math.radians(45)) + 1.1, 15 * math.sin(math.radians(45)) + 1.1),
                  (XX + 36, XY + 46), "4 × Ø3* sobre Ø30", ha="left", shelf=34)
        sh.text(XX + 36, XY + 41, "(brida del cubo;", 2.5, ha="left")
        sh.text(XX + 36, XY + 36.5, " solo cara exterior)", 2.5, ha="left")
        sh.hdim(x(-25, 0)[0], x(0, 0)[0], XY - 2 * H / 2, XY - 2 * H / 2, XY - 2 * H / 2 - 8, "25")
        sh.text(XX + 36, XY + 30, "sin Ø8,1 en esta cara", 2.5, ha="left")
        # flecha de la vista X en la vista superior (mira la cara exterior desde arriba en w = 25,4)
        px = t(25, W)
        sh.line([(px[0], px[1] + 12), (px[0], px[1] + 4)], THIN); sh.arrow((px[0], px[1] + 1), (0, -1), size=4)
        sh.text(px[0] + 3, px[1] + 9, "X", 5, ha="left", va="center")
    notas = ["NOTAS:",
             f"1. Tubo rectangular Al 6061-T6 de 31,75 × 25,4 × 2, cortado a 650. Cantidad: {cant}.",
             "2. ISO 2768-mK, salvo indicación. Taladrar los pivotes de los cuatro brazos con el mismo útil.",
             ("3. Ø8,1 en u = 625: ambas caras; en u = 25: solo cara interior (la exterior lleva la brida X)."
              if motor else "3. Ø8,1: en ambas caras (pasador Ø7,87 de AISI 4140)."),
             ("4. * Ø5 y Ø3 según CAD; el paso normal para M5 es Ø5,5 y para M3, Ø3,4 (ISO 273)." if motor
              else "4. * Ø5 según CAD; el paso normal para M5 es Ø5,5 (ISO 273)."),
             "5. Medidas tomadas del modelo CAD (borrador). Matar filos y rebabas.",
             ]
    sh.notes(notas, y=70)
    sh.text(25, 282, "BORRADOR — no válido para fabricación", 3.5, ha="left", va="top", color="#c00000")
    sh.title_block(nombre, "Al 6061-T6", numero, "1:1", "Ra 6,3", fecha="01-12-2026", excepciones=False)
    sh.save(HERE / f"{numero}_{nombre.lower().replace(' ', '_')}_A3")


plano("L1", "BRAZO MOTOR INFERIOR", 1, motor=True, cartelas=True)
plano("L2", "BRAZO LIBRE INFERIOR", 1, cartelas=True)
plano("L3", "BRAZO LIBRE SUPERIOR", 2)
print("ok")
