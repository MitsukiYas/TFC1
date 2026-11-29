# 505 — Cambios propagados desde la estructura (504) y estado consolidado v3

> No se edita `505_subsistema_traccion_direccion.tex` hasta aprobación del usuario.
> Cálculos vigentes: `propagacion_505.py`, `memoria_05_masas_cg.m`, `memoria_09_soporte_pivote.m`, `memoria_10_pivote_delantero.m`, `memoria_11_traccion_trasera.m`, `memoria_13_servo_y_buje_delantero.m`.
> Criterios confirmados por el usuario: aluminio ADM $n_y = 1.65$, acero estático $\text{FS} \ge 1.5$, soldaduras AISC/Shigley $\tau_{\text{adm}} = 88.0\text{ MPa}$, fatiga rotativa DE-Goodman $n_f \ge 1.5$, rodamientos $s_0 \ge 2.0$ y vida ISO 281 $L_{10}$.

---

## 1. Datos de entrada consolidados (504 → 505)

| Parámetro | Antes (`505.tex`) | Ahora (consolidado v3) | Origen / estado |
|---|---|---|---|
| Vía entre ruedas $b_w$ | 380 mm | **600 mm** | Decisión $s = 100\text{ mm}$ (vuelco lateral y diferencial electrónico) |
| Distancia entre pivotes $b_{\text{piv}}$ | 380 mm | **546 mm** | Pivotes en $y = -73$ y $473\text{ mm}$ a altura del eje (Ackermann) |
| Distancia entre ejes $L$ | 450 mm | **440 mm** | Eje trasero en $x = 50\text{ mm}$, delantero en $x = 490\text{ mm}$ |
| Masa real / de diseño | 25.0 kg | **27.62 kg** real / **29.0 kg** diseño | `memoria_05_masas_cg.m` (`F2` y `K1` soldados v3 AISI 1018 HR, masas Ensto y 4 ruedas; $+1.38\text{ kg}$ margen) |
| Posición longitudinal del CG $L_{cm}$ | 225 mm | **183.4 mm** (desde eje trasero) | `memoria_05_masas_cg.m` (58.3 % atrás / 41.7 % adelante) |
| Altura del CG global $h_{cm}$ | 180 mm | **217.7 mm** (desde el suelo) | `memoria_05_masas_cg.m` con $h_{CM,\text{elev}} = 330\text{ mm}$ (**SUJETO A CAMBIO**) |
| Inclinación del pivote $\text{KPI}$ / $e$ | $0^\circ$ / $15\text{ mm}$ | **$15.1^\circ$** / **$0.0\text{ mm}$** | Prolongación del pivote corta el suelo en el centro de la huella |
| Radio equivalente de huella $r_c$ | 25 mm (ancho 50–55) | **20 mm** (ancho 40 mm; también verificado a 25 mm conservador) | Mitad del ancho real de neumático ($40\text{ mm}$) |
| Despeje al suelo | 100 mm | **59 mm** bajo largueros (**53 mm** bajo puente trasero) | Soporte monolítico trasero + travesaño interior enrasado |
| Ruedas (×4) | Genérica Ø200×55 | **Rueda Ø200 × 40 mm (0.75 kg)** | Núcleo 10 mm, agujero Ø25, 4 × M4 en PCD 40, sin rodamientos internos (`% PLACEHOLDER` ref.: Shepherd Hardware `9613`, sin cambiar dimensiones) |
| Motorreductor + encoder (×2) | 42PG-775-67 + Omron E6B2 | **`CHP-42GP-775-02` (24 V, 67:1, con encoder)** | 0.8 kg, 158 mm de la punta del eje a la base (ficha: eje 22 + caja 53.5 + motor 66.5 + encoder 16); ficha `42PG-775-67encoder.pdf` (NFP-42GP-775-EN, 24 V, 67:1): $T_{\text{nom}} = 50\text{ kg}\cdot\text{cm} = 4.90\text{ N}\cdot\text{m}$ a 105 rpm, $I_{\text{nom}} \le 6.0\text{ A}$, $I_0 \le 0.7\text{ A}$, $I_{\text{stall}} = 24.5\text{ A}$, 120 rpm en vacío, tapa antipolvo, encoder Hall **17 PPR** base (`% PENDIENTE`: alternativa 24 V para tabla comparativa en lugar de goBILDA 12 V) |

---

## 2. Resultados recalculados (`propagacion_505.py`)

Fórmula exacta de levantamiento por KPI según **Jazar** (`\citep{jazar2017vehicle}`, *Caster Theory*, $\phi = 0, s_a = 0, s_b = 0$):
$$\Delta h(\delta) = R_w \sin^2(\text{KPI})(1 - \cos\delta) \implies \tau_{\text{lift}} = N_w \, R_w \sin^2(\text{KPI})\,\sin\delta$$

Revisión 2026-11-22 (b): CM de elevación + orientación a $142.4\text{ mm}$ (baja, $\theta = 15^\circ$) y $243.0\text{ mm}$ (alta, $\theta = 70.31^\circ$) sobre la cara superior del bastidor (dato del usuario); cara superior a $319\text{ mm}$ del suelo. Se evalúan las dos posiciones y cada verificación toma la más desfavorable. Masa de diseño $29.0\text{ kg}$.

