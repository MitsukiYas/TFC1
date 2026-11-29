# 504 — Diseño de la estructura de soporte (esquema consolidado v3)

> Borrador estructurado del futuro `504_subsistema_estructura.tex`. No se edita el `.tex` hasta aprobación del usuario.
> Cálculos vigentes: `calcular_J_alux2020.py`, `memoria_05_masas_cg.m`, `memoria_06_acople_motor.m`, `memoria_08_soporte_pivote_poste.m`, `memoria_09_soporte_pivote.m`, `memoria_10_pivote_delantero.m`, `memoria_11_traccion_trasera.m`, `memoria_13_servo_y_buje_delantero.m`.
> Convenciones: solo `\citep`, sin números de tablas/ecuaciones de fuentes; sin el término «CAD»; sin clasificación IK; nombres descriptivos de piezas; criterios confirmados por el usuario (Aluminio ADM $n_y = 1.65$, acero estático $\text{FS} \ge 1.5$, soldaduras AISC/Shigley $\tau_{\text{adm}} = \min(0.30\,S_{ut,e}, 0.40\,S_y) = 88.0\text{ MPa}$, fatiga $n_f \ge 1.5$, rodamientos $s_0 \ge 2.0$ e ISO 281 $L_{10}$).

---

## 5.4.1 Descripción general del subsistema

- Función: soportar y unir elevación (503, con orientación encima), tracción y dirección (505), gabinetes electrónicos y batería, y transmitir todas las cargas al suelo por las cuatro ruedas.
- Arquitectura optimizada:
  1. Bastidor espacial de perfil **Alux V-slot 2020** (EN-AW 6063-T66, verificado conservadoramente como 6063-T5 ADM) de envolvente **$500 \times 400 \times 260\text{ mm}$** (longitud total de corte **$6.32\text{ m}$**, masa de perfiles **$2.71\text{ kg}$**).
  2. Dos largueros superiores de elevación ($y = 80.5$ y $319.5\text{ mm}$, separación $238.9\text{ mm}$), dos travesaños inferiores de batería ($x = 150, 350\text{ mm}$) y un **travesaño trasero interior enrasado** ($x = 50\text{ mm}$, $z = 0\text{--}20\text{ mm}$).
  3. **Soportes monolíticos traseros de rodamientos y placa puente de $6\text{ mm}$** (6061-T6, **una sola pieza** por lado; despeje trasero **$53\text{ mm}$**, despeje bajo largueros **$59\text{ mm}$**).
  4. **Soportes de pivote delantero soldados en acero AISI 1018 HR** (**390 g/lado**, 9 subpiezas soldadas con filete $h = 3\text{ mm}$ AWS E70XX sobre mandril guía único y mecanizadas post-soldadura): alma de $24 \times 6 \times 234\text{ mm}$ ($z = -4\text{ a }230\text{ mm}$), labio inferior $24 \times 20 \times 4\text{ mm}$, 2 brazos diagonales $16 \times 6\text{ mm}$ perpendiculares al eje del pivote ($15.1^\circ$), 2 pestañas tope soldadas con tornillos regulables `M4 × 25` a $\pm 36^\circ$, 2 cilindros torneados coaxiales ($\varnothing 14 \times \varnothing 8\text{ H7} \times 12$ y $\varnothing 18 \times \varnothing 12\text{ H7} \times 12\text{ mm}$) y puente superior del servo ($44 \times 18 \times 4\text{ mm}$, $2 \times \text{M4}$ y $2 \times \varnothing 3\text{ H7}$ guía). Fijados con $5 \times \text{M5}\times 10\text{ ISO 4762}$ estándar + tuercas en T ($z = 10, 60, 110, 175, 215\text{ mm}$).
  5. **Soportes de motor en L** (6061-T6 de $4\text{ mm}$), **soportes de gabinetes en L** (5052-H32 de $3\text{ mm}$) y **placa base de batería** (5052-H32 de $4\text{ mm}$).
  6. Uniones: 44 escuadras L internas (`Naylamp ID 467`), 8 placas L externas en las caras delantera/trasera (`Probots PRO5665`), tornillería ISO 4762/10642 y 152 tuercas en T M5 (`Ooznest`, misma referencia de 503).

---

## 5.4.2 Planteamiento inicial y parámetros de diseño

