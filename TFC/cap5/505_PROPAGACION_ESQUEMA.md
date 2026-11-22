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
| Masa real / de diseño | 25.0 kg | **27.43 kg** real / **29.0 kg** diseño | `memoria_05_masas_cg.m` (`F2` y `K1` soldados v3 AISI 1018 HR, masas Ensto y 4 ruedas; $+1.57\text{ kg}$ margen) |
| Posición longitudinal del CG $L_{cm}$ | 225 mm | **183.4 mm** (desde eje trasero) | `memoria_05_masas_cg.m` (58.3 % atrás / 41.7 % adelante) |
| Altura del CG global $h_{cm}$ | 180 mm | **217.7 mm** (desde el suelo) | `memoria_05_masas_cg.m` con $h_{CM,\text{elev}} = 330\text{ mm}$ (**SUJETO A CAMBIO**) |
| Inclinación del pivote $\text{KPI}$ / $e$ | $0^\circ$ / $15\text{ mm}$ | **$15.1^\circ$** / **$0.0\text{ mm}$** | Prolongación del pivote corta el suelo en el centro de la huella |
| Radio equivalente de huella $r_c$ | 25 mm (ancho 50–55) | **20 mm** (ancho 40 mm; también verificado a 25 mm conservador) | Mitad del ancho real de neumático ($40\text{ mm}$) |
| Despeje al suelo | 100 mm | **59 mm** bajo largueros (**53 mm** bajo puente trasero) | Soporte monolítico trasero + travesaño interior enrasado |
| Ruedas (×4) | Genérica Ø200×55 | **Rueda Ø200 × 40 mm (0.75 kg)** | Núcleo 10 mm, agujero Ø25, 4 × M4 en PCD 40, sin rodamientos internos (`% PLACEHOLDER` ref.: Shepherd Hardware `9613`, sin cambiar dimensiones) |
| Motorreductor + encoder (×2) | 42PG-775-67 + Omron E6B2 | **Need-For-Power `NFP-42GP-775-EN` (24 V, 67:1)** | 0.8 kg, 136 mm tras brida, $T_{\text{nom}} = 4.90\text{ N}\cdot\text{m}$, tapa antipolvo, encoder Hall **17 PPR** base (`% PENDIENTE`: alternativa 24 V para tabla comparativa en lugar de goBILDA 12 V) |

---

## 2. Resultados recalculados (`propagacion_505.py`)

Fórmula exacta de levantamiento por KPI según **Jazar** (`\citep{jazar2017vehicle}`, *Caster Theory*, $\phi = 0, s_a = 0, s_b = 0$):
$$\Delta h(\delta) = R_w \sin^2(\text{KPI})(1 - \cos\delta) \implies \tau_{\text{lift}} = N_w \, R_w \sin^2(\text{KPI})\,\sin\delta$$

| Resultado | Real 27.43 kg ($r_c = 20$) | Diseño 29.0 kg ($r_c = 20$) | Diseño 29.0 kg ($r_c = 25$ cons.) | Comentario |
|---|---|---|---|---|
| Radio mínimo de giro $R_{\min}$ | **0.901 m** | **0.901 m** | 0.901 m | Con $b_{\text{piv}} = 546\text{ mm}$, $\delta_i = 35^\circ$ |
| Ángulo exterior $\delta_o$ / virtual $\delta$ | **20.5° / 26.0°** | **20.5° / 26.0°** | 20.5° / 26.0° | Diferencial trasero $\pm 33.3\%$ |
| Vuelco lateral / trasero estático | **54.0° / 40.1°** | **54.0° / 40.1°** | 54.0° / 40.1° | Muy superior a $16^\circ$ |
| Carga eje trasero subida $16^\circ$ ($N_r$) | 191.6 N ($95.8$/rueda) | **202.6 N** ($101.3$/rueda) | 202.6 N | Adherencia $\mu N_r = 121.5\text{ N}$ |
| Fuerza de tracción continua / arranque | 87.1 / 95.3 N | **92.1 / 100.8 N** | 92.1 / 100.8 N | **Margen adherencia 1.21** |
| Torque por motor (cont. / arranque) | 4.35 / 4.77 N·m | **4.60 / 5.04 N·m** | 4.60 / 5.04 N·m | Cont. $\le 4.90\text{ N}\cdot\text{m}$ nominal; arr. $\times 1.3 = 6.55 \le 6.75\text{ N}\cdot\text{m}$ (límite 8 A) |
| Carga por rueda delantera bajando $16^\circ$ | 72.2 N | **76.4 N** (u.c. `76.6 N` en memorias) | 76.4 N | Crítica para dirección y rodamientos |
| $T_{\text{servo}}$ plano / bajando $16^\circ$ | 1.08 / 1.36 N·m | **1.14 / 1.43 N·m** | 1.31 / 1.65 N·m | Incluye $J_m\ddot{\delta}$, $S = 1.30$, $\eta_s = 0.90$, $T_{s,s} = 0.10\text{ N}\cdot\text{m}$ (DP4 ligeramente engrasado $f \approx 0.07$; en seco $f = 0.15 \implies T_{\text{fric}} = 0.216\text{ N}\cdot\text{m}$, $T_{\text{servo}} = 1.55\text{ N}\cdot\text{m}$, $\text{FS}_{\text{bloqueo}} = 1.52 \ge 1.5$) |
| Margen `RDS3225` frente a **par de bloqueo** ($2.35\text{ N}\cdot\text{m}$) | **2.17 / 1.73** | **2.07 / 1.64** | 1.80 / 1.42 | Declarar explícitamente como margen transitorio frente al par de bloqueo |

