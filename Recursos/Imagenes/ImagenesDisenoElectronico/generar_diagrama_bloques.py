"""Genera DiagramaBloques_Final.png siguiendo el estilo limpio del usuario:
- Solo título del componente en cada bloque (sin subtítulos/descripciones)
- Sin texto sobre las flechas
- Cabezas de flecha únicamente tocando bordes de bloques o módulos (nunca contra otra línea)
- Todos los bloques diferenciados individualmente (sin '2x')
- Círculos A1, A2, B, C1, C2 externos apuntando con flecha roja a sus módulos
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Circle

plt.rcParams["font.family"] = "DejaVu Sans"

fig, ax = plt.subplots(figsize=(16.0, 12.6), dpi=300)
ax.set_xlim(0, 160)
ax.set_ylim(0, 126)
ax.axis("off")

C_PWR = "#C0392B"
C_SIG = "#1F4E79"
C_BG_GRP = "#F8FAFC"
C_BG_SUB = "#FFFFFF"
C_BG_HDR = "#D9E1F2"
C_BORDER = "#1E293B"
C_BOX_EDG = "#475569"
C_TXT = "#0F172A"


def group_box(x, y, w, h, title):
    rect = FancyBboxPatch(
        (x, y), w, h,
        boxstyle="round,pad=0,rounding_size=1.0",
        facecolor=C_BG_GRP, edgecolor=C_BORDER, linewidth=1.6, zorder=1
    )
    ax.add_patch(rect)
    hh = 4.0
    hdr = FancyBboxPatch(
        (x, y + h - hh), w, hh,
        boxstyle="round,pad=0,rounding_size=1.0",
        facecolor=C_BG_HDR, edgecolor=C_BORDER, linewidth=1.3, zorder=2
    )
    ax.add_patch(hdr)
    ax.text(
        x + 1.4, y + h - hh / 2, title,
        fontsize=9.2, fontweight="bold", color=C_TXT,
        va="center", ha="left", zorder=3
    )


def block(x, y, w, h, title, fc=C_BG_SUB, ec=C_BOX_EDG, lw=1.05, fontsize=7.2):
    # pad=0 garantiza que x, y, x+w, y+h sean exactamente los bordes visibles del bloque
    rect = FancyBboxPatch(
        (x, y), w, h,
        boxstyle="round,pad=0,rounding_size=0.55",
        facecolor=fc, edgecolor=ec, linewidth=lw, zorder=4
    )
    ax.add_patch(rect)
    ax.text(
        x + w / 2, y + h / 2, title,
        fontsize=fontsize, fontweight="bold", color=C_TXT,
        va="center", ha="center", linespacing=1.18, zorder=5
    )


def badge(x, y, label, color=C_PWR, r=1.55):
    c = Circle((x, y), radius=r, facecolor="#FFFFFF", edgecolor=color, linewidth=1.4, zorder=8)
    ax.add_patch(c)
    ax.text(x, y, label, fontsize=6.8, fontweight="bold", color=color, va="center", ha="center", zorder=9)


def line(pts, color=C_SIG, lw=1.15, ls="-"):
    """Polilínea sin puntas de flecha (para buses y ramificaciones)."""
    xs = [p[0] for p in pts]
    ys = [p[1] for p in pts]
    ax.plot(xs, ys, color=color, linewidth=lw, linestyle=ls, solid_capstyle="butt", zorder=6)


def dot(x, y, color=C_SIG, r=0.38):
    """Punto de empalme limpio en uniones T."""
    ax.add_patch(Circle((x, y), radius=r, facecolor=color, edgecolor="none", zorder=7))


def arrow(pts, color=C_SIG, lw=1.15, start_arrow=False, end_arrow=True, ls="-"):
    """Dibuja polilínea ortogonal con puntas SOLO en los extremos indicados (siempre sobre un bloque o círculo)."""
    if len(pts) == 2:
        style = "<|-|>" if (start_arrow and end_arrow) else ("-|>" if end_arrow else ("<|-" if start_arrow else "-"))
        ax.annotate(
            "", xy=pts[1], xytext=pts[0],
            arrowprops=dict(arrowstyle=style, color=color, lw=lw, ls=ls, mutation_scale=9.5, shrinkA=0, shrinkB=0),
            zorder=7
        )
    else:
        if len(pts) > 3:
            line(pts[1:-1], color=color, lw=lw, ls=ls)
        if start_arrow:
            ax.annotate(
                "", xy=pts[0], xytext=pts[1],
                arrowprops=dict(arrowstyle="-|>", color=color, lw=lw, ls=ls, mutation_scale=9.5, shrinkA=0, shrinkB=0),
                zorder=7
            )
        else:
            line([pts[0], pts[1]], color=color, lw=lw, ls=ls)
        if end_arrow:
            ax.annotate(
                "", xy=pts[-1], xytext=pts[-2],
                arrowprops=dict(arrowstyle="-|>", color=color, lw=lw, ls=ls, mutation_scale=9.5, shrinkA=0, shrinkB=0),
                zorder=7
            )
        else:
            line([pts[-2], pts[-1]], color=color, lw=lw, ls=ls)


# ==============================================================================
# 1. MÓDULO DE ENERGÍA (PLACA DE POTENCIA)  [x: 2..67, y: 86..124]
# ==============================================================================
group_box(2, 86, 65, 38, "Módulo de Energía")

# Fila superior: Batería -> Prot. entrada -> Monitor LTC2944 -> Parada Emergencia
block(3.8, 112.5, 13.0, 5.8, "Batería Li-ion\n7S3P (BMS)", fc="#FEF2F2", ec=C_PWR)
block(19.0, 112.5, 13.8, 5.8, "Fusible y prot.\nde polaridad")
block(35.0, 112.5, 14.0, 5.8, "Monitor de batería\n(LTC2944)")
block(51.8, 112.5, 13.4, 5.8, "Parada de\nemergencia", fc="#FEF2F2", ec=C_PWR)

arrow([(16.8, 115.4), (19.0, 115.4)], color=C_PWR)
arrow([(32.8, 115.4), (35.0, 115.4)], color=C_PWR)
arrow([(49.0, 115.4), (51.8, 115.4)], color=C_PWR)

# Fila media: Limitador + Filtro pi (izq), Cargador Externo (centro), Relé NC + Arranque (der)
block(10.0, 100.5, 16.5, 5.6, "Limitador y\nfiltro π")
block(32.0, 100.5, 14.8, 5.6, "Cargador\nexterno", fc="#FFF7ED", ec="#B45309")
block(51.8, 100.5, 13.4, 5.6, "Relé NC y\narranque suave")

# De Parada de Emergencia -> Relé NC (recto) y -> Limitador (por y=109.4 sin cruces)
arrow([(58.5, 112.5), (58.5, 106.1)], color=C_PWR)
dot(58.5, 109.4, C_PWR)
arrow([(58.5, 109.4), (18.25, 109.4), (18.25, 106.1)], color=C_PWR)

# De Cargador Externo -> nodo entre LTC2944 y Parada (empalme limpio en x=50.4, SIN punta chocando la línea)
line([(39.4, 106.1), (39.4, 107.8), (50.4, 107.8), (50.4, 115.4)], color=C_PWR)
dot(50.4, 115.4, C_PWR)
# De Cargador Externo -> Relé NC (activa bobina)
arrow([(46.8, 103.3), (51.8, 103.3)], color=C_PWR, ls="--")

# Fila inferior: Fuente Meteo, Convertidor 5.0 V, Regulador 3.3 V, Convertidor 6.5 V
block(3.8, 88.2, 14.2, 5.6, "Fuente\nmeteorológica")
block(19.8, 88.2, 13.4, 5.6, "Convertidor\n5.0 V")
block(35.2, 88.2, 13.8, 5.6, "Regulador\n3.3 V")
block(51.8, 88.2, 13.4, 5.6, "Convertidor\n6.5 V")

# Limitador -> Fuente Meteo y Convertidor 5.0 V (empalme T limpio sin puntas en líneas)
line([(18.25, 100.5), (18.25, 96.8)], color=C_PWR)
dot(18.25, 96.8, C_PWR)
arrow([(18.25, 96.8), (10.9, 96.8), (10.9, 93.8)], color=C_PWR)
arrow([(18.25, 96.8), (26.5, 96.8), (26.5, 93.8)], color=C_PWR)

# Convertidor 5.0 V -> Regulador 3.3 V
arrow([(33.2, 91.0), (35.2, 91.0)], color=C_PWR)

# Relé NC y arranque suave -> Convertidor 6.5 V y salida A1
arrow([(58.5, 100.5), (58.5, 93.8)], color=C_PWR)
dot(58.5, 97.2, C_PWR)
arrow([(58.5, 97.2), (68.35, 97.2)], color=C_PWR)
badge(69.9, 97.2, "A1", C_PWR)

# Salidas inferiores de Energía hacia sus círculos B, C1, C2, A2
arrow([(10.9, 88.2), (10.9, 83.65)], color=C_PWR)
badge(10.9, 82.1, "B", C_PWR)
arrow([(26.5, 88.2), (26.5, 83.65)], color=C_PWR)
badge(26.5, 82.1, "C1", C_PWR)
arrow([(42.1, 88.2), (42.1, 83.65)], color=C_PWR)
badge(42.1, 82.1, "C2", C_PWR)
arrow([(58.5, 88.2), (58.5, 83.65)], color=C_PWR)
badge(58.5, 82.1, "A2", C_PWR)


# ==============================================================================
# 2. MÓDULO DE ACTUADORES Y POTENCIA  [x: 75..158, y: 86..124]
#    6 actuadores individuales claramente diferenciados
# ==============================================================================
group_box(75, 86, 83, 38, "Módulo de Actuadores y Controladores de Potencia")

# Badges receptores de Actuadores en el borde inferior-izquierdo (espacio totalmente libre):
badge(77.5, 82.1, "A1", C_PWR)
arrow([(77.5, 83.65), (77.5, 86.0)], color=C_PWR)
badge(82.0, 82.1, "A2", C_PWR)
arrow([(82.0, 83.65), (82.0, 86.0)], color=C_PWR)

# 4 columnas superiores: Orientación (M1), Elevación (M2), Tracción Izq. (M5), Tracción Der. (M6)
w_act = 18.4
xs_act = [76.8, 97.1, 117.4, 137.7]

block(xs_act[0], 112.5, w_act, 5.8, "Motor paso a paso\nde orientación (M1)")
block(xs_act[0], 101.8, w_act, 5.8, "Driver DM542\n(orientación)", fc="#EFF6FF", ec=C_SIG)
arrow([(xs_act[0] + w_act / 2, 107.6), (xs_act[0] + w_act / 2, 112.5)], color=C_PWR)

block(xs_act[1], 112.5, w_act, 5.8, "Motor paso a paso\nde elevación (M2)")
block(xs_act[1], 101.8, w_act, 5.8, "Driver DM542\n(elevación)", fc="#EFF6FF", ec=C_SIG)
arrow([(xs_act[1] + w_act / 2, 107.6), (xs_act[1] + w_act / 2, 112.5)], color=C_PWR)

block(xs_act[2], 112.5, w_act, 5.8, "Motorreductor DC\ntracción izq. (M5)")
block(xs_act[2], 101.8, w_act, 5.8, "Puente H Pololu\n(tracción izq.)", fc="#EFF6FF", ec=C_SIG)
arrow([(xs_act[2] + w_act / 2, 107.6), (xs_act[2] + w_act / 2, 112.5)], color=C_PWR)

block(xs_act[3], 112.5, w_act, 5.8, "Motorreductor DC\ntracción der. (M6)")
block(xs_act[3], 101.8, w_act, 5.8, "Puente H Pololu\n(tracción der.)", fc="#EFF6FF", ec=C_SIG)
arrow([(xs_act[3] + w_act / 2, 107.6), (xs_act[3] + w_act / 2, 112.5)], color=C_PWR)

# Fila inferior de Actuadores: 2 servomotores individuales de dirección Ackermann (M3, M4)
block(117.4, 88.2, w_act, 5.8, "Servomotor dirección\nrueda frontal izq. (M3)", fc="#EFF6FF", ec=C_SIG)
block(137.7, 88.2, w_act, 5.8, "Servomotor dirección\nrueda frontal der. (M4)", fc="#EFF6FF", ec=C_SIG)


# ==============================================================================
# 3. MÓDULO DE SENSORES DEL SISTEMA  [x: 2..36, y: 12..76]
#    6 sensores individuales diferenciados (sin '2x') + traslador I2C
# ==============================================================================
group_box(2, 12, 34, 64, "Módulo de Sensores del Sistema")

# Badges C1 y C2 externos encima de Sensores (bien separados de B y C1 de Energía)
badge(16.5, 79.8, "C1", C_PWR)
arrow([(16.5, 78.25), (16.5, 76.0)], color=C_PWR)
badge(21.2, 79.8, "C2", C_PWR)
arrow([(21.2, 78.25), (21.2, 76.0)], color=C_PWR)

block(4.0, 64.4, 29.8, 5.6, "IMU de chasis (BNO055)")
block(4.0, 56.8, 16.5, 5.4, "IMU de orientación\n(MPU-6050)")
block(4.0, 49.4, 16.5, 5.4, "IMU de elevación\n(MPU-6050)")
block(24.0, 51.8, 9.8, 8.2, "Traslador\nde nivel\nI²C")

# Conexiones internas de MPU-6050 -> Traslador I2C (espacio limpio, puntas solo en bloques)
arrow([(20.5, 59.5), (22.25, 59.5), (22.25, 57.6), (24.0, 57.6)], color=C_SIG, start_arrow=True, end_arrow=True)
arrow([(20.5, 52.1), (22.25, 52.1), (22.25, 54.2), (24.0, 54.2)], color=C_SIG, start_arrow=True, end_arrow=True)

block(4.0, 40.4, 29.8, 5.6, "Encoder Hall rueda trasera izq.")
block(4.0, 32.8, 29.8, 5.6, "Encoder Hall rueda trasera der.")
block(4.0, 25.2, 29.8, 5.6, "Termistor NTC (chasis)")
block(4.0, 14.6, 29.8, 7.2, "Señales de monitoreo\n(LTC2944 y Puentes H)")


# ==============================================================================
# 4. MÓDULO DE PROCESAMIENTO Y CONTROL  [x: 43..107, y: 12..76]
# ==============================================================================
group_box(43, 12, 64, 64, "Módulo de Procesamiento y Control")

# Badge C1 externo encima de Procesamiento y Control apuntando hacia abajo al módulo
badge(51.5, 79.8, "C1", C_PWR)
arrow([(51.5, 78.25), (51.5, 76.0)], color=C_PWR)

# MCU (Arduino Mega 2560 Pro)
mcu_box = FancyBboxPatch(
    (45.2, 44.5), 59.6, 25.0,
    boxstyle="round,pad=0,rounding_size=0.8",
    facecolor="#FFFFFF", edgecolor=C_SIG, linewidth=1.2, linestyle="--", zorder=2
)
ax.add_patch(mcu_box)
ax.text(46.6, 67.6, "MCU — Arduino Mega 2560 Pro", fontsize=7.8, fontweight="bold", color=C_SIG, va="center", ha="left", zorder=3)

block(46.8, 57.6, 16.4, 6.8, "Bus I²C")
block(46.8, 46.8, 16.4, 7.6, "Interrupciones\next. y ADC")
block(65.4, 57.6, 16.8, 6.8, "GPIOs de\nseguridad")
block(65.4, 46.8, 16.8, 7.6, "Puerto USB\n(Serial 0)")
block(84.4, 46.8, 18.6, 17.6, "Temporizadores\ny salidas PWM", fc="#F1F5F9")

# SBC (Raspberry Pi 4B)
sbc_box = FancyBboxPatch(
    (45.2, 14.2), 59.6, 26.5,
    boxstyle="round,pad=0,rounding_size=0.8",
    facecolor="#FFFFFF", edgecolor=C_SIG, linewidth=1.2, linestyle="--", zorder=2
)
ax.add_patch(sbc_box)
ax.text(46.6, 38.8, "SBC — Raspberry Pi 4B", fontsize=7.8, fontweight="bold", color=C_SIG, va="center", ha="left", zorder=3)

block(46.8, 16.4, 16.6, 19.2, "Control de\nnavegación y\nmemoria microSD", fc="#F1F5F9")
block(65.4, 28.4, 16.8, 7.2, "Puerto USB 1")
block(65.4, 16.4, 16.8, 9.2, "Gestión de\ntelemetría")

block(84.4, 30.6, 18.6, 5.4, "Puertos USB 2 y 3")
block(84.4, 23.4, 18.6, 5.4, "UART3 y GPIOs")
block(84.4, 16.2, 18.6, 5.4, "UART5")

# Enlace USB interno MCU <-> SBC (recto vertical, cabezas exactas en los bordes de los bloques)
arrow([(73.8, 46.8), (73.8, 35.6)], color=C_SIG, start_arrow=True, end_arrow=True)


# ==============================================================================
# 5. MÓDULO DE SENSORES METEOROLÓGICOS  [x: 115..158, y: 46..76]
# ==============================================================================
group_box(115, 46, 43, 30, "Módulo de Sensores Meteorológicos")

# Badge B externo apuntando con flecha roja hacia abajo al borde superior del módulo
badge(152.5, 79.8, "B", C_PWR)
arrow([(152.5, 78.25), (152.5, 76.0)], color=C_PWR)

block(117.0, 62.6, 15.2, 6.2, "Conversor\nUSB–RS-485 #1")
block(136.2, 62.6, 19.6, 6.2, "Piranómetro")
arrow([(132.2, 65.7), (136.2, 65.7)], color=C_SIG, start_arrow=True, end_arrow=True)

block(117.0, 51.0, 15.2, 6.2, "Conversor\nUSB–RS-485 #2")
block(136.2, 54.6, 19.6, 5.6, "Anemómetro")
block(136.2, 47.6, 19.6, 5.6, "Sonda de temp.\ny humedad")

# Bus RS-485 #2 -> Anemómetro y Sonda (empalme T limpio en x=134.2, puntas SOLO en bloques)
arrow([(134.2, 54.1), (132.2, 54.1)], color=C_SIG, start_arrow=False, end_arrow=True)
line([(134.2, 50.4), (134.2, 57.4)], color=C_SIG)
dot(134.2, 54.1, C_SIG)
arrow([(134.2, 57.4), (136.2, 57.4)], color=C_SIG)
arrow([(134.2, 50.4), (136.2, 50.4)], color=C_SIG)


# ==============================================================================
# 6. MÓDULO DE COMUNICACIÓN Y GNSS  [x: 115..158, y: 12..40]
# ==============================================================================
group_box(115, 12, 43, 28, "Módulo de Comunicación y GNSS")

# Badges C1 y C2 externos encima del módulo apuntando hacia abajo con flecha roja
badge(146.8, 43.2, "C1", C_PWR)
arrow([(146.8, 41.65), (146.8, 40.0)], color=C_PWR)
badge(152.5, 43.2, "C2", C_PWR)
arrow([(152.5, 41.65), (152.5, 40.0)], color=C_PWR)

block(117.0, 25.8, 38.8, 6.6, "Transceptor LoRa (E220-900T30D)")
block(117.0, 15.2, 38.8, 6.6, "Receptor GNSS (SAM-M8Q)")


# ==============================================================================
# CONEXIONES INTER-MÓDULO DE SEÑALES (SIN TEXTO, SIN CRUCES, PUNTAS SOLO EN BLOQUES)
# ==============================================================================

# --- A) Sensores del Sistema -> MCU (corredor x = 37.2 .. 41.8) ---
# 1) Bus I2C bidireccional: BNO055 (y=67.2) y Traslador I2C (y=55.9) <-> Bus I2C MCU (y=61.0)
line([(38.8, 67.2), (38.8, 55.9)], color=C_SIG)
dot(38.8, 61.0, C_SIG)
arrow([(38.8, 67.2), (33.8, 67.2)], color=C_SIG)   # punta en BNO055
arrow([(38.8, 55.9), (33.8, 55.9)], color=C_SIG)   # punta en Traslador I2C
arrow([(38.8, 61.0), (46.8, 61.0)], color=C_SIG)   # punta en Bus I2C MCU

# 2) Dos Encoders Hall -> Interrupciones ext. y ADC (empalme T limpio en x=37.4)
line([(33.8, 43.2), (37.4, 43.2), (37.4, 35.6), (33.8, 35.6)], color=C_SIG)
dot(37.4, 43.2, C_SIG)
arrow([(37.4, 43.2), (37.4, 52.6), (46.8, 52.6)], color=C_SIG)

# 3) Termistor NTC -> Interrupciones ext. y ADC
arrow([(33.8, 28.0), (39.4, 28.0), (39.4, 50.6), (46.8, 50.6)], color=C_SIG)

# 4) Señales de monitoreo (LTC2944 / Puentes H) -> MCU (ADC / GPIOs)
arrow([(33.8, 18.2), (41.2, 18.2), (41.2, 48.6), (46.8, 48.6)], color=C_SIG)


# --- B) MCU (Temporizadores y salidas PWM, x=84.4..103.0) -> Actuadores (corredor y=78..84) ---
# Orden topológico perfecto (x creciente -> y decreciente): 0 CRUCES!
# 1) Salida x=86.0 -> Bus paso a paso (y=83.8) -> DM542 (M1 en x=86.0, M2 en x=106.3)
line([(86.0, 64.4), (86.0, 83.8)], color=C_SIG)
dot(86.0, 83.8, C_SIG)
arrow([(86.0, 83.8), (86.0, 101.8)], color=C_SIG)                    # punta en DM542 M1
arrow([(86.0, 83.8), (106.3, 83.8), (106.3, 101.8)], color=C_SIG)    # punta en DM542 M2

# 2) Salida x=93.5 -> Bus tracción DC (y=81.4 -> sube por pasillo x=116.2 entre M2 y Servos -> y=97.6)
#    -> Puente H izq. (x=126.6) y Puente H der. (x=146.9)
arrow([(93.5, 81.4), (93.5, 64.4)], color=C_SIG)  # punta bidireccional en MCU (realimentación CS/FLT)
line([(93.5, 81.4), (116.2, 81.4), (116.2, 97.6), (146.9, 97.6)], color=C_SIG)
dot(126.6, 97.6, C_SIG)
arrow([(126.6, 97.6), (126.6, 101.8)], color=C_SIG)  # punta en Puente H izq.
arrow([(146.9, 97.6), (146.9, 101.8)], color=C_SIG)  # punta en Puente H der.

# 3) Salida x=100.2 -> Bus dirección Ackermann (y=79.0) -> Servo izq. (x=126.6) y Servo der. (x=146.9)
line([(100.2, 64.4), (100.2, 79.0), (146.9, 79.0)], color=C_SIG)
dot(126.6, 79.0, C_SIG)
arrow([(126.6, 79.0), (126.6, 88.2)], color=C_SIG)   # punta en Servo izq.
arrow([(146.9, 79.0), (146.9, 88.2)], color=C_SIG)   # punta en Servo der.


# --- C) SBC (x=103.0) -> Sensores Meteorológicos y Comunicación/GNSS (CERO CRUCES) ---
# 1) Puertos USB 2 y 3 (y=33.3) <-> Conversor RS-485 #1 (y=65.7) y #2 (y=54.1)
arrow([(111.0, 33.3), (103.0, 33.3)], color=C_SIG)   # punta en Puertos USB 2 y 3
line([(111.0, 33.3), (111.0, 65.7)], color=C_SIG)
dot(111.0, 54.1, C_SIG)
arrow([(111.0, 65.7), (117.0, 65.7)], color=C_SIG)   # punta en USB-RS-485 #1
arrow([(111.0, 54.1), (117.0, 54.1)], color=C_SIG)   # punta en USB-RS-485 #2

# 2) UART3 y GPIOs (y=26.1) <-> Transceptor LoRa (y=29.1)
arrow([(103.0, 26.1), (111.0, 26.1), (111.0, 29.1), (117.0, 29.1)], color=C_SIG, start_arrow=True, end_arrow=True)

# 3) UART5 (y=18.9) <- Receptor GNSS (y=18.5) (alineamos a y=18.5)
arrow([(117.0, 18.5), (103.0, 18.5)], color=C_SIG, start_arrow=False, end_arrow=True)


# ==============================================================================
# LEYENDA INFERIOR  [x: 2..158, y: 1.5..9.2]
# ==============================================================================
leg = FancyBboxPatch(
    (2, 1.5), 156, 7.7,
    boxstyle="round,pad=0,rounding_size=0.8",
    facecolor="#F8FAFC", edgecolor="#94A3B8", linewidth=1.0, zorder=1
)
ax.add_patch(leg)
ax.text(4.2, 7.1, "Leyenda:", fontsize=7.8, fontweight="bold", color=C_TXT, va="center")

arrow([(4.2, 4.0), (12.2, 4.0)], color=C_PWR, lw=1.4)
ax.text(13.2, 4.0, "Líneas de potencia / alimentación", fontsize=7.0, color=C_PWR, fontweight="bold", va="center")

arrow([(42.0, 4.0), (50.0, 4.0)], color=C_SIG, lw=1.4, start_arrow=True, end_arrow=True)
ax.text(51.0, 4.0, "Señales de control, sensado y comunicaciones", fontsize=7.0, color=C_SIG, fontweight="bold", va="center")

badge(92.0, 7.1, "A1", C_PWR, r=1.35)
ax.text(94.1, 7.1, "Barra actuadores (21–29.4 V)", fontsize=6.7, color=C_TXT, va="center")
badge(124.5, 7.1, "A2", C_PWR, r=1.35)
ax.text(126.6, 7.1, "Servomotores (6.5 V)", fontsize=6.7, color=C_TXT, va="center")

badge(92.0, 4.0, "B", C_PWR, r=1.35)
ax.text(94.1, 4.0, "Fuente meteorológica (3.3–29.4 V)", fontsize=6.7, color=C_TXT, va="center")
badge(124.5, 4.0, "C1", C_PWR, r=1.35)
ax.text(126.6, 4.0, "Lógica 5.0 V", fontsize=6.7, color=C_TXT, va="center")
badge(141.5, 4.0, "C2", C_PWR, r=1.35)
ax.text(143.6, 4.0, "Lógica 3.3 V", fontsize=6.7, color=C_TXT, va="center")

from pathlib import Path
out_dir = Path(__file__).resolve().parent
out_png = out_dir / "DiagramaBloques_Final.png"
out_svg = out_dir / "DiagramaBloques_Final.svg"
plt.tight_layout(pad=0.2)
plt.savefig(out_png, dpi=300, bbox_inches="tight", facecolor="white")
plt.savefig(out_svg, bbox_inches="tight", facecolor="white")
print("Saved:", out_png)
print("Saved:", out_svg)
