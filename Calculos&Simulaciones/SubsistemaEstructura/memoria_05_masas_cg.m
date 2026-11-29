%% MEMORIA 05 - PRESUPUESTO DE MASA Y CENTRO DE GRAVEDAD (LONGITUDINAL Y VERTICAL)
% x medido desde la cara trasera del bastidor; z medido desde el suelo.
% Despeje bajo largueros inferiores: h0 = 59 mm (eje de rueda Ø200 en z_bast = 41 mm -> z_suelo = 100 mm).
% Incluye todas las piezas mecanizadas (6061-T6, AISI 1045, bronce), rodamientos SKF 6001 / NTN 6800,
% escuadras, soportes de gabinetes y tornillería. Ruedas actualizadas a Ø200 x 40 mm (0.75 kg c/u).
% Las masas/alturas con SUPOSICIÓN o SUJETO A CAMBIO están marcadas explícitamente.
clear; clc;

h0 = 0.059;                                    % m, despeje del bastidor al suelo
H_bast = 0.260;                                % m, altura del bastidor
% CM de elevación + orientación sobre la cara superior del bastidor (dato del usuario, 2026-11-22):
% 142.4 mm en la posición baja (theta = 15°) y 243.0 mm en la alta (theta = 70.31°). Variable de entorno POS_ELEV.
pos_elev = getenv('POS_ELEV'); if isempty(pos_elev), pos_elev = 'baja'; end
if strcmp(pos_elev, 'alta'), th = 70; dz_el = 0.272643; else, th = 15; dz_el = 0.181; end
% Base de la elevación (usuario, 2026-11-23): 2 x 2040 x 340 mm + 2 x 2020 x 50 mm, 40 mm de alto sobre el bastidor.
% CM de base + elevación + orientación sobre la cara superior del bastidor: 181.0 mm (theta = 15°) y 272.643 mm (theta = 70°).
% Masa de la base deducida del descenso del CM a 70° (243.0 + 40 = 283.0 mm sin base -> 272.643 mm con base; CM de la base
% a 20 mm): m_base = 10.874 (283.0 - 272.643)/(272.643 - 20) = 0.446 kg. SUPOSICIÓN hasta confirmar con el modelo.
m_base_el = 0.45;   % kg, masa de la base (usuario, 2026-11-23)
x_base_el = 0.082;   % m, centro de la base entre los apoyos anteriores (x = 54 y 110 mm). SUPOSICIÓN
fprintf('Posición de la elevación: %s (theta = %.2f°)\n', pos_elev, th);
x_piv = 0.054; Lbr = 0.600;
m_mov = 2.4224 + 1.9055; m_fij = 10.874 - m_mov;
x_cg_mov = (2.4224*Lbr*cosd(th) + 1.9055*(Lbr/2)*cosd(th))/m_mov;
x_el = (m_fij*x_piv + m_mov*(x_piv + x_cg_mov) + m_base_el*x_base_el)/(10.874 + m_base_el);

% Perfil V-slot 2020 (Alux Profile 2020): 0.429 kg/m * 6.32 m (travesaño trasero enrasado, sin E5/E6)
m_bast = 0.429 * 6.32;

% Masas de piezas mecanizadas calculadas de volumen nominal (rho_Al = 2700, rho_ac = 7850, rho_br = 8910 kg/m^3)
m_sop_tras   = 2 * 0.353;  % 2 x soporte monolítico de rodamientos y placa puente 6 mm (6061-T6)
m_sop_mot    = 2 * 0.059;  % 2 x soporte de motor trasero (6061-T6)
m_eje_tras   = 2 * 0.189;  % 2 x (semieje Ø12 AISI 1045 + 2 casquillos + chaveta + M12 + acople Ø25x30)
m_brida_tras = 2 * 0.048;  % 2 x brida de arrastre trasera Ø25 g6 x 10 (6061-T6)
m_rod_6001   = 4 * 0.0195; % 4 x SKF 6001-2RS (0.0195 kg c/u, datasheet SKF)
m_sop_piv    = 2 * 0.388;  % 2 x soporte de pivote soldado (AISI 1018; B-Rep 290 g con alma 24x4 + 98 g por alma 24x6 H=230, memoria_09)
m_mangueta   = 2 * 0.209;  % 2 x mangueta soldada (AISI 1018, cil. inf. Ø16, B-Rep 209 g c/u)
m_piv_esp    = 2 * 0.152;  % 2 x (K2 corto + K3 escalonado Ø10/Ø8 + K5 + DP4 + chaveta 2x2x8 + tornillería/pasadores)
m_cubo_del   = 2 * 0.049;  % 2 x cubo-brida delantero Ø25 g6 (6061-T6)
m_rod_6800   = 4 * 0.0050; % 4 x NTN 6800-2RS (0.005 kg c/u, datasheet NTN)
m_sop_gab    = 0.450;      % 2 x soportes Cubo S + placa batería 4 mm (6061-T6, volumen de planos)
m_torn_esc   = 0.650;      % Escuadras interiores de esquina + tornillería M3/M4/M5 y tuercas en T (ESTIMADO)

