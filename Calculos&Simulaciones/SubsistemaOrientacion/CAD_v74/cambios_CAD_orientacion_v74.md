# Cambios pendientes en el CAD de orientación (a partir de `MECANISMO ORIENTACION v74`)

Medidas leídas del STEP v74. Las posiciones a lo largo del eje basculante se dan **desde su extremo izquierdo** (z = 0 del ensamble, lado del soporte izquierdo); las del sin fin, **en x del ensamble** (eje del sin fin en y = 54,08; z = −156,5).
`*` = valor propuesto: decidir en el CAD o confirmar con la norma/ficha indicada.

Esquema de referencia: [`esquema_opcion_b_sinfin.png`](esquema_opcion_b_sinfin.png).

## 1. Corona (`WORM WHEEL ORIENTACIÓN v18`)
- [ ] **Centrar los dientes en el eje del sin fin**: hoy van de 152,5 a 162,5 (plano medio 157,5) y el sin fin está en 156,5. Desplazar la corona **1 mm hacia el rodamiento derecho**:
  - dientes: 151,5 – 161,5 (plano medio 156,5 → 35,5 mm del rodamiento derecho, como en el .tex);
  - cubo Ø15: 161,5 – 169,5;
  - 2 prisioneros M4 (a 90°): de 166,5 a **165,5**.
- [ ] Comprobar que, tras el desplazamiento, la corona no toca la carcasa ni la tapa, y que queda ≥ 1 mm al soporte del IMU (empieza en 170,5).

## 2. Eje basculante (`EJE ORIENTACIÓN v16`)
Hoy solo tiene los planos de los soportes de la plataforma (0,25 de profundidad × 4 de largo, a ambos lados, centrados en 23,05 y 108,05).
- [ ] **Planos para la corona**: 2 planos a 90°, alineados con los dos agujeros M4 del cubo, de 0,25 × 4, centrados en **165,5**.
- [ ] **Planos para el soporte del IMU**: 2 planos a 90°, alineados con los dos agujeros M2 del cubo, de 0,25* × 3*, centrados en **173,0**.
- [ ] Al hacerlo, borrar la nota de la línea 405 del `502_subsistema_orientacion.tex` ("el modelo 3D del eje solo tiene las huellas de los soportes…").

## 3. Tornillo sin fin (`WORM GEAR ORIENTACIÓN v21`)
Hoy va montado directo en el eje del motor (agujero Ø5 de 11,5 a 22,25 y 2 prisioneros M2 en x ≈ 20,5).
- [ ] Quitar el agujero Ø5 y los 2 agujeros M2 (y los 2 prisioneros M2 × 2 del ensamble).
- [ ] Lado libre: mantener el muñón Ø5 pero **acortarlo a x = −8,5** (hoy llega a −9,0, el fondo del asiento de la carcasa) para dejar ≥ 0,5* de holgura axial. Ajuste deslizante* (p. ej. g6) para que el aro interior pueda desplazarse.
- [ ] Filetes (m = 1, De 14,5, raíz Ø10) y tramo Ø10 hasta 22,5: sin cambios.
- [ ] Nuevo **tramo Ø6\*** de 22,5 a 33,0: su cara en x = 33,0 es el **hombro** que apoya en el aro interior del rodamiento fijo (aro interior Ø5–Ø6,5 según el modelo del MR125ZZ; el hombro debe quedar < Ø6,5 para no tocar el aro exterior).
- [ ] Nuevo **muñón Ø5** desde 33,0 hasta el acoplamiento (largo = profundidad del agujero del acoplamiento*). Ajuste con apriete ligero* (p. ej. k5) en el rodamiento fijo.
- [ ] **Ranura para anillo DIN 471-5** pegada a la cara del rodamiento (x ≈ 37,0): diámetro y ancho según la tabla de DIN 471 (≈ Ø4,8* — **verificar**).
- [ ] Si se quiere, plano o chavetero en el muñón para los prisioneros del acoplamiento (según su ficha).

## 4. Acoplamiento flexible (nuevo, comercial)
- [ ] Elegir un acoplamiento flexible de agujeros 5–5 con ficha del fabricante: torque admisible ≥ 0,0839 N·m × factor de servicio, desalineación angular/radial admisible y largo total.
- [ ] Añadirlo al ensamble y a la lista de comerciales (con su cita).

## 5. Placa del motor (`SOPORTE WORM GEAR BOX ORIENTACIÓN v12`)
- [ ] Mantener el asiento Ø12 del rodamiento fijo (33,25 – 37,0).
- [ ] Cambiar el agujero Ø5 del fondo (37,25 – 38,75) por un **paso Ø9\***: el eje gira ahí y debe pasar el anillo DIN 471-5 sin rozar (confirmar el diámetro exterior del anillo con la tabla de DIN 471). El fondo del asiento (Ø9–Ø12) sigue apoyando el aro exterior.
- [ ] Quitar el centrador Ø25 del motor (el motor ya no va pegado a la placa): pasa al soporte nuevo del motor (punto 6).
- [ ] Añadir centraje con la carcasa (2 pasadores* o un escalón) para alinear el asiento del rodamiento fijo con el del rodamiento libre.

## 6. Soporte del motor (nuevo o placa extendida)
- [ ] Alejar el motor de la placa: distancia ≈ largo del acoplamiento + holguras (según ficha).
- [ ] 4 separadores* (o una pieza en U) entre la placa y la cara del motor, con el centrador Ø22 del motor alineado con el eje del sin fin.
- [ ] Tornillos M3 más largos que atraviesen carcasa + placa + separadores y rosquen en el motor: siguen apretando el aro exterior del rodamiento fijo entre la placa y la pared de la carcasa.

## 7. Carcasa (`CARCASA WORM GEAR BOX ORIENTACIÓN v27`)
- [ ] Pared del lado del motor: hoy el paso es Ø5 (x 25,0 – 33,0) con una ranura Ø7,1. Cambiarlo a un **paso Ø9\*** (entre Ø6,5 y Ø10,5): así la cara en x = 33,0 aprieta **solo el aro exterior** del rodamiento fijo y no roza el tramo Ø6 del sin fin.
- [ ] Sello del paso: retén de labio* para eje Ø6 o laberinto (los ZZ no sellan contra el polvo).
- [ ] Fondo: asiento Ø12,05 del rodamiento libre (−9,0 a −5,25) sin cambios; el aro exterior queda fijo y el interior desliza sobre el muñón.

## 8. Sin cambios (decidido)
- Distancia entre centros 21,08 mm (holgura de fondo 0,08 mm; ya actualizado en el .tex).
- Ancho de cara de la corona 10 mm (ya está en v74).

## 9. Después de modificar el CAD
- [ ] Recalcular la posición del plano medio de la corona y de la chapa del IMU respecto al rodamiento derecho (35,5 y 54,6 mm en el .tex) y, si cambian, actualizar `P.a_cor` en MC01.
- [ ] Generar la figura `Tilt_SinFin_Corte.png` (placeholder del .tex, fig. `CorteSinFin`) a partir del modelo corregido.
