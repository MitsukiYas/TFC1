%% MEMORIA 08 - MODELO 3D DEL BASTIDOR V-SLOT 2020 (ACTUALIZADO CON J DEL STEP, PUENTE TRASERO Y VIENTO 503)
% Pórtico espacial de perfil V-slot 2020 (Alux Profile 2020, 6063-T5 conservador ADM),
% resuelto por el método de rigidez directa con elementos viga 3D (12 GDL). Uniones rígidas.
% Actualizaciones clave:
%   1. J = 896 mm^4 y Wt = 81.7 mm^3 obtenidos exactamente por Prandtl 2D del archivo STEP de Alux 2020.
%   2. Travesaño trasero ENRASADO (y = 10..390 mm) + soporte monolítico de rodamientos y placa puente 40x6 mm
%      anclado en y = 10, 40, 70 mm (y simétricos 390, 360, 330 mm).
%   3. Masas reales completas de memoria_05 (24.62 kg suspendidos + 3.00 kg de ruedas = 27.62 kg totales).
%   4. Casos de carga LC1..LC6 incluyendo viento lateral de 503 (±127.6 N en largueros de elevación + 50.5 N lateral).
%   5. Verificación de pandeo de postes 2020 (ADM 6063-T5) y verificación de fijación de base de elevación.
% Ejes: x longitudinal (0 = cara trasera), y lateral (0 = cara izquierda), z vertical (0 = cara inferior del bastidor).
clear; clc;

%% 1. Datos del perfil y del vehículo
g = 9.81;
% Perfil V-slot 2020: Alux Profile 2020 (ficha técnica + STEP)
I  = 6.531e-9;                 % m^4, Ix = Iy [Alux Profile 2020] (STEP: 6530.1 mm^4)
c  = 0.010;                    % m, fibra extrema
S  = 6.688e-7;                 % m^3, Wx = Wy [Alux Profile 2020]
A  = 1.621e-4;                 % m^2  [Alux Profile 2020]
Jt = 8.963e-10;                % m^4, constante de torsión exacta de Saint-Venant (Prandtl 2D del STEP Alux 2020)
Wt = 8.17e-8;                  % m^3, módulo torsional efectivo J/|grad phi|_max (STEP Alux 2020)
E  = 69.6e9; G = 26.2e9;       % Pa, 6063 [Aluminum Design Manual]
Fty = 110e6; ny = 1.65;        % 6063-T5 [ADM], conservador frente a 6063-T66 Rp0.2 >= 200 MPa de Alux
Fadm = Fty/ny;                 % 66.7 MPa
mlin = 0.429;                  % kg/m [Alux Profile 2020]

% Envolvente exterior del chasis: 500 x 400 x 260 mm
Lx = 0.500; Ly = 0.400; Lz = 0.260; e = 0.010;
xs = [e Lx-e]; ys = [e Ly-e]; zs = [e Lz-e];

% Ruedas (Ø200 x 40 mm): ejes en x = 50 y 490 mm (L = 440 mm), vía b_w = 600 mm (s_r = 100 mm fuera de cara)
x_rr = 0.050; x_ft = 0.490;
s_r  = 0.100;
z_suelo = -0.059;              % m, suelo a 59 mm bajo la cara inferior del bastidor

% Subsistema de elevación (503)
% Base de la elevación (usuario, 2026-11-23): 2 x 2040 x 340 mm + 2 x 2020 x 50 mm, 40 mm de alto sobre el bastidor.
% CM de base + elevación + orientación sobre la cara superior del bastidor: 181.0 mm (theta = 15°) y 272.643 mm (theta = 70°).
% Masa de la base deducida del descenso del CM a 70° (243.0 + 40 = 283.0 mm sin base -> 272.643 mm con base; CM de la base
% a 20 mm): m_base = 10.874 (283.0 - 272.643)/(272.643 - 20) = 0.446 kg. SUPOSICIÓN hasta confirmar con el modelo.
m_base_el = 0.45;   % kg, masa de la base (usuario, 2026-11-23)
m_elev = 10.874 + m_base_el; m_mov = 2.4224 + 1.9055;
x_piv  = 0.054;
y_pl   = [0.5*Ly-0.11945, 0.5*Ly+0.11945];      % planos medios de las placas (sep. 238.9 mm)
Lbr    = 0.600;
% Cargas de viento lateral provenientes de 503 (NTE E.020, 75 km/h, C=1.5):
Fv_viento_par = 127.6*(22.12 + 50.5*0.040)/22.12;   % N, 139.2: par de 503 (22.12 N·m) + 50.5 N x 40 mm de la base. ESTIMACIÓN hasta rehacer 503
Fl_viento     = 50.5;          % N, fuerza lateral total del viento en la base de elevación

