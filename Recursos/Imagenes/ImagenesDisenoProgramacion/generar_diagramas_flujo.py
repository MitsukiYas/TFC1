"""Genera los cinco diagramas de flujo de la Sección 703 (703_diagramas_de_flujo.tex):
- FlujoPrincipal.png          (Programa maestro en Raspberry Pi 4)
- FlujoHiloNavegacion.png     (Hilo de navegación y medición)
- FlujoHiloTelemetria.png     (Hilo de telemetría y almacenamiento)
- FlujoHiloEnergia.png        (Hilo de monitoreo de energía y seguridad)
- FlujoMicrocontrolador.png   (Lazo en tiempo real del Arduino Mega 2560 Pro, 20 ms)

Estilo visual monocromático y minimalista uniforme con la Sección 701 (ISO 5807):
- Óvalos: inicio / fin.
- Rectángulos: procesos u operaciones internas.
- Rectángulos con doble barra lateral: subprocesos / hilos concurrentes.
- Paralelogramos: entrada / salida de datos y comunicaciones.
- Rombos: decisiones lógicas.
"""

from pathlib import Path
import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, PathPatch, Arc
from matplotlib.path import Path as MplPath

plt.rcParams["font.family"] = "sans-serif"
plt.rcParams["font.sans-serif"] = ["Arial", "Helvetica", "DejaVu Sans"]

OUT_DIR = Path(__file__).resolve().parent

C_STROKE = "#1A1A1A"
C_TEXT = "#1A1A1A"
C_BG = "#FFFFFF"
LW_SHAPE = 1.40
LW_LINE = 1.30


def _rounded_polygon_patch(pts, radius, fc=C_BG, ec=C_STROKE, lw=LW_SHAPE, zorder=4):
    n = len(pts)
    verts, codes = [], []
    for i in range(n):
        p_prev = np.array(pts[(i - 1) % n], dtype=float)
        p_curr = np.array(pts[i], dtype=float)
        p_next = np.array(pts[(i + 1) % n], dtype=float)
        v1, v2 = p_prev - p_curr, p_next - p_curr
        l1, l2 = np.linalg.norm(v1), np.linalg.norm(v2)
        r = min(radius, l1 * 0.35, l2 * 0.35)
        p_start = p_curr + (v1 / l1) * r
        p_end = p_curr + (v2 / l2) * r
        verts.append(p_start)
        codes.append(MplPath.MOVETO if i == 0 else MplPath.LINETO)
        verts.extend([p_curr, p_end])
        codes.extend([MplPath.CURVE3, MplPath.CURVE3])
    verts.extend([verts[0], verts[0]])
    codes.extend([MplPath.LINETO, MplPath.CLOSEPOLY])
    return PathPatch(MplPath(verts, codes), facecolor=fc, edgecolor=ec, linewidth=lw, zorder=zorder)


def draw_oval(ax, x, y, w, h, text, fontsize=8.4):
    r = min(w, h) / 2.0
    ax.add_patch(FancyBboxPatch(
        (x, y), w, h, boxstyle=f"round,pad=0,rounding_size={r}",
        facecolor=C_BG, edgecolor=C_STROKE, linewidth=LW_SHAPE, zorder=4,
    ))
    ax.text(x + w / 2, y + h / 2, text, fontsize=fontsize, color=C_TEXT,
            ha="center", va="center", linespacing=1.15, zorder=5)


def draw_rect(ax, x, y, w, h, text, fontsize=8.1, rounding=0.85):
    ax.add_patch(FancyBboxPatch(
        (x, y), w, h, boxstyle=f"round,pad=0,rounding_size={rounding}",
        facecolor=C_BG, edgecolor=C_STROKE, linewidth=LW_SHAPE, zorder=4,
    ))
    ax.text(x + w / 2, y + h / 2, text, fontsize=fontsize, color=C_TEXT,
            ha="center", va="center", linespacing=1.16, zorder=5)


def draw_subproc(ax, x, y, w, h, text, fontsize=8.0, rounding=0.8, bar=2.0):
    """Rectángulo de subproceso / hilo concurrente (doble barra lateral ISO 5807)."""
    ax.add_patch(FancyBboxPatch(
        (x, y), w, h, boxstyle=f"round,pad=0,rounding_size={rounding}",
        facecolor=C_BG, edgecolor=C_STROKE, linewidth=LW_SHAPE, zorder=4,
    ))
    ax.plot([x + bar, x + bar], [y, y + h], color=C_STROKE, lw=LW_SHAPE * 0.9, zorder=5)
    ax.plot([x + w - bar, x + w - bar], [y, y + h], color=C_STROKE, lw=LW_SHAPE * 0.9, zorder=5)
    ax.text(x + w / 2, y + h / 2, text, fontsize=fontsize, color=C_TEXT,
            ha="center", va="center", linespacing=1.16, zorder=5)


