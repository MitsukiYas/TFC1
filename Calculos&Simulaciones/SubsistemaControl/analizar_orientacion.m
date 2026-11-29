%% ANALIZAR_ORIENTACION  Figuras de análisis del lazo de inclinación de la plataforma.
% Complementa a simular_escenarios.m (escenarios O1, O2 y E3) con:
%   - los diagramas del modelo lazo_orientacion.slx;
%   - un barrido de consignas de -30° a +30° desde tres posiciones iniciales;
%   - la respuesta con consignas cerca de 0°, donde la corona cruza el juego;
%   - la respuesta con la consigna en el extremo del rango (+30°);
%   - el ruido de la medición con la plataforma en reposo.
% Guarda todo en la carpeta Resultados_Orientacion, junto con las figuras Ctrl_Orient_*.png
% de simular_escenarios.m (si existen). Criterios de evaluación (502):
%   - tolerancia de inclinación de 0.5° (IEC 61724-1, Clase A);
%   - términos del presupuesto de 502 que el modelo no incluye: montaje 0.200°, rodamientos
%     0.050°, torsión 0.0228° -> el error simulado debe quedar en 0.5 - 0.273 = 0.227°.

clear; close all;
carpeta = fileparts(mfilename('fullpath'));
if isempty(carpeta), carpeta = pwd; end
cd(carpeta);
salida = fullfile(carpeta, 'Resultados_Orientacion');
if ~exist(salida, 'dir'), mkdir(salida); end
construir_modelos();
[~, ~, KO, PO] = parametros_control();
tolB = 0.5;
no_mod = 0.200 + 0.050 + 0.0228;     % grados, términos de 502 fuera del modelo
lim_sim = tolB - no_mod;

%% 1. Diagramas del modelo
load_system('lazo_orientacion');
print('-slazo_orientacion', '-dpng', '-r200', fullfile(salida, 'Orient_Diagrama_modelo.png'));
open_system('lazo_orientacion/Motor, reductor y mecanismo');
print('-slazo_orientacion/Motor, reductor y mecanismo', '-dpng', '-r200', fullfile(salida, 'Orient_Diagrama_planta.png'));
print('-slazo_orientacion/Sensor MPU-6050', '-dpng', '-r200', fullfile(salida, 'Orient_Diagrama_sensor.png'));
close_system('lazo_orientacion', 0);