%            nombre                                                masa [kg]    x [m]    z_suelo [m]  fuente
T = {
 'Base + elevación + orientación'                                  10.874+m_base_el x_el h0+H_bast+dz_el '503 + base 40 mm; CM del usuario (2026-11-23)';
 'Bastidor perfil V-slot 2020 (6.32 m, 0.429 kg/m)'                m_bast       0.250    h0+0.130     'Alux Profile 2020';
 'Placas de unión L (8 esquinas, 40 g)'                            0.320        0.250    h0+0.130     'Probots';
 'Soportes gabinetes + placa batería (6061-T6)'                    m_sop_gab    0.230    h0+0.080     'Volumen nominal planos';
 'Escuadras interiores + tornillería + tuercas en T'               m_torn_esc   0.250    h0+0.130     'ESTIMADO (herrajes)';
 'Gabinete de potencia (Ensto Cubo S SPCP182510G + contenido)'       1.500        0.215    h0+0.1165    'Ensto 0.745 kg (SABP 0.633) + 0.755 kg contenido (SUP.)';
 'Gabinete de control (Ensto Cubo S SPCP182510G + contenido)'        1.500        0.215    h0+0.1165    'Ensto 0.745 kg (SABP 0.633) + 0.755 kg contenido (SUP.)';
 'Batería 7S3P (1.560) + Ensto Cubo D DABP122009G (0.344)'         1.904        0.250    h0+0.063     '606 (1.560 kg) + dato Ensto (0.344 kg)';
 'Motorreductores CHP-42GP-775-02 con encoder (2 x 0.8 kg)'        1.600        0.050    h0+0.041     'Dato del usuario (0.8 kg)';
 'Soportes monolíticos traseros + soportes motor (6061-T6)'        m_sop_tras+m_sop_mot 0.050 h0+0.032 'Volumen nominal (6061-T6)';
 'Semiejes Ø12, acoples MH2530-8-12 (30 g), bridas y 4x6001'       m_eje_tras+m_brida_tras+m_rod_6001 0.050 0.100 'Volumen + MH2530 (30 g) + SKF 6001 (19.5 g)';
 'Servomotores RDS3225 (2 x 60 g)'                                 0.120        0.490    h0+0.250     'Datasheet RDS3225';
 'Soportes de pivote y manguetas soldadas (AISI 1018) + ejes'        m_sop_piv+m_mangueta+m_piv_esp 0.490 h0+0.135 'Volumen nominal (AISI 1018/1045)';
 'Cubos-brida delanteros + 4 x NTN 6800'                           m_cubo_del+m_rod_6800 0.490 0.100  'Volumen + NTN 6800 (5 g)';
 'Ruedas traseras Ø200x40 núcleo 10 (2 x 0.75 kg)'                 1.500        0.050    0.100        'Dato usuario (0.75 kg c/u)';
 'Ruedas delanteras Ø200x40 núcleo 10 (2 x 0.75 kg)'               1.500        0.490    0.100        'Dato usuario (0.75 kg c/u)';
};

m = cell2mat(T(:,2)); x = cell2mat(T(:,3)); z = cell2mat(T(:,4));
for i = 1:size(T,1)
    fprintf('%-58s %6.3f kg  x=%4.0f mm  z=%4.0f mm  [%s]\n', T{i,1}, m(i), x(i)*1e3, z(i)*1e3, T{i,5});
end

% Masa sobre el bastidor (sin las 4 ruedas, índices 1..14) y masa total en orden de marcha (1..16)
idx_sr = 1:14;
m_sr = sum(m(idx_sr)); x_sr = sum(m(idx_sr).*x(idx_sr))/m_sr; z_sr = sum(m(idx_sr).*z(idx_sr))/m_sr;
m_cr = sum(m);         x_cr = sum(m.*x)/m_cr;                 z_cr = sum(m.*z)/m_cr;

fprintf('\nTOTAL sin ruedas (masa suspendida sobre el bastidor): %.2f kg\n', m_sr);
fprintf('  CG sin ruedas: x = %.1f mm (L_cm = %.1f mm desde eje trasero), h_cm = %.1f mm desde suelo\n', x_sr*1e3, (x_sr-0.05)*1e3, z_sr*1e3);
fprintf('TOTAL real en orden de marcha (con 4 ruedas y mecanizados, sin cubierta/cableado): %.2f kg\n', m_cr);
fprintf('  CG total:      x = %.1f mm (L_cm = %.1f mm desde eje trasero), h_cm = %.1f mm desde suelo\n', x_cr*1e3, (x_cr-0.05)*1e3, z_cr*1e3);
fprintf('  Reparto estático (L = 440 mm): eje trasero %.1f %%, eje delantero %.1f %%\n', ...
    100*(0.49-x_cr)/0.44, 100*(x_cr-0.05)/0.44);
fprintf('  Masa total de diseño recomendada (con ~1.65 kg de margen para cableado/cubierta): 29.0 kg\n');
