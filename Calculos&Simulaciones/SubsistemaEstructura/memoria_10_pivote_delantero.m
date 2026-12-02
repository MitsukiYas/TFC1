%% MEMORIA 10 - PIVOTE Y MANGUETA SOLDADA K1 EN ACERO AISI 1018 HR + BUJES GGB DP4 (v3 CONSOLIDADA)
% Actualizaciones de la propuesta consolidada (P1, P2, P3/E2, P4/E1, P6, P7):
%   - Cargas unificadas a masa de diseño 28.14 kg (memoria_14, 2026-12-02): R_din = 105.3 N, N_w = 81.7 N, F_lat = 49.0 N, T = 2.35 N·m.
%   - Bujes con brida GGB DP4 [Catálogo GGB p. 14, aptos movimiento oscilatorio en seco/dirección]:
%       * Inferior (en K1 Ø16xØ10 H7x10): BB0810DP4 (Di=8, Do=10, Dfl=15, Sfl=0.925 [max 1.0], B=9.5, Leff=8.5 mm).
%       * Superior (en F2 Ø18xØ12 H7x12): BB1012DP4 (Di=10, Do=12, Dfl=18, Sfl=0.925 [max 1.0], B=12.0, Leff=11.0 mm).
%       * Capacidades GGB DP4: p_din = 140 MPa, p_est = 250 MPa, pU_max = 1.0 MPa·m/s, f = 0.04..0.25 (eje f7 / aloj. H7).
%   - Eje-brida superior K3 escalonado Ø10 f7 / Ø8 h6 (P3/E2): hombro Ø10->Ø8 (R0.4) apoya en K1 (u = 45.0),
%     cerrando la precarga del tornillo M5x8 DIN 7984 exclusivamente en K1 (cero compresión sobre F2).
%   - Chaveta paralela DIN 6885-A 2 x 2 x 8 mm (l_ef = 6.0 mm) en muñón Ø8 de K3 y cilindro sup. Ø16xØ8 de K1.
%   - Cadena de tolerancias axial (P6): F2 40.20±0.05, K1 38.00±0.05, 2x DP4 0.925±0.075 -> holgura 0.35 mm nom.
clear; clc;

% Cargas unificadas a 28.14 kg (memoria_14)
R_din = 105.3;                     % N, carga vertical dinámica por rueda delantera (memoria_08, LC2/LC4 a masa de diseño)
N_w   = 81.7;                      % N, carga vertical estática bajando 16° (propagacion_505, 29.0 kg, elevación baja con la base de 40 mm; 2026-11-23)
mu    = 0.60;                      % adherencia caucho-suelo
F_lat = mu * N_w;                  % 49.0 N, fuerza lateral en el suelo
T     = 2.35;                      % N·m, par de bloqueo del servo RDS3225 a 6.5 V
kpi   = 15.1; zg = -59; yw = -100;
u_lo_b = 11.25; u_hi_b = 51.70; sep_b = u_hi_b - u_lo_b;   % 40.45 mm
z_li = 150.0 + u_lo_b * cosd(kpi); % 160.86 mm, centro efectivo BB0810DP4

% Materiales [Shigley Tabla A-20 y Cap. 9]
Sy_1045  = 310.0;                  % MPa, AISI 1045 HR (ejes K2, K3 y chaveta)
Sy_1018  = 220.0;                  % MPa, AISI 1018 HR (mangueta soldada K1)
tau_sold = 0.40 * Sy_1018;         % 88.0 MPa, esfuerzo cortante admisible AISC (AWS E70XX)

% GGB DP4 [Catálogo GGB p. 14]
p_dp4_din = 140.0; p_dp4_est = 250.0; pU_dp4 = 1.0;
U_lo = 1.5 * 0.004; U_hi = 1.5 * 0.005;   % m/s a ~1.5 rad/s max

%% 1. Reacciones horizontales en los apoyos del pivote (sep. 40.45 mm)
M_v   = R_din * (z_li - zg) * tand(kpi) / 1e3;
Fh_v  = M_v / (sep_b/1e3);
M_c   = (N_w * (z_li - zg) * tand(kpi) + F_lat * (z_li - zg)) / 1e3;
Fh_c  = M_c / (sep_b/1e3);

fprintf('=== 1. REACCIONES EN EL PIVOTE (28.14 kg, KPI = %.1f°, sep. = %.2f mm) ===\n', kpi, sep_b);
fprintf('  Vertical dinámico (R=%.1f N):               M = %.2f N·m -> Fh = %.1f N\n', R_din, M_v, Fh_v);
fprintf('  Combinado + lateral (N=%.1f, Flat=%.1f N):  M = %.2f N·m -> Fh = %.1f N\n', N_w, F_lat, M_c, Fh_c);

