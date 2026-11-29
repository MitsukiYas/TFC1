# Balance de masa del robot (2026-11-23)

Fuentes: `memoria_05_masas_cg.m` (estructura, tracción y dirección) y `SubsistemaElevacion/memoria_12_masa.m` (elevación, orientación y base de 40 mm).
Origen de cada valor: **Ficha** = catálogo o ficha del fabricante · **Modelo** = volumen nominal de los planos o del sólido × densidad · **Usuario** = dato del usuario · **ESTIMADO** = valor supuesto sin desglose · **PENDIENTE** = aún sin definir.

## 1. Resumen

| Grupo | Masa [kg] | % del total real |
|---|---|---|
| Elevación, orientación y base de 40 mm | 11.32 | 40.3 % |
| Bastidor, uniones y soportes de gabinetes | 4.13 | 14.7 % |
| Electrónica y energía (2 gabinetes + batería) | 4.90 | 17.5 % |
| Tracción trasera (sin ruedas) | 2.98 | 10.6 % |
| Dirección delantera (sin ruedas) | 1.74 | 6.2 % |
| Ruedas (4) | 3.00 | 10.7 % |
| **Total real en orden de marcha** (sin carcasa ni cableado) | **28.07** | 100 % |
| Margen para carcasa y cableado | 0.93 | — |
| **Masa de diseño** | **29.00** | — |

Del total real, **2.16 kg son estimados** (contenido de los dos gabinetes y herrajes del bastidor) y **0.93 kg quedan para lo pendiente** (carcasa y cableado).

## 2. Detalle por componente

### 2.1 Elevación, orientación y base (11.32 kg)

| Componente | Cant. | Masa [kg] | Origen |
|---|---|---|---|
| Subsistema de orientación | 1 | 1.890 | Modelo (502) |
| Acoplador en U (5052-H32) | 1 | 0.174 | Modelo |
| Herrajes del acoplador | 1 | 0.358 | Modelo |
| Brazos (tubo 650 mm) | 4 | 1.492 | Masa lineal 0.574 kg/m |
| Travesaño, cartelas, varilla, piezas en L y su tornillería | — | 0.414 | Modelo |
| Pasadores, chumaceras KFL08, perillas, separador, casquillo, varilla de anclaje | — | 0.523 | Modelo y catálogo |
| Resortes de torsión | 2 | 0.208 | Ficha |
| Motorreductor NMRVS40 + motor 34HS31 | 1 | 4.640 | Modelo |
| Eje escalonado, chavetas y brida | — | 0.292 | Modelo |
| Postes, travesaño y placas de la base del mecanismo | — | 0.747 | Modelo |
| Escuadras y tornillería de la base y del reductor | — | 0.136 | Modelo / ESTIMADO (M6) |
| Base de 40 mm (2 × 2040 × 340 + 2 × 2020 × 50) | 1 | 0.450 | Usuario |

### 2.2 Bastidor, uniones y soportes de gabinetes (4.13 kg)

| Componente | Cant. | Masa [kg] | Origen |
|---|---|---|---|
| Perfil V-slot 2020 (6.32 m × 0.429 kg/m) | — | 2.711 | Ficha Alux |
| Placas de unión en L externas (40 g) | 8 | 0.320 | Ficha |
| Soportes de gabinetes y placa de batería | — | 0.450 | Modelo |
| Escuadras interiores, tornillería y tuercas en T | — | 0.650 | **ESTIMADO** |

### 2.3 Electrónica y energía (4.90 kg)

| Componente | Cant. | Masa [kg] | Origen |
|---|---|---|---|
| Gabinete Ensto Cubo S `SPCP182510G` (vacío) | 2 | 1.490 | Ficha Ensto |
| Contenido de cada gabinete de electrónica | 2 | 1.510 | **ESTIMADO** (0.755 kg c/u) |
| Batería 7S3P | 1 | 1.560 | Capítulo 6 |
| Gabinete Ensto Cubo D `DABP122009G` | 1 | 0.344 | Ficha Ensto |

### 2.4 Tracción trasera (2.98 kg, sin ruedas)

| Componente | Cant. | Masa [kg] | Origen |
|---|---|---|---|
| Motorreductor 42PG-775-67 con encoder | 2 | 1.600 | Usuario (la ficha no publica la masa) |
| Soportes monolíticos de rodamientos y soportes de motor | — | 0.824 | Modelo |
| Semiejes, acoples flexibles (30 g), bridas y 4 × SKF 6001 | — | 0.552 | Modelo + fichas |

### 2.5 Dirección delantera (1.74 kg, sin ruedas)

| Componente | Cant. | Masa [kg] | Origen |
|---|---|---|---|
| Servomotor RDS3225 | 2 | 0.120 | Ficha |
| Soportes de pivote F2 (390 g) | 2 | 0.776 | Modelo |
| Manguetas K1 (209 g) | 2 | 0.418 | Modelo |
| Ejes del pivote, bujes DP4, chaveta, topes y tornillería | 2 | 0.304 | Modelo |
| Cubos-brida K6 y 4 × NTN 6800 | — | 0.118 | Modelo + ficha |

### 2.6 Ruedas (3.00 kg)

| Componente | Cant. | Masa [kg] | Origen |
|---|---|---|---|
| Rueda Ø200 × 40, núcleo 10 mm | 4 | 3.000 | Usuario (0.75 kg c/u; ficha pendiente) |

## 3. Lo que falta definir

| Elemento | Situación | Presupuesto disponible |
|---|---|---|
| Carcasa de chapa 5052-H32 | **PENDIENTE**: sin geometría ni masa | Comparte los 0.93 kg con el cableado |
| Cableado (potencia, motores, servos, sensores) | **PENDIENTE** | Comparte los 0.93 kg con la carcasa |
| Contenido de los gabinetes de electrónica | **ESTIMADO** en 0.755 kg c/u; falta sumar las masas de las fichas del capítulo 6 (driver, convertidores, placas, borneras, disipadores) | 1.510 kg en total |
| Escuadras, tornillería y tuercas en T del bastidor | **ESTIMADO** en 0.65 kg; falta contar el BOM (53 escuadras, 106 + 54 + 10 tornillos M5, 170 tuercas en T, M4 y M6) con su masa unitaria | 0.650 kg |
| Masa del motorreductor de tracción | Dato del usuario (0.8 kg); el fabricante no la publica | — |
| Masa de la rueda | Dato del usuario (0.75 kg); falta la ficha de la rueda | — |
| Protecciones contra polvo de motores y servos | **PENDIENTE**: no incluidas | Sin presupuesto: entrarían en los 0.93 kg |

Cómo usar el presupuesto: si la carcasa, el cableado y las protecciones suman más de **0.93 kg**, o si el contenido real de los gabinetes y los herrajes supera lo estimado, la masa real pasa de 29.0 kg y hay que rehacer las verificaciones (el arranque del motor está a FS 1.02 frente al límite de 8 A, y su torque crece con la masa).
