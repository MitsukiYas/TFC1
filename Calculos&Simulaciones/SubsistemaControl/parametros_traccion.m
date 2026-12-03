function [KT, PT] = parametros_traccion()
%PARAMETROS_TRACCION  Parámetros del control de tracción y dirección.
%   KT: firmware del Arduino (PI de cada rueda posterior y mando de los servos).
%   PT: vehículo, motorreductores, servomotores, neumáticos y escenario.
%   Todos los datos del vehículo se toman tal como están en la versión final de la
%   Sección 505 (Tabla tab:parametros_diseno_ackermann y texto) y del Capítulo 6.
%   Unidades SI salvo indicación. Los supuestos propios se marcan con SUPOSICIÓN.

%% ---------------- Vehículo (505) ----------------
PT.m    = 28.14;           % kg, masa de diseño (ensamble completo E1)
PT.g    = 9.81;
PT.r    = 0.10;            % m, radio efectivo de rueda
PT.fr   = 0.05;            % coeficiente de rodadura
PT.mu   = 0.60;            % coeficiente de adherencia
PT.L    = 0.410;           % m, distancia entre ejes
PT.b    = 0.546;           % m, separación entre pivotes (Ackermann)
PT.t    = 0.600;           % m, ancho de vía b_w (diferencial electrónico)
% Centro de gravedad: [elevación baja, elevación alta]
PT.cg_Lcm = [0.1742 0.1388];   % m, desde el eje posterior
PT.cg_hcm = [0.2725 0.3081];   % m, desde el suelo
% Por omisión, la elevación baja: es la más desfavorable para la adherencia (505)
% y además la tracción se hace con el mecanismo abajo en los desplazamientos (503).
PT.Lcm  = PT.cg_Lcm(1);
PT.hcm  = PT.cg_hcm(1);
PT.d_i_max = 35;           % grados, giro máximo de la rueda interior
PT.Rmin = PT.L/tand(PT.d_i_max) + PT.b/2;   % m, radio mínimo al centro del eje posterior (0.859 m)
PT.pend = 16;              % grados (requerimiento 4)
PT.a_ref = 0.30;           % m/s^2, aceleración de arranque
PT.v_nom = 1.0;            % m/s (requerimiento 3)
PT.J_rueda = 7.51e-3;      % kg·m^2, inercia de cada rueda posterior con semieje, brida y acople
PT.T_st    = 0.020;        % N·m, fricción de los sellos de los rodamientos de cada semieje
% SUPOSICIÓN: neumático trasero con fuerza longitudinal proporcional al deslizamiento
% hasta mu·N en un deslizamiento de 0.15; v mínima de 0.1 m/s para definirlo.
% (505 solo da mu; la forma de la curva no está publicada para esta rueda.)
PT.s_pico = 0.15;
PT.v_min  = 0.10;

%% ---------------- Motorreductor 42PG-775-67 (505, motor_42pg775) ----------------
% Relación lineal entre corriente y torque, y entre tensión y velocidad, a partir de
% los dos puntos del fabricante (vacío y nominal), como en 505. Valores en el eje de
% salida del reductor.
V = 24;
w0 = 120*2*pi/60;  I0 = 0.7;
wn = 105*2*pi/60;  In = 6.0;  Tn = 4.90;
PT.I0 = I0;
PT.kt = Tn/(In - I0);      % N·m/A (8 A -> 6.75 N·m, como en 505)
x = [I0 w0; In wn] \ [V; V];
PT.R = x(1);  PT.ke = x(2);
PT.I_bloqueo_fab = 24.5;
PT.i_red = 67;             % reducción planetaria
% SUPOSICIÓN: inductancia del motor despreciada (el fabricante no la publica).

%% ---------------- Encoder integrado del motor (505) ----------------
% Encoder Hall de 17 pulsos por vuelta del motor; con la reducción de 67:1 y la
% decodificación de los dos flancos de un canal (Capítulo 6): 2278 cuentas por vuelta.
PT.ppr = 17;
PT.cuentas = 2*PT.ppr*PT.i_red;