---

## 3. Verificación B-Rep 3D de colisiones (`Ø200 × 40 mm`, arquitectura soldada v3, $\delta \in [-35^\circ,+35^\circ]$)

Evaluado directamente sobre los sólidos `.step` (`K1_mangueta_soldada.step` y `F2_soporte_pivote_soldado.step`) más tornillería, bujes, separadores y pasadores en `auditoria_direccion.py`:
- **Interferencia en todo el conjunto y barrido $[-35^\circ, +35^\circ]$:** **`0.000 mm³`** (0 colisiones).
- **Topes mecánicos regulables (`2 × M4 × 25` + contratuerca):** $+0.17\text{ mm}$ libres a $\pm 35^\circ$, contacto positivo justo a **$\pm 36^\circ$** ($r_{\text{stop}} = 21.27\text{ mm}$, $F_{\text{stop}} = 110.5\text{ N}$, $\text{FS} = 7.78$).
- **Neumático ($40\text{ mm}$) vs. barra vertical de `K1`:** **$+9.00\text{ mm}$** constantes.
- **Neumático vs. chasis ($y = 0$) / brazo inferior de `F2`:** **$+23.26\text{ mm}$** / **$+30.3\text{ mm}$** a $-35^\circ$.
- **Servo `RDS3225` vs. alma `F2` ($y = -4, z_{\text{top}} = 230$) / larguero superior (`E1_sup`, $y = 0$) / `K1` a $\pm 35^\circ$:** **$+7.40\text{ mm}$** / **$+4.33\text{ mm}$** / **$+28.20\text{ mm}$**.
- **Accionamiento:** brida `K3` vs. separadores `M4×12` **$+1.50\text{ mm}$**; cabezas `M3×8 ISO 7380` en paso Ø26 de `K7` **$+3.15\text{ mm}$** radiales y **$+1.35\text{ mm}$** bajo servo; montaje `M5×8 DIN 7984` **$18.50\text{ mm}$** libres ($+6.0\text{ mm}$ sobrantes).

---

## 4. Arquitectura mecánica consolidada v3 para `505.tex`

