%% SIMULAR_ESCENARIOS  Simulación de los lazos de elevación y orientación.
% Ejecuta los escenarios con lazo_elevacion.slx y lazo_orientacion.slx
% (los crea con construir_modelos si no existen), guarda las figuras en esta
% carpeta y el reporte en resultados_control.txt.
%
% Columnas de 'sal': 1 consigna [°], 2 ángulo real [°], 3 medido filtrado [°],
% 4 estado (0 parada, 1 medir, 2 mover, 3 en banda, 4 falla), 5 discrepancia [°],
% 6 pulsos/s, 7 en; elevación además: 8 H* [mm], 9 H [mm].

clear; clc; close all;
carpeta = fileparts(mfilename('fullpath'));
if isempty(carpeta), carpeta = pwd; end
cd(carpeta);
if true   % los modelos se regeneran siempre desde construir_modelos.m
    construir_modelos();
end
archivo = fullfile(carpeta, 'resultados_control.txt');
if exist(archivo, 'file'), delete(archivo); end
global FID_REP; FID_REP = fopen(archivo, 'w', 'n', 'UTF-8');
rep('SIMULACIÓN DE LOS LAZOS DE ELEVACIÓN Y ORIENTACIÓN\nGenerado: %s\n\n', datestr(now));

[KE, PE, KO, PO] = parametros_control();
rep('Período del lazo %.0f ms; ruido del sensor %.3f° rms; filtro tau = %.2f s; espera %.1f s\n', ...
    KE.Ts*1e3, PE.sigma, KE.Ts/KE.a - KE.Ts, KE.T_asent);
rep('Elevación: %.4f°/pulso, juego %.3f°, banda %.2f°, w_max %.2f°/s, alfa %.2f°/s²\n', ...
    KE.res, KE.juego, KE.banda, KE.wmax, KE.alfa);
rep('Orientación: %.5f°/pulso, juego %.3f°, banda %.2f°, w_max %.2f°/s, alfa %.2f°/s²\n\n', ...
    KO.res, KO.juego, KO.banda, KO.wmax, KO.alfa);
thH = @(H) asind((H - PE.H0)/PE.Lmm);
tolH = 15;     % mm (503)
tolB = 0.5;    % grados (IEC 61724-1, 502)

%% E1. Ajuste de altura de 1000 a 1300 mm y de 1300 a 1000 mm
rep('=== E1. Ajuste de altura ===\n');
casos = [1000 1300; 1300 1000];
s_e1 = cell(1, 2);
for k = 1:2
    P = PE; P.H_ini = casos(k,1); P.H_fin = casos(k,2); P.th0 = thH(P.H_ini) + PE.b2; P.t_fin = 25;
    s = simular('lazo_elevacion', KE, P);
    s_e1{k} = s;
    r = resumen(s, KE.Ts, P.t_ref);
    eH = s(end,9) - P.H_fin;
    rep('  %4d -> %4d mm: en banda a los %.2f s de la orden, %d movimientos, error final %+.2f mm (tol. ±%d) -> %s\n', ...
        casos(k,1), casos(k,2), r.t_banda, r.n_mov, eH, tolH, ok(abs(eH) <= tolH));
end
t_e1 = tiempo(s_e1{1}, KE.Ts);
figE1 = figure('Name', 'E1', 'Position', [100 100 960 360]);
tlE1 = tiledlayout(figE1, 1, 2, 'TileSpacing', 'compact', 'Padding', 'compact');

% Panel izquierdo: subida y bajada superpuestas
ax1 = nexttile(tlE1);
plot(ax1, t_e1, s_e1{1}(:,8), 'k--', 'LineWidth', 1.1, 'DisplayName', 'Consigna'); hold(ax1, 'on');
plot(ax1, t_e1, s_e1{2}(:,8), 'k--', 'LineWidth', 1.1, 'HandleVisibility', 'off');
plot(ax1, t_e1, s_e1{1}(:,9), '-', 'Color', [0.00 0.45 0.74], 'LineWidth', 1.5, 'DisplayName', 'Subida (1000 \rightarrow 1300 mm)');
plot(ax1, t_e1, s_e1{2}(:,9), '-', 'Color', [0.85 0.33 0.10], 'LineWidth', 1.5, 'DisplayName', 'Bajada (1300 \rightarrow 1000 mm)');
grid(ax1, 'on'); xlim(ax1, [0 20]); ylim(ax1, [960 1340]);
xlabel(ax1, 'Tiempo [s]'); ylabel(ax1, 'Altura del plano óptico [mm]');
title(ax1, 'Seguimiento de consigna de altura');
legend(ax1, 'Location', 'east');

