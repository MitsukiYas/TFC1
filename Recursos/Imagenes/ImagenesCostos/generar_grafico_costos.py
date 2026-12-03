"""Calcula subtotales exactos y genera DistribucionCostos.png para la Sección 8.1.

Estilo técnico sobrio y legible, consistente con el resto de gráficos de la tesis.
Moneda principal: PEN (S/), tipo de cambio referencial 2026: S/ 3.50 / USD.
"""

from pathlib import Path
import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

plt.rcParams["font.family"] = "sans-serif"
plt.rcParams["font.sans-serif"] = ["Arial", "Helvetica", "DejaVu Sans"]

OUT_DIR = Path(__file__).resolve().parent
TC = 3.50  # S/ por USD (referencia BCRP 2026)

# (descripcion, cant, precio_unit_pen, es_importado)
MECANICA = [
    ("Motorreductores CHP-42GP-775-02 (24 V, 67:1, encoder)", 2, 192.50, True),
    ("Servomotores digitales RDS3225 (25 kg·cm)", 2, 95.00, False),
    ("Motor paso a paso NEMA 34 (34HS31-6004S)", 1, 157.50, True),
    ("Reductor sin fin-corona NMRVS40 50:1 + cubo brida", 1, 315.00, True),
    ("Motor paso a paso NEMA 17 (17HS16-2004S1)", 1, 55.00, False),
    ("Perfiles aluminio V-Slot 2020 (7 m) y 2040 (1 m)", 1, 345.00, False),
    ("Ruedas Ø200 x 40 mm", 4, 65.00, True),
    ("Rodamientos y chumaceras (SKF, NTN, KFL08, MR/F)", 20, 18.00, False),
    ("Bujes GGB DP4 (4) y acoples MH2530-8-12 (2)", 1, 165.00, True),
    ("Resortes de torsión (LTL135T 03 / LTR135T 03)", 2, 42.00, True),
    ("Escuadras (53), placas L (8), pernería A2-70 y consumibles", 1, 340.00, False),
]

ELECTRONICA = [
    ("Raspberry Pi 4B (4 GB) + microSD 32 GB + bornera GPIO", 1, 560.00, False),
    ("Arduino Mega 2560 Pro embebido", 1, 140.00, False),
    ("Drivers paso a paso Leadshine DM542", 2, 190.00, False),
    ("Controladores puente H Pololu H2 36v11 CS", 2, 200.00, True),
    ("Batería Li-ion 7S3P 25.2 V 9 Ah (Samsung 30Q) + cargador", 1, 490.00, True),
    ("IMUs (BNO055 SEN0374, 2x MPU-6050) + BOB-12009 + NTC", 1, 145.00, True),
    ("Receptor GNSS SparkFun GPS-15210 (SAM-M8Q)", 1, 122.50, True),
    ("Transceptor LoRa E220-900T30D + antena SMA", 1, 65.00, False),
    ("Conversores USB a RS-485 Uvitron UV3383", 2, 120.00, True),
    ("Gabinetes Ensto IP65/IK08 (SPCP/SABP/DABP) + accesorios", 3, 150.00, True),
    ("Pulsador E-stop IP65/IK10 + interruptores de panel", 1, 95.00, False),
    ("ICs, MOSFETs, relé, borneras, conectores y cableado", 1, 430.00, True),
    ("Fabricación PCB potencia (FR4 4 capas, 2 oz, lote 5 und.)", 1, 157.50, True),
]

FABRICACION = [
    ("Materia prima metálica y polimérica (Al, AISI, SAE 660, POM-C)", 1, 420.00),
    ("Mecanizado CNC (torno, fresado y tallado fresa madre)", 1, 1850.00),
    ("Corte láser, plegado y soldadura estructural + escariado", 1, 780.00),
    ("Impresión 3D en ABS (6 modelos, subsistema orientación)", 1, 160.00),
    ("Mano de obra: ensamble, soldadura, calibración y pruebas (40 h)", 1, 1400.00),
]

INSTRUMENTACION = [
    ("Piranómetro ISO 9060 Clase A (ref. EKO MS-80)", 1, 2500.0 * TC),
    ("Anemómetro ultrasónico Modbus (ref. OTT Ventus)", 1, 3800.0 * TC),
    ("Sonda T/HR industrial (ref. Omega HX94B)", 1, 580.0 * TC),
]


