# Revisión de `MECANISMO_ORIENTACION.step` (2026-11-30) — opción c)

Interferencias calculadas pieza contra pieza (volumen común) y holguras (distancia mínima) con el modelo del STEP.

## Correcto
- Corona centrada en el eje del sin fin (dientes z −151,5 a −161,5); prisioneros M4 y planos del eje en 165,5 (2 a 90°).
- Planos del soporte del IMU en el eje (2 a 90°, z −171 a −173).
- Soporte del motor: avellanado Ø18,2 × 1,05, asiento Ø16, cavidad Ø15, centrador Ø25, placa de 10 (x 33 – 43).
- Carcasa: paso Ø14. Motor 1,5 mm más lejos (cara en x = 43,05). Tornillos M3 × 16: entran 3,95 en el motor (≤ 4,5 mín. de la ficha).
- F688-2RS con la pestaña 0,05 dentro de la carcasa (apriete previsto; 4,1 mm³ de contacto).
- Sin fin: Ø10 continuo, asiento Ø8 de 5, ranura Ø7,6 × 0,9, 1,1 al extremo, agujero en D de 22.

## Por corregir
1. **Sin fin desfasado 0,45 respecto al F688**: hombro en x = 32,5 y rodamiento en 32,95 – 37,95; la ranura (37,5 – 38,4) queda 0,45 debajo del aro interior → el anillo no entra y el sin fin no queda fijo axialmente. Llevar el hombro a **32,95**, el asiento a 32,95 – 37,95, la ranura a **37,95 – 38,85** y el extremo a **39,95**.
2. **Agujero en D contra la parte redonda del eje del motor** (3,9 mm³): el plano en D del eje del motor mide 15,1 desde la punta (x 19,05 – 34,15) y el agujero tiene plano en toda su profundidad. Hacer el plano en D solo desde el fondo (x 17,5) hasta **x 32,5** y el resto (32,5 – 39,95) **redondo Ø5**. Con la tolerancia de 23 ± 1 del eje, el D sigue enganchando 12,5 – 14,5 mm.
3. **Sin fin contra el fondo de la carcasa** (distancia 0): el muñón libre empieza en x = −9,0, igual que el fondo del asiento Ø12,05. Acortarlo a **−8,5** y mover el MR125ZZ a −8,5 – −4,5 (0,5 al fondo, para que su aro exterior pueda deslizar).
4. **Soporte del IMU contra el eje** (39,3 mm³): al moverlo 1 mm, su agujero Ø10 termina en z −174,5 y el eje en −175. Acortar el eje 0,5 (a 174,5) o profundizar el agujero 0,5.
5. **Agujero de la corona incompleto** (157 mm³, ya en v74): el Ø10 va de z −169,5 a −153,5; falta de −153,5 a −151,5.
6. **Motor contra la pared inferior del soporte** (0,05 mm, 30,5 mm³): cara interior en y = 32,978 y motor en 32,928. Separar esa pared ≥ 0,15.
7. **Falta el anillo DIN 471-8** en el ensamble.

## Sin cambio (decisión del usuario)
- Tornillos autorroscantes M3 × 16 del motor. Nota: según la ficha del 17HS16-2004S1 los agujeros del motor son 4-M3 roscados (prof. 4,5 mín.).
- Interferencia sin fin – corona de 13,7 mm³ (modelado de dientes; ya en v74).