def draw_para(ax, x, y, w, h, text, skew=1.4, fontsize=8.0, radius=0.85):
    pts = [(x, y), (x + w - skew, y), (x + w, y + h), (x + skew, y + h)]
    ax.add_patch(_rounded_polygon_patch(pts, radius=radius))
    ax.text(x + w / 2, y + h / 2, text, fontsize=fontsize, color=C_TEXT,
            ha="center", va="center", linespacing=1.15, zorder=5)


def draw_diamond(ax, cx, cy, w, h, text, fontsize=7.9, radius=0.95):
    pts = [(cx, cy + h / 2), (cx + w / 2, cy), (cx, cy - h / 2), (cx - w / 2, cy)]
    ax.add_patch(_rounded_polygon_patch(pts, radius=radius))
    ax.text(cx, cy, text, fontsize=fontsize, color=C_TEXT,
            ha="center", va="center", linespacing=1.13, zorder=5)


def draw_poly(ax, pts, arrow_end=True, bend=1.0, jumps=None, lw=LW_LINE):
    pts = [np.array(p, dtype=float) for p in pts]
    jumps = jumps or []

    if jumps:
        r_jump = 0.80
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
                                arrowprops=dict(arrowstyle="-|>", color=C_STROKE, lw=lw, mutation_scale=10.5, shrinkA=0, shrinkB=0), zorder=3)
                else:
                    ax.plot([p0[0], p1[0]], [p0[1], p1[1]], color=C_STROKE, lw=lw, zorder=2)
            else:
                if is_horiz:
                    d = 1.0 if p1[0] > p0[0] else -1.0
                    seg_jumps.sort(key=lambda t: t[0], reverse=(d < 0))
                    curr, y = p0[0], p0[1]
                    for jx, _ in seg_jumps:
                        ax.plot([curr, jx - d * r_jump], [y, y], color=C_STROKE, lw=lw, zorder=2)
                        ax.add_patch(Arc((jx, y), 2 * r_jump, 2 * r_jump, angle=0, theta1=0, theta2=180, color=C_STROKE, lw=lw, zorder=3))
                        curr = jx + d * r_jump
                    if is_last and arrow_end:
                        ax.annotate("", xy=(p1[0], y), xytext=(curr, y),
                                    arrowprops=dict(arrowstyle="-|>", color=C_STROKE, lw=lw, mutation_scale=10.5, shrinkA=0, shrinkB=0), zorder=3)
                    else:
                        ax.plot([curr, p1[0]], [y, y], color=C_STROKE, lw=lw, zorder=2)
                else:
                    d = 1.0 if p1[1] > p0[1] else -1.0
                    seg_jumps.sort(key=lambda t: t[1], reverse=(d < 0))
                    curr, x = p0[1], p0[0]
                    for _, jy in seg_jumps:
                        ax.plot([x, x], [curr, jy - d * r_jump], color=C_STROKE, lw=lw, zorder=2)
                        ax.add_patch(Arc((x, jy), 2 * r_jump, 2 * r_jump, angle=0, theta1=-90, theta2=90, color=C_STROKE, lw=lw, zorder=3))
                        curr = jy + d * r_jump
                    if is_last and arrow_end:
                        ax.annotate("", xy=(x, p1[1]), xytext=(x, curr),
                                    arrowprops=dict(arrowstyle="-|>", color=C_STROKE, lw=lw, mutation_scale=10.5, shrinkA=0, shrinkB=0), zorder=3)
                    else:
                        ax.plot([x, x], [curr, p1[1]], color=C_STROKE, lw=lw, zorder=2)
        return

    if len(pts) == 2:
        if arrow_end:
            ax.annotate("", xy=tuple(pts[1]), xytext=tuple(pts[0]),
                        arrowprops=dict(arrowstyle="-|>", color=C_STROKE, lw=lw, mutation_scale=10.5, shrinkA=0, shrinkB=0), zorder=3)
        else:
            ax.plot([pts[0][0], pts[1][0]], [pts[0][1], pts[1][1]], color=C_STROKE, lw=lw, zorder=2)
        return

    verts = [pts[0]]
    codes = [MplPath.MOVETO]
    for i in range(1, len(pts) - 1):
        p_prev, p_curr, p_next = pts[i - 1], pts[i], pts[i + 1]
        v1, v2 = p_prev - p_curr, p_next - p_curr
        l1, l2 = np.linalg.norm(v1), np.linalg.norm(v2)
        r = min(bend, l1 * 0.38, l2 * 0.38)
        verts.extend([p_curr + (v1 / l1) * r, p_curr, p_curr + (v2 / l2) * r])
        codes.extend([MplPath.LINETO, MplPath.CURVE3, MplPath.CURVE3])

    last_dir = pts[-1] - pts[-2]
    last_len = np.linalg.norm(last_dir)
    if arrow_end and last_len > 0.8:
        p_pre = pts[-1] - (last_dir / last_len) * min(0.85, last_len * 0.4)
        verts.append(p_pre)
        codes.append(MplPath.LINETO)
        ax.add_patch(PathPatch(MplPath(verts, codes), facecolor="none", edgecolor=C_STROKE, lw=lw, zorder=2))
        ax.annotate("", xy=tuple(pts[-1]), xytext=tuple(p_pre),
                    arrowprops=dict(arrowstyle="-|>", color=C_STROKE, lw=lw, mutation_scale=10.5, shrinkA=0, shrinkB=0), zorder=3)
    else:
        verts.append(pts[-1])
        codes.append(MplPath.LINETO)
        ax.add_patch(PathPatch(MplPath(verts, codes), facecolor="none", edgecolor=C_STROKE, lw=lw, zorder=2))


