"""Genera los tres diagramas de lazos de control de la Sección 702:
- LazoControlNavegacion.png  (sin tilde)
- LazoControlAltura.png
- LazoControlAngulo.png

Estilo visual minimalista y monocromático uniforme con el resto de la tesis
(fondo blanco, trazos oscuros finos, bloques sobrios y flechas ortogonales limpias).
"""

from pathlib import Path
import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Circle, PathPatch, Arc
from matplotlib.path import Path as MplPath

plt.rcParams["font.family"] = "sans-serif"
plt.rcParams["font.sans-serif"] = ["Arial", "Helvetica", "DejaVu Sans"]

OUT_DIR = Path(__file__).resolve().parent

C_STROKE = "#1A1A1A"
C_TEXT = "#1A1A1A"
C_MUTED = "#555555"
C_DASH = "#777777"
C_BG = "#FFFFFF"
LW_BOX = 1.35
LW_LINE = 1.25


def draw_box(ax, x, y, w, h, text, fontsize=8.0, rounding=0.75, ls="-", lw=LW_BOX, fc=C_BG):
    patch = FancyBboxPatch(
        (x, y), w, h,
        boxstyle=f"round,pad=0,rounding_size={rounding}",
        facecolor=fc, edgecolor=C_STROKE, linewidth=lw, linestyle=ls, zorder=4,
    )
    ax.add_patch(patch)
    ax.text(
        x + w / 2, y + h / 2, text,
        fontsize=fontsize, color=C_TEXT, ha="center", va="center",
        linespacing=1.16, zorder=5,
    )


def draw_group(ax, x, y, w, h, title):
    patch = FancyBboxPatch(
        (x, y), w, h,
        boxstyle="round,pad=0,rounding_size=1.1",
        facecolor="none", edgecolor=C_DASH, linewidth=1.0, linestyle="--", zorder=1,
    )
    ax.add_patch(patch)
    ax.text(
        x + 1.5, y + h - 0.8, title,
        fontsize=7.6, style="italic", color=C_MUTED, ha="left", va="top",
        bbox=dict(facecolor=C_BG, edgecolor="none", pad=1.0), zorder=2,
    )


def draw_sum(ax, cx, cy, r=2.0, signs=("+", "-")):
    """Dibuja nodo sumador circular con signos (+ izquierda, - abajo por defecto)."""
    c = Circle((cx, cy), radius=r, facecolor=C_BG, edgecolor=C_STROKE, linewidth=LW_BOX, zorder=4)
    ax.add_patch(c)
    ax.text(cx - r * 0.48, cy + 0.05, signs[0], fontsize=8.8, color=C_TEXT, ha="center", va="center", zorder=5)
    ax.text(cx + 0.05, cy - r * 0.52, signs[1], fontsize=9.6, color=C_TEXT, ha="center", va="center", zorder=5)


def draw_dot(ax, x, y, r=0.38):
    ax.add_patch(Circle((x, y), radius=r, facecolor=C_STROKE, edgecolor="none", zorder=6))