| Resultado | Elevación baja ($r_c = 20$ / $25$) | Elevación alta ($r_c = 20$ / $25$) | Envolvente | Comentario |
|---|---|---|---|---|
| CG: $h_{cm}$ / $L_{cm}$ desde el eje trasero | 270.2 / 185.2 mm | 309.8 / 139.1 mm | -- | Reparto estático trasero 57.9 % (baja) / 68.4 % (alta) |
| Radio mínimo de giro $R_{\min}$ | 0.901 m | 0.901 m | 0.901 m | $b_{\text{piv}} = 546\text{ mm}$, $\delta_i = 35^\circ$; $\delta_o = 20.5^\circ$, diferencial $\pm 33.3\,\%$ |
| Vuelco lateral / trasero estático | 48.0° / 34.4° | 44.1° / 24.2° | **44.1° / 24.2°** | Superiores a $16^\circ$ |
| Carga eje trasero subiendo $16^\circ$ ($N_r$) | 211.8 N | 248.3 N | 211.8 N (adherencia) / 248.3 N (rodamientos) | |
| Carga eje delantero subiendo $16^\circ$ ($N_f$) | 61.6 N | **25.1 N** | 25.1 N | Las ruedas delanteras no se levantan, pero quedan con 12.6 N cada una |
| Fuerza de tracción continua / arranque | 92.1 / 100.8 N | 92.1 / 100.8 N | 92.1 / 100.8 N | |
| Adherencia en el arranque ($\mu N_r$) | 127.1 N (**1.26**) | 149.0 N (1.48) | **1.26** | |
| Par continuo por motor (sin $S$) | 4.60 N·m | 4.60 N·m | **FS 1.06** | 5.7 A, 105.9 rpm $\ge 95.5$ |
| Par de arranque (ecuación de 505.tex) | 6.60 N·m | 6.60 N·m | **FS 1.02** frente a 6.75 N·m (8 A) | $[F/2\,r + J_{\text{ruedas}}\,a/r]\,S + T_{s,t}$ con $J_{\text{ruedas}} = 7.51\cdot10^{-3}\text{ kg·m}^2$ y $T_{s,t} = 0.020\text{ N·m}$; 7.84 A |
| Viraje de $R_{\min}$ a $1.0\text{ m/s}$ | 127.3 rpm | 127.3 rpm | se limita $v$ a 0.93 m/s | |
| Carga por rueda delantera bajando $16^\circ$ ($N_w$) | **81.6 N** | 70.8 N | **81.6 N** (memorias 09, 10, 13) | |
| $T_{\text{servo}}$ plano / bajando $16^\circ$ | 1.34 / 1.72 — 1.52 / 1.95 N·m | 1.09 / 1.53 — 1.22 / 1.74 N·m | 1.95 N·m | $J_{\text{mang}} = 4.59\cdot10^{-3}\text{ kg·m}^2$ (cota), $S = 1.30$, $\eta_s = 0.90$, $T_{s,s} = 0.246\text{ N·m}$ |
| Margen `RDS3225` frente al par de bloqueo ($2.35\text{ N·m}$), bajando | 1.37 / **1.20** | 1.53 / 1.35 | **1.20** ($r_c = 25$) | Margen transitorio frente al par de bloqueo |

**Inercias y fricción del tren (valores nuevos, reemplazan a «Por redefinir» en 505.tex):**
- $J_{\text{ruedas}} = m r^2 + 1\cdot10^{-5} = 7.51\cdot10^{-3}\text{ kg·m}^2$: cota superior de la rueda (toda su masa en el radio exterior; la rueda no tiene ficha con su reparto de masa) más semieje, brida y acople.
- $T_{s,t} = 2 \times 0.010 = 0.020\text{ N·m}$: sellos de los dos SKF 6001-2RS, mismo valor estimado que en 502 (MC01). SUPOSICIÓN, `% PENDIENTE` fuente.
- $J_{\text{mang}} = 4.59\cdot10^{-3}\text{ kg·m}^2$ (antes $1.2\cdot10^{-3}$): cota superior respecto al eje del pivote, con la rueda como anillo delgado ($\tfrac12 m r^2 + m w^2/12$), Steiner por $r\sin(\text{KPI}) = 26.1\text{ mm}$, `K1` a 30 mm y cubo `K6` con sus rodamientos.
- Límite de rodadura para el arranque con estos términos: $f_r \le 0.058$ (antes $0.061$).

---

## 3. Verificación B-Rep 3D de colisiones (`Ø200 × 40 mm`, arquitectura soldada v3, $\delta \in [-35^\circ,+35^\circ]$)