| Parámetro | Valor | Fuente / estado |
|---|---|---|
| Envolvente exterior del bastidor | $500 \times 400 \times 260\text{ mm}$ | Geometría del subsistema |
| Batalla $L$ / vía $b_w$ / entre pivotes $b_{\text{piv}}$ | $440$ / $600$ / $546\text{ mm}$ | Ejes en $x = 50, 490\text{ mm}$; $s = 100\text{ mm}$ |
| Despeje al suelo | $59\text{ mm}$ bajo largueros / $53\text{ mm}$ bajo puente trasero | Ruedas Ø200, eje en $z = 41\text{ mm}$ |
| Masa de elevación + orientación | $10.874\text{ kg}$ ($4.33\text{ kg}$ móviles); CM a $142.4\text{ mm}$ ($\theta = 15^\circ$) y $243.0\text{ mm}$ ($\theta = 70.31^\circ$) sobre la cara superior del bastidor ($461.4$ y $562.0\text{ mm}$ del suelo) | 503 (`memoria_12`); alturas del CM: dato del usuario (2026-11-22) |
| Cargas de viento de elevación (503) | Par vertical $\pm 127.6\text{ N}$ en largueros de elev. + $50.5\text{ N}$ lateral | 503 (NTE E.020, $75\text{ km/h}$, $C = 1.5$) |
| Gabinetes potencia y control (×2) | Ensto Cubo S **`SPCP182510G`** ($175 \times 250 \times 100\text{ mm}$, policarbonato, **$0.745\text{ kg}$**) | Catálogo Ensto (masa vacía exacta; $+0.755\text{ kg}$ contenido estimado $= 1.50\text{ kg}$ c/u) |
| Gabinete de batería | Ensto Cubo D **`DABP122009G`** ($120 \times 200 \times 86\text{ mm}$, ABS, **$0.344\text{ kg}$**) | Cap. 6 (`606_energia.tex`) + Ensto ($1.560 + 0.344 = \mathbf{1.904\text{ kg}}$ exactos) |
| Perfil Alux V-slot 2020 | $A = 162.10\text{ mm}^2$, $I_x = I_y = 6531\text{ mm}^4$, $W_x = W_y = 668.8\text{ mm}^3$, $0.429\text{ kg/m}$ | Ficha Alux Profile 2020 (STEP: $I = 6530.1\text{ mm}^4$) |
| Constante torsional $J$ y módulo $W_t$ | **$J = 896.3\text{ mm}^4$**, **$W_t = 81.7\text{ mm}^3$** | Calculados exactamente (Prandtl 2D doblemente conexo) del archivo `.STEP` de Alux 2020 |
| Aluminio 6063-T5 (bastidor, conservador) | $F_{ty} = 110\text{ MPa}$, $E = 69.6\text{ GPa}$, $G = 26.2\text{ GPa}$, $F_{\text{adm}} = 66.7\text{ MPa}$ ($n_y = 1.65$) | Aluminum Design Manual (conservador frente a 6063-T66 $R_{p0.2} \ge 200\text{ MPa}$) |
| Aluminio 6061-T6 (soportes mecanizados) | $F_{ty} = 240\text{ MPa}$, $F_{\text{adm}} = 145.5\text{ MPa}$ ($n_y = 1.65$) | Aluminum Design Manual |
| Acero soldable AISI 1018 HR (`F2`, `K1`) | $S_y = 220\text{ MPa}$, $S_{ut} = 400\text{ MPa}$, $E = 207\text{ GPa}$, $\rho = 7.85\text{ g/cm}^3$ | Shigley (rango óptimo soldable UNS G10140–G10230) |
| Soldadura de filete (AWS E70XX / ER70S-6) | $S_{ut,e} = 482\text{ MPa}$, $\tau_{\text{adm}} = \min(0.30\,S_{ut,e},\,0.40\,S_y) = \mathbf{88.0\text{ MPa}}$ | AISC / Shigley (garganta $0.707\,h$, $h = 3\text{ mm}$) |
| Tuerca en T M5 | $684\text{ N}$ última; **$350.8\text{ N}$** admisible ($n_u = 1.95$) | Ooznest (`ooznest_tnut`), misma referencia que 503 |
| Ruedas (×4) | Ø200 × **40 mm**, **$0.75\text{ kg}$** c/u, núcleo $10\text{ mm}$, Ø25, $4 \times$ M4 PCD 40 | Dato del usuario (`% PLACEHOLDER` ref.: Shepherd Hardware `9613`, sin cambiar dimensiones) |
| Factor dinámico $k_d$ y obstáculo | $k_d = 2.0$, $h_{\text{obst}} = 20\text{ mm}$ | $k_d$: Shigley, carga aplicada en forma repentina (fuerza máxima = 2 × peso) \citep{Shigley11th}. $h_{\text{obst}}$: **SUPOSICIÓN** (requisito del terreno) |