def draw_lbl(ax, x, y, text, fontsize=7.8):
    ax.text(x, y, text, fontsize=fontsize, color=C_TEXT, ha="center", va="center",
            bbox=dict(facecolor=C_BG, edgecolor="none", pad=1.0), zorder=6)


# ==============================================================================
# 1. DIAGRAMA DE FLUJO GENERAL (FlujoPrincipal.png)
# ==============================================================================
def build_flujo_principal():
    fig, ax = plt.subplots(figsize=(13.0, 8.2), dpi=250)
    fig.patch.set_facecolor(C_BG)
    ax.set_facecolor(C_BG)
    ax.set_xlim(0, 134)
    ax.set_ylim(0, 88)
    ax.axis("off")

    # Fila 1: INICIO -> Inicializar -> ¿Comando de inicio vía LoRa?
    cy1 = 79.0
    draw_oval(ax, 3.0, cy1 - 3.25, 13.5, 6.5, "INICIO")
    draw_rect(ax, 22.0, cy1 - 3.6, 42.0, 7.2, "Inicializar buses y cargar\nruta desde microSD")
    draw_diamond(ax, 92.0, cy1, 29.0, 11.0, "¿Comando de\ninicio vía LoRa?")

    draw_poly(ax, [(16.5, cy1), (22.0, cy1)])
    draw_poly(ax, [(64.0, cy1), (77.8, cy1)])
    # NO -> esperar comando
    draw_poly(ax, [(106.2, cy1), (114.5, cy1), (114.5, 86.2), (92.0, 86.2), (92.0, cy1 + 5.2)])
    draw_lbl(ax, 114.5, 82.6, "NO")

    # Lanzar hilos (una sola vez)
    draw_rect(ax, 74.0, 59.5, 36.0, 6.8, "Lanzar los tres hilos concurrentes")
    draw_poly(ax, [(92.0, cy1 - 5.2), (92.0, 66.3)])
    draw_lbl(ax, 92.0, 70.0, "SÍ")

    # Tres subprocesos concurrentes (ISO 5807)
    y_sub = 45.0
    h_sub = 7.4
    draw_subproc(ax, 16.0, y_sub, 31.0, h_sub, "Hilo de navegación\ny medición")
    draw_subproc(ax, 52.5, y_sub, 33.0, h_sub, "Hilo de telemetría\ny almacenamiento")
    draw_subproc(ax, 91.0, y_sub, 35.0, h_sub, "Hilo de monitoreo\nde energía y seguridad")

    # Bifurcación desde Lanzar los tres hilos hacia los 3 subprocesos
    draw_poly(ax, [(92.0, 59.5), (92.0, 55.8)], arrow_end=False)
    draw_poly(ax, [(31.5, 55.8), (108.5, 55.8)], arrow_end=False)
    draw_poly(ax, [(31.5, 55.8), (31.5, y_sub + h_sub)])
    draw_poly(ax, [(69.0, 55.8), (69.0, y_sub + h_sub)])
    draw_poly(ax, [(108.5, 55.8), (108.5, y_sub + h_sub)])

    # Convergencia de los 3 subprocesos al bucle de supervisión del maestro
    draw_poly(ax, [(31.5, y_sub), (31.5, 41.2), (108.5, 41.2), (108.5, y_sub)], arrow_end=False)
    draw_poly(ax, [(69.0, y_sub), (69.0, 38.0)])

    # Bucle de supervisión (NO relanza los hilos)
    draw_rect(ax, 48.0, 31.2, 42.0, 6.8, "Supervisar banderas y estado\ncompartido de los hilos")

    # Decisiones de parada y apagado
    cy_d = 19.5
    draw_diamond(ax, 69.0, cy_d, 31.0, 11.2, "¿Señal de parada\nrecibida?")
    draw_rect(ax, 12.0, cy_d - 3.9, 34.0, 7.8, "Detener actuadores, abortar\nhilos y notificar estado", fontsize=7.9)
    draw_diamond(ax, 108.0, cy_d, 29.0, 11.2, "¿Bandera de cierre\no apagado crítico?")

    draw_poly(ax, [(69.0, 31.2), (69.0, cy_d + 5.3)])
    # Señal de parada -> SÍ -> Detener y volver a espera de comando
    draw_poly(ax, [(53.8, cy_d), (46.0, cy_d)])
    draw_lbl(ax, 49.8, cy_d, "SÍ")
    draw_poly(ax, [(12.0, cy_d), (6.5, cy_d), (6.5, 70.5), (71.5, 70.5), (71.5, cy1)], arrow_end=False)

    # Señal de parada -> NO -> Bandera de cierre o apagado crítico
    draw_poly(ax, [(84.2, cy_d), (93.8, cy_d)])
    draw_lbl(ax, 89.0, cy_d, "NO")

    # Bandera de cierre -> NO -> volver a Supervisar banderas (bucle limpio)
    draw_poly(ax, [(108.0, cy_d + 5.3), (108.0, 34.6), (90.0, 34.6)])
    draw_lbl(ax, 108.0, 29.2, "NO")

    # Bandera de cierre -> SÍ -> Detener, cerrar microSD, trama final -> FIN
    y_fin = 2.5
    draw_rect(ax, 46.0, y_fin, 48.0, 7.2, "Detener actuadores, cerrar microSD\ny enviar trama final")
    draw_oval(ax, 104.0, y_fin + 0.35, 14.0, 6.5, "FIN")

    draw_poly(ax, [(108.0, cy_d - 5.3), (108.0, 11.5), (70.0, 11.5), (70.0, y_fin + 7.2)])
    draw_lbl(ax, 108.0, 12.6, "SÍ")
    draw_poly(ax, [(94.0, y_fin + 3.6), (104.0, y_fin + 3.6)])

    out = OUT_DIR / "FlujoPrincipal.png"
    fig.savefig(out, dpi=250, bbox_inches="tight", pad_inches=0.14, facecolor=C_BG)
    plt.close(fig)
    print(f"Generado: {out}")


