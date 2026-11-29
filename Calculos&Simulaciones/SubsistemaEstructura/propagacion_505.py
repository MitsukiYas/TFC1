# Propagación de la geometría del bastidor (504) a los parámetros de 505.
# Actualizado con:
#   - Ruedas Ø200 x 40 mm (0.75 kg c/u, núcleo 10 mm)
#   - Masa real sumada con todas las piezas mecanizadas, rodamientos SKF 6001 / NTN 6800 y herrajes (27.62 kg, memoria_05)
#   - Evaluación en masa real (27.62 kg) y masa de diseño con margen cubierta/cableado (29.0 kg)
#   - Alux 2020 (0.429 kg/m), CHP-42GP-775-02 con encoder (0.8 kg; ficha 42PG-775-67encoder.pdf = NFP-42GP-775-EN 24 V 67:1: T_nom 50 kg·cm, I_nom 6.0 A, I_0 0.7 A, I_stall 24.5 A, 17 PPR)
#   - Fórmula exacta de levantamiento por KPI según Jazar (Caster Theory, phi=0, sa=0, sb=0)
from math import *

g = 9.81
beta = radians(16.0)      # pendiente máxima
a = 0.30                  # m/s^2, aceleración de arranque en pendiente
mu = 0.60                 # adherencia caucho-suelo
fr = 0.05                 # rodadura
S = 1.30                  # factor de seguridad de actuadores
eta_s = 0.90              # eficiencia del mecanismo de dirección
r_w = 0.100               # m, radio de rueda Ø200
m_w = 0.75; w_w = 0.040  # kg, m: rueda Ø200 x 40 (sin ficha de distribución de masa)
# Inercia de mangueta + rueda respecto al eje del pivote (cota superior, 2026-11-22):
#   rueda como anillo delgado respecto a un diámetro (1/2 m r^2, cota para cualquier reparto radial) + ancho (m w^2/12)
#   + Steiner por el desplazamiento del centro de rueda al eje inclinado (r sin KPI, e = 0 en el suelo)
#   + K1 (0.208 kg) a 30 mm como cota + cubo K6 y 2 x 6800 (0.059 kg) en el centro de rueda.
_d_w = 0.100 * sin(radians(15.1))
Jm = 0.5*m_w*0.100**2 + m_w*w_w**2/12 + m_w*_d_w**2 + 0.208*0.030**2 + 0.059*_d_w**2
# Tren de tracción por rueda trasera (ecuación de arranque de 505.tex):
#   J_ruedas: cota superior m r^2 de la rueda (toda la masa en el radio exterior) + semieje, brida y acople (~1e-5).
J_ruedas = m_w*0.100**2 + 1.0e-5
#   T_s,t: dos SKF 6001-2RS con 0.01 N·m de sellos c/u, mismo valor estimado que en 502 (MC01). SUPOSICIÓN, % PENDIENTE fuente.
T_st = 2*0.010
dd = 10.5                 # rad/s^2, aceleración angular de viraje
Tss = 0.248               # N·m, fricción de los bujes DP4 en operación (memoria_10, brida BB1012DP4, N_w = 82.5 N); el valor de derrape (1.019) no se suma: no concurre con el giro en parado
KPI_deg = 15.1            # °, inclinación transversal del pivote (e = 0 en el suelo)
T_rds_stall = 2.35        # N·m, par de bloqueo RDS3225 interpolado a 6.5 V
T_mot_nom = 4.90          # N·m, par nominal 24 V 67:1 (50 kg·cm, ficha 42PG-775-67encoder.pdf)
I_nom, I_0, I_stall = 6.0, 0.7, 24.5   # A, misma ficha (24 V 67:1)
n_0, n_nom = 120.0, 105.0             # rpm en vacío y a par nominal (24 V)
I_lim = 8.0                           # A, límite de corriente por firmware (505.tex)
rpm_req = 95.5                        # rpm a 1.0 m/s (requerimiento 3)
# Modelo lineal entre los dos puntos de la ficha (vacío y nominal), igual que en 505.tex.
# Criterios de 505.tex: par continuo SIN S a >= 95.5 rpm; arranque CON S = 1.3 dentro del límite de 8 A.
I_of = lambda T: I_0 + (I_nom - I_0) * T / T_mot_nom
n_of = lambda T: n_0 - (n_0 - n_nom) * T / T_mot_nom
T_lim = T_mot_nom * (I_lim - I_0) / (I_nom - I_0)   # 6.75 N·m