---

## 5.4.3 Análisis estructural del bastidor (`memoria_08_soporte_pivote_poste.m`)

Modelo 3D de pórtico espacial (60 nodos, 65 elementos V-slot 2020 + enlaces rígidos de los soportes delanteros y monolíticos traseros), con $J = 896.3\text{ mm}^4$ y $W_t = 81.7\text{ mm}^3$ del `.STEP` y la **masa suspendida de diseño de $26.00\text{ kg}$** ($24.62\text{ kg}$ reales + $1.38\text{ kg}$ de margen de cubierta y cableado, repartidos sobre el bastidor; masa total de diseño $29.0\text{ kg}$, real $27.62\text{ kg}$). La rigidez usa las longitudes entre ejes de perfil ($6.50\text{ m}$) y la masa del perfil, los largos de corte del BOM ($6.32\text{ m}$, $2.71\text{ kg}$).

Revisión 2026-11-22 (b): CM de elevación + orientación a $142.4\text{ mm}$ (baja, $\theta = 15^\circ$) o $243.0\text{ mm}$ (alta, $\theta = 70.31^\circ$) sobre la cara superior del bastidor. LC1, LC2, LC4 y LC5 dependen de la posición horizontal del CM; LC3 y LC6, también de su altura.

| Caso de carga | Posición | $\sigma_{\max}$ [MPa] | $\tau_{\max}$ [MPa] | $\text{FS}_{\text{adm}}$ (vs $66.7$) | $n_y$ (vs $110$) | $w_{\max}$ [mm] | $R_z$ RI / RD / FI / FD [N] |
|---|---|---|---|---|---|---|---|
| **LC1** estático | baja / alta | 24.2 / 28.9 | 13.9 / 16.6 | 2.75 / 2.31 | 4.55 / 3.81 | 0.466 / 0.552 | 75.4 / 75.4 / 52.1 / 52.1 — 89.6 / 89.6 / 37.9 / 37.9 |
| **LC2** dinámico ($k_d = 2$) | baja / alta | 48.4 / **57.7** | 27.8 / 33.2 | 1.38 / **1.15** | 2.27 / 1.91 | 0.932 / 1.103 | 150.8 / 150.8 / **104.3** / 104.3 — **179.2** / 179.2 / 75.9 / 75.9 |
| **LC3** pendiente $16^\circ$ + arranque | baja / alta | 31.2 / 36.8 | 17.8 / 21.1 | 2.14 / 1.81 | 3.53 / 2.99 | 0.600 / 0.705 | 97.5 / 97.5 / 25.1 / 25.1 — 114.9 / 114.9 / 7.7 / 7.7 |
| **LC4** obstáculo $20\text{ mm}$ (3 ruedas) | baja / alta | 33.2 / 35.3 | 18.6 / 20.0 | 2.01 / 1.89 | 3.31 / 3.12 | **1.685** / 1.226 | 23.3 / 127.5 / **104.3** / 0 — 51.7 / 127.5 / 75.9 / 0 |
| **LC5** estático + viento lateral 503 | baja / alta | 30.9 / 35.5 | 17.6 / 20.2 | 2.16 / 1.88 | 3.56 / 3.10 | 0.614 / 0.552 | 139.0 / 11.8 / 65.3 / 39.0 — 153.2 / 26.0 / 51.1 / 24.8 |
| **LC6** pendiente $16^\circ$ + viento lateral 503 | baja / alta | 37.7 / 43.4 | 21.5 / 24.7 | 1.77 / 1.54 | 2.92 / 2.53 | 0.600 / 0.705 | 161.1 / 33.8 / 38.3 / 11.9 — 178.5 / 51.2 / 20.9 / **−5.4** |