# ==============================================================================
# 2. HILO DE NAVEGACIÓN Y MEDICIÓN (FlujoHiloNavegacion.png)
# ==============================================================================
def build_flujo_navegacion():
    fig, ax = plt.subplots(figsize=(13.8, 8.4), dpi=250)
    fig.patch.set_facecolor(C_BG)
    ax.set_facecolor(C_BG)
    ax.set_xlim(0, 148)
    ax.set_ylim(0, 88)
    ax.axis("off")

    # Fila 1: INICIO -> EKF -> ¿Retorno? -> Replegar y fijar ruta
    cy1 = 79.0
    draw_oval(ax, 2.5, cy1 - 3.1, 16.5, 6.2, "INICIO Hilo", fontsize=8.0)
    draw_rect(ax, 24.0, cy1 - 3.6, 38.0, 7.2, "Actualizar pose\nmediante EKF")
    draw_diamond(ax, 82.0, cy1, 25.0, 10.6, "¿Orden de retorno\npor batería?")
    draw_rect(ax, 102.0, cy1 - 3.6, 36.0, 7.2, "Replegar elevación y fijar\nruta a cabecera inicial")

    draw_poly(ax, [(19.0, cy1), (24.0, cy1)])
    draw_poly(ax, [(62.0, cy1), (69.8, cy1)])
    draw_poly(ax, [(94.2, cy1), (102.0, cy1)])
    draw_lbl(ax, 98.0, cy1, "SÍ")

    # Fila 2: Pure Pursuit -> Enviar consignas -> ¿Waypoint de medición?
    cy2 = 61.0
    draw_rect(ax, 5.0, cy2 - 3.6, 36.0, 7.2, "Calcular consignas con\nalgoritmo Pure Pursuit")
    draw_para(ax, 48.0, cy2 - 3.6, 37.0, 7.2, "Enviar consignas de marcha\nal microcontrolador")
    draw_diamond(ax, 109.0, cy2, 27.0, 10.6, "¿Llegó a waypoint\nde medición?")

    # Conexiones Fila 1 -> Fila 2
    draw_poly(ax, [(82.0, cy1 - 5.0), (82.0, 69.5), (23.0, 69.5), (23.0, cy2 + 3.6)])
    draw_lbl(ax, 82.0, 71.7, "NO")
    draw_poly(ax, [(120.0, cy1 - 3.6), (120.0, 69.5), (82.0, 69.5)], arrow_end=False)

    draw_poly(ax, [(41.0, cy2), (48.7, cy2)])
    draw_poly(ax, [(84.3, cy2), (95.8, cy2)])

    # Fila 3: Detener y verificar -> Enviar altura e inclinación -> Muestrear y validar
    cy3 = 43.0
    draw_rect(ax, 4.0, cy3 - 3.8, 38.0, 7.6, "Detener tracción y verificar\ncabeceo y rumbo")
    draw_para(ax, 48.0, cy3 - 3.8, 37.0, 7.6, "Enviar consignas de altura e\ninclinación y esperar ajuste")
    draw_rect(ax, 91.0, cy3 - 3.8, 43.0, 7.6, "Muestrear clima y verificar\nestabilidad angular")

    draw_poly(ax, [(109.0, cy2 - 5.0), (109.0, 52.0), (23.0, 52.0), (23.0, cy3 + 3.8)])
    draw_lbl(ax, 109.0, 54.0, "SÍ")
    draw_poly(ax, [(42.0, cy3), (48.7, cy3)])
    draw_poly(ax, [(84.3, cy3), (91.0, cy3)])

    # Fila 4: ¿Medición válida? -> Registrar y bajar elevación -> ¿Ruta/retorno completado?
    cy4 = 24.5
    draw_diamond(ax, 22.0, cy4, 24.0, 10.2, "¿Medición\nválida?")
    draw_rect(ax, 44.0, cy4 - 3.8, 42.0, 7.6, "Registrar muestra y\nbajar elevación")
    draw_diamond(ax, 110.0, cy4, 27.0, 10.6, "¿Ruta o retorno\ncompletado?")

    draw_poly(ax, [(112.5, cy3 - 3.8), (112.5, 34.0), (22.0, 34.0), (22.0, cy4 + 4.8)])
    draw_poly(ax, [(33.8, cy4), (44.0, cy4)])
    draw_lbl(ax, 38.8, cy4, "SÍ")
    draw_poly(ax, [(86.0, cy4), (96.8, cy4)])

    # Fila 5: Rama NO de ¿Medición válida? + Rama SÍ de ¿Ruta completada?
    y5 = 3.5
    cy5 = y5 + 3.6
    draw_rect(ax, 4.0, y5, 42.0, 7.2, "Repetir lectura o marcar\nregistro no válido")
    draw_rect(ax, 66.0, y5, 38.0, 7.2, "Activar bandera de\ncierre de ruta")
    draw_oval(ax, 112.0, y5 + 0.5, 16.5, 6.2, "FIN Hilo", fontsize=8.0)

    # NO -> repetir/marcar -> une con bajar elevación / siguiente paso
    draw_poly(ax, [(22.0, cy4 - 4.8), (22.0, y5 + 7.2)])
    draw_lbl(ax, 22.0, 15.2, "NO")
    draw_poly(ax, [(46.0, cy5), (56.0, cy5), (56.0, cy4 - 3.8)])

    # SÍ en ¿Ruta o retorno completado? -> Activar cierre -> FIN Hilo
    draw_poly(ax, [(110.0, cy4 - 5.0), (110.0, 14.5), (85.0, 14.5), (85.0, y5 + 7.2)])
    draw_lbl(ax, 110.0, 16.8, "SÍ")
    draw_poly(ax, [(104.0, cy5), (112.0, cy5)])

    # Riel derecho de retorno al bucle EKF (x = 143.5): recoge NO de ¿Waypoint? y NO de ¿Ruta completada?
    rail = 143.5
    draw_poly(ax, [(122.2, cy2), (rail, cy2)], arrow_end=False)
    draw_lbl(ax, 130.0, cy2, "NO")
    draw_poly(ax, [(123.2, cy4), (rail, cy4), (rail, 85.8), (43.0, 85.8), (43.0, cy1 + 3.6)])
    draw_lbl(ax, 131.5, cy4, "NO")

    out = OUT_DIR / "FlujoHiloNavegacion.png"
    fig.savefig(out, dpi=250, bbox_inches="tight", pad_inches=0.14, facecolor=C_BG)
    plt.close(fig)
    print(f"Generado: {out}")