% Panel derecho: detalle del error durante el asentamiento (sin recorte de caja)
ax2 = nexttile(tlE1);
iw = t_e1 >= 8.0 & t_e1 <= 15.0;
e_sub = s_e1{1}(iw, 9) - s_e1{1}(iw, 8);
e_baj = s_e1{2}(iw, 9) - s_e1{2}(iw, 8);
plot(ax2, t_e1(iw), e_sub, '-', 'Color', [0.00 0.45 0.74], 'LineWidth', 1.5, 'DisplayName', 'Subida (1000 \rightarrow 1300 mm)'); hold(ax2, 'on');
plot(ax2, t_e1(iw), e_baj, '-', 'Color', [0.85 0.33 0.10], 'LineWidth', 1.5, 'DisplayName', 'Bajada (1300 \rightarrow 1000 mm)');
yline(ax2,  tolH, 'r--', 'LineWidth', 1.1, 'DisplayName', 'Tolerancia \pm15 mm');
yline(ax2, -tolH, 'r--', 'LineWidth', 1.1, 'HandleVisibility', 'off');
y_lo = min([-tolH - 5, min([e_sub; e_baj]) - 4]);
y_hi = max([ tolH + 5, max([e_sub; e_baj]) + 4]);
grid(ax2, 'on'); xlim(ax2, [8.0 15.0]); ylim(ax2, [y_lo y_hi]);
xlabel(ax2, 'Tiempo [s]'); ylabel(ax2, 'Error de altura [mm]');
title(ax2, 'Detalle del error en el asentamiento (t = 8 a 15 s)');
legend(ax2, 'Location', 'northeast');
guardar(figE1, 'Ctrl_Elev_Ajuste');

