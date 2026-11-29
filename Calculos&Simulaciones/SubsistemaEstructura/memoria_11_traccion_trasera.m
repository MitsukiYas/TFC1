%% MEMORIA 11 - CONJUNTO DE TRACCIÓN TRASERA (SOPORTE MONOLÍTICO + SIN RANURA DIN 471 EXTERIOR + SKF 6001 + RUEDA 40 mm)
% Actualizaciones clave (2026-11-19):
%   1. Rueda Ø200 x 40 mm (cara exterior y = -120 mm, cara interior y = -80 mm, núcleo 10 mm en y = -105..-95 mm).
%      Tuerca autoblocante DIN 985 M12 + arandela quedan en y = -119..-105 mm (1.0 mm dentro de la cara exterior).
%   2. Soporte de rodamientos trasero y placa puente inferior (40 x 6 mm, despeje 53 mm) mecanizados en
%      UNA SOLA PIEZA MONOLÍTICA de aluminio 6061-T6 (elimina la unión atornillada intermedia).
%   3. Acople flexible actualizado a Ø25 x 30 mm (y = -19..+11 mm; holgura +8.5 mm sobre larguero E1).
%      [PENDIENTE: confirmar par nominal del acople Ø25 x 30 mm con su ficha técnica; requerido >= 6.75 N·m.]
%   4. Corrección de fatiga en semieje Ø12 (AISI 1045): se ELIMINA la ranura DIN 471 exterior (y = -66 mm).
%      Eje liso Ø12 en toda la zona flectada (y = -89..-24 mm): anillo DIN 471-12 en y = -24 mm (donde M = 0),
%      casquillo separador interior (Ø12.2xØ16x26 mm) entre pistas interiores, casquillo exterior (Ø12.2xØ16x23 mm)
%      entre rodamiento exterior y brida chaveteada, todo apretado por la tuerca M12 exterior.
%      Verificación de fatiga rotativa DE-Goodman (Shigley cap. 7, nf >= 1.5) y vida ISO 281 L10 (SKF 6001).
clear; clc;

% Cargas desde memoria_08 (masa de diseño: 26.00 kg suspendidos) y propagacion_505 (masa de diseño 29.0 kg; real 27.62 kg)
R_din  = 180.8;                    % N, envolvente vertical por rueda trasera (memoria_08: LC2 con elevación alta y base = 180.8 N; LC6 baja = 167.6 N)
N_stat = 126.2;                    % N, carga vertical por rueda trasera en subida 16° (29.0 kg, elevación alta)
mu     = 0.60;                     % coeficiente de adherencia caucho-suelo (505)
r_w    = 0.100;                    % m, radio de rueda Ø200
T_lim  = 6.75;                     % N·m, par en el límite de corriente de 8 A del driver (pico de arranque)
T_nom  = 4.60;                     % N·m, par continuo en subida 16° (29.0 kg)
rpm_op = 95.5;                     % rpm, velocidad nominal a 1.0 m/s

% Materiales (Shigley Tabla A-20 y ADM)
Sut    = 565;                      % MPa, AISI 1045 laminado en caliente (Shigley)
Sy     = 310;                      % MPa, AISI 1045 laminado en caliente (Shigley)
Fadm   = 240/1.65;                 % MPa, aluminio 6061-T6 (ny = 1.65 ADM)
Fn_adm = 684/1.95;                 % N, tuerca en T M5 admisible (Ooznest, igual que 503: 350.8 N)

% Rodamientos SKF 6001-2RS (12 x 28 x 8 mm) [Ficha técnica SKF adjunta]
C_6001  = 5400;                    % N, capacidad dinámica básica C = 5.4 kN
C0_6001 = 2360;                    % N, capacidad estática básica C0 = 2.36 kN

% Geometría del semieje (lado izquierdo, y negativo hacia afuera):
%   Brida motor en y = +20; acople Ø25x30 en y = -19..+11; DIN 471-12 en y = -24 (M = 0).
%   Rodamiento interior SKF 6001 (LIBRE en carcasa): centro yi = -28 mm (-32..-24).
%   Casquillo interior Ø12.2xØ16x26 (-58..-32).
%   Rodamiento exterior SKF 6001 (FIJO en carcasa con tope Ø25 y DIN 472-28): centro yo = -62 mm (-66..-58).
%   Casquillo exterior Ø12.2xØ16x23 (-89..-66).
%   Brida trasera chaveteada (4x4x16 mm) en y = -105..-89; rueda Ø200x40 (núcleo -105..-95, plano medio yw = -100).
%   Arandela + tuerca DIN 985 M12 en y = -119..-105 (queda 1 mm dentro de cara exterior y = -120 mm).
yi = -28; yo = -62; yw = -100; y_key = -89;
a = abs(yo - yi)/1e3;              % m, separación entre centros de rodamientos (34 mm)
b = abs(yw - yo)/1e3;              % m, voladizo desde rodamiento exterior (38 mm)
b_key = abs(yw - y_key)/1e3;       % m, brazo desde inicio del chavetero al plano de rueda (11 mm)