% Masas adicionales suspendidas en el bastidor (coincidentes con memoria_05)
m_gab      = 1.500;            % kg c/u (Ensto SPCP182510G 0.745 kg + contenido estimado 0.755 kg)
m_bat      = 1.560 + 0.344;    % kg (batería 7S3P 1.560 kg + Ensto Cubo D DABP122009G 0.344 kg)
m_mot_lado = 0.800 + 0.412 + 0.276;  % kg por lado trasero: motor 0.8 + soportes 0.412 + eje/brida/rod 0.276
m_del_lado = 0.060 + 0.749 + 0.059;  % kg por lado delantero: servo 0.06 + F2/K1 AISI 1018 (388+209) + ejes/DP4/topes 0.152 + cubo/rod 0.059
m_herrajes = 0.320 + 0.450 + 0.650;  % kg: placas L + soportes gabinetes + escuadras/tornillería
L_cut      = 6.320;            % m, suma de los largos de corte del BOM (BOM_estructura.md); el modelo usa ejes de perfil
% Masa de diseño: 29.0 kg (memoria_05) frente a 27.62 kg reales -> 1.38 kg de cubierta y cableado.
% SUPOSICIÓN: ese margen se reparte sobre el bastidor en proporción a la longitud de perfil (como los herrajes).
m_margen   = 29.0 - (27.62 + m_base_el);     % kg (0.93 kg con la base de la elevación)

kd = 2.0;                      % factor dinámico vertical (SUPOSICIÓN)
h_obst = 0.020;                % m, obstáculo bajo rueda delantera izquierda

%% 2. Nodos y elementos
N = []; addN = @(N,p) [N; p];
for zz = zs, for yy = ys, for xx = xs, N = addN(N,[xx yy zz]); end, end, end
nidN = @(N,p) find(all(abs(N - p) < 1e-6, 2), 1);

xi = sort(unique([xs x_rr x_ft x_piv 0.110 0.150 0.350 0.320]));
for zz = zs, for yy = ys, for xx = xi
    if isempty(nidN(N,[xx yy zz])), N = addN(N,[xx yy zz]); end
end, end, end
for yy = y_pl, for xx = unique([xs x_piv 0.110 0.250]), N = addN(N,[xx yy zs(2)]); end, end
for xx = [0.150 0.350], for yy = [0.5*Ly-0.065, 0.5*Ly+0.065], N = addN(N,[xx yy zs(1)]); end, end

% Nodos en travesaño trasero enrasado (x = x_rr, z = zs(1)) donde ancla la placa puente (y = 40, 70, 200, 330, 360 mm)
y_br_rr = [0.040 0.070 0.5*Ly Ly-0.070 Ly-0.040];
for yy = y_br_rr, N = addN(N,[x_rr yy zs(1)]); end
% Nodo central en travesaño delantero inferior (x = x_ft, y = 200, z = 10) para restricción lateral simétrica
N = addN(N,[x_ft 0.5*Ly zs(1)]);

% Nodos en el poste delantero donde ancla el soporte de pivote (z = 160, 210 mm)
z_br = [0.160 0.210];
for yy = ys, for zz = z_br, N = addN(N,[x_ft yy zz]); end, end

% Nodos de contacto de las 4 ruedas en el suelo (z = z_suelo = -0.059 m)
for xx = [x_rr x_ft], for yy = [-s_r Ly+s_r], N = addN(N,[xx yy z_suelo]); end, end

nid = @(p) nidN(N,p);
El = [];
addLine = @(El,pts) [El; [pts(1:end-1)' pts(2:end)']];
lineNodes = @(cond, key) sortrows([find(cond) N(cond,key)], 2);