- **Elemento crítico:** tramo del larguero inferior trasero entre el poste ($x = 10$) y el eje trasero ($x = 50\text{ mm}$). Todos los casos cumplen $\sigma_{\max} \le 66.7\text{ MPa}$ (ADM 6063-T5, $n_y \ge 1.91 > 1.65$; el más justo es LC2 con la elevación alta).
- **Estabilidad ante viento 503 ($75\text{ km/h}$):** con la elevación baja todas las reacciones $R_z > 0$. **Con la elevación alta, en LC6 la rueda delantera derecha queda en $-5.4\text{ N}$ (se levanta)**: el robot queda sobre tres ruedas, sin volcar. Con la base de 40 mm (estimación) baja a $-7.3\text{ N}$; la rueda llega a cero con unos $51\text{ km/h}$ en $16^\circ$. **DECISIÓN (2026-11-23): se acepta el apoyo en tres ruedas en esa combinación (elevación alta, 16° y viento lateral desde ≈51 km/h); el robot no vuelca y se declara como limitación en el texto, igual que en LC4.**
- **Rigidez torsional:** $194.4\text{ N}\cdot\text{m}/^\circ$; desnivel de descarga diagonal en LC4: **$1.69\text{ mm}$** (declarado como limitación por carecer de suspensión).
- **Pandeo de postes 2020 ($L = 220\text{ mm}$, $r_g = 6.35\text{ mm}$):** $\lambda(K=1) = 34.7$, $P_{\text{adm}}(\text{ADM}) = 10\,169\text{ N}$ frente a $P_{\text{comp,max}} = 160.5\text{ N}$ (**$\text{FS}_{\text{adm}} = 63.4$**, elevación alta).

---

## 5.4.4 Dimensionamiento de soportes, uniones y presupuesto de masa

1. **Soporte monolítico trasero (`memoria_11_traccion_trasera.m`):** placa puente $40 \times 6\text{ mm}$ en 6061-T6 ($M = 15.81\text{ N}\cdot\text{m}$, $\sigma = 65.9\text{ MPa}$, **$\text{FS}_{\text{adm}} = 2.21$**); 3 tuercas en T M5 ($y = 10, 40, 70\text{ mm}$, $167.7\text{ N}$ vs $350.8\text{ N}$, **$\text{FS}_{\text{adm}} = 2.09$**); pared exterior de $8\text{ mm}$ ($\sigma = 37.6\text{ MPa}$, **$\text{FS}_{\text{adm}} = 3.8$**).
2. **Soporte de pivote delantero soldado v3 (`memoria_09_soporte_pivote.m`, cargas unificadas a `29.0 kg`):** subconjunto soldado esbelto en **acero AISI 1018 HR** (**390 g/lado** incluyendo pestañas tope; 290 g B-Rep con alma de 4 mm + 98 g del alma de 6 mm) con dos cilindros torneados coaxiales al pivote ($\varnothing 14 \times \varnothing 8\text{ H7} \times 12$ y $\varnothing 18 \times \varnothing 12\text{ H7} \times 12\text{ mm}$ para `GGB BB1012DP4`, separación efectiva $40.45\text{ mm}$), brazos diagonales $16 \times 6\text{ mm}$ ($L_{\text{inf}} = 32.0$, $L_{\text{sup}} = 15.9\text{ mm}$), alma $24 \times 6 \times 234\text{ mm}$, labio $24 \times 20 \times 4\text{ mm}$, puente $44 \times 18 \times 4\text{ mm}$ con $2 \times \varnothing 3\text{ H7}$ guía y 2 pestañas tope con tornillos `M4 × 25` + contratuerca a $\pm 36^\circ$. Mecanizado final de precisión y refrentado a $40.20 \pm 0.05\text{ mm}$ **después de soldar**.
   - **5 × tuercas en T M5** con tornillos estándar `M5 × 10 ISO 4762` ($z = 10, 60, 110, 175, 215\text{ mm}$) sobre **alma de 6 mm**: el empuje vertical de la rueda entra por la brida del `BB1012DP4`, es decir por el brazo superior ($z_{\text{hi,w}} = 193.4\text{ mm}$, palanca $28.7\text{ mm}$). Tuerca más cargada ($z = 215$): $236.2\text{ N} + 47.0\text{ N}$ servo $= 283.2\text{ N} \le 350.8\text{ N}$ (**$\text{FS}_{\text{adm}} = 1.24$**, $\text{FS}_{\text{ult}} = 2.42$) en combinada; $182.8\text{ N}$ (**$\text{FS}_{\text{adm}} = 1.92$**) en vertical dinámico ($R_{\text{din}} = 104.3\text{ N}$). Con el alma anterior de 4 mm esa tuerca llegaba a $352.9\text{ N}$ ($\text{FS}_{\text{adm}} = 0.99$). El alma no se prolonga hasta el larguero superior porque la esquina del servo llega a $y = -4.33\text{ mm}$ en $z = 257\text{ mm}$. Holgura al servo `RDS3225`: **$+5.40\text{ mm}$** al alma (estimada: $7.40 - 2$; **confirmar en el modelo**) y **$+4.33\text{ mm}$** al larguero superior.
   - **Esfuerzos en acero, soldaduras ($h = 3\text{ mm}$, E70XX), `K2` y topes:** alma $\le 28.2\text{ MPa}$ ($\text{FS} \ge 7.8$), brazos diagonales $\le 37.3\text{ MPa}$ ($\text{FS} \ge 5.90$; brazo superior con el empuje vertical $26.8\text{ MPa}$, $\text{FS} = 8.20$), labio $16.3\text{ MPa}$ ($\text{FS} = 13.50$), soldaduras $18.4 / 15.9\text{ MPa}$ frente a $88.0\text{ MPa}$ (**$\text{FS} = 4.79 / 5.55$**); fijación `K2` ($\varnothing 8\text{ H7/js6}$ + `Loctite 638`): Lamé $102.6\text{ MPa}$ (**$\text{FS} = 2.14$**), retención $4524\text{ N}$ ($\text{FS} = 45$); tope `M4` a $\pm 36^\circ$ $57.9\text{ MPa}$ ($\text{FS} = 7.78$).
