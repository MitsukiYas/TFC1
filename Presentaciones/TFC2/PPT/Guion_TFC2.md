# Guion de la presentación TFC2 (≈ 6:15 min)

Guion actualizado para `[PPT_TFC2][20216553][YASUDA][PEDRO].pptx` (21 diapositivas).

- Ritmo de referencia: ~135 palabras por minuto (~6:15 min; incluso a un ritmo pausado de 125 palabras/min queda alrededor de 6:45, dentro del límite de 7 minutos).
- **[Clic]** marca los clics de animación configurados en cada diapositiva del `.pptx`.

---

## 1. Portada (0:06)

> Buenos días. Les presento el diseño de un robot autónomo para medir variables climáticas en plantas fotovoltaicas sobre terrenos irregulares.

## 2. Climas dentro de una planta solar (0:22)

> Las plantas solares se construyen cada vez más sobre terrenos irregulares, como esta en Yura, Arequipa, donde el clima varía dentro del mismo parque.
>
> **[Clic: cifras]** La radiación puede cambiar hasta 20 % en un día entre dos puntos, más de 40 % hora a hora, y la temperatura de paneles varía entre 6 y 7 grados.
>
> **[Clic: gráfica]** Esto lo midió García en plantas de gran escala.

## 3. Actualmente se mide en pocos puntos fijos (0:20)

> Hoy estas variables se miden con estaciones fijas, pensadas para terreno plano, que pueden llegar al 1,6 % del presupuesto de la planta.
>
> **[Clic: estaciones]** Unas pocas estaciones no representan todo el terreno.
>
> **[Clic: propuesta]** Por eso propongo un robot que recorra los pasillos y mida en múltiples puntos.

## 4. Qué debe cumplir el robot (0:17)

> Según los requerimientos y la norma IEC 61724-1, el robot debe elevar el sensor a 1,30 metros, subir pendientes de 16 grados y operar al menos una hora.
>
> **[Clic: datos y seguridad]** Además, debe enviar datos a más de 200 metros y detenerse por emergencia en menos de una décima de segundo.

## 5. Diseño Óptimo (0:14)

> Este es el diseño definitivo bajo la metodología VDI 2206.
>
> **[Clic]** Para posicionar el sensor integra orientación y elevación.
>
> **[Clic]** Para desplazarse combina estructura, tracción trasera y dirección delantera.

## 6. Orientación (0:20)

> La orientación inclina el piranómetro para alinearlo con los paneles.
>
> **[Clic: motor y sinfín]** Un motor paso a paso lo acciona con un tornillo sinfín y corona que se autobloquea en reposo, manteniendo la posición sin consumo continuo.
>
> **[Clic: tolerancia]** Con realimentación inercial cumple la tolerancia de medio grado de la IEC 61724-1.

## 7. Elevación (0:20)

> La elevación usa brazos paralelos que suben la plataforma sin inclinarla, accionados desde la base por un motor paso a paso con reductor.
>
> **[Clic: altura]** En su posición alta lleva el sensor a 1,30 metros.
>
> **[Clic: resortes]** **[Clic: cifra]** Dos resortes compensan parte del peso y reducen el esfuerzo del motor en 21 %.

## 8. Estructura (0:11)

> La estructura es un bastidor modular de perfiles de aluminio V-Slot, liviano y rígido, que soporta los subsistemas y los gabinetes sellados con uniones empernadas.

## 9. Tracción (0:14)

> Atrás, cada rueda tiene su propio motorreductor de 24 voltios con encoder. El peso y las cargas del terreno pasan a un semieje independiente con rodamientos, aislando el motor.

## 10. Dirección (0:14)

> Adelante, cada rueda gira con su propio servomotor acoplado a una mangueta con geometría Ackermann, logrando un radio de giro mínimo cercano a 0,9 metros.

## 11. Simulación FEA (0:24)

> Validé los dos mecanismos críticos por elementos finitos en Autodesk Fusion. En elevación, a 30 grados, el esfuerzo máximo es de 106 megapascales en las varillas de resortes (factor de seguridad de 1,95 en acero genérico y 3,9 en acero 4140), con 0,48 milímetros de desplazamiento. En el eje de orientación, el desplazamiento es de 0,018 milímetros.

## 12. Electrónica (0:18)

> La electrónica se divide en seis módulos: energía y protecciones, controladores de motores, sensores inerciales y encoders, procesamiento en dos niveles, sensores meteorológicos por Modbus RS-485, y comunicaciones con GNSS y LoRa.

