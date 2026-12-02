%% MEMORIA 14 - BASTIDOR, MASA Y CG CON EL ENSAMBLE COMPLETO DEL STEP (2026-12-02)
% Reemplaza a memoria_05 (masa y CG) y memoria_08 (pórtico) con la geometría y las masas de
% "ENSAMBLE COMPLETO.step". Mismo método, perfil, criterios y casos de carga que memoria_08.
% Ejes: x longitudinal (0 = cara trasera), y lateral (0 = cara izquierda), z vertical (0 = cara inferior).
% STEP -> .tex: x = -Z - 46.07, y = X + 120.79, z = Y + 73.14 (mm).
% Masas por grupo: volumen del STEP x densidad (Al 2700, 5052 2680, acero 7850, ABS 1050, POM 1410, bronce 8900)
% o masa de ficha/usuario: NMRVS40 1.21 kg (usuario), 34HS31 2.30 kg (ficha), 17HS16 0.31 kg (502), MS-80 0.35 kg,
% KFL08 26.4 g, servo 60 g, 6001 19.5 g, 6800 5 g, motorreductor de tracción 0.8 kg (usuario), rueda 0.75 kg
% (usuario), gabinete 0.745 kg + contenido 0.755 kg, Cubo D 0.344 kg + batería 1.560 kg. Perfil 2020 con la masa
% lineal de la ficha (0.429 kg/m x 8.292 m). Escuadras de aluminio (usuario). Masa de diseño = masa real (usuario).
% CM de la elevación en 15° y 70°: paralelogramo del STEP (brazos de 600 mm que giran en x = 45 mm;
% acoplador y orientación en traslación).
% SUPOSICIÓN S5: la base de 40 mm (2 x 2040 + 2 x 2020) se modela como un marco rígido apoyado en los tres
% largueros (y = 10, 248.9, 330) en x = 10 y 80 mm; la carga de la elevación entra por sus placas (y = 10 y
% 248.9) y la del motorreductor en y = 304, repartidas entre los dos perfiles 2040 por estática.
clear; clc;
POS = getenv('POS_ELEV'); if isempty(POS), POS = 'baja'; end
g = 9.81;

%% 1. Perfil y criterios (memoria_08)
I = 6.531e-9; S = 6.688e-7; A = 1.621e-4; Jt = 8.963e-10; Wt = 8.17e-8;
E = 69.6e9; G = 26.2e9; Fty = 110e6; ny = 1.65; Fadm = Fty/ny; mlin = 0.429;
Ly = 0.400; x_rr = 0.076; x_ft = 0.486; x_po = 0.490; s_r = 0.100; h0 = 0.059; z_suelo = -h0;
kd = 2.0; h_obst = 0.020; Lw = x_ft - x_rr;
Fv_viento_par = 127.6*(22.12 + 50.5*0.040)/22.12; Fl_viento = 50.5;     % 503 (sin cambios)

%% 2. Masas por grupo [kg, x, y, z en m] (STEP)
L_cut = 6*0.460 + 5*0.360 + 5*0.260 + 4*0.328 + 2*0.220 + 2*0.2189 + 2*0.1211;
if strcmp(POS,'alta'), th = 70; el = [4.230 0.0993 0.1450 0.5694]; ori = [1.379 0.2128 0.1286 1.1167];
else,                  th = 15; el = [4.230 0.2058 0.1450 0.4539]; ori = [1.379 0.6081 0.1286 0.7441]; end
B = {
 'Elevación (sin orientación ni motorreductor)', el;
 'Orientación',                                  ori;
 'Motorreductor de elevación',                   [3.510 0.1203 0.3041 0.3816];
 'Base de 40 mm',                                [0.596 0.0450 0.1700 0.2807];
 'Perfil 2020 del bastidor',                     [mlin*L_cut 0.2465 0.2112 0.1163];
 'Escuadras, placas L, tornillería y tuercas',   [1.118 0.2119 0.2041 0.1273];
 'Soportes de gabinete F3',                      [1.196 0.3000 0.2000 0.0738];
 'Placa base de batería F4',                     [0.343 0.2900 0.2000 0.0220];
 'Gabinete izquierdo SABP + contenido',          [1.500 0.3000 0.0710 0.1105];
 'Gabinete derecho SPCP + contenido',            [1.500 0.3000 0.3290 0.1105];
 'Batería + Cubo D',                             [1.904 0.2900 0.2000 0.0660];
 'Tracción (sin ruedas)',                        [2.621 0.0760 0.2000 0.0362];
 'Dirección (sin ruedas)',                       [1.687 0.4840 0.2000 0.1350];
 'Ruedas traseras',                              [1.500 0.0760 0.2000 0.0410];
 'Ruedas delanteras',                            [1.500 0.4860 0.2000 0.0410]};
