%% MEMORIA 13 - CUBO-BRIDA DELANTERO K6 (2 x NTN 6800-2RS), ESPIGA K5 Y ACCIONAMIENTO K7 (v3 CONSOLIDADA)
% Actualizaciones de la propuesta consolidada:
%   - Cargas unificadas a masa de diseño 28.14 kg (memoria_14, 2026-12-02): R_din = 105.3 N, N_w = 81.7 N, F_lat = 49.0 N.
%   - Espiga fija K5 (P8): ajuste Ø10 H7/j6 + Loctite 638 (antes H7/k6, Lamé FS 1.21 < 1.5) + tornillo trasero M5x10 ISO 4762 + arandela Ø16 en y = -53 mm.
%   - Accionamiento del servo (P5/E3 + P9): 4 x M3x8 ISO 7380 desde ARRIBA por el horn a roscas ciegas en brida Ø24x7 de K3;
%     2 x separadores M4x12 mm + 2 x pasadores guía DIN 6325 Ø3 h6 x 18 mm entre puente de F2 y placa K7.
clear; clc;

% Cargas unificadas a masa de diseño 28.14 kg (memoria_14)
R_din   = 105.3;                   % N, carga vertical dinámica por rueda delantera (memoria_08, LC2/LC4 a masa de diseño)
N_w     = 81.7;                    % N, carga vertical estática bajando 16° (propagacion_505, 29.0 kg, elevación baja con la base de 40 mm; 2026-11-23)
mu      = 0.60;                    % adherencia caucho-suelo
r_w     = 0.100;                   % m, radio rueda Ø200
rpm_op  = 95.5;                    % rpm nominal a 1.0 m/s
Sy      = 310;                     % MPa, AISI 1045 HR
Sy_1018 = 220;                     % MPa, acero soldable AISI 1018 HR (K1)
E_ac    = 207e3;                   % MPa

% Rodamientos NTN 6800-2RS (10 x 19 x 5 mm) [Ficha NTN adjunta]
C_6800  = 2030;                    % N
C0_6800 = 925;                     % N

%% 1. Cubo-brida delantero 6061-T6 (2 x NTN 6800-2RS, sep. 21.0 mm)
y1 = -84.5; y2 = -105.5; yw = -100.0;
a_f = abs(y2 - y1)/1e3;

R2_v = R_din * abs(yw - y1) / abs(y2 - y1);
R1_v = R_din - R2_v;
F_lat  = mu * N_w;
M_lat  = F_lat * r_w;
dR_lat = M_lat / a_f;
R1_c = N_w * abs(y2 - yw) / abs(y2 - y1) + dR_lat;
R2_c = N_w * abs(yw - y1) / abs(y2 - y1) + dR_lat;
Rmax_c = max(R1_c, R2_c);

R2_op = N_w * abs(yw - y1) / abs(y2 - y1);
L10_op_Mrev = (C_6800 / R2_op)^3;
L10h_op     = L10_op_Mrev * 1e6 / (60 * rpm_op);
L10h_din    = (C_6800 / max(R1_v, R2_v))^3 * 1e6 / (60 * rpm_op);

fprintf('=== 1. CUBO-BRIDA K6 (2 x NTN 6800-2RS, 28.14 kg, a_f = %.1f mm) ===\n', a_f*1e3);
fprintf('  Vertical dinámico (R=%.1f N): R_int=%.1f N, R_ext=%.1f N (s0_min = %.2f >= 2.0)\n', ...
    R_din, R1_v, R2_v, C0_6800/max(R1_v, R2_v));
fprintf('  Combinado + lateral (N=%.1f, M_lat=%.2f N·m): R_max=%.1f N vs C0=%d N (s0 = %.2f >= 2.0)\n', ...
    N_w, M_lat, Rmax_c, C0_6800, C0_6800/Rmax_c);
fprintf('  Vida ISO 281: L10h_op = %.2e h | L10h_din = %.2e h\n', L10h_op, L10h_din);