%% E2. Parada de emergencia con descenso del brazo y recuperación
rep('\n=== E2. Parada de emergencia a 1300 mm ===\n');
P = PE; P.H_ini = 1300; P.H_fin = 1300; P.th0 = thH(1300) + PE.b2; P.t_fin = 90;
P.t_parada = [10 70];
rep('  SUPOSICIÓN: descenso de %.2f°/s durante %.0f s de parada\n', P.v_desc, diff(P.t_parada));
s = simular('lazo_elevacion', KE, P); t = tiempo(s, KE.Ts);
i_rearme = find(t >= P.t_parada(2), 1);
H_min = min(s(:,9));
i_ok = find(t > P.t_parada(2) & s(:,4)' == 3, 1);
rep('  Altura al rearmar: %.1f mm (%.1f mm bajo la consigna)\n', s(i_rearme,9), 1300 - s(i_rearme,9));
rep('  Altura mínima: %.1f mm; vuelve a la banda %.2f s después del rearme; error final %+.2f mm -> %s\n', ...
    H_min, t(i_ok) - P.t_parada(2), s(end,9) - 1300, ok(abs(s(end,9) - 1300) <= tolH));
figure('Name', 'E2', 'Position', [100 100 900 350]);
plot(t, s(:,8), 'k--', t, s(:,9), 'b', 'LineWidth', 1.2); hold on;
xregion(P.t_parada(1), P.t_parada(2), 'FaceColor', [1 0.8 0.8]);
yline(1300 + [-tolH tolH], 'r--'); grid on;
xlabel('Tiempo [s]'); ylabel('Altura del plano óptico [mm]');
legend('Consigna', 'Real', 'Parada', 'Tolerancia', 'Location', 'southeast');
guardar(gcf, 'Ctrl_Elev_Parada');

%% E3. Umbral de detección de atascos
rep('\n=== E3. Detección de atascos ===\n');
nsem = 20;
dmax = zeros(nsem, 3);
for j = 1:nsem
    P = PE; P.semilla = j; P.t_fin = 25; K = KE; K.umbral = 1e3;
    P.H_ini = 1000; P.H_fin = 1300; P.th0 = thH(1000) + PE.b2;
    s = simular('lazo_elevacion', K, P); dmax(j,1) = max(abs(s(:,5)));
    P.H_ini = 1300; P.H_fin = 1000; P.th0 = thH(1300) + PE.b2;
    s = simular('lazo_elevacion', K, P); dmax(j,2) = max(abs(s(:,5)));
    Q = PO; Q.semilla = j; Q.t_fin = 15; Q.b_fin = 30; Q = ini_orient(Q, -30); K = KO; K.umbral = 1e3;
    s = simular('lazo_orientacion', K, Q); dmax(j,3) = max(abs(s(:,5)));
end
rep('  Discrepancia máxima sin atasco en %d semillas de ruido:\n', nsem);
rep('    elevación, subida: %.3f°; bajada: %.3f°\n', max(dmax(:,1:2)));
rep('    orientación, barrido de -30° a +30°: %.3f° (incluye el cruce del juego en 0°; 502 no define detección de atascos)\n', max(dmax(:,3)));
umbrales = [0.25 0.5 1.0 2.0];
th_tr = 45;
rep('  Brazo trabado a %.0f° durante la subida de 1000 a 1300 mm:\n', th_tr);
rep('  %10s %18s %22s %24s\n', 'umbral [°]', 'falsas alarmas', 'detección [s]', 'giro del motor tras traba [°]');
for u = umbrales
    fa = sum(dmax(:,1:2) > u, 'all');
    P = PE; P.H_ini = 1000; P.H_fin = 1300; P.th0 = thH(1000) + PE.b2; P.t_fin = 25;
    P.th_traba = th_tr; P.t_traba = 0; K = KE; K.umbral = u;
    s = simular('lazo_elevacion', K, P); t = tiempo(s, KE.Ts);
    i_tr = find(s(:,2) >= th_tr - 1e-3, 1);
    i_f = find(s(:,4) == 4, 1);
    if isempty(i_f)
        rep('  %10.2f %18d %22s %24s\n', u, fa, 'no detecta', '-');
    else
        giro = sum(s(i_tr:i_f,6))*KE.Ts*KE.res;   % grados en el brazo ordenados al motor con el brazo trabado
        rep('  %10.2f %18d %22.2f %24.2f\n', u, fa, t(i_f) - t(i_tr), giro);
    end
end
rep('  Falsas alarmas: movimientos de elevación (de %d) cuya discrepancia supera el umbral.\n', 2*nsem);

%% O1. Orientación de 0 a 20°
rep('\n=== O1. Ajuste de inclinación ===\n');
casos = [0 20; 20 -12];
figure('Name', 'O1', 'Position', [100 100 900 600]);
for k = 1:2
    Q = ini_orient(PO, casos(k,1)); Q.b_fin = casos(k,2); Q.t_fin = 12;
    s = simular('lazo_orientacion', KO, Q);
    r = resumen(s, KO.Ts, Q.t_ref);
    e = s(end,2) - Q.b_fin;
    rep('  %+3d° -> %+3d°: en banda a los %.2f s, %d movimientos, error real %+.3f° (tol. ±%.1f°) -> %s\n', ...
        casos(k,1), casos(k,2), r.t_banda, r.n_mov, e, tolB, ok(abs(e) <= tolB));
    t = tiempo(s, KO.Ts);
    subplot(2,2,k); plot(t, s(:,1), 'k--', t, s(:,2), 'b', 'LineWidth', 1.2); grid on;
    xlabel('Tiempo [s]'); ylabel('Inclinación [°]'); title(sprintf('%+d° a %+d°', casos(k,1), casos(k,2)));
    legend('Consigna', 'Real', 'Location', 'best');
    subplot(2,2,k+2); plot(t, s(:,2) - s(:,1), 'b', 'LineWidth', 1.2); hold on;
    yline([-tolB tolB], 'r--'); grid on; ylim([-1.5 1.5]);
    xlabel('Tiempo [s]'); ylabel('Error de inclinación [°]');
end
guardar(gcf, 'Ctrl_Orient_Ajuste');

%% O2. Ráfaga con el límite de 502
rep('\n=== O2. Ráfagas con los límites de 502 (%.0f km/h para 5° <= |theta| < 12°; %.0f km/h para |theta| >= 12°) ===\n', ...
    PO.V_lim(1), PO.V_lim(2));
% Dos casos dentro de la condición de operación y uno fuera de ella (10° con 33 km/h).
betas = [20 8 10];
Vraf  = [PO.V_lim(2) PO.V_lim(1) PO.V_lim(2)];
colsO2 = {[0.47 0.67 0.19], [0.85 0.33 0.10], [0.00 0.45 0.74]};
estO2  = {'-', '--', '-'};
lwO2   = [1.5, 1.5, 1.7];
etqO2  = {sprintf('\\beta = 20°, 33 km/h (en envolvente)'), ...
          sprintf('\\beta = 8°, 21 km/h (en envolvente)'), ...
          sprintf('\\beta = 10°, 33 km/h (fuera de envolvente)')};
figO2 = figure('Name', 'O2', 'Position', [100 100 920 370]);
axO2 = axes(figO2); hold(axO2, 'on');
xregion(axO2, 10, 25, 'FaceColor', [1 0.88 0.88], 'DisplayName', 'Ráfaga (15 s)');
yline(axO2,  tolB, 'r--', 'LineWidth', 1.1, 'DisplayName', 'Tolerancia \pm0.5°');
yline(axO2, -tolB, 'r--', 'LineWidth', 1.1, 'HandleVisibility', 'off');
for k = 1:3
    Q = ini_orient(PO, betas(k)); Q.b_fin = betas(k); Q.t_fin = 40;
    Q.V_rafaga = Vraf(k); Q.t_rafaga = [10 25];
    Mret = Q.Kret*sind(betas(k)); Mv = Q.Kv*Q.V_rafaga^2;
    s = simular('lazo_orientacion', KO, Q); t = tiempo(s, KO.Ts);
    e = s(:,2) - s(:,1);
    rep('  beta = %2d°, ráfaga de %.0f km/h: M_ret %.4f N·m, M_rafaga %.4f N·m -> %s\n', betas(k), Q.V_rafaga, Mret, Mv, ...
        ternario(Mv > Mret, 'cruza el juego', 'no cruza el juego'));
    rep('     error máximo %.3f°; correcciones del lazo: %d; error al final %+.3f°\n', ...
        max(abs(e)), sum(diff(s(:,4)) ~= 0 & s(2:end,4) == 2), e(end));
    rep('     tiempo con |error| > %.1f° durante y después de la ráfaga: %.2f s\n', tolB, sum(abs(e) > tolB)*KO.Ts);
    plot(axO2, t, e, 'Color', colsO2{k}, 'LineStyle', estO2{k}, 'LineWidth', lwO2(k), 'DisplayName', etqO2{k});
end
grid(axO2, 'on'); xlim(axO2, [0 40]); ylim(axO2, [-1.35 1.35]);
xlabel(axO2, 'Tiempo [s]'); ylabel(axO2, 'Error de inclinación [°]');
title(axO2, 'Respuesta del lazo de inclinación ante ráfagas de viento');
legend(axO2, 'Location', 'southoutside', 'Orientation', 'horizontal', 'NumColumns', 3);
guardar(figO2, 'Ctrl_Orient_Rafaga');

fclose(FID_REP); FID_REP = [];
rep('\nReporte: %s\n', archivo);

%% =====================================================================
function s = simular(modelo, K, PL)
assignin('base', 'K', K); assignin('base', 'PL', PL);
out = sim(modelo);
s = out.sal;
end

function t = tiempo(s, Ts)
t = (0:size(s,1)-1)*Ts;
end

function r = resumen(s, Ts, t_ref)
t = tiempo(s, Ts);
i = find(t > t_ref + Ts & s(:,4)' == 3, 1);
r.t_banda = t(i) - t_ref;
r.n_mov = sum(diff(s(:,4)) ~= 0 & s(2:end,4) == 2);
end

function m = ok(c)
if c, m = 'CUMPLE'; else, m = 'NO CUMPLE'; end
end

function m = ternario(c, a, b)
if c, m = a; else, m = b; end
end

function guardar(h, nombre)
theme(h, 'light');
exportgraphics(h, fullfile(fileparts(mfilename('fullpath')), [nombre '.png']), 'Resolution', 200);
end

function rep(varargin)
% Escribe en la ventana de comandos y en el reporte (diary no captura la salida
% cuando el script se ejecuta desde un cliente externo de MATLAB).
global FID_REP
fprintf(varargin{:});
if ~isempty(FID_REP) && FID_REP > 0, fprintf(FID_REP, varargin{:}); end
end

function Q = ini_orient(Q, b)
% Estado inicial del lazo de orientación con la plataforma en b grados: la corona apoyada
% en el flanco hacia afuera de 0 (el peso del sensor la empuja en ese sentido; en 0 se
% toma el flanco positivo) y el sin fin a medio juego de la plataforma.
Q.b_ini = b;
Q.lado0 = sign(b) + (b == 0);
% Redondeo del sin fin a la resolución hacia el lado del flanco (la cuantización de los
% micropasos no debe dejar la plataforma del otro lado de 0).
Q.th0 = Q.lado0*Q.res*ceil(Q.lado0*(b - Q.lado0*Q.b2)/Q.res);
end
