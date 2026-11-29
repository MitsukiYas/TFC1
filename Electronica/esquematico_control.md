# Esquemático de la placa de control — definición

Actualizado: 2026-11-27, para el proyecto `Electronica/TFCControlBoard`. Fuente: `TFC/cap6/602`, `604`, `605` y `607` (Tablas `tab:pines_mega`, `tab:pines_rpi` y `tab:conexiones_control`).
Lo marcado **[fuera del texto]** no está en el `.tex`: es una propuesta por confirmar.

La placa de control es una **placa perforada** (607): solo da los nodos de conexión entre módulos comerciales y unos pocos componentes discretos. El esquemático sirve para fijar las redes, los conectores y la lista de materiales; no se diseña un circuito impreso.

## 1. Hojas jerárquicas

| Hoja | Archivo | Página | Contenido |
|---|---|---|---|
| Raíz | `TFCControlBoard.kicad_sch` | 1 | Mega 2560 Pro, entrada de 5.0 V (J01), conector de señales desde la placa de potencia (J02), regulador LM1084-3.3 y los bloques de las tres hojas |
| Módulo sensores | `modulo_sensores.kicad_sch` (ya existe) | 2 | Bus I²C (pull-up, traslador de nivel), BNO055, dos MPU-6050, dos encoders, termistor |
| Módulo actuadores | `modulo_actuadores.kicad_sch` (ya existe) | 3 | Dos drivers DM542 y dos controladores de tracción Pololu H2 |
| Módulo comunicaciones | `modulo_comunicaciones.kicad_sch` (por crear) | 4 | Raspberry Pi 4, transceptor LoRa E220 y receptor GNSS |

Numeración de designadores **[fuera del texto]**, como en la placa de potencia: la centena indica la hoja (0 raíz, 1 sensores, 2 actuadores, 3 comunicaciones).

Los servomotores no tienen hoja: sus señales (terminales 44 y 45 del Mega) van directo al conector J02 de la raíz, porque sus conectores están en la placa de potencia (607).

## 2. Símbolos de KiCad

- **Arduino Mega 2560 Pro:** KiCad 10 no lo trae (solo UNO, Leonardo y Nano en `MCU_Module`). Hacer un símbolo propio en la biblioteca `TESIS`, como el LTC2944, con los terminales que usa la Tabla `tab:pines_mega` nombrados por su número de Arduino y numerados por su posición en las tiras (punto 2b).

## 2b. Terminales del Mega 2560 Pro (`handsontec_mega2560pro`, dimensiones y diagrama de pines)

La placa tiene dos tiras dobles a lo largo de sus lados de 54 mm, además del bloque D48–D53 y del ICSP, que no se usan:

- **Tira inferior, 2 × 21** (el lado de VIN y del conector USB a la izquierda). Fila interior: VIN, GND, 5V, 3V3, AREF, RX, D2, D4, …, D30. Fila del borde: VIN, GND, 5V, 3V3, RST, TX, D3, D5, …, D31.
- **Tira superior, 2 × 16**. Fila del borde: A0, A2, …, A14, D32, D34, …, D46. Fila interior: A1, A3, …, A15, D33, D35, …, D47.

Numeración propuesta [fuera del texto]: prefijo B (inferior) o T (superior); columna k desde la izquierda; impar = fila interior (2k − 1), par = fila del borde (2k). Terminales usados:

| Terminal del Mega | Número | Red |
|---|---|---|
| GND | B3, B4 | `GND` |
| 5V | B5, B6 | `+5V` |
| D2, D3 | B13, B14 | `ENC_L_A`, `ENC_L_B` |
| D5 | B16 | `M2_PUL` |
| D6, D7 | B17, B18 | `M5_PWMA`, `M5_PWMB` |
| D8, D9 | B19, B20 | `M6_PWMA`, `M6_PWMB` |
| D11 | B22 | `M1_PUL` |
| D18, D19 | B29, B30 | `ENC_R_A`, `ENC_R_B` |
| D20, D21 | B31, B32 | `SDA`, `SCL` |
| D22, D23 | B33, B34 | `M1_DIR`, `M1_ENA` |
| D24, D25 | B35, B36 | `M2_DIR`, `M2_ENA` |
| D28, D29 | B39, B40 | `M5_FLT`, `M6_FLT` |
| D30, D31 | B41, B42 | `SLP`, `ALCC` |
| A0 | T2 | `NTC` |
| A1, A2 | T1, T4 | `M5_CS`, `M6_CS` |
| D44, D45 | T30, T29 | `PWM_M3`, `PWM_M4` |