def draw_line(ax, pts, arrow_end=True, bend=0.85, jumps=None, lw=LW_LINE, ls="-"):
    pts = [np.array(p, dtype=float) for p in pts]
    jumps = jumps or []

    if jumps:
        r_jump = 0.75
        for i in range(len(pts) - 1):
            p0, p1 = pts[i], pts[i + 1]
            is_horiz = abs(p0[1] - p1[1]) < 1e-6
            seg_jumps = []
            for jx, jy, jori in jumps:
                if is_horiz and jori == "h" and abs(jy - p0[1]) < 1e-3 and min(p0[0], p1[0]) < jx < max(p0[0], p1[0]):
                    seg_jumps.append((jx, jy))
                elif (not is_horiz) and jori == "v" and abs(jx - p0[0]) < 1e-3 and min(p0[1], p1[1]) < jy < max(p0[1], p1[1]):
                    seg_jumps.append((jx, jy))
            is_last = (i == len(pts) - 2)
            if not seg_jumps:
                if is_last and arrow_end:
                    ax.annotate("", xy=tuple(p1), xytext=tuple(p0),
                                arrowprops=dict(arrowstyle="-|>", color=C_STROKE, lw=lw, ls=ls, mutation_scale=10.5, shrinkA=0, shrinkB=0), zorder=3)
                else:
                    ax.plot([p0[0], p1[0]], [p0[1], p1[1]], color=C_STROKE, lw=lw, ls=ls, zorder=2)
            else:
                if is_horiz:
                    d = 1.0 if p1[0] > p0[0] else -1.0
                    seg_jumps.sort(key=lambda t: t[0], reverse=(d < 0))
                    curr, y = p0[0], p0[1]
                    for jx, _ in seg_jumps:
                        ax.plot([curr, jx - d * r_jump], [y, y], color=C_STROKE, lw=lw, ls=ls, zorder=2)
                        ax.add_patch(Arc((jx, y), 2 * r_jump, 2 * r_jump, angle=0, theta1=0, theta2=180, color=C_STROKE, lw=lw, zorder=3))
                        curr = jx + d * r_jump
                    if is_last and arrow_end:
                        ax.annotate("", xy=(p1[0], y), xytext=(curr, y),
                                    arrowprops=dict(arrowstyle="-|>", color=C_STROKE, lw=lw, ls=ls, mutation_scale=10.5, shrinkA=0, shrinkB=0), zorder=3)
                    else:
                        ax.plot([curr, p1[0]], [y, y], color=C_STROKE, lw=lw, ls=ls, zorder=2)
                else:
                    d = 1.0 if p1[1] > p0[1] else -1.0
                    seg_jumps.sort(key=lambda t: t[1], reverse=(d < 0))
                    curr, x = p0[1], p0[0]
                    for _, jy in seg_jumps:
                        ax.plot([x, x], [curr, jy - d * r_jump], color=C_STROKE, lw=lw, ls=ls, zorder=2)
                        ax.add_patch(Arc((x, jy), 2 * r_jump, 2 * r_jump, angle=0, theta1=-90, theta2=90, color=C_STROKE, lw=lw, zorder=3))
                        curr = jy + d * r_jump
                    if is_last and arrow_end:
                        ax.annotate("", xy=(x, p1[1]), xytext=(x, curr),
                                    arrowprops=dict(arrowstyle="-|>", color=C_STROKE, lw=lw, ls=ls, mutation_scale=10.5, shrinkA=0, shrinkB=0), zorder=3)
                    else:
                        ax.plot([x, x], [curr, p1[1]], color=C_STROKE, lw=lw, ls=ls, zorder=2)
        return

    if len(pts) == 2:
        if arrow_end:
            ax.annotate("", xy=tuple(pts[1]), xytext=tuple(pts[0]),
                        arrowprops=dict(arrowstyle="-|>", color=C_STROKE, lw=lw, ls=ls, mutation_scale=10.5, shrinkA=0, shrinkB=0), zorder=3)
        else:
            ax.plot([pts[0][0], pts[1][0]], [pts[0][1], pts[1][1]], color=C_STROKE, lw=lw, ls=ls, zorder=2)
        return

    verts = [pts[0]]
    codes = [MplPath.MOVETO]
    for i in range(1, len(pts) - 1):
        p_prev, p_curr, p_next = pts[i - 1], pts[i], pts[i + 1]
        v1, v2 = p_prev - p_curr, p_next - p_curr
        l1, l2 = np.linalg.norm(v1), np.linalg.norm(v2)
        r = min(bend, l1 * 0.35, l2 * 0.35)
        verts.extend([p_curr + (v1 / l1) * r, p_curr, p_curr + (v2 / l2) * r])
        codes.extend([MplPath.LINETO, MplPath.CURVE3, MplPath.CURVE3])

    last_dir = pts[-1] - pts[-2]
    last_len = np.linalg.norm(last_dir)
    if arrow_end and last_len > 0.8:
        p_pre = pts[-1] - (last_dir / last_len) * min(0.8, last_len * 0.4)
        verts.append(p_pre)
        codes.append(MplPath.LINETO)
        ax.add_patch(PathPatch(MplPath(verts, codes), facecolor="none", edgecolor=C_STROKE, lw=lw, ls=ls, zorder=2))
        ax.annotate("", xy=tuple(pts[-1]), xytext=tuple(p_pre),
                    arrowprops=dict(arrowstyle="-|>", color=C_STROKE, lw=lw, ls=ls, mutation_scale=10.5, shrinkA=0, shrinkB=0), zorder=3)
    else:
        verts.append(pts[-1])
        codes.append(MplPath.LINETO)
        ax.add_patch(PathPatch(MplPath(verts, codes), facecolor="none", edgecolor=C_STROKE, lw=lw, ls=ls, zorder=2))


