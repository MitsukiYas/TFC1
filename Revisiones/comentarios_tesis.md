# Reviewer comments: thesis draft (`General (2) (1).pdf`)

**Source:** `C:\Users\Mitsuki\Downloads\General (2) (1).pdf` (180 pages)
**Extracted:** 2026-11-28
**Total annotations:** 33 (1 sticky note, 27 highlights with a comment, 5 highlights with no comment)

## How to read this file

- **PDF p.** is the page number in the PDF viewer. **Printed p.** is the number printed on the page itself (PDF p. minus 8 in the main body).
- **Section** is where the annotation sits in the thesis outline.
- **Highlighted text** is exactly what the reviewer marked.
- **Comment** is the reviewer's note, verbatim. The reviewer's keyboard typed **"ç" instead of "ñ"** (*diseço* = *diseño*, *Açadir* = *Añadir*, *seçal* = *señal*). The original spelling is kept, with a corrected reading underneath.
- **Context** is the surrounding paragraph, table row or caption. The highlighted part is in **bold**.

---

## Quick index

| # | PDF p. | Printed p. | Section | Type | Comment (short) |
|---|---|---|---|---|---|
| 1 | 2 | — | Resumen | Highlight | Uniform distribution instead of "flat terrain" |
| 2 | 2 | — | Resumen | Highlight | Add a couple of numbers |
| 3 | 2 | — | Resumen | Highlight | "Validado" → "diseñado"/"presentado" |
| 4 | 2 | — | Resumen | Highlight | Does it have 4-wheel drive? |
| 5 | 2 | — | Resumen | Highlight | Add "for PV sector requirements" |
| 6 | 2 | — | Resumen | Sticky note | General to-do list (8 items) |
| 7 | 6 | — | Índice de figuras | Highlight | Figures without titles |
| 8 | 15 | 7 | 1.3.2 Objetivos específicos | Highlight | Rewrite to reflect what was achieved |
| 9 | 16 | 8 | 1.3.2 Objetivos específicos | Highlight (no comment) | — |
| 10 | 17 | 9 | 1.4 Alcance y limitaciones | Highlight (no comment) | — |
| 11 | 19 | 11 | 1.5.5 Consolidación documental | Highlight | State of the art, theory, requirements and TFC1 work missing |
| 12 | 21 | 13 | 2.x Orientación – Descripción general | Highlight | "Paralelo": shouldn't it be perpendicular? |
| 13 | 25 | 17 | 2.x Orientación – Tabla 2.2 | Highlight | Check Iset against the electronic design |
| 14 | 44 | 36 | 2.x Orientación – Tabla 2.4 | Highlight (no comment) | — |
| 15 | 58 | 50 | 2.3 Elevación – Ec. 2.20 | Highlight | Equation did not export correctly |
| 16 | 84 | 76 | 2.x Tracción – Tabla 2.13 | Highlight | Were h_cm and L_cm ever redefined? |
| 17 | 85 | 77 | 2.x Tracción – Tabla 2.13 | Highlight | Were J_ruedas and T_s,t ever redefined? |
| 18 | 86 | 78 | 2.x Tracción – Suposiciones | Highlight | Note-to-self exported; don't let it happen again |
| 19 | 93 | 85 | 2.x Tracción – Selección de componentes | Highlight | Unnecessary bold |
| 20 | 93 | 85 | 2.x Tracción – Tabla 2.14 | Highlight | Check these citations |
| 21 | 95 | 87 | 2.x Tracción – Tabla 2.15 | Highlight | Check these citations |
| 22 | 99 | 91 | 3.1 Arquitectura eléctrica – Figura 3.1 | Highlight | Update diagram; steppers or servos? differential drive? |
| 23 | 101 | 93 | 3.2 Sensor de orientación (BNO055) | Highlight (no comment) | Raw citation key |
| 24 | 102 | 94 | 3.2 Arreglo de IMUs / traslación de niveles | Highlight | Figure 3.2 has no introduction |
| 25 | 103 | 95 | 3.2.3 Encoder rotativo incremental | Highlight (no comment) | Raw citation key |
| 26 | 103 | 95 | 3.2.3 Encoder rotativo incremental | Highlight (no comment) | Raw citation key |
| 27 | 105 | 97 | 3.2.3 Encoder – Figura 3.3 | Highlight | Figure 3.3 has no description; what is "24_PI"? |
| 28 | 106 | 98 | 3.3 Actuadores – M1 | Highlight | 1.46 A does not match Tabla 2.2 |
| 29 | 106 | 98 | 3.3 Actuadores – M1 | Highlight | Torque should be ~0.08 N·m per Tabla 2.4 |
| 30 | 123 | 115 | 3.4.2 Trama de transmisión – Tabla 3.6 | Highlight | "Celeridad" → "Velocidad de viento" |
| 31 | 123 | 115 | 3.4.2 Trama de transmisión – Tabla 3.6 | Highlight | Fault signal missing from the frame |
| 32 | 127 | 119 | 3.5.3 Selección del microcontrolador | Highlight | "Determinista" is unnecessary |
| 33 | 167 | 159 | 4.3 Variables de control | Highlight | "(Tabla ??)": fix it |