1. **Odometría (`NFP-42GP-775-EN`):** encoder Hall AB integrado de $17\text{ PPR}$ base $\times 67:1 = \mathbf{1139\text{ PPR}}$ en rueda ($2278\text{ cuentas/rev}$ en $2\times$, **$0.276\text{ mm/cuenta}$**), $f_{\max} = 2.42\text{ kHz} \ll 100\text{ kHz}$, cubierta antipolvo incluida, $88\text{ mm}$ libres entre motores opuestos.
2. **Tracción trasera (`memoria_11_traccion_trasera.m`):**
   - **Soporte monolítico de rodamientos y placa puente de $6\text{ mm}$** (6061-T6, 1 pieza por lado): placa puente $\text{FS}_{\text{adm}} = 2.27$, pared $8\text{ mm}$ $\text{FS}_{\text{adm}} = 3.8$, 3 tuercas en T M5 $\text{FS}_{\text{adm}} = 2.15$.
   - **2 × `SKF 6001-2RS`** ($C = 5.4\text{ kN}$, $C_0 = 2.36\text{ kN}$, $19.5\text{ g}$, montaje fijo-libre $a = 34$, $b = 38\text{ mm}$): $s_0 = 7.24$ vert. din., **$s_0 = 5.95$** comb. lat. ($\ge 2.0$), $L_{10h} > 790\,000\text{ h}$.
   - **Semieje trasero liso Ø12** (AISI 1045, **$113\text{ mm}$**, SIN ranura `DIN 471` exterior): anillo `DIN 471-12` solo en $y = -24\text{ mm}$ ($M = 0$), casquillos separadores de $26$ y $23\text{ mm}$, tuerca `DIN 985 M12` enrasada en $y = -119\text{ mm}$. Estática $\text{FS} = 4.53$; fatiga rotativa DE-Goodman **$n_f = 5.25$** (cont.) / **$3.50$** (din.) / **$2.24$** (comb. lat.); chavetero $4 \times 4 \times 16$ $n_f = 4.96 / 3.35$ y brida 6061-T6 $\text{FS}_{\text{adm}} = 3.10$.
   - **Acople flexible `STEPPERONLINE MH2530-8-12` (`Ø25 × 30 mm`, 8–12 mm, 30 g):** $T_{\text{nom}} = 6.0\text{ N}\cdot\text{m}$ ($\text{FS}_{\text{nom}} = 1.30$ continuo), $T_{\max} = 12.0\text{ N}\cdot\text{m}$ (**$\text{FS}_{\max} = 1.78 \ge 1.5$** al límite $8\text{ A}$), $k_t = 63\text{ N}\cdot\text{m/rad}$, $J = 7.6 \times 10^{-8}\text{ kg}\cdot\text{m}^2$, holgura $+8.5\text{ mm}$ sobre `E1`.
