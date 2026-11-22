# Opciones de geometría de dirección para el servomotor RDS3225 (2.35 N·m de bloqueo a 6.5 V).
# Ecuaciones: scrub torque + momento de levantamiento exacto por inclinación del pivote (KPI)
# según Jazar (Vehicle Dynamics, Caster Theory: z_W = -R_w sin^2(KPI)(1-cos(delta)) para phi=0, sa=0, sb=0).
from math import *

g = 9.81; m = 25.0; W = m * g; beta = radians(16.0); mu = 0.60; rc = 0.025
S = 1.30; eta = 0.90; J = 1.2e-3; dd = 10.5; Ts = 0.10
L = 0.440; Lcm = 0.1775; h = 0.2311; LIM = 2.35; r_w = 0.100

def Ndn(h_): return (W * cos(beta) * Lcm + W * sin(beta) * h_) / L / 2.0
def Nfl():   return W * Lcm / L / 2.0

def T_jazar(N, e, kpi_deg=0.0, delta_deg=35.0):
    kpi = radians(kpi_deg); d = radians(delta_deg)
    # Término de levantamiento exacto (Jazar, Caster Theory, phi=0, sa=0):
    # Delta_h = R_w*sin^2(kpi)*(1-cos d) + 0.5*e*sin(2*kpi)*(1-cos d) -> d(Delta_h)/dd = (R_w*sin^2(kpi) + 0.5*e*sin(2*kpi))*sin(d)
    tau_scrub = (2.0 / 3.0) * mu * N * rc + mu * N * e
    tau_lift = N * (r_w * sin(kpi)**2 + 0.5 * e * sin(2 * kpi)) * sin(d)
    return (tau_scrub + tau_lift + J * dd) * S / eta + Ts

N = Ndn(h); Np = Nfl()
print(f'Cargas por rueda delantera (L_cm={Lcm*1e3:.0f} mm, h_cm={h*1e3:.0f} mm): plano={Np:.1f} N, bajando 16°={N:.1f} N')
ops = [
    ('A. Pivote vertical, huella 50 mm (e=40)',      0.040, 0.0),
    ('B. Pivote vertical, huella 30 mm (e=27)',      0.027, 0.0),
    ('C. KPI 14° (e=15), huella 50 mm',              0.015, 14.0),
    ('D. KPI 15.1° (e=0), PS200x50/2RS (seleccion)', 0.000, 15.1),
]
for name, e, kpi in ops:
    t1 = T_jazar(Np, e, kpi)
    t2 = T_jazar(N, e, kpi)
    print(f'{name:46s} | plano: {t1:.2f} N·m | bajando 16°: {t2:.2f} N·m | FS_bloqueo = {LIM/t2:.2f}')