---

## Resumen (PDF p. 2)

The first five comments are all in the abstract. Here is the full paragraph, with the highlighted parts in bold and numbered:

> El continuo despliegue de plantas solares hacia terrenos de topografía compleja genera alta variabilidad espacial de irradiancia, velocidad de viento, humedad y temperatura. Actualmente, la instrumentación basada en estaciones meteorológicas fijas **asume un terreno plano** ⁽¹⁾ y es incapaz de capturar esta diversidad, produciendo una alta incertidumbre en la estimación de la generación y **el rendimiento energético de las instalaciones.** ⁽²⁾ Frente a esta problemática, esta tesis propone el diseño conceptual de un robot autónomo terrestre para medir la variabilidad climática en plantas solares de topografía compleja. Esta solución dinámica reemplaza la necesidad de redes de sensores fijos, midiendo variables climáticas en múltiples puntos de manera focalizada para mejorar la evaluación energética en cumplimiento con la normativa internacional vigente. Aplicando la metodología de diseño mecatrónico VDI 2221, se evaluaron diversas alternativas tecnológicas. El concepto óptimo **validado** ⁽³⁾ es un vehículo robusto con tracción en **sus cuatro ruedas,** ⁽⁴⁾ diseñado para mantener la estabilidad sobre terrenos irregulares. Para garantizar mediciones precisas, el diseño integra mecanismos articulados que elevan y orientan el sensor de irradiancia de manera independiente. La navegación autónoma es gobernada por una unidad de procesamiento central que fusiona los datos del entorno mediante sensores de ubicación y movimiento. Utilizando algoritmos de control de trayectoria, el sistema logra seguir rutas planificadas y evadir obstáculos dinámicamente. Finalmente, la transmisión de los datos recolectados se realiza a través de una red de comunicación inalámbrica de largo alcance hacia el centro de control. En conclusión, el diseño propuesto demuestra ser una solución viable, descentralizada y robusta para las **auditorías energéticas modernas.** ⁽⁵⁾

### 1. "asume un terreno plano"
- **Type:** Highlight with comment
- **Highlighted text:** asume un terreno plano
- **Comment:** *"Asume una distribución uniforme de las variables mencionadas es más adecuado."*
- **Meaning:** Saying fixed stations "assume a uniform distribution of the variables mentioned" is more accurate than saying they "assume flat terrain".

### 2. "el rendimiento energético de las instalaciones."
- **Type:** Highlight with comment
- **Highlighted text:** el rendimiento energético de las instalaciones.
- **Comment:** *"Un par de números como parte de esta sección estaría bien."*
- **Meaning:** Back up the uncertainty claim with a couple of numbers (for example, % error in generation estimates).

### 3. "validado"
- **Type:** Highlight with comment
- **Highlighted text:** validado
- **Comment:** *"Podríamos afirmar que ha sido validado? Creo que diseçado o presentado serían mejores palabras descriptivas."* (diseçado = diseñado)
- **Meaning:** Can you really claim it was validated? "Diseñado" or "presentado" would describe it better.

### 4. "sus cuatro ruedas,"
- **Type:** Highlight with comment
- **Highlighted text:** sus cuatro ruedas,
- **Comment:** *"Tiene tracción en las 4 ruedas?"*
- **Meaning:** Does it actually have four-wheel drive? The traction chapter describes driven rear wheels (one encoder per rear wheel, Ackermann steering at the front), so the abstract may contradict it. See also #22.