Evaluado directamente sobre los sólidos `.step` (`K1_mangueta_soldada.step` y `F2_soporte_pivote_soldado.step`) más tornillería, bujes, separadores y pasadores en `auditoria_direccion.py`:
- **Interferencia en todo el conjunto y barrido $[-35^\circ, +35^\circ]$:** **`0.000 mm³`** (0 colisiones).
- **Topes mecánicos regulables (`2 × M4 × 25` + contratuerca):** $+0.17\text{ mm}$ libres a $\pm 35^\circ$, contacto positivo justo a **$\pm 36^\circ$** ($r_{\text{stop}} = 21.27\text{ mm}$, $F_{\text{stop}} = 110.5\text{ N}$, $\text{FS} = 7.78$).
- **Neumático ($40\text{ mm}$) vs. barra vertical de `K1`:** **$+9.00\text{ mm}$** constantes.
- **Neumático vs. chasis ($y = 0$) / brazo inferior de `F2`:** **$+23.26\text{ mm}$** / **$+30.3\text{ mm}$** a $-35^\circ$.
- **Servo `RDS3225` vs. alma `F2` ($y = -6, z_{\text{top}} = 230$) / larguero superior (`E1_sup`, $y = 0$) / `K1` a $\pm 35^\circ$:** **$+5.40\text{ mm}$** (confirmado en el modelo) / **$+4.33\text{ mm}$** / **$+28.20\text{ mm}$**.
- **Límite de velocidad en virajes cerrados (decisión 2026-11-22, se mantiene el motor 67:1):** con la vía de $600\text{ mm}$, la rueda exterior gira $(1 + b/2R)$ veces la velocidad media. Con $118\text{ rpm}$ disponibles en plano a $24\text{ V}$ (modelo lineal de la ficha, como en 505.tex), la rueda exterior llega a $1.236\text{ m/s}$, de modo que la consigna de avance se limita a $v_{\lim}(R) = 1.236/(1 + 0.30/R)\text{ m/s}$: **$0.93\text{ m/s}$ en $R_{\min} = 0.901\text{ m}$**, y $1.0\text{ m/s}$ sin restricción para $R \ge 1.27\text{ m}$. Con la batería a $21\text{ V}$ el límite en $R_{\min}$ bajaría a ≈ $0.81\text{ m/s}$ (SUPOSICIÓN: velocidad proporcional a la tensión). `% PENDIENTE`: llevar esta regla a la consigna del diferencial electrónico en el cap. 7 (702).
- **Accionamiento:** brida `K3` vs. separadores `M4×12` **$+1.50\text{ mm}$**; cabezas `M3×8 ISO 7380` en paso Ø26 de `K7` **$+3.15\text{ mm}$** radiales y **$+1.35\text{ mm}$** bajo servo; montaje `M5×8 DIN 7984` **$18.50\text{ mm}$** libres ($+6.0\text{ mm}$ sobrantes).

---

## 4. Arquitectura mecánica consolidada v3 para `505.tex`

1. **Odometría (`CHP-42GP-775-02`, ficha `42PG-775-67encoder.pdf`):** encoder Hall AB integrado de $17\text{ PPR}$ base $\times 67:1 = \mathbf{1139\text{ PPR}}$ en rueda ($2278\text{ cuentas/rev}$ en $2\times$, **$0.276\text{ mm/cuenta}$**), $f_{\max} = 2.42\text{ kHz} \ll 100\text{ kHz}$, $88\text{ mm}$ libres entre motores opuestos.
2. **Tracción trasera (`memoria_11_traccion_trasera.m`; $R_{\text{din}} = 179.2\text{ N}$ de LC2 con elevación alta, $N_{\text{stat}} = 124.2\text{ N}$ subiendo con elevación alta):**
   - **Soporte monolítico de rodamientos y placa puente de $6\text{ mm}$** (6061-T6, 1 pieza por lado): placa puente $74.7\text{ MPa}$ ($\text{FS}_{\text{adm}} = 1.95$), pared $8\text{ mm}$ $\text{FS}_{\text{adm}} = 4.0 / 3.1$, 3 tuercas en T M5 $190.1\text{ N}$ ($\text{FS}_{\text{adm}} = 1.85$).
   - **2 × `SKF 6001-2RS`** ($C = 5.4\text{ kN}$, $C_0 = 2.36\text{ kN}$, $19.5\text{ g}$, montaje fijo-libre $a = 34$, $b = 38\text{ mm}$): $s_0 = 6.22$ vert. din., **$s_0 = 4.89$** comb. lat. ($\ge 2.0$), $L_{10h} = 5.0 \times 10^5\text{ h}$ (cota din.).
   - **Semieje trasero liso Ø12** (AISI 1045, **$113\text{ mm}$**, SIN ranura `DIN 471` exterior): anillo `DIN 471-12` solo en $y = -24\text{ mm}$ ($M = 0$), casquillos separadores de $26$ y $23\text{ mm}$, tuerca `DIN 985 M12` enrasada en $y = -119\text{ mm}$. Estática $\text{FS} = 5.86 / 3.89$; fatiga DE-Goodman en el rodamiento exterior **$n_f = 4.49$** (cont.) / **$3.10$** (din.) / **$1.89$** (comb. lat.); chavetero $4 \times 4 \times 16$ $n_f = 4.58 / 3.15$, y **$1.27$ en el pico lateral transitorio** (Langer $n_y = 2.04$); chaveta en la brida 6061-T6 $\text{FS}_{\text{adm}} = 3.10$.
   - **Acople flexible `STEPPERONLINE MH2530-8-12` (`Ø25 × 30 mm`, 8–12 mm, 30 g):** $T_{\text{nom}} = 6.0\text{ N}\cdot\text{m}$ ($\text{FS}_{\text{nom}} = 1.30$ continuo), $T_{\max} = 12.0\text{ N}\cdot\text{m}$ (**$\text{FS}_{\max} = 1.78 \ge 1.5$** al límite $8\text{ A}$), $k_t = 63\text{ N}\cdot\text{m/rad}$, $J = 7.6 \times 10^{-8}\text{ kg}\cdot\text{m}^2$, holgura $+8.5\text{ mm}$ sobre `E1`.