Las dos filas de cada tira van en tiras hembra de 2.54 mm; basta con soldar las columnas usadas, pero conviene montar las tiras completas para que el Mega quede firme.
- **Regulador:** `Regulator_Linear:LM1084-3.3`.
- **Termistor:** `Device:Thermistor_NTC`.
- **Módulos comerciales** (BNO055, GY-521, traslador, E220, GPS-15210, DM542, Pololu): como conectores `Connector_Generic:Conn_01xNN`, con el valor indicando el módulo. El traslador puede ser un símbolo propio en `TESIS` (12 terminales: LV, HV, dos GND, LV1–LV4, HV1–HV4).
- **Raspberry Pi:** `Connector_Generic:Conn_02x20_Odd_Even` (numeración física del conector de 40 terminales).
- **Bornera de 5.0 V:** `Connector:Screw_Terminal_01x02`.
- **Pasivos:** `Device:R`, `Device:C`, `Device:C_Polarized` (tantalio); `Device:D_Schottky`.
- **Alimentación:** `power:+5V`, `power:+3V3`, `power:GND` (globales en las cuatro hojas).

## 3. Familias de conectores [fuera del texto]

La placa perforada tiene paso de 2.54 mm. Propuesta, por confirmar:

| Uso | Familia | Motivo |
|---|---|---|
| Entrada de 5.0 V | Bornera de tornillo de paso 5.08 mm | Lleva hasta 3.44 A (607); 5.08 mm = dos pasos de la placa (una bornera de 3.5 mm no encaja en la rejilla) |
| Señales desde la placa de potencia | JST XH de 6 vías (2.50 mm) | El 607 ya lo fija; su paso entra en la rejilla de 2.54 mm |
| Sensores, encoders, drivers, controladores, LoRa, GNSS | JST XH, polarizados | El 607 pide conectores polarizados |
| Mega 2560 Pro y traslador | Tiras hembra de 2.54 mm | El 607: el Mega se monta sobre conectores hembra para poder retirarlo |
| Raspberry Pi | Cabezal 2×20 + cable plano, o cables individuales | Ver punto abierto 3 |

Los encoders traen un conector PH2.0, de paso 2.0 mm, que no encaja en la rejilla: en la placa va un JST XH de 4 vías, y el cable lleva PH2.0 en el lado del motor.

## 4. Redes entre hojas

Etiquetas jerárquicas entre la raíz (donde está el Mega) y cada hoja. Los nombres son una propuesta [fuera del texto].

| Red | Terminal del Mega | Hoja |
|---|---|---|
| `SDA`, `SCL` | 20, 21 | Sensores (y J02 de la raíz) |
| `ALCC` | 31 | Sensores (pull-up) y J02 |
| `ENC_L_A`, `ENC_L_B` | 2, 3 | Sensores |
| `ENC_R_A`, `ENC_R_B` | 18, 19 | Sensores |
| `NTC` | A0 | Sensores |
| `M1_PUL`, `M1_DIR`, `M1_ENA` | 11, 22, 23 | Actuadores |
| `M2_PUL`, `M2_DIR`, `M2_ENA` | 5, 24, 25 | Actuadores |
| `M5_PWMA`, `M5_PWMB` | 6, 7 | Actuadores |
| `M6_PWMA`, `M6_PWMB` | 8, 9 | Actuadores |
| `M5_CS`, `M6_CS` | A1, A2 | Actuadores |
| `M5_FLT`, `M6_FLT` | 28, 29 | Actuadores |
| `SLP` | 30 | Actuadores (común a los dos controladores) |
| `PWM_M3`, `PWM_M4` | 44, 45 | Raíz (J02), sin hoja |

La hoja de comunicaciones no tiene redes con el Mega: el Mega se comunica con la Raspberry Pi por USB (605), y la LoRa y el GNSS van a la Raspberry Pi. Solo recibe `+5V`, `+3V3` y `GND`.

## 5. Raíz

| Ref. | Símbolo | Elemento | Valor / modelo | Terminal → red |
|---|---|---|---|---|
| U01 | `TESIS:Arduino_Mega_2560_Pro` (propio) | Microcontrolador | Mega 2560 Pro, sobre tiras hembra | 5V → `+5V`; GND → `GND`; resto según el punto 4 |
| J01 | `Connector:Screw_Terminal_01x02` | Entrada de 5.0 V desde la placa de potencia | ≥ 3.44 A | 1 → `+5V`; 2 → `GND` |
| J02 | `Connector_Generic:Conn_01x06` | Señales desde la placa de potencia | JST XH 6 vías | 1 → `GND`; 2 → `PWM_M4`; 3 → `PWM_M3`; 4 → `SCL`; 5 → `SDA`; 6 → `ALCC` (mismo orden que J01 de la placa de potencia) |
| U02 | `Regulator_Linear:LM1084-3.3` | Regulador de 3.3 V | LM1084-3.3, TO-220 | IN → `+5V`; OUT → `+3V3`; GND → `GND` |
| C01 | `Device:C` (o `C_Polarized`) | Entrada del LM1084 | 10 µF (606) | `+5V` — `GND` |
| C02 | `Device:C_Polarized` | Salida del LM1084 | 10 µF tantalio (606) | `+3V3` — `GND` |
| D01 | `Device:D_Schottky` | Diodo entre salida y entrada | 1N5817, DO-41 (punto 5b) | ánodo → `+3V3`; cátodo → `+5V` |

