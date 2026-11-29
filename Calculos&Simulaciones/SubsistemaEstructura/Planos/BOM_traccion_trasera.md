# BOM de la tracción trasera optimizada (2 conjuntos: izquierdo y derecho)

Actualización final (rueda Ø200 × **40 mm**, 0.75 kg, núcleo 10 mm, agujero Ø25, 4 × M4 en PCD 40; masa real 27.62 kg / diseño 29.0 kg):
- **Soporte monolítico de rodamientos y placa puente inferior de 6 mm** mecanizado en **una sola pieza** de aluminio 6061-T6 sobre travesaño trasero interior enrasado (**despeje trasero 53 mm**; elimina la costura atornillada intermedia).
- **Corrección de fatiga en semieje Ø12 (AISI 1045, 113 mm):** se **elimina la ranura DIN 471 exterior** en el rodamiento exterior (`n_f = 1.89` comb. lat., `n_f = 5.31` servicio continuo). Eje liso Ø12 en toda la zona de flexión; anillo `DIN 471-12` únicamente en $y = -24\text{ mm}$ ($M = 0$), dos casquillos separadores tubulares (`26 mm` y `23 mm`) y tuerca `DIN 985 M12` enrasada en $y = -119\text{ mm}$ ($1\text{ mm}$ dentro de la cara exterior de la rueda de $40\text{ mm}$).
- **Rodamientos SKF `6001-2RS`** verificados con ficha técnica SKF adjunta ($C = 5.4\text{ kN}$, $C_0 = 2.36\text{ kN}$, masa $19.5\text{ g}$, $d_{a,\min} = 14\text{ mm}$, $D_{a,\max} = 26\text{ mm}$).
- **Acople flexible `STEPPERONLINE MH2530-8-12` (`Ø25 × 30 mm`, 8–12 mm, 30 g):** $T_{\text{nom}} = 6.0\text{ N}\cdot\text{m}$ ($\text{FS}_{\text{nom}} = 1.30$ continuo), $T_{\max} = 12.0\text{ N}\cdot\text{m}$ (**$\text{FS}_{\max} = 1.78$** al límite de $8\text{ A}$), holgura $+8.5\text{ mm}$ sobre el larguero `E1`.

Planos: `TRACCION_CONJUNTO.png`, `T1_soporte_rodamientos.png`, `T2_semieje.png`, `BRIDAS_rueda.png`, `F1_soporte_motor.png`.
Verificación: `../memoria_11_traccion_trasera.m` y `../memoria_06_acople_motor.m`.

| Pieza | Descripción | Uso | Cantidad | Fuente | Tipo |
|---|---|---|---|---|---|
| Soporte monolítico trasero | Aluminio 6061-T6 mecanizado en **una sola pieza**: placa puente $148 \times 40 \times 6\text{ mm}$ ($z = -6..0$) + alojamiento $46 \times 40 \times 61\text{ mm}$ (paredes Ø28 H7, tope interior Ø25) | Aloja 2 × `SKF 6001-2RS` en montaje fijo-libre y ancla con 3 × M5 al larguero y travesaño enrasado | 2 | Propia | `T1_soporte_rodamientos.png` |
| Semieje trasero liso Ø12 | Acero AISI 1045, Ø12 k5/h6 × **113 mm**, liso en zona flectada (sin ranura exterior), ranura `DIN 471-12` solo en $y = -24\text{ mm}$ ($M = 0$), chavetero $4 \times 2.5 \times 16$, rosca M12 × 1.75 | Une el acople con la brida trasera; gira en 2 × `SKF 6001-2RS` fijo-libre | 2 | Propia | `T2_semieje.png` |
| Casquillo separador interior | Tubo acero/6061 Ø12.2 × Ø16 × 26 mm | Separa las pistas interiores de ambos `6001-2RS` ($y = -58$ a $-32\text{ mm}$) sin escalón en el eje | 2 | Propia / corte | `TRACCION_CONJUNTO.png` |
| Casquillo separador exterior | Tubo acero/6061 Ø12.2 × Ø16 × 23 mm | Transmite el apriete axial entre la brida trasera y la pista interior del `6001-2RS` exterior (elimina la ranura DIN 471 exterior) | 2 | Propia / corte | `TRACCION_CONJUNTO.png` |
| Brida de arrastre trasera | Aluminio 6061-T6: disco Ø56 × 6 + centrador Ø25 g6 × 10, agujero Ø12 H7 (chavetero $4 \times 1.8$), 4 × Ø4.5 PCD 40 | Centra y arrastra la rueda entrando en el agujero Ø25 del núcleo de 10 mm | 2 | Propia | `BRIDAS_rueda.png` |
| Motorreductor con encoder | `CHP-42GP-775-02` (24 V, 67:1, 0.8 kg, 158 mm de la punta del eje a la base (ficha), encoder Hall 17 PPR; ficha `42PG-775-67encoder.pdf`) | Tracción y odometría ($1139\text{ PPR}$ en rueda; $0.276\text{ mm/cuenta}$ en $2\times$), uno por rueda | 2 | Dato del usuario; ficha CHP pendiente | Comercial |
| Acople flexible de mandíbulas | `STEPPERONLINE MH2530-8-12`, Ø25 × 30 mm, 8–12 mm, aluminio, 30 g ($T_{\text{nom}} = 6\text{ N}\cdot\text{m}$, $T_{\max} = 12\text{ N}\cdot\text{m}$) | Transmite par del motor al semieje ($y = -19$ a $+11\text{ mm}$; $+8.5\text{ mm}$ sobre `E1`) | 2 | Ficha STEPPERONLINE | Comercial |
| Rodamiento SKF 6001-2RS | Rodamiento rígido de bolas $12 \times 28 \times 8\text{ mm}$ ($C = 5.4\text{ kN}$, $C_0 = 2.36\text{ kN}$, 19.5 g) | Dos por rueda en montaje **fijo-libre** ($a = 34\text{ mm}$, $b = 38\text{ mm}$) | 4 | Ficha técnica SKF `6001` | Estándar |
| Anillo DIN 472-28 | Anillo de retención interior para agujero Ø28 | Retiene **solo** la pista exterior del rodamiento exterior (lado fijo) | 2 | DIN 472 | Estándar |
| Anillo DIN 471-12 | Anillo de retención exterior para eje Ø12 | Tope axial interior en $y = -24\text{ mm}$ (zona $M = 0$, sin fatiga por flexión) | 2 | DIN 471 | Estándar |
| Chaveta DIN 6885 A | Chaveta paralela $4 \times 4 \times 16\text{ mm}$ ($l_{\text{ef}} = 12\text{ mm}$, acero SAE 1045) | Une el semieje Ø12 con la brida de arrastre trasera | 2 | DIN 6885 | Estándar |
| Tornillería de brida y eje | Tuerca `DIN 985 M12` + arandela Ø12 (enrasadas en $y = -119$) y 4 × M4 con tuerca al núcleo (8) | Retención axial de la pila de casquillos/rodamientos y fijación al núcleo de 10 mm | 2 + 8 | Estándar | Estándar |
| Rueda trasera | Rueda Ø200 × **40 mm**, masa 0.75 kg, núcleo 10 mm, agujero Ø25, 4 × M4 en PCD 40 | Rueda motriz *(ref. placeholder: Shepherd Hardware `9613`, no altera dimensiones)* | 2 | Dato del usuario | Comercial |

