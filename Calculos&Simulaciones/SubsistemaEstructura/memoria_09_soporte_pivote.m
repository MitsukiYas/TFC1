%% MEMORIA 09 - SOPORTE DE PIVOTE DELANTERO SOLDADO EN ACERO AISI 1018 HR (v3 CONSOLIDADA)
% Rediseño soldado esbelto (torno convencional + cortes planos + soldadura MIG/TIG AWS E70XX h = 3 mm):
%   - Cargas unificadas a masa de diseño 29.0 kg (P1): R_din = 102.4 N, N_w = 82.5 N, F_lat = 49.5 N, Ts = 2.35 N·m.
%   - Cojinetes con brida GGB DP4 (pág. 14 catálogo GGB): BB0810DP4 (8x10x9.5) en K1 y BB1012DP4 (10x12x12) en F2.
%   - Separación efectiva entre centros de bujes: sep_b = 40.45 mm (apilamiento con holgura axial P6 = 0.35 mm).
%   - Mecanizado post-soldadura (P7): punteado con mandril guía; escariado Ø8 H7 / Ø12 H7, refrentado interior
%     (40.20 ± 0.05 mm) y puente servo (Ø3 H7 pasadores guía) después de soldar.
%   - Pasador inferior K2 (25.5 mm, sin DIN 471): ajuste de transición Ø8 H7/js6 + compuesto retenedor Loctite 638 (P4; antes H7/j6, Lamé FS 1.38 < 1.5).
%   - Topes mecánicos de dirección regulables a ±36° (P10): 2 pestañas soldadas en el brazo inferior + 2 x M4x25 + tuerca.
%   - Camino de carga vertical (2026-11-22): la rueda empuja K1 hacia arriba; el empuje entra a F2 por la brida del
%     BB1012DP4 (u = 45.2..46.2), es decir por el BRAZO SUPERIOR. El momento del empuje se aplica en el brazo superior.
%   - Alma de 6 mm (antes 4 mm), misma altura H = 230 mm y 5 tuercas en T. No se prolonga hasta el larguero superior:
%     la esquina del servo llega a y = -4.33 mm en z = 257 (interferencia con un alma hasta z = 260).
%     Las longitudes de brazo se conservan (el alma crece 2 mm hacia afuera: brazos reales 2 mm más cortos, conservador).
clear; clc;

% 1. Cargas unificadas desde memoria_08 (29.0 kg equiv.) y propagacion_505 (29.0 kg, bajando 16°) [P1]
R_din  = 102.4;        % N, reacción vertical dinámica por rueda delantera, LC2/LC4 de memoria_08 a masa de diseño (26.00 kg suspendidos)
N_w    = 82.5;         % N, reacción vertical estática por rueda bajando 16° (propagacion_505, 29.0 kg, elevación baja con la base de 40 mm; 2026-11-23)
mu     = 0.60;         % adherencia caucho-suelo (505)
F_lat  = mu * N_w;     % 49.50 N, fuerza lateral en el suelo
Ts     = 2.35;         % N·m, par de bloqueo del servo RDS3225 a 6.5 V
kpi    = 15.1; zg = -59; yw = -100;
yax    = @(z) yw + (z - zg)*tand(kpi);

% Pila axial exacta sobre el eje del pivote (KPI = 15.1°, origen u = 0 en centro cil. inf. F2 z = 150.0):
%   Cil. inf. F2 (Ø14xØ8 H7x12): u = -6.0..+6.0   |  BB0810DP4 brida: u = 6.0..7.0, cuerpo en K1: u = 7.0..15.5 (centro 11.25)
%   K1 cil. sup. (u = 35..45)  | holgura 0.2..0.35|  BB1012DP4 brida: u = 45.2..46.2, cuerpo en F2: u = 46.2..57.2 (centro 51.70)
u_lo_b = 11.25; u_hi_b = 51.70; sep_b = u_hi_b - u_lo_b;  % 40.45 mm
z_b_lo = 150.0 + u_lo_b*cosd(kpi);                        % 160.86 mm
z_lo_w = 139.31; z_hi_w = 193.38;                         % z de raíz de brazos en el alma (y = -4 mm; u_arm_hi = 52.2)
z_thr  = 150.0 + 45.7*cosd(kpi);                          % 194.12 mm, z de la brida del BB1012DP4 (empuje vertical real)

% Propiedades acero soldable AISI 1018 HR [Shigley Tabla A-20 y Cap. 9] y AISI 1045 (K2)
Sy       = 220.0;      % MPa, AISI 1018 HR
Sy_1045  = 310.0;      % MPa, AISI 1045 (K2)
E_ac     = 207e3;      % MPa
tau_sold = 0.40 * Sy;  % 88.0 MPa, límite AISC sobre metal base (< 0.30*482 = 144.6 MPa de E70XX)
Fnut     = 684/1.95;   % 350.8 N, tuerca en T M5 admisible (Ooznest, igual que 503)

