# Comentarios del revisor: borrador de tesis (`General (2) (1).pdf`)

**Fuente:** `C:\Users\Mitsuki\Downloads\General (2) (1).pdf` (180 páginas)
**Fecha de extracción:** 28/11/2026
**Total de anotaciones:** 33 (1 nota adhesiva, 27 resaltados con comentario, 5 resaltados sin comentario)

## Cómo leer este archivo

- **Pág. PDF** es el número de página en el visor de PDF. **Pág. impresa** es el número impreso en la propia página (en el cuerpo del documento, pág. PDF menos 8).
- **Sección** indica dónde se ubica la anotación dentro de la estructura de la tesis.
- **Texto resaltado** es exactamente lo que marcó el revisor.
- **Comentario** es la nota del revisor, textual. El teclado del revisor escribió **"ç" en lugar de "ñ"** (*diseço* = *diseño*, *Açadir* = *Añadir*, *seçal* = *señal*). Se conserva la ortografía original y se indica la lectura corregida.
- **Contexto** es el párrafo, la fila de tabla o el título que rodea la anotación. La parte resaltada aparece en **negrita**.

---

## Índice rápido

| # | Pág. PDF | Pág. impresa | Sección | Tipo | Comentario (resumen) |
|---|---|---|---|---|---|
| 1 | 2 | — | Resumen | Resaltado | Distribución uniforme en lugar de "terreno plano" |
| 2 | 2 | — | Resumen | Resaltado | Añadir un par de cifras |
| 3 | 2 | — | Resumen | Resaltado | "Validado" → "diseñado"/"presentado" |
| 4 | 2 | — | Resumen | Resaltado | ¿Tiene tracción en las 4 ruedas? |
| 5 | 2 | — | Resumen | Resaltado | Añadir "para los requerimientos del sector fotovoltaico" |
| 6 | 2 | — | Resumen | Nota adhesiva | Lista general de pendientes (8 puntos) |
| 7 | 6 | — | Índice de figuras | Resaltado | Figuras sin título |
| 8 | 15 | 7 | 1.3.2 Objetivos específicos | Resaltado | Reformular según lo logrado |
| 9 | 16 | 8 | 1.3.2 Objetivos específicos | Resaltado (sin comentario) | — |
| 10 | 17 | 9 | 1.4 Alcance y limitaciones | Resaltado (sin comentario) | — |
| 11 | 19 | 11 | 1.5.5 Consolidación documental | Resaltado | Faltan estado del arte, marco teórico, requerimientos y trabajo del TFC1 |
| 12 | 21 | 13 | 2.x Orientación – Descripción general | Resaltado | "Paralelo": ¿no es perpendicular? |
| 13 | 25 | 17 | 2.x Orientación – Tabla 2.2 | Resaltado | Verificar I_set con el diseño electrónico |
| 14 | 44 | 36 | 2.x Orientación – Tabla 2.4 | Resaltado (sin comentario) | — |
| 15 | 58 | 50 | 2.3 Elevación – Ec. 2.20 | Resaltado | La ecuación no se exportó bien |
| 16 | 84 | 76 | 2.x Tracción – Tabla 2.13 | Resaltado | ¿Se redefinieron h_cm y L_cm? |
| 17 | 85 | 77 | 2.x Tracción – Tabla 2.13 | Resaltado | ¿Se redefinieron J_ruedas y T_s,t? |
| 18 | 86 | 78 | 2.x Tracción – Suposiciones | Resaltado | Nota personal exportada; evitarlo en el futuro |
| 19 | 93 | 85 | 2.x Tracción – Selección de componentes | Resaltado | Negrita innecesaria |
| 20 | 93 | 85 | 2.x Tracción – Tabla 2.14 | Resaltado | Revisar estas citas |
| 21 | 95 | 87 | 2.x Tracción – Tabla 2.15 | Resaltado | Revisar estas citas |
| 22 | 99 | 91 | 3.1 Arquitectura eléctrica – Figura 3.1 | Resaltado | Actualizar diagrama; ¿motores paso a paso o servos? ¿tracción diferencial? |
| 23 | 101 | 93 | 3.2 Sensor de orientación (BNO055) | Resaltado (sin comentario) | Clave de cita sin resolver |
| 24 | 102 | 94 | 3.2 Arreglo de IMUs / traslación de niveles | Resaltado | Falta introducción a la Figura 3.2 |
| 25 | 103 | 95 | 3.2.3 Encoder rotativo incremental | Resaltado (sin comentario) | Clave de cita sin resolver |
| 26 | 103 | 95 | 3.2.3 Encoder rotativo incremental | Resaltado (sin comentario) | Clave de cita sin resolver |
| 27 | 105 | 97 | 3.2.3 Encoder – Figura 3.3 | Resaltado | Figura 3.3 sin descripción; ¿qué es "24_PI"? |
| 28 | 106 | 98 | 3.3 Actuadores – M1 | Resaltado | 1,46 A no concuerda con la Tabla 2.2 |
| 29 | 106 | 98 | 3.3 Actuadores – M1 | Resaltado | El torque debería ser ~0,08 N·m según la Tabla 2.4 |
| 30 | 123 | 115 | 3.4.2 Trama de transmisión – Tabla 3.6 | Resaltado | "Celeridad" → "Velocidad de viento" |
| 31 | 123 | 115 | 3.4.2 Trama de transmisión – Tabla 3.6 | Resaltado | Falta una señal de falla en la trama |
| 32 | 127 | 119 | 3.5.3 Selección del microcontrolador | Resaltado | "Determinista" sobra |
| 33 | 167 | 159 | 4.3 Variables de control | Resaltado | "(Tabla ??)": ordenar |