%% 2. Barrido de consignas
inis = [-30 0 20]; fins = -30:2:30; nsem = 3;
R = nan(numel(inis), numel(fins), nsem, 3);   % error real, tiempo a la banda, movimientos
for a = 1:numel(inis)
    for b = 1:numel(fins)
        for k = 1:nsem
            Q = ini(PO, inis(a)); Q.b_fin = fins(b); Q.semilla = k; Q.t_fin = 20;
            s = simular(KO, Q); t = tiempo(s, KO.Ts);
            i = find(t > Q.t_ref + KO.Ts & s(:,4)' == 3, 1);
            R(a,b,k,1) = s(end,2) - fins(b);
            if ~isempty(i), R(a,b,k,2) = t(i) - Q.t_ref; end
            R(a,b,k,3) = sum(diff(s(:,4)) ~= 0 & s(2:end,4) == 2);
            if fins(b) == inis(a), R(a,b,k,:) = NaN; end
        end
    end
end
figure('Position', [100 100 900 750]);
mk = {'o', 's', '^'}; col = lines(3);
subplot(2,1,1); hold on; hl = gobjects(1, 5);
for a = 1:numel(inis)
    e = squeeze(R(a,:,:,1)); f = repmat(fins', 1, nsem);
    ok = ~isnan(squeeze(R(a,:,:,2)));
    hl(a) = plot(f(ok), e(ok), mk{a}, 'Color', col(a,:), 'MarkerFaceColor', col(a,:), 'MarkerSize', 4);
    plot(f(~ok & ~isnan(e)), e(~ok & ~isnan(e)), 'x', 'Color', col(a,:), 'MarkerSize', 10, 'LineWidth', 1.5);
end
h = yline([-tolB tolB], 'r--'); hl(4) = h(1);
h = yline([-lim_sim lim_sim], 'm:'); hl(5) = h(1);
grid on; xlim([-32 32]); ylim([-1.3 1.3]);
xlabel('Consigna \beta [°]'); ylabel('Error real final [°]');
title('Error final (x: el lazo terminó en falla, sin llegar a la banda)');
legend(hl, {'Desde -30°', 'Desde 0°', 'Desde +20°', 'Tolerancia 0.5°', ...
    'Tolerancia menos términos no modelados'}, 'Location', 'southwest');
subplot(2,1,2); hold on;
for a = 1:numel(inis)
    tb = squeeze(R(a,:,:,2)); f = repmat(fins', 1, nsem);
    plot(f(:), tb(:), mk{a}, 'Color', col(a,:), 'MarkerFaceColor', col(a,:), 'MarkerSize', 4);
end
grid on; xlim([-32 32]); xlabel('Consigna \beta [°]'); ylabel('Tiempo hasta la banda [s]');
legend('Desde -30°', 'Desde 0°', 'Desde +20°', 'Location', 'north');
guardar(gcf, fullfile(salida, 'Orient_Barrido.png'));
e_ok = R(:,:,:,1); e_ok = e_ok(~isnan(R(:,:,:,2)));
fprintf('Barrido: %d casos; llegan a la banda %d; error real máx. %.3f° (criterio %.3f°)\n', ...
    sum(~isnan(R(:,:,:,1)), 'all'), numel(e_ok), max(abs(e_ok)), lim_sim);
fprintf('  tiempo hasta la banda de %.2f a %.2f s; movimientos máx. %d\n', ...
    min(R(:,:,:,2), [], 'all'), max(R(:,:,:,2), [], 'all'), max(R(:,:,:,3), [], 'all'));
[a, b] = find(any(isnan(R(:,:,:,2)) & ~isnan(R(:,:,:,1)), 3));
for k = 1:numel(a)
    fprintf('  sin llegar a la banda: desde %+d° hasta %+d° (error %+.2f°)\n', inis(a(k)), fins(b(k)), R(a(k),b(k),1,1));
end

%% 3. Consignas cerca de 0°
figure('Position', [100 100 900 600]);
bfs = [-0.5 0 0.5]; bis = [10 -10];
for j = 1:2
    subplot(2,1,j); hold on;
    for m = 1:numel(bfs)
        Q = ini(PO, bis(j)); Q.b_fin = bfs(m); Q.t_fin = 12;
        s = simular(KO, Q); t = tiempo(s, KO.Ts);
        plot(t, s(:,2), 'LineWidth', 1.2);
    end
    yline(0, 'k:'); grid on; ylim([-2 2]);
    xlabel('Tiempo [s]'); ylabel('Inclinación real [°]');
    title(sprintf('Desde %+d°', bis(j)));
    legend('Consigna -0.5°', 'Consigna 0°', 'Consigna +0.5°', 'Location', 'best');
end
guardar(gcf, fullfile(salida, 'Orient_Cerca_de_cero.png'));

%% 4. Consigna en el extremo del rango
figure('Position', [100 100 900 600]);
Q = ini(PO, -30); Q.b_fin = 30; Q.t_fin = 15;
s = simular(KO, Q); t = tiempo(s, KO.Ts);
subplot(2,1,1);
plot(t, s(:,1), 'k--', t, s(:,2), 'b', t, s(:,3), 'g', 'LineWidth', 1.2); hold on;
yline(KO.lim_max + KO.margen_lim + KO.banda, 'r:'); grid on; ylim([25 32]);
xlabel('Tiempo [s]'); ylabel('Inclinación [°]');
legend('Consigna', 'Real', 'Medida filtrada', 'Límite por software (30° + juego + banda)', 'Location', 'southeast');
title('De -30° a +30°');
subplot(2,1,2); stairs(t, s(:,4), 'b', 'LineWidth', 1.2); grid on; ylim([-0.5 4.5]);
yticks(0:4); yticklabels({'parada', 'medir', 'mover', 'en banda', 'falla'});
xlabel('Tiempo [s]'); ylabel('Estado del controlador');
guardar(gcf, fullfile(salida, 'Orient_Limite_30.png'));
fprintf('Consigna de +30° desde -30°: estado final %d, error real %+.3f°\n', s(end,4), s(end,2) - 30);

%% 5. Reposo: ruido de la medición
Q = ini(PO, 20); Q.b_fin = 20; Q.t_fin = 60;
s = simular(KO, Q); t = tiempo(s, KO.Ts);
figure('Position', [100 100 900 350]);
plot(t, s(:,3) - 20, 'g', t, s(:,2) - 20, 'b', 'LineWidth', 1.0); hold on;
yline([-KO.banda_re KO.banda_re], 'r--'); grid on; ylim([-0.3 0.3]);
xlabel('Tiempo [s]'); ylabel('Desviación respecto a 20° [°]');
legend('Medida filtrada', 'Real', 'Umbral de nueva corrección', 'Location', 'southeast');
title('Plataforma en reposo a 20° durante 60 s');
guardar(gcf, fullfile(salida, 'Orient_Reposo.png'));
fprintf('Reposo de 60 s: desviación típica de la medida filtrada %.3f°; correcciones %d\n', ...
    std(s(round(2/KO.Ts):end,3)), sum(diff(s(:,4)) ~= 0 & s(2:end,4) == 2));

%% 6. Figuras de simular_escenarios.m
for f = {'Ctrl_Orient_Ajuste.png', 'Ctrl_Orient_Rafaga.png'}
    if exist(fullfile(carpeta, f{1}), 'file'), copyfile(fullfile(carpeta, f{1}), salida); end
end
fprintf('Figuras en %s\n', salida);

%% =====================================================================
function Q = ini(Q, b)
% Plataforma en b grados, apoyada en el flanco hacia afuera de 0 (en 0, el positivo)
% El sin fin se redondea a un múltiplo de la resolución hacia el lado del flanco, para que
% la cuantización de los micropasos no deje la plataforma del otro lado de 0.
Q.b_ini = b; Q.lado0 = sign(b) + (b == 0);
Q.th0 = Q.lado0*Q.res*ceil(Q.lado0*(b - Q.lado0*Q.b2)/Q.res);
end

function s = simular(K, PL)
assignin('base', 'K', K); assignin('base', 'PL', PL);
out = sim('lazo_orientacion'); s = out.sal;
end

function t = tiempo(s, Ts)
t = (0:size(s,1)-1)*Ts;
end

function guardar(h, archivo)
theme(h, 'light');
exportgraphics(h, archivo, 'Resolution', 200);
end