# --- 1. Masas y CG (coincide con memoria_05_masas_cg.m) ---
h0 = 0.059
H_bast = 0.260            # m, altura del bastidor (cara inferior a cara superior)
z_sup = h0 + H_bast       # m, cara superior del bastidor sobre el suelo (0.319)
x_piv = 0.054; Lbr = 0.600
m_mov = 2.4224 + 1.9055; m_fij = 10.874 - m_mov
# CM de elevación + orientación sobre la cara superior del bastidor (dato del usuario, 2026-11-22):
# 142.4 mm en la posición más baja (theta = 15°) y 243.0 mm en la más alta (theta = 70.31°).
POS = {'baja': (15.0, 0.181), 'alta': (70.0, 0.272643)}   # base + elevación + orientación (usuario, 2026-11-23)
m_base_el = 0.45   # kg, masa de la base (usuario, 2026-11-23)
x_base_el = 0.082
def x_elev(th_deg):
    th = radians(th_deg)
    x_cg_mov = (2.4224 * Lbr * cos(th) + 1.9055 * (Lbr / 2) * cos(th)) / m_mov
    return (m_fij * x_piv + m_mov * (x_piv + x_cg_mov) + m_base_el * x_base_el) / (10.874 + m_base_el)
m_bast = 0.429 * 6.32
pos_sel = __import__('os').environ.get('POS_ELEV', 'alta')
th_el, dz_el = POS[pos_sel]
x_el = x_elev(th_el)
print(f'Posición de la elevación: {pos_sel} (theta = {th_el}°), CM a {dz_el*1e3:.1f} mm sobre el bastidor = {(z_sup+dz_el)*1e3:.1f} mm del suelo')

comp = [
    ('Base + elevación + orientación', 10.874 + m_base_el, x_el,  z_sup + dz_el),
    ('Bastidor V-slot 2020 (Alux)',         m_bast, 0.250, h0 + 0.130),
    ('Placas de unión L (8 x 40 g)',        0.320,  0.250, h0 + 0.130),
    ('Soportes gabinetes + placa batería',  0.450,  0.230, h0 + 0.080),
    ('Escuadras + tornillería + tuercas T', 0.650,  0.250, h0 + 0.130),
    ('Gabinete potencia Cubo S',            1.500,  0.215, h0 + 0.1165),
    ('Gabinete control Cubo S',             1.500,  0.215, h0 + 0.1165),
    ('Batería 7S3P + Cubo D DABP122009G',   1.904,  0.250, h0 + 0.063),
    ('Motores CHP-42GP-775-02 (2x0.8)',     1.600,  0.050, h0 + 0.041),
    ('Soportes monolíticos tras. + motor',  0.824,  0.050, h0 + 0.032),
    ('Semiejes, acoples, bridas + 4x6001',  0.552,  0.050, 0.100),
    ('Servos RDS3225 (2x60 g)',             0.120,  0.490, h0 + 0.250),
    ('Soportes pivote, manguetas (AISI 1018)', 1.498, 0.490, h0 + 0.135),
    ('Cubos-brida del. + 4xNTN 6800',       0.118,  0.490, 0.100),
    ('Ruedas traseras Ø200x40 (2x0.75)',    1.500,  0.050, 0.100),
    ('Ruedas delanteras Ø200x40 (2x0.75)',  1.500,  0.490, 0.100),
]
m_tot = sum(c[1] for c in comp)
x_cg = sum(c[1] * c[2] for c in comp) / m_tot
h_cm = sum(c[1] * c[3] for c in comp) / m_tot
L_cm = x_cg - 0.050
print(f'J_mang (cota) = {Jm*1e3:.2f}e-3 kg·m², J_ruedas (cota) = {J_ruedas*1e3:.2f}e-3 kg·m², T_st = {T_st:.3f} N·m')
print(f'Masa real sumada (con 4 ruedas y mecanizados): {m_tot:.2f} kg')
print(f'CG global: x = {x_cg*1e3:.1f} mm -> L_cm = {L_cm*1e3:.1f} mm, h_cm = {h_cm*1e3:.1f} mm')