---

## Resumen (pág. PDF 2)

Los primeros cinco comentarios están en el resumen. Este es el párrafo completo, con las partes resaltadas en negrita y numeradas:

> El continuo despliegue de plantas solares hacia terrenos de topografía compleja genera alta variabilidad espacial de irradiancia, velocidad de viento, humedad y temperatura. Actualmente, la instrumentación basada en estaciones meteorológicas fijas **asume un terreno plano** ⁽¹⁾ y es incapaz de capturar esta diversidad, produciendo una alta incertidumbre en la estimación de la generación y **el rendimiento energético de las instalaciones.** ⁽²⁾ Frente a esta problemática, esta tesis propone el diseño conceptual de un robot autónomo terrestre para medir la variabilidad climática en plantas solares de topografía compleja. Esta solución dinámica reemplaza la necesidad de redes de sensores fijos, midiendo variables climáticas en múltiples puntos de manera focalizada para mejorar la evaluación energética en cumplimiento con la normativa internacional vigente. Aplicando la metodología de diseño mecatrónico VDI 2221, se evaluaron diversas alternativas tecnológicas. El concepto óptimo **validado** ⁽³⁾ es un vehículo robusto con tracción en **sus cuatro ruedas,** ⁽⁴⁾ diseñado para mantener la estabilidad sobre terrenos irregulares. Para garantizar mediciones precisas, el diseño integra mecanismos articulados que elevan y orientan el sensor de irradiancia de manera independiente. La navegación autónoma es gobernada por una unidad de procesamiento central que fusiona los datos del entorno mediante sensores de ubicación y movimiento. Utilizando algoritmos de control de trayectoria, el sistema logra seguir rutas planificadas y evadir obstáculos dinámicamente. Finalmente, la transmisión de los datos recolectados se realiza a través de una red de comunicación inalámbrica de largo alcance hacia el centro de control. En conclusión, el diseño propuesto demuestra ser una solución viable, descentralizada y robusta para las **auditorías energéticas modernas.** ⁽⁵⁾

### 1. "asume un terreno plano"
- **Tipo:** Resaltado con comentario
- **Texto resaltado:** asume un terreno plano
- **Comentario:** *"Asume una distribución uniforme de las variables mencionadas es más adecuado."*
- **Interpretación:** Es más preciso decir que las estaciones fijas "asumen una distribución uniforme de las variables mencionadas" que decir que "asumen un terreno plano".

### 2. "el rendimiento energético de las instalaciones."
- **Tipo:** Resaltado con comentario
- **Texto resaltado:** el rendimiento energético de las instalaciones.
- **Comentario:** *"Un par de números como parte de esta sección estaría bien."*
- **Interpretación:** Respaldar la afirmación sobre la incertidumbre con un par de cifras (por ejemplo, el % de error en la estimación de la generación).

### 3. "validado"
- **Tipo:** Resaltado con comentario
- **Texto resaltado:** validado
- **Comentario:** *"Podríamos afirmar que ha sido validado? Creo que diseçado o presentado serían mejores palabras descriptivas."* (diseçado = diseñado)
- **Interpretación:** ¿Realmente se puede afirmar que fue validado? "Diseñado" o "presentado" lo describirían mejor.

### 4. "sus cuatro ruedas,"
- **Tipo:** Resaltado con comentario
- **Texto resaltado:** sus cuatro ruedas,
- **Comentario:** *"Tiene tracción en las 4 ruedas?"*
- **Interpretación:** ¿Tiene realmente tracción en las cuatro ruedas? El capítulo de tracción describe ruedas motrices traseras (un encoder por rueda trasera, dirección Ackermann adelante), por lo que el resumen podría contradecirlo. Ver también el #22.

### 5. "auditorías energéticas modernas."
- **Tipo:** Resaltado con comentario
- **Texto resaltado:** auditorías energéticas modernas.
- **Comentario:** *"para los requerimientos del sector fotovoltaico."*
- **Interpretación:** Terminar la oración con "…para los requerimientos del sector fotovoltaico" en lugar de "auditorías energéticas modernas", o añadir esa frase.