3. **Dirección y rueda delantera (`memoria_09`, `memoria_10`, `memoria_13` — cargas unificadas a `29.0 kg`: $R_{\text{din}} = 102.8\text{ N}$, $N_w = 76.6\text{ N}$, $F_{\text{lat}} = 46.0\text{ N}$):**
   - **Cubo-brida delantero compacto (`K6`)** (6061-T6, $26\text{ mm}$, $y = -108\text{ a }-82\text{ mm}$) con **2 × `NTN 6800-2RS`** ($C = 2.03\text{ kN}$, $C_0 = 925\text{ N}$, $5\text{ g}$, sep. $21\text{ mm}$): $s_0 = 12.19$ vert. din., **$s_0 = 3.36$** comb. lat. ($\ge 2.0$), $L_{10h} = 8.08 \times 10^6\text{ h}$ continuo ($3.34 \times 10^6\text{ h}$ cota din.). Tuerca `DIN 985 M10` **enrasada en $y = -120\text{ mm}$**.
   - **Espiga fija escalonada Ø10/Ø14 (`K5`)** (AISI 1045, $67\text{ mm}$, voladizo $27\text{ mm}$): $\text{FS} = 5.09$ en escalón Ø10, $\text{FS} = 4.57$ en raíz Ø10, aplastamiento en cilindro AISI 1018 HR $10.4\text{ MPa}$ (**$\text{FS} = 21.2$**). Fijada por **ajuste `Ø10 H7/k6`** (Lamé $182.1\text{ MPa} < 220$) **+ tornillo axial trasero `M5 × 10` con arandela Ø16** ($\text{FS} = 139$).
   - **Mangueta de dirección soldada (`K1`, AISI 1018 HR, 209 g B-Rep/lado):** 6 subpiezas soldadas con filete $h = 3\text{ mm}$ E70XX y mecanizadas post-soldadura ($38.00 \pm 0.05\text{ mm}$): barra vertical $98.1\text{ MPa}$ (**$\text{FS} = 2.24$**), brazos $\text{FS} = 9.67 / 13.50$, soldaduras $h = 3\text{ mm}$: $27.2\text{ MPa}$ barra–espiga (**$\text{FS} = 3.24$**) y $11.9 / 11.7\text{ MPa}$ brazos (**$\text{FS} = 7.38 / 7.53$**).
   - **Bujes con brida autolubricados `GGB DP4`** (catálogo GGB p. 14, aptos movimiento oscilatorio en seco, $p_{\text{din}} = 140\text{ MPa}$, $p_{\text{est}} = 250\text{ MPa}$, sep. $40.45\text{ mm}$): **`BB0810DP4`** ($8 \times 10 \times 9.5$) en `K1` inf. $5.33\text{ MPa}$ (**$\text{FS}_{\text{din}} = 26.3$**, brida axial $0.83\text{ MPa}$) y **`BB1012DP4`** ($10 \times 12 \times 12$) en `F2` sup. $3.29\text{ MPa}$ (**$\text{FS}_{\text{din}} = 42.5$**); $pU \le 0.032\text{ MPa}\cdot\text{m/s} \ll 1.0$. Holgura axial nominal **$0.35\text{ mm}$** (`[0.10, 0.60]` WC; reglable con `DIN 988`).
   - **Pasador corto `K2` ($25.5\text{ mm}$):** $\text{FS} = 8.20$, fijado en `F2` con **`Ø8 H7/j6` + `Loctite 638`** (Lamé $159.6\text{ MPa} < 220$; retención $4524\text{ N}$, $\text{FS} = 46$).
   - **Eje-brida `K3` escalonado Ø10 f7 / Ø8 h6 ($31.9\text{ mm}$) + chaveta `DIN 6885-A 2 × 2 × 8 mm` ($l_{\text{ef}} = 6.0\text{ mm}$):** escalón Ø10→Ø8 apoya en `K1` cerrando apriete del **`M5 × 8 DIN 7984`** sin trabar `F2`; von Mises escalón $63.0\text{ MPa}$ nom. ($\text{FS} = 4.92$) / $113.1\text{ MPa}$ con $K_t$ (**$\text{FS} = 2.74$**); asiento en `K1` $100.5\text{ MPa}$ (**$\text{FS} = 2.19$**); chaveta corte $49.0\text{ MPa}$ (**$\text{FS} = 3.65$**), aplastamiento `K1` 1018 $97.9\text{ MPa}$ (**$\text{FS} = 2.25$**), `K3` 1045 $81.6\text{ MPa}$ (**$\text{FS} = 3.80$**). Horn atornillado desde arriba con **`4 × M3 × 8 ISO 7380`**, placa `K7` sobre **`2 × M4 × 12`** y centrada por **`2 × Ø3 h6 × 18 DIN 6325`**.
   - **Soporte de pivote soldado (`F2`, AISI 1018 HR, 290 g B-Rep/lado):** alma $24 \times 4\text{ mm}$, $5 \times \text{M5} \times 10$: $\text{FS}_{\text{adm}} = 1.67$ vert. din., **$1.14$** ($\text{FS}_{\text{ult}} = 2.23$) comb. lat. + servo; topes `M4` a $\pm 36^\circ$ $\text{FS} = 7.78$.

---

## 5. Simulación FEA recomendada y pendientes abiertos para `505.tex`

- **Piezas más simples y cruciales para FEA en 505:**
  1. **Mangueta de dirección soldada (`K1`, AISI 1018 HR)** bajo carga combinada vertical ($76.6\text{ N}$) + lateral ($46.0\text{ N}$ en el suelo) + par del servo ($2.35\text{ N}\cdot\text{m}$) — valida la flexión-torsión en la barra vertical $14 \times 8\text{ mm}$, la unión soldada barra–cilindro de espiga y la concentración en el chavetero $2 \times 1.0\text{ mm}$ del cilindro superior.
  2. **Semieje trasero Ø12 (AISI 1045)** bajo carga combinada vertical + lateral + $6.75\text{ N}\cdot\text{m}$ — pieza axisimétrica con chavetero, ideal para validar concentración real en el extremo del chavetero ($y = -89\text{ mm}$) y en el asiento del rodamiento exterior ($y = -62\text{ mm}$).
- **Pendientes explícitos (marcados `% PENDIENTE` / `% PLACEHOLDER` en el futuro `.tex`):**
  1. Alternativa de motor 24 V para la tabla comparativa de motores (reemplazar goBILDA 12 V).
  2. Reemplazar referencia *placeholder* de la rueda (`Shepherd Hardware 9613`) cuando se defina el proveedor real.
  3. Definir $J_{\text{ruedas}}$ y $T_{s,t}$ del tren de tracción trasera (o quitar filas «Por redefinir» si no intervienen en las ecuaciones cerradas).
  4. Medir plantilla física del `RDS3225` y del horn 25T (confirmando `PCD Ø14` y posición de salida `10 mm`) antes de fabricar.