3. **Dirección y rueda delantera (`memoria_09`, `memoria_10`, `memoria_13` — masa de diseño `29.0 kg`: $R_{\text{din}} = 104.3\text{ N}$ (`memoria_08`, LC2), $N_w = 81.6\text{ N}$ (bajando con elevación baja), $F_{\text{lat}} = \mu N_w = 49.0\text{ N}$):**
   - **Cubo-brida delantero compacto (`K6`)** (6061-T6, $26\text{ mm}$, $y = -108\text{ a }-82\text{ mm}$) con **2 × `NTN 6800-2RS`** ($C = 2.03\text{ kN}$, $C_0 = 925\text{ N}$, $5\text{ g}$, sep. $21\text{ mm}$): $s_0 = 12.02$ vert. din., **$s_0 = 3.15$** comb. lat. ($\ge 2.0$), $L_{10h} = 6.68 \times 10^6\text{ h}$ continuo ($3.20 \times 10^6\text{ h}$ cota din.). Tuerca `DIN 985 M10` **enrasada en $y = -120\text{ mm}$**.
   - **Espiga fija escalonada Ø10/Ø14 (`K5`)** (AISI 1045, $67\text{ mm}$, voladizo $27\text{ mm}$): $\text{FS} = 4.78$ en escalón Ø10, $\text{FS} = 4.29$ en raíz Ø10, aplastamiento en cilindro AISI 1018 HR $11.1\text{ MPa}$ (**$\text{FS} = 19.9$**). Fijada por **ajuste `Ø10 H7/j6`** (Lamé $127.5\text{ MPa}$, $\text{FS} = 1.73$) + `Loctite 638` **+ tornillo axial trasero `M5 × 10` con arandela Ø16** ($\text{FS} = 131$).
   - **Mangueta de dirección soldada (`K1`, AISI 1018 HR, 208 g/lado):** 6 subpiezas soldadas con filete $h = 3\text{ mm}$ E70XX y mecanizadas post-soldadura ($38.00 \pm 0.05\text{ mm}$): barra vertical $104.5\text{ MPa}$ (**$\text{FS} = 2.11$**), brazos $\text{FS} = 9.44 / 13.27$, soldaduras: $28.9\text{ MPa}$ barra–espiga (**$\text{FS} = 3.04$**) y $12.3 / 12.0\text{ MPa}$ brazos (**$\text{FS} = 7.14 / 7.35$**).
   - **Bujes con brida autolubricados `GGB DP4`** (metal-polímero: respaldo de acero, capa de bronce sinterizado impregnada de PTFE; aptos para movimiento oscilatorio en seco, $p_{\text{din}} = 140\text{ MPa}$, $p_{\text{est}} = 250\text{ MPa}$, sep. $40.45\text{ mm}$): **`BB0810DP4`** ($8 \times 10 \times 9.5$) en `K1` inf. $5.67\text{ MPa}$ (**$\text{FS}_{\text{din}} = 24.7$**) y **`BB1012DP4`** ($10 \times 12 \times 12$) en `F2` sup. $3.51\text{ MPa}$ (**$\text{FS}_{\text{din}} = 39.9$**, brida axial $0.60\text{ MPa}$); $pU \le 0.034\text{ MPa}\cdot\text{m/s} \ll 1.0$. Fricción en operación $0.246\text{ N}\cdot\text{m}$. Holgura axial nominal **$0.35\text{ mm}$** (`[0.10, 0.60]` WC; reglable con `DIN 988`).
   - **Pasador corto `K2` ($25.5\text{ mm}$):** $\text{FS} = 7.69$, fijado en `F2` con **`Ø8 H7/js6` + `Loctite 638`** (Lamé $102.6\text{ MPa}$, $\text{FS} = 2.14$; retención $4524\text{ N}$, $\text{FS} = 45$).
   - **Eje-brida `K3` escalonado Ø10 f7 / Ø8 h6 ($31.9\text{ mm}$) + chaveta `DIN 6885-A 2 × 2 × 8 mm` ($l_{\text{ef}} = 6.0\text{ mm}$):** escalón Ø10→Ø8 apoya en `K1` cerrando apriete del **`M5 × 8 DIN 7984`** sin trabar `F2`; von Mises escalón $65.4\text{ MPa}$ nom. ($\text{FS} = 4.74$) / $118.3\text{ MPa}$ con $K_t$ (**$\text{FS} = 2.62$**); asiento en `K1` $100.5\text{ MPa}$ (**$\text{FS} = 2.19$**); chaveta corte $49.0\text{ MPa}$ (**$\text{FS} = 3.65$**), aplastamiento `K1` 1018 $97.9\text{ MPa}$ (**$\text{FS} = 2.25$**), `K3` 1045 $81.6\text{ MPa}$ (**$\text{FS} = 3.80$**).
   - **Acople servo–pivote (propuesta 2026-11-22, es la cadena ya dibujada en `PIVOTE_CONJUNTO.png` y `SERVO_DETALLE.png`):** horn metálico 25T del `RDS3225` (estriado de la salida) → **`4 × M3 × 8 ISO 7380`** desde arriba a roscas ciegas en la brida Ø24 de `K3` (PCD Ø14; $83.9\text{ N}$ por tornillo al par de bloqueo) → `K3` → chaveta `2 × 2 × 8` → `K1`. Ejes coaxiales, relación $1:1$; el servo solo transmite par porque el empuje vertical lo toma la brida del `BB1012DP4`. El cuerpo del servo va en la placa `K7` sobre **`2 × M4 × 12`** y centrado por **`2 × Ø3 h6 × 18 DIN 6325`** para mantener la coaxialidad.
   - **Soporte de pivote soldado (`F2`, AISI 1018 HR, 390 g/lado):** alma $24 \times 6\text{ mm}$, $5 \times \text{M5} \times 10$, empuje vertical por el brazo superior: $\text{FS}_{\text{adm}} = 1.92$ vert. din., **$1.18$** ($\text{FS}_{\text{ult}} = 2.30$) comb. lat. + servo; soldaduras $\text{FS} = 4.73 / 5.35$; topes `M4` a $\pm 36^\circ$ $\text{FS} = 7.78$.
