# BOM de la estructura optimizada (504)

Coordenadas: origen en la esquina trasera izquierda inferior del bastidor; $x$ hacia adelante, $y$ hacia la derecha, $z$ hacia arriba (mm).
Sincronizado con `BOM_estructura.csv`, `ENSAMBLE_ISO.png` y `ENSAMBLE_VISTAS.png` (rueda Ø200 × **40 mm**, soporte monolítico trasero, soporte de pivote delantero soldado v3 en acero **AISI 1018 HR** con 5 × `M5 × 10`, topes mecánicos $\pm 36^\circ$, pasadores guía Ø3 H7 y Ensto `SPCP182510G` / `DABP122009G`).

| Pieza | Descripción | Uso | Cantidad | Fuente | Tipo |
|---|---|---|---|---|---|
| Larguero exterior | Perfil V-slot 2020 (Alux EN-AW 6063-T66 / 6063-T5 ADM), corte 500 mm | Largueros inferiores y superiores ($y = 0$ y $380$) | 4 | Alux Profile 2020 ($0.429\text{ kg/m}$) | Estándar, corte |
| Poste de esquina | Perfil V-slot 2020, corte 220 mm | Cuatro esquinas verticales ($z = 20$ a $240$) | 4 | Alux Profile 2020 | Estándar, corte |
| Travesaño interior | Perfil V-slot 2020, corte 360 mm | Extremos sup./inf. (4), batería en $x = 150, 350$ (2), eje trasero enrasado en $x = 50$ (1) | 7 | Alux Profile 2020 | Estándar, corte |
| Larguero de elevación | Perfil V-slot 2020, corte 460 mm | Base del subsistema de elevación ($y = 80.5$ y $319.5$) | 2 | Alux Profile 2020 | Estándar, corte |
| Soporte de motor en L | Aluminio 6061-T6 mecanizado, 4 mm ($66 \times 20 \times 50\text{ mm}$) | Brida del `CHP-42GP-775-02` sobre el larguero inferior (izq. y der., simétricos) | 2 | Propia | `F1_soporte_motor.png` |
| Soporte monolítico trasero | Aluminio 6061-T6 monolítico (placa puente $148 \times 40 \times 6\text{ mm}$ + alojamiento $46 \times 40 \times 61\text{ mm}$) | Una sola pieza por lado: aloja 2 × `SKF 6001-2RS` y ancla al larguero inferior y travesaño trasero enrasado | 2 | Propia | `T1_soporte_rodamientos.png` |
| Soporte de pivote delantero soldado | Acero AISI 1018 HR soldado (alma $24 \times 6 \times 234\text{ mm}$, brazos diag. $16 \times 6$, pestañas tope $\pm 36^\circ$, cil. Ø14/Ø18, puente $44 \times 18 \times 4$ + 2×Ø3 H7; **390 g/lado** (290 g B-Rep con alma de 4 mm + 98 g)) | Cara exterior del poste delantero ($z = -4..230$): `K2` corto (`Loctite 638`), `GGB BB1012DP4`, topes $\pm 36^\circ$ y base del servo (5 × `M5×10` por lado) | 2 | Propia | `F2_soporte_pivote.png` / `.step` |
| Soporte de gabinete en L | Chapa aluminio 5052-H32 plegada, 3 mm ($250 \times 123 \times 186\text{ mm}$); $4 \times \varnothing 4.5$ en $235 \times 160$ | Soporte de gabinetes Ensto Cubo S (`SPCP182510G`, PC, $0.745\text{ kg}$), elevado 6 mm sobre la base, izq. y der. | 2 | Propia | `F3_soporte_gabinete.png` |
| Placa base de batería | Chapa aluminio 5052-H32, 4 mm ($230 \times 140\text{ mm}$); $4 \times$ M4 roscados en $188 \times 90$; avellanados a travesaños en $y = 45, 95$ | Soporte de gabinete Ensto Cubo D (`DABP122009G`) sobre travesaños de batería | 1 | Propia | `F4_placa_bateria.png` |
| Escuadra L interna | Escuadra L universal simple $20 \times 20 \times 14.5$, 3 mm | Uniones internas: 3 por esquina (24), 2 por extremo de travesaños interiores (12) largueros elevación (8) postes del mecanismo de elevación sobre la base 2040 (3 por poste, 6) y base 2040 a los largueros (3) | 53 | Naylamp (ID 467) | Estándar |
| Placa de unión L externa | Placa L de 4 agujeros $60 \times 60 \times 2$, 6063-T5, 40 g | Refuerzo exterior en caras delantera/trasera (8 esquinas del bastidor) | 8 | Probots (`PRO5665`) | Estándar |
| Tornillo M5×8 bajo perfil | M5 × 8 mm de cabeza baja | Escuadras internas (2 por escuadra) | 106 | Naylamp (ID 474) | Estándar |
| Tornillo M5×10 | M5 × 10 mm ISO 4762 / cabeza cilíndrica | Placas L externas (32), soportes de pivote soldados (10), soportes de motor (6), soportes de gabinete (6) | 54 | Naylamp (ID 475) / ISO 4762 | Estándar |
| Tornillo M5×12 ISO 4762 | M5 × 12 mm cabeza cilíndrica, A2-70 | Soportes monolíticos traseros (3 por lado) | 6 | ISO 4762 | Estándar |
| Tornillo M5×10 avellanado | M5 × 10 mm avellanado, ISO 10642 | Placa base de batería a los travesaños de batería | 4 | ISO 10642 | Estándar |
| Tuerca en T M5 | Tuerca en T de inserción M5, acero niquelado ($684\text{ N}$ última / $350.8\text{ N}$ adm.) | Una por tornillo M5 del bastidor y soportes ($106 + 54 + 6 + 4$) | 170 | Ooznest (igual que 503) | Estándar |
| Tornillo M4×8 ISO 4762 | M4 × 8 mm cabeza cilíndrica, A2-70 | Brida de los motores `CHP-42GP-775-02` al soporte de motor (4 por motor) | 8 | ISO 4762 | Estándar |
| Fijación Cubo S | Tornillo M4 ISO 4762 + arandela + tuerca DIN 934 (largo según espesor de la base del gabinete) | Cubo S a la pared del soporte en L (plantilla $235 \times 160$) | 8 | ISO 4762 / DIN 934 | Estándar |
| Fijación del reductor de elevación | Tornillo M6 ISO 4762 + tuerca en T M6 (mismas propiedades y material que la M5: $684\text{ N}$ / $350.8\text{ N}$ adm.) | Motorreductor de elevación a los perfiles 2040 de la base de elevación | 4 | ISO 4762 | Estándar |
| Fijación Cubo D | Tornillo M4 ISO 4762 + arandela (roscado en la placa de 4 mm) | Cubo D a la placa base de batería (plantilla $188 \times 90$) | 4 | ISO 4762 | Estándar |