%% 1. Fuerzas en los apoyos del pivote (perpendiculares al eje del pivote, sep. 40.45 mm)
M_v_piv  = R_din * (yax(z_b_lo) - yw);
Fh_v     = M_v_piv / sep_b;
M_c_piv  = N_w * (yax(z_b_lo) - yw) + F_lat * (z_b_lo - zg);
Fh_hi_c  = M_c_piv / sep_b;
Fh_lo_c  = Fh_hi_c - F_lat;
M_c3_piv = N_w * (yax(z_b_lo) - yw) - F_lat * (z_b_lo - zg);
Fh_hi_c3 = M_c3_piv / sep_b;
Fh_lo_c3 = -(Fh_hi_c3 + F_lat);

fprintf('=== 1. FUERZAS EN BRAZOS DIAGONALES DE F2 (29.0 kg unificado, sep. bujes = %.2f mm) ===\n', sep_b);
fprintf('  LC-V  (Vert. din. R=%.1f N):          Fh_sup = %+.1f N (-y), Fh_inf = %+.1f N (+y)\n', R_din, Fh_v, Fh_v);
fprintf('  LC-C2 (Comb. N=%.1f + Flat=+%.1f N):  Fh_sup = %+.1f N (-y), Fh_inf = %+.1f N (+y)\n', N_w, F_lat, Fh_hi_c, Fh_lo_c);

%% 2. Verificación de los brazos diagonales (16 x 6 mm), labio inferior (24 x 4 mm) y soldaduras de filete (h = 3 mm)
b_br = 16; t_br = 6;
L_lo = 34.02; L_hi = 17.94;             % mm, desde alma (y = -4) al OD del cilindro (Ø14 inf, Ø18 sup)
Fax_v = R_din * cosd(kpi);
Fax_c = N_w * cosd(kpi);
s_lo_v = Fax_v * L_lo / (b_br*t_br^2/6) + Fh_v / (b_br*t_br);
s_lo_c = Fax_c * L_lo / (b_br*t_br^2/6) + Fh_lo_c / (b_br*t_br);
s_hi_v = Fax_v * L_hi / (b_br*t_br^2/6) + Fh_v / (b_br*t_br);                              % empuje vertical por el brazo superior
s_hi_c = Fax_c * L_hi / (b_br*t_br^2/6) + Ts*1e3 / (t_br*b_br^2/6) + Fh_hi_c / (b_br*t_br);
s_lab  = R_din * 10 / (24*4^2/6);

hw = 3.0; tw = 0.707 * hw;
Aw = tw * 2 * (b_br + t_br);
Sw_u = tw * (t_br^2 * (3*b_br + t_br) / 6) / (t_br/2);
Sw_x = tw * (b_br^2 * (3*t_br + b_br) / 6) / (b_br/2);
tau_w_lo = hypot(Fax_v / Aw, Fax_v * L_lo / Sw_u + Fh_lo_c / Aw);
tau_w_hi = hypot(Fax_c / Aw, Fax_c * L_hi / Sw_u + Fh_hi_c / Aw) + (Ts * 1e3 / Sw_x);

fprintf('\n=== 2. BRAZOS DIAGONALES (16x6 mm), LABIO (24x4 mm) Y SOLDADURAS (h=3 mm, E70XX) ===\n');
fprintf('  Brazo inferior (vert. din.):   sigma = %.1f MPa vs Sy=%.0f (FS = %.2f >= 1.5)\n', s_lo_v, Sy, Sy/s_lo_v);
fprintf('  Brazo inferior (comb. lat.):   sigma = %.1f MPa vs Sy=%.0f (FS = %.2f >= 1.5)\n', s_lo_c, Sy, Sy/s_lo_c);
fprintf('  Brazo superior (vert. din.):   sigma = %.1f MPa vs Sy=%.0f (FS = %.2f >= 1.5)\n', s_hi_v, Sy, Sy/s_hi_v);
fprintf('  Brazo superior (vert.+servo+lat.): sigma = %.1f MPa vs Sy=%.0f (FS = %.2f >= 1.5)\n', s_hi_c, Sy, Sy/s_hi_c);
fprintf('  Labio inferior (24x4 mm):      sigma = %.1f MPa vs Sy=%.0f (FS = %.2f >= 1.5)\n', s_lab, Sy, Sy/s_lab);
fprintf('  Soldadura filete h=3 mm brazo inf.: tau = %.1f MPa vs %.1f adm. AISC (FS = %.2f)\n', tau_w_lo, tau_sold, tau_sold/tau_w_lo);
fprintf('  Soldadura filete h=3 mm brazo sup.: tau = %.1f MPa vs %.1f adm. AISC (FS = %.2f)\n', tau_w_hi, tau_sold, tau_sold/tau_w_hi);