%% 2. Bujes con brida GGB DP4 (BB0810DP4 y BB1012DP4) + verificación de fricción en pivote
p_lo_v = Fh_v / (8.0 * 8.5); p_lo_c = Fh_c / (8.0 * 8.5);
p_hi_c = Fh_c / (10.0 * 11.0);
% El empuje vertical de la rueda sube por K1 y apoya en la brida del BB1012DP4 (D_fl = 18, holgura sobre K3 Ø10.5)
A_fl = pi/4*(18.0^2 - 10.5^2); Fax = R_din * cosd(kpi); r_fl = (18.0 + 10.5)/4/1e3;   % 7.13 mm radio medio de fricción
Fh_op = (N_w * (z_li - zg) * tand(kpi)) / sep_b;
T_fric_op  = 0.15 * (Fh_op*(0.004+0.005) + (N_w*cosd(kpi))*r_fl); % régimen seco típico f=0.15
T_fric_ext = 0.25 * (Fh_c*(0.004+0.005) + (N_w*cosd(kpi))*r_fl);  % cota superior extrema f=0.25 + derrape

fprintf('\n=== 2. BUJES CON BRIDA GGB DP4 (p_din = 140 MPa, p_est = 250 MPa) ===\n');
fprintf('  BB0810DP4 (8x10x9.5, Leff=8.5):  p_v = %.2f MPa | p_c = %.2f MPa (FS_din = %.1f, pU = %.4f vs 1.0)\n', ...
    p_lo_v, p_lo_c, p_dp4_din/p_lo_c, p_lo_c*U_lo);
fprintf('  BB1012DP4 (10x12x12, Leff=11.0): p_c = %.2f MPa (FS_din = %.1f, pU = %.4f vs 1.0)\n', ...
    p_hi_c, p_dp4_din/p_hi_c, p_hi_c*U_hi);
fprintf('  Brida axial BB1012DP4 (D_fl=18): p_ax = %.2f MPa (Fax = %.1f N, FS_din = %.0f)\n', Fax/A_fl, Fax, p_dp4_din/(Fax/A_fl));
fprintf('  Par de fricción pivote: operación = %.3f N·m | cota extrema derrape f=0.25 = %.3f N·m (T_servo_req inc.)\n', T_fric_op, T_fric_ext);

%% 3. Eje-brida superior K3 escalonado Ø10 f7 / Ø8 h6 (P3), pasador K2 (P4) y Chaveta DIN 6885-A 2x2x8 mm
% (a) En K2 Ø8: centro BB0810DP4 en u = 11.25 -> brazo a salida de F2 (u = 6.0) es a_k2 = 5.25 mm
a_k2 = 11.25 - 6.0;
s_k2 = 32 * Fh_c * (a_k2/1e3) / (pi*0.008^3) / 1e6;
% (b) En escalón K3 Ø10 -> Ø8 (u = 45.0): brazo a centro BB1012DP4 (u = 51.70) es a_k3 = 6.70 mm
a_k3 = 51.70 - 45.0;
s_k3 = 32 * Fh_c * (a_k3/1e3) / (pi*0.008^3) / 1e6;
tau_k3 = 16 * T / (pi*0.008^3) / 1e6;
vm_k3_nom = hypot(s_k3, sqrt(3)*tau_k3);
% Concentración estática en entalla R0.4 (D/d = 1.25, r/d = 0.05 -> Kt = 1.95, Kts = 1.55)
vm_k3_kt  = hypot(1.95*s_k3, sqrt(3)*1.55*tau_k3);
% Asiento del escalón Ø10 -> Ø8 (con chaflán 0.5x45° en K1: Ø9..Ø10, A = 14.92 mm^2) bajo precarga M5 (1500 N)
A_sh = pi/4*(10^2 - 9^2);
p_sh = 1500 / A_sh;

% Chaveta paralela DIN 6885-A 2 x 2 x 8 mm (l_ef = 6.0 mm)
b_ch = 2.0; l_ch = 8.0; l_ef = l_ch - b_ch; t1_ch = 1.2; t2_ch = 1.0;
F_key = T / 0.004;
tau_ch = F_key / (b_ch * l_ef);
p_cubo = F_key / (t2_ch * l_ef);
p_eje  = F_key / (t1_ch * l_ef);

fprintf('\n=== 3. EJES (K2 Ø8, K3 Ø10/Ø8 + Kt) Y CHAVETA DIN 6885-A 2 x 2 x 8 mm (l_ef = %.1f mm) ===\n', l_ef);
fprintf('  Pasador K2 Ø8 (a=%.2f mm, flexión):          sigma = %.1f MPa vs 310 (FS = %.2f >= 1.5)\n', a_k2, s_k2, Sy_1045/s_k2);
fprintf('  K3 escalón Ø8 (nominal, a=%.1f mm):          vM = %.1f MPa (FS = %.2f) | con Kt: %.1f MPa (FS = %.2f >= 1.5)\n', ...
    a_k3, vm_k3_nom, Sy_1045/vm_k3_nom, vm_k3_kt, Sy_1045/vm_k3_kt);