### 6. Nota adhesiva general (pág. 2)
- **Tipo:** Nota adhesiva (sin texto resaltado; ubicada debajo del resumen)
- **Comentario (textual):**
  > Corregir objetivos para que concuerden con resultados obtenidos a la fecha.
  > Açadir estado del arte.
  > Açadir trabajo realizado en TFC1
  > Açadir imagenes faltantes y simulaciones.
  > Açadir planos mecánicos y diagramas de control.
  > Analizar posible impacto ambiental del sistema.
  > Costeo del sistema.
  > Conclusiones y recomendaciones de trabajos futuros.
- **Interpretación:** Lista de pendientes para toda la tesis:
  - [ ] Corregir los objetivos para que concuerden con los resultados obtenidos a la fecha
  - [ ] Añadir el estado del arte
  - [ ] Añadir el trabajo realizado en el TFC1
  - [ ] Añadir las imágenes faltantes y las simulaciones
  - [ ] Añadir planos mecánicos y diagramas de control
  - [ ] Analizar el posible impacto ambiental del sistema
  - [ ] Costeo del sistema
  - [ ] Conclusiones y recomendaciones de trabajos futuros

---

## Índice de figuras (pág. PDF 6)

### 7. Figuras sin título en el índice de figuras
- **Tipo:** Resaltado con comentario
- **Texto resaltado:** los puntos guía y números de página de las entradas 3.2 a 3.6 (págs. 95, 97, 98, 103 y la 3.6 en la pág. 107)
- **Contexto:**
  > 3.1 Diagrama de bloques representativo de la arquitectura eléctrica. . . . 91
  > **3.2 . . . . . . . . . . 95**
  > **3.3 . . . . . . . . . . 97**
  > **3.4 . . . . . . . . . . 98**
  > **3.5 . . . . . . . . . . 103**
  > **3.6 . . . . . . . . . . 107**
  > 3.7 Topología de red con el robot como nodo terminal. . . . 112
- **Comentario:** *"Figuras sin titulo."*
- **Interpretación:** Las Figuras 3.2 a 3.6 tienen el título vacío, por lo que aparecen en el índice sin nombre. Ver el #24 y el #27.

---

## Capítulo 1: Planteamiento

### 8. Objetivos específicos (pág. PDF 15 / pág. impresa 7)
- **Sección:** Planteamiento > Propuesta de solución > Objetivos específicos
- **Tipo:** Resaltado con comentario
- **Texto resaltado:** cuatro objetivos completos:
  > **Desarrollar e implementar los algoritmos de control de navegación autónoma, seguimiento de trayectorias predefinidas y evasión de obstáculos en el entorno operativo de la planta solar.**
  >
  > **Diseñar y configurar la infraestructura de comunicación inalámbrica y la interfaz gráfica de telemetría para la supervisión remota y recepción de datos climáticos en tiempo real.**
  >
  > **Construir y validar el prototipo virtual del sistema mecatrónico mediante simulaciones dinámicas y cinemáticas multicuerpo, pruebas en lazo cerrado de control y análisis de tráfico de red.**
  >
  > **Elaborar el proyecto definitivo del sistema mecatrónico, incluyendo la lista exhaustiva de materiales (BOM), el presupuesto detallado de implementación, el análisis de costos y la planificación de los protocolos de mantenimiento preventivo y correctivo.**
