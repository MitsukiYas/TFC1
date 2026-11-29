# Guion de la presentación TFC2 (≈ 6 min)

Guion para [Presentacion_TFC2.pptx](Presentacion_TFC2.pptx). El .pptx no lleva notas: todo lo que se dice está aquí.

- Ritmo de referencia: unas 135 palabras por minuto. El guion suma unas 830 palabras, alrededor de 6:00.
- **[Clic]** marca dónde avanzar la animación. Cada clic muestra un grupo completo (flechas, imágenes o cifras).
- Todas las diapositivas entran con un fundido.

---

## 1. Portada (0:05)

> Buenos días. Les presento el diseño de un robot autónomo que mide la variabilidad climática en plantas solares construidas sobre terrenos irregulares.

## 2. Una planta solar, muchos climas (0:30)

> Las plantas solares se construyen cada vez más sobre terrenos irregulares, como esta en Yura, Arequipa. En estos terrenos, el clima cambia dentro de la misma planta.
>
> **[Clic: cifras]** La radiación solar puede variar hasta 20 % de un día a otro entre dos puntos de la planta, y más de 40 % hora a hora. La temperatura de los paneles puede cambiar entre 6 y 7 grados.
>
> **[Clic: gráfica de García]** Esto lo midió García en plantas de gran tamaño.

## 3. Hoy se mide en pocos puntos fijos (0:30)

> Hoy, estas variables se miden con estaciones fijas, que suponen un terreno plano. Además, son caras: pueden llegar al 1,6 % del presupuesto de la planta.
>
> **[Clic: marcadores rojos]** Unas pocas estaciones no representan todo un terreno como este.
>
> **[Clic: recorrido]** Por eso propongo un robot que recorra la planta y mida en muchos puntos.

## 4. Lo que existe hoy (0:25)

> **[Clic]** Existen estaciones portátiles, pero se mueven a mano. **[Clic]** Hay robots de inspección, pero no posicionan el sensor. **[Clic]** Y hay soportes que orientan el sensor, pero están fijos. Ninguna solución hace las dos cosas a la vez como lo pide la norma IEC 61724-1.

## 5. Qué debe cumplir el robot (0:25)

> **[Clic]** En la parte mecánica, el robot debe llevar el sensor a 1,30 metros de altura, subir pendientes de 16 grados y operar al menos una hora. **[Clic]** En la parte de datos y seguridad, debe enviar datos a 200 metros y detenerse en menos de una décima de segundo.

## 6. Cómo se eligió la solución (0:25)

> Seguí la metodología VDI 2221 para el concepto y la VDI 2206 para el diseño por áreas y el prototipo virtual.
>
> **[Clic: gráfica]** Comparé tres conceptos. **[Clic: círculo rojo]** La solución 2 es la de mejor equilibrio entre lo técnico y lo económico. **[Clic: vista interna]** Esta es su vista interna, del semestre pasado.

## 7. Del concepto al diseño: cuatro partes (0:20)

> Este es el diseño de detalle. **[Clic]** Para colocar el sensor, tiene una elevación y una orientación. **[Clic]** Para moverse, tiene una estructura, tracción trasera y dirección delantera.

## 8. Elevación (0:35)

> **[Clic: flechas]** La elevación es un mecanismo de brazos paralelos. Como los brazos se mantienen paralelos, la plataforma del sensor sube sin inclinarse. Lo mueve un motor con reductor desde la base.
>
> **[Clic: posición alta]** En su posición más alta, lleva el sensor a 1,30 metros.
>
> **[Clic]** Dos resortes cargan parte del peso, lo que reduce el esfuerzo del motor en un 21 %.

## 9. Orientación (0:30)

> **[Clic: flechas]** La orientación inclina el sensor para que quede paralelo a los paneles. Un motor la mueve a través de un tornillo sinfín.
>
> **[Clic: corte]** Este tornillo no puede girar al revés: una vez en posición, el sensor se queda quieto sin gastar energía.
>
> **[Clic]** Así se cumple la tolerancia de medio grado que exige la norma.

## 10. Estructura, tracción y dirección (0:30)

> La estructura es un bastidor de perfiles de aluminio que pesa solo 2,7 kilos.
>
> **[Clic]** Atrás, cada rueda tiene su propio motor. El peso de la rueda lo carga un eje con rodamientos, no el motor.
>
> **[Clic]** Adelante, cada rueda gira con su propio servomotor, y el robot puede girar en un radio de 90 centímetros.

## 11. Electrónica: sentir, decidir, mover (0:30)

> **[Clic]** El robot siente su posición con GNSS, su inclinación y rumbo, el giro de las ruedas y el estado de la batería. **[Clic]** Una computadora principal decide la ruta y un microcontrolador manda a todos los motores. **[Clic]** La parada de emergencia corta la energía directamente, sin pasar por ningún procesador, en menos de una décima de segundo.

## 12. Energía y comunicación (0:25)

> **[Clic]** La batería da unos 89 minutos, frente a los 60 exigidos. **[Clic]** La energía se distribuye y protege en una placa de potencia diseñada para el robot. **[Clic]** Los datos viajan por LoRa, con alcance de sobra para los 200 metros exigidos.

## 13. Control y simulación (0:35)

> El robot sigue una ruta guardada. Un seguidor de trayectoria calcula el ángulo de las ruedas delanteras, y cada rueda trasera controla su velocidad.
>
> **[Clic]** Lo simulé en Simulink. **[Clic: recuadro]** Al arrancar en una pendiente de 16 grados, cada motor usa 6,5 amperios, por debajo de su límite de 8. **[Clic]** Al subir el sensor, **[Clic: recuadro]** la altura queda con menos de un milímetro de error.

## 14. Conclusiones (0:20)

> **[Clic]** En conclusión: el robot coloca el sensor dentro de las tolerancias de la norma, se mueve por pendientes de 16 grados con 89 minutos de autonomía y envía sus datos con margen de sobra. **[Clic]** El siguiente paso es el prototipo físico.

## 15. Gracias (0:05)

> Muchas gracias. Quedo atento a sus preguntas.

---

## Imágenes pendientes en el .pptx (recuadros rojos «IMAGEN PENDIENTE»)

| Diapositiva | Qué imagen poner | Indicaciones |
|---|---|---|
| 10 (centro) | Render del conjunto de tracción trasera | Vista lateral en corte, rueda a la izquierda y motor a la derecha, fondo negro como los demás renders. Las flechas «Rueda», «Eje y rodamientos» y «Motor» apuntan a puntos aproximados: muévelas cuando pongas la imagen. |
| 10 (derecha) | Render del pivote de dirección delantero | Vista frontal, servo arriba, mangueta al centro y rueda abajo, fondo negro. Lo mismo con las flechas «Servomotor», «Mangueta» y «Rueda». |
| 12 | Placa de potencia | Captura desde KiCad (`Electronica/TFCEnergyBoard`), en vista 2D del ruteo o en vista 3D. |

Para reemplazar un recuadro: borra el rectángulo y su texto, inserta la imagen en el mismo lugar y, en el Panel de animación, vuelve a darle el efecto de entrada en el mismo clic que las flechas.

## Otros datos por completar en el .pptx
- Portada: «Asesor: [nombre del asesor]».

## Temas que conviene no prometer en voz alta
- **Evasión de obstáculos:** no hay sensor de obstáculos en el cap. 6.
- **Interfaz de usuario:** la sección 705 está vacía.
- **Masa:** el robot pesa 29 kg y el requerimiento 1 pide menos de 20 kg. Ten la respuesta lista si el jurado pregunta.
