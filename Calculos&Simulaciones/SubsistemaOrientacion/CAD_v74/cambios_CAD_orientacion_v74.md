# Cambios pendientes en el CAD de orientación — opción c) (a partir de `MECANISMO ORIENTACION v74`)

Unión del sin fin con el motor **deslizante por el plano en D** (sin acoplamiento ni separadores). Verificado con un modelo 3D reconstruido (`opcion_c/`): sin interferencias nuevas entre piezas.

Coordenadas del ensamble: eje del sin fin en y = 54,08, z = −156,5, a lo largo de x. Posiciones en el eje basculante: desde su extremo izquierdo (z = 0).
`*` = valor propuesto (decidir en el CAD).

Fuentes usadas: ficha del motor **17HS16-2004S1** (STEPPERONLINE), ficha del **F688-2RS** (SMB Bearings), tabla **DIN 471** (anillo exterior), página de cargas de SKF.

Figuras: [`opcion_c/conjunto_opcion_c.png`](opcion_c/conjunto_opcion_c.png), [`opcion_c/sinfin_opcion_c.png`](opcion_c/sinfin_opcion_c.png), [`opcion_c/soporte_motor_opcion_c.png`](opcion_c/soporte_motor_opcion_c.png).

## 1. Tornillo sin fin (`WORM GEAR ORIENTACIÓN v21`)
- [ ] Quitar el agujero Ø5 del cubo (x 11,5 – 22,25) y los 2 agujeros M2 (y los 2 prisioneros M2 × 2 del ensamble).
- [ ] Muñón libre Ø5: acortarlo a x = −8,5 (deja 0,5 al fondo del asiento de la carcasa). Ajuste Ø5 k5*: el aro interior del MR125ZZ va fijo al eje; el que desliza es el aro exterior, en el asiento Ø12,05 de la carcasa.
- [ ] Filetes (m = 1, Z1 = 1, De 14,5, raíz Ø10) y tramo Ø10 hasta x = 22,5: sin cambios.
- [ ] Tramo **Ø10 continuo** desde los filetes hasta x = 33,0 (antes terminaba en 22,5); su cara en x = 33,0 es el hombro del aro interior del F688 (aro interior Ø12, medido).
- [ ] Nuevo asiento **Ø8 k5*** de x = 33,0 a 40,0 (extremo del sin fin en x = 40,0).
- [ ] **Ranura DIN 471-8**: Ø7,6 × 0,9, desde x = 38,0 (cara del rodamiento) hasta 38,9; quedan 1,1 al extremo (n mín. 0,6).
- [ ] **Agujero en D** desde el extremo (x = 40,0) hasta x = 18,0 (22 de profundidad): Ø5 F7*, plano a 4,55 +0,05/0* (el eje del motor es Ø5 0/−0,012 con plano en D de 4,5 ± 0,1). Sin prisioneros.
- Largo total del sin fin: 48,5 (de −8,5 a 40,0).

## 2. Soporte del motor (`SOPORTE WORM GEAR BOX ORIENTACIÓN v12`)
- [ ] Placa frontal de **10** de espesor (antes 8,5): x 33,0 – 43,0. Las paredes laterales se alargan 1,5 (terminan en x = 75,0).
- [ ] Avellanado **Ø18,2 × 1,05*** en la cara de la carcasa (x = 33,0): aloja la pestaña Ø18 × 1,1 del F688; con 1,05 la pestaña sobresale 0,05 y la carcasa la aprieta.
- [ ] Asiento **Ø16** (ajuste a definir en ABS*) de x = 34,1 a 38,0.
- [ ] Cavidad **Ø15** de x = 38,0 a 40,5 (paso del anillo DIN 471-8, que mide ≈ Ø14 montado: d2 7,6 + 2 a, con a = 3,2).
- [ ] Centrador Ø25 del motor: se mantiene (x 40,5 – 42,75); el centrador del motor (Ø22 × 2) queda a 0,5 de su fondo.
- [ ] 4 agujeros **Ø3,4** pasantes (antes Ø3) en 31 × 31, para tornillos M3.
- [ ] Interior de las paredes a **42,6** (hoy 42,0: el motor mide 42,3 máx. según su ficha → interferencia en v74).

## 3. Carcasa (`CARCASA WORM GEAR BOX ORIENTACIÓN v27`) — dos cambios mínimos
- [ ] Pared del lado del motor (x 25,0 – 33,0): cambiar el paso Ø5 + ranura Ø7,1 por un **paso Ø14** (deja pasar el tramo Ø10; la cara en x = 33,0 aprieta la pestaña y el aro exterior del F688 y no toca el aro interior).
- [ ] 4 agujeros de los tornillos del motor en la pestaña (x 31 – 33): **Ø3,4** (hoy Ø2,5).
- El resto de la carcasa no cambia (asiento Ø12,05 del MR125ZZ incluido).

## 4. Tornillería y comerciales
- [ ] Rodamiento fijo: **F688-2RS** (8 × 16 × 5, pestaña Ø18 × 1,1; C0 = 59 kgf = 578,6 N; C = 125 kgf). S0 = 578,6 / 42,3 = 13,7; Fa = 55,26 N ≤ 0,25 C0 = 144,6 N (38 %).
- [ ] Rodamiento libre: MR125ZZ (sin cambios).
- [ ] Anillo **DIN 471-8** (s = 0,8).
- [ ] Tornillos del motor: **4 × ISO 7380 M3 × 16** (de máquina; el motor tiene 4-M3 de 4,5 de profundidad mínima según su ficha). Sin arandela: entran 4,0 en el motor (0,5 de margen). Quitar los autorroscantes M3 × 16.
- [ ] Quitar los 2 prisioneros M2 × 2 del sin fin.

## 5. Motor
- [ ] Se aleja **1,5 mm** respecto a v74 (cara en x = 43,0). El eje sobresale 23 ± 1 → punta en x = 20 ± 1; el fondo del agujero en D (x = 18) deja ≥ 1 mm.
- [ ] Cambiar el modelo del motor del STEP (17HS19) por el **17HS16-2004S1** de la ficha (cuerpo de 39, centrador Ø22 × 2, eje de 23 con plano en D).

## 6. Corona (`WORM WHEEL ORIENTACIÓN v18`)
- [ ] **Agujero Ø10 incompleto**: los primeros 2 mm del cubo (z 152,5 – 154,5) no tienen agujero → interfiere 157 mm³ con el eje (ya en v74).
- [ ] Centrar los dientes en el eje del sin fin: desplazar la corona 1 mm hacia el rodamiento derecho (dientes 151,5 – 161,5; prisioneros M4 a 165,5).
- [ ] Revisar la interferencia sin fin – corona de 13,8 mm³ (ya en v74, con la distancia entre centros de 21,08 mm): puede ser del modelado de los dientes; comprobar el juego en el modelo.

## 7. Eje basculante (`EJE ORIENTACIÓN v16`)
- [ ] Planos para la corona: 2 a 90°, 0,25 × 4, centrados en 165,5.
- [ ] Planos para el soporte del IMU: 2 a 90°, 0,25* × 3*, centrados en 173,0.

## 8. Después del CAD
- [ ] Actualizar el .tex (sin fin: F688-2RS fijo en el soporte del motor, unión en D en lugar de acoplamiento flexible; verificación del F688; quitar la verificación de los prisioneros del acople).
- [ ] Recalcular la posición de la corona y de la chapa del IMU respecto al rodamiento derecho (MC01).
- [ ] Generar `Tilt_SinFin_Corte.png` (fig. `CorteSinFin` del .tex).