- **Comentario:** *"Modificar para que contemplen lo que se logró."*
- **Interpretación:** Reformular estos objetivos para que describan lo que realmente se logró. Se relaciona con el primer punto de la nota adhesiva (#6).

### 9. Objetivo de comunicación inalámbrica (pág. PDF 16 / pág. impresa 8)
- **Sección:** Planteamiento > Propuesta de solución > Objetivos específicos
- **Tipo:** Resaltado, **sin comentario**
- **Texto resaltado:**
  > **Implementar una infraestructura de comunicación inalámbrica, materializando el esquema tecnológico propuesto, y definir la interfaz de telemetría y control para garantizar que los datos recolectados lleguen al centro de control sin interrupciones y permitiendo la intervención manual remota.**
- **Interpretación probable:** Probablemente lo mismo que el #8: revisar este objetivo para que concuerde con lo logrado (por ejemplo, "implementar" frente a "diseñar").

### 10. Alcance de la telemetría (pág. PDF 17 / pág. impresa 9)
- **Sección:** Planteamiento > Alcance y limitaciones
- **Tipo:** Resaltado, **sin comentario**
- **Texto resaltado:** el párrafo completo:
  > **Contempla la implementación de un sistema de telemetría para almacenar y transmitir los datos medidos, habilitando la supervisión y el control remoto. Su desempeño dependerá estrictamente de la cobertura y estabilidad de la red inalámbrica existente en la instalación. El alcance del proyecto se delimita estrictamente al diseño e implementación del robot móvil, o el nodo de la red de transmisión, a establecer el protocolo de red y definir la estructura de la interfaz de telemetría y control, garantizando que el robot sea capaz de interoperar co[n plataformas comerciales o estaciones base preexistentes en la planta fotovoltaica.]**
- **Interpretación probable:** Mismo tema que el #8 y el #9: verificar que el alcance concuerde con lo realizado. "Implementación" puede ser demasiado fuerte para una tesis en etapa de diseño.

### 11. 1.5.5 Consolidación documental y evaluación económica (pág. PDF 19 / pág. impresa 11)
- **Sección:** Planteamiento > Metodología de diseño y desarrollo para TFC2 > Consolidación documental y evaluación económica
- **Tipo:** Resaltado con comentario
- **Texto resaltado:** el título y su párrafo, que cierran el Capítulo 1:
  > **1.5.5. Consolidación documental y evaluación económica**
  > **Se culmina con la integración total de la documentación técnica: Lista de Materiales (BOM), presupuesto total y análisis de costos de implementación, manuales y plan de mantenimiento preventivo/correctivo.**
- **Comentario:** *"Falta estado del arte, marco teórico y requerimientos. Falta mucho de lo realizado en TFC1."*
- **Interpretación:** El Capítulo 1 termina aquí y pasa directamente al diseño. Faltan el estado del arte, el marco teórico y los requerimientos, además de gran parte del trabajo del TFC1. Los puntos 2 y 3 de la nota adhesiva (#6) dicen lo mismo.

---

## Capítulo 2: Diseño mecánico

### 12. Eje de giro "paralelo" (pág. PDF 21 / pág. impresa 13)
- **Sección:** Diseño mecánico > Diseño de subsistema de orientación de piranómetro > Descripción general del subsistema
- **Tipo:** Resaltado con comentario
- **Contexto:**
  > El subsistema de orientación, mostrado en la Figura 2.2, ejecuta el giro de alabeo (roll) de la plataforma que porta el piranómetro. El eje de giro es **paralelo** a la dirección de avance del robot; de este modo, cuando el robot circula por el pasillo paralelo a las filas de módulos, el giro de alabeo permite igualar la inclinación del sensor con la del plano de los módulos fotovoltaicos. […]
- **Comentario:** *"No es perpendicular?"*
- **Interpretación:** ¿No debería ser perpendicular? Revisar la geometría. Por definición, un eje de alabeo es paralelo a la dirección de avance, así que conviene justificarlo con más claridad en el texto o corregirlo si el eje en realidad es otro.

### 13. Corriente configurada I_set (pág. PDF 25 / pág. impresa 17)
- **Sección:** Diseño mecánico > Diseño de subsistema de orientación de piranómetro > Planteamiento inicial y parámetros de diseño
- **Ubicación:** **Tabla 2.2** (Datos de entrada y restricciones del subsistema de orientación), continuación, bloque "Actuador"
- **Tipo:** Resaltado con comentario
- **Contexto (filas de la tabla):**
  | Parámetro | Símbolo | Valor | Descripción |
  |---|---|---|---|
  | Factor de seguridad de torque | S | 1,30 | Margen para evitar la pérdida de pasos. |
  | Ángulo de paso y micropasos | – | 1,8°, 1/16 | Configuración del motor y del driver. |
  | **Corriente configurada** | **I_set** | **1,40 A** | **Corriente del driver, 70% de la nominal.** |
- **Comentario:** *"Verificar que concuerda con el diseço electrónico."* (diseço = diseño)
- **Interpretación:** Verificar que este valor coincida con el diseño electrónico. No coincide: el Capítulo 3 indica 1,46 A de pico / 1,04 A eficaces (ver el #28).

### 14. Tabla 2.4, fila de diseño (pág. PDF 44 / pág. impresa 36)
- **Sección:** Diseño mecánico > Diseño de subsistema de orientación de piranómetro > Simulación y validación
- **Ubicación:** **Tabla 2.4** (Sensibilidad de la transmisión al coeficiente de fricción)
- **Tipo:** Resaltado, **sin comentario**
- **Contexto (tabla):**
  | µ | η | Margen de autobloqueo µ/µ_lím | T_motor [N·m] | FS frente a pull-out |
  |---|---|---|---|---|
  | 0,050 | 0,598 | 0,67 (sin autobloqueo) | 0,0463 | 4,28 |
  | 0,075 | 0,497 | 1,00 (límite) | 0,0556 | 3,56 |
  | 0,087 (dinámico) | 0,460 | 1,16 | 0,0601 | 3,29 |
  | 0,100 | 0,425 | 1,33 | 0,0650 | 3,05 |
  | **0,150 (diseño)** | **0,330** | **2,00** | **0,0839** | **2,36** |
  | 0,200 | 0,269 | 2,66 | 0,1029 | 1,92 |
- **Interpretación probable:** Es la fila que cita el revisor en el #29. Con la fricción de diseño µ = 0,15, el torque del motor es **0,0839 N·m**, pero el Capítulo 3 usa 0,0658 N·m.

### 15. Ecuación 2.20 (pág. PDF 58 / pág. impresa 50)
- **Sección:** Diseño mecánico > Diseño de subsistema de elevación de piranómetro > Planteamiento cinemático y estático
- **Tipo:** Resaltado con comentario
- **Contexto:** Ecuación (2.20), que el PDF muestra así:
  > T_out(t) = **máx_ϕ ( |M_g(θ(t),ϕ) − M_s(θ(t))|** + |M_v(θ(t))| + T_rod + J·θ̈(t) )   (2.20)

  Justo antes: *"…el torque en el eje de salida se calcula sumando los módulos de todos los términos, y se tom[a]…"*
- **Comentario:** *"Parece que no se exporto bien."*
- **Interpretación:** La ecuación se ve mal exportada. El "máx" con ϕ debajo y las barras de valor absoluto se muestran rotos (con glifos sueltos). Revisar en el LaTeX el `\max_{\phi}` y los delimitadores `\left| … \right|`.

### 16. Centro de masa "por redefinir" (pág. PDF 84 / pág. impresa 76)
- **Sección:** Diseño mecánico > Diseño de subsistema de tracción y dirección > Planteamiento inicial y parámetros de diseño
- **Ubicación:** **Tabla 2.13** (Parámetros, variables y restricciones del subsistema de tracción y dirección Ackermann), continuación
- **Tipo:** Resaltado con comentario
- **Contexto (filas de la tabla):**
  | Parámetro o Variable | Símbolo | Valor o Límite | Descripción |
  |---|---|---|---|
  | **Altura del centro de masa** | **h_cm** | **180 mm** | **Elevación del centro de gravedad respecto al suelo (por redefinir).** |
  | **Posición longitudinal del CG** | **L_cm** | **225 mm** | **Ubicación del centro de gravedad medida desde el eje posterior (por redefinir).** |
- **Comentario:** *"Se llegó a redefinir?"*
- **Interpretación:** ¿Se llegaron a redefinir estos valores? Si es así, actualizarlos; si no, explicar por qué se mantienen como valores provisionales.

### 17. Inercia y fricción "por redefinir" (pág. PDF 85 / pág. impresa 77)
- **Sección:** igual que el #16
- **Ubicación:** **Tabla 2.13**, continuación
- **Tipo:** Resaltado con comentario
- **Contexto (filas de la tabla):**
  | Parámetro o Variable | Símbolo | Valor o Límite | Descripción |
  |---|---|---|---|
  | Inercia del tren de tracción | J_ruedas | **Por redefinir** | **Inercia equivalente de los componentes giratorios de cada rueda posterior.** |
  | **Fricción estática de tracción** | **T_s,t** | **Por redefinir** | Torque de fricción estática del semieje y sus rodamientos. |
  | Inercia de mangueta | J_mang | 1,2×10⁻³ kg·m² | Momento de inercia de la […] |
- **Comentario:** *"Se llegó a redefinir?"*
- **Interpretación:** Misma pregunta que el #16: estos valores siguen siendo provisionales.

### 18. Nota personal dejada en el documento (pág. PDF 86 / pág. impresa 78)
- **Sección:** Diseño mecánico > Diseño de subsistema de tracción y dirección > Planteamiento inicial y parámetros de diseño (suposiciones de modelado)
- **Tipo:** Resaltado con comentario
- **Contexto:**
  > Siguiendo los criterios de modelado descritos por Siegwart en 2004 (Siegwart et al., 2011) y la teoría de terramecánica de Wong (Wong, 2022), se asume lo siguiente:
  > 1. Todos los componentes del bastidor y la estructura principal actúan como un cuerpo rígido indeformable en el plano de movimiento (Gillespie, 1992). **[COMENTARIO: TENER EN CUENTA LO QUE PASARÍA SI NO SE TOMA ESTA SUPOSICIÓN, QUÉ CAMBIARÍA? APRENDE QUÉ PASA PARA PODER RESPONDER.]**
- **Comentario:** *"ASEGURARSE DE NO EXPORTAR EN CASOS FUTUROS."*
- **Interpretación:** Eliminar la nota personal y asegurarse de que este tipo de notas no aparezcan en los PDF exportados. Buscar en el código fuente otras cadenas `[COMENTARIO`. Observación adicional: "Siegwart en 2004" no coincide con el año citado (2011).

### 19. Negrita innecesaria (pág. PDF 93 / pág. impresa 85)
- **Sección:** Diseño mecánico > Diseño de subsistema de tracción y dirección > Selección de componentes
- **Tipo:** Resaltado con comentario
- **Contexto:**
  > Según el fabricante, el 42PG-775-67 gira a 120 rpm en vacío con menos de 0,7 A y entrega 50 kg·cm (4,90 N·m) a 105 rpm con menos de **6 A (motor_42pg775). Con u**na relación lineal entre corriente y torque a partir de esos dos puntos, en la pendiente de 16° cada motor entrega 3,97 N·m con unos 5,0 A a 108 rpm […]
- **Comentario:** *"Innecesario que este en negrita."*
- **Interpretación:** Este texto no necesita estar en negrita. En el PDF, el tramo alrededor de la cita aparece en negrita. Probablemente es un efecto secundario de una clave de cita no definida, ya que `\cite` con una clave inexistente imprime la clave en negrita.

### 20. Claves de cita sin resolver en la Tabla 2.14 (pág. PDF 93 / pág. impresa 85)
- **Sección:** igual que el #19
- **Ubicación:** **Tabla 2.14** (Tabla comparativa de motorreductores de tracción evaluados), fila "Fuente"
- **Tipo:** Resaltado con comentario
- **Contexto (fila de la tabla):**
  | Fuente | **(stepperonline_pb65)** | **(gobilda_5304)** | **(motor_42pg775)** |
- **Comentario:** *"Revisar estas partes de acá."*
- **Interpretación:** Revisar estas citas. Son claves de BibTeX impresas como texto plano en lugar de referencias resueltas, así que las entradas faltan en el archivo `.bib` o las claves están mal escritas.

### 21. Claves de cita sin resolver en la Tabla 2.15 (pág. PDF 95 / pág. impresa 87)
- **Sección:** igual que el #19
- **Ubicación:** **Tabla 2.15** (Tabla comparativa de servomotores de dirección evaluados), fila "Fuente"
- **Tipo:** Resaltado con comentario
- **Contexto (fila de la tabla):**
  | Fuente | **(dsservo_rds3225)** | **(savox_sw0231mg)** | **(feetech_fs5115m)** |
- **Comentario:** *"REvisar"*
- **Interpretación:** Igual que el #20: claves de cita sin resolver.

---

## Capítulo 3: Diseño electrónico

### 22. Figura 3.1: diagrama de bloques (pág. PDF 99 / pág. impresa 91)
- **Sección:** Diseño electrónico > Arquitectura eléctrica del sistema
- **Tipo:** Resaltado con comentario
- **Contexto:**
  > Figura 3.1
  > **Diagrama de bloques representativo de la arquitectura eléctrica.**
  > *(diagrama)*
  > Nota. Elaboración propia.
- **Comentario:** *"Revisar para que concuerde con los resultados obtenidos en el diseço definitivo. Van a ser motores de paso o servomotores? ES tracción diferencial?"*
- **Interpretación:** Actualizar el diagrama para que concuerde con el diseño definitivo. Con el diagrama, el revisor no puede saber si los motores son paso a paso o servos, ni si el robot usa tracción diferencial. El capítulo mecánico describe dirección Ackermann con servos y motorreductores de CC para la tracción, así que el diagrama debe reflejarlo. Se relaciona con el #4.

### 23. Clave de cita sin resolver: placa del BNO055 (pág. PDF 101 / pág. impresa 93)
- **Sección:** Diseño electrónico > Módulo de sensores e instrumentación meteorológica > Selección del sensor de orientación absoluta primaria mediante unidad inercial integrada
- **Tipo:** Resaltado, **sin comentario**
- **Contexto:**
  > […] Se emplea el sensor montado en la placa de conexión DFRobot Fermion SEN0374, de 19×21 mm, que se alimenta con 3,3 a 5,5 V y cuya interfaz I2C admite niveles de 5 V; sus demás terminales solo admiten 3,3 V y no se utilizan **(dfrobot_sen0374). L**a placa se alimenta desde la línea de 5,0 V, con un cable de 300 mm hasta la placa de control.
- **Interpretación probable:** Clave de cita sin resolver (mismo problema que el #20 y el #21).

### 24. Falta introducción a la Figura 3.2 (pág. PDF 102 / pág. impresa 94)
- **Sección:** Diseño electrónico > Módulo de sensores e instrumentación meteorológica > Arreglo de IMUs y traslación de niveles de voltaje
- **Tipo:** Resaltado con comentario
- **Contexto (final del párrafo anterior a la Figura 3.2):**
  > […] Se adoptan 6,8 kΩ en el tramo de 5,0 V, entre los límites de 1,58 y 9,84 kΩ, y 4,7 kΩ en el de 3,3 V, entre 0,99 y 6,56 kΩ, que mantienen el tiempo de subida por debajo de 1000 ns aun con cables d**e 150 pF/m (864 y 976 ns). Las resistencias pull-up que incluyen las placas de conexión del BNO055, del traslador y de los MPU-6050 no se consideran en este cálculo.**

  En la página siguiente, la figura tiene el título vacío: *"Figura 3.2 ."*
- **Comentario:** *"Falta introducción a la FIgura 3.2"*
- **Interpretación:** El texto nunca introduce ni menciona la Figura 3.2, y su título está vacío (ver el #7). El mismo párrafo contiene también claves sin resolver: `(nxp_um10204)`, `(bosch_bno055; adi_ltc2944; …)`.

### 25 y 26. Claves de cita sin resolver: encoder OMRON (pág. PDF 103 / pág. impresa 95)
- **Sección:** Diseño electrónico > Módulo de sensores e instrumentación meteorológica > 3.2.3 Adquisición odométrica mediante encoder rotativo incremental
- **Tipo:** Dos resaltados, **sin comentario**
- **Contexto:**
  > La etapa de salida del encoder es un transistor NPN a colector abierto, que admite hasta 30 V aplicados y 35 mA de corriente de sumidero con una tensión residual máxima de 0,4 V **(omron_e6b2).** ⁽²⁵⁾ Las salidas se polarizan mediante resistencias pull-up de 1 kΩ conectadas a la línea de 5,0 V, con lo que la corriente por canal es de 4,60 mA. El fabricante especifica tiempos de subida y bajada de 1 µs como máximo con salida a 5 V, carga de 1 kΩ y cable de hasta 2 m **(omron_e6b2),** ⁽²⁶⁾ de modo que el cable de cada encoder hasta el microcontrolador no debe superar esa longitud; […]
- **Interpretación probable:** Clave de cita sin resolver (mismo problema que el #20).

### 27. Figura 3.3: sin título ni introducción (pág. PDF 105 / pág. impresa 97)
- **Sección:** Diseño electrónico > Módulo de sensores e instrumentación meteorológica > 3.2.3 Adquisición odométrica (justo antes de 3.2.4 Monitoreo de temperatura con termistor NTC)
- **Tipo:** Resaltado con comentario
- **Texto resaltado:** **Figura 3.3** (el título dice solo *"Figura 3.3 ."*)
- **Comentario:** *"Falta descripción e introducción en el texto. Que diferencia 24_PI de lo demás?"*
- **Interpretación:** La figura no tiene título y no se introduce en el texto. El revisor pregunta además qué distingue al bloque o red etiquetado **"24_PI"** en la figura del resto. Explicarlo en el título o en el texto.

### 28. Corriente del motor M1 (pág. PDF 106 / pág. impresa 98)
- **Sección:** Diseño electrónico > Módulo de actuadores y controladores de potencia > Identificación y especificaciones nominales de los actuadores
- **Tipo:** Resaltado con comentario
- **Contexto:**
  > El actuador M1, destinado al giro de alabeo (roll) de la plataforma del piranómetro, corresponde a un motor paso a paso híbrido bipolar NEMA 17 (modelo 17HS16-2004S1) con dos fases, ángulo de paso de 1,8°, corriente nominal de 2,0 A/fase, […] y torque de retención de 0,45 N·m (StepperOnline, s.f.-b). **Se configura con una corriente de 1,46 A de pico (1,04 A eficaces).** El motor acciona el eje basculante a través de un tornillo sin fin y corona de relación 30 : 1; el torque máximo requerido en el motor es de 0,0658 N·m a una velocidad máxima de 80 rpm.
- **Comentario:** *"No concuerda con la tabla 2.2"*
- **Interpretación:** No coincide con la Tabla 2.2, que indica I_set = 1,40 A (70% de la nominal). Ver el #13. Elegir un único valor y usarlo en ambos lugares.

### 29. Torque requerido del motor M1 (pág. PDF 106 / pág. impresa 98)
- **Sección:** igual que el #28
- **Tipo:** Resaltado con comentario
- **Contexto:** mismo párrafo que el #28:
  > […] el torque máximo **requerido en el motor es de 0,0658 N**·m a una velocidad máxima de 80 rpm.
- **Comentario:** *"Según tabla 2,4 es más como 0,08 N.m"*
- **Interpretación:** La Tabla 2.4 da unos 0,08 N·m (0,0839 N·m con la fricción de diseño µ = 0,15; ver el #14). El valor 0,0658 N·m se acerca a la fila de µ = 0,10 (0,0650). Hacer coincidir ambos capítulos.

### 30. "Celeridad del Viento" (pág. PDF 123 / pág. impresa 115)
- **Sección:** Diseño electrónico > Módulo de comunicaciones > 3.4.2 Dimensionamiento de la trama de transmisión e integración con plataformas supervisoras
- **Ubicación:** **Tabla 3.6** (Estructura y mapeo de bytes de la trama de telemetría de veintiún bytes)
- **Tipo:** Resaltado con comentario
- **Contexto (fila de la tabla):**
  | Bytes | Campo | Descripción y Escala | Tipo de Dato |
  |---|---|---|---|
  | 8 al 9 | **Celeridad del Viento** | **Magnitud de viento en décimas de metro por segundo** | Entero sin signo de 16 bits |
- **Comentario:** *"Velocidad de viento."*
- **Interpretación:** Usar el término habitual "Velocidad de viento" en lugar de "Celeridad del viento".

### 31. Tabla 3.6: falta una señal de falla (pág. PDF 123 / pág. impresa 115)
- **Sección:** igual que el #30
- **Tipo:** Resaltado con comentario
- **Texto resaltado:** **Tabla 3.6: Estructura y mapeo de bytes de la trama de telemetría de veintiún bytes**
- **Contexto:** tabla completa:
  | Bytes | Campo | Descripción y Escala | Tipo de Dato |
  |---|---|---|---|
  | 0 | Identificador de Nodo | Código numérico único del robot móvil | Entero sin signo de 8 bits |
  | 1 | Contador de Trama | Secuencia consecutiva de paquete emitido | Entero sin signo de 8 bits |
  | 2 al 3 | Irradiancia Solar | Radiación en W/m² | Entero sin signo de 16 bits |
  | 4 al 5 | Temperatura Ambiente | Centésimas de grado | Entero con signo de 16 bits |
  | 6 al 7 | Humedad Relativa | Porcentaje en centésimas | Entero sin signo de 16 bits |
  | 8 al 9 | Celeridad del Viento | Décimas de m/s | Entero sin signo de 16 bits |
  | 10 al 13 | Latitud Geográfica | Escalada a siete decimales | Entero con signo de 32 bits |
  | 14 al 17 | Longitud Geográfica | Escalada a siete decimales | Entero con signo de 32 bits |
  | 18 al 19 | Banderas de Estado | Nivel de batería y alertas de seguridad | Entero sin signo de 16 bits |
  | 20 | Verificación de Carga | Suma de redundancia | Entero sin signo de 8 bits |
- **Comentario:** *"Falta alguna seçal de falla."* (seçal = señal)
- **Interpretación:** La trama necesita algún tipo de señal de falla. Añadir un campo de fallas o documentar qué bits de "Banderas de Estado" codifican las fallas.

### 32. "determinista" (pág. PDF 127 / pág. impresa 119)
- **Sección:** Diseño electrónico > Sistema de procesamiento y control embebido
- **Tipo:** Resaltado con comentario
- **Contexto (título de la sección):**
  > 3.5.3. Análisis y selección del microcontrolador **determinista** en tiempo real
- **Comentario:** *"De más."*
- **Interpretación:** La palabra sobra; quitarla del título.

---

## Capítulo 4: Programación y control

### 33. "(Tabla ??)" (pág. PDF 167 / pág. impresa 159)
- **Sección:** Programación y control > 4.3 Variables de control
- **Tipo:** Resaltado con comentario
- **Contexto:**
  > La Tabla 4.1 reúne las variables que el robot mide o regula, con el dispositivo que las mide o las acciona, su interfaz con el procesador y la acción asociada. Las variables meteorológicas se consultan cada 1 s por Modbus RTU (Sección 3.5.6), dentro del intervalo de 5 s del requerimiento 7 **(Tabla ??).**
- **Comentario:** *"Ordenar"*
- **Interpretación:** Corregirlo. "(Tabla ??)" es un `\ref` roto: la etiqueta de la tabla de requerimientos no existe. La propia sección de requerimientos falta (ver el #11), así que la referencia no tiene a dónde apuntar.

---

## Problemas transversales

Estos patrones aparecen en varios comentarios; corregir cada uno en su origen resuelve varias anotaciones a la vez:

1. **Contenido faltante** (#6, #11, #33): estado del arte, marco teórico, requerimientos, trabajo del TFC1, impacto ambiental, costeo, conclusiones.
2. **Objetivos y alcance frente a los resultados reales** (#3, #8, #9, #10): la redacción afirma más (validado, implementado) de lo que se hizo.
3. **Cifras inconsistentes entre capítulos** (#13 ↔ #28, #14 ↔ #29, #16, #17): corriente del driver, torque del motor y valores "por redefinir".
4. **Configuración de tracción** (#4, #22): tracción en las cuatro ruedas frente a tracción trasera o diferencial, y motores paso a paso frente a servos.
5. **Citas rotas** (#19, #20, #21, #23, #24, #25, #26): claves impresas como `(clave)`, ausentes en el `.bib`.
6. **Títulos de figura vacíos** (#7, #24, #27): Figuras 3.2 a 3.6.
7. **Limpieza de la exportación** (#15, #18, #33): ecuación rota, nota `[COMENTARIO…]`, referencia `??`.
8. **Redacción** (#1, #2, #5, #30, #32).

## Observaciones adicionales (no marcadas por el revisor)

- El párrafo cercano a la Figura 3.2 contiene más claves de cita sin resolver que el revisor no marcó: `nxp_um10204`, `bosch_bno055` y `adi_ltc2944`.
- En la pág. PDF 86, el texto dice "Siegwart en 2004", pero la cita tiene fecha de 2011.