def draw_sig(ax, x, y, text, fontsize=7.4, ha="center", va="bottom"):
    ax.text(x, y, text, fontsize=fontsize, color=C_TEXT, ha=ha, va=va,
            bbox=dict(facecolor=C_BG, edgecolor="none", pad=0.6), zorder=6)


# ==============================================================================
# 1. LAZO DE TRASLACIÓN Y DIRECCIÓN (LazoControlNavegacion.png)
# ==============================================================================
def build_lazo_navegacion():
    fig, ax = plt.subplots(figsize=(15.0, 7.8), dpi=250)
    fig.patch.set_facecolor(C_BG)
    ax.set_facecolor(C_BG)
    ax.set_xlim(0, 156)
    ax.set_ylim(0, 80)
    ax.axis("off")

    # Grupos de nivel de procesamiento
    draw_group(ax, 2.0, 22.0, 41.0, 55.5, "Raspberry Pi 4 (alto nivel)")
    draw_group(ax, 46.5, 22.0, 62.5, 55.5, "Arduino Mega 2560 Pro (bajo nivel, Ts = 20 ms)")
    draw_group(ax, 112.0, 22.0, 42.0, 55.5, "Actuadores y vehículo")

    # ---- ALTO NIVEL ----
    draw_box(ax, 4.5, 62.5, 14.5, 8.0, "Ruta\n(microSD)", fontsize=8.0)
    draw_box(ax, 23.0, 62.5, 17.5, 8.0, "Algoritmo\nPure Pursuit", fontsize=8.1)
    draw_box(ax, 13.5, 26.5, 27.0, 8.5, "Estimación de posición\ny rumbo (fusión EKF)", fontsize=7.9)

    draw_line(ax, [(19.0, 66.5), (23.0, 66.5)])
    # Pose estimada -> Pure Pursuit
    draw_line(ax, [(27.0, 35.0), (27.0, 62.5)])
    draw_sig(ax, 27.0, 48.0, "(x, y, ψ)", ha="center", va="center")

    # ---- BAJO NIVEL: RAMA DIRECCIÓN (arriba, cy = 66.5) ----
    draw_box(ax, 51.0, 62.5, 23.0, 8.0, "Geometría Ackermann\n(límite ±35.0°)", fontsize=7.9)
    draw_box(ax, 80.5, 62.5, 24.5, 8.0, "Pulsos PWM 50 Hz\n(500–2500 µs)", fontsize=7.9)

    # Pure Pursuit -> Ackermann (δ)
    draw_line(ax, [(40.5, 66.5), (51.0, 66.5)])
    draw_sig(ax, 45.7, 67.3, "δ (≤25.5°)")
    draw_line(ax, [(74.0, 66.5), (80.5, 66.5)])
    draw_sig(ax, 77.2, 67.3, "δi, δo")

    # ---- BAJO NIVEL: RAMA TRACCIÓN (centro, cy = 44.5) ----
    draw_box(ax, 49.0, 40.2, 23.5, 8.6, "Límite v_lim(R) y\ndiferencial electrónico", fontsize=7.8)
    draw_sum(ax, 77.5, 44.5, r=2.0)
    draw_box(ax, 82.0, 40.5, 11.5, 8.0, "PI por\nrueda", fontsize=7.9)
    draw_box(ax, 95.8, 40.2, 11.5, 8.6, "Limitador\nPWM\n(24V/Vbat,\n99%, 8 A)", fontsize=7.1)

    # Bifurcación de δ hacia diferencial electrónico
    draw_dot(ax, 44.5, 66.5)
    draw_line(ax, [(44.5, 66.5), (44.5, 46.8), (49.0, 46.8)])
    # v* desde Pure Pursuit hacia diferencial electrónico
    draw_line(ax, [(36.5, 62.5), (36.5, 43.2), (49.0, 43.2)])
    draw_sig(ax, 40.8, 44.0, "v*")

    # LTC2944 (V_bat) -> v_lim y limitador PWM
    draw_box(ax, 53.0, 26.5, 21.0, 7.2, "Monitor LTC2944\n(Vbat)", fontsize=7.7)
    draw_line(ax, [(60.5, 33.7), (60.5, 40.2)])
    draw_dot(ax, 60.5, 36.8)
    draw_line(ax, [(60.5, 36.8), (101.5, 36.8), (101.5, 40.2)], jumps=[(77.5, 36.8, "h")])
    draw_sig(ax, 87.5, 37.3, "Vbat", fontsize=7.1)

    # Conexiones cadena directa tracción
    draw_line(ax, [(72.5, 44.5), (75.5, 44.5)])
    draw_sig(ax, 74.0, 46.6, "ω*", fontsize=7.4)
    draw_line(ax, [(79.5, 44.5), (82.0, 44.5)])
    draw_line(ax, [(93.5, 44.5), (95.8, 44.5)])

    # ---- ACTUADORES Y VEHÍCULO ----
    draw_box(ax, 115.0, 62.5, 21.0, 8.0, "Servomotores\nM3, M4\n(lazo interno)", fontsize=7.7)
    draw_box(ax, 115.0, 40.5, 19.5, 8.0, "Puentes H\n(20 kHz) y\nmotores M5, M6", fontsize=7.6)
    draw_box(ax, 139.0, 49.0, 13.0, 12.0, "Vehículo\n(ruedas\ny chasis)", fontsize=7.9)

    # Conexiones hacia actuadores y vehículo
    draw_line(ax, [(105.0, 66.5), (115.0, 66.5)])
    draw_line(ax, [(136.0, 66.5), (145.5, 66.5), (145.5, 61.0)])
    draw_line(ax, [(107.3, 44.5), (115.0, 44.5)])
    draw_line(ax, [(134.5, 44.5), (145.5, 44.5), (145.5, 49.0)])

    # Corriente CS / Fallas FLT desde puentes H -> Limitador PWM
    draw_line(ax, [(124.75, 48.5), (124.75, 54.0), (101.5, 54.0), (101.5, 48.8)])
    draw_sig(ax, 113.5, 54.6, "CS (8 A), FLT / SLP", fontsize=7.2)

    # ---- REALIMENTACIONES INFERIORES ----
    draw_box(ax, 114.0, 11.5, 24.0, 7.2, "Encoders Hall M5, M6\n(2278 cuentas/rev)", fontsize=7.7)
    draw_box(ax, 53.0, 3.0, 32.0, 7.2, "GNSS SAM-M8Q (1 Hz)\ny BNO055 (rumbo ψ)", fontsize=7.8)

    # Salida vehículo -> Encoders y GNSS/BNO055
    draw_line(ax, [(152.0, 55.0), (154.0, 55.0), (154.0, 6.6), (85.0, 6.6)])
    draw_dot(ax, 154.0, 15.1)
    draw_line(ax, [(154.0, 15.1), (138.0, 15.1)])

    # Encoders -> sumador PI (-) y hacia EKF (odometría)
    draw_line(ax, [(114.0, 15.1), (77.5, 15.1), (77.5, 42.5)])
    draw_sig(ax, 96.0, 15.7, "ω_izq, ω_der", fontsize=7.3)
    draw_dot(ax, 77.5, 15.1)
    draw_line(ax, [(77.5, 15.1), (32.0, 15.1), (32.0, 26.5)])
    draw_sig(ax, 47.0, 15.7, "Odometría", fontsize=7.3)

    # GNSS + BNO055 -> EKF
    draw_line(ax, [(53.0, 6.6), (22.0, 6.6), (22.0, 26.5)])
    draw_sig(ax, 36.0, 7.3, "Posición GNSS, rumbo ψ", fontsize=7.3)

    out_path = OUT_DIR / "LazoControlNavegacion.png"
    fig.savefig(out_path, dpi=250, bbox_inches="tight", pad_inches=0.14, facecolor=C_BG)
    plt.close(fig)
    print(f"Generado: {out_path}")