---

## 5. Simulación FEA recomendada y pendientes abiertos para `505.tex`

`% PENDIENTE`: validación por FEA de las piezas siguientes (no se ejecuta por ahora).

- **Piezas más simples y cruciales para FEA en 505:**
  1. **Mangueta de dirección soldada (`K1`, AISI 1018 HR)** bajo carga combinada vertical ($81.6\text{ N}$) + lateral ($49.0\text{ N}$ en el suelo) + par del servo ($2.35\text{ N}\cdot\text{m}$) — valida la flexión-torsión en la barra vertical $14 \times 8\text{ mm}$, la unión soldada barra–cilindro de espiga y la concentración en el chavetero $2 \times 1.0\text{ mm}$ del cilindro superior.
  2. **Semieje trasero Ø12 (AISI 1045)** bajo carga combinada vertical + lateral + $6.75\text{ N}\cdot\text{m}$ — pieza axisimétrica con chavetero, ideal para validar concentración real en el extremo del chavetero ($y = -89\text{ mm}$) y en el asiento del rodamiento exterior ($y = -62\text{ mm}$).
- **Pendientes explícitos (marcados `% PENDIENTE` / `% PLACEHOLDER` en el futuro `.tex`):**
  1. **Alternativas de motor para la tabla comparativa** (el usuario las busca; reemplazan al goBILDA de 12 V y al PB65). Rango de especificaciones válidas, derivado de los cálculos a masa de diseño 29.0 kg:
     - Tensión nominal **24 V DC** (debe operar con la batería 7S, $21.0$ a $29.4\text{ V}$).
     - Par continuo **$\ge 4.60\text{ N}\cdot\text{m}$** con velocidad **$\ge 95.5\text{ rpm}$** a ese par (1.0 m/s en $16^\circ$).
     - Par de arranque **$\ge 6.55\text{ N}\cdot\text{m}$** (con $S = 1.3$) dentro del límite de corriente que se fije en el controlador.
     - Velocidad disponible en plano **$\ge 127.3\text{ rpm}$** para no limitar la velocidad en el viraje de $R_{\min}$ (si es menor, se aplica la regla $v_{\lim}(R)$).
     - Corriente nominal **$\le 11\text{ A}$** (Pololu H2 36v11 CS) y fabricante que publique corriente en vacío, nominal y de bloqueo (criterio del 505.tex para modelar par–corriente).
     - Geometría compatible con el montaje actual: cuerpo **$\varnothing \le 42\text{ mm}$** (eje a $21\text{ mm}$ sobre el larguero inferior), largo de punta del eje a la base **$\le 195\text{ mm}$** (con dos motores enfrentados quedan $404 - 2L\text{ mm}$ libres), eje **$\varnothing 8\text{ mm}$** de unos $22\text{ mm}$ (acople MH2530-8-12; otro diámetro obliga a cambiar el lado motor del acople) y brida $4 \times \text{M4}$ en $\varnothing 35$ (otra brida obliga a rehacer el soporte F1).
     - Masa **$\le 0.8\text{ kg}$** por motor para no consumir el margen de cubierta y cableado ($1.38\text{ kg}$).
     - Encoder incremental AB integrado, con frecuencia de salida bajo los $100\text{ kHz}$ de entrada.
  2. Reemplazar referencia *placeholder* de la rueda (`Shepherd Hardware 9613`) cuando se defina el proveedor real.
  3. Definir $J_{\text{ruedas}}$ y $T_{s,t}$ del tren de tracción trasera (o quitar filas «Por redefinir» si no intervienen en las ecuaciones cerradas).
  4. `% PENDIENTE`: protección contra polvo de los motorreductores (y de su encoder) y de los servos `RDS3225`.
  5. Medidas del `RDS3225` y del horn 25T (`PCD Ø14`, salida a `10 mm`): **confirmadas por el usuario** (2026-11-22).
  6. Gabinetes Cubo S elevados 6 mm por la plantilla de agujeros: $h_{cm}$ pasa de $217.5$ a $218.5\text{ mm}$ y $N_w$ de $76.9$ a $77.0\text{ N}$; reemplazado por la revisión (b): con el CM de elevación nuevo, $N_w = 81.6\text{ N}$ en todas las memorias.

