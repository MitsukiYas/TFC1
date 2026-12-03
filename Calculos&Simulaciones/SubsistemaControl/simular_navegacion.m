%% SIMULAR_NAVEGACION  Simulación del subsistema de navegación autónoma (Sección 7.4.4).
% Evalúa el seguimiento de trayectoria Pure Pursuit y la fusión sensorial EKF
% (odometría de encoders + BNO055 + GNSS SAM-M8Q) sobre un circuito combinado de
% planta fotovoltaica: dos pasillos paralelos de 40 m separados 6.0 m, giro en U
% en cabecera (dos vértices de 90° en la polilínea de waypoints), error lateral
% inicial de 0.50 m y paradas de medición.
%
% Reutiliza los parámetros físicos y de control de parametros_traccion.m.
% Genera:
%   - Nav_Barrido_kdd.png   (Experimento 1: barrido de k_dd = 0.6, 1.0, 1.6 s)
%   - Nav_Fusion_EKF.png    (Experimento 2: EKF vs. odometría vs. GNSS crudo + perfil v)
%   - resultados_navegacion.txt

clear; clc; close all;
carpeta = fileparts(mfilename('fullpath'));
if isempty(carpeta), carpeta = pwd; end
cd(carpeta);

[KT, PT] = parametros_traccion();

archivo = fullfile(carpeta, 'resultados_navegacion.txt');
if exist(archivo, 'file'), delete(archivo); end
global FID_NAV;
FID_NAV = fopen(archivo, 'w', 'n', 'UTF-8');

rep('SIMULACIÓN DEL SUBSISTEMA DE NAVEGACIÓN AUTÓNOMA (SECCIÓN 7.4.4)\n');
rep('Generado: %s\n\n', datestr(now));

%% ---------------- Parámetros del vehículo y sensores ----------------
P.Le        = PT.L;                     % 0.410 m
P.bw        = PT.t;                     % 0.600 m (ancho de vía)
P.ancho_tot = PT.t + 0.040;             % 0.640 m (vía + neumáticos)
P.r         = PT.r;                     % 0.100 m
P.Rmin      = PT.Rmin;                  % 0.859 m
P.delta_max = atan(P.Le / P.Rmin);      % 25.53° en eje equivalente
P.v_nom     = PT.v_nom;                 % 1.0 m/s
P.a_ref     = PT.a_ref;                 % 0.30 m/s^2
P.tau_cl    = KT.tau_cl;                % 0.20 s (lazo cerrado velocidad)
P.Ts        = KT.Ts;                    % 0.020 s (50 Hz)
P.w_delta   = deg2rad(PT.w_servo) * (P.delta_max / deg2rad(PT.d_i_max)); % tasa equiv. de delta
P.cuentas   = PT.cuentas;               % 2278 cuentas/vuelta rueda
P.ds_cuenta = 2*pi*P.r / P.cuentas;     % 0.276 mm/cuenta

% Límite de velocidad en curva v_lim(R) a tensión nominal (>= 24.2 V)
P.w_max_nom = (KT.V_mot - KT.R * KT.I_plano) / KT.ke; % rad/s (118 rpm -> 1.236 m/s)

% Gestión de waypoints y lookahead (Secciones 7.4.1 y 7.4.3)
P.ld_min    = 0.60;                     % m
P.ld_max    = 1.80;                     % m
P.r_llegada = 0.25;                     % m
P.t_parada  = 5.0;                      % s (ventana de muestreo en punto de medición)

% Errores realistas de planta y sensores (Sección 7.4.2 y Cap. 6)
P.slip_real      = 0.020;               % 2.0 % deslizamiento longitudinal en plano (S1)
P.bias_delta_odo = deg2rad(0.15);       % sesgo mecánico residual en cero de dirección (0.15°)
P.sigma_bno      = deg2rad(0.5);        % BNO055: 0.5° a 50 Hz
P.cep50_gnss     = 2.5;                 % SAM-M8Q: 2.5 m CEP 50% a 1 Hz
P.sigma_gnss     = P.cep50_gnss / sqrt(2*log(2)); % ~2.123 m por eje (Rayleigh 2D)
P.gnss_period    = 1.0;                 % s (1 Hz)

% Covarianzas de sintonización del EKF (V_odo contempla deslizamiento y rodadura)
P.ekf_sigma_ds0  = 0.008;               % m por paso de 20 ms
P.ekf_sigma_ds   = 0.25;                % factor proporcional al avance |ds|
P.ekf_sigma_dpsi = deg2rad(0.5);        % rad por paso de 20 ms
P.ekf_sigma_bno  = P.sigma_bno;         % rad
P.ekf_sigma_gnss = P.sigma_gnss;        % m