3. **Soporte de motor en L (`memoria_06_acople_motor.m`):** 6061-T6 de $4\text{ mm}$, ala de $20\text{ mm}$ sobre el larguero inferior ($3 \times$ M5 en $x = 30, 50, 70$): tuerca en T $128\text{ N}$ ($\text{FS}_{\text{adm}} = 2.7$), $4 \times$ M4 cortante ($\text{FS} = 23.6$), aplastamiento ($\text{FS}_{\text{adm}} = 27$).
4. **Uniones de esquina (`memoria_02_uniones.m`):** 1 placa L externa `Probots` + 3 escuadras internas por esquina ($\text{FS}_{\text{adm}} \ge 3.0$).
5. **Presupuesto de masa y CG (`memoria_05_masas_cg.m`):**
   - Masa suspendida (sin ruedas): **$24.62\text{ kg}$**.
   - **Masa real en orden de marcha** (incluyendo `F2` y `K1` soldados v3 en AISI 1018 HR, piezas mecanizadas, rodamientos SKF/NTN, herrajes, masas exactas Ensto y 4 ruedas de $0.75\text{ kg}$, sin cubierta ni cableado): **$27.62\text{ kg}$** (supera la meta referencial de $20/25\text{ kg}$, aceptado por el usuario).
   - **Masa de diseño adoptada para 505** (con margen de $+1.38\text{ kg}$ para cubierta y cableado): **$29.0\text{ kg}$**.
   - **CG global (revisión b):** elevación baja $L_{cm} = 185.2\text{ mm}$ ($57.9\%$ atrás), $h_{cm} = 270.2\text{ mm}$; elevación alta $L_{cm} = 139.1\text{ mm}$ ($68.4\%$ atrás), $h_{cm} = 309.8\text{ mm}$.

---

## 5.4.5 Selección de componentes