- **Márgenes que cumplen pero son justos (declarar en el `.tex`):**

  | Verificación | Valor | Margen | Fuente |
  |---|---|---|---|
  | Arranque del motor (ecuación de 505.tex) frente al límite de 8 A | $6.60$ vs $6.75\text{ N}\cdot\text{m}$ | **FS 1.02** | `propagacion_505.py` |
  | Par continuo del motor en $16^\circ$ (sin $S$) | $4.60$ vs $4.90\text{ N}\cdot\text{m}$ | **FS 1.06** | `propagacion_505.py` |
  | Adherencia en el arranque en $16^\circ$ (elevación baja) | $127.1$ vs $100.8\text{ N}$ | **1.26** | `propagacion_505.py` |
  | Servo `RDS3225` bajando $16^\circ$, huella de 25 mm (elevación baja) | $1.95$ vs $2.35\text{ N}\cdot\text{m}$ | **FS 1.20** | `propagacion_505.py` |
  | Tuerca en T más cargada de `F2` (combinada + servo) | $297.7$ vs $350.8\text{ N}$ | **FS 1.18** | `memoria_09` |
  | Bastidor, LC2 dinámico con elevación alta | $57.7$ vs $66.7\text{ MPa}$ | **FS 1.15** | `memoria_08` |
  | Semieje trasero, chavetero, pico lateral transitorio (elevación alta) | $n_f = 1.27$ (Langer $n_y = 2.04$) | bajo 1.5 en fatiga; carga no continua | `memoria_11` |
  | Viraje de $R_{\min}$ a $1.0\text{ m/s}$ | rueda exterior $127.3$ vs $118\text{ rpm}$ disponibles | se limita $v$ a $0.93\text{ m/s}$ | `propagacion_505.py` |

## 6. Fuentes de los supuestos (revisión 2026-11-22)

Revisado en Shigley (11.ª ed. en español, carpeta `Referencias/Shigley_11ed_Chapters`) y Jazar (`Referencias/Vehicle-Dynamics-Theory-and-Applications-Chapters`). En `Referencias` no hay carpeta de Wong.

| Supuesto | Valor | Fuente encontrada | Estado |
|---|---|---|---|
| Factor dinámico | $k_d = 2.0$ | Shigley, cap. 4, «Choque e impacto», carga aplicada en forma repentina: con altura de caída nula la fuerza máxima es el doble del peso \citep{Shigley11th} | **Con fuente** |
| Adherencia | $\mu_s = 0.60$ | Jazar, cap. 3: valor pico en grava $0.6$ (deslizamiento $0.55$), para un neumático de turismo \citep{jazar2017vehicle} | **Con fuente** (neumático distinto: decirlo en el texto) |
| Rodadura | $f_r = 0.05$ | Jazar, cap. 3, tabla de pavimentos: «good natural paving» $0.045$; «unmaintained natural road» $0.08$–$0.16$; arena $0.15$–$0.3$ \citep{jazar2017vehicle} | **Con fuente**: se adopta camino natural en buen estado (decisión 2026-11-22) |
| Aceleración en pendiente | $a = 0.30\text{ m/s}^2$ | Jazar, cap. 2: la aceleración máxima en una rampa la fija la adherencia de las ruedas motrices \citep{jazar2017vehicle}; el valor sale del cálculo de adherencia del 505.tex | **Con método**; el valor es decisión de diseño |
| Obstáculo | $h_{\text{obst}} = 20\text{ mm}$ | Ninguno de los dos libros: es un requisito del terreno | SUPOSICIÓN (va en requisitos) |
| Factor de diseño | $S = 1.30$ | Shigley, cap. 1 (factor de diseño) y cap. 11 (factores de aplicación de carga: $1.0$–$1.1$ sin impacto, $1.1$–$1.3$ impacto ligero) \citep{Shigley11th} | **Con fuente** (rango de impacto ligero) |
| Eficiencia de dirección | $\eta_s = 0.90$ | No encontrada en estos libros | SUPOSICIÓN |
| Contenido de gabinetes, herrajes, $J_m$ | $0.755\text{ kg}$, $0.65\text{ kg}$, $1.2\cdot10^{-3}\text{ kg·m}^2$ | No vienen de libros (fichas, BOM, propiedades de masa) | SUPOSICIÓN |