# ==============================================================================
# 3. HILO DE TELEMETRÍA Y ALMACENAMIENTO (FlujoHiloTelemetria.png)
# ==============================================================================
def build_flujo_telemetria():
    fig, ax = plt.subplots(figsize=(13.4, 7.4), dpi=250)
    fig.patch.set_facecolor(C_BG)
    ax.set_facecolor(C_BG)
    ax.set_xlim(0, 142)
    ax.set_ylim(0, 76)
    ax.axis("off")

    # Fila 1: INICIO -> Leer Modbus, Arduino, GNSS -> Guardar en microSD
    cy1 = 66.5
    draw_oval(ax, 2.5, cy1 - 3.1, 16.5, 6.2, "INICIO Hilo", fontsize=8.0)
    draw_para(ax, 24.0, cy1 - 3.8, 52.0, 7.6, "Leer sensores Modbus RTU,\ntrama Arduino y GNSS")
    draw_rect(ax, 83.0, cy1 - 3.8, 46.0, 7.6, "Guardar registro en base de\ndatos local en microSD")

    draw_poly(ax, [(19.0, cy1), (24.7, cy1)])
    draw_poly(ax, [(75.3, cy1), (83.0, cy1)])

    # Fila 2: ¿Intervalo de envío o evento? -> Empaquetar -> Transmitir LoRa
    cy2 = 44.5
    draw_diamond(ax, 23.0, cy2, 31.0, 11.4, "¿Intervalo LoRa o\nevento crítico/cierre?")
    draw_rect(ax, 47.0, cy2 - 3.8, 42.0, 7.6, "Empaquetar trama binaria\nde telemetría")
    draw_para(ax, 95.0, cy2 - 3.8, 36.0, 7.6, "Transmitir trama\nvía LoRa")

    draw_poly(ax, [(106.0, cy1 - 3.8), (106.0, 56.0), (23.0, 56.0), (23.0, cy2 + 5.4)])
    draw_poly(ax, [(38.2, cy2), (47.0, cy2)])
    draw_lbl(ax, 42.6, cy2, "SÍ")
    draw_poly(ax, [(89.0, cy2), (95.7, cy2)])

    # Fila 3: ¿Comando LoRa recibido? -> Aplicar periodicidad / parada -> ¿Cierre o aborto?
    cy3 = 22.0
    draw_diamond(ax, 23.0, cy3, 29.0, 11.0, "¿Comando LoRa\nrecibido?")
    draw_rect(ax, 47.0, cy3 - 3.8, 43.0, 7.6, "Actualizar periodicidad o\nactivar señal de parada")
    draw_diamond(ax, 112.0, cy3, 24.0, 10.6, "¿Cierre o\naborto?")

    # Desde Fila 2 hacia Fila 3
    draw_poly(ax, [(23.0, cy2 - 5.4), (23.0, cy3 + 5.2)])
    draw_lbl(ax, 23.0, 33.4, "NO")
    draw_poly(ax, [(113.0, cy2 - 3.8), (113.0, 33.4), (23.0, 33.4)], arrow_end=False)

    # Fila 3 conexiones
    draw_poly(ax, [(37.2, cy3), (47.0, cy3)])
    draw_lbl(ax, 42.0, cy3, "SÍ")
    draw_poly(ax, [(90.0, cy3), (100.3, cy3)])
    # NO en ¿Comando LoRa recibido? -> pasa por debajo (y=14.4) hasta ¿Cierre o aborto?
    draw_poly(ax, [(23.0, cy3 - 5.2), (23.0, 14.4), (96.0, 14.4), (96.0, cy3)], arrow_end=False)
    draw_lbl(ax, 58.0, 14.4, "NO")

    # Fila 4: Cerrar archivo microSD -> FIN Hilo
    y4 = 2.0
    cy4 = y4 + 3.4
    draw_rect(ax, 66.0, y4, 34.0, 6.8, "Cerrar base de datos\nen tarjeta microSD")
    draw_oval(ax, 108.0, y4 + 0.3, 16.5, 6.2, "FIN Hilo", fontsize=8.0)

    draw_poly(ax, [(112.0, cy3 - 5.0), (112.0, 11.2), (83.0, 11.2), (83.0, y4 + 6.8)])
    draw_lbl(ax, 112.0, 14.2, "SÍ")
    draw_poly(ax, [(100.0, cy4), (108.0, cy4)])

    # Riel derecho: NO en ¿Cierre o aborto? -> vuelve a Leer Modbus RTU
    rail = 137.0
    draw_poly(ax, [(123.7, cy3), (rail, cy3), (rail, 73.5), (50.0, 73.5), (50.0, cy1 + 3.8)])
    draw_lbl(ax, 130.0, cy3, "NO")

    out = OUT_DIR / "FlujoHiloTelemetria.png"
    fig.savefig(out, dpi=250, bbox_inches="tight", pad_inches=0.14, facecolor=C_BG)
    plt.close(fig)
    print(f"Generado: {out}")