% Escenario de planta fotovoltaica: 2 pasillos de 40 m separados 6.0 m + giro en U en cabecera
P.ancho_pasillo  = 6.0;                 % m (rango planta: 5 a 9 m)
P.holgura_6m     = (6.0 - P.ancho_tot)/2; % 2.68 m
P.holgura_5m     = (5.0 - P.ancho_tot)/2; % 2.18 m
[wp, wp_medir]   = construir_circuito_pv(40.0, 6.0);
P.wp             = wp;
P.wp_medir       = wp_medir;
P.pose0          = [0.0; -0.50; 0.0];   % error lateral inicial de -0.50 m

rep('Parámetros clave:\n');
rep('  Le = %.3f m, R_min = %.3f m, delta_max = %.2f deg, v_nom = %.2f m/s, a_ref = %.2f m/s^2\n', ...
    P.Le, P.Rmin, rad2deg(P.delta_max), P.v_nom, P.a_ref);
rep('  ld_min = %.2f m, ld_max = %.2f m, r_llegada = %.2f m, d_freno(1 m/s) = %.2f m\n', ...
    P.ld_min, P.ld_max, P.r_llegada, P.v_nom^2/(2*P.a_ref));
rep('  GNSS SAM-M8Q: CEP50 = %.2f m -> sigma_xy = %.3f m (1 Hz); BNO055: %.2f deg (50 Hz); slip = %.1f %%\n', ...
    P.cep50_gnss, P.sigma_gnss, rad2deg(P.sigma_bno), 100*P.slip_real);
rep('  Circuito PV: 2 pasillos x 40 m, separación 6.0 m (cabecera rectangular), longitud = %.2f m, pose0 = (0, -0.50 m, 0 deg)\n', ...
    longitud_ruta(wp));
rep('  Holgura lateral disponible: %.2f m (pasillo 6 m), %.2f m (pasillo mínimo 5 m)\n\n', ...
    P.holgura_6m, P.holgura_5m);

%% ========================================================================
%  EXPERIMENTO 1: Barrido de k_dd in {0.6, 1.0, 1.6} s
%  Parte A: condiciones nominales (pose exacta) -> compromiso geométrico puro
%  Parte B: con EKF y sensores reales (N = 30 Monte Carlo) -> sensibilidad al ruido
%% ========================================================================
rep('=== EXPERIMENTO 1: Sintonización de k_dd ===\n');
kdd_vals = [0.6, 1.0, 1.6];
res_nom  = cell(1, numel(kdd_vals));
res_ekf1 = cell(1, numel(kdd_vals));

rep('--- Parte A: Condiciones nominales (pose exacta, sin ruido de sensores) ---\n');
for i = 1:numel(kdd_vals)
    res_nom{i} = ejecutar_simulacion(P, kdd_vals(i), 'ideal', 42);
    m = res_nom{i}.met;
    rep('  k_dd = %.1f s: e_lat RMS = %.3f m | sobrepico conv. = %.3f m | recorte esquina = %.3f m | v_min cabecera = %.3f m/s | delta máx = %.2f deg | |ddelta| RMS = %.2f deg/s | T = %.1f s\n', ...
        kdd_vals(i), m.elat_rms, m.sobrepico_ini, m.recorte_esq, m.v_min_cab, m.delta_max, m.ddelta_rms, m.t_total);
end

rep('\n--- Parte B: Con fusión sensorial EKF (semilla 42 + Monte Carlo N = 30) ---\n');
N_mc = 30;
for i = 1:numel(kdd_vals)
    res_ekf1{i} = ejecutar_simulacion(P, kdd_vals(i), 'ekf', 42);
    tmp = zeros(N_mc, 5);
    for s = 1:N_mc
        r_mc = ejecutar_simulacion(P, kdd_vals(i), 'ekf', 100 + s);
        tmp(s, 1) = r_mc.met.elat_rms;
        tmp(s, 2) = r_mc.met.elat_max_global;
        tmp(s, 3) = r_mc.met.recorte_esq;
        tmp(s, 4) = r_mc.met.ddelta_rms;
        tmp(s, 5) = r_mc.met.elat_max_global < P.holgura_5m;
    end
    rep('  k_dd = %.1f s (MC N=%d): e_lat RMS = %.3f +/- %.3f m | e_lat máx = %.3f +/- %.3f m | recorte esq. = %.3f m | |ddelta| RMS = %.2f deg/s | dentro holgura 5 m = %.0f %%\n', ...
        kdd_vals(i), N_mc, mean(tmp(:,1)), std(tmp(:,1)), mean(tmp(:,2)), std(tmp(:,2)), ...
        mean(tmp(:,3)), mean(tmp(:,4)), 100*mean(tmp(:,5)));
end

% Figura 1: Nav_Barrido_kdd.png
fig1 = figure('Name', 'Nav_Barrido_kdd', 'Position', [80 60 1000 760]);
tl1 = tiledlayout(fig1, 3, 2, 'TileSpacing', 'compact', 'Padding', 'compact');
colores = {[0.85 0.33 0.10], [0.00 0.45 0.74], [0.47 0.67 0.19]};
estilos = {'--', '-', '-.'};
etiquetas = {'k_{dd} = 0.6 s', 'k_{dd} = 1.0 s (seleccionado)', 'k_{dd} = 1.6 s'};
idx_m = find(wp_medir == 1);