## 5b. Especificaciones del diodo D01 [fuera del texto]

El diodo está polarizado en inverso en operación normal y solo conduce si la entrada del LM1084 cae por debajo de la salida. Entonces descarga los condensadores de la línea de 3.3 V a través de él y no del regulador (606, `ti_lm1084`).

| Parámetro | Requisito | De dónde sale |
|---|---|---|
| Tipo | Schottky, de inserción (placa perforada) | 606; caída menor que la del diodo interno del regulador |
| Tensión inversa | ≥ 5.2 V (con margen, cualquier diodo de 20 V o más) | Con la salida en cortocircuito queda sometido a la entrada máxima, 5.14 V; en operación, a la diferencia entrada-salida, de hasta 1.9 V |
| Caída directa | ≤ 0.5 V con unos cientos de mA | Debe conducir antes que el diodo interno (unión de silicio, ~0.7 V) |
| Corriente de pico no repetitiva | ≥ 5 A | Descarga de los ~15 µF de la línea de 3.3 V (10 µF de tantalio más el desacoplo de los módulos) a través de la resistencia serie del tantalio; la energía es de unos 80 µJ |
| Corriente media | ≥ 0.1 A basta | No conduce en operación normal |
| Fuga inversa | ≪ 29 mA (la carga del GNSS) con 1.9 V y 50 °C, por ejemplo < 1 mA | La fuga entra a la línea de 3.3 V, que el LM1084 no puede absorber |

Modelo elegido por el usuario (2026-11-27): **1N5817** (Diodes Inc., DS23001 Rev. 10-2, `diodes_1n5817`): DO-41, 20 V, 1 A medio, 25 A de pico no repetitivo (8.3 ms), caída máxima de 0.45 V con 1 A, fuga máxima de 1 mA con 20 V y 25 °C y de 10 mA con 20 V y 100 °C. Cumple todos los requisitos; la fuga con 1.9 V y 50 °C no está especificada, pero queda por debajo de la cota de 10 mA (con 20 V y 100 °C), que a su vez es menor que la carga de la línea.

## 6. Módulo sensores

| Ref. | Símbolo | Elemento | Valor / modelo | Terminal → red |
|---|---|---|---|---|
| R101, R102 | `Device:R` | Pull-up del tramo de 5.0 V | 6.8 kΩ (602) | `SDA` — `+5V`; `SCL` — `+5V` |
| R103 | `Device:R` | Pull-up de ALCC | 10 kΩ (605) | `ALCC` — `+5V` |
| U101 | Traslador (propio o `Conn_02x06`) | Traslador de nivel de 4 canales | Módulo de MOSFET (602) | HV → `+5V`; LV → `+3V3`; GND → `GND`; HV1 → `SDA`; HV2 → `SCL`; LV1 → `SDA_3V3`; LV2 → `SCL_3V3`; canales 3 y 4 libres |
| R104, R105 | `Device:R` | Pull-up del tramo de 3.3 V | 4.7 kΩ (602) | `SDA_3V3` — `+3V3`; `SCL_3V3` — `+3V3` |
| J101 | `Conn_01x04` | BNO055, placa SEN0374 | JST XH 4 | 1 `+5V`, 2 `GND`, 3 `SDA`, 4 `SCL` |
| J102 | `Conn_01x05` | MPU-6050 de orientación (GY-521), dirección 0x68 | JST XH 5, cable 1 m | 1 `+5V`, 2 `GND`, 3 `SDA_3V3`, 4 `SCL_3V3`, 5 AD0 → `GND` |
| J103 | `Conn_01x05` | MPU-6050 de elevación (GY-521), dirección 0x69 | JST XH 5, cable 300 mm | 1 `+5V`, 2 `GND`, 3 `SDA_3V3`, 4 `SCL_3V3`, 5 AD0 → `+3V3` |
| J104 | `Conn_01x04` | Encoder izquierdo | JST XH 4 | 1 `+5V`, 2 `GND`, 3 `ENC_L_A`, 4 `ENC_L_B` |
| J105 | `Conn_01x04` | Encoder derecho | JST XH 4 | 1 `+5V`, 2 `GND`, 3 `ENC_R_A`, 4 `ENC_R_B` |
| J106 | `Conn_01x02` | Termistor NTCALUG02A (hacia tierra, Figura `fig:Termistor` de 602) | JST XH 2 | 1 → `NTC`; 2 → `GND` |
| R106 | `Device:R` | Resistencia superior del divisor | 10 kΩ, 1 % (602, 607) | `NTC` — `+5V` |
| C101 | `Device:C` | Filtro del divisor | 100 nF (607) | `NTC` — `GND` |

