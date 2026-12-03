"""Genera FlujoOperaciones1.png y FlujoOperaciones2.png para la Sección 701.

Estilo visual minimalista y monocromático uniforme con los diagramas de flujo
originales de la tesis (fondo blanco, trazos oscuros finos, esquinas ligeramente
redondeadas, sin colores llamativos ni sombreados):
- Óvalos: inicio y fin del proceso.
- Paralelogramos: procedimientos o comandos del usuario.
- Rectángulos: subrutinas y respuestas automáticas del robot o estación base.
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
C_SUBTLE = "#555555"
C_BG = "#FFFFFF"
LW_SHAPE = 1.45
LW_LINE = 1.35


def _rounded_polygon_patch(pts, radius, fc=C_BG, ec=C_STROKE, lw=LW_SHAPE, zorder=4):
    """Construye un polígono cerrado con esquinas suavizadas (estilo draw.io)."""
    n = len(pts)
    verts = []
    codes = []
    for i in range(n):
        p_prev = np.array(pts[(i - 1) % n], dtype=float)
        p_curr = np.array(pts[i], dtype=float)
        p_next = np.array(pts[(i + 1) % n], dtype=float)

        v1 = p_prev - p_curr
        v2 = p_next - p_curr
        len1 = np.linalg.norm(v1)
        len2 = np.linalg.norm(v2)
        r = min(radius, len1 * 0.35, len2 * 0.35)

        p_start = p_curr + (v1 / len1) * r
        p_end = p_curr + (v2 / len2) * r

        if i == 0:
            verts.append(p_start)
            codes.append(MplPath.MOVETO)
        else:
            verts.append(p_start)
            codes.append(MplPath.LINETO)
        verts.append(p_curr)
        codes.append(MplPath.CURVE3)
        verts.append(p_end)
        codes.append(MplPath.CURVE3)

    verts.append(verts[0])
    codes.append(MplPath.LINETO)
    verts.append(verts[0])
    codes.append(MplPath.CLOSEPOLY)
    return PathPatch(MplPath(verts, codes), facecolor=fc, edgecolor=ec, linewidth=lw, zorder=zorder)


def draw_oval(ax, x, y, w, h, text, fontsize=8.8):
    r = min(w, h) / 2.0
    patch = FancyBboxPatch(
        (x, y), w, h,
        boxstyle=f"round,pad=0,rounding_size={r}",
        facecolor=C_BG, edgecolor=C_STROKE, linewidth=LW_SHAPE, zorder=4,
    )
    ax.add_patch(patch)
    ax.text(
        x + w / 2, y + h / 2, text,
        fontsize=fontsize, color=C_TEXT, ha="center", va="center",
        linespacing=1.18, zorder=5,
    )


def draw_rect(ax, x, y, w, h, text, fontsize=8.5, rounding=0.9):
    patch = FancyBboxPatch(
        (x, y), w, h,
        boxstyle=f"round,pad=0,rounding_size={rounding}",
        facecolor=C_BG, edgecolor=C_STROKE, linewidth=LW_SHAPE, zorder=4,
    )
    ax.add_patch(patch)
    ax.text(
        x + w / 2, y + h / 2, text,
        fontsize=fontsize, color=C_TEXT, ha="center", va="center",
        linespacing=1.18, zorder=5,
    )


def draw_para(ax, x, y, w, h, text, skew=1.4, fontsize=8.5, radius=0.9):
    """Paralelogramo con bordes izquierdo y derecho inclinados (caja ocupada: [x, x+w])."""
    pts = [
        (x, y),
        (x + w - skew, y),
        (x + w, y + h),
        (x + skew, y + h),
    ]
    ax.add_patch(_rounded_polygon_patch(pts, radius=radius))
    ax.text(
        x + w / 2, y + h / 2, text,
        fontsize=fontsize, color=C_TEXT, ha="center", va="center",
        linespacing=1.16, zorder=5,
    )


def draw_diamond(ax, cx, cy, w, h, text, fontsize=8.2, radius=1.0):
    pts = [
        (cx, cy + h / 2),
        (cx + w / 2, cy),
        (cx, cy - h / 2),
        (cx - w / 2, cy),
    ]
    ax.add_patch(_rounded_polygon_patch(pts, radius=radius))
    ax.text(
        cx, cy, text,
        fontsize=fontsize, color=C_TEXT, ha="center", va="center",
        linespacing=1.14, zorder=5,
    )


def draw_polyline(ax, pts, arrow_end=True, bend=1.1, jumps=None, lw=LW_LINE):
    """Dibuja una polilínea ortogonal con esquinas suavizadas y saltos opcionales.

    jumps: lista de tuplas (x, y, orientacion) donde orientacion es 'h' (salto en tramo horizontal)
           o 'v' (salto en tramo vertical).
    """
    pts = [np.array(p, dtype=float) for p in pts]
    jumps = jumps or []

    # Segmentos con saltos opcionales (pequeño arco semicircular estilo draw.io)
    if jumps:
        # Dibuja cada segmento individualmente si hay saltos
        r_jump = 0.85
        for i in range(len(pts) - 1):
            p0, p1 = pts[i], pts[i + 1]
            seg_jumps = []
            is_horiz = abs(p0[1] - p1[1]) < 1e-6
            for jx, jy, jori in jumps:
                if is_horiz and jori == "h" and abs(jy - p0[1]) < 1e-3:
                    if min(p0[0], p1[0]) < jx < max(p0[0], p1[0]):
                        seg_jumps.append((jx, jy))
                elif (not is_horiz) and jori == "v" and abs(jx - p0[0]) < 1e-3:
                    if min(p0[1], p1[1]) < jy < max(p0[1], p1[1]):
                        seg_jumps.append((jx, jy))

            # Recortar extremos si hay esquinas suavizadas vecinas? Si hay saltos usamos
            # segmentos rectos limpios y redondeamos solo si no hay saltos en ese segmento.
            if not seg_jumps:
                is_last = (i == len(pts) - 2)
                if is_last and arrow_end:
                    ax.annotate(
                        "", xy=tuple(p1), xytext=tuple(p0),
                        arrowprops=dict(arrowstyle="-|>", color=C_STROKE, lw=lw, mutation_scale=11, shrinkA=0, shrinkB=0),
                        zorder=3,
                    )
                else:
                    ax.plot([p0[0], p1[0]], [p0[1], p1[1]], color=C_STROKE, lw=lw, solid_capstyle="round", zorder=2)
            else:
                if is_horiz:
                    direction = 1.0 if p1[0] > p0[0] else -1.0
                    seg_jumps.sort(key=lambda t: t[0], reverse=(direction < 0))
                    curr = p0[0]
                    y = p0[1]
                    for jx, _ in seg_jumps:
                        ax.plot([curr, jx - direction * r_jump], [y, y], color=C_STROKE, lw=lw, zorder=2)
                        arc = Arc((jx, y), 2 * r_jump, 2 * r_jump, angle=0, theta1=0, theta2=180,
                                  color=C_STROKE, lw=lw, zorder=3)
                        ax.add_patch(arc)
                        curr = jx + direction * r_jump
                    is_last = (i == len(pts) - 2)
                    if is_last and arrow_end:
                        ax.annotate(
                            "", xy=(p1[0], y), xytext=(curr, y),
                            arrowprops=dict(arrowstyle="-|>", color=C_STROKE, lw=lw, mutation_scale=11, shrinkA=0, shrinkB=0),
                            zorder=3,
                        )
                    else:
                        ax.plot([curr, p1[0]], [y, y], color=C_STROKE, lw=lw, zorder=2)
                else:
                    direction = 1.0 if p1[1] > p0[1] else -1.0
                    seg_jumps.sort(key=lambda t: t[1], reverse=(direction < 0))
                    curr = p0[1]
                    x = p0[0]
                    for _, jy in seg_jumps:
                        ax.plot([x, x], [curr, jy - direction * r_jump], color=C_STROKE, lw=lw, zorder=2)
                        arc = Arc((x, jy), 2 * r_jump, 2 * r_jump, angle=0, theta1=-90, theta2=90,
                                  color=C_STROKE, lw=lw, zorder=3)
                        ax.add_patch(arc)
                        curr = jy + direction * r_jump
                    is_last = (i == len(pts) - 2)
                    if is_last and arrow_end:
                        ax.annotate(
                            "", xy=(x, p1[1]), xytext=(x, curr),
                            arrowprops=dict(arrowstyle="-|>", color=C_STROKE, lw=lw, mutation_scale=11, shrinkA=0, shrinkB=0),
                            zorder=3,
                        )
                    else:
                        ax.plot([x, x], [curr, p1[1]], color=C_STROKE, lw=lw, zorder=2)
        return

    if len(pts) == 2:
        if arrow_end:
            ax.annotate(
                "", xy=tuple(pts[1]), xytext=tuple(pts[0]),
                arrowprops=dict(arrowstyle="-|>", color=C_STROKE, lw=lw, mutation_scale=11, shrinkA=0, shrinkB=0),
                zorder=3,
            )
        else:
            ax.plot([pts[0][0], pts[1][0]], [pts[0][1], pts[1][1]], color=C_STROKE, lw=lw, zorder=2)
        return

    # Polilínea con esquinas redondeadas (estilo draw.io)
    verts = [pts[0]]
    codes = [MplPath.MOVETO]
    for i in range(1, len(pts) - 1):
        p_prev, p_curr, p_next = pts[i - 1], pts[i], pts[i + 1]
        v1 = p_prev - p_curr
        v2 = p_next - p_curr
        l1 = np.linalg.norm(v1)
        l2 = np.linalg.norm(v2)
        r = min(bend, l1 * 0.4, l2 * 0.4)
        p_a = p_curr + (v1 / l1) * r
        p_b = p_curr + (v2 / l2) * r
        verts.extend([p_a, p_curr, p_b])
        codes.extend([MplPath.LINETO, MplPath.CURVE3, MplPath.CURVE3])

    # Último tramo: dejar pequeño tramo recto para la punta de flecha
    last_dir = pts[-1] - pts[-2]
    last_len = np.linalg.norm(last_dir)
    if arrow_end and last_len > 0.8:
        p_pre = pts[-1] - (last_dir / last_len) * min(0.9, last_len * 0.4)
        verts.append(p_pre)
        codes.append(MplPath.LINETO)
        ax.add_patch(PathPatch(MplPath(verts, codes), facecolor="none", edgecolor=C_STROKE, lw=lw, zorder=2))
        ax.annotate(
            "", xy=tuple(pts[-1]), xytext=tuple(p_pre),
            arrowprops=dict(arrowstyle="-|>", color=C_STROKE, lw=lw, mutation_scale=11, shrinkA=0, shrinkB=0),
            zorder=3,
        )
    else:
        verts.append(pts[-1])
        codes.append(MplPath.LINETO)
        ax.add_patch(PathPatch(MplPath(verts, codes), facecolor="none", edgecolor=C_STROKE, lw=lw, zorder=2))


def draw_label(ax, x, y, text, fontsize=8.0):
    ax.text(
        x, y, text,
        fontsize=fontsize, color=C_TEXT, ha="center", va="center",
        bbox=dict(facecolor=C_BG, edgecolor="none", pad=1.2),
        zorder=6,
    )


def draw_thread_tag(ax, x, y, text):
    ax.text(
        x, y, text,
        fontsize=7.3, style="italic", color=C_SUBTLE, ha="left", va="bottom", zorder=3,
    )


# ==============================================================================
# FIGURA 1: FlujoOperaciones1.png (Usuario principal — técnico de O&M en campo)
# ==============================================================================
def build_flujo_operaciones_1():
    fig, ax = plt.subplots(figsize=(14.6, 9.2), dpi=250)
    fig.patch.set_facecolor(C_BG)
    ax.set_facecolor(C_BG)
    ax.set_xlim(0, 154)
    ax.set_ylim(0, 97)
    ax.axis("off")

    # ---- FILA 1: (1) Alistamiento (parte 1) ----
    y1 = 87.5
    h1 = 7.0
    cy1 = y1 + h1 / 2  # 91.0

    draw_oval(ax, 2.5, y1 + 0.25, 13.0, 6.5, "INICIO")
    draw_rect(ax, 20.5, y1, 18.0, h1, "(1) Alistamiento")
    draw_para(ax, 43.5, y1, 30.0, h1, "Inspección y limpieza\ndel piranómetro")
    draw_para(ax, 78.5, y1, 32.0, h1, "Cargar archivo de rutas\nen microSD (apagado)")
    draw_para(ax, 115.5, y1, 32.0, h1, "Accionar interruptor\nprincipal")

    draw_polyline(ax, [(15.5, cy1), (20.5, cy1)])
    draw_polyline(ax, [(38.5, cy1), (44.2, cy1)])
    draw_polyline(ax, [(72.8, cy1), (79.2, cy1)])
    draw_polyline(ax, [(109.8, cy1), (116.2, cy1)])

    # ---- FILA 2: (1) Alistamiento (parte 2) ----
    y2 = 71.0
    h2 = 7.0
    cy2 = y2 + h2 / 2  # 74.5

    draw_rect(ax, 10.0, y2, 34.0, h2, "Arranque de SBC y\nverificación de buses")
    draw_para(ax, 51.0, y2, 37.0, h2, "Posicionar robot en\ncabecera del pasillo")
    draw_diamond(ax, 112.0, cy2, 27.0, 10.5, "¿Comando de\ninicio vía LoRa?")

    # Conector Fila 1 -> Fila 2
    draw_polyline(ax, [(131.5, y1), (131.5, 83.4), (27.0, 83.4), (27.0, y2 + h2)])
    # Fila 2 conexiones horizontales
    draw_polyline(ax, [(44.0, cy2), (51.7, cy2)])
    draw_polyline(ax, [(87.3, cy2), (98.7, cy2)])
    # Bucle NO en ¿Comando de inicio vía LoRa?
    draw_polyline(ax, [(125.3, cy2), (134.5, cy2), (134.5, 81.3), (112.0, 81.3), (112.0, cy2 + 4.95)])
    draw_label(ax, 134.5, 77.9, "NO")

    # ---- ZONA CENTRAL: (2) Recorrido autónomo (3 hilos concurrentes) ----
    draw_rect(ax, 2.5, 42.5, 22.0, 7.5, "(2) Recorrido\nautónomo")
    draw_rect(ax, 5.5, 25.0, 16.0, 6.0, "Continuar")

    # Conector SÍ desde ¿Comando de inicio vía LoRa? hacia (2) Recorrido autónomo
    draw_polyline(ax, [(112.0, cy2 - 4.95), (112.0, 65.5), (13.5, 65.5), (13.5, 50.0)])
    draw_label(ax, 112.0, 67.6, "SÍ")

    # Flecha Continuar -> (2) Recorrido autónomo
    draw_polyline(ax, [(13.5, 31.0), (13.5, 42.5)])

    # Horquilla de 3 hilos concurrentes en x = 28.5
    fork_x = 28.5
    draw_polyline(ax, [(24.5, 46.25), (fork_x, 46.25)], arrow_end=False)

    # --- Hilo 1: Navegación y medición (cy = 56.8) ---
    cy_h1 = 56.8
    draw_thread_tag(ax, 33.0, 61.1, "Hilo de navegación y medición")
    draw_rect(ax, 33.0, cy_h1 - 3.6, 26.5, 7.2, "Control de traslación\n(Pure Pursuit, elev. baja)", fontsize=8.0)
    draw_diamond(ax, 73.0, cy_h1, 20.0, 9.0, "¿Punto de\nmedición?", fontsize=8.0)
    draw_rect(ax, 89.5, cy_h1 - 3.8, 28.5, 7.6, "Detener, accionar mecanismos\n(≥1300 mm, β) y medir", fontsize=7.9)
    draw_diamond(ax, 131.5, cy_h1, 18.0, 9.0, "¿Ruta\ncompletada?", fontsize=7.9)

    draw_polyline(ax, [(fork_x, 46.25), (fork_x, cy_h1), (33.0, cy_h1)])
    draw_polyline(ax, [(59.5, cy_h1), (63.2, cy_h1)])
    draw_polyline(ax, [(82.8, cy_h1), (89.5, cy_h1)])
    draw_label(ax, 86.2, cy_h1, "SÍ")
    draw_polyline(ax, [(118.0, cy_h1), (122.7, cy_h1)])
    # NO en ¿Punto de medición? -> pasa por arriba directo a ¿Ruta completada?
    draw_polyline(ax, [(73.0, cy_h1 + 4.25), (73.0, 63.0), (131.5, 63.0), (131.5, cy_h1 + 4.25)])
    draw_label(ax, 102.0, 63.0, "NO")

    # --- Hilo 2: Telemetría y almacenamiento (cy = 45.2) ---
    cy_h2 = 45.2
    draw_thread_tag(ax, 33.0, 49.2, "Hilo de telemetría y almacenamiento")
    draw_rect(ax, 33.0, cy_h2 - 3.2, 33.0, 6.4, "Guardar registros\nen tarjeta microSD", fontsize=8.2)
    draw_rect(ax, 74.0, cy_h2 - 3.2, 38.0, 6.4, "Empaquetar y transmitir\ntrama LoRa (22 bytes)", fontsize=8.2)

    draw_polyline(ax, [(fork_x, cy_h2), (33.0, cy_h2)])
    draw_polyline(ax, [(66.0, cy_h2), (74.0, cy_h2)])

    # --- Hilo 3: Monitoreo de energía (LTC2944) (cy = 33.6 y 20.4) ---
    cy_h3a = 33.6
    cy_h3b = 20.4
    draw_thread_tag(ax, 33.0, 37.5, "Hilo de monitoreo de energía (LTC2944)")
    draw_rect(ax, 33.0, cy_h3a - 3.2, 24.5, 6.4, "Leer LTC2944\n(tensión y carga)", fontsize=8.1)
    draw_diamond(ax, 73.0, cy_h3a, 22.0, 8.6, "¿V ≤ 21.7 V?", fontsize=8.3)
    draw_rect(ax, 92.0, cy_h3a - 3.3, 46.0, 6.6, "Detener actuadores de inmediato y notificar\nalerta (recuperación en campo)", fontsize=7.9)

    draw_diamond(ax, 73.0, cy_h3b, 22.0, 8.4, "¿SoC ≤ 15 %?", fontsize=8.3)
    draw_rect(ax, 92.0, cy_h3b - 3.3, 46.0, 6.6, "Abortar, replegar mecanismos y\nretornar a cabecera inicial", fontsize=8.0)

    draw_polyline(ax, [(fork_x, 46.25), (fork_x, cy_h3a), (33.0, cy_h3a)])
    draw_polyline(ax, [(57.5, cy_h3a), (62.2, cy_h3a)])
    draw_polyline(ax, [(83.8, cy_h3a), (92.0, cy_h3a)])
    draw_label(ax, 87.9, cy_h3a, "SÍ")
    draw_polyline(ax, [(73.0, cy_h3a - 4.05), (73.0, cy_h3b + 3.95)])
    draw_label(ax, 76.2, 27.3, "NO")
    draw_polyline(ax, [(83.8, cy_h3b), (92.0, cy_h3b)])
    draw_label(ax, 87.9, cy_h3b, "SÍ")
    # NO en ¿SoC <= 15%? -> izquierda se une al tronco hacia Continuar (sin doble flecha)
    draw_polyline(ax, [(62.2, cy_h3b), (13.5, cy_h3b)], arrow_end=False)
    draw_label(ax, 42.0, cy_h3b, "NO")

    # ---- RIELES DE RETORNO (Continuar) Y SALIDA (Cierre) ----
    rail_cont = 144.5   # riel interno: retorno a Continuar
    rail_close = 149.5  # riel externo: paso a Fase (3) Cierre

    # Hilo 1: ¿Ruta completada? -> NO entra al riel Continuar (sin cruces)
    draw_polyline(ax, [(140.3, cy_h1), (rail_cont, cy_h1)], arrow_end=False)
    draw_label(ax, 142.3, cy_h1 + 2.0, "NO", fontsize=7.6)

    # Hilo 1: ¿Ruta completada? -> SÍ sale por abajo-derecha al riel Cierre (cruzando rail_cont)
    draw_polyline(
        ax,
        [(131.5, cy_h1 - 4.25), (131.5, 49.8), (rail_close, 49.8)],
        arrow_end=False,
        jumps=[(rail_cont, 49.8, "h")],
    )
    draw_label(ax, 136.8, 49.8, "SÍ", fontsize=7.8)

    # Hilo 2 -> entra al riel Continuar (sin cruces)
    draw_polyline(ax, [(112.0, cy_h2), (rail_cont, cy_h2)], arrow_end=False)

    # Riel Continuar baja hasta y = 14.0 y vuelve a Continuar
    draw_polyline(ax, [(rail_cont, cy_h1), (rail_cont, 14.0), (13.5, 14.0), (13.5, 25.0)])

    # Hilo 3a (V <= 21.7 V) -> cruza rail_cont hacia rail_close
    draw_polyline(
        ax,
        [(138.0, cy_h3a), (rail_close, cy_h3a)],
        arrow_end=False,
        jumps=[(rail_cont, cy_h3a, "h")],
    )
    # Hilo 3b (SoC <= 15 %) -> cruza rail_cont hacia rail_close
    draw_polyline(
        ax,
        [(138.0, cy_h3b), (rail_close, cy_h3b)],
        arrow_end=False,
        jumps=[(rail_cont, cy_h3b, "h")],
    )

    # ---- FILA 4: (3) Cierre ----
    y4 = 2.0
    h4 = 7.0
    cy4 = y4 + h4 / 2  # 5.5

    draw_rect(ax, 2.5, y4, 15.0, h4, "(3) Cierre")
    draw_rect(ax, 21.0, y4, 28.5, h4, "Detener actuadores y\nnotificar cierre (LoRa)", fontsize=8.1)
    draw_para(ax, 53.0, y4, 22.5, h4, "Apagar interruptor\nprincipal", fontsize=8.1)
    draw_para(ax, 79.0, y4, 23.0, h4, "Respaldar datos\nde microSD", fontsize=8.1)
    draw_para(ax, 105.5, y4, 29.5, h4, "Limpiar piranómetro\ny conectar cargador", fontsize=8.1)
    draw_oval(ax, 139.0, y4 + 0.25, 12.0, 6.5, "FIN")

    # Riel Cierre baja hasta y = 11.4, va a la izquierda y entra arriba de (3) Cierre
    draw_polyline(ax, [(rail_close, 49.8), (rail_close, 11.4), (10.0, 11.4), (10.0, y4 + h4)])

    # Conexiones horizontales de Fase (3) Cierre
    draw_polyline(ax, [(17.5, cy4), (21.0, cy4)])
    draw_polyline(ax, [(49.5, cy4), (53.7, cy4)])
    draw_polyline(ax, [(74.8, cy4), (79.7, cy4)])
    draw_polyline(ax, [(101.3, cy4), (106.2, cy4)])
    draw_polyline(ax, [(134.3, cy4), (139.0, cy4)])

    out_path = OUT_DIR / "FlujoOperaciones1.png"
    fig.savefig(out_path, dpi=250, bbox_inches="tight", pad_inches=0.14, facecolor=C_BG)
    plt.close(fig)
    print(f"Generado: {out_path}")


# ==============================================================================
# FIGURA 2: FlujoOperaciones2.png (Usuario directo — gestor / auditor remoto)
# ==============================================================================
def build_flujo_operaciones_2():
    fig, ax = plt.subplots(figsize=(14.4, 7.6), dpi=250)
    fig.patch.set_facecolor(C_BG)
    ax.set_facecolor(C_BG)
    ax.set_xlim(0, 150)
    ax.set_ylim(0, 76)
    ax.axis("off")

    # ---- FILA 1: Preparación e inicio remoto ----
    y1 = 65.5
    h1 = 7.2
    cy1 = y1 + h1 / 2  # 69.1

    draw_oval(ax, 2.5, y1 + 0.35, 13.0, 6.5, "INICIO")
    draw_para(ax, 21.5, y1, 36.0, h1, "Verificar enlace LoRa\n(canal 65, 915.125 MHz)")
    draw_para(ax, 63.5, y1, 35.0, h1, "Configurar periodicidad\nde telemetría")
    draw_para(ax, 104.5, y1, 35.0, h1, "Emitir comando de\ninicio vía LoRa")

    draw_polyline(ax, [(15.5, cy1), (22.2, cy1)])
    draw_polyline(ax, [(56.8, cy1), (64.2, cy1)])
    draw_polyline(ax, [(97.8, cy1), (105.2, cy1)])

    # ---- ZONA CENTRAL: Recepción y monitoreo de tramas ----
    draw_rect(ax, 2.5, 37.5, 24.5, 7.5, "Recepción de trama\nLoRa (22 bytes)")
    draw_rect(ax, 6.75, 22.0, 16.0, 6.0, "Continuar")

    # Conector Fila 1 -> Recepción de trama
    draw_polyline(ax, [(122.0, y1), (122.0, 60.5), (14.75, 60.5), (14.75, 45.0)])
    # Continuar -> Recepción de trama
    draw_polyline(ax, [(14.75, 28.0), (14.75, 37.5)])

    fork_x = 31.0
    draw_polyline(ax, [(27.0, 41.25), (fork_x, 41.25)], arrow_end=False)

    # Rama 1 (cy = 53.0): Variables climáticas
    cy_r1 = 53.0
    draw_rect(ax, 35.5, cy_r1 - 3.4, 32.0, 6.8, "Decodificar variables\nclimáticas")
    draw_rect(ax, 74.5, cy_r1 - 3.4, 31.0, 6.8, "Registrar datos\nde auditoría")

    draw_polyline(ax, [(fork_x, 41.25), (fork_x, cy_r1), (35.5, cy_r1)])
    draw_polyline(ax, [(67.5, cy_r1), (74.5, cy_r1)])

    # Rama 2 (cy = 40.5): Banderas de falla (byte 19) y parada remota
    cy_r2 = 40.5
    draw_rect(ax, 35.5, cy_r2 - 3.4, 32.0, 6.8, "Evaluar banderas\nde falla (byte 19)")
    draw_diamond(ax, 82.0, cy_r2, 20.0, 9.2, "¿Falla\ncrítica?", fontsize=8.3)
    draw_para(ax, 98.5, cy_r2 - 3.5, 34.0, 7.0, "Emitir parada remota\npor software (LoRa)", fontsize=8.3)

    draw_polyline(ax, [(fork_x, cy_r2), (35.5, cy_r2)])
    draw_polyline(ax, [(67.5, cy_r2), (72.2, cy_r2)])
    draw_polyline(ax, [(91.8, cy_r2), (99.2, cy_r2)])
    draw_label(ax, 95.3, cy_r2, "SÍ")

    # Rama 3 (cy = 26.8): GNSS, batería y estado operativo (byte 20)
    cy_r3 = 26.8
    draw_rect(ax, 35.5, cy_r3 - 3.5, 42.5, 7.0, "Decodificar posición GNSS,\nbatería y estado (byte 20)", fontsize=8.3)
    draw_diamond(ax, 96.5, cy_r3, 21.0, 9.2, "¿Cierre de\nruta?", fontsize=8.3)

    draw_polyline(ax, [(fork_x, 41.25), (fork_x, cy_r3), (35.5, cy_r3)])
    draw_polyline(ax, [(78.0, cy_r3), (86.2, cy_r3)])

    # ---- RIELES DE RETORNO (Continuar) Y SALIDA ----
    rail_cont = 138.0
    rail_stop = 144.5

    # Rama 1 -> riel Continuar
    draw_polyline(ax, [(105.5, cy_r1), (rail_cont, cy_r1)], arrow_end=False)
    # Rama 2 NO -> baja un poco y va al riel Continuar
    draw_polyline(ax, [(82.0, cy_r2 - 4.35), (82.0, 34.0), (rail_cont, 34.0)], arrow_end=False)
    draw_label(ax, 86.5, 34.0, "NO")
    # Rama 3 NO -> directo al riel Continuar
    draw_polyline(ax, [(106.8, cy_r3), (rail_cont, cy_r3)], arrow_end=False)
    draw_label(ax, 114.0, cy_r3, "NO")

    # Riel Continuar baja a y = 17.0 y vuelve a Continuar
    draw_polyline(ax, [(rail_cont, cy_r1), (rail_cont, 17.0), (14.75, 17.0), (14.75, 22.0)])

    # Rama 2 SÍ (Parada remota por software) -> cruza rail_cont hacia rail_stop -> FIN
    draw_polyline(
        ax,
        [(131.8, cy_r2), (rail_stop, cy_r2)],
        arrow_end=False,
        jumps=[(rail_cont, cy_r2, "h")],
    )

    # ---- FILA INFERIOR: Cierre analítico y FIN ----
    y4 = 2.5
    h4 = 7.2
    cy4 = y4 + h4 / 2  # 6.1

    draw_para(ax, 23.0, y4, 44.0, h4, "Calcular PR corregido\ny pérdidas por soiling")
    draw_para(ax, 74.0, y4, 40.0, h4, "Elaborar informe\nde auditoría")
    draw_oval(ax, 124.0, y4 + 0.35, 14.0, 6.5, "FIN")

    # Rama 3 SÍ (¿Cierre de ruta?) -> cruza y = 17.0 hacia Calcular PR
    draw_polyline(
        ax,
        [(96.5, cy_r3 - 4.35), (96.5, 13.0), (45.0, 13.0), (45.0, y4 + h4)],
        jumps=[(96.5, 17.0, "v")],
    )
    draw_label(ax, 96.5, 20.3, "SÍ")

    # Conexiones horizontales de fila inferior
    draw_polyline(ax, [(66.3, cy4), (74.7, cy4)])
    draw_polyline(ax, [(113.3, cy4), (124.0, cy4)])

    # Riel de parada remota -> entra por la derecha a FIN
    draw_polyline(ax, [(rail_stop, cy_r2), (rail_stop, cy4), (138.0, cy4)])

    out_path = OUT_DIR / "FlujoOperaciones2.png"
    fig.savefig(out_path, dpi=250, bbox_inches="tight", pad_inches=0.14, facecolor=C_BG)
    plt.close(fig)
    print(f"Generado: {out_path}")


if __name__ == "__main__":
    build_flujo_operaciones_1()
    build_flujo_operaciones_2()
