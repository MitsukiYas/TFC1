"""Genera GeometriaPurePursuit.png para la Sección 7.4.3 (704_subsistema_navegacion_autonoma.tex).

Diagrama geométrico monocromático y minimalista uniforme con el estilo técnico
de la tesis: modelo cinemático de bicicleta (Le, δ, CIR, R), marco local del
vehículo, arco circular hacia el punto objetivo (x_g, y_g), cuerda l_d, ángulo α
y error lateral proyectado e_{ld}.
"""

from pathlib import Path
import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Arc, Circle

plt.rcParams["font.family"] = "sans-serif"
plt.rcParams["font.sans-serif"] = ["Arial", "Helvetica", "DejaVu Sans"]
plt.rcParams["mathtext.fontset"] = "dejavusans"

OUT_DIR = Path(__file__).resolve().parent

C_MAIN = "#1A1A1A"
C_MUTED = "#555555"
C_LIGHT = "#888888"
C_BG = "#FFFFFF"


def rot_rect(ax, cx, cy, w, h, angle_rad, fc="#E8E8E8", ec=C_MAIN, lw=1.4, zorder=6):
    c, s = np.cos(angle_rad), np.sin(angle_rad)
    corners = np.array([[-w / 2, -h / 2], [w / 2, -h / 2], [w / 2, h / 2], [-w / 2, h / 2], [-w / 2, -h / 2]])
    R = np.array([[c, -s], [s, c]])
    pts = corners @ R.T + np.array([cx, cy])
    ax.fill(pts[:, 0], pts[:, 1], facecolor=fc, edgecolor=ec, linewidth=lw, zorder=zorder)