% Panel superior (ancho completo): Circuito completo nominal
ax1 = nexttile(tl1, [1 2]);
plot(ax1, wp(:,1), wp(:,2), 'k:', 'LineWidth', 1.4, 'DisplayName', 'Ruta de referencia'); hold(ax1, 'on');
for i = 1:numel(kdd_vals)
    r = res_nom{i};
    plot(ax1, r.x, r.y, 'Color', colores{i}, 'LineStyle', estilos{i}, 'LineWidth', 1.5, 'DisplayName', etiquetas{i});
end
plot(ax1, wp(idx_m, 1), wp(idx_m, 2), 'ko', 'MarkerFaceColor', 'w', 'MarkerSize', 6.5, 'DisplayName', 'Puntos de medición / fin');
grid(ax1, 'on'); xlim(ax1, [-1.5 42.0]); ylim(ax1, [-1.5 7.5]);
xlabel(ax1, 'x (Este) [m]'); ylabel(ax1, 'y (Norte) [m]');
title(ax1, 'Trayectoria en el circuito fotovoltaico (condiciones nominales)');
legend(ax1, 'Location', 'southoutside', 'Orientation', 'horizontal', 'NumColumns', 5);

% Panel medio izq: Zoom convergencia inicial
ax2 = nexttile(tl1);
plot(ax2, wp(:,1), wp(:,2), 'k:', 'LineWidth', 1.3); hold(ax2, 'on');
for i = 1:numel(kdd_vals)
    r = res_nom{i};
    plot(ax2, r.x, r.y, 'Color', colores{i}, 'LineStyle', estilos{i}, 'LineWidth', 1.5);
end
grid(ax2, 'on'); xlim(ax2, [-0.3 10.5]); ylim(ax2, [-0.60 0.22]);
xlabel(ax2, 'x [m]'); ylabel(ax2, 'y [m]');
title(ax2, 'Convergencia desde error lateral inicial (-0.50 m)');

% Panel medio der: Zoom giro en cabecera (recorte de esquinas)
ax3 = nexttile(tl1);
plot(ax3, wp(:,1), wp(:,2), 'k:', 'LineWidth', 1.3); hold(ax3, 'on');
for i = 1:numel(kdd_vals)
    r = res_nom{i};
    plot(ax3, r.x, r.y, 'Color', colores{i}, 'LineStyle', estilos{i}, 'LineWidth', 1.5);
end
grid(ax3, 'on'); axis(ax3, 'equal'); xlim(ax3, [36.5 41.2]); ylim(ax3, [-0.5 6.5]);
xlabel(ax3, 'x [m]'); ylabel(ax3, 'y [m]');
title(ax3, 'Detalle del giro en cabecera (recorte de esquinas)');

% Panel inferior izq: Error lateral con EKF (semilla 42)
ax4 = nexttile(tl1);
for i = 1:numel(kdd_vals)
    r = res_ekf1{i};
    plot(ax4, r.t, r.e_lat, 'Color', colores{i}, 'LineStyle', estilos{i}, 'LineWidth', 1.25); hold(ax4, 'on');
end
grid(ax4, 'on'); xlabel(ax4, 'Tiempo [s]'); ylabel(ax4, 'Error lateral e_{lat} [m]');
title(ax4, 'Error lateral real con fusión EKF (semilla 42)');
ylim(ax4, [-1.1 1.1]);

% Panel inferior der: Consigna de dirección con EKF (semilla 42)
ax5 = nexttile(tl1);
for i = 1:numel(kdd_vals)
    r = res_ekf1{i};
    plot(ax5, r.t, rad2deg(r.delta_cmd), 'Color', colores{i}, 'LineStyle', estilos{i}, 'LineWidth', 1.15); hold(ax5, 'on');
end
yline(ax5,  rad2deg(P.delta_max), 'k:', 'LineWidth', 1.0);
yline(ax5, -rad2deg(P.delta_max), 'k:', 'LineWidth', 1.0);
grid(ax5, 'on'); xlabel(ax5, 'Tiempo [s]'); ylabel(ax5, 'Dirección \delta [°]');
title(ax5, 'Consigna de dirección con fusión EKF (semilla 42)');
ylim(ax5, [-28 28]);

guardar(fig1, 'Nav_Barrido_kdd');

%% ========================================================================
%  EXPERIMENTO 2: Comparación de estimación de pose con k_dd = 1.0 s
%  1) EKF (odometría + BNO055 + GNSS 1 Hz)
%  2) Solo odometría (dead reckoning sin BNO055 ni GNSS)
%  3) GNSS crudo (1 Hz ZOH) + BNO055
%% ========================================================================
kdd_sel = 1.0;
rep('\n=== EXPERIMENTO 2: Fusión sensorial EKF vs. odometría pura vs. GNSS crudo (k_dd = %.1f s) ===\n', kdd_sel);