**Sensibilidad a $f_r$ (cálculo a mano, $m = 29\text{ kg}$, $16^\circ$, $r = 0.1\text{ m}$):** el par continuo llega a los $4.90\text{ N·m}$ nominales con $f_r \approx 0.072$, y el arranque llega al límite de 8 A con $f_r \approx 0.061$ ($0.058$ al sumar $J_{\text{ruedas}}$ y $T_{s,t}$). Con $f_r = 0.08$ (camino natural sin mantenimiento) **ninguno de los dos criterios del motor se cumple**; la adherencia aún alcanza (≈ $109$ vs $121\text{ N}$). Con $f_r = 0.16$ tampoco alcanza la adherencia. **Decisión (2026-11-22):** se adopta camino natural en buen estado ($f_r = 0.05$); en el texto se declara como condición de operación del robot, con el valor límite $f_r pprox 0.061$ del arranque.

## 7. Valores viejos de `505.tex` y su reemplazo (revisión 2026-11-22 b)

Masa de diseño $29.0\text{ kg}$. Donde dos valores, el primero es con la elevación baja y el segundo con la alta; la verificación usa el más desfavorable.

| Dónde en `505.tex` | Valor viejo | Valor nuevo |
|---|---|---|
| Vía / distancia entre ejes | $380$ / $450\text{ mm}$ | $600$ / $440\text{ mm}$ |
| Altura del CG / posición longitudinal | $180\text{ mm}$ / $225\text{ mm}$ | $270.2$ / $309.8\text{ mm}$ del suelo; $L_{cm} = 185.2$ / $139.1\text{ mm}$ desde el eje trasero |
| Ángulo de vuelco lateral / trasero | (con vía 380) | $48.0^\circ$ / $44.1^\circ$ lateral; $34.4^\circ$ / $24.2^\circ$ trasero |
| Desglose de masas (`% PENDIENTE`) | sin definir | $27.62\text{ kg}$ reales (memoria_05) y $29.0\text{ kg}$ de diseño; motor $0.8\text{ kg}$ (dato del usuario) |
| Masa de diseño | $25\text{ kg}$ | $29.0\text{ kg}$ |
| Componente del peso en $16^\circ$ / rodadura | $67.60$ / $11.79\text{ N}$ | $78.4$ / $13.7\text{ N}$ |
| $F_{\text{trac}}$ continua / arranque | $79.39$ / $86.89\text{ N}$ | $92.1$ / $100.8\text{ N}$ |
| $N_f$, $N_r$ en el arranque | $87.83$ / $147.91\text{ N}$ | $N_f = 61.6$ / $25.1\text{ N}$; $N_r = 211.8$ / $248.3\text{ N}$ |
| Límite de adherencia en el arranque | $88.75\text{ N}$ (margen 2 %) | $127.1\text{ N}$ (margen 26 %, elevación baja) |
| Carga trasera y límite en marcha continua | $144.91$ / $86.95\text{ N}$ | $206.5$ / $123.9\text{ N}$ (elevación baja) |
| $J_{\text{ruedas}}$ / $T_{s,t}$ | «Por redefinir» | $7.51\cdot10^{-3}\text{ kg·m}^2$ / $0.020\text{ N·m}$ (SUPOSICIÓN, `% PENDIENTE` fuente) |
| Par por motor continuo / arranque | $3.97$ / $5.65\text{ N·m}$ | $4.60\text{ N·m}$ (FS 1.06) / $6.60\text{ N·m}$ con la ecuación completa (FS 1.02 frente a $6.75$) |
| Radio mínimo, factor de rueda exterior/interior, rpm exterior | $0.83\text{ m}$, $1.228$/$0.772$, $117.3\text{ rpm}$ | $0.901\text{ m}$, $1.333$/$0.667$, $127.3\text{ rpm}$ → límite $v_{\lim}(R)$ |
| Carga por rueda delantera en plano / bajando | $61.31$ / $72.46\text{ N}$ | $59.9$ / $81.6\text{ N}$ (elevación baja) |
| $\tau_{\text{piv}}$ plano / bajando | $1.165$ / $1.377\text{ N·m}$ | $0.832$ / $1.134\text{ N·m}$ ($r_c = 25\text{ mm}$, con levantamiento por KPI) |
| $T_{\text{servo,total}}$ plano / bajando | $1.80$ / $2.11\text{ N·m}$ | $1.52$ / $1.95\text{ N·m}$ (FS 1.55 / 1.20 frente a $2.35\text{ N·m}$) |
| $J_{\text{mang}}$ / $T_{s,s}$ | $1.2\cdot10^{-3}\text{ kg·m}^2$ / -- | $4.59\cdot10^{-3}\text{ kg·m}^2$ (cota) / $0.246\text{ N·m}$ |
| Mangueta en C de 6061-T6, pasador AISI 1045 Ø8, bujes SAE 660 | arquitectura anterior | `K1` soldada AISI 1018, `K2`/`K3`, bujes autolubricados `GGB DP4` (sección 4) |
| Acople servo–pivote (`% PENDIENTE`) | sin definir | horn 25T + `4 × M3` a la brida de `K3` + chaveta a `K1` (sección 4) |
| Semieje, rodamientos, acople y cubo traseros (`% PENDIENTE`) | chumaceras KFL001 | semieje Ø12 AISI 1045, 2 × SKF 6001-2RS, acople MH2530-8-12, brida con chaveta $4 \times 4 \times 16$ (sección 4) |