### 5. "auditorías energéticas modernas."
- **Type:** Highlight with comment
- **Highlighted text:** auditorías energéticas modernas.
- **Comment:** *"para los requerimientos del sector fotovoltaico."*
- **Meaning:** End the sentence with "…para los requerimientos del sector fotovoltaico" instead of "auditorías energéticas modernas", or add that phrase.

### 6. General sticky note (p. 2)
- **Type:** Sticky note (no highlighted text; placed below the abstract)
- **Comment (verbatim):**
  > Corregir objetivos para que concuerden con resultados obtenidos a la fecha.
  > Açadir estado del arte.
  > Açadir trabajo realizado en TFC1
  > Açadir imagenes faltantes y simulaciones.
  > Açadir planos mecánicos y diagramas de control.
  > Analizar posible impacto ambiental del sistema.
  > Costeo del sistema.
  > Conclusiones y recomendaciones de trabajos futuros.
- **Meaning:** A to-do list for the whole thesis:
  - [ ] Rewrite the objectives to match the results obtained so far
  - [ ] Add the state of the art
  - [ ] Add the work done in TFC1
  - [ ] Add the missing images and simulations
  - [ ] Add mechanical drawings and control diagrams
  - [ ] Analyze the system's possible environmental impact
  - [ ] System costing
  - [ ] Conclusions and recommendations for future work

---

## Índice de figuras (PDF p. 6)

### 7. Untitled figures in the list of figures
- **Type:** Highlight with comment
- **Highlighted text:** the dot leaders and page numbers of entries 3.2 to 3.6 (pp. 95, 97, 98, 103, plus 3.6 on p. 107)
- **Context:**
  > 3.1 Diagrama de bloques representativo de la arquitectura eléctrica. . . . 91
  > **3.2 . . . . . . . . . . 95**
  > **3.3 . . . . . . . . . . 97**
  > **3.4 . . . . . . . . . . 98**
  > **3.5 . . . . . . . . . . 103**
  > **3.6 . . . . . . . . . . 107**
  > 3.7 Topología de red con el robot como nodo terminal. . . . 112
- **Comment:** *"Figuras sin titulo."*
- **Meaning:** Figures 3.2 to 3.6 have empty captions, so they show up in the list with no title. See #24 and #27.

---

## Capítulo 1: Planteamiento

### 8. Objetivos específicos (PDF p. 15 / printed p. 7)
- **Section:** Planteamiento > Propuesta de solución > Objetivos específicos
- **Type:** Highlight with comment
- **Highlighted text:** four whole objectives:
  > **Desarrollar e implementar los algoritmos de control de navegación autónoma, seguimiento de trayectorias predefinidas y evasión de obstáculos en el entorno operativo de la planta solar.**
  >
  > **Diseñar y configurar la infraestructura de comunicación inalámbrica y la interfaz gráfica de telemetría para la supervisión remota y recepción de datos climáticos en tiempo real.**
  >
  > **Construir y validar el prototipo virtual del sistema mecatrónico mediante simulaciones dinámicas y cinemáticas multicuerpo, pruebas en lazo cerrado de control y análisis de tráfico de red.**
  >
  > **Elaborar el proyecto definitivo del sistema mecatrónico, incluyendo la lista exhaustiva de materiales (BOM), el presupuesto detallado de implementación, el análisis de costos y la planificación de los protocolos de mantenimiento preventivo y correctivo.**