- **Longitud total de perfil V-slot 2020:** **6320 mm** (**2.71 kg** con masa lineal Alux $0.429\text{ kg/m}$; constante torsional exacta del `.STEP`: $J = 896.3\text{ mm}^4$, $W_t = 81.7\text{ mm}^3$).
- **Masa total real en orden de marcha (`memoria_05_masas_cg.m`):** **27.62 kg** (con soportes `F2` y manguetas `K1` soldados en AISI 1018 HR v3, 2 × `SPCP182510G` de $0.745\text{ kg}$ y 1 × `DABP122009G` de $0.344\text{ kg}$; **29.0 kg** masa de diseño con $+1.57\text{ kg}$ de margen para cubierta/cableado).
- **Referencias externas (no parte del BOM estructural):** elementos del conjunto de dirección en [BOM_pivote_delantero.md](BOM_pivote_delantero.md), gabinetes Ensto Cubo S `SPCP182510G` (2) y Cubo D `DABP122009G` (1), motorreductores `CHP-42GP-775-02` (2), servomotores `RDS3225` (2), ruedas Ø200 × **40 mm** de 0.75 kg con núcleo de 10 mm (4) y subsistema de elevación (503).
- **Plantillas de los gabinetes (2026-11-22):** Cubo S `SPCP182510G` $235 \times 160$ y Cubo D `DABP122009G` $188 \times 90$, de las plantillas entregadas por el usuario (`Referencias/Otros`). El diámetro de los agujeros no viene acotado: se adopta M4 como SUPOSICIÓN hasta confirmarlo en el catálogo Ensto.

- **Base de la elevación (2026-11-23, pertenece a 503):** 2 perfiles 2040 de 340 mm (transversales) + 2 perfiles 2020 de 50 mm, 40 mm de alto, apoyada sobre los dos largueros de elevación del bastidor. Masa 0.45 kg (usuario). Fijada a los largueros con 3 escuadras L en tres puntos (usuario, 2026-11-23). `% PENDIENTE`: posición de las 3 escuadras y verificación de sus tuercas en T.