def build_geometria_pure_pursuit():
    fig, ax = plt.subplots(figsize=(9.6, 6.4), dpi=250)
    fig.patch.set_facecolor(C_BG)
    ax.set_facecolor(C_BG)

    # Marco global (E, N) con eje posterior en Pr y rumbo psi
    Pr = np.array([2.5, 1.55])
    psi = np.deg2rad(18.0)
    Le = 2.0
    alpha = np.deg2rad(28.0)
    ld = 4.65

    # Radio de giro R = ld / (2 sin(alpha))
    R = ld / (2.0 * np.sin(alpha))
    delta = np.arctan(Le / R)

    ux = np.array([np.cos(psi), np.sin(psi)])
    uy = np.array([-np.sin(psi), np.cos(psi)])

    Pf = Pr + Le * ux
    CIR = Pr + R * uy
    Pg = Pr + ld * (np.cos(alpha) * ux + np.sin(alpha) * uy)
    xg_loc = ld * np.cos(alpha)
    P_proj = Pr + xg_loc * ux

    # ---- Ejes globales ENU ----
    ax.annotate("", xy=(1.65, 0.55), xytext=(0.45, 0.55),
                arrowprops=dict(arrowstyle="-|>", color=C_MUTED, lw=1.1, mutation_scale=10))
    ax.annotate("", xy=(0.45, 1.75), xytext=(0.45, 0.55),
                arrowprops=dict(arrowstyle="-|>", color=C_MUTED, lw=1.1, mutation_scale=10))
    ax.text(1.75, 0.55, r"$x$ (Este)", fontsize=8.5, color=C_MUTED, va="center", ha="left")
    ax.text(0.45, 1.85, r"$y$ (Norte)", fontsize=8.5, color=C_MUTED, va="bottom", ha="center")

    # ---- Ruta de referencia (pasa por Pg con offset lateral respecto al vehículo) ----
    s_vals = np.linspace(-2.6, 1.9, 120)
    p_dir = np.array([np.cos(np.deg2rad(32.0)), np.sin(np.deg2rad(32.0))])
    p_nrm = np.array([-p_dir[1], p_dir[0]])
    path_pts = Pg[None, :] + s_vals[:, None] * p_dir[None, :] + 0.08 * (s_vals[:, None] ** 2) * p_nrm[None, :]
    ax.plot(path_pts[:, 0], path_pts[:, 1], color=C_MAIN, lw=1.8, ls="-", zorder=2)
    ax.text(path_pts[-5, 0] + 0.12, path_pts[-5, 1] - 0.15, "Ruta de referencia\n(waypoints)",
            fontsize=8.5, color=C_MAIN, ha="left", va="top")

    # ---- Arco circular seguido por el eje posterior desde Pr hasta Pg ----
    ang_r = np.arctan2(Pr[1] - CIR[1], Pr[0] - CIR[0])
    ang_g = np.arctan2(Pg[1] - CIR[1], Pg[0] - CIR[0])
    ths = np.linspace(ang_r, ang_g, 100)
    ax.plot(CIR[0] + R * np.cos(ths), CIR[1] + R * np.sin(ths), color=C_MAIN, lw=1.4, ls="--", zorder=3)
    th_lbl = ang_r + 0.72 * (ang_g - ang_r)
    ax.text(CIR[0] + (R + 0.28) * np.cos(th_lbl), CIR[1] + (R + 0.28) * np.sin(th_lbl),
            "Arco de\nseguimiento", fontsize=7.9, style="italic", color=C_MUTED, ha="left", va="top",
            bbox=dict(facecolor=C_BG, edgecolor="none", pad=0.6), zorder=7)

    # ---- Radios R desde CIR hacia Pr, Pf y Pg ----
    ax.plot([CIR[0], Pr[0]], [CIR[1], Pr[1]], color=C_LIGHT, lw=1.1, ls=":", zorder=2)
    ax.plot([CIR[0], Pg[0]], [CIR[1], Pg[1]], color=C_LIGHT, lw=1.1, ls=":", zorder=2)
    ax.plot([CIR[0], Pf[0]], [CIR[1], Pf[1]], color=C_LIGHT, lw=0.95, ls=":", zorder=2)

    mid_R = 0.52 * CIR + 0.48 * Pr
    ax.text(mid_R[0] - 0.22, mid_R[1], r"$R$", fontsize=9.8, color=C_MAIN, ha="right", va="center")

    # Ángulo 2*alpha en CIR
    ax.add_patch(Arc(CIR, 1.75, 1.75, angle=0, theta1=np.rad2deg(ang_r), theta2=np.rad2deg(ang_g),
                     color=C_MUTED, lw=1.1, zorder=4))
    ang_mid_cir = (ang_r + ang_g) / 2
    ax.text(CIR[0] + 1.22 * np.cos(ang_mid_cir), CIR[1] + 1.22 * np.sin(ang_mid_cir),
            r"$2\alpha$", fontsize=8.8, color=C_MUTED, ha="center", va="center")

    # ---- Circunferencia de anticipación l_d (parcial) ----
    th_ld = np.linspace(psi - 0.16, psi + alpha + 0.28, 80)
    ax.plot(Pr[0] + ld * np.cos(th_ld), Pr[1] + ld * np.sin(th_ld), color=C_LIGHT, lw=0.9, ls="-.", zorder=1)

    # ---- Eje local de avance (x_loc) ----
    P_ext = Pr + (xg_loc + 0.85) * ux
    ax.annotate("", xy=tuple(P_ext), xytext=tuple(Pr),
                arrowprops=dict(arrowstyle="-|>", color=C_MUTED, lw=1.1, ls="--", mutation_scale=9.5), zorder=3)
    ax.text(P_ext[0] + 0.12, P_ext[1] - 0.04, r"$x^{\mathrm{loc}}$", fontsize=8.8, color=C_MUTED, ha="left", va="center")

    # Referencia horizontal para psi (con arco compacto)
    ax.plot([Pr[0], Pr[0] + 1.35], [Pr[1], Pr[1]], color=C_LIGHT, lw=0.95, ls=":", zorder=2)
    ax.add_patch(Arc(Pr, 1.85, 1.85, angle=0, theta1=0, theta2=np.rad2deg(psi), color=C_MUTED, lw=1.05, zorder=4))
    ax.text(Pr[0] + 1.18 * np.cos(psi / 2), Pr[1] + 1.18 * np.sin(psi / 2) - 0.04, r"$\hat{\psi}_k$",
            fontsize=8.8, color=C_MAIN, ha="center", va="center")

    # Cuerda l_d (Pr -> Pg)
    ax.annotate("", xy=tuple(Pg), xytext=tuple(Pr),
                arrowprops=dict(arrowstyle="-|>", color=C_MAIN, lw=1.45, mutation_scale=11, shrinkA=0, shrinkB=4), zorder=5)
    mid_ld = 0.50 * Pr + 0.50 * Pg
    ax.text(mid_ld[0] - 0.28, mid_ld[1] + 0.18, r"$l_d$", fontsize=10.0, color=C_MAIN, ha="center", va="center",
            bbox=dict(facecolor=C_BG, edgecolor="none", pad=0.5), zorder=7)

    # Ángulo alpha entre ux y Pr->Pg
    ax.add_patch(Arc(Pr, 2.55, 2.55, angle=0, theta1=np.rad2deg(psi), theta2=np.rad2deg(psi + alpha),
                     color=C_MAIN, lw=1.15, zorder=4))
    ax.text(Pr[0] + 1.56 * np.cos(psi + alpha * 0.62), Pr[1] + 1.56 * np.sin(psi + alpha * 0.62),
            r"$\alpha$", fontsize=9.4, color=C_MAIN, ha="center", va="center",
            bbox=dict(facecolor=C_BG, edgecolor="none", pad=0.4), zorder=7)

    # Error lateral proyectado e_{ld} = y_g^{loc}
    ax.plot([P_proj[0], Pg[0]], [P_proj[1], Pg[1]], color=C_MUTED, lw=1.2, ls="--", zorder=4)
    sq = 0.22
    sq_pts = np.array([P_proj - sq * ux, P_proj - sq * ux + sq * uy, P_proj + sq * uy])
    ax.plot(sq_pts[:, 0], sq_pts[:, 1], color=C_MUTED, lw=0.95, zorder=4)
    mid_eld = 0.52 * P_proj + 0.48 * Pg
    ax.text(mid_eld[0] + 0.25, mid_eld[1] + 0.08, r"$e_{l_d} = y_g^{\mathrm{loc}}$",
            fontsize=8.8, color=C_MAIN, ha="left", va="center",
            bbox=dict(facecolor=C_BG, edgecolor="none", pad=0.8), zorder=7)

    # ---- Modelo cinemático de bicicleta ----
    ax.plot([Pr[0], Pf[0]], [Pr[1], Pf[1]], color=C_MAIN, lw=2.3, zorder=5)
    rot_rect(ax, Pr[0], Pr[1], 0.72, 0.28, psi)
    rot_rect(ax, Pf[0], Pf[1], 0.72, 0.28, psi + delta)

    # Etiqueta Le (colocada limpiamente debajo del chasis con cota sutil, separada de psi)
    off = -0.58 * uy
    c1, c2 = Pr + off, Pf + off
    ax.annotate("", xy=tuple(c2), xytext=tuple(c1),
                arrowprops=dict(arrowstyle="<->", color=C_MUTED, lw=0.95, mutation_scale=8), zorder=5)
    mid_Le = 0.5 * (c1 + c2) - 0.22 * uy
    ax.text(mid_Le[0], mid_Le[1], r"$L_e$", fontsize=9.6, color=C_MAIN, ha="center", va="center",
            bbox=dict(facecolor=C_BG, edgecolor="none", pad=0.4), zorder=7)

    # Ángulo de dirección delta en la rueda frontal
    ax.plot([Pf[0], Pf[0] + 1.18 * np.cos(psi + delta)], [Pf[1], Pf[1] + 1.18 * np.sin(psi + delta)],
            color=C_MAIN, lw=1.1, ls="-", zorder=5)
    ax.add_patch(Arc(Pf, 1.55, 1.55, angle=0, theta1=np.rad2deg(psi), theta2=np.rad2deg(psi + delta),
                     color=C_MAIN, lw=1.1, zorder=5))
    ax.text(Pf[0] + 1.02 * np.cos(psi + delta / 2), Pf[1] + 1.02 * np.sin(psi + delta / 2),
            r"$\delta$", fontsize=9.2, color=C_MAIN, ha="center", va="center",
            bbox=dict(facecolor=C_BG, edgecolor="none", pad=0.4), zorder=7)

    # ---- Puntos destacados ----
    ax.add_patch(Circle(Pr, radius=0.09, facecolor=C_MAIN, edgecolor=C_BG, lw=0.8, zorder=8))
    ax.text(Pr[0] - 0.16, Pr[1] - 0.38, r"Eje posterior $(\hat{x}_k, \hat{y}_k)$",
            fontsize=8.5, color=C_MAIN, ha="right", va="top",
            bbox=dict(facecolor=C_BG, edgecolor="none", pad=0.4), zorder=7)

    ax.add_patch(Circle(CIR, radius=0.09, facecolor=C_MAIN, edgecolor=C_BG, lw=0.8, zorder=8))
    ax.text(CIR[0] - 0.16, CIR[1] + 0.12, "CIR", fontsize=9.0, fontweight="bold", color=C_MAIN, ha="right", va="bottom")

    ax.add_patch(Circle(Pg, radius=0.10, facecolor=C_BG, edgecolor=C_MAIN, lw=1.6, zorder=8))
    ax.text(Pg[0] - 0.15, Pg[1] + 0.25, r"Punto objetivo $(x_g, y_g)$",
            fontsize=8.6, color=C_MAIN, ha="right", va="bottom",
            bbox=dict(facecolor=C_BG, edgecolor="none", pad=0.6), zorder=7)

    ax.set_aspect("equal")
    ax.set_xlim(0.1, 9.0)
    ax.set_ylim(0.25, 6.75)
    ax.axis("off")

    out = OUT_DIR / "GeometriaPurePursuit.png"
    fig.savefig(out, dpi=250, bbox_inches="tight", pad_inches=0.12, facecolor=C_BG)
    plt.close(fig)
    print(f"Generado: {out}")


if __name__ == "__main__":
    build_geometria_pure_pursuit()