def calc(m_val, b_w, b_piv, L, Lcm, h, e, kpi_deg=0.0, rc=0.020):
    W = m_val * g
    d_i = radians(35.0)
    R = L / tan(d_i) + b_piv / 2.0
    d_o = atan(L / (R + b_piv / 2.0))
    d_virt = atan(L / R)
    vuelco_lat = degrees(atan((b_w / 2.0) / h))
    vuelco_tras = degrees(atan(Lcm / h))
    wr_diff = b_w / (2.0 * R)

    Nf_up = (W * cos(beta) * Lcm - W * sin(beta) * h - m_val * a * h) / L
    Nr_up = W * cos(beta) - Nf_up
    Nf_dn = (W * cos(beta) * Lcm + W * sin(beta) * h) / L
    Nf_fl = W * Lcm / L

    F_trac_cont = W * sin(beta) + fr * W * cos(beta)
    F_trac_arr = F_trac_cont + m_val * a
    adh_arr = mu * Nr_up

    # Torque por motor trasero (2 motores, eficiencia mecánica ~0.95 en soporte + acople)
    T_w_cont = (F_trac_cont / 2.0) * r_w
    T_w_arr = (F_trac_arr / 2.0) * r_w
    T_req_cont_S = T_w_cont * S
    T_req_arr_S = (T_w_arr + J_ruedas * a / r_w) * S + T_st   # ecuación de arranque de 505.tex (i_t = 1, eta_t = 1)

    kpi = radians(kpi_deg)
    def tau_piv(Nw):
        tau_scrub = (2.0 / 3.0) * mu * Nw * rc + mu * Nw * e
        tau_lift = Nw * r_w * (sin(kpi) ** 2) * sin(d_i)
        return tau_scrub + tau_lift

    tau_fl = tau_piv(Nf_fl / 2.0)
    tau_dn = tau_piv(Nf_dn / 2.0)
    Ts_fl = (tau_fl + Jm * dd) * S / eta_s + Tss
    Ts_dn = (tau_dn + Jm * dd) * S / eta_s + Tss

    return dict(
        m=m_val, rc_mm=rc*1e3, R=R, d_o=degrees(d_o), d_virt=degrees(d_virt),
        vuelco_lat=vuelco_lat, vuelco_tras=vuelco_tras, wr_diff=wr_diff,
        Nf_up=Nf_up, Nr_up=Nr_up, Nw_r_up=Nr_up/2.0, Nw_f_fl=Nf_fl/2.0, Nw_f_dn=Nf_dn/2.0,
        F_trac_cont=F_trac_cont, F_trac_arr=F_trac_arr, adh_arr=adh_arr, adh_margen=adh_arr / F_trac_arr,
        T_w_cont=T_w_cont, T_w_arr=T_w_arr, T_req_cont_S=T_req_cont_S, T_req_arr_S=T_req_arr_S,
        FS_mot_cont=T_mot_nom / T_w_cont, I_cont=I_of(T_w_cont), n_cont=n_of(T_w_cont),
        I_arr_S=I_of(T_req_arr_S), n_arr_S=n_of(T_req_arr_S), FS_arr_lim=T_lim / T_req_arr_S,
        tau_fl=tau_fl, tau_dn=tau_dn, Ts_fl=Ts_fl, Ts_dn=Ts_dn,
        FS_servo_fl=T_rds_stall / Ts_fl, FS_servo_dn=T_rds_stall / Ts_dn
    )