%% 3. Verificación elástica con contacto unilateral de las tuercas en T M5 (alma 24x6 mm, H=230 mm, 5 tuercas)
b_alma = 24;
configs = {
    'ANTERIOR: Acero 24x4 mm, 5 tuercas (z=10,60,110,175,215; H=230)', [10 60 110 175 215], 230, 4;
    'ADOPTADA: Acero 24x6 mm, 5 tuercas (z=10,60,110,175,215; H=230)', [10 60 110 175 215], 230, 6;
};
load_cases = {
    'LC-V  (Vert. din. R=102.4 N)',            R_din, Fh_v,     -Fh_v;
    'LC-C2 (N=82.5 + Flat=+49.5 N hacia +y)',  N_w,   Fh_hi_c,  -Fh_lo_c;
    'LC-C3 (N=82.5 + Flat=-49.5 N hacia -y)',  N_w,   Fh_hi_c3, +Fh_lo_c3;
};

fprintf('\n=== 3. VERIFICACIÓN DE TUERCAS EN T M5 (F_adm = %.1f N, Ooznest 684/1.95) ===\n', Fnut);
for ic = 1:size(configs,1)
    cname = configs{ic,1}; zbolts = configs{ic,2}; H = configs{ic,3}; t_al = configs{ic,4};
    Ft_servo = Ts*1e3 / 10 / numel(zbolts);
    fprintf('\n--- %s (Ft_servo = %.1f N/tuerca) ---\n', cname, Ft_servo);
    for il = 1:size(load_cases,1)
        lname = load_cases{il,1}; Rv = load_cases{il,2}; Fhi = load_cases{il,3}; Flo = load_cases{il,4};
        [Fb, s_alma] = resolver_alma(H, zbolts, E_ac, b_alma, t_al, z_lo_w, z_hi_w, Rv, -yax(z_thr)-t_al/2, Fhi, Flo);
        Ftot = max(Fb) + Ft_servo;
        [~, ibmax] = max(Fb);
        fprintf('  %-38s | Max (z=%3d): %5.1f + %4.1f = %5.1f N (FS_adm=%.2f, FS_ult=%.2f) | sigma_alma=%.1f MPa (FS=%.1f)\n', ...
            lname, zbolts(ibmax), max(Fb), Ft_servo, Ftot, Fnut/Ftot, 684/Ftot, s_alma, Sy/s_alma);
        fprintf('     Detalle tuercas [N]: %s\n', mat2str(round(Fb',1)));
    end
end

%% 4. Ajuste del pasador inferior K2 en F2 (P4: Ø8 H7/js6 + Loctite 638) y topes mecánicos ±36° (P10)
% Lamé acero-acero para Ø8 H7 (0/+15 um) / js6 (±4.5 um) -> interferencia máx 4.5 um, juego máx 19.5 um (lo llena el Loctite 638)
d_k2 = 8.0; D_k2 = 14.0; L_k2 = 12.0; delta_k2_max = 0.0045;
p_k2_max = E_ac * delta_k2_max / (2*d_k2) * (1 - (d_k2/D_k2)^2);
st_k2 = p_k2_max * (D_k2^2 + d_k2^2)/(D_k2^2 - d_k2^2);
vm_k2_hub = sqrt(st_k2^2 + p_k2_max^2 + st_k2*p_k2_max);
% Retención química anaeróbica Loctite 638 (tau_nom >= 25 MPa típico, conservador 15 MPa en montaje taller):
A_adh_k2 = pi * d_k2 * L_k2;           % 301.6 mm^2
F_ret_k2 = 15.0 * A_adh_k2;            % 4524 N

% Topes mecánicos regulables a ±36° (2 x pestaña soldada x=±8..±21, v=-9.5..+12.5, M4x25 en x=±17.5):
% Punta del M4 en v = -11.84 mm (voladizo 2.34 mm desde cara v=-9.5): libre en ±35°, contacta en ±36°!
r_stop = hypot(7.0, 20.09);            % 21.27 mm
F_stop = Ts*1e3 / r_stop;              % 110.5 N bajo bloqueo total del servo (2.35 N·m)
% Componentes en (x, v) al ángulo 36° (dirección tangencial = (+0.571, +0.821)):
Fv_ax = 0.821 * F_stop; Fx_fl = 0.571 * F_stop;
d_m4_r = 3.242; A_m4 = pi/4*d_m4_r^2; S_m4 = pi/32*d_m4_r^3;
s_m4 = Fv_ax/A_m4 + (Fx_fl * 2.34)/S_m4;
tau_m4 = 1.333 * Fx_fl / A_m4;
vm_m4 = hypot(s_m4, sqrt(3)*tau_m4);   % vs Sy_A2_70 = 450 MPa
% Pestaña 6 mm de espesor (u = 6 mm, voladizo x = 17.5 - 8 = 9.5 mm desde brazo, ancho v = 22 mm):
s_tab = (F_stop * 9.5) / (22.0 * 6.0^2 / 6.0);

fprintf('\n=== 4. FIJACIÓN K2 (Ø8 H7/js6 + LOCTITE 638) Y TOPES MECÁNICOS ±36° (2 x M4x25) ===\n');
fprintf('  Lamé K2 máx (4.5 um en cil. Ø14xØ8): vM_cil = %.1f MPa vs Sy=%.0f (FS = %.2f) | Retención Loctite (15 MPa): %.0f N vs Fax=%.1f N (FS=%.0f)\n', ...
    vm_k2_hub, Sy, Sy/vm_k2_hub, F_ret_k2, Fax_v, F_ret_k2/Fax_v);
fprintf('  Tope M4x25 en ±36° (r=%.2f mm, F=%.1f N, voladizo 2.34 mm): vM_M4 = %.1f MPa vs 450 (FS = %.2f) | Pestaña = %.1f MPa (FS = %.1f)\n', ...
    r_stop, F_stop, vm_m4, 450.0/vm_m4, s_tab, Sy/s_tab);

%% 5. Masa exacta del soporte soldado F2 con pestañas tope (AISI 1018, rho = 7.85 g/cm^3)
rho = 7.85e-3;
t_al = 6; H_al = 230;
V_alma = 24 * t_al * (H_al + t_al) + 24 * 20 * t_al;
V_br   = 16 * 6 * (L_lo + L_hi);
V_cyl  = (pi/4)*(14^2 - 8^2)*12 + (pi/4)*(18^2 - 12^2)*12;
V_srv  = (44*18 - pi/4*18^2) * 4;
V_tabs = 2 * (13*8.5*6 + 9*13.5*6);
m_g    = (V_alma + V_br + V_cyl + V_srv + V_tabs) * rho;
fprintf('\nMasa nominal soporte soldado F2 con pestañas tope (AISI 1018 HR): %.0f g por lado (%.3f kg el par)\n', m_g, 2*m_g/1e3);

function [Fb, s_max] = resolver_alma(H, zbolts, E, b, t, z_lo, z_hi, Rv, lever_v, F_hi, F_lo)
    zs = unique(round([0:5:H, zbolts, z_lo, z_hi], 2));
    n = numel(zs); I = b * t^3 / 12; K = zeros(2*n);
    for e = 1:n-1
        L = zs(e+1) - zs(e);
        ke = (E*I/L^3) * [12 6*L -12 6*L; 6*L 4*L^2 -6*L 2*L^2; -12 -6*L 12 -6*L; 6*L 2*L^2 -6*L 4*L^2];
        d = [2*e-1, 2*e, 2*e+1, 2*e+2]; K(d,d) = K(d,d) + ke;
    end
    k_bolt = 6.0e4; k_cont = 5.0e5;
    F = zeros(2*n,1);
    [~, ilo] = min(abs(zs - z_lo)); [~, ihi] = min(abs(zs - z_hi));
    F(2*ilo - 1) = F(2*ilo - 1) + F_lo;
    F(2*ihi)     = F(2*ihi)     + Rv * lever_v;   % empuje vertical por la brida del BB1012DP4 (brazo superior)
    F(2*ihi - 1) = F(2*ihi - 1) + F_hi;
    ib = arrayfun(@(zb) find(abs(zs - zb) < 1e-3, 1), zbolts);
    contact = true(n,1);
    for it = 1:40
        Ka = K;
        for i = 1:n, if contact(i), Ka(2*i-1, 2*i-1) = Ka(2*i-1, 2*i-1) + k_cont; end, end
        for j = 1:numel(ib), i = ib(j); Ka(2*i-1, 2*i-1) = Ka(2*i-1, 2*i-1) + k_bolt; end
        u = Ka \ F; w = u(1:2:end); new_contact = (w <= 0);
        if isequal(new_contact, contact), break; end
        contact = new_contact;
    end
    Fb = max(0, k_bolt * w(ib));
    Mmax = 0;
    for e = 1:n-1
        L = zs(e+1) - zs(e);
        ke = (E*I/L^3) * [12 6*L -12 6*L; 6*L 4*L^2 -6*L 2*L^2; -12 -6*L 12 -6*L; 6*L 2*L^2 -6*L 4*L^2];
        d = [2*e-1, 2*e, 2*e+1, 2*e+2]; fe = ke * u(d);
        Mmax = max([Mmax, abs(fe(2)), abs(fe(4))]);
    end
    s_max = Mmax / (b * t^2 / 6);
end