D = cell2mat(B(:,2)); m = D(:,1); P = D(:,2:4);
m_real = sum(m); cg = sum(m.*P)/m_real; h_cm = cg(3) + h0; L_cm = cg(1) - x_rr; m_dis = m_real;
fprintf('=== MASA Y CG (elevación %s, theta = %d°) ===\n', POS, th);
for i = 1:size(B,1), fprintf('  %-46s %6.3f kg  (%4.0f, %4.0f, %4.0f) mm\n', B{i,1}, m(i), P(i,:)*1e3); end
me = sum(m(1:4)); ce = sum(m(1:4).*P(1:4,:))/me;
fprintf('  Base + elevación + orientación: %.3f kg, CM a %.1f mm sobre la cara superior, x = %.1f mm\n', me, (ce(3)-0.260)*1e3, ce(1)*1e3);
fprintf('  Masa real = masa de diseño = %.2f kg | CG: h = %.1f mm, y = %.1f mm, distancia al eje trasero = %.1f mm\n', ...
    m_real, h_cm*1e3, cg(2)*1e3, L_cm*1e3);
fprintf('  Reparto trasero/delantero %.1f / %.1f %% | vuelco lateral %.1f°, trasero %.1f°\n', ...
    100*(x_ft-cg(1))/Lw, 100*(cg(1)-x_rr)/Lw, atand(0.30/h_cm), atand(L_cm/h_cm));

%% 3. Geometría (ejes de perfil)
mem = [10 10 10 10 10 250; 10 390 10 10 390 250; 490 10 10 490 10 250; 490 390 10 490 390 250;
  10 248.9 10 10 248.9 250; 142 10 10 142 10 250; 142 390 10 142 390 250;
  10 10 10 490 10 10; 10 390 10 490 390 10; 10 10 250 490 10 250; 10 390 250 490 390 250;
  10 10 10 10 390 10; 10 10 250 10 390 250; 490 10 10 490 390 10; 490 10 250 490 390 250; 490 10 184 490 390 184;
  76 10 10 76 390 10; 142 10 10 142 390 10;
  142 94 10 490 94 10; 142 167 10 490 167 10; 142 233 10 490 233 10; 142 306 10 490 306 10;
  10 248.9 250 490 248.9 250; 10 330 250 490 330 250]/1e3;
ysp = [0.010 0.2489 0.330]; xb = [0.010 0.080];
extra = [];
for yy = ysp, for xx = xb, extra = [extra; xx yy 0.250]; end, end
for yy = [0.010 0.094 0.306 0.390], for xx = [0.200 0.300 0.400], extra = [extra; xx yy 0.010]; end, end
for yy = [0.167 0.233], for xx = [0.190 0.390], extra = [extra; xx yy 0.010]; end, end
for yy = [0.040 0.070 0.200 0.330 0.360], extra = [extra; x_rr yy 0.010]; end
extra = [extra; x_po 0.200 0.010];
for yy = [0.010 0.390], for zz = [0.160 0.210], extra = [extra; x_po yy zz]; end, end
Pn = [mem(:,1:3); mem(:,4:6); extra];
N = []; for i = 1:size(Pn,1), if isempty(N) || ~any(all(abs(N-Pn(i,:))<1e-6,2)), N = [N; Pn(i,:)]; end, end
for a = 1:size(mem,1), for b = 1:size(mem,1)
    p = cruce(mem(a,:), mem(b,:)); if ~isempty(p) && ~any(all(abs(N-p)<1e-6,2)), N = [N; p]; end
end, end
El = [];
for k = 1:size(mem,1)
    p1 = mem(k,1:3); p2 = mem(k,4:6); dd = p2-p1; t = (N-p1)*dd'/(dd*dd');
    on = find(vecnorm(N-(p1+t.*dd),2,2) < 1e-6 & t > -1e-9 & t < 1+1e-9); [~,o] = sort(t(on)); on = on(o);
    El = [El; on(1:end-1) on(2:end)];