r_ekf  = ejecutar_simulacion(P, kdd_sel, 'ekf',  42);
r_odo  = ejecutar_simulacion(P, kdd_sel, 'odo',  42);
r_gnss = ejecutar_simulacion(P, kdd_sel, 'gnss', 42);

modos = {'EKF (odometría + BNO055 + GNSS)', r_ekf; ...
         'Solo odometría (sin GNSS ni BNO055)', r_odo; ...
         'GNSS crudo (1 Hz) + BNO055', r_gnss};

for k = 1:size(modos, 1)
    r = modos{k, 2};
    m = r.met;
    rep('  %s (semilla 42):\n', modos{k, 1});
    rep('     e_lat real RMS = %.3f m | e_lat real máx = %.3f m | error pos. estimación RMS = %.3f m\n', ...
        m.elat_rms, m.elat_max_global, m.epos_est_rms);
    rep('     delta RMS = %.2f deg | |ddelta| RMS = %.2f deg/s | v_min cabecera = %.3f m/s | error parada = [%.2f, %.2f, %.2f] m | T = %.1f s\n', ...
        m.delta_rms, m.ddelta_rms, m.v_min_cab, m.err_parada(1), m.err_parada(2), m.err_parada(3), m.t_total);
end

% Monte Carlo N = 30 para Experimento 2 (mismas semillas 101..130 que Experimento 1)
rep('\n--- Estadística Monte Carlo Experimento 2 (N = %d corridas, k_dd = %.1f s) ---\n', N_mc, kdd_sel);
nombres_mc = {'ekf', 'odo', 'gnss'};
etq_mc     = {'EKF', 'Solo odometría', 'GNSS crudo + BNO055'};
for k = 1:3
    M = zeros(N_mc, 6);
    for s = 1:N_mc
        rr = ejecutar_simulacion(P, kdd_sel, nombres_mc{k}, 100 + s);
        M(s, 1) = rr.met.elat_rms;
        M(s, 2) = rr.met.elat_max_global;
        M(s, 3) = rr.met.epos_est_rms;
        M(s, 4) = rr.met.ddelta_rms;
        M(s, 5) = rr.met.elat_max_global < P.holgura_5m;
        M(s, 6) = rr.met.elat_max_global < P.holgura_6m;
    end
    rep('  %-20s: e_lat RMS = %.3f +/- %.3f m | e_lat máx = %.3f +/- %.3f m (p95 = %.3f m) | e_est RMS = %.3f m | |ddelta| RMS = %.2f deg/s | OK(5m) = %.0f%% | OK(6m) = %.0f%%\n', ...
        etq_mc{k}, mean(M(:,1)), std(M(:,1)), mean(M(:,2)), std(M(:,2)), prctile(M(:,2), 95), ...
        mean(M(:,3)), mean(M(:,4)), 100*mean(M(:,5)), 100*mean(M(:,6)));
end

% Figura 2: Nav_Fusion_EKF.png
fig2 = figure('Name', 'Nav_Fusion_EKF', 'Position', [80 40 1000 840]);
tl2 = tiledlayout(fig2, 3, 1, 'TileSpacing', 'compact', 'Padding', 'compact');

% Panel 1: Trayectorias 2D reales (límites dinámicos para no recortar ninguna curva)
ax1 = nexttile(tl2);
plot(ax1, wp(:,1), wp(:,2), 'k:', 'LineWidth', 1.4, 'DisplayName', 'Ruta de referencia'); hold(ax1, 'on');
plot(ax1, r_ekf.gnss_log(:,1), r_ekf.gnss_log(:,2), '.', 'Color', [0.76 0.76 0.76], 'MarkerSize', 5.5, 'DisplayName', 'Muestras GNSS (1 Hz)');
plot(ax1, r_gnss.x, r_gnss.y, '-', 'Color', [0.85 0.33 0.10], 'LineWidth', 1.15, 'DisplayName', 'GNSS crudo + BNO055');
plot(ax1, r_odo.x,  r_odo.y,  '--', 'Color', [0.47 0.67 0.19], 'LineWidth', 1.45, 'DisplayName', 'Solo odometría');
plot(ax1, r_ekf.x,  r_ekf.y,  '-', 'Color', [0.00 0.45 0.74], 'LineWidth', 1.85, 'DisplayName', 'Fusión EKF (seleccionada)');
plot(ax1, wp(idx_m, 1), wp(idx_m, 2), 'ko', 'MarkerFaceColor', 'w', 'MarkerSize', 6.5, 'DisplayName', 'Puntos de medición / fin');
all_x = [wp(:,1); r_ekf.x; r_odo.x; r_gnss.x];
all_y = [wp(:,2); r_ekf.y; r_odo.y; r_gnss.y];
grid(ax1, 'on');
xlim(ax1, [min(all_x) - 2.0, max(all_x) + 2.0]);
ylim(ax1, [min(all_y) - 1.8, max(all_y) + 1.8]);
xlabel(ax1, 'x (Este) [m]'); ylabel(ax1, 'y (Norte) [m]');
title(ax1, 'Trayectoria real seguida según el estimador de pose (k_{dd} = 1.0 s)');
legend(ax1, 'Location', 'southoutside', 'Orientation', 'horizontal', 'NumColumns', 3);