# ==============================================================================
# 4. HILO DE MONITOREO DE ENERGÍA Y SEGURIDAD (FlujoHiloEnergia.png)
# ==============================================================================
def build_flujo_energia():
    fig, ax = plt.subplots(figsize=(13.6, 8.2), dpi=250)
    fig.patch.set_facecolor(C_BG)
    ax.set_facecolor(C_BG)
    ax.set_xlim(0, 146)
    ax.set_ylim(0, 84)
    ax.axis("off")

    # Fila 1: INICIO -> Leer monitor de batería, NTC y banderas -> Estimar SoC
    cy1 = 74.5
    draw_oval(ax, 2.5, cy1 - 3.1, 16.5, 6.2, "INICIO Hilo", fontsize=8.0)
    draw_para(ax, 23.0, cy1 - 3.7, 53.0, 7.4, "Leer monitor de batería, NTC\ny banderas del Arduino")
    draw_rect(ax, 81.5, cy1 - 3.7, 36.5, 7.4, "Estimar estado de carga\nSoC coulómbico")

    draw_poly(ax, [(19.0, cy1), (23.7, cy1)])
    draw_poly(ax, [(75.3, cy1), (81.5, cy1)])

    # Cascada de 4 verificaciones priorizadas (x_d = 27.0)
    xd = 27.0
    y_r = [56.5, 42.0, 27.5, 13.0]

    draw_poly(ax, [(99.75, cy1 - 3.7), (99.75, 65.5), (xd, 65.5), (xd, y_r[0] + 4.9)])

    # Nivel 1: V <= 21.7 V
    draw_diamond(ax, xd, y_r[0], 29.0, 10.2, "¿V ≤ 21.7 V?")
    draw_rect(ax, 54.0, y_r[0] - 3.5, 62.0, 7.0, "Activar alerta de tensión baja\ny bandera de apagado crítico")

    # Nivel 2: Atasco o T_NTC > 50 °C persistente
    draw_diamond(ax, xd, y_r[1], 36.0, 10.6, "¿Atasco o T_NTC > 50 °C\npersistente?")
    draw_rect(ax, 54.0, y_r[1] - 3.5, 62.0, 7.0, "Activar alerta de falla y\nbandera de apagado crítico")

    # Nivel 3: SoC <= 15 %
    draw_diamond(ax, xd, y_r[2], 26.0, 9.8, "¿SoC ≤ 15 %?")
    draw_rect(ax, 54.0, y_r[2] - 3.5, 62.0, 7.0, "Activar orden de retorno\na cabecera inicial")

    # Nivel 4: Fallas recuperables (FLT, Modbus, I2C, GNSS)
    draw_diamond(ax, xd, y_r[3], 37.0, 10.6, "¿Falla FLT o error\nModbus / I²C / GNSS?")
    draw_rect(ax, 54.0, y_r[3] - 3.5, 62.0, 7.0, "Activar banderas de falla y\nsolicitar reinicio SLP o parada")

    # Flechas verticales NO entre niveles
    draw_poly(ax, [(xd, y_r[0] - 4.8), (xd, y_r[1] + 5.0)])
    draw_lbl(ax, xd + 3.2, (y_r[0] + y_r[1]) / 2, "NO")
    draw_poly(ax, [(xd, y_r[1] - 5.0), (xd, y_r[2] + 4.6)])
    draw_lbl(ax, xd + 3.2, (y_r[1] + y_r[2]) / 2, "NO")
    draw_poly(ax, [(xd, y_r[2] - 4.6), (xd, y_r[3] + 5.0)])
    draw_lbl(ax, xd + 3.2, (y_r[2] + y_r[3]) / 2, "NO")

    # Flechas horizontales SÍ
    draw_poly(ax, [(xd + 14.2, y_r[0]), (54.0, y_r[0])])
    draw_lbl(ax, 47.6, y_r[0], "SÍ")
    draw_poly(ax, [(xd + 17.7, y_r[1]), (54.0, y_r[1])])
    draw_lbl(ax, 49.4, y_r[1], "SÍ")
    draw_poly(ax, [(xd + 12.7, y_r[2]), (54.0, y_r[2])])
    draw_lbl(ax, 46.8, y_r[2], "SÍ")
    draw_poly(ax, [(xd + 18.2, y_r[3]), (54.0, y_r[3])])
    draw_lbl(ax, 49.6, y_r[3], "SÍ")

    # Dos rieles derechos: riel interno = continuar bucle (x=123), riel externo = FIN crítico (x=136)
    rail_loop = 123.5
    rail_end = 136.5

    # Niveles 3 y 4 y NO del nivel 4 -> riel de bucle (vuelve arriba a Leer LTC2944)
    draw_poly(ax, [(116.0, y_r[2]), (rail_loop, y_r[2])], arrow_end=False)
    draw_poly(ax, [(116.0, y_r[3]), (rail_loop, y_r[3])], arrow_end=False)
    draw_poly(ax, [(xd, y_r[3] - 5.0), (xd, 3.8), (rail_loop, 3.8), (rail_loop, 81.2), (51.0, 81.2), (51.0, cy1 + 3.7)])
    draw_lbl(ax, 74.0, 3.8, "NO")

    # Niveles 1 y 2 (críticos) -> cruzan rail_loop hacia rail_end -> FIN Hilo
    draw_poly(ax, [(116.0, y_r[0]), (rail_end, y_r[0])], arrow_end=False, jumps=[(rail_loop, y_r[0], "h")])
    draw_poly(ax, [(116.0, y_r[1]), (rail_end, y_r[1])], arrow_end=False, jumps=[(rail_loop, y_r[1], "h")])
    draw_oval(ax, 128.0, 2.5, 16.5, 6.2, "FIN Hilo", fontsize=8.0)
    draw_poly(ax, [(rail_end, y_r[0]), (rail_end, 8.7)])

    out = OUT_DIR / "FlujoHiloEnergia.png"
    fig.savefig(out, dpi=250, bbox_inches="tight", pad_inches=0.14, facecolor=C_BG)
    plt.close(fig)
    print(f"Generado: {out}")


