# Propagación de la geometría del bastidor (504) a los parámetros de 505.
# Actualizado con:
#   - Ruedas Ø200 x 40 mm (0.75 kg c/u, núcleo 10 mm)
#   - Masa real sumada con todas las piezas mecanizadas, rodamientos SKF 6001 / NTN 6800 y herrajes (27.34 kg)
#   - Evaluación en masa real (27.34 kg) y masa de diseño con margen cubierta/cableado (29.0 kg)
#   - Alux 2020 (0.429 kg/m), NFP-42GP-775-EN con encoder (0.8 kg, 17 PPR x 67, T_nom = 4.90 N·m)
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
Jm = 1.2e-3               # kg·m^2, inercia de mangueta + rueda
dd = 10.5                 # rad/s^2, aceleración angular de viraje
Tss = 0.10                # N·m, fricción estática en el pivote
KPI_deg = 15.1            # °, inclinación transversal del pivote (e = 0 en el suelo)
T_rds_stall = 2.35        # N·m, par de bloqueo RDS3225 interpolado a 6.5 V
T_mot_nom = 4.90          # N·m, par nominal NFP-42GP-775-EN 24 V 67:1 (50 kg·cm)

# --- 1. Masas y CG (coincide con memoria_05_masas_cg.m) ---
h0 = 0.059
x_piv = 0.054; Lbr = 0.600; th = radians(15.0)
m_mov = 2.4224 + 1.9055; m_fij = 10.874 - m_mov
x_cg_mov = (2.4224 * Lbr * cos(th) + 1.9055 * (Lbr / 2) * cos(th)) / m_mov
x_el = (m_fij * x_piv + m_mov * (x_piv + x_cg_mov)) / 10.874
m_bast = 0.429 * 6.32

comp = [
    ('Elevación + orientación (theta=15°)', 10.874, x_el,  0.330),
    ('Bastidor V-slot 2020 (Alux)',         m_bast, 0.250, h0 + 0.130),
    ('Placas de unión L (8 x 40 g)',        0.320,  0.250, h0 + 0.130),
    ('Soportes gabinetes + placa batería',  0.450,  0.230, h0 + 0.080),
    ('Escuadras + tornillería + tuercas T', 0.650,  0.250, h0 + 0.130),
    ('Gabinete potencia Cubo S',            1.500,  0.215, h0 + 0.1075),
    ('Gabinete control Cubo S',             1.500,  0.215, h0 + 0.1075),
    ('Batería 7S3P + Cubo D DABP122009G',   1.904,  0.250, h0 + 0.063),
    ('Motores NFP-42GP-775-EN (2x0.8)',     1.600,  0.050, h0 + 0.041),
    ('Soportes monolíticos tras. + motor',  0.824,  0.050, h0 + 0.032),
    ('Semiejes, acoples, bridas + 4x6001',  0.552,  0.050, 0.100),
    ('Servos RDS3225 (2x60 g)',             0.120,  0.490, h0 + 0.250),
    ('Soportes pivote, manguetas (AISI 1018)', 1.302, 0.490, h0 + 0.135),
    ('Cubos-brida del. + 4xNTN 6800',       0.118,  0.490, 0.100),
    ('Ruedas traseras Ø200x40 (2x0.75)',    1.500,  0.050, 0.100),
    ('Ruedas delanteras Ø200x40 (2x0.75)',  1.500,  0.490, 0.100),
]
m_tot = sum(c[1] for c in comp)
x_cg = sum(c[1] * c[2] for c in comp) / m_tot
h_cm = sum(c[1] * c[3] for c in comp) / m_tot
L_cm = x_cg - 0.050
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
    T_req_arr_S = T_w_arr * S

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
        FS_mot_cont=T_mot_nom / T_w_cont, FS_mot_arr=T_mot_nom / T_w_arr,
        tau_fl=tau_fl, tau_dn=tau_dn, Ts_fl=Ts_fl, Ts_dn=Ts_dn,
        FS_servo_fl=T_rds_stall / Ts_fl, FS_servo_dn=T_rds_stall / Ts_dn
    )


cases = [
    ('Real 27.43 kg, rc=20 mm (ancho 40)',  calc(m_tot, 0.600, 0.546, 0.440, L_cm, h_cm, 0.0, KPI_deg, 0.020)),
    ('Real 27.43 kg, rc=25 mm (conserv.)',  calc(m_tot, 0.600, 0.546, 0.440, L_cm, h_cm, 0.0, KPI_deg, 0.025)),
    ('Diseño 29.0 kg, rc=20 mm (ancho 40)', calc(29.0,  0.600, 0.546, 0.440, L_cm, h_cm, 0.0, KPI_deg, 0.020)),
    ('Diseño 29.0 kg, rc=25 mm (conserv.)', calc(29.0,  0.600, 0.546, 0.440, L_cm, h_cm, 0.0, KPI_deg, 0.025)),
]

for title, d in cases:
    print(f'\n=== {title} ===')
    print(f'  Cinemática: R={d["R"]:.3f} m, d_o={d["d_o"]:.1f}°, d_virt={d["d_virt"]:.1f}°, wr_diff=±{d["wr_diff"]*100:.1f}%')
    print(f'  Vuelco: lateral={d["vuelco_lat"]:.1f}°, trasero={d["vuelco_tras"]:.1f}°')
    print(f'  Cargas normales: Nr_up={d["Nr_up"]:.1f} N ({d["Nw_r_up"]:.1f} N/rueda) | Nf_up={d["Nf_up"]:.1f} N | Nf_dn/2={d["Nw_f_dn"]:.1f} N/rueda')
    print(f'  Tracción: F_cont={d["F_trac_cont"]:.1f} N, F_arr={d["F_trac_arr"]:.1f} N vs adh={d["adh_arr"]:.1f} N (margen={d["adh_margen"]:.2f})')
    print(f'  Torque/motor: T_cont={d["T_w_cont"]:.2f} N·m (x1.3={d["T_req_cont_S"]:.2f}), T_arr={d["T_w_arr"]:.2f} N·m (x1.3={d["T_req_arr_S"]:.2f}) vs T_nom={T_mot_nom:.2f} N·m (FS_arr={d["FS_mot_arr"]:.2f})')
    print(f'  Dirección: tau_fl={d["tau_fl"]:.3f} -> Ts_fl={d["Ts_fl"]:.2f} N·m (FS_stall={d["FS_servo_fl"]:.2f}) | tau_dn={d["tau_dn"]:.3f} -> Ts_dn={d["Ts_dn"]:.2f} N·m (FS_stall={d["FS_servo_dn"]:.2f})')

# Odometría NFP-42GP-775-EN (17 PPR x 67:1)
d0 = cases[0][1]
ppr_wheel = 17 * 67
rpm_nom = (1.0 / (2 * pi * r_w)) * 60.0
rpm_ext = rpm_nom * (1.0 + d0['wr_diff'])
f_max_hz = (rpm_ext / 60.0) * ppr_wheel
print(f'\n=== ODOMETRÍA (NFP-42GP-775-EN: 17 PPR x 67:1) ===')
print(f'  PPR rueda: {ppr_wheel} | 2x: {2*ppr_wheel} cuentas/rev ({2*pi*r_w*1e3/(2*ppr_wheel):.3f} mm/cuenta)')
print(f'  rpm_nom={rpm_nom:.1f}, rpm_ext={rpm_ext:.1f}, f_max={f_max_hz/1e3:.2f} kHz (límite 100 kHz)')