end
nEf = size(El,1);
% base rígida (S5): nodos en z = 0.280 sobre cada 2040 en y de apoyos y de cargas
yb = [0.010 0.2489 0.304 0.330];
for xx = xb, for yy = yb, N = [N; xx yy 0.280]; end, end
nid = @(p) find(all(abs(N-p)<1e-6,2),1);
Er = [];
for xx = xb, for i = 1:numel(yb)-1, Er = [Er; nid([xx yb(i) 0.280]) nid([xx yb(i+1) 0.280])]; end, end
for yy = [0.010 0.330], Er = [Er; nid([xb(1) yy 0.280]) nid([xb(2) yy 0.280])]; end
Elink = [];
for xx = xb, for yy = ysp, Elink = [Elink; nid([xx yy 0.280]) nid([xx yy 0.250])]; end, end
% ruedas y enlaces de los soportes
for yw = [-s_r Ly+s_r], N = [N; x_rr yw z_suelo; x_ft yw z_suelo]; end
nid = @(p) find(all(abs(N-p)<1e-6,2),1);
yy2 = [0.010 0.390]; yw2 = [-s_r Ly+s_r];
for k2 = 1:2
    nf = nid([x_ft yw2(k2) z_suelo]); for zz = [0.010 0.160 0.210], Er = [Er; nf nid([x_po yy2(k2) zz])]; end
    nr = nid([x_rr yw2(k2) z_suelo]);
    if k2 == 1, ya = [0.010 0.040 0.070]; else, ya = [0.390 0.360 0.330]; end
    for i = 1:3, Er = [Er; nr nid([x_rr ya(i) 0.010])]; end
end
El = [El; Elink; Er]; nLk = size(Elink,1);
nN = size(N,1); nE = size(El,1);
Lel = vecnorm(N(El(1:nEf,2),:) - N(El(1:nEf,1),:),2,2);

%% 4. Rigidez
K = zeros(6*nN); Tc = cell(nE,1);
for k = 1:nE
    fr = 1 + 49*(k > nEf);
    [ke,Tk] = viga3d(N(El(k,1),:), N(El(k,2),:), E*fr, G*fr, A, I, I, Jt);
    Tc{k} = Tk; dd = [6*El(k,1)-5:6*El(k,1), 6*El(k,2)-5:6*El(k,2)]; K(dd,dd) = K(dd,dd) + Tk'*ke*Tk;
end