% Panel 2: Error lateral absoluto respecto a la ruta + banda de holgura (sin recortar picos ni solapar leyenda)
ax2 = nexttile(tl2);
plot(ax2, r_gnss.t, abs(r_gnss.e_lat), '-', 'Color', [0.85 0.33 0.10], 'LineWidth', 1.1, 'DisplayName', 'GNSS crudo + BNO055'); hold(ax2, 'on');
plot(ax2, r_odo.t,  abs(r_odo.e_lat),  '--', 'Color', [0.47 0.67 0.19], 'LineWidth', 1.4, 'DisplayName', 'Solo odometría');
plot(ax2, r_ekf.t,  abs(r_ekf.e_lat),  '-', 'Color', [0.00 0.45 0.74], 'LineWidth', 1.65, 'DisplayName', 'Fusión EKF');
yline(ax2, P.holgura_5m, 'k--', 'LineWidth', 1.1, 'DisplayName', sprintf('Holgura pasillo mínimo 5 m (%.2f m)', P.holgura_5m));
e_max_plot = max([max(abs(r_gnss.e_lat(r_gnss.t <= 120))), max(abs(r_odo.e_lat)), max(abs(r_ekf.e_lat))]);
grid(ax2, 'on'); xlabel(ax2, 'Tiempo [s]'); ylabel(ax2, '|e_{lat}| [m]');
xlim(ax2, [0 120]); ylim(ax2, [0, ceil(e_max_plot + 1.5)]);
title(ax2, 'Error lateral absoluto respecto a la ruta de referencia');
legend(ax2, 'Location', 'northwest', 'NumColumns', 2);

% Panel 3: Perfil longitudinal de velocidad y distancia de anticipación l_d (corrida EKF)
ax3 = nexttile(tl2);
yyaxis(ax3, 'left');
plot(ax3, r_ekf.t, r_ekf.v_cmd, 'k--', 'LineWidth', 1.1, 'DisplayName', 'Consigna v*'); hold(ax3, 'on');
plot(ax3, r_ekf.t, r_ekf.v, '-', 'Color', [0.00 0.45 0.74], 'LineWidth', 1.5, 'DisplayName', 'Velocidad real v');
ylabel(ax3, 'Velocidad [m/s]'); ylim(ax3, [-0.05 1.25]);
yyaxis(ax3, 'right');
plot(ax3, r_ekf.t, r_ekf.ld, ':', 'Color', [0.85 0.33 0.10], 'LineWidth', 1.45, 'DisplayName', 'Anticipación l_d');
ylabel(ax3, 'l_d [m]'); ylim(ax3, [0.45 1.25]);
grid(ax3, 'on'); xlabel(ax3, 'Tiempo [s]'); xlim(ax3, [0 120]);
title(ax3, 'Perfil longitudinal con paradas de medición (5 s), reducción en curva y escalado de l_d (EKF)');
legend(ax3, 'Location', 'southeast', 'Orientation', 'horizontal');

guardar(fig2, 'Nav_Fusion_EKF');

fclose(FID_NAV); FID_NAV = [];
fprintf('\nReporte guardado en: %s\n', archivo);

%% ========================================================================
%  FUNCIONES AUXILIARES
%% ========================================================================

function [wp, medir] = construir_circuito_pv(L_pasillo, sep)
% Circuito de dos pasillos paralelos de longitud L_pasillo separados 'sep',
% con giro en U en cabecera definido por los vértices de la polilínea.
wp = [0,         0;
      L_pasillo/2, 0;
      L_pasillo, 0;
      L_pasillo, sep;
      L_pasillo/2, sep;
      0,         sep];
medir = [0; 1; 0; 0; 1; 1]; % paradas en mitad de cada pasillo y cierre final
end

function L = longitud_ruta(wp)
d = diff(wp, 1, 1);
L = sum(hypot(d(:,1), d(:,2)));
end

function res = ejecutar_simulacion(P, kdd, modo, semilla)
rng(semilla, 'twister');

Ts   = P.Ts;
Nmax = round(160 / Ts);
wp   = P.wp;

% Estado real del vehículo
x     = P.pose0(1);
y     = P.pose0(2);
psi   = P.pose0(3);
v     = 0.0;
delta = 0.0;

% Estado estimado
xhat  = [x; y; psi];
P_cov = diag([0.25^2, 0.25^2, deg2rad(2.0)^2]);

