# Simulación del lazo de orientación (inclinación de la plataforma)

Figuras generadas el 2026-11-23 con `simular_escenarios.m` (las dos `Ctrl_Orient_*`) y `analizar_orientacion.m` (las `Orient_*`), sobre el modelo `lazo_orientacion.slx` que crea `construir_modelos.m`. Datos de la planta: Sección 502 (juego 1.07°, 0.00375°/pulso, 16°/s, momento de retención del sensor y ráfaga de MC-15). Sensor MPU-6050 con desviación fija de 0.1° y ruido de 0.091° eficaces. Lazo de 20 ms con filtro de 0.2 s, espera de 1 s y banda muerta de 0.1°.

**Criterio de evaluación.** La tolerancia de inclinación de la IEC 61724-1 Clase A es de 0.5° (502). El modelo no incluye tres términos del presupuesto de 502: montaje 0.200°, rodamientos 0.050° y torsión 0.0228°, que suman 0.273°. Por eso el error real simulado debe quedar por debajo de **0.5 − 0.273 = 0.227°**. Ni 502 ni el cap. 7 fijan un tiempo máximo de ajuste, así que el tiempo se informa sin criterio de aprobación.

| Imagen | Qué muestra | Lectura |
|---|---|---|
| `Orient_Diagrama_modelo.png` | Diagrama de nivel superior del modelo: escenario (ráfaga), consigna β, controlador del Arduino (bloque discreto de 20 ms), planta, sensor y registro. | Referencia del modelo. |
| `Orient_Diagrama_planta.png` | Subsistema «Motor, reductor y mecanismo»: pulsos → ángulo del sin fin → micropasos → flanco del juego → ángulo de la plataforma. | El bloque «Flanco del juego» decide en qué flanco apoya la corona según el momento sobre la plataforma (peso del sensor hacia afuera de 0, ráfaga en contra). |
| `Orient_Diagrama_sensor.png` | Subsistema del MPU-6050: ángulo real + desviación fija + ruido, muestreado cada 20 ms. | — |
| `Ctrl_Orient_Ajuste.png` | Ajustes de 0° a +20° y de +20° a −12°. Arriba, consigna y ángulo real; abajo, error real con la tolerancia de ±0.5°. | 0 → +20°: 1 movimiento, 3.44 s, error −0.070°. +20 → −12°: al cruzar 0° la corona cruza el juego (escalón de 1.07° en la curva), así que hace falta una segunda corrección; 5.72 s, error −0.115°. Ambos cumplen el criterio. |
| `Ctrl_Orient_Rafaga.png` | Error de inclinación con una ráfaga de 15 s (franja sombreada). Casos 20° con 33 km/h y 8° con 21 km/h (dentro de los límites de 502) y 10° con 33 km/h (fuera de ellos). | Dentro de los límites, la corona no cruza el juego y el error no cambia. Fuera de ellos, el error llega a 1.07° al empezar y al terminar la ráfaga; el lazo lo corrige, pero pasa 2.7 s fuera de tolerancia. Confirma la condición de ráfaga de 502. |
| `Orient_Barrido.png` | 270 simulaciones: consignas de −30° a +30° cada 2°, desde −30°, 0° y +20°, con 3 semillas de ruido. Arriba, error real final; abajo, tiempo hasta la banda. | Los 270 casos llegan a la banda con un error real máximo de 0.145° (< 0.227°), en 1.7 a 7.5 s y con 2 movimientos como máximo. Una **x** marcaría un caso terminado en falla; no hay ninguno. El tiempo crece con el recorrido, y es mayor cuando el movimiento cruza 0° porque hace falta una segunda corrección. |
| `Orient_Cerca_de_cero.png` | Consignas de −0.5°, 0° y +0.5° desde +10° y desde −10°. | Todas convergen en 1 o 2 movimientos. Cuando hay que cruzar 0°, la plataforma salta el juego y vuelve. La desviación final de unos −0.1° es la desviación fija del sensor. Para \|β\| < 5°, 502 no garantiza la tolerancia ante ráfagas. |
| `Orient_Limite_30.png` | Consigna de +30° desde −30°: ángulo real, medida filtrada, límite por software y estado del controlador. | Al cruzar 0° la plataforma adelanta 1.07° al sin fin y llega a 31.0°. El límite por software está en ±31.17° (30° + juego + banda; la mecánica admite ±31.2°), así que el lazo hace una segunda corrección y termina en banda con −0.103°. La medida filtrada pasa a ~0.07° del límite, unas 5 desviaciones típicas del ruido filtrado. |
| `Orient_Reposo.png` | 60 s en reposo a 20°: medida filtrada y ángulo real, con el umbral de nueva corrección (±0.2°). | La medida filtrada tiene 0.020° de desviación típica alrededor de la desviación fija de +0.1°, lejos del umbral: no hay correcciones espurias. |

## Correcciones al modelo hechas en esta revisión

1. **Flanco del juego.** El bloque usaba el signo del ángulo del sin fin para decidir el flanco. El momento del peso del sensor depende del ángulo de la plataforma. Con consignas de |β| menores que medio juego (0.53°), el modelo oscilaba sin asentarse (19 correcciones en 30 s). Ahora el flanco se guarda con histéresis y solo cambia cuando el momento sobre la plataforma cambia de signo.
2. **Estado inicial en 0°.** La cuantización de los micropasos dejaba la plataforma en −0.0015°, del lado opuesto al flanco elegido, y el ajuste 0 → +20° hacía un movimiento de más. El ángulo inicial del sin fin ahora se redondea hacia el lado del flanco.

Con esas correcciones, el caso 0 → +20° de la Tabla `tab:sim_altura_inclinacion` (702) pasó de 4.82 s y 2 movimientos a 3.44 s y 1 movimiento. Los demás resultados del capítulo 7 no cambiaron.

3. **Límite por software.** Con el límite en ±30° + banda, los movimientos hacia ±30° que cruzaban 0° terminaban en falla (9 de 270 casos). Por decisión del usuario (2026-11-23; la mecánica admite ±31.2°), el límite pasó a ±(30° + juego + banda) = ±31.17° (`KO.margen_lim` en `parametros_control.m`). La consigna sigue acotada a ±30°.

## Abierto

- El recorrido mecánico de ±31.2° no tiene referencia en 502 (PENDIENTE en 702).
- El modelo no incluye vibraciones, la fricción de los rodamientos (que ayudaría a retener la corona) ni la dinámica del cruce del juego (el salto es instantáneo).