El orden de terminales de los conectores es una propuesta; el que importa es que coincida con el cable de cada módulo.

## 7. Módulo actuadores

| Ref. | Símbolo | Elemento | Terminal → red |
|---|---|---|---|
| J201 | `Conn_01x04` | Driver DM542 de orientación (M1) | 1 `M1_PUL`, 2 `M1_DIR`, 3 `M1_ENA`, 4 `GND` (cátodo común: PUL−, DIR− y ENA− unidos en el driver) |
| J202 | `Conn_01x04` | Driver DM542 de elevación (M2) | 1 `M2_PUL`, 2 `M2_DIR`, 3 `M2_ENA`, 4 `GND` |
| J203 | `Conn_01x07` | Pololu H2 de tracción izquierda (M5) | 1 `+5V` (VCC), 2 `GND`, 3 `M5_PWMA`, 4 `M5_PWMB`, 5 `M5_CS`, 6 `M5_FLT`, 7 `SLP` |
| J204 | `Conn_01x07` | Pololu H2 de tracción derecha (M6) | 1 `+5V`, 2 `GND`, 3 `M6_PWMA`, 4 `M6_PWMB`, 5 `M6_CS`, 6 `M6_FLT`, 7 `SLP` |

Sin componentes discretos: FLT no lleva pull-up externa (603), y los condensadores y TVS de los drivers y controladores van en sus bornes de potencia (603, 607).

## 8. Módulo comunicaciones

| Ref. | Símbolo | Elemento | Valor | Terminal → red |
|---|---|---|---|---|
| J301 | `Conn_02x20_Odd_Even` | Raspberry Pi 4, a través de una placa de borneras de tornillo sobre su conector de 40 terminales (Tabla `tab:pines_rpi`, 607); cada línea llega a su bornera con su propio cable | — | 2, 4 → `+5V`; 6, 9, 14, 20, 25 → `GND`; 7 → `PI_TX3`; 29 → `PI_RX3`; 32 → `PI_TX5`; 33 → `PI_RX5`; 15 → `LORA_M0`; 13 → `LORA_M1`; 11 → `LORA_AUX`; resto sin conectar |
| J302 | `Conn_01x07` | Transceptor E220-900T30D (manual v1.0, tabla de terminales) | — | 1 `LORA_M0`; 2 `LORA_M1`; 3 RXD ← R301; 4 TXD → R302; 5 `LORA_AUX`; 6 `+5V` (VCC, 3.0 a 5.5 V); 7 `GND` |
| R301 | `Device:R` | Serie de la transmisión de la Raspberry Pi | 49 Ω (604) | `PI_TX3` — terminal 3 (RXD) de J302 |
| R302 | `Device:R` | Serie de la recepción | 49 Ω (604) | terminal 4 (TXD) de J302 — `PI_RX3` |
| R303 | `Device:R` | Pull-up de AUX | 10 kΩ (604) | `LORA_AUX` — `+3V3` |
| C301 | `Device:C_Polarized` | Reserva de la alimentación del E220 | 100 µF tantalio (604) | `+5V` — `GND`, junto a J302 |
| C302 | `Device:C` | Desacoplo de alta frecuencia | 100 nF [valor fuera del texto] | `+5V` — `GND` |
| J303 | `Conn_01x06` | Receptor GNSS, placa SparkFun GPS-15210, a su conector serie J4 de 6 terminales (esquemático de SparkFun v10; `sparkfun_sam_m8q`) | — | 1 `GND`; 2 `GND`; 3 `+3V3`; 4 RXI ← `PI_TX5`; 5 TXO → `PI_RX5`; 6 sin conexión |

La placa GPS-15210 ya tiene resistencias de 470 Ω en serie en TXO y RXI, por lo que no se agregan otras.

## 9. Puntos abiertos

Sin puntos abiertos.

Resueltos el 2026-11-27: diodo Schottky del LM1084 (1N5817, punto 5b); doble alimentación del Mega (verificado por el usuario: el USB no actúa como segunda fuente); diagrama de pines del Mega (punto 2b); Raspberry Pi a través de una placa de borneras de tornillo, con el calibre de cable de cada línea; resistencias de la LoRa de 49 Ω; orden de terminales del E220 (manual) y de la GPS-15210 (esquemático de SparkFun).