def main():
    sub_mec = sum(q * p for _, q, p, _ in MECANICA)
    sub_ele = sum(q * p for _, q, p, _ in ELECTRONICA)
    sub_fab = sum(q * p for _, q, p in FABRICACION)
    imp_plat = sum(q * p for _, q, p, imp in MECANICA + ELECTRONICA if imp)
    flete_plat = round(0.15 * imp_plat, 2)
    directo_plat = sub_mec + sub_ele + sub_fab + flete_plat
    imprev_plat = round(0.10 * directo_plat, 2)
    total_plat = directo_plat + imprev_plat

    sub_inst = sum(q * p for _, q, p in INSTRUMENTACION)
    flete_inst = round(0.15 * sub_inst, 2)
    total_inst = sub_inst + flete_inst
    total_global = total_plat + total_inst

    print("=== RESUMEN DE COSTOS (PEN, TC = S/ 3.50 / USD) ===")
    print(f"Mecánica comercial:         S/ {sub_mec:9,.2f} ({100*sub_mec/total_plat:5.1f}% plat.)")
    print(f"Electrónica y control:      S/ {sub_ele:9,.2f} ({100*sub_ele/total_plat:5.1f}% plat.)")
    print(f"Fabricación y ensamble:     S/ {sub_fab:9,.2f} ({100*sub_fab/total_plat:5.1f}% plat.)")
    print(f"Flete/importación (15%):    S/ {flete_plat:9,.2f} ({100*flete_plat/total_plat:5.1f}% plat.) [base imp. S/ {imp_plat:,.2f}]")
    print(f"Subtotal directo plat.:     S/ {directo_plat:9,.2f}")
    print(f"Imprevistos (10%):          S/ {imprev_plat:9,.2f} ({100*imprev_plat/total_plat:5.1f}% plat.)")
    print(f"TOTAL PLATAFORMA BASE:      S/ {total_plat:9,.2f}  (~USD {total_plat/TC:,.0f})")
    print(f"Instrumentación Clase A:    S/ {sub_inst:9,.2f}")
    print(f"Flete/imp. instrum. (15%):  S/ {flete_inst:9,.2f}")
    print(f"TOTAL INSTRUMENTACIÓN:      S/ {total_inst:9,.2f}  (~USD {total_inst/TC:,.0f})")
    print(f"TOTAL SISTEMA INTEGRAL:     S/ {total_global:9,.2f}  (~USD {total_global/TC:,.0f})")

    # ---- Gráfico 1x2: Desglose plataforma base + Comparación vs estaciones fijas ----
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 4.1), dpi=250)
    fig.patch.set_facecolor("#FFFFFF")

    # Panel izquierdo: Desglose de la plataforma mecatrónica base
    rubros = [
        "Fabricación y\nensamble",
        "Electrónica,\nenergía y control",
        "Mecánica\ncomercial",
        "Imprevistos\n(10 %)",
        "Flete e\nimportación (15 %)",
    ]
    montos = [sub_fab, sub_ele, sub_mec, imprev_plat, flete_plat]
    pcts = [100 * m / total_plat for m in montos]
    y_pos = np.arange(len(rubros))
    colors1 = ["#1F4E79", "#2E75B6", "#5B9BD5", "#8FAADC", "#B4C6E7"]

    bars1 = ax1.barh(y_pos, montos, color=colors1, edgecolor="#1A1A1A", linewidth=0.7, height=0.62)
    ax1.set_yticks(y_pos)
    ax1.set_yticklabels(rubros, fontsize=8.5, color="#1A1A1A")
    ax1.invert_yaxis()
    ax1.set_xlabel("Costo estimado [S/]", fontsize=9, color="#1A1A1A")
    ax1.set_title(f"Desglose de la plataforma mecatrónica base\n(Total: S/ {total_plat:,.0f})", fontsize=9.5, fontweight="bold", color="#1A1A1A")
    ax1.set_xlim(0, max(montos) * 1.38)
    ax1.grid(axis="x", linestyle=":", alpha=0.6, color="#888888")
    ax1.set_axisbelow(True)
    for bar, m, p in zip(bars1, montos, pcts):
        ax1.text(m + 95, bar.get_y() + bar.get_height() / 2,
                 f"S/ {int(m + 0.5):,} ({p:.1f} %)", va="center", ha="left", fontsize=8.0, color="#1A1A1A")

    # Panel derecho: Comparación económica frente a estaciones fijas Clase A
    # Estación fija Clase A instalada (sensores + datalogger + mástil + obra civil): ~S/ 32,000 c/u
    est_fija = 32000.0
    escenarios = [
        "Plataforma\nmóvil base\n(sin sensores)",
        "Robot integral\n(1 juego\nClase A)",
        "2 estaciones\nfijas Clase A\n(referencia)",
        "3 estaciones\nfijas Clase A\n(referencia)",
    ]
    vals2 = [total_plat / 1e3, total_global / 1e3, 2 * est_fija / 1e3, 3 * est_fija / 1e3]
    x_pos = np.arange(len(escenarios))
    colors2 = ["#5B9BD5", "#1F4E79", "#A5A5A5", "#7F7F7F"]

    bars2 = ax2.bar(x_pos, vals2, color=colors2, edgecolor="#1A1A1A", linewidth=0.7, width=0.56)
    ax2.set_xticks(x_pos)
    ax2.set_xticklabels(escenarios, fontsize=8.0, color="#1A1A1A")
    ax2.set_ylabel("Inversión estimada [miles de S/]", fontsize=9, color="#1A1A1A")
    ax2.set_title("Comparación económica frente a red fija\n(estación fija Clase A ref.: ~S/ 32 mil)", fontsize=9.5, fontweight="bold", color="#1A1A1A")
    ax2.set_ylim(0, max(vals2) * 1.18)
    ax2.grid(axis="y", linestyle=":", alpha=0.6, color="#888888")
    ax2.set_axisbelow(True)
    for bar, v in zip(bars2, vals2):
        ax2.text(bar.get_x() + bar.get_width() / 2, v + 2.2,
                 f"S/ {v:.1f}k", va="bottom", ha="center", fontsize=8.2, fontweight="bold", color="#1A1A1A")

    plt.tight_layout(pad=1.3)
    out = OUT_DIR / "DistribucionCostos.png"
    fig.savefig(out, dpi=250, bbox_inches="tight", facecolor="#FFFFFF")
    plt.close(fig)
    print(f"\nGráfico generado: {out}")


if __name__ == "__main__":
    main()