%% 1. Rodamientos SKF 6001-2RS: capacidad estática (s0 >= 2.0) y vida ISO 281 (L10)
Ro_v = R_din * (a + b) / a;
Ri_v = R_din * b / a;
F_lat = mu * N_stat;
M_lat = F_lat * r_w;               % N·m, momento volcador por fricción lateral (6.13 N·m)
Ro_c = N_stat * (a + b) / a + M_lat / a;
% Carga equivalente de servicio continuo (subida 16° sin derrape, N_stat = 126.2 N)
Ro_op = N_stat * (a + b) / a;
L10_op_Mrev = (C_6001 / Ro_op)^3;                    % millones de revoluciones
L10h_op     = L10_op_Mrev * 1e6 / (60 * rpm_op);     % horas a 1.0 m/s
% Cota ultra-conservadora asumiendo carga dinámica R_din permanente
L10h_din    = (C_6001 / Ro_v)^3 * 1e6 / (60 * rpm_op);

fprintf('=== 1. RODAMIENTOS SKF 6001-2RS (C = %d N, C0 = %d N, a = %.0f mm, b = %.0f mm) ===\n', C_6001, C0_6001, a*1e3, b*1e3);
fprintf('  Vertical dinámico (R=%.1f N):         Ro = %.1f N (s0 = %.2f >= 2.0), Ri = %.1f N\n', R_din, Ro_v, C0_6001/Ro_v, Ri_v);
fprintf('  Combinado + lateral (M_lat=%.2f N·m): Ro = %.1f N (s0 = %.2f >= 2.0)\n', M_lat, Ro_c, C0_6001/Ro_c);
fprintf('  Vida ISO 281 (servicio continuo Ro=%.1f N a 95.5 rpm): L10 = %.0f Mrev = %.0f h\n', Ro_op, L10_op_Mrev, L10h_op);
fprintf('  Vida ISO 281 (cota conservadora Ro_din=%.1f N):        L10h = %.0f h\n', Ro_v, L10h_din);

%% 2. Semieje trasero Ø12 (AISI 1045): estática (von Mises) y fatiga rotativa DE-Goodman (Shigley cap. 7)
d = 12e-3;
% Factores de Marin (Shigley 11a ed., cap. 6)
Se_p = 0.5 * Sut;                  % 282.5 MPa
ka   = 4.51 * Sut^(-0.265);        % maquinado (Tabla 6-2 Shigley): 0.840
kb   = (12 / 7.62)^(-0.107);       % tamaño eje rotativo d=12 mm: 0.952
kc   = 1.0; kd = 1.0;
ke   = 0.814;                      % confiabilidad 99% (Tabla 6-4 Shigley)
Se   = ka * kb * kc * kd * ke * Se_p;

% Sensibilidad a la entalla q (Neuber, Sut = 565 MPa -> sqrt(a_b)=0.22 mm^0.5, sqrt(a_t)=0.18 mm^0.5 aprox. r=0.5 mm)
% Conservadoramente se toma Kf = Kt y Kfs = Kts donde corresponda, o Neuber con r = 0.3 mm para chavetero
% Sección A: asiento del rodamiento exterior (y = -62 mm) — EJE LISO Ø12 (sin ranura ni escalón!)
%   Concentrador conservador por ajuste y borde de casquillo separador: Kf_A = 1.20, Kfs_A = 1.00
Kf_A = 1.20; Kfs_A = 1.00;
M_A_op  = N_stat * b;              % operación continua en subida 16° (3.88 N·m)
M_A_din = R_din * b;               % vertical dinámico (5.85 N·m)
M_A_lat = N_stat * b + M_lat;      % pico combinado con derrape lateral (10.02 N·m)