cases = [
    ('Real, rc=20 mm (ancho 40)',  calc(m_tot, 0.600, 0.546, 0.440, L_cm, h_cm, 0.0, KPI_deg, 0.020)),
    ('Real, rc=25 mm (conserv.)',  calc(m_tot, 0.600, 0.546, 0.440, L_cm, h_cm, 0.0, KPI_deg, 0.025)),
    ('Diseño 29.0 kg, rc=20 mm (ancho 40)', calc(29.0,  0.600, 0.546, 0.440, L_cm, h_cm, 0.0, KPI_deg, 0.020)),
    ('Diseño 29.0 kg, rc=25 mm (conserv.)', calc(29.0,  0.600, 0.546, 0.440, L_cm, h_cm, 0.0, KPI_deg, 0.025)),
]

for title, d in cases:
    print(f'\n=== {title} ===')
    print(f'  Cinemática: R={d["R"]:.3f} m, d_o={d["d_o"]:.1f}°, d_virt={d["d_virt"]:.1f}°, wr_diff=±{d["wr_diff"]*100:.1f}%')
    print(f'  Vuelco: lateral={d["vuelco_lat"]:.1f}°, trasero={d["vuelco_tras"]:.1f}°')
    print(f'  Cargas normales: Nr_up={d["Nr_up"]:.1f} N ({d["Nw_r_up"]:.1f} N/rueda) | Nf_up={d["Nf_up"]:.1f} N | Nf_dn/2={d["Nw_f_dn"]:.1f} N/rueda')
    print(f'  Tracción: F_cont={d["F_trac_cont"]:.1f} N, F_arr={d["F_trac_arr"]:.1f} N vs adh={d["adh_arr"]:.1f} N (margen={d["adh_margen"]:.2f})')
    print(f'  Motor continuo (sin S): T={d["T_w_cont"]:.2f} N·m vs T_nom={T_mot_nom:.2f} (FS={d["FS_mot_cont"]:.2f}) -> I={d["I_cont"]:.2f} A, n={d["n_cont"]:.1f} rpm (req. {rpm_req})')
    print(f'  Motor arranque (ec. 505: [F/2 r + J a/r] S + T_st): T={d["T_req_arr_S"]:.2f} N·m vs T_lim(8 A)={T_lim:.2f} (FS={d["FS_arr_lim"]:.2f}) -> I={d["I_arr_S"]:.2f} A, n={d["n_arr_S"]:.1f} rpm')
    print(f'  Viraje R_min en plano: rueda exterior {rpm_req*(1+d["wr_diff"]):.1f} rpm vs n_0={n_0:.0f} rpm a 24 V -> v_max en R_min ≈ {min(1.0, 118.0/(rpm_req*(1+d["wr_diff"]))):.2f} m/s')
    print(f'  Dirección: tau_fl={d["tau_fl"]:.3f} -> Ts_fl={d["Ts_fl"]:.2f} N·m (FS_stall={d["FS_servo_fl"]:.2f}) | tau_dn={d["tau_dn"]:.3f} -> Ts_dn={d["Ts_dn"]:.2f} N·m (FS_stall={d["FS_servo_dn"]:.2f})')

# Odometría (17 PPR x 67:1, ficha 42PG-775-67encoder.pdf)
d0 = cases[0][1]
ppr_wheel = 17 * 67
rpm_nom = (1.0 / (2 * pi * r_w)) * 60.0
rpm_ext = rpm_nom * (1.0 + d0['wr_diff'])
f_max_hz = (rpm_ext / 60.0) * ppr_wheel
print(f'\n=== ODOMETRÍA (CHP-42GP-775-02: 17 PPR x 67:1) ===')
print(f'  PPR rueda: {ppr_wheel} | 2x: {2*ppr_wheel} cuentas/rev ({2*pi*r_w*1e3/(2*ppr_wheel):.3f} mm/cuenta)')
print(f'  rpm_nom={rpm_nom:.1f}, rpm_ext={rpm_ext:.1f}, f_max={f_max_hz/1e3:.2f} kHz (límite 100 kHz)')