# ==============================================================================
# 2. LAZO DE ALTURA DEL PLANO ÓPTICO (LazoControlAltura.png)
# ==============================================================================
def build_lazo_altura():
    fig, ax = plt.subplots(figsize=(13.6, 5.4), dpi=250)
    fig.patch.set_facecolor(C_BG)
    ax.set_facecolor(C_BG)
    ax.set_xlim(0, 140)
    ax.set_ylim(0, 54)
    ax.axis("off")

    draw_group(ax, 27.5, 20.5, 51.0, 31.0, "Arduino Mega 2560 Pro (Ts = 20 ms)")

    # Cadena directa (cy = 40.0)
    cy = 40.0
    draw_box(ax, 3.0, cy - 4.0, 19.0, 8.0, "Cinemática inversa\n(Ec. θ*)", fontsize=7.9)
    draw_sum(ax, 32.0, cy, r=2.0)
    draw_box(ax, 38.0, cy - 4.2, 38.0, 8.4, "Correcciones sucesivas (±0.1°,\najuste final subiendo) +\nperfil trapezoidal y límites 15°–70.31°", fontsize=7.6)
    draw_box(ax, 82.5, cy - 4.0, 17.5, 8.0, "Driver DM542\n(1/8 paso)", fontsize=7.9)
    draw_box(ax, 104.5, cy - 4.0, 24.0, 8.0, "NEMA 34 + NMRVS40\n50:1 + paralelogramo", fontsize=7.8)

    # Entrada H*
    draw_line(ax, [(0.5, cy), (3.0, cy)])
    draw_sig(ax, 1.5, cy + 1.0, "H*", ha="left")
    draw_line(ax, [(22.0, cy), (30.0, cy)])
    draw_sig(ax, 25.8, cy + 1.0, "θ*")
    draw_line(ax, [(34.0, cy), (38.0, cy)])
    draw_sig(ax, 36.0, cy + 1.0, "e", fontsize=7.6)
    draw_line(ax, [(76.0, cy), (82.5, cy)])
    draw_sig(ax, 79.2, cy + 1.0, "PUL/DIR", fontsize=7.0)
    draw_line(ax, [(100.0, cy), (104.5, cy)])
    # Salida θ, H
    draw_line(ax, [(128.5, cy), (138.0, cy)])
    draw_sig(ax, 134.5, cy + 1.0, "θ, H")

    # Bloque detección de atascos dentro del Arduino (cy = 26.2)
    draw_box(ax, 42.5, 22.5, 31.0, 7.4, "Detección de atascos\n(|θ_cmd,f − θ_med| > 0.5°)", fontsize=7.6)
    # Pasos comandados filtrados -> detección de atascos
    draw_line(ax, [(57.0, cy - 4.2), (57.0, 29.9)])
    draw_sig(ax, 63.8, 32.5, "θ_cmd,f", fontsize=7.2)
    # Salida paro -> Driver DM542 (ENA)
    draw_line(ax, [(73.5, 26.2), (91.25, 26.2), (91.25, cy - 4.0)])
    draw_sig(ax, 84.0, 27.0, "Paro (ENA)", fontsize=7.1)

    # Realimentación inferior: MPU-6050 del brazo compensado con BNO055 + filtro (cy = 9.0)
    draw_box(ax, 63.0, 4.8, 38.0, 8.4, "MPU-6050 del brazo − p_BNO055\n+ filtro LP (τ = 0.2 s)", fontsize=7.6)
    draw_dot(ax, 132.5, cy)
    draw_line(ax, [(132.5, cy), (132.5, 9.0), (101.0, 9.0)])
    # θ_med hacia sumador y hacia detección de atascos
    draw_line(ax, [(63.0, 9.0), (32.0, 9.0), (32.0, cy - 2.0)])
    draw_sig(ax, 44.0, 9.8, "θ_med")
    draw_dot(ax, 50.0, 9.0)
    draw_line(ax, [(50.0, 9.0), (50.0, 22.5)])

    out_path = OUT_DIR / "LazoControlAltura.png"
    fig.savefig(out_path, dpi=250, bbox_inches="tight", pad_inches=0.14, facecolor=C_BG)
    plt.close(fig)
    print(f"Generado: {out_path}")