% Control de waypoints y paradas
seg_idx     = 1;
stop_idx    = find(P.wp_medir == 1);
next_stop_k = 1;
en_parada   = false;
t_parada_el = 0.0;
err_parada  = nan(1, numel(stop_idx));

% Temporizador GNSS 1 Hz
gnss_steps = round(P.gnss_period / Ts);
gnss_meas  = [x; y];

% Prealocación
t_log      = zeros(Nmax, 1);
x_log      = zeros(Nmax, 1);
y_log      = zeros(Nmax, 1);
psi_log    = zeros(Nmax, 1);
xhat_log   = zeros(Nmax, 3);
v_log      = zeros(Nmax, 1);
vcmd_log   = zeros(Nmax, 1);
delta_log  = zeros(Nmax, 1);
ld_log     = zeros(Nmax, 1);
elat_log   = zeros(Nmax, 1);
gnss_log   = [];

v_cmd_prev = 0.0;
fin_k      = Nmax;

for k = 1:Nmax
    t = (k - 1) * Ts;

    % ---- 1. Lectura de sensores y estimación de pose ----
    if k == 1
        ds_odo   = 0.0;
        dpsi_odo = 0.0;
    else
        ds_real    = v * Ts;
        ds_rueda   = ds_real / (1 - P.slip_real);
        ds_rueda_q = round(ds_rueda / P.ds_cuenta) * P.ds_cuenta;
        ds_odo     = ds_rueda_q * (1 + 0.005*randn());
        dpsi_odo   = (ds_odo / P.Le) * tan(delta + P.bias_delta_odo) + 0.0015*abs(ds_odo)*randn();
    end

    psi_bno  = wrap_pi(psi + P.sigma_bno * randn());
    hay_gnss = (mod(k - 1, gnss_steps) == 0);
    if hay_gnss
        gnss_meas = [x + P.sigma_gnss * randn(); y + P.sigma_gnss * randn()];
        gnss_log(end+1, :) = gnss_meas'; %#ok<AGROW>
    end

    switch modo
        case 'ideal'
            xhat = [x; y; psi];
        case 'odo'
            xhat(1) = xhat(1) + ds_odo * cos(xhat(3));
            xhat(2) = xhat(2) + ds_odo * sin(xhat(3));
            xhat(3) = wrap_pi(xhat(3) + dpsi_odo);
        case 'gnss'
            xhat = [gnss_meas(1); gnss_meas(2); psi_bno];
        case 'ekf'
            psi_prev = xhat(3);
            xhat_pred = [xhat(1) + ds_odo * cos(psi_prev);
                         xhat(2) + ds_odo * sin(psi_prev);
                         wrap_pi(psi_prev + dpsi_odo)];
            Fk = [1, 0, -ds_odo * sin(psi_prev);
                  0, 1,  ds_odo * cos(psi_prev);
                  0, 0,  1];
            Gk = [cos(psi_prev), 0;
                  sin(psi_prev), 0;
                  0,             1];
            sig_ds = P.ekf_sigma_ds0 + P.ekf_sigma_ds * abs(ds_odo);
            sig_dp = P.ekf_sigma_dpsi * (0.25 + abs(ds_odo) / (P.v_nom * Ts));
            V_odo  = diag([sig_ds^2, sig_dp^2]);
            P_pred = Fk * P_cov * Fk' + Gk * V_odo * Gk';

            % Actualización BNO055 (50 Hz)
            H_psi = [0, 0, 1];
            W_psi = P.ekf_sigma_bno^2;
            S_psi = H_psi * P_pred * H_psi' + W_psi;
            K_psi = (P_pred * H_psi') / S_psi;
            innov_psi = wrap_pi(psi_bno - xhat_pred(3));
            xhat = xhat_pred + K_psi * innov_psi;
            xhat(3) = wrap_pi(xhat(3));
            P_cov = (eye(3) - K_psi * H_psi) * P_pred;

            % Actualización GNSS (1 Hz)
            if hay_gnss
                H_g = [1, 0, 0; 0, 1, 0];
                W_g = diag([P.ekf_sigma_gnss^2, P.ekf_sigma_gnss^2]);
                S_g = H_g * P_cov * H_g' + W_g;
                K_g = (P_cov * H_g') / S_g;
                xhat = xhat + K_g * (gnss_meas - H_g * xhat);
                xhat(3) = wrap_pi(xhat(3));
                P_cov = (eye(3) - K_g * H_g) * P_cov;
            end
    end

    % ---- 2. Progreso en la ruta y gestión de paradas ----
    [seg_idx, proj_seg] = actualizar_segmento(wp, xhat(1:2)', seg_idx);
    stop_wp_id = stop_idx(next_stop_k);
    p_stop     = wp(stop_wp_id, :);

    d_stop  = hypot(p_stop(1) - xhat(1), p_stop(2) - xhat(2));
    seg_arr = max(1, stop_wp_id - 1);
    u_arr   = wp(stop_wp_id, :) - wp(seg_arr, :);
    u_arr   = u_arr / norm(u_arr);
    proj_rem = dot(p_stop - xhat(1:2)', u_arr);

    llego_parada = (seg_idx >= seg_arr) && (d_stop <= P.r_llegada || (proj_rem <= 0 && d_stop < 2.5));

    if en_parada
        v_cmd     = 0.0;
        delta_cmd = 0.0;
        ld        = P.ld_min;
        t_parada_el = t_parada_el + Ts;
        if t_parada_el >= P.t_parada
            en_parada   = false;
            t_parada_el = 0.0;
            next_stop_k = next_stop_k + 1;
            if next_stop_k > numel(stop_idx)
                fin_k = k;
                t_log(k) = t; x_log(k) = x; y_log(k) = y; psi_log(k) = psi;
                xhat_log(k,:) = xhat'; v_log(k) = v; vcmd_log(k) = v_cmd;
                delta_log(k) = delta_cmd; ld_log(k) = ld;
                elat_log(k) = error_lateral_ruta(wp, [x, y]);
                break;
            end
        end
    else
        % ---- 3. Pure Pursuit: lookahead y ángulo de dirección ----
        ld = min(P.ld_max, max(P.ld_min, kdd * max(v, 0.0)));
        if llego_parada
            delta_cmd = 0.0; % mantener dirección recta durante el frenado final
            v_target  = 0.0;
            if v < 0.03
                en_parada   = true;
                t_parada_el = 0.0;
                err_parada(next_stop_k) = hypot(p_stop(1) - x, p_stop(2) - y);
                if next_stop_k == numel(stop_idx)
                    fin_k = k;
                    t_log(k) = t; x_log(k) = x; y_log(k) = y; psi_log(k) = psi;
                    xhat_log(k,:) = xhat'; v_log(k) = v; vcmd_log(k) = 0;
                    delta_log(k) = 0; ld_log(k) = ld;
                    elat_log(k) = error_lateral_ruta(wp, [x, y]);
                    break;
                end
            end
        else
            pg = buscar_lookahead(wp, xhat(1:2)', ld, seg_idx, proj_seg);
            dx_g   = pg(1) - xhat(1);
            dy_g   = pg(2) - xhat(2);
            xg_loc =  cos(xhat(3)) * dx_g + sin(xhat(3)) * dy_g;
            yg_loc = -sin(xhat(3)) * dx_g + cos(xhat(3)) * dy_g;
            alpha  = atan2(yg_loc, xg_loc);
            delta_raw = atan(2 * P.Le * sin(alpha) / ld);
            delta_cmd = max(-P.delta_max, min(P.delta_max, delta_raw));

            % Curvatura efectiva y límite de velocidad en curva v_lim(R)
            kappa_ef = abs(tan(delta_cmd)) / P.Le;
            if kappa_ef > 1e-6
                R_ef  = 1 / kappa_ef;
                v_lim = (P.r * P.w_max_nom) / (1 + P.bw / (2 * R_ef));
            else
                v_lim = P.v_nom;
            end

            % Perfil longitudinal con desaceleración suave hacia el punto de parada
            if seg_idx >= seg_arr && d_stop < 3.5
                v_freno = sqrt(max(0.0, 2 * P.a_ref * max(0.0, proj_rem)));
            else
                v_freno = P.v_nom;
            end

            v_target = min([P.v_nom, v_lim, v_freno]);
            if v_target > 0 && v_target < 0.12
                v_target = 0.12;
            end
        end

        dv_max = P.a_ref * Ts;
        v_cmd  = max(v_cmd_prev - dv_max, min(v_cmd_prev + dv_max, v_target));
    end
    v_cmd_prev = v_cmd;

    % ---- 4. Registro ----
    t_log(k)      = t;
    x_log(k)      = x;
    y_log(k)      = y;
    psi_log(k)    = psi;
    xhat_log(k,:) = xhat';
    v_log(k)      = v;
    vcmd_log(k)   = v_cmd;
    delta_log(k)  = delta_cmd;
    ld_log(k)     = ld;
    elat_log(k)   = error_lateral_ruta(wp, [x, y]);

    % ---- 5. Evolución de la planta ----
    v = v + (Ts / P.tau_cl) * (v_cmd - v);
    if v < 1e-4 && v_cmd == 0, v = 0; end
    dd_max = P.w_delta * Ts;
    delta  = delta + max(-dd_max, min(dd_max, delta_cmd - delta));

    x   = x   + v * cos(psi) * Ts;
    y   = y   + v * sin(psi) * Ts;
    psi = wrap_pi(psi + (v / P.Le) * tan(delta) * Ts);
end

res.t         = t_log(1:fin_k);
res.x         = x_log(1:fin_k);
res.y         = y_log(1:fin_k);
res.psi       = psi_log(1:fin_k);
res.xhat      = xhat_log(1:fin_k, :);
res.v         = v_log(1:fin_k);
res.v_cmd     = vcmd_log(1:fin_k);
res.delta_cmd = delta_log(1:fin_k);
res.ld        = ld_log(1:fin_k);
res.e_lat     = elat_log(1:fin_k);
res.gnss_log  = gnss_log;

% Métricas
en_mov = res.v > 0.05;
en_ini = (res.x >= 0 & res.x <= 12 & res.y < 3) & en_mov;
en_cab = (res.x >= 37.5) & en_mov;

met.t_total         = res.t(end);
met.elat_rms        = sqrt(mean(res.e_lat(en_mov).^2));
met.elat_max_global = max(abs(res.e_lat));
met.sobrepico_ini   = max(0, max(res.y(en_ini)));
if any(en_cab)
    met.recorte_esq = max(abs(res.e_lat(en_cab)));
    met.v_min_cab   = min(res.v(en_cab));
else
    met.recorte_esq = NaN;
    met.v_min_cab   = NaN;
end
met.delta_rms    = sqrt(mean(rad2deg(res.delta_cmd(en_mov)).^2));
met.delta_max    = max(abs(rad2deg(res.delta_cmd)));
ddelta           = diff(rad2deg(res.delta_cmd)) / Ts;
met.ddelta_rms   = sqrt(mean(ddelta(en_mov(2:end)).^2));
met.epos_est_rms = sqrt(mean((res.x - res.xhat(:,1)).^2 + (res.y - res.xhat(:,2)).^2));
met.err_parada   = err_parada;
res.met          = met;
end

function [seg_best, proj_best] = actualizar_segmento(wp, pos, seg_actual)
n_seg = size(wp, 1) - 1;
i_ini = seg_actual;
i_fin = min(n_seg, seg_actual + 2);
d_min = inf;
seg_best = seg_actual;
proj_best = 0;
for i = i_ini:i_fin
    a = wp(i, :); b = wp(i+1, :);
    ab = b - a;
    L2 = dot(ab, ab);
    t = max(0, min(1, dot(pos - a, ab) / L2));
    q = a + t * ab;
    d = norm(pos - q);
    if d < d_min
        d_min = d;
        seg_best = i;
        proj_best = t;
    end
end
end

function pg = buscar_lookahead(wp, pos, ld, seg_ini, proj_ini)
% Busca la intersección más adelantada de la circunferencia de radio ld con
% la polilínea hacia adelante (seg_ini .. min(n_seg, seg_ini+2)), evitando
% elegir intersecciones por detrás del vehículo en el segmento activo.
n_seg = size(wp, 1) - 1;
i_max = min(n_seg, seg_ini + 2);
for i = i_max:-1:seg_ini
    a = wp(i, :);
    b = wp(i+1, :);
    d = b - a;
    f = a - pos;
    qa = dot(d, d);
    qb = 2 * dot(f, d);
    qc = dot(f, f) - ld^2;
    disc = qb^2 - 4 * qa * qc;
    if disc >= 0
        sq = sqrt(disc);
        t1 = (-qb - sq) / (2 * qa);
        t2 = (-qb + sq) / (2 * qa);
        t_min = 0.0;
        if i == seg_ini
            t_min = proj_ini;
        end
        if t2 >= t_min && t2 <= 1
            pg = a + t2 * d;
            return;
        elseif t1 >= t_min && t1 <= 1
            pg = a + t1 * d;
            return;
        end
    end
end
if norm(wp(end,:) - pos) <= ld
    pg = wp(end, :);
    return;
end
% Fallback: sin intersección (error lateral > ld), apuntar al punto más cercano
% adelantado sobre el segmento activo (o al siguiente vértice)
a = wp(seg_ini, :); b = wp(seg_ini+1, :);
ab = b - a;
t = max(proj_ini, min(1, dot(pos - a, ab) / dot(ab, ab)));
p_cerca = a + t * ab;
if norm(p_cerca - pos) < 0.05
    pg = b;
else
    pg = p_cerca;
end
end

function e = error_lateral_ruta(wp, pos)
n_seg = size(wp, 1) - 1;
d_min = inf;
e = 0;
for i = 1:n_seg
    a = wp(i, :); b = wp(i+1, :);
    ab = b - a;
    L  = norm(ab);
    t  = max(0, min(1, dot(pos - a, ab) / (L^2)));
    q  = a + t * ab;
    v  = pos - q;
    d  = norm(v);
    if d < d_min
        d_min = d;
        u = ab / L;
        e = u(1) * v(2) - u(2) * v(1);
    end
end
end

function a = wrap_pi(a)
a = mod(a + pi, 2*pi) - pi;
end

function guardar(h, nombre)
theme(h, 'light');
exportgraphics(h, fullfile(fileparts(mfilename('fullpath')), [nombre '.png']), 'Resolution', 200);
end

function rep(varargin)
global FID_NAV
fprintf(varargin{:});
if ~isempty(FID_NAV) && FID_NAV > 0
    fprintf(FID_NAV, varargin{:});
end
end