%% 5. Casos de carga
ap = [nid([x_rr -s_r z_suelo]) nid([x_rr Ly+s_r z_suelo]) nid([x_ft -s_r z_suelo]) nid([x_ft Ly+s_r z_suelo])];
n_c1 = nid([x_rr 0.200 0.010]); n_c2 = nid([x_po 0.200 0.010]);
fij = [6*ap-3, 6*ap(1:2)-5, 6*n_c1-4, 6*n_c2-4]; lib = setdiff(1:6*nN, fij);
scale = (m(5) + m(6))/(mlin*sum(Lel));
nom = {'LC1','LC2','LC3','LC4','LC5','LC6'};
fprintf('\n=== PÓRTICO (%d nodos, %d elementos de perfil, %.2f m de corte) ===\n', nN, nEf, L_cut);
for lc = 1:6
    F = zeros(6*nN,1); wind = lc >= 5;
    switch lc
        case {1,4,5}, fz = 1; fx = 0;
        case 2, fz = kd; fx = 0;
        case {3,6}, fz = cosd(16); fx = -(sind(16) + 0.3/g);
    end
    add = @(F,p,dof,v) addF(F, 6*nid(p)-6+dof, v);
    for k = 1:nEf
        w = mlin*Lel(k)*scale*g/2;
        for n = El(k,:), F(6*n-3) = F(6*n-3) - fz*w; F(6*n-5) = F(6*n-5) + fx*w; end
    end
    % cargas sobre la base rígida: (masa, x, y, z) repartidas a x = 10/80 por estática y en y a nodos
    grp = {[m(1)+m(2), (m(1)*P(1,:)+m(2)*P(2,:))/(m(1)+m(2))], [0.010 0.2489]; [m(3) P(3,:)], 0.304; [m(4) P(4,:)], [0.010 0.2489 0.304 0.330]};
    for gi = 1:3
        q = grp{gi,1}; ys = grp{gi,2}; W = q(1)*g; xg = q(2); yg = q(3); zg = q(4);
        f80 = (xg - xb(1))/(xb(2)-xb(1)); fy = ones(size(ys))/numel(ys);
        if numel(ys) == 2, fy = [(ys(2)-yg) (yg-ys(1))]/(ys(2)-ys(1)); end
        dM = fx*W*(zg-0.280)/(xb(2)-xb(1));
        for j = 1:numel(ys)
            n10 = nid([xb(1) ys(j) 0.280]); n80 = nid([xb(2) ys(j) 0.280]);
            F(6*n10-3) = F(6*n10-3) + fy(j)*(-fz*W*(1-f80) + dM); F(6*n80-3) = F(6*n80-3) + fy(j)*(-fz*W*f80 - dM);
            F(6*n10-5) = F(6*n10-5) + fy(j)*fx*W/2;       F(6*n80-5) = F(6*n80-5) + fy(j)*fx*W/2;
        end
    end
    if wind
        for ip = 1:2
            sg = 2*ip-3; yy = [0.010 0.2489];
            for xx = xb, n = nid([xx yy(ip) 0.280]); F(6*n-3) = F(6*n-3) + sg*Fv_viento_par/2; F(6*n-4) = F(6*n-4) - Fl_viento/4; end
        end
        for iw = 1:4, F(6*ap(iw)-4) = F(6*ap(iw)-4) + Fl_viento/4; end
    end
    % gabinetes + soportes F3 (regla de la palanca entre larguero y longitudinal)
    for sd = 1:2
        if sd == 1, ya = 0.010; ybb = 0.094; yc = P(9,2); mg = m(9) + m(7)/2;
        else,       ya = 0.390; ybb = 0.306; yc = P(10,2); mg = m(10) + m(7)/2; end
        fb = (yc-ya)/(ybb-ya);
        for xx = [0.200 0.300 0.400]
            na = nid([xx ya 0.010]); nb = nid([xx ybb 0.010]);
            F(6*na-3) = F(6*na-3) - fz*mg*g/3*(1-fb); F(6*nb-3) = F(6*nb-3) - fz*mg*g/3*fb;
            F(6*na-5) = F(6*na-5) + fx*mg*g/3*(1-fb); F(6*nb-5) = F(6*nb-5) + fx*mg*g/3*fb;
        end
    end
    for yy = [0.167 0.233], for xx = [0.190 0.390]
        n = nid([xx yy 0.010]); F(6*n-3) = F(6*n-3) - fz*(m(11)+m(8))*g/4; F(6*n-5) = F(6*n-5) + fx*(m(11)+m(8))*g/4;
    end, end
    for yy = [0.010 0.390]
        n = nid([x_rr yy 0.010]); F(6*n-3) = F(6*n-3) - fz*m(12)/2*g; F(6*n-5) = F(6*n-5) + fx*m(12)/2*g;
        n = nid([x_po yy 0.160]); F(6*n-3) = F(6*n-3) - fz*m(13)/2*g; F(6*n-5) = F(6*n-5) + fx*m(13)/2*g;
    end
    U = zeros(6*nN,1); U(lib) = K(lib,lib)\F(lib);
    if lc == 4
        Uu = zeros(6*nN,1); Uu(6*ap(3)-3) = 1; Uu(lib) = -K(lib,lib)\(K(lib,fij)*Uu(fij));
        Rg = K*U - F; Ru = K*Uu; rg_ = Rg(6*ap-3); ru = Ru(6*ap-3);
        dstar = min(-rg_(ru<0)./ru(ru<0)); U = U + min(h_obst,dstar)*Uu;
    end
    R = K*U - F;
    smax = 0; kmax = 0; Nc = 0;
    for k = 1:nEf
        dd = [6*El(k,1)-5:6*El(k,1), 6*El(k,2)-5:6*El(k,2)];
        [ke,~] = viga3d(N(El(k,1),:), N(El(k,2),:), E, G, A, I, I, Jt);
        f = ke*Tc{k}*U(dd); Mm = max(hypot(f(5),f(6)), hypot(f(11),f(12)));
        s = sqrt((abs(f(1))/A + Mm/S)^2 + 3*(max(abs(f(4)),abs(f(10)))/Wt)^2);
        if abs(N(El(k,1),3)-N(El(k,2),3)) > 1e-6 && f(1) > 0, Nc = max(Nc, f(1)); end
        if s > smax, smax = s; kmax = k; end
    end
    % fuerza en los apoyos de la base (+ = la base tira hacia arriba del bastidor)
    Fl = zeros(1,nLk);
    for k = 1:nLk
        kk = nEf + k; dd = [6*El(kk,1)-5:6*El(kk,1), 6*El(kk,2)-5:6*El(kk,2)];
        [ke,~] = viga3d(N(El(kk,1),:), N(El(kk,2),:), 50*E, 50*G, A, I, I, Jt); f = ke*Tc{kk}*U(dd); Fl(k) = f(7);
    end
    res(lc).s = smax/1e6; res(lc).w = max(abs(U(3:6:end)))*1e3; res(lc).Rz = R(6*ap-3)'; res(lc).Nc = Nc; res(lc).Fl = Fl;
    fprintf('%s  smax = %5.1f MPa  FS = %4.2f  w = %5.3f mm  Rz (RI RD FI FD) = %s  crítico (%.0f,%.0f,%.0f)-(%.0f,%.0f,%.0f)\n', ...
        nom{lc}, res(lc).s, Fadm/1e6/res(lc).s, res(lc).w, mat2str(round(res(lc).Rz,1)), N(El(kmax,1),:)*1e3, N(El(kmax,2),:)*1e3);