fprintf('  Asiento hombro Ø10->Ø8 en K1 (precarga M5):   p = %.1f MPa vs 220 (FS = %.2f >= 1.5)\n', p_sh, Sy_1018/p_sh);
fprintf('  Chaveta 2x2x8 (F=%.1f N): corte = %.1f MPa (FS=%.2f) | aplast. K1 1018 = %.1f MPa (FS=%.2f) | K3 1045 = %.1f MPa (FS=%.2f)\n', ...
    F_key, tau_ch, 0.577*Sy_1045/tau_ch, p_cubo, Sy_1018/p_cubo, p_eje, Sy_1045/p_eje);

%% 4. Cadena de tolerancias axial F2 <-> K1 + 2 x DP4 (P6)
gap_nom = 40.20 - 38.00 - 2*0.925;
gap_wc  = 0.05 + 0.05 + 2*0.075;
gap_rss = hypot(hypot(0.05, 0.05), 0.075*sqrt(2));
fprintf('\n=== 4. CADENA DE TOLERANCIAS AXIAL (P6) ===\n');
fprintf('  F2 (40.20±0.05) - K1 (38.00±0.05) - 2xDP4 (0.925±0.075): nom = %.2f mm | WC [%.2f, %.2f] | RSS [%.2f, %.2f]\n', ...
    gap_nom, gap_nom-gap_wc, gap_nom+gap_wc, gap_nom-gap_rss, gap_nom+gap_rss);

%% 5. Mangueta soldada K1 (AISI 1018 HR): barra vertical 14x8, brazos 14x6, soldaduras h=3 mm
b_m = 14; h_m = 8;
s_bar_v = M_v*1e3 / (b_m*h_m^2/6);
s_bar_c = M_c*1e3 / (b_m*h_m^2/6);
b_d = 14; t_d = 6; L_d_lo = 15.6; L_d_hi = 22.9;
s_d_lo = (R_din*cosd(kpi)*L_d_lo)/(b_d*t_d^2/6) + Fh_c/(b_d*t_d);
s_d_hi = (T*1e3)/(t_d*b_d^2/6) + Fh_c/(b_d*t_d);
M_sp_c = (N_w * 33.0 + F_lat * 109.0) / 1e3;
hw = 3.0; tw = 0.707 * hw;
Aw_bar = tw * 2 * (b_m + h_m);
Sw_bar = tw * (h_m^2 * (3*b_m + h_m) / 6) / (h_m/2);
tau_w_sp = hypot(N_w / Aw_bar, M_sp_c*1e3 / Sw_bar + F_lat / Aw_bar);
Aw_d = tw * 2 * (b_d + t_d);
Sw_du = tw * (t_d^2 * (3*b_d + t_d) / 6) / (t_d/2);
Sw_dx = tw * (b_d^2 * (3*t_d + b_d) / 6) / (b_d/2);
tau_w_d_lo = hypot(R_din*cosd(kpi)/Aw_d, R_din*cosd(kpi)*L_d_lo/Sw_du + Fh_c/Aw_d);
tau_w_d_hi = (Fh_c / Aw_d) + (T*1e3 / Sw_dx);

fprintf('\n=== 5. MANGUETA SOLDADA K1 (AISI 1018 HR, Sy = %.0f MPa, tau_sold = %.1f MPa) ===\n', Sy_1018, tau_sold);
fprintf('  Barra vertical 14x8 mm: vert. din. = %.1f MPa (FS=%.2f) | comb. lat. = %.1f MPa (FS=%.2f >= 1.5)\n', ...
    s_bar_v, Sy_1018/s_bar_v, s_bar_c, Sy_1018/s_bar_c);
fprintf('  Brazos diag. 14x6 mm:   inf. = %.1f MPa (FS=%.2f) | sup. = %.1f MPa (FS=%.2f)\n', ...
    s_d_lo, Sy_1018/s_d_lo, s_d_hi, Sy_1018/s_d_hi);
fprintf('  Soldaduras h=3 mm:      barra-espiga = %.1f MPa (FS=%.2f) | brazos inf/sup = %.1f/%.1f MPa (FS=%.2f/%.2f)\n', ...
    tau_w_sp, tau_sold/tau_w_sp, tau_w_d_lo, tau_w_d_hi, tau_sold/tau_w_d_lo, tau_sold/tau_w_d_hi);

%% 6. Masa exacta de la mangueta K1 (AISI 1018, cil. inf. Ø16xØ10x10)
rho = 7.85e-3;
V_bar = 14 * 8 * 152;
V_br  = 14 * 6 * (L_d_lo + L_d_hi);
V_c1  = (pi/4)*(16^2 - 10^2)*10;
V_c2  = (pi/4)*(16^2 - 8^2)*10;
V_csp = (pi/4)*(18^2 - 10^2)*20;
m_kn  = (V_bar + V_br + V_c1 + V_c2 + V_csp) * rho;
fprintf('\nMasa nominal mangueta soldada K1 (AISI 1018 HR): %.0f g por lado (%.3f kg el par)\n', m_kn, 2*m_kn/1e3);