- **Perfil estructural:** tabla comparativa actualizada con **V-slot 2020 Alux** ($0.429\text{ kg/m}$, $I = 6531\text{ mm}^4$, $J = 896\text{ mm}^4$) frente a **V-slot 2040** ($I_x = 48\,163\text{ mm}^4$, $I_y = 12\,305\text{ mm}^4$, catálogo V-slot) y perfil $3030$. Se elige V-slot 2020 por menor masa, compatibilidad con 503 y suficiencia estructural ($\text{FS}_{\text{adm}} \ge 1.15$ a masa de diseño).
- **Uniones:** escuadras L internas + placas L externas 4 agujeros (`Probots`) + tuercas en T M5 (`Ooznest`).
- **Cubierta:** chapa de aluminio 5052-H32 (sombra térmica para gabinetes Ensto según 606). Sin grado IP ni IK definido (decisión del usuario, 2026-11-22); al redactar se quita la mención a IP65 del 504.tex.
- **Unión de la base de elevación al bastidor (decisión del usuario, 2026-11-22):** 3 escuadras `Naylamp ID 467` por cada poste vertical de la base (6 en total, con $2 \times$ M5 $\times$ 8 y tuercas en T M5 cada una) y el motorreductor de elevación con $4 \times$ M6 y tuercas en T M6 sobre los dos largueros de elevación. Añadido al BOM. Tuerca en T M6 con las mismas propiedades y material que la M5 ($684\text{ N}$ de extracción, $350.8\text{ N}$ admisibles; dato del usuario, 2026-11-23). `% PENDIENTE`: añadir la base de 40 mm al 503 y al CM de elevación; tope inferior de la elevación en $\theta = 15^\circ$.

---

## 5.4.6 Simulación y validación (FEA recomendada)

`% PENDIENTE`: validación por FEA de las piezas siguientes (no se ejecuta por ahora).

Piezas más simples y cruciales para validar por elementos finitos en 504:
1. **Bastidor V-slot 2020 completo** en **LC2** (dinámico $k_d = 2$) y **LC4** (obstáculo $20\text{ mm}$), validando contra `memoria_08` (esfuerzo máximo en larguero trasero $48.4\text{ MPa}$ y deflexión $0.93 / 1.69\text{ mm}$).
2. **Soporte monolítico trasero (puente + alojamiento)** bajo $R_z = 158.1\text{ N}$ + $M_{\text{lat}} = 6.04\text{ N}\cdot\text{m}$ (valida concentración en radio de transición entre placa puente de $6\text{ mm}$ y pared del alojamiento).
3. **Soporte de pivote delantero soldado (`F2`, AISI 1018 HR, alma $24 \times 6\text{ mm}$, $5 \times$ M5)** bajo LC-C2 con el empuje vertical por el brazo superior (valida el contacto unilateral contra el poste, el reparto en $z = 175, 215\text{ mm}$ y los cordones de filete $h = 3\text{ mm}$).

---

## 5.4.7 Pendientes menores antes de redactar `.tex`
- Plantillas de los gabinetes (resuelto 2026-11-22): Cubo S $235 \times 160$ en la pared de `F3` (gabinete elevado 6 mm para alejar los agujeros del plegado; pared de 186 mm) y Cubo D $188 \times 90$ con $4 \times$ M4 roscados en `F4` (avellanados a travesaños movidos a $y = 45, 95$). Diámetro de agujero no acotado en la plantilla: M4 como SUPOSICIÓN hasta confirmar en el catálogo Ensto.
- `% PENDIENTE`: FEA de las piezas listadas en 5.4.6.
- Despeje: $59\text{ mm}$ del suelo a la cara inferior del larguero inferior (confirmado). Puntos más bajos fuera de las ruedas: placa puente trasera a $53\text{ mm}$ y labio de `F2` a $55\text{ mm}$. Altura del pivote de elevación $z_p = 59 + 260 + 49.8 = 368.8\text{ mm}$ (dato del usuario, 2026-11-22); con la base de 40 mm (2026-11-23) pasa a $408.8\text{ mm}$. `% PENDIENTE`: añadir la base al 503 y al CM de elevación.

## 5.4.8 Márgenes que cumplen pero son justos (declarar en el `.tex`)
| Verificación | Valor | Margen | Fuente |
|---|---|---|---|
| Bastidor en LC2 (dinámico $k_d = 2$), elevación alta | $57.7$ vs $66.7\text{ MPa}$ | **FS 1.15** | `memoria_08` |
| Tuerca en T más cargada de `F2` (combinada + servo) | $297.7$ vs $350.8\text{ N}$ | **FS 1.18** | `memoria_09` |
| Placa puente trasera (elevación alta) | $74.7$ vs $145.5\text{ MPa}$ | **FS 1.95** | `memoria_11` |
| Holgura servo–alma de `F2` | $5.40\text{ mm}$ | confirmada en el modelo | usuario |