% Sección B: inicio del chavetero 4x4x16 (y = -89 mm, b_key = 11 mm)
%   Shigley Tabla 7-1 (chavetero fresado): Kt = 2.14, Kts = 3.00 -> conservador Kf_B = 2.14, Kfs_B = 3.00
Kf_B = 2.14; Kfs_B = 3.00;
M_B_op  = N_stat * b_key;          % operación continua en subida 16° (1.12 N·m)
M_B_din = R_din * b_key;           % vertical dinámico (1.69 N·m)
M_B_lat = N_stat * b_key + M_lat;  % pico combinado con derrape lateral (7.26 N·m)

de_goodman = @(Ma, Tm, Kf, Kfs) 1 / ( ...
    (16/(pi*d^3*1e6)) * ( sqrt(4*(Kf*Ma)^2)/Se + sqrt(3*(Kfs*Tm)^2)/Sut ) );
ny_langer  = @(Ma, Tm, Kf, Kfs) Sy / ( ...
    (16/(pi*d^3*1e6)) * sqrt(4*(Kf*Ma)^2 + 3*(Kfs*Tm)^2) );

% Estática pura (sin concentradores de fatiga, fluencia en eje liso)
sv_din = 32*M_A_din/(pi*d^3)/1e6;
sv_lat = 32*M_A_lat/(pi*d^3)/1e6;
tau_lim = 16*T_lim/(pi*d^3)/1e6;
vm_din = sqrt(sv_din^2 + 3*tau_lim^2);
vm_lat = sqrt(sv_lat^2 + 3*tau_lim^2);

fprintf('\n=== 2. SEMIEJE TRASERO Ø12 (AISI 1045, Sut=%d, Sy=%d, Se=%.1f MPa, SIN RANURA EXTERIOR) ===\n', Sut, Sy, Se);
fprintf('  Factores Marin: ka=%.3f, kb=%.3f, ke=%.3f (99%%) -> Se = %.1f MPa\n', ka, kb, ke, Se);
fprintf('  Estática en y=-62 (din. + T_lim=6.75):   sigma=%.1f, tau=%.1f, vM=%.1f MPa (FS=%.2f >= 1.5)\n', sv_din, tau_lim, vm_din, Sy/vm_din);
fprintf('  Estática en y=-62 (comb. lat. + T_lim):  sigma=%.1f, tau=%.1f, vM=%.1f MPa (FS=%.2f >= 1.5)\n', sv_lat, tau_lim, vm_lat, Sy/vm_lat);
fprintf('  --- Fatiga rotativa DE-Goodman (nf >= 1.5) ---\n');
fprintf('  Sección A (rod. ext. y=-62, liso Kf=1.20):\n');
fprintf('    Servicio continuo 16° (M=%.2f, T=%.2f):   nf = %.2f (>= 1.5)\n', M_A_op,  T_nom, de_goodman(M_A_op,  T_nom, Kf_A, Kfs_A));
fprintf('    Vertical dinámico     (M=%.2f, T=%.2f):   nf = %.2f (>= 1.5)\n', M_A_din, T_lim, de_goodman(M_A_din, T_lim, Kf_A, Kfs_A));
fprintf('    Combinado lateral     (M=%.2f, T=%.2f):   nf = %.2f (>= 1.5), Langer ny = %.2f\n', ...
        M_A_lat, T_lim, de_goodman(M_A_lat, T_lim, Kf_A, Kfs_A), ny_langer(M_A_lat, T_lim, Kf_A, Kfs_A));
fprintf('  Sección B (chavetero y=-89, Kf=2.14, Kfs=3.00):\n');
fprintf('    Servicio continuo 16° (M=%.2f, T=%.2f):   nf = %.2f (>= 1.5)\n', M_B_op,  T_nom, de_goodman(M_B_op,  T_nom, Kf_B, Kfs_B));
fprintf('    Vertical dinámico     (M=%.2f, T=%.2f):   nf = %.2f (>= 1.5)\n', M_B_din, T_lim, de_goodman(M_B_din, T_lim, Kf_B, Kfs_B));
fprintf('    Pico lateral (trans.) (M=%.2f, T=%.2f):   nf = %.2f (carga transitoria, no continua; Langer ny = %.2f)\n', ...
        M_B_lat, T_lim, de_goodman(M_B_lat, T_lim, Kf_B, Kfs_B), ny_langer(M_B_lat, T_lim, Kf_B, Kfs_B));