end
fprintf('LC4: la rueda delantera opuesta se descarga con %.2f mm de alzamiento\n', dstar*1e3);

%% 6. Rigidez torsional y pandeo
fij_t = [6*ap(1:2)-3, 6*n_c2-3, 6*ap(1:2)-5, 6*n_c1-4, 6*n_c2-4]; lib_t = setdiff(1:6*nN, fij_t);
Ft = zeros(6*nN,1); Ft(6*ap(3)-3) = 1; Ft(6*ap(4)-3) = -1;
Ut = zeros(6*nN,1); Ut(lib_t) = K(lib_t,lib_t)\Ft(lib_t);
phi = rad2deg((Ut(6*ap(3)-3) - Ut(6*ap(4)-3))/(Ly+2*s_r));
fprintf('\nRigidez torsional: %.1f N·m/°\n', (Ly+2*s_r)/phi);
rg = sqrt(I/A); Lp = 0.240; lam = Lp/rg; Padm = (135.4 - 0.92*lam)/ny*1e6*A;
fprintf('Pandeo de postes (L = %.0f mm, lambda = %.1f): P_adm = %.0f N, compresión máx. = %.1f N\n', Lp*1e3, lam, Padm, max([res.Nc]));
FL = reshape([res.Fl], nLk, 6)';
fprintf('Apoyos de la base [N] (x=10: y=10, 248.9, 330 | x=80: y=10, 248.9, 330), + = tira hacia arriba:\n');
for lc = 1:6, fprintf('  %s %s\n', nom{lc}, mat2str(round(FL(lc,:),1))); end

%% 7. Cargas por rueda para 505 (masa de diseño)
W = m_dis*g; b = deg2rad(16);
Nf_dn = (W*cos(b)*L_cm + W*sin(b)*h_cm)/Lw;
fprintf('\nPara 505 (%.2f kg, L = %.0f mm): N_w delantera bajando 16° = %.1f N/rueda, F_lat = %.1f N\n', m_dis, Lw*1e3, Nf_dn/2, 0.6*Nf_dn/2);
fprintf('R_din delantera (LC2) = %.1f N, R_din trasera (LC2) = %.1f N\n', max(res(2).Rz(3:4)), max(res(2).Rz(1:2)));

function F = addF(F, i, v), F(i) = F(i) + v; end
function p = cruce(a, b)
p1 = a(1:3); d1 = a(4:6)-p1; p2 = b(1:3); d2 = b(4:6)-p2; p = [];
n = cross(d1,d2); if norm(n) < 1e-12, return; end
if abs(dot(p2-p1, n))/norm(n) > 1e-6, return; end
ts = [d1' -d2']\(p2-p1)';
if all(ts > -1e-9 & ts < 1+1e-9), p = p1 + ts(1)*d1; end
end
function [ke, T] = viga3d(p1, p2, E, G, A, Iy, Iz, J)
L = norm(p2-p1); ex = (p2-p1)/L;
ref = [0 0 1]; if abs(dot(ex,ref)) > 0.99, ref = [1 0 0]; end
ey = cross(ref, ex); ey = ey/norm(ey); ez = cross(ex, ey);
R = [ex; ey; ez]; T = blkdiag(R,R,R,R);
k = zeros(12); a = E*A/L; t = G*J/L; bz = E*Iz/L^3; by = E*Iy/L^3;
k([1 7],[1 7]) = a*[1 -1; -1 1]; k([4 10],[4 10]) = t*[1 -1; -1 1];
idz = [2 6 8 12]; k(idz,idz) = bz*[12 6*L -12 6*L; 6*L 4*L^2 -6*L 2*L^2; -12 -6*L 12 -6*L; 6*L 2*L^2 -6*L 4*L^2];
idy = [3 5 9 11]; k(idy,idy) = by*[12 -6*L -12 -6*L; -6*L 4*L^2 6*L 2*L^2; -12 6*L 12 6*L; -6*L 2*L^2 6*L 4*L^2];
ke = k;
end
