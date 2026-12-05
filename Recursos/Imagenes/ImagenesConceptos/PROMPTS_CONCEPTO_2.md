# Prompts para regenerar las figuras del concepto de solución 2

Figuras a reemplazar en `TFC/cap4/401_conceptos_de_solucion.tex`:

- `B-General.png` → figura `fig:BGeneral` (diseño general de la solución 2)
- `B-Interno.png` → figura `fig:BInterno` (diseño interno de la solución 2)

El concepto 2 ahora describe el diseño final (Capítulos V y VI). Los prompts reproducen el formato de las figuras actuales: dibujo técnico de línea, vista isométrica, fondo blanco y etiquetas en español con líneas guía.

## Recomendaciones de uso

1. Adjunta la figura actual (`B-General.png` o `B-Interno.png`) como **imagen de referencia de estilo** y pide que se conserve el estilo, no el contenido.
2. Los generadores suelen escribir mal el texto. Si las etiquetas salen con errores, genera la imagen **sin etiquetas** (quita el bloque «Etiquetas») y añádelas después en Canva, PowerPoint o Inkscape con la misma tipografía sans-serif.
3. Relación de aspecto: unos 1.9:1 en horizontal (las actuales miden unos 1220 × 640 px).
4. Las partes marcadas como **[confirmar]** no están definidas con exactitud en la tesis; ajústalas a tu ensamble antes de generar.

---

## Bloque de estilo común (pegar al inicio de ambos prompts)

```
Technical line-art illustration, black and white, clean thin black outlines with light
hatching, no color fills except where indicated, pure white background, isometric
three-quarter view from the front-left and slightly above, product-concept style like a
patent or engineering manual drawing. Labels in Spanish, plain sans-serif font, placed in
two columns on the left and right margins, each connected to its part by a thin straight
black leader line. No title, no border, no shadows, no perspective distortion.
```

---

## Prompt 1 — Diseño general (`B-General.png`)

```
[Bloque de estilo común]

Subject: a small four-wheeled autonomous field robot for measuring weather variables in
solar plants, with an open frame (no outer shell).

Chassis: an open rectangular box frame made of 20 x 20 mm aluminum V-slot extrusions,
about 500 mm long, 400 mm wide and 260 mm tall, joined with corner brackets.

Wheels: four identical rubber wheels, 200 mm diameter and 40 mm wide, mounted outside the
frame (track width about 600 mm). The two rear wheels are driven, each by its own geared
DC motor mounted inside the frame. The two front wheels steer: each front wheel hangs from
a small welded steel pivot bracket bolted to the front corner post, with a compact
digital servomotor mounted on top of the pivot (Ackermann steering).

Elevation mechanism: at the rear of the top of the frame, on a low 40 mm base, a
parallelogram linkage of four rectangular aluminum tube arms (two on each side, about
650 mm long) shown raised at about 45 degrees and pointing forward. At its lower rear
pivot, a NEMA 34 stepper motor with a worm-gear reducer box drives one arm; two torsion
springs sit on the lower pivot. At the top of the arms, an inverted-U aluminum plate
carries a short horizontal 20 x 40 mm V-slot beam.

Orientation mechanism: on that beam, a small worm-and-wheel gearbox driven by a NEMA 17
stepper motor tilts a flat square aluminum plate sideways; on the plate sits a dome
pyranometer (irradiance sensor with a glass dome).

Electronics: two grey rectangular plastic enclosures mounted vertically on the left and
right inner sides of the frame, and a smaller grey enclosure lying on the frame floor
(battery). A red mushroom emergency-stop push button on one enclosure, a few small LED
indicators, a short whip antenna (LoRa) and a small GNSS receiver module on top of the
frame. Small round circular connectors for the external weather instruments.

Weather sensors: a small wind sensor and a louvered temperature/humidity radiation shield
on a short mast fixed to the frame [confirmar ubicación].

Etiquetas (Spanish, exact text):
"Sensor de irradiancia", "Mecanismo de tornillo sin fin y corona",
"Motor paso a paso NEMA 17", "Mecanismo de elevación de cuadrilátero articulado",
"Motorreductor de tornillo sin fin", "Sensores meteorológicos", "Antena LoRa",
"Parada de emergencia", "Gabinetes de electrónica", "Bastidor de perfiles V-Slot",
"Servomotor de dirección", "Ruedas delanteras con dirección Ackermann",
"Ruedas posteriores con tracción independiente".
```

---

## Prompt 2 — Diseño interno (`B-Interno.png`)

```
[Bloque de estilo común]

Same robot, same viewpoint and same proportions as the general view (attach the generated
general view as reference). Ghosted cutaway style: the frame, wheels, elevation arms,
orientation platform and pyranometer are drawn in faint light-grey thin lines, as if
transparent. The enclosures are drawn transparent so their contents are visible.

Highlighted internal components (drawn in normal black lines with color accents):
- Inside the right enclosure: a credit-card-size single board computer (green PCB), a
  small microcontroller board (green PCB), a microSD card module, two stepper motor
  drivers (black boxes with heat-sink fins) and two small H-bridge motor driver boards.
- Inside the left enclosure: a power PCB (green) with voltage regulators, a fuse, a relay,
  terminal blocks and an aluminum heat sink.
- Inside the floor enclosure: a rectangular Li-ion battery pack (blue cells) with a small
  battery management board (green PCB) on top.
- The LoRa transmission module at the base of the antenna and the GNSS receiver module.
- Small inertial sensor boards: one on the tilting platform shaft and one on a lower arm.
- The two rear geared DC motors with their encoders.
- Power cables in red and black and signal cables in thin grey lines connecting the
  battery, the power board, the controllers, the motors and the sensors.

Etiquetas (Spanish, exact text):
"Single Board Computer", "Microcontrolador", "Módulo de memoria microSD",
"Módulo transmisión", "Receptor GNSS", "Unidad inercial",
"Drivers de motores paso a paso", "Controladores de puente H",
"Placa de potencia y reguladores de voltaje", "Battery Management System",
"Batería Li-Ion", "Motorreductores con encoder".
```

---

## Revisión antes de reemplazar las figuras

- Que las ruedas delanteras tengan servomotor sobre el pivote y que las posteriores no lo tengan.
- Que el mecanismo de elevación sea un paralelogramo (brazos paralelos) y no una tijera.
- Que no aparezcan pantallas, cámaras ni carcasa exterior de chapa.
- Al reemplazar los archivos, quitar el `% PENDIENTE` junto a `\label{fig:BGeneral}` en `401_conceptos_de_solucion.tex`.