# ==============================================================================
# 3. LAZO DE INCLINACIÓN DE LA PLATAFORMA (LazoControlAngulo.png)
# ==============================================================================
def build_lazo_angulo():
    fig, ax = plt.subplots(figsize=(13.6, 5.8), dpi=250)
    fig.patch.set_facecolor(C_BG)
    ax.set_facecolor(C_BG)
    ax.set_xlim(0, 140)
    ax.set_ylim(0, 57)
    ax.axis("off")

    draw_group(ax, 12.0, 22.5, 52.0, 31.5, "Arduino Mega 2560 Pro (Ts = 20 ms)")

    # Cadena directa (cy = 42.5)
    cy = 42.5
    draw_sum(ax, 17.5, cy, r=2.0)
    draw_box(ax, 23.5, cy - 4.2, 38.0, 8.4, "Correcciones sucesivas (±0.1°)\n+ perfil trapezoidal y\nlímites SW (±31.17°)", fontsize=7.8)
    draw_box(ax, 68.5, cy - 4.0, 18.0, 8.0, "Driver DM542\n(1/16 paso)", fontsize=7.9)
    draw_box(ax, 91.5, cy - 4.0, 27.5, 8.0, "NEMA 17 + sin fin 30:1\n+ eje basculante", fontsize=7.9)

    # Entrada β
    draw_line(ax, [(2.5, cy), (15.5, cy)])
    draw_sig(ax, 8.5, cy + 1.0, "β (±30°)")
    draw_line(ax, [(19.5, cy), (23.5, cy)])
    draw_sig(ax, 21.5, cy + 1.0, "e", fontsize=7.6)
    draw_line(ax, [(61.5, cy), (68.5, cy)])
    draw_sig(ax, 65.0, cy + 1.0, "PUL/DIR", fontsize=7.0)
    draw_line(ax, [(86.5, cy), (91.5, cy)])
    # Salida φ (alabeo)
    draw_line(ax, [(119.0, cy), (136.5, cy)])
    draw_sig(ax, 129.0, cy + 1.0, "φ (alabeo)")

    # Realimentación inferior: MPU-6050 del eje + filtro (cy = 10.5)
    draw_box(ax, 86.0, 6.5, 31.0, 8.0, "MPU-6050 del eje\n+ filtro LP (τ = 0.2 s)", fontsize=7.9)
    draw_dot(ax, 124.0, cy)
    draw_line(ax, [(124.0, cy), (124.0, 10.5), (117.0, 10.5)])

    # φ_med -> sumador (-)
    draw_line(ax, [(86.0, 12.2), (17.5, 12.2), (17.5, cy - 2.0)])
    draw_sig(ax, 28.0, 13.0, "φ_med (alabeo)")

    # Bloque verificación de validez de medición (abajo-centro, cy = 27.5 dentro / fuera)
    draw_box(ax, 28.0, 24.5, 33.5, 8.2, "Verificación de validez\n|φ − β| ≤ 0.2° y\n|p| ≤ 1.0°·tan|β| (|β|≥12°)", fontsize=7.3)
    # φ_med y cabeceo p -> Verificación de validez
    draw_dot(ax, 40.0, 12.2)
    draw_line(ax, [(40.0, 12.2), (40.0, 24.5)])
    draw_line(ax, [(86.0, 8.5), (50.0, 8.5), (50.0, 24.5)], jumps=[(50.0, 12.2, "v")])
    draw_sig(ax, 69.0, 5.2, "p (cabeceo plataforma)", fontsize=7.2)

    # Salida de validez hacia SBC
    draw_line(ax, [(61.5, 28.6), (78.0, 28.6)])
    draw_sig(ax, 78.5, 28.6, "Registro válido /\nrepetir o marcar", ha="left", va="center", fontsize=7.3)

    out_path = OUT_DIR / "LazoControlAngulo.png"
    fig.savefig(out_path, dpi=250, bbox_inches="tight", pad_inches=0.14, facecolor=C_BG)
    plt.close(fig)
    print(f"Generado: {out_path}")


if __name__ == "__main__":
    build_lazo_navegacion()
    build_lazo_altura()
    build_lazo_angulo()