- **Comment:** *"Modificar para que contemplen lo que se logró."*
- **Meaning:** Rewrite these objectives so they describe what was actually achieved. This ties to the first item of the sticky note (#6).

### 9. Objetivo de comunicación inalámbrica (PDF p. 16 / printed p. 8)
- **Section:** Planteamiento > Propuesta de solución > Objetivos específicos
- **Type:** Highlight, **no comment**
- **Highlighted text:**
  > **Implementar una infraestructura de comunicación inalámbrica, materializando el esquema tecnológico propuesto, y definir la interfaz de telemetría y control para garantizar que los datos recolectados lleguen al centro de control sin interrupciones y permitiendo la intervención manual remota.**
- **Likely meaning:** Probably the same as #8: this objective should be revised to match what was achieved (for example, "implementar" vs. "diseñar").

### 10. Alcance de telemetría (PDF p. 17 / printed p. 9)
- **Section:** Planteamiento > Alcance y limitaciones
- **Type:** Highlight, **no comment**
- **Highlighted text:** the whole paragraph:
  > **Contempla la implementación de un sistema de telemetría para almacenar y transmitir los datos medidos, habilitando la supervisión y el control remoto. Su desempeño dependerá estrictamente de la cobertura y estabilidad de la red inalámbrica existente en la instalación. El alcance del proyecto se delimita estrictamente al diseño e implementación del robot móvil, o el nodo de la red de transmisión, a establecer el protocolo de red y definir la estructura de la interfaz de telemetría y control, garantizando que el robot sea capaz de interoperar co[n plataformas comerciales o estaciones base preexistentes en la planta fotovoltaica.]**
- **Likely meaning:** Same theme as #8 and #9: check that the scope matches what was done. "Implementación" may be too strong for a design-stage thesis.

### 11. 1.5.5 Consolidación documental y evaluación económica (PDF p. 19 / printed p. 11)
- **Section:** Planteamiento > Metodología de diseño y desarrollo para TFC2 > Consolidación documental y evaluación económica
- **Type:** Highlight with comment
- **Highlighted text:** the heading and its paragraph, which is the end of Chapter 1:
  > **1.5.5. Consolidación documental y evaluación económica**
  > **Se culmina con la integración total de la documentación técnica: Lista de Materiales (BOM), presupuesto total y análisis de costos de implementación, manuales y plan de mantenimiento preventivo/correctivo.**
- **Comment:** *"Falta estado del arte, marco teórico y requerimientos. Falta mucho de lo realizado en TFC1."*
- **Meaning:** Chapter 1 ends here and goes straight into design. The state of the art, theoretical framework (marco teórico) and requirements are missing, along with much of the TFC1 work. Items 2 and 3 of the sticky note (#6) say the same.

---

## Capítulo 2: Diseño mecánico

### 12. Eje de giro "paralelo" (PDF p. 21 / printed p. 13)
- **Section:** Diseño mecánico > Diseño de subsistema de orientación de piranómetro > Descripción general del subsistema
- **Type:** Highlight with comment
- **Context:**
  > El subsistema de orientación, mostrado en la Figura 2.2, ejecuta el giro de alabeo (roll) de la plataforma que porta el piranómetro. El eje de giro es **paralelo** a la dirección de avance del robot; de este modo, cuando el robot circula por el pasillo paralelo a las filas de módulos, el giro de alabeo permite igualar la inclinación del sensor con la del plano de los módulos fotovoltaicos. […]
- **Comment:** *"No es perpendicular?"*
- **Meaning:** Shouldn't the axis be perpendicular? Check the geometry. A roll axis is parallel to the direction of travel by definition, so either justify it more clearly in the text or fix it if the axis really is different.

### 13. Corriente configurada I_set (PDF p. 25 / printed p. 17)
- **Section:** Diseño mecánico > Diseño de subsistema de orientación de piranómetro > Planteamiento inicial y parámetros de diseño
- **Location:** **Tabla 2.2** (Datos de entrada y restricciones del subsistema de orientación), continued, "Actuador" block
- **Type:** Highlight with comment
- **Context (table rows):**
  | Parámetro | Símbolo | Valor | Descripción |
  |---|---|---|---|
  | Factor de seguridad de torque | S | 1,30 | Margen para evitar la pérdida de pasos. |
  | Ángulo de paso y micropasos | – | 1,8°, 1/16 | Configuración del motor y del driver. |
  | **Corriente configurada** | **I_set** | **1,40 A** | **Corriente del driver, 70% de la nominal.** |
- **Comment:** *"Verificar que concuerda con el diseço electrónico."* (diseço = diseño)
- **Meaning:** Check that this value matches the electronic design. It doesn't: Chapter 3 says 1.46 A peak / 1.04 A RMS (see #28).

### 14. Tabla 2.4, design row (PDF p. 44 / printed p. 36)
- **Section:** Diseño mecánico > Diseño de subsistema de orientación de piranómetro > Simulación y validación
- **Location:** **Tabla 2.4** (Sensibilidad de la transmisión al coeficiente de fricción)
- **Type:** Highlight, **no comment**
- **Context (table):**
  | µ | η | Margen de autobloqueo µ/µ_lím | T_motor [N·m] | FS frente a pull-out |
  |---|---|---|---|---|
  | 0,050 | 0,598 | 0,67 (sin autobloqueo) | 0,0463 | 4,28 |
  | 0,075 | 0,497 | 1,00 (límite) | 0,0556 | 3,56 |
  | 0,087 (dinámico) | 0,460 | 1,16 | 0,0601 | 3,29 |
  | 0,100 | 0,425 | 1,33 | 0,0650 | 3,05 |
  | **0,150 (diseño)** | **0,330** | **2,00** | **0,0839** | **2,36** |
  | 0,200 | 0,269 | 2,66 | 0,1029 | 1,92 |
- **Likely meaning:** This is the row the reviewer cites in #29. At the design friction µ = 0.15 the motor torque is **0.0839 N·m**, but Chapter 3 uses 0.0658 N·m.

### 15. Ecuación 2.20 (PDF p. 58 / printed p. 50)
- **Section:** Diseño mecánico > Diseño de subsistema de elevación de piranómetro > Planteamiento cinemático y estático
- **Type:** Highlight with comment
- **Context:** Equation (2.20), which the PDF renders as:
  > T_out(t) = **máx_ϕ ( |M_g(θ(t),ϕ) − M_s(θ(t))|** + |M_v(θ(t))| + T_rod + J·θ̈(t) )   (2.20)

  Just before it: *"…el torque en el eje de salida se calcula sumando los módulos de todos los términos, y se tom[a]…"*
- **Comment:** *"Parece que no se exporto bien."*
- **Meaning:** The equation looks badly exported. The "máx" with ϕ underneath and the absolute-value bars render broken (stray glyphs). Check the LaTeX for `\max_{\phi}` and the `\left| … \right|` delimiters.

### 16. Centro de masa "por redefinir" (PDF p. 84 / printed p. 76)
- **Section:** Diseño mecánico > Diseño de subsistema de tracción y dirección > Planteamiento inicial y parámetros de diseño
- **Location:** **Tabla 2.13** (Parámetros, variables y restricciones del subsistema de tracción y dirección Ackermann), continued
- **Type:** Highlight with comment
- **Context (table rows):**
  | Parámetro o Variable | Símbolo | Valor o Límite | Descripción |
  |---|---|---|---|
  | **Altura del centro de masa** | **h_cm** | **180 mm** | **Elevación del centro de gravedad respecto al suelo (por redefinir).** |
  | **Posición longitudinal del CG** | **L_cm** | **225 mm** | **Ubicación del centro de gravedad medida desde el eje posterior (por redefinir).** |
- **Comment:** *"Se llegó a redefinir?"*
- **Meaning:** Did these values ever get redefined? If so, update them; if not, explain why the placeholders stand.

### 17. Inercia y fricción "por redefinir" (PDF p. 85 / printed p. 77)
- **Section:** same as #16
- **Location:** **Tabla 2.13**, continued
- **Type:** Highlight with comment
- **Context (table rows):**
  | Parámetro o Variable | Símbolo | Valor o Límite | Descripción |
  |---|---|---|---|
  | Inercia del tren de tracción | J_ruedas | **Por redefinir** | **Inercia equivalente de los componentes giratorios de cada rueda posterior.** |
  | **Fricción estática de tracción** | **T_s,t** | **Por redefinir** | Torque de fricción estática del semieje y sus rodamientos. |
  | Inercia de mangueta | J_mang | 1,2×10⁻³ kg·m² | Momento de inercia de la […] |
- **Comment:** *"Se llegó a redefinir?"*
- **Meaning:** Same question as #16: these values are still placeholders.

### 18. Note-to-self left in the document (PDF p. 86 / printed p. 78)
- **Section:** Diseño mecánico > Diseño de subsistema de tracción y dirección > Planteamiento inicial y parámetros de diseño (modeling assumptions)
- **Type:** Highlight with comment
- **Context:**
  > Siguiendo los criterios de modelado descritos por Siegwart en 2004 (Siegwart et al., 2011) y la teoría de terramecánica de Wong (Wong, 2022), se asume lo siguiente:
  > 1. Todos los componentes del bastidor y la estructura principal actúan como un cuerpo rígido indeformable en el plano de movimiento (Gillespie, 1992). **[COMENTARIO: TENER EN CUENTA LO QUE PASARÍA SI NO SE TOMA ESTA SUPOSICIÓN, QUÉ CAMBIARÍA? APRENDE QUÉ PASA PARA PODER RESPONDER.]**
- **Comment:** *"ASEGURARSE DE NO EXPORTAR EN CASOS FUTUROS."*
- **Meaning:** Delete your private note, and make sure notes like this never end up in exported PDFs. Search the source for other `[COMENTARIO` strings. Side note: "Siegwart en 2004" doesn't match the year cited (2011).

### 19. Unnecessary bold (PDF p. 93 / printed p. 85)
- **Section:** Diseño mecánico > Diseño de subsistema de tracción y dirección > Selección de componentes
- **Type:** Highlight with comment
- **Context:**
  > Según el fabricante, el 42PG-775-67 gira a 120 rpm en vacío con menos de 0,7 A y entrega 50 kg·cm (4,90 N·m) a 105 rpm con menos de **6 A (motor_42pg775). Con u**na relación lineal entre corriente y torque a partir de esos dos puntos, en la pendiente de 16° cada motor entrega 3,97 N·m con unos 5,0 A a 108 rpm […]
- **Comment:** *"Innecesario que este en negrita."*
- **Meaning:** This text doesn't need to be bold. In the PDF, the stretch around the citation renders in bold. This is likely the side effect of an undefined citation key, since `\cite` with a missing key prints the key in bold.

### 20. Raw citation keys in Tabla 2.14 (PDF p. 93 / printed p. 85)
- **Section:** same as #19
- **Location:** **Tabla 2.14** (Tabla comparativa de motorreductores de tracción evaluados), "Fuente" row
- **Type:** Highlight with comment
- **Context (table row):**
  | Fuente | **(stepperonline_pb65)** | **(gobilda_5304)** | **(motor_42pg775)** |
- **Comment:** *"Revisar estas partes de acá."*
- **Meaning:** Check these. They are BibTeX keys printed as plain text instead of resolved references, so the entries are missing from the `.bib` file or the keys are misspelled.

### 21. Raw citation keys in Tabla 2.15 (PDF p. 95 / printed p. 87)
- **Section:** same as #19
- **Location:** **Tabla 2.15** (Tabla comparativa de servomotores de dirección evaluados), "Fuente" row
- **Type:** Highlight with comment
- **Context (table row):**
  | Fuente | **(dsservo_rds3225)** | **(savox_sw0231mg)** | **(feetech_fs5115m)** |
- **Comment:** *"REvisar"*
- **Meaning:** Same as #20: unresolved citation keys.

---

## Capítulo 3: Diseño electrónico

### 22. Figura 3.1: block diagram (PDF p. 99 / printed p. 91)
- **Section:** Diseño electrónico > Arquitectura eléctrica del sistema
- **Type:** Highlight with comment
- **Context:**
  > Figura 3.1
  > **Diagrama de bloques representativo de la arquitectura eléctrica.**
  > *(diagram)*
  > Nota. Elaboración propia.
- **Comment:** *"Revisar para que concuerde con los resultados obtenidos en el diseço definitivo. Van a ser motores de paso o servomotores? ES tracción diferencial?"*
- **Meaning:** Update the diagram to match the final design. The reviewer can't tell from it whether the motors are steppers or servos, or whether the robot uses differential drive. The mechanical chapter describes Ackermann steering with servos and DC gear motors for traction, so make the diagram say so. Ties to #4.

### 23. Raw citation key: BNO055 board (PDF p. 101 / printed p. 93)
- **Section:** Diseño electrónico > Módulo de sensores e instrumentación meteorológica > Selección del sensor de orientación absoluta primaria mediante unidad inercial integrada
- **Type:** Highlight, **no comment**
- **Context:**
  > […] Se emplea el sensor montado en la placa de conexión DFRobot Fermion SEN0374, de 19×21 mm, que se alimenta con 3,3 a 5,5 V y cuya interfaz I2C admite niveles de 5 V; sus demás terminales solo admiten 3,3 V y no se utilizan **(dfrobot_sen0374). L**a placa se alimenta desde la línea de 5,0 V, con un cable de 300 mm hasta la placa de control.
- **Likely meaning:** Unresolved citation key (same issue as #20 and #21).

### 24. Figura 3.2 has no introduction (PDF p. 102 / printed p. 94)
- **Section:** Diseño electrónico > Módulo de sensores e instrumentación meteorológica > Arreglo de IMUs y traslación de niveles de voltaje
- **Type:** Highlight with comment
- **Context (end of the paragraph before Figura 3.2):**
  > […] Se adoptan 6,8 kΩ en el tramo de 5,0 V, entre los límites de 1,58 y 9,84 kΩ, y 4,7 kΩ en el de 3,3 V, entre 0,99 y 6,56 kΩ, que mantienen el tiempo de subida por debajo de 1000 ns aun con cables d**e 150 pF/m (864 y 976 ns). Las resistencias pull-up que incluyen las placas de conexión del BNO055, del traslador y de los MPU-6050 no se consideran en este cálculo.**

  On the next page the figure has an empty caption: *"Figura 3.2 ."*
- **Comment:** *"Falta introducción a la FIgura 3.2"*
- **Meaning:** The text never introduces or references Figure 3.2, and its caption is empty (see #7). The same paragraph also contains raw keys `(nxp_um10204)`, `(bosch_bno055; adi_ltc2944; …)`.

### 25 and 26. Raw citation keys: OMRON encoder (PDF p. 103 / printed p. 95)
- **Section:** Diseño electrónico > Módulo de sensores e instrumentación meteorológica > 3.2.3 Adquisición odométrica mediante encoder rotativo incremental
- **Type:** Two highlights, **no comment**
- **Context:**
  > La etapa de salida del encoder es un transistor NPN a colector abierto, que admite hasta 30 V aplicados y 35 mA de corriente de sumidero con una tensión residual máxima de 0,4 V **(omron_e6b2).** ⁽²⁵⁾ Las salidas se polarizan mediante resistencias pull-up de 1 kΩ conectadas a la línea de 5,0 V, con lo que la corriente por canal es de 4,60 mA. El fabricante especifica tiempos de subida y bajada de 1 µs como máximo con salida a 5 V, carga de 1 kΩ y cable de hasta 2 m **(omron_e6b2),** ⁽²⁶⁾ de modo que el cable de cada encoder hasta el microcontrolador no debe superar esa longitud; […]
- **Likely meaning:** Unresolved citation key (same issue as #20).

### 27. Figura 3.3: no caption, no introduction (PDF p. 105 / printed p. 97)
- **Section:** Diseño electrónico > Módulo de sensores e instrumentación meteorológica > 3.2.3 Adquisición odométrica (just before 3.2.4 Monitoreo de temperatura con termistor NTC)
- **Type:** Highlight with comment
- **Highlighted text:** **Figura 3.3** (the caption reads only *"Figura 3.3 ."*)
- **Comment:** *"Falta descripción e introducción en el texto. Que diferencia 24_PI de lo demás?"*
- **Meaning:** The figure has no caption and isn't introduced in the text. The reviewer also asks what sets the block or net labelled **"24_PI"** in the figure apart from the rest. Explain it in the caption or the text.

### 28. Corriente del motor M1 (PDF p. 106 / printed p. 98)
- **Section:** Diseño electrónico > Módulo de actuadores y controladores de potencia > Identificación y especificaciones nominales de los actuadores
- **Type:** Highlight with comment
- **Context:**
  > El actuador M1, destinado al giro de alabeo (roll) de la plataforma del piranómetro, corresponde a un motor paso a paso híbrido bipolar NEMA 17 (modelo 17HS16-2004S1) con dos fases, ángulo de paso de 1,8°, corriente nominal de 2,0 A/fase, […] y torque de retención de 0,45 N·m (StepperOnline, s.f.-b). **Se configura con una corriente de 1,46 A de pico (1,04 A eficaces).** El motor acciona el eje basculante a través de un tornillo sin fin y corona de relación 30 : 1; el torque máximo requerido en el motor es de 0,0658 N·m a una velocidad máxima de 80 rpm.
- **Comment:** *"No concuerda con la tabla 2.2"*
- **Meaning:** This doesn't match Tabla 2.2, which says I_set = 1.40 A (70% of nominal). See #13. Pick one value and use it in both places.

### 29. Torque requerido del motor M1 (PDF p. 106 / printed p. 98)
- **Section:** same as #28
- **Type:** Highlight with comment
- **Context:** same paragraph as #28:
  > […] el torque máximo **requerido en el motor es de 0,0658 N**·m a una velocidad máxima de 80 rpm.
- **Comment:** *"Según tabla 2,4 es más como 0,08 N.m"*
- **Meaning:** Tabla 2.4 gives about 0.08 N·m (0.0839 N·m at the design friction µ = 0.15; see #14). 0.0658 N·m is close to the µ = 0.10 row (0.0650). Align the two chapters.

### 30. "Celeridad del Viento" (PDF p. 123 / printed p. 115)
- **Section:** Diseño electrónico > Módulo de comunicaciones > 3.4.2 Dimensionamiento de la trama de transmisión e integración con plataformas supervisoras
- **Location:** **Tabla 3.6** (Estructura y mapeo de bytes de la trama de telemetría de veintiún bytes)
- **Type:** Highlight with comment
- **Context (table row):**
  | Bytes | Campo | Descripción y Escala | Tipo de Dato |
  |---|---|---|---|
  | 8 al 9 | **Celeridad del Viento** | **Magnitud de viento en décimas de metro por segundo** | Entero sin signo de 16 bits |
- **Comment:** *"Velocidad de viento."*
- **Meaning:** Use the standard term "Velocidad de viento" instead of "Celeridad del viento".

### 31. Tabla 3.6: no fault signal (PDF p. 123 / printed p. 115)
- **Section:** same as #30
- **Type:** Highlight with comment
- **Highlighted text:** **Tabla 3.6: Estructura y mapeo de bytes de la trama de telemetría de veintiún bytes**
- **Context:** full table:
  | Bytes | Campo | Descripción y Escala | Tipo de Dato |
  |---|---|---|---|
  | 0 | Identificador de Nodo | Código numérico único del robot móvil | uint8 |
  | 1 | Contador de Trama | Secuencia consecutiva de paquete emitido | uint8 |
  | 2 al 3 | Irradiancia Solar | Radiación en W/m² | uint16 |
  | 4 al 5 | Temperatura Ambiente | Centésimas de grado | int16 |
  | 6 al 7 | Humedad Relativa | Porcentaje en centésimas | uint16 |
  | 8 al 9 | Celeridad del Viento | Décimas de m/s | uint16 |
  | 10 al 13 | Latitud Geográfica | Escalada a siete decimales | int32 |
  | 14 al 17 | Longitud Geográfica | Escalada a siete decimales | int32 |
  | 18 al 19 | Banderas de Estado | Nivel de batería y alertas de seguridad | uint16 |
  | 20 | Verificación de Carga | Suma de redundancia | uint8 |
- **Comment:** *"Falta alguna seçal de falla."* (seçal = señal)
- **Meaning:** The frame needs some kind of fault signal. Either add a fault field or document which bits of "Banderas de Estado" encode faults.

### 32. "determinista" (PDF p. 127 / printed p. 119)
- **Section:** Diseño electrónico > Sistema de procesamiento y control embebido
- **Type:** Highlight with comment
- **Context (section heading):**
  > 3.5.3. Análisis y selección del microcontrolador **determinista** en tiempo real
- **Comment:** *"De más."*
- **Meaning:** The word is unnecessary; remove it from the heading.

---

## Capítulo 4: Programación y control

### 33. "(Tabla ??)" (PDF p. 167 / printed p. 159)
- **Section:** Programación y control > 4.3 Variables de control
- **Type:** Highlight with comment
- **Context:**
  > La Tabla 4.1 reúne las variables que el robot mide o regula, con el dispositivo que las mide o las acciona, su interfaz con el procesador y la acción asociada. Las variables meteorológicas se consultan cada 1 s por Modbus RTU (Sección 3.5.6), dentro del intervalo de 5 s del requerimiento 7 **(Tabla ??).**
- **Comment:** *"Ordenar"*
- **Meaning:** Fix this. "(Tabla ??)" is a broken `\ref`: the label for the requirements table doesn't exist. The requirements section itself is missing (see #11), so the reference has nothing to point to.

---

## Cross-cutting issues

These patterns show up in several comments, and fixing each one at its source fixes several annotations at once:

1. **Missing content** (#6, #11, #33): state of the art, theoretical framework, requirements, TFC1 work, environmental impact, costing, conclusions.
2. **Objectives and scope vs. actual results** (#3, #8, #9, #10): wording claims more (validated, implemented) than was done.
3. **Inconsistent numbers between chapters** (#13 ↔ #28, #14 ↔ #29, #16, #17): driver current, motor torque and "por redefinir" values.
4. **Drive configuration** (#4, #22): four-wheel drive vs. rear-wheel drive vs. differential drive, and steppers vs. servos.
5. **Broken citations** (#19, #20, #21, #23, #24, #25, #26): keys printed as `(key)`, missing from the `.bib`.
6. **Empty figure captions** (#7, #24, #27): Figures 3.2–3.6.
7. **Export hygiene** (#15, #18, #33): broken equation, `[COMENTARIO…]` note, `??` reference.
8. **Wording** (#1, #2, #5, #30, #32).