## 13. Energía (0:21)

> Una batería de ion-litio de 25,2 voltios y 9 amperios-hora entrega unos 89 minutos de autonomía, por encima de la hora exigida. La distribución y protecciones se integran en una placa de potencia de cuatro capas, con una parada de emergencia por hardware que corta la energía directamente, sin pasar por el procesador.

## 14. Controladores y Comunicación (0:18)

> Una Raspberry Pi 4 gestiona la navegación, el registro en microSD y la telemetría, mientras un Arduino Mega ejecuta los lazos de bajo nivel cada 20 milisegundos.
>
> **[Clic]** Los datos se transmiten por LoRa en 915 megahercios, cubriendo con margen los 200 metros requeridos.

## 15. Control: Orientación (0:20)

> En Simulink, el lazo de inclinación cierra sobre un MPU-6050 montado en el eje para compensar el juego del engrane. Dentro de la envolvente de viento, la corona no pierde contacto; si una ráfaga la supera, el sensor detecta el salto y corrige o invalida la lectura.

## 16. Control: Elevación (0:20)

> En elevación, el firmware resta el cabeceo del chasis del BNO055 a la lectura del brazo y ajusta siempre subiendo para eliminar el juego del reductor. Entre 1000 y 1300 milímetros, el error final queda bajo 1 milímetro frente a la tolerancia de 15 milímetros, con detección de atascos.

## 17. Control: Tracción y dirección (0:16)

> Para navegar, la Raspberry Pi fusiona GNSS, rumbo del BNO055 y encoders en un filtro de Kalman extendido y calcula la dirección con Pure Pursuit. El Arduino aplica Ackermann, diferencial electrónico y control PI por rueda.

## 18. Control: Tracción y dirección — Pendiente y viraje (0:22)

> Al arrancar en una pendiente de 16 grados, la corriente pico llega a 6,3 amperios por motor, por debajo del límite de 8 amperios y sin patinar, incluso con batería baja. A la derecha, en el viraje de radio mínimo, el diferencial con límite de velocidad equilibra ambas ruedas cerca de 1,5 amperios.

## 19. Control: Tracción y dirección — Navegación (0:23)

> En MATLAB simulé el recorrido completo por pasillos solares con giros en U y paradas de medición. Frente a solo odometría (que deriva más de 12 metros) o GNSS crudo (que oscila), el filtro de Kalman extendido reduce el error lateral a 0,18 metros RMS y mantiene el 100 % de corridas dentro de un pasillo mínimo de 5 metros.

## 20. Conclusiones (0:18)

> En conclusión, el diseño posiciona los sensores dentro de la norma IEC 61724-1, sube pendientes de 16 grados con 89 minutos de autonomía y transmite datos por LoRa.
>
> **[Clic]** Las validaciones estructurales y de control respaldan pasar al prototipo físico.

## 21. Muchas gracias (0:04)

> Muchas gracias. Quedo atento a sus preguntas.

---

## Notas rápidas para revisar antes de exponer

- **Dato en diapositiva 8 (Estructura):** la diapositiva muestra `2,7 kg`, mientras que en el documento final (`504_subsistema_estructura.tex`) el bastidor de perfiles V-Slot pesa `3,56 kg`. Por eso el guion de la diapositiva 8 omite la cifra; si puedes, actualiza `2,7 kg` a `3,56 kg` en el `.pptx`.
- **Títulos repetidos (diapositivas 17, 18 y 19):** las tres se titulan *«Control: Tracción y dirección»*. Opcionalmente puedes titular la 19 como *«Navegación autónoma: Pure Pursuit y EKF»*.
- **Datos clave para preguntas del jurado:**
  - **Masa total:** `28,14 kg` en orden de marcha (sin cableado), dentro del requerimiento 1 actualizado de `30 kg`; para traslado manual se prevé maniobra entre dos técnicos o rampa plegable (R.M. N.° 375-2008-TR).
  - **Evasión de obstáculos y estación base:** fuera del alcance de TFC2; sigue rutas predefinidas por *waypoints* en pasillos transitables y define el protocolo/trama LoRa hacia la estación base externa.
  - **Alcance FEA:** FEA estático en Fusion en los dos mecanismos críticos (elevación y eje de orientación); estructura y tracción/dirección validados con modelos analíticos y matriciales en MATLAB.