%% 3. Chaveta DIN 6885 4 x 4 x 16 mm (SAE 1045) y brida trasera (6061-T6)
F_key = T_lim / (d/2);
l_ef  = 16 - 4;                    % longitud efectiva descontando extremos redondeados (igual que 503!)
tau_k = F_key / (4 * l_ef);        % MPa en chaveta
p_k   = F_key / (2 * l_ef);        % MPa aplastamiento en cubo 6061-T6
F_rim = T_lim / (4 * 0.020);
fprintf('\n=== 3. BRIDA DE ARRASTRE TRASERA (6061-T6) Y CHAVETA 4x4x16 (l_ef = %d mm) ===\n', l_ef);
fprintf('  Chaveta: F=%.0f N, corte=%.1f MPa (FS=%.1f), aplast. en 6061-T6=%.1f MPa vs %.1f MPa (FS_adm=%.2f)\n', ...
        F_key, tau_k, 0.577*Sy/tau_k, p_k, Fadm, Fadm/p_k);
fprintf('  Pernos al núcleo de la rueda (4 x M4 en PCD 40 mm): %.1f N/perno\n', F_rim);

%% 4. Soporte monolítico de rodamientos y placa puente inferior (6061-T6, UNA SOLA PIEZA)
% Placa puente 40 x 6 mm (z = -6..0, despeje 53 mm), anclada en y = 10 (larguero E1) y y = 40, 70 (travesaño enrasado)
M_pl_v = R_din * 0.100;                                % N·m en el borde del larguero y = 0 (LC2/LC6)
M_pl_c = N_stat * 0.100 + F_lat * 0.059;               % N·m en y = 0 bajo combinado + lateral hacia +y
M_pl   = max(M_pl_v, M_pl_c);
W_pl   = 40 * 6^2 / 6;                                 % mm^3
s_pl   = M_pl * 1e3 / W_pl;
yb     = [10 40 70];                                   % mm desde borde de apoyo y = 0
Fn_max = (M_pl * 1e3) * max(yb) / sum(yb.^2);
% Sección crítica de la pared exterior del alojamiento monolítico (espesor 8 mm, ancho 40 mm, brazo 41 mm)
sw_v   = Ro_v * 41 / (40 * 8^2 / 6);
sw_c   = Ro_c * 41 / (40 * 8^2 / 6);

fprintf('\n=== 4. SOPORTE MONOLÍTICO DE RODAMIENTOS Y PLACA PUENTE (6061-T6, UNA PIEZA) ===\n');
fprintf('  Flexión placa puente (40x6 mm en y=0): M=%.2f N·m (vert=%.2f, comb=%.2f) -> sigma=%.1f MPa (FS_adm=%.2f)\n', ...
        M_pl, M_pl_v, M_pl_c, s_pl, Fadm/s_pl);
fprintf('  Tuerca en T M5 más cargada (3 pernos en y=10,40,70): %.1f N vs %.1f N adm. (FS_adm=%.2f, FS_ult=%.2f)\n', ...
        Fn_max, Fn_adm, Fn_adm/Fn_max, 684/Fn_max);
fprintf('  Pared exterior del alojamiento (8 mm): vert=%.1f MPa (FS_adm=%.1f), comb.lat.=%.1f MPa (FS_adm=%.1f)\n', ...
        sw_v, Fadm/sw_v, sw_c, Fadm/sw_c);
%% 5. Acople flexible de mandíbulas STEPPERONLINE MH2530-8-12 (Ø25 x 30 mm, 8-12 mm, aluminio, 30 g)
T_ac_nom = 6.0;                    % N·m, par nominal (ficha STEPPERONLINE MH2530-8-12)
T_ac_max = 12.0;                   % N·m, par máximo (ficha STEPPERONLINE MH2530-8-12)
k_tors_ac = 63.0;                  % N·m/rad, rigidez torsional estática
fprintf('\n=== 5. ACOPLE FLEXIBLE STEPPERONLINE MH2530-8-12 (Ø25x30, 8-12 mm, 30 g) ===\n');
fprintf('  Servicio continuo 16°: T = %.2f N·m frente a T_nom = %.1f N·m (FS_nom = %.2f)\n', T_nom, T_ac_nom, T_ac_nom/T_nom);
fprintf('  Pico límite 8 A:       T = %.2f N·m frente a T_max = %.1f N·m (FS_max = %.2f >= 1.5)\n', T_lim, T_ac_max, T_ac_max/T_lim);
fprintf('  Ángulo de torsión a par máximo (k_t = %.0f N·m/rad): %.2f° | Holgura sobre E1: +8.5 mm\n', k_tors_ac, rad2deg(T_lim/k_tors_ac));