%% ---------------- Servomotores RDS3225 (505) ----------------
% Velocidad sin carga de 0.13 s/60° según la hoja de datos (dsservo_rds3225); 505 no
% la usa. Con torque y velocidad lineales hasta el torque de bloqueo de 2.35 N·m a
% 6.5 V (505) y el torque requerido en terreno plano de 1.49 N·m (505):
PT.w_servo0 = 60/0.13;                        % grados/s
PT.T_servo  = 1.49;  PT.T_bloq_servo = 2.35;  % N·m
PT.w_servo  = PT.w_servo0*(1 - PT.T_servo/PT.T_bloq_servo);   % grados/s
% SUPOSICIÓN: relación lineal entre torque y velocidad del servo; la posición la
% sigue sin error en régimen (lazo interno del servo).

%% ---------------- Controlador de puente H (603) ----------------
PT.I_lim = 8.0;  PT.d_max_abs = 0.99;

%% ---------------- Firmware ----------------
KT.Ts = 0.020;              % s, SUPOSICIÓN: mismo período de 20 ms que los otros lazos
KT.cuentas = PT.cuentas;
KT.I_lim = PT.I_lim;  KT.d_max_abs = PT.d_max_abs;  KT.V_mot = V;
V_dis = 25.2;               % V, tensión nominal de la batería 7S (606)
J_eq  = (PT.m/2)*PT.r^2 + PT.J_rueda;   % kg·m^2 por rueda: media masa del vehículo y la rueda
KT.tau_m = J_eq*PT.R/(PT.kt*PT.ke);
K = V_dis/PT.ke;            % (rad/s) por unidad de ciclo de trabajo
KT.tau_cl = 0.20;           % s, SUPOSICIÓN (criterio de diseño): 10 períodos de muestreo
KT.Kp = KT.tau_m/(KT.tau_cl*K);   % cancelación del polo mecánico con el cero del PI
KT.Ti = KT.tau_m;  KT.Ki = KT.Kp/KT.Ti;  KT.V_dis = V_dis;
KT.Kc = 0.02;               % por amperio sobre el límite, SUPOSICIÓN
% Mando de la dirección: con w_servo > 0 el firmware limita la velocidad de cada consigna
% de ángulo a la velocidad estimada del servo. La simulación (S4) muestra que esto
% aumenta el pico de corriente al entrar en el viraje, así que el diseño usa la
% curvatura pedida directamente (w_servo = 0).
KT.w_servo = 0;             % grados/s; 0: sin limitación
KT.L = PT.L; KT.b = PT.b; KT.t = PT.t; KT.r = PT.r;
% Límite de velocidad en curva v_lim(R) de 505: la rueda exterior no puede pedir más
% que la velocidad del motor en terreno plano (118 rpm a 24 V, 1.236 m/s). El firmware
% lo calcula con la tensión que mide el LTC2944, con el mismo modelo lineal de 505;
% para V_bat >= 24.2 V coincide con 505.
KT.R = PT.R; KT.ke = PT.ke;
KT.I_plano = PT.I0 + (PT.fr*PT.m*PT.g*PT.r/2)/PT.kt;   % A por motor en plano (0.69 N·m)
KT.limitar_curva = 1;
KT.kappa_max = 1/PT.Rmin;

%% ---------------- Escenario por omisión ----------------
PT.V_bat  = 29.4;
PT.t_arr  = 0.5;
PT.pend_t = [1e6 0];  PT.pend0 = 0;
PT.giro   = [1e6 1e6 0];    % [inicio, fin, curvatura 1/m] (positiva: izquierda)
PT.giro2  = [1e6 1e6 0];    % segundo tramo (maniobra en S)
PT.diferencial = 1;
PT.t_fin  = 10;
end