%% 2. Espiga fija K5 Ø10/Ø14 (AISI 1045) + ajuste Ø10 H7/j6 + Loctite 638 + tornillo axial trasero M5x10 (P8)
b_root = 27e-3; b_step = 18e-3; d_sp = 10e-3; L_as = 20e-3;
M_v_10      = R_din * b_step;
M_comb_10   = N_w * b_step + M_lat;
s_v_10      = 32 * M_v_10 / (pi * d_sp^3) / 1e6;
s_comb_10   = 32 * M_comb_10 / (pi * d_sp^3) / 1e6;
M_comb_root = N_w * b_root + M_lat;
s_root_10   = 32 * M_comb_root / (pi * d_sp^3) / 1e6;
p_as_10     = (6 * M_comb_root / (d_sp * L_as^2) + N_w / (d_sp * L_as)) / 1e6;

% Lamé para Ø10 H7 (0/+15 um) / j6 (-2/+7 um) en cilindro AISI 1018 (D = 18 mm, d = 10 mm); juego máx 17 um (lo llena el Loctite 638)
delta_k5_max = 0.007;                  % mm
p_k5_max = E_ac * delta_k5_max / (2*10.0) * (1 - (10/18)^2);
st_k5 = p_k5_max * (18^2 + 10^2)/(18^2 - 10^2);
vm_k5_hub = sqrt(st_k5^2 + p_k5_max^2 + st_k5*p_k5_max);
% Tornillo trasero M5x10 ISO 4762 A2-70 (At = 14.2 mm^2, Sy = 450 MPa) + arandela Ø16 x 1.5
F_m5_tr = 14.2 * 450;                  % 6390 N admisible

fprintf('\n=== 2. ESPIGA K5 Ø10/Ø14 + AJUSTE H7/j6 + LOCTITE 638 Y RETENCIÓN TRASERA M5 (P8) ===\n');
fprintf('  Escalón Ø10 (y=-82): vert. din. = %.1f MPa (FS=%.2f) | comb. lat. = %.1f MPa (FS=%.2f)\n', ...
    s_v_10, Sy/s_v_10, s_comb_10, Sy/s_comb_10);
fprintf('  Raíz Ø10 (y=-73):    comb. lat. = %.1f MPa (FS=%.2f) | asiento 1018 = %.1f MPa (FS=%.1f)\n', ...
    s_root_10, Sy/s_root_10, p_as_10, Sy_1018/p_as_10);
fprintf('  Lamé Ø10 H7/j6 máx (7 um en cil. Ø18xØ10): vM_cil = %.1f MPa vs 220 (FS=%.2f) | Tornillo M5 trasero: %.0f N vs %.1f N (FS=%.0f)\n', ...
    vm_k5_hub, Sy_1018/vm_k5_hub, F_m5_tr, F_lat, F_m5_tr/F_lat);

%% 3. Accionamiento RDS3225: M3x8 ISO 7380 (desde arriba), separadores M4x12 y pasadores guía Ø3 h6 x 18 (P5/P9)
T     = 2.35;
r_h   = 0.007;
d_sep = 0.034;
d_pin = sqrt(0.036^2 + 0.012^2);      % m, sep. entre pasadores en (-18, +6) y (+18, -6) = 37.95 mm
V_m3  = T / r_h / 4;                   % 83.9 N por M3 (rosca mínima 5.5 mm en K3 AISI 1045 > 1.8*d)
V_m4  = T / d_sep;                     % 69.1 N por separador M4x12 (a tracción/cortante de torsión)
fprintf('\n=== 3. SERVO RDS3225: 4xM3 ISO 7380 + 2xM4x12 + 2 PASADORES GUÍA Ø3 h6 (P5/P9) ===\n');
fprintf('  4 x M3x8 ISO 7380 desde arriba (PCD Ø14): %.1f N/tornillo (rosca 5.5 mm en K3 AISI 1045)\n', V_m3);
fprintf('  2 x M4x12 (sep. 34 mm) + 2 x Ø3 h6 x 18 DIN 6325 (sep. 37.9 mm): %.1f N/separador\n', V_m4);