% Largueros longitudinales exteriores (4) y de elevación (2)
for zz = zs, for yy = ys
    L = lineNodes(abs(N(:,2)-yy)<1e-6 & abs(N(:,3)-zz)<1e-6, 1); El = addLine(El, L(:,1)');
end, end
for yy = y_pl
    L = lineNodes(abs(N(:,2)-yy)<1e-6 & abs(N(:,3)-zs(2))<1e-6, 1); El = addLine(El, L(:,1)');
end
% Travesaños de extremos
for zz = zs, for xx = xs
    L = lineNodes(abs(N(:,1)-xx)<1e-6 & abs(N(:,3)-zz)<1e-6, 2); El = addLine(El, L(:,1)');
end, end
% Travesaños inferiores: batería (x=150, 350) y travesaño trasero ENRASADO (x=50, y=10..390)
for xx = [0.150 0.350 x_rr]
    L = lineNodes(abs(N(:,1)-xx)<1e-6 & abs(N(:,3)-zs(1))<1e-6, 2); El = addLine(El, L(:,1)');
end
% Postes verticales (4)
for yy = ys, for xx = xs
    L = lineNodes(abs(N(:,1)-xx)<1e-6 & abs(N(:,2)-yy)<1e-6 & N(:,3) >= zs(1)-1e-6, 3); El = addLine(El, L(:,1)');
end, end
nEf = size(El,1);   % elementos de perfil V-slot 2020

% Enlaces rígidos de soportes mecanizados (delantero al poste, trasero monolítico a larguero + travesaño enrasado)
for k2 = 1:2
    yy = ys(k2); yw_arr = [-s_r Ly+s_r];
    % Delantero: rueda -> poste en z = 10, 160, 210 mm
    nw_f = nid([x_ft yw_arr(k2) z_suelo]);
    for zz = [zs(1) z_br], El = [El; nw_f nid([x_ft yy zz])]; end
    % Trasero: rueda -> soporte monolítico anclado en y=10,40,70 (izq) o y=390,360,330 (der)
    nw_r = nid([x_rr yw_arr(k2) z_suelo]);
    if k2 == 1, y_anc = [ys(1) 0.040 0.070]; else, y_anc = [ys(2) Ly-0.040 Ly-0.070]; end
    for ya = y_anc, El = [El; nw_r nid([x_rr ya zs(1)])]; end
end
nN = size(N,1); nE = size(El,1);

%% 3. Masa del bastidor (longitud neta de perfiles V-slot)
Lel = vecnorm(N(El(1:nEf,2),:) - N(El(1:nEf,1),:), 2, 2);   % longitudes entre ejes de perfil (rigidez)
m_bast = mlin*L_cut;                                         % masa con los largos de corte del BOM

%% 4. Matriz de rigidez
K = zeros(6*nN);
T = cell(nE,1);
for k = 1:nE
    fr = 1 + 49*(k > nEf);
    [ke, Tk] = viga3d(N(El(k,1),:), N(El(k,2),:), E*fr, G*fr, A, I, I, Jt);
    T{k} = Tk; d = [6*El(k,1)-5:6*El(k,1), 6*El(k,2)-5:6*El(k,2)];
    K(d,d) = K(d,d) + Tk'*ke*Tk;
end

%% 5. Casos de carga
casos = {'LC1 estático', ...
         'LC2 dinámico kd=2', ...
         'LC3 pendiente 16° + a=0.3 m/s^2', ...
         'LC4 rueda del. izq. obstáculo 20 mm', ...
         'LC5 estático + viento lateral 503', ...
         'LC6 pendiente 16° + viento lateral 503'};
apoyos = [nid([x_rr -s_r z_suelo]) nid([x_rr Ly+s_r z_suelo]) nid([x_ft -s_r z_suelo]) nid([x_ft Ly+s_r z_suelo])];
% Posición de la elevación (dato del usuario, 2026-11-22): CM de elevación + orientación a 142.4 mm
% sobre la cara superior del bastidor en la posición baja (theta = 15°) y a 243.0 mm en la alta (theta = 70.31°).
% Se elige con la variable de entorno POS_ELEV ('baja' o 'alta'; por defecto 'baja').
pos_elev = getenv('POS_ELEV'); if isempty(pos_elev), pos_elev = 'baja'; end
if strcmp(pos_elev, 'alta'), th = 70; dz_el = 0.272643; else, th = 15; dz_el = 0.181; end
% ESTIMACIÓN opcional (2026-11-23): DZ_BASE [m] sube el CM por la base pendiente del 503 (0.040) y FV_PAR [N] reemplaza el par de viento.
dz_base = str2double(getenv('DZ_BASE')); if isnan(dz_base), dz_base = 0; end
dz_el = dz_el + dz_base;
fv_env = str2double(getenv('FV_PAR')); if ~isnan(fv_env), Fv_viento_par = fv_env; end
z_cg_el = dz_el + (Lz - zs(2));   % m, CM de elevación sobre el eje del larguero superior
fprintf('Posición de la elevación: %s (theta = %.2f°), CM a %.1f mm sobre la cara superior\n', pos_elev, th, dz_el*1e3);
x_cg_mov = (2.4224*Lbr*cosd(th) + 1.9055*(Lbr/2)*cosd(th))/m_mov;
res = struct();

for lc = 1:6
    F = zeros(6*nN,1);
    wind_on = 0;
    switch lc
        case 1, fz = 1;        fx = 0;
        case 2, fz = kd;       fx = 0;
        case 3, fz = cosd(16); fx = -(sind(16) + 0.3/g);
        case 4, fz = 1;        fx = 0;
        case 5, fz = 1;        fx = 0;                     wind_on = 1;
        case 6, fz = cosd(16); fx = -(sind(16) + 0.3/g);   wind_on = 1;
    end
    % Peso propio del perfil + herrajes repartidos
    % masa de perfil (largos de corte) + herrajes + margen de diseño, repartida según la longitud entre ejes
    scale_her = (m_bast + m_herrajes + m_margen)/(mlin*sum(Lel));
    for k = 1:nEf
        w = mlin*Lel(k)*scale_her*g/2;
        for n = El(k,:), F(6*n-3) = F(6*n-3) - fz*w; F(6*n-5) = F(6*n-5) + fx*w; end
    end
    % Elevación: peso fijo + par parte móvil + viento lateral 503 (si wind_on)
    Wfix = (m_elev - m_mov)*g; Wmov = m_mov*g;
    Mmov = Wmov*x_cg_mov;
    dxp = 0.110 - x_piv;
    for ip = 1:2
        yy = y_pl(ip);
        n1 = nid([x_piv yy zs(2)]); n2 = nid([0.110 yy zs(2)]);
        F(6*n1-3) = F(6*n1-3) - fz*(Wfix + Wmov)/2 + fz*Mmov/2/dxp;
        F(6*n2-3) = F(6*n2-3) - fz*Mmov/2/dxp;
        F(6*n1-5) = F(6*n1-5) + fx*(Wfix + Wmov)/2;
        F(6*n1-1) = F(6*n1-1) + fx*(Wfix+Wmov)/2*z_cg_el;  % altura del CM de elevación sobre el eje del larguero superior
        if wind_on
            sg_w = 2*ip - 3;  % -1 en lado izq (empuja hacia abajo lado der), +1 lado der
            F(6*n1-3) = F(6*n1-3) + sg_w * Fv_viento_par;
            F(6*n1-4) = F(6*n1-4) - Fl_viento/2;         % viento lateral en -y
        end
    end
    % Gabinetes laterales
    for yy = ys, for zz = zs, for xx = [0.110 0.320]
        n = nid([xx yy zz]); F(6*n-3) = F(6*n-3) - fz*m_gab*g/4; F(6*n-5) = F(6*n-5) + fx*m_gab*g/4;
    end, end, end
    % Batería sobre los travesaños inferiores
    for xx = [0.150 0.350], for yy = [0.5*Ly-0.065, 0.5*Ly+0.065]
        n = nid([xx yy zs(1)]); F(6*n-3) = F(6*n-3) - fz*m_bat*g/4; F(6*n-5) = F(6*n-5) + fx*m_bat*g/4;
    end, end
    % Motores y soportes traseros en largueros inferiores (x = x_rr)
    for yy = ys
        n = nid([x_rr yy zs(1)]);
        F(6*n-3) = F(6*n-3) - fz*m_mot_lado*g; F(6*n-5) = F(6*n-5) + fx*m_mot_lado*g;
    end
    % Servos y pivotes delanteros en postes delanteros (x = x_ft, z = 160 mm)
    for yy = ys
        n = nid([x_ft yy z_br(1)]);
        F(6*n-3) = F(6*n-3) - fz*m_del_lado*g; F(6*n-5) = F(6*n-5) + fx*m_del_lado*g;
    end

    % En viento lateral, los 4 neumáticos reaccionan por fricción en el suelo (+Fl_viento/4 en +y)
    if wind_on
        for iw = 1:4, F(6*apoyos(iw)-4) = F(6*apoyos(iw)-4) + Fl_viento/4; end
    end

    % Apoyos: z en las 4 ruedas; x en las traseras (tracción); y simétrico en el plano medio del bastidor
    n_c1 = nid([x_rr 0.5*Ly zs(1)]); n_c2 = nid([x_ft 0.5*Ly zs(1)]);
    fij = [6*apoyos-3, 6*apoyos(1:2)-5, 6*n_c1-4, 6*n_c2-4];
    lib = setdiff(1:6*nN, fij);
    U = zeros(6*nN,1);
    U(lib) = K(lib,lib) \ F(lib);
    if lc == 4
        Uu = zeros(6*nN,1); Uu(6*apoyos(3)-3) = 1;
        Uu(lib) = -K(lib,lib) \ (K(lib,fij)*Uu(fij));
        Rg = K*U - F; Ru = K*Uu;
        rz_g = Rg(6*apoyos-3); rz_u = Ru(6*apoyos-3);
        d_star = min(-rz_g(rz_u < 0)./rz_u(rz_u < 0));
        res(lc).d_star = d_star*1e3;
        U = U + min(h_obst, d_star)*Uu;
    end
    R = K*U - F;

    % Esfuerzos en elementos V-slot 2020 (usando Wt = 81.7 mm^3 exacto del STEP)
    smax = 0; kmax = 0; taum = 0; mj = 0; vj = 0; Ncomp_max = 0; Fe = zeros(nEf,12);
    for k = 1:nEf
        d = [6*El(k,1)-5:6*El(k,1), 6*El(k,2)-5:6*El(k,2)];
        [ke,~] = viga3d(N(El(k,1),:), N(El(k,2),:), E, G, A, I, I, Jt);
        f = ke*T{k}*U(d); Fe(k,:) = f';
        Mmax = max([hypot(f(5),f(6)) hypot(f(11),f(12))]);
        mj = max(mj,Mmax); vj = max(vj, max(hypot(f(2),f(3)), hypot(f(8),f(9))));
        if f(1) > 0, Ncomp_max = max(Ncomp_max, f(1)); end  % compresión en barra
        sgm = abs(f(1))/A + Mmax/S;
        tau = max(abs(f(4)),abs(f(10)))/Wt;
        s = sqrt(sgm^2 + 3*tau^2); taum = max(taum,tau);
        if s > smax, smax = s; kmax = k; end
    end
    pitch = mean([U(6*nid([x_piv y_pl(1) zs(2)])-1), U(6*nid([x_piv y_pl(2) zs(2)])-1)]);
    res(lc).nombre = casos{lc}; res(lc).smax = smax/1e6; res(lc).taum = taum/1e6;
    res(lc).Mj = mj; res(lc).Vj = vj; res(lc).elem = kmax; res(lc).Ncomp = Ncomp_max;
    res(lc).wmax = max(abs(U(3:6:end)))*1e3; res(lc).pitch = rad2deg(pitch);
    res(lc).Rz = R(6*apoyos-3)';
end

%% 6. Verificación de pandeo en postes verticales 2020 (L = 220 mm, ADM 6063-T5)
L_poste = 0.220;
rg = sqrt(I/A);
K_ef = 1.0;                    % arriostrado por marcos superior e inferior (conservador K=1.0; también mostramos K=2.0)
lam1 = K_ef * L_poste / rg;
lam2 = 2.0  * L_poste / rg;
P_cr1 = pi^2 * E * I / (K_ef * L_poste)^2;
P_cr2 = pi^2 * E * I / (2.0  * L_poste)^2;
% Fuerza máxima de compresión en postes entre todos los casos
P_comp_max = max([res.Ncomp]);
% Tensión admisible ADM 6063-T5 a pandeo para columna intermedia (Fty=110 MPa, Bc=135.4 MPa, Dc=0.92 MPa, C=66)
Fcr_adm1 = (135.4 - 0.92*lam1)/ny;   % MPa (lam1 = 34.6 < 66 -> pandeo inelástico ADM)
P_adm_adm1 = Fcr_adm1 * 1e6 * A;

%% 7. Rigidez torsional del bastidor (par unitario en eje delantero)
n_c1 = nid([x_rr 0.5*Ly zs(1)]); n_c2 = nid([x_ft 0.5*Ly zs(1)]);
fij_t = [6*apoyos(1:2)-3, 6*n_c2-3, 6*apoyos(1:2)-5, 6*n_c1-4, 6*n_c2-4];
lib_t = setdiff(1:6*nN, fij_t);
Ft = zeros(6*nN,1);
Ft(6*apoyos(3)-3) = +1.0; Ft(6*apoyos(4)-3) = -1.0;  % par = 1 N * 0.600 m = 0.600 N·m
Ut = zeros(6*nN,1); Ut(lib_t) = K(lib_t,lib_t) \ Ft(lib_t);
phi_t = rad2deg((Ut(6*apoyos(3)-3) - Ut(6*apoyos(4)-3)) / (Ly + 2*s_r));
K_tors = (1.0 * (Ly + 2*s_r)) / phi_t;

%% 8. Resultados
fprintf('Nodos: %d | Elementos perfil: %d | Longitud entre ejes: %.2f m | Largo de corte (BOM): %.2f m | Masa perfil: %.2f kg\n', nN, nEf, sum(Lel), L_cut, m_bast);
fprintf('Masa suspendida en el modelo (masa de diseño): %.2f kg (incluye %.2f kg de margen de cubierta y cableado)\n', ...
    m_bast + m_herrajes + m_margen + m_elev + 2*m_gab + m_bat + 2*m_mot_lado + 2*m_del_lado, m_margen);
fprintf('Constantes STEP Alux 2020: J = %.1f mm^4, Wt = %.1f mm^3 | Fadm (6063-T5, ny=1.65) = %.1f MPa\n\n', Jt*1e12, Wt*1e9, Fadm/1e6);
for lc = 1:6
    r = res(lc);
    fprintf('%-40s  smax = %5.1f MPa (FS = %4.2f)  tau_max = %4.1f MPa  w_max = %5.3f mm  pitch = %+6.4f°\n', ...
        r.nombre, r.smax, Fadm/1e6/r.smax, r.taum, r.wmax, r.pitch);
    fprintf('   Reacciones Rz [N] (RI, RD, FI, FD): %s  |  M_max = %.2f N·m, V_max = %.1f N\n', ...
        mat2str(round(r.Rz,1)), r.Mj, r.Vj);
    k = r.elem; fprintf('   Elemento crítico: (%.0f,%.0f,%.0f)-(%.0f,%.0f,%.0f) mm\n', N(El(k,1),:)*1e3, N(El(k,2),:)*1e3);
end
fprintf('\n=== RIGIDEZ TORSIONAL Y PANDEO DE POSTES ===\n');
fprintf('  Rigidez torsional del bastidor (entre huellas 600 mm): %.1f N·m/°\n', K_tors);
fprintf('  Alzamiento rueda del. que descarga diagonal (LC4): %.2f mm\n', res(4).d_star);
fprintf('  Pandeo poste 2020 (L=220 mm, rg=%.2f mm): lambda(K=1)=%.1f, P_adm(ADM)=%.0f N vs P_comp_max=%.1f N (FS=%.1f)\n', ...
    rg*1e3, lam1, P_adm_adm1, P_comp_max, P_adm_adm1/P_comp_max);
fprintf('  Referencia Euler: P_cr(K=1)=%.0f N, P_cr(K=2)=%.0f N\n', P_cr1, P_cr2);

function [ke, T] = viga3d(p1, p2, E, G, A, Iy, Iz, J)
L = norm(p2-p1); ex = (p2-p1)/L;
ref = [0 0 1]; if abs(dot(ex,ref)) > 0.99, ref = [1 0 0]; end
ey = cross(ref, ex); ey = ey/norm(ey); ez = cross(ex, ey);
R = [ex; ey; ez]; T = blkdiag(R,R,R,R);
k = zeros(12);
a = E*A/L; t = G*J/L;
bz = E*Iz/L^3; by = E*Iy/L^3;
k([1 7],[1 7]) = a*[1 -1; -1 1];
k([4 10],[4 10]) = t*[1 -1; -1 1];
idz = [2 6 8 12];
k(idz,idz) = bz*[12 6*L -12 6*L; 6*L 4*L^2 -6*L 2*L^2; -12 -6*L 12 -6*L; 6*L 2*L^2 -6*L 4*L^2];
idy = [3 5 9 11];
k(idy,idy) = by*[12 -6*L -12 -6*L; -6*L 4*L^2 6*L 2*L^2; -12 6*L 12 6*L; -6*L 2*L^2 6*L 4*L^2];
ke = k;
end