# ==============================================================================
# 5. LAZO EN TIEMPO REAL DEL MICROCONTROLADOR (FlujoMicrocontrolador.png)
# ==============================================================================
def build_flujo_microcontrolador():
    fig, ax = plt.subplots(figsize=(13.8, 7.8), dpi=250)
    fig.patch.set_facecolor(C_BG)
    ax.set_facecolor(C_BG)
    ax.set_xlim(0, 146)
    ax.set_ylim(0, 80)
    ax.axis("off")

    # Fila 1: INICIO -> Inicializar periféricos -> ¿Tick de 20 ms?
    cy1 = 71.0
    draw_oval(ax, 2.5, cy1 - 3.1, 14.0, 6.2, "INICIO")
    draw_rect(ax, 22.0, cy1 - 3.7, 52.0, 7.4, "Inicializar PWM, servos, I²C,\nencoders y puerto USB")
    draw_diamond(ax, 98.0, cy1, 24.0, 10.2, "¿Tick de\n20 ms?")

    draw_poly(ax, [(16.5, cy1), (22.0, cy1)])
    draw_poly(ax, [(74.0, cy1), (86.3, cy1)])
    draw_poly(ax, [(109.7, cy1), (118.0, cy1), (118.0, 78.2), (98.0, 78.2), (98.0, cy1 + 4.8)])
    draw_lbl(ax, 118.0, 74.6, "NO")

    # Fila 2: Leer consignas USB -> ¿Watchdog > 200 ms o V <= 21.7 V? -> Detener actuadores
    cy2 = 52.5
    draw_para(ax, 5.0, cy2 - 3.7, 46.0, 7.4, "Leer trama de consignas USB\ny verificar CRC-16")
    draw_diamond(ax, 76.0, cy2, 32.0, 11.2, "¿Watchdog > 200 ms\no V ≤ 21.7 V?")
    draw_rect(ax, 100.0, cy2 - 3.7, 36.0, 7.4, "Detener tracción y\nactuadores; activar alerta")

    draw_poly(ax, [(98.0, cy1 - 4.8), (98.0, 61.5), (28.0, 61.5), (28.0, cy2 + 3.7)])
    draw_lbl(ax, 98.0, 63.6, "SÍ")
    draw_poly(ax, [(50.3, cy2), (60.3, cy2)])
    draw_poly(ax, [(91.7, cy2), (100.0, cy2)])
    draw_lbl(ax, 95.8, cy2, "SÍ")

    # Fila 3: Leer sensores bajo nivel -> Ackermann + diferencial + PI + limitador PWM
    cy3 = 34.0
    draw_rect(ax, 5.0, cy3 - 3.7, 52.0, 7.4, "Leer encoders, IMU, monitor de\nbatería, NTC, corriente y fallas")
    draw_rect(ax, 64.0, cy3 - 3.7, 56.0, 7.4, "Ejecutar Ackermann, diferencial,\nPI por rueda y limitador PWM")

    draw_poly(ax, [(76.0, cy2 - 5.3), (76.0, 42.8), (31.0, 42.8), (31.0, cy3 + 3.7)])
    draw_lbl(ax, 76.0, 44.8, "NO")
    draw_poly(ax, [(57.0, cy3), (64.0, cy3)])

    # Fila 4: ¿Detenido y mecanismos habilitados? -> Elevación e inclinación -> Enviar trama
    cy4 = 15.0
    draw_diamond(ax, 25.0, cy4, 33.0, 11.0, "¿Detenido y mecanismos\nhabilitados?")
    draw_rect(ax, 50.0, cy4 - 3.8, 48.0, 7.6, "Ejecutar lazos de elevación\ne inclinación de plataforma")
    draw_para(ax, 104.0, cy4 - 3.8, 34.0, 7.6, "Enviar trama de estado\ny sensores a la RPi 4")

    draw_poly(ax, [(92.0, cy3 - 3.7), (92.0, 24.8), (25.0, 24.8), (25.0, cy4 + 5.2)])
    draw_poly(ax, [(41.2, cy4), (50.0, cy4)])
    draw_lbl(ax, 45.5, cy4, "SÍ")
    draw_poly(ax, [(98.0, cy4), (104.7, cy4)])

    # NO en ¿Detenido y mecanismos habilitados? -> pasa por abajo directo a Enviar trama 56 B
    draw_poly(ax, [(25.0, cy4 - 5.2), (25.0, 4.5), (121.0, 4.5), (121.0, cy4 - 3.8)])
    draw_lbl(ax, 72.0, 4.5, "NO")

    # Watchdog / ALCC (Fila 2 SÍ) -> baja por x = 128.0 directo al top de Enviar trama 56 B
    draw_poly(ax, [(128.0, cy2 - 3.7), (128.0, cy4 + 3.8)])

    # Salida de Enviar trama 56 B -> vuelve al ciclo de 20 ms
    rail = 142.0
    draw_poly(ax, [(137.3, cy4), (rail, cy4), (rail, 78.2), (118.0, 78.2)], arrow_end=False)

    out = OUT_DIR / "FlujoMicrocontrolador.png"
    fig.savefig(out, dpi=250, bbox_inches="tight", pad_inches=0.14, facecolor=C_BG)
    plt.close(fig)
    print(f"Generado: {out}")


if __name__ == "__main__":
    build_flujo_principal()
    build_flujo_navegacion()
    build_flujo_telemetria()
    build_flujo_energia()
    build_flujo_microcontrolador()