**Hallazgos de la revisión (b) que piden decisión:**
1. **Altura del plano óptico (503):** con $z_p = 59 + 260 + 49.8 = 368.8\text{ mm}$ (antes $419.7$), el plano óptico va de $853.1\text{ mm}$ ($15^\circ$) a **$1262.8\text{ mm}$** ($70.31^\circ$), por debajo de los $1300\text{ mm}$ del requisito. Ni llegando al choque ($77.8^\circ$) se alcanza ($1284.2\text{ mm}$). Faltan $37.2\text{ mm}$.
**Revisión 2026-11-23 — base de 40 mm (decisión del usuario):** sobre el bastidor se coloca una base de $40\text{ mm}$ de altura que sostiene el mecanismo de elevación. $z_p = 408.8\text{ mm}$ y el plano óptico va de $893.1$ a $1302.8\text{ mm}$ (cumple $1300\text{ mm}$ con $2.8\text{ mm}$ de holgura). `% PENDIENTE`: añadir la base al 503 (geometría, masa y fijaciones) y subir $40\text{ mm}$ el CM de elevación ($182.4$ / $283.0\text{ mm}$ sobre la cara superior); luego rehacer las memorias 05, 08, 09–13 y `propagacion_505.py`. Los resultados de arriba siguen con el CM sin la base.

**Rueda delantera levantada (estimación con la base, `memoria_08` con `DZ_BASE = 0.040` y par de viento $139.2\text{ N}$ = $(22.12 + 50.5 \times 0.040)/0.1734$; el par definitivo sale del 503):**

| Caso (elevación alta) | $R_z$ RI / RD / FI / FD [N] |
|---|---|
| LC3: $16^\circ$ + arranque, sin viento | 116.3 / 116.3 / 6.2 / 6.2 |
| LC5: plano + viento $75\text{ km/h}$ | 157.5 / 21.7 / 51.5 / 24.4 |
| LC6: $16^\circ$ + arranque + viento $75\text{ km/h}$ | 184.3 / 48.4 / 19.8 / **−7.3** |

Con la elevación baja y la base, todas las reacciones siguen positivas (mínima $7.5\text{ N}$ en LC5). La rueda solo se levanta si coinciden la elevación alta, una pendiente de $16^\circ$ y viento fuerte. Como las cargas de viento crecen con $V^2$, en $16^\circ$ con la elevación alta la rueda FD llega a cero con unos **$51\text{ km/h}$** de viento lateral. En plano no se levanta hasta $75\text{ km/h}$.

**DECISIÓN (2026-11-23): se acepta el apoyo en tres ruedas en esa combinación (elevación alta, 16° y viento lateral desde ≈51 km/h); el robot no vuelca y se declara como limitación en el texto, igual que en LC4.**

2. **Rueda delantera derecha en LC6 con elevación alta (sin la base):** subiendo $16^\circ$ con viento lateral de $75\text{ km/h}$ su reacción es $-5.4\text{ N}$ (se levanta). Con la elevación baja todas las reacciones son positivas.

## 8. Revisión 2026-11-23 (c): base de la elevación de 40 mm

Base: 2 × 2040 × 340 mm (transversales) + 2 × 2020 × 50 mm; postes y reductor fijados a los 2040. CM de base + elevación + orientación sobre la cara superior del bastidor: 176.0 mm (θ = 10°) y 272.643 mm (θ = 70°) (usuario). Masa de la base deducida del descenso del CM a 70°: 0.446 kg (SUPOSICIÓN). Masa real 28.07 kg; diseño 29.0 kg (margen de carcasa y cableado 0.93 kg). Par de viento estimado 139.2 N.

Resultados vigentes (ya escritos en `504.tex` y `505.tex`, que pasan a ser la referencia): CG 286.8 / 325.8 mm y 184.2 / 137.8 mm; vuelco 46.3° / 42.6° lateral; adherencia 1.28; servo 1.98 N·m (FS 1.19, r_c = 25); N_w = 82.8 N; R_din 103.3 N (del.) y 180.8 N (tras.); bastidor LC2 alta FS 1.14; LC6 alta FD = −8.3 N (se levanta desde ≈46 km/h, apoyo en 3 ruedas aceptado); tuerca de F2 FS 1.16; placa puente FS 1.93; chavetero del semieje en el pico lateral n_f = 1.26.