*Nota:* El soporte de motor en L (`F1_soporte_motor.png`) y los $3 \times$ M5 × 12 con tuercas en T del soporte monolítico trasero están contabilizados en `BOM_estructura.md`.

## Verificación (`memoria_11_traccion_trasera.m`: $R_{\text{din}} = 179.2\text{ N}$ (LC2, elevación alta), $N_{\text{stat}} = 124.2\text{ N}$ + $M_{\text{lat}} = 7.45\text{ N}\cdot\text{m}$ (revisión 2026-11-22 b), $T_{\text{lim}} = 6.75\text{ N}\cdot\text{m}$)

| Elemento | Resultado | Criterio | Estado |
|---|---|---|---|
| `SKF 6001-2RS` (vertical dinámico / comb. lateral) | $379.5\text{ N}$ ($s_0 = 6.22$) / $482.2\text{ N}$ ($s_0 = 4.89$) | $s_0 \ge 2.0$ | Cumple |
| `SKF 6001-2RS` vida ISO 281 $L_{10h}$ (95.5 rpm) | $1.51 \times 10^6\text{ h}$ continuo ($5.03 \times 10^5\text{ h}$ cota din.) | ISO 281 | Cumple |
| Semieje Ø12 estática von Mises (din. / comb. lat.) | $52.9\text{ MPa}$ ($\text{FS} = 5.86$) / $79.6\text{ MPa}$ ($\text{FS} = 3.89$) | $\text{FS} \ge 1.5$ | Cumple |
| Semieje Ø12 fatiga DE-Goodman en rod. ext. ($y = -62$, liso) | $n_f = 4.49$ (cont.) / $3.10$ (din.) / **$1.89$** (comb. lat.) | $n_f \ge 1.5$ | Cumple |
| Semieje Ø12 fatiga DE-Goodman en chavetero ($y = -89$) | $n_f = 4.58$ (cont.) / $3.15$ (din.) / **$n_f = 1.27$** en el pico lateral transitorio (Langer $n_y = 2.04$) | $n_f \ge 1.5$ | Cumple en carga continua; el pico lateral es transitorio (margen justo) |
| Chaveta $4 \times 4 \times 16$ ($l_{\text{ef}} = 12$): corte / aplast. 6061-T6 | $23.4\text{ MPa}$ ($\text{FS} = 7.6$) / $46.9\text{ MPa}$ ($\text{FS}_{\text{adm}} = 3.10$) | $\text{FS} \ge 1.5$ / ADM | Cumple |
| Soporte monolítico: placa puente $40 \times 6\text{ mm}$ ($y = 0$) | $74.7\text{ MPa}$ frente a $145.5\text{ MPa}$ ($\text{FS}_{\text{adm}} = 1.95$) | ADM ($n_y = 1.65$) | Cumple |
| Soporte monolítico: pared exterior $8\text{ mm}$ (comb. lat.) | $46.3\text{ MPa}$ frente a $145.5\text{ MPa}$ ($\text{FS}_{\text{adm}} = 3.1$) | ADM ($n_y = 1.65$) | Cumple |
| Tuerca en T M5 más cargada (3 pernos en $y = 10, 40, 70$) | $190.1\text{ N}$ frente a $350.8\text{ N}$ ($\text{FS}_{\text{adm}} = 1.85$) | $\le 351\text{ N}$ (Ooznest) | Cumple |
| Acople `MH2530-8-12` (continuo $4.60$ / pico $6.75\text{ N}\cdot\text{m}$) | $6.0\text{ N}\cdot\text{m}$ nom. ($\text{FS} = 1.30$) / $12.0\text{ N}\cdot\text{m}$ máx. ($\text{FS} = 1.78$) | $\text{FS}_{\max} \ge 1.5$ | Cumple |

## Pendientes
- Reemplazar la referencia *placeholder* de la rueda (`Shepherd Hardware 9613`) por la ficha exacta cuando se adquiera.
