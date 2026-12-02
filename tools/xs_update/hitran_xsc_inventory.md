# HITRAN cross sections vs. LBLRTM cross-section database

Source: hitran.org/xsc (metadata pulled 2026-12-02). Pressures in Torr (HITRAN units); p = 0 means pure gas / pressure not reported (HITRAN convention). "T(p)" lists give, for every temperature HITRAN has, the lowest pressure available at that temperature.


## 1. Molecules already in LBLRTM (45 HITRAN entries)

| LBLRTM name | HITRAN name | Type | HITRAN sets | HITRAN min p | T at min p | All T: T(lowest p) | Range (cm-1) | Current LBLRTM files T/p |
|---|---|---|---|---|---|---|---|---|
| ACETONE | Acetone | IR | 34 | 48.8 | 212.2 | 194.3(50.1), 194.7(49.9), 195.6(75.3), 196.8(99.4), 197.2(74.9), 197.8(49.8), 209.8(109.6), 212.2(48.8), 213.5(264.3), 213.9(148.8), 214.5(75.7), 223.5(149.2), 223.6(381.8), 224(74.6), 233.4(375.2), 246.7(204.1), 246.9(600.8), 247(401.1), 250.7(370.2), 251.2(162.4), 253.3(599.2), 268.7(370.1), 272.3(374.4), 296(759), 297.5(375.5), 297.8(700), 604.8(950), 782.2(836), 974.2(896.8) | 700-3300 | 214K/0; 223.4K/0; 233.5K/0; 253.8K/0; 272.6K/0; 297.8K/0 |
| HCHO | Formaldehyde | UV/Vis | 3 | 0 | 280, 290, 300 | 280(0), 290(0), 300(0) | 25919.6-33299.4 | 280K/0; 290K/0; 300K/0 |
| GLYCOLALD | Glycoaldehyde | IR | 4 | 0 | 298.15, 332.15 | 298.1(0), 323.1(760), 332.1(0) | 570-6500.1 | 298.1K/0; 332.1K/0 |
| CCL4 | CFC-10 | IR | 26 | 7.501 | 208, 233.1, 251.3 | 207.9(99.32), 208(7.501), 217.3(51.44), 217.4(7.523), 217.5(199.5), 233(99.78), 233.1(7.501), 251.2(400.2), 251.3(7.501), 273.1(7.538), 295.7(760), 296.4(350.5) | 700-860 | 296K/0.34 |
| CCL3F (F11) | CFC-11 | IR | 143 | 7.477 | 252.5 | 190(7.5), 190.1(22.5), 191.5(49.83), 191.6(98.14), 191.7(7.535), 200.2(7.5), 201.2(40), 202.3(7.508), 202.4(50.28), 207.9(7.5), 208(75.1), 208.1(40), 208.2(37.8), 215.6(21.7), 215.8(72.8), 216.1(40), 216.2(36.2), 216.5(7.5), 216.6(201), 216.7(7.496), 225.3(7.6), 225.4(75.1), 225.8(40), 231.1(7.5), 231.3(7.5), 232.6(7.5), 232.7(250), 233.1(198), 245.4(7.5), 245.7(289), 252.5(7.477), 260.3(7.5), 260.6(350), 272.5(460), 273.1(7.5), 273.8(201.6), 273.9(7.501), 278.1(760), 283.8(610), 283.9(521), 293(760), 293.1(355.8), 296(760), 298.1(760), 323.1(760) | 570-6500 | 203K/0; 213K/0; 233K/0; 253K/0; 273K/0; 293K/0 |
| C2CL3F3 | CFC-113 | IR | 10 | 0 | 223, 233, 243, 253, 263, 273, 283 | 223(0), 233(0), 243(0), 253(0), 263(0), 273(0), 278.1(760), 283(0), 298.1(760), 323.1(760) | 600-5000 | 203K/0; 213K/0; 233K/0; 253K/0; 273K/0; 293K/0 |
| C2CL2F4 | CFC-114 | IR | 27 | 0 | 203, 213, 233, 253, 273, 293 | 203(0), 213(0), 233(0), 253(0), 273(0), 278.1(760), 293(0), 298.1(760), 323.1(760) | 600-5000 | 203K/0; 213K/0; 233K/0; 253K/0; 273K/0; 293K/0 |
| C2CLF5 | CFC-115 | IR | 18 | 0 | 203, 213, 233, 253, 273, 293 | 203(0), 213(0), 233(0), 253(0), 273(0), 293(0) | 955-1260 | 203K/0; 213K/0; 233K/0; 253K/0; 273K/0; 293K/0 |
| CCL2F2 (F12) | CFC-12 | IR | 32 | 7.492 | 244.9 | 189.5(7.531), 200.3(74.99), 200.4(7.666), 200.6(170.4), 216.1(7.538), 216.2(129.4), 233.1(7.498), 233.2(380.8), 244.8(171), 244.9(7.492), 268.8(47.83), 268.9(7.542), 269(169.8), 269.1(551.1), 293.7(761), 294.2(350.5) | 800-1270 | 203K/0; 213K/0; 233K/0; 253K/0; 273K/0; 293K/0 |
| CCLF3 | CFC-13 | IR | 18 | 0 | 203, 213, 233, 253, 273, 293 | 203(0), 213(0), 233(0), 253(0), 273(0), 293(0) | 765-1235 | 203K/0; 213K/0; 233K/0; 253K/0; 273K/0; 293K/0 |
| C2F6 | PFC-116 | IR | 92 | 0 | 253 | 180.6(75.3), 180.7(37), 180.8(25.1), 190.6(25), 190.9(75), 191(37.1), 200.3(37), 200.5(75.2), 200.8(25), 208.1(25), 215.4(130.5), 215.5(101.7), 215.8(36.8), 215.9(75.1), 216(24.9), 224.9(100.2), 225(25), 225.1(140.4), 233.7(194.9), 233.9(255.2), 245.4(290.5), 245.5(445.3), 253(0), 260.2(350.7), 260.3(650.4), 273.2(460.7), 273.3(760.2), 278.1(760), 284.1(520.5), 296.4(633.1), 298.1(760), 323.1(760) | 500-6500 | 278.1K/760; 298.1K/760; 323.1K/760 |
| CF4 | PFC-14 | IR | 106 | 0.023 | 190 | 180.4(22.7), 182(7.59), 189.5(40.18), 189.7(100.1), 190(0.023), 192(8.04), 200(199.8), 200.1(40.24), 200.2(22.6), 205(8.45), 208(22.5), 213(0.038), 213.1(7.508), 215.7(102.1), 215.8(40.18), 216(7.54), 225.5(8.2), 225.6(40.4), 232.9(101.5), 233(7.56), 233.1(40.27), 240(0.052), 244.8(7.6), 245.4(288.6), 250.9(204), 251(40.08), 260.1(350.5), 260.3(7.57), 270.2(0.068), 271.1(208.6), 272.9(7.54), 273.1(460.7), 278.1(760), 284.1(520.6), 292.7(0.066), 295(760.5), 296.1(375.1), 296.2(362.3), 296.5(761), 298.1(760), 323.1(760) | 570-6500 | 203K/0; 213K/0; 233K/0; 253K/0; 273K/0; 293K/0 |
| ISOP | Isoprene | IR | 31 | 3 | 296 | 197.6(51.26), 197.7(201.1), 215.8(50.66), 232.8(50.51), 252.5(600.4), 252.6(200.6), 270.1(200.8), 278.1(760), 280(400), 280.1(760.5), 290.2(400), 296(3), 298.1(760), 300(400), 310.1(600.4), 310.2(760.7), 323.1(760) | 600-6500 | 278.2K/5.7436; 298.2K/5.7436; 323.1K/5.7436 |
| PROPENE | Propene | IR | 88 | 0.26 | 202.15 | 150(394.4), 150.2(37.43), 150.3(102.5), 190(497.1), 190.2(98.23), 201.8(9.939), 201.9(10.2), 202.1(30.4), 202.2(0.26), 230(590.1), 230.1(41.77), 232.1(10.3), 232.2(0.353), 265.1(0.412), 265.2(10.2), 270(9.938), 278.1(760), 294.4(10), 295.5(762.6), 296(4.86), 296.8(0.483), 296.9(10.32), 297(760), 297.1(10.09), 297.2(30), 297.4(100), 297.9(0.488), 298.1(760), 298.9(9.657), 299.1(109.8), 299.2(34.7), 323.1(760), 400(6.56), 460(760), 500(7.99), 600(9.53), 649(1216), 656(1216), 700(10.54), 807(1892.4), 812(1953.2), 978(1717.6), 982(1786), 984(1732.8) | 500-6500 | 190.2K/7.5; 230.1K/8.2; 270K/9.9 |
| CHCl2CF3 | HCFC-123 | IR | 9 | 0 | 253, 270, 287 | 253(0), 270(0), 278.1(760), 287(0), 298.1(760), 323.1(760) | 500-6500 | 253K/0; 270K/0; 287K/0 |
| CHClFCF3 | HCFC-124 | IR | 6 | 0 | 287 | 278.1(760), 287(0), 298.1(760), 323.1(760) | 500-6500 | 287K/0 |
| CCl2FCH3 | HCFC-141b | IR | 40 | 0 | 223, 233, 243, 253, 263, 273, 283 | 188.4(7.557), 188.5(52.29), 188.7(101.8), 188.8(201), 199.9(7.532), 200(51.06), 215.1(7.54), 223(0), 232.1(101.3), 232.2(7.532), 233(0), 243(0), 250.4(7.545), 253(0), 263(0), 272.9(7.636), 273(0), 278.1(760), 283(0), 294.5(351.3), 298.1(760), 323.1(760) | 550-6500 | 253K/0; 270K/0; 287K/0 |
| CH3CClF2 | HCFC-142b | IR | 10 | 0 | 223, 233, 243, 253, 263, 273, 283 | 223(0), 233(0), 243(0), 253(0), 263(0), 273(0), 278.1(760), 283(0), 298.1(760), 323.1(760) | 600-6500 | 233K/0; 243K/0; 253K/0; 263K/0; 273K/0; 283K/0 |
| CHCL2F | HCFC-21 | IR | 4 | 1 | 296 | 278.1(760), 296(1), 298.1(760), 323.1(760) | 600-7300 | 296K/1 |
| CHClF2 | HCFC-22 | IR | 42 | 0 | 253, 270, 287 | 190.8(50.75), 190.9(7.496), 201.4(100.6), 201.5(7.507), 216.3(7.57), 232.7(7.5), 232.8(50.07), 251.2(7.523), 253(0), 269.9(352.2), 270(0), 278.1(760), 287(0), 294.5(351.4), 294.8(761.6), 298.1(760), 323.1(760) | 550-6500 | 253K/0; 270K/0; 287K/0 |
| CHCl2C2F5 | HCFC-225ca | IR | 10 | 0 | 253, 270, 287 | 253(0), 270(0), 278.1(760), 287(0), 296(700), 298.1(760), 323.1(760) | 500-6500 | 253K/0; 270K/0; 287K/0 |
| C3HCl2F5 (225cb) | HCFC-225cb | IR | 4 | 0 | 253, 270, 287 | 253(0), 270(0), 287(0), 296(700) | 700-1400.1 | 253K/0; 270K/0; 287K/0 |
| CHF2CF3 | HFC-125 | IR | 47 | 0 | 203, 213, 233, 253, 273 | 188.6(200.7), 188.8(100.4), 188.9(7.503), 189.1(50.02), 202.6(300.2), 202.7(7.5), 203(0), 213(0), 217(100.5), 217.1(7.527), 232.8(50.09), 232.9(7.51), 233(0), 252.8(7.508), 253(0), 273(0), 273.7(760.4), 273.8(199.9), 278.1(760), 293(150), 296(760.4), 296.3(362.3), 298.1(760), 323.1(760) | 494.7-6500 | 203K/0; 213K/0; 233K/0; 253K/0; 273K/0; 293K/0 |
| CFH2CF3 | HFC-134a | IR | 35 | 0 | 253, 270, 287 | 190.9(101.3), 191.5(53.4), 193.1(22.4), 201.8(23.8), 201.9(51), 202.1(100.7), 216(102.6), 216.3(205.6), 216.6(56.7), 217.3(371.2), 217.4(24.4), 231.8(82.7), 231.9(200.9), 232(400.8), 233.9(23.3), 250.9(24.5), 251(402.4), 253(0), 270(0), 270.9(202.6), 271(599.6), 271.1(403.2), 287(0), 295.8(360.6) | 75-1600 | 253K/0; 270K/0; 287K/0 |
| CF3CH3 | HFC-143a | IR | 33 | 0 | 203, 213, 233, 253, 263, 273, 283, 297 | 203(0), 213(0), 233(0), 253(0), 263(0), 273(0), 278.1(760), 283(0), 297(0), 298.1(760), 323.1(760) | 500-6500 | 203K/0; 213K/0; 233K/0; 253K/0; 273K/0; 297K/0 |
| CH3CHF2 | HFC-152a | IR | 13 | 0 | 253, 270, 287 | 253(0), 270(0), 278.1(760), 287(0), 298.1(760), 323.1(760) | 525-6500 | 253K/0; 270K/0; 287K/0 |
| CHF3 | HFC-23 | IR | 30 | 23 | 187.6 | 187.6(23), 187.7(104.9), 201.2(25.7), 201.3(200.5), 215.7(25.3), 215.8(106.4), 215.9(200.7), 232.2(25.2), 232.3(201.3), 250.9(23.6), 251(200.8), 270.1(603.9), 270.2(201.2), 278.1(760), 293.7(762.4), 294.4(355.3), 298.1(760), 323.1(760) | 600-6500 | 278.2K/5.7436; 298.2K/5.7436; 323.1K/5.7436 |
| CH2F2 | HFC-32 | IR | 69 | 0 | 203, 212, 222, 243, 253, 264, 287, 297 | 188(199.9), 188.1(100.1), 188.6(49.99), 188.9(24.96), 202.7(24.98), 203(0), 212(0), 217.1(25.15), 222(0), 232.9(25.37), 243(0), 251(37.5), 252.8(24.7), 253(0), 264(0), 273.8(7.645), 278.1(760), 287(0), 296(700), 296.6(362.4), 296.7(760.3), 297(0), 298.1(760), 323.1(760) | 400-6500 | 203K/0; 222K/0; 243K/0; 264K/0; 287K/0; 297K/0 |
| CH3CN | Acetonitrile | IR | 39 | 49.8 | 203.6 | 203.2(100.4), 203.3(75.1), 203.6(49.8), 207.6(50.5), 214.5(259.9), 214.6(104.6), 215(51.2), 217(50), 249(401.1), 249.5(200.7), 250(201), 273(370.8), 274.8(600.6), 274.9(369.8), 276.1(760), 296(760.3), 297.1(759.8), 298.7(760), 324.1(760) | 624.8-4573.9 | 276.1K/760; 298.7K/760; 324.1K/760 |
| PAN | Peroxyacetal Nitrate | IR | 5 | 0.8 | 250, 273, 295 | 250(0.8), 273(0.8), 295(0.8) | 560-2199.9 | 250K/0.8; 273K/0.8; 295K/0.8 |
| BRO | Bromine Monoxide | UV/Vis | 2 | 0 | 228, 298 | 228(0), 298(0) | 25927-34973.1 | 228K/0; 298K/0 |
| CLONO2 | Chlorine Nitrate | IR | 52 | 0 | 213, 296 | 189.6(0.2), 189.7(9.6), 204.4(10.4), 213(0), 218.9(3.9), 219(0.2), 219.2(71.6), 248.3(0.2), 248.4(9.5), 249.2(19.2), 249.3(110.9), 296(0), 297.1(17.9), 297.2(0.4), 297.4(33.6) | 750-1790 | 189.6K/33.7; 213K/0; 218.9K/40.1; 249.2K/40.2; 296K/0; 297.4K/33.6 |
| OCLO | Chlorine dioxide | UV/Vis | 10 | 0 | 213, 233, 253, 273, 293 | 213(0), 233(0), 253(0), 273(0), 293(0) | 22700.1-32000.2 | (in LBLRTM alias table, not in this FSCDXS) |
| N2O5 | Dinitrogen Pentoxide | IR | 9 | 0 | 205.44, 215.15, 224.97, 233, 253, 254.09, 273, 293, 293.5 | 205.4(0), 215.2(0), 225(0), 233(0), 253(0), 254.1(0), 273(0), 293(0), 293.5(0) | 540-1764.6 | 233K/0; 253K/0; 273K/0; 293K/0 |
| NO3 | Nitrate radical | UV/Vis | 1 | 0 | 298 | 298(0) | 12591-20999.6 | (in LBLRTM alias table, not in this FSCDXS) |
| NO2 | Nitrogen Dioxide | UV/Vis | 2 | 0 | 220, 294 | 220(0), 294(0) | 15002-42002.3 | 220K/0; 294K/0 |
| HNO4 | Peroxynitric Acid | IR | 1 | 0.05 | 220 | 220(0.05) | 780-830 | 268K/0.7 |
| SO2 | Sulfur Dioxide | UV/Vis | 13 | 0 | 193, 213, 233, 253, 273, 293, 298, 318, 338, 358 | 193(0), 213(0), 233(0), 253(0), 273(0), 293(0), 298(0), 318(0), 338(0), 358(0) | 23995-58452 | 298K/0; 318K/0; 338K/0; 358K/0 |
| SF6 | Sulfur Hexafluoride | IR | 88 | 0.008 | 202.1 | 180(20.3), 189.2(50.4), 189.4(7.501), 190(25.4), 190.1(0.009), 200(21), 202.1(0.008), 202.3(51.29), 202.4(200.3), 215.9(25.3), 216(20.2), 216.2(0.009), 216.4(7.501), 216.5(202.5), 225(20.6), 232.5(7.502), 232.7(0.011), 233(190.1), 245(287.4), 252.3(0.012), 273(550.1), 273.7(0.014), 273.9(209.2), 274(7.522), 278.1(760), 293(385), 294(0.017), 295(760.2), 296.1(225.5), 298.1(760), 323.1(760) | 560-6500 | 278.1K/760; 298.1K/760; 323.1K/760 |
| ACETICACI | Acetic acid | IR | 2 | 760 | 298.15, 323.15 | 298.1(760), 323.1(760) | 550-7100 | 298.1K/760; 323.1K/760 |
| HCHO | Formaldehyde | IR | 1 | 2872.8 | 998.4 | 998.4(2872.8) | 1662.4-1844.8 |  |
| FURAN | Furan | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.1(760), 298.1(760), 323.1(760) | 550-6500 | 278.1K/760; 298.1K/760; 323.1K/760 |
| CF3CH2CF3 | HFC-236fa | IR | 4 | 700 | 296 | 278.1(760), 296(700), 298.1(760), 323.1(760) | 350-6500 | 296K/700 |
| CHF2CH2CF3 | HFC-245fa | IR | 1 | 700 | 296 | 296(700) | 640-1500.1 | 296K/700 |
| NF3 | Nitrogen Trifluoride | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.1(760), 298.1(760), 323.1(760) | 600-6500 | 278.1K/760; 298.1K/760; 323.1K/760 |

## 2. New to LBLRTM, sub-atmospheric (< 700 Torr) data available (97 entries)

| HITRAN name | Formula | Category | Type | Sets | Min p | Broadener at min p | T at min p | All T: T(lowest p) | Range (cm-1) |
|---|---|---|---|---|---|---|---|---|---|
| 1,3-Dioxolane | (CH2)2O2CH2 | Alcohols, ethers and other oxygenated hydrocarbons | IR | 5 | 502.5 | Ar | 766 | 296(750.1), 596(817.6), 679(795.1), 766(502.5), 852(660.1) | 912-1190.4 |
| 3-Methoxyphenol | OHC6H4OCH3 | Alcohols, ethers and other oxygenated hydrocarbons | IR | 3 | 0.02 |  | 294 | 294(0.02), 323.1(760), 333.1(760) | 40-6500.1 |
| 4-Methoxyphenol | CH3OC6H4OH | Alcohols, ethers and other oxygenated hydrocarbons | IR | 2 | 0.007 |  | 294 | 294(0.007) | 80-3999.9 |
| Acetaldehyde | CH3CH=O | Alcohols, ethers and other oxygenated hydrocarbons | IR | 22 | 50 | air | 200, 215 | 200(50), 215(50), 250(200), 270(300), 278.1(760), 298(370), 298.1(760), 323.1(760), 627.9(1041.2), 788.5(1018.4), 962.3(934.8) | 510-6500 |
| Butyl acetate | CH3CO2(CH2)3CH3 | Alcohols, ethers and other oxygenated hydrocarbons | IR | 9 | 683 | Ar | 692 | 278.1(760), 298.1(760), 323.1(760), 586(795), 635(705), 692(683), 698(863), 705(720), 810(878) | 570-6500 |
| Ethanol | CH3CH2OH | Alcohols, ethers and other oxygenated hydrocarbons | IR | 10 | 0.375 |  | 296 | 278.1(760), 296(0.375), 298.1(760), 323.1(760), 345(760), 598.4(813.2), 821.7(1687.2), 982.7(684), 1016.6(2485.2), 1018(1504.8) | 600-7500 |
| Guaiacol | C6H4OHOCH3 | Alcohols, ethers and other oxygenated hydrocarbons | IR | 3 | 0.247 |  | 294 | 294(0.247), 298.1(760), 323.1(760) | 40-7250.1 |
| Methanol | CH3OH | Alcohols, ethers and other oxygenated hydrocarbons | IR | 37 | 0.608 |  | 296 | 203.9(75), 204(50.2), 204.3(75.8), 204.4(101.6), 204.5(50.9), 214.2(50.5), 214.3(260), 219.2(50), 219.4(99.3), 219.5(249.2), 247.8(402.5), 248.1(205.3), 249(201.7), 249.2(604.4), 249.4(400.7), 272.1(369.6), 272.3(600.1), 272.9(599.7), 273.1(369.7), 295.4(761.3), 296(0.608), 373(760), 523(760), 619.8(820.8), 669(760), 778(760), 846.2(1474.4), 993.6(2508), 1008.3(1436.4), 1018.5(744.8), 1165(1444), 1303.9(1504.8) | 877-3300 |
| Syringol | C6H3OH(OCH3)2 | Alcohols, ethers and other oxygenated hydrocarbons | IR | 2 | 0.005 |  | 294 | 294(0.005), 323.1(760) | 40-6500.1 |
| Bromine Nitrate | BrON=O=O | Bromocarbons, Hydrobromocarbons, and Halons | IR | 66 | 0 | air | 204, 214, 224, 234, 244, 254, 264, 293 | 204(0), 214(0), 224(0), 234(0), 244(0), 254(0), 264(0), 293(0) | 765-1320 |
| Chloroform | CHCl3 | Chlorocarbons and Hydrochlorocarbons | IR | 4 | 0 |  | 295 | 278.1(760), 295(0), 298.1(760), 323.1(760) | 580-7200 |
| CFC-113a | C(Cl3)C(F3) | Chlorofluorocarbons (CFCs) | IR | 1 | 2.7 |  | 295 | 295(2.7) | 690-1730 |
| CFC-114a | C(Cl2F)C(F3) | Chlorofluorocarbons (CFCs) | IR | 1 | 0 |  | 296 | 296(0) | 549.6-1397.2 |
| E-C10F18 | FC(CF2)4CF(CF2)4 | Fully Fluorinated Species | IR | 3 | 0 |  | 300, 320, 340 | 300(0), 320(0), 340(0) | 560-3000 |
| PFC-218 | CF3CF2CF3 | Fully Fluorinated Species | IR | 12 | 0 |  | 301.3, 305, 310, 320, 330, 335, 340, 345, 349.9 | 278.1(760), 298.1(760), 301.3(0), 305(0), 310(0), 320(0), 323.1(760), 330(0), 335(0), 340(0), 345(0), 349.9(0) | 600-6500 |
| PFC-31-10 | (CF3CF2)2 | Fully Fluorinated Species | IR | 12 | 0 |  | 297.8, 305, 310, 320, 330, 335, 340, 345.1, 350.1 | 278.1(760), 297.8(0), 298.1(760), 305(0), 310(0), 320(0), 323.1(760), 330(0), 335(0), 340(0), 345.1(0), 350.1(0) | 500-6500 |
| PFC-318 | (CF2)4 | Fully Fluorinated Species | IR | 14 | 0 |  | 253, 299.1, 305, 310.1, 320.1, 330, 335, 340, 345, 350 | 253(0), 278.1(760), 298.1(760), 299.1(0), 305(0), 310.1(0), 320.1(0), 323.1(760), 330(0), 335(0), 340(0), 345(0), 350(0) | 550-6500 |
| PFC-41-12 | CF3(CF2)3CF3 | Fully Fluorinated Species | IR | 12 | 0 |  | 297, 301.5, 305.1, 310, 320, 330, 335, 340, 345, 350 | 278.1(760), 297(0), 301.5(0), 305.1(0), 310(0), 320(0), 323.1(760), 330(0), 335(0), 340(0), 345(0), 350(0) | 500-6500 |
| PFC-51-14 | CF3(CF2)4CF3 | Fully Fluorinated Species | IR | 10 | 0 |  | 297, 298.4, 304.9, 310, 320, 330, 335, 340, 345, 350 | 297(0), 298.4(0), 304.9(0), 310(0), 320(0), 330(0), 335(0), 340(0), 345(0), 350(0) | 515-4000 |
| PFC-61-16 | CF3(CF2)5CF3 | Fully Fluorinated Species | IR | 9 | 0 |  | 300, 305, 310, 320, 330, 335, 340, 345, 350 | 300(0), 305(0), 310(0), 320(0), 330(0), 335(0), 340(0), 345(0), 350(0) | 515-4000 |
| PFC-71-18 | CF3(CF2)6CF3 | Fully Fluorinated Species | IR | 9 | 0 |  | 300, 305, 310, 320, 330, 335, 340, 345, 350 | 300(0), 305(0), 310(0), 320(0), 330(0), 335(0), 340(0), 345(0), 350(0) | 515-4000 |
| Perfluoro-2-methyl-2-pentene | (CF3)2C=CFCF2CF3 | Fully Fluorinated Species | IR | 5 | 0 |  | 299.4, 310, 320, 330.1, 340 | 299.4(0), 310(0), 320(0), 330.1(0), 340(0) | 515-4000 |
| Perfluorodecalin (cis) | (C5F9)2 | Fully Fluorinated Species | IR | 3 | 0 |  | 300, 320, 340 | 300(0), 320(0), 340(0) | 560-3000 |
| Perfluoroisohexane | CF3(CF2)2CF(CF3)2 | Fully Fluorinated Species | IR | 9 | 0 |  | 297.9, 304.9, 310, 320, 330, 335, 340, 344.9, 350 | 297.9(0), 304.9(0), 310(0), 320(0), 330(0), 335(0), 340(0), 344.9(0), 350(0) | 515-4000 |
| Perfluorotributylamine | N(CF2)9(CF3)3 | Fully Fluorinated Species | IR | 8 | 0 |  | 298.2, 303.5, 309.7, 315, 322.6, 332.2, 337.1, 344 | 298.2(0), 303.5(0), 309.7(0), 315(0), 322.6(0), 332.2(0), 337.1(0), 344(0) | 550-2000 |
| (Perfluoropropyl)methanol | CF3(CF2)CH2OH | Halogenated Alcohols and Ethers | IR | 1 | 0 | N2 | 298 | 298(0) | 700-1400 |
| 1,1,1,2,2-pentafluoro-2-(trifluoromethoxy)ethane | CF3OCF2CF3 | Halogenated Alcohols and Ethers | IR | 1 | 76.6 | N2 | 295.15 | 295.1(76.6) | 600.1-3000 |
| 1,1,1,3,3,3-Hexafluoropropan-2-ol | (CF3)2CHOH | Halogenated Alcohols and Ethers | IR | 8 | 0 |  | 300.4, 303.5, 312.1, 326.8, 335.6, 343.1, 353.8, 362.4 | 300.4(0), 303.5(0), 312.1(0), 326.8(0), 335.6(0), 343.1(0), 353.8(0), 362.4(0) | 530-3400 |
| 1,1,2,2-Tetrafluoroethyl allyl ether | CH2=CHCH2OCF2CHF2 | Halogenated Alcohols and Ethers | IR | 1 | 1.93 |  | 293 | 293(1.93) | 501-3200 |
| 1,1-Dihydroperfluoropropanol | CF3CF2CH2OH | Halogenated Alcohols and Ethers | IR | 9 | 0 |  | 297.8, 303.6, 311.9, 317.5, 324.4, 334.2, 343.1, 352.8, 362.2 | 297.8(0), 303.6(0), 311.9(0), 317.5(0), 324.4(0), 334.2(0), 343.1(0), 352.8(0), 362.2(0) | 520-3400 |
| 1-Ethoxy-1,1,2,3,3,3-hexafluoropropane | CF3CHFCF2OCH2CH3 | Halogenated Alcohols and Ethers | IR | 1 | 0 |  | 298 | 298(0) | 399.7-3500.2 |
| 1-​Butanol, 2,​2,​3,​4,​4,​4-​hexafluoro- | CF3CHFCF2CH2OH | Halogenated Alcohols and Ethers | IR | 1 | 0 |  | 298 | 298(0) | 400.2-4000.1 |
| 1-​Propanol, 2,​2,​3,​3-​tetrafluoro- | CHF2CF2CH2OH | Halogenated Alcohols and Ethers | IR | 1 | 0 |  | 298 | 298(0) | 400.2-3999.6 |
| 2,2,2-Trifluoroethanol | CF3CH2OH | Halogenated Alcohols and Ethers | IR | 4 | 0 |  | 293 | 278.1(760), 293(0), 298.1(760), 323.1(760) | 69.9-7250 |
| 2,2-Difluoroethanol | CHF2CH2OH | Halogenated Alcohols and Ethers | IR | 1 | 0 |  | 293 | 293(0) | 69.9-4800 |
| 2-Fluoroethanol | CH2FCH2OH | Halogenated Alcohols and Ethers | IR | 3 | 0 |  | 293 | 293(0), 298.1(760), 323.1(760) | 79.5-7250 |
| 3,3,3-Trifluoro-propanal | CF3CH2CH=O | Halogenated Alcohols and Ethers | IR | 1 | 0 |  | 298 | 298(0) | 400.2-3500.2 |
| 3,3,3-Trifluoropropan-1-ol | C(F3)CH2CH2OH | Halogenated Alcohols and Ethers | IR | 1 | 0 |  | 298 | 298(0) | 400.2-3999.6 |
| Allyl 2,2,2-trifluoroacetate | C(F3)C=OOCH2CH=CH2 | Halogenated Alcohols and Ethers | IR | 1 | 0 |  | 298 | 298(0) | 600-2000 |
| Fluoroether E-1 | C(F3)C(F2)C(F2)OCH(F)C(F3) | Halogenated Alcohols and Ethers | IR | 1 | 0 |  | 298 | 298(0) | 449.8-1450.2 |
| HCFE-235da2 | CH(F2)OCH(Cl)CF3 | Halogenated Alcohols and Ethers | IR | 1 | 0 |  | 298 | 298(0) | 399.9-3999.7 |
| HFE-216 | CF3OCF=CF2 | Halogenated Alcohols and Ethers | IR | 2 | 468.15 | N2 | 297.15 | 296(700), 297.1(468.15) | 600.1-1998.7 |
| HFE-227ea | CF3CHFOCF3 | Halogenated Alcohols and Ethers | IR | 1 | 0 |  | 298 | 298(0) | 400.2-3200.3 |
| HFE-236ea1 | CHF2CHFOCF3 | Halogenated Alcohols and Ethers | IR | 2 | 0 |  | 298 | 293(4.98), 298(0) | 439.7-3999.7 |
| HFE-236ea2 | CHF2OCHFCF3 | Halogenated Alcohols and Ethers | IR | 1 | 0 |  | 298 | 298(0) | 449.8-3200.3 |
| HFE-263fb2 | CF3CH2OCH3 | Halogenated Alcohols and Ethers | IR | 2 | 5.66 |  | 293 | 293(5.66), 296(700) | 500-3100 |
| HFE-263m1 | CF3OCH2CH3 | Halogenated Alcohols and Ethers | IR | 1 | 0 |  | 298 | 298(0) | 450.3-3200.3 |
| HFE-338pcc13 | CHF2OCF2CF2OCHF2 | Halogenated Alcohols and Ethers | IR | 1 | 0 |  | 296 | 296(0) | 24.6-2999.1 |
| HFE-347mcc3 | CH3OCF2CF2CF3 | Halogenated Alcohols and Ethers | IR | 1 | 0 | N2 | 298 | 298(0) | 700-1400 |
| HFE-347pcf2 | CHF2CF2OCH2CF3 | Halogenated Alcohols and Ethers | IR | 3 | 0 |  | 305, 320, 340 | 305(0), 320(0), 340(0) | 550-3500 |
| HFE-356mec3 | CF3CHFCF2OCH3 | Halogenated Alcohols and Ethers | IR | 4 | 0 |  | 305, 320, 340 | 293(9.7), 305(0), 320(0), 340(0) | 500-3999.7 |
| HFE-356mmz1 | (CF3)2CHOCH3 | Halogenated Alcohols and Ethers | IR | 1 | 0 | air | 0 | 0(0) | 640-1599.9 |
| HFE-365mcf3 | CF3CF2CH2OCH3 | Halogenated Alcohols and Ethers | IR | 2 | 0 |  | 298 | 293(3.28), 298(0) | 434.9-3150.2 |
| HFE-374pcf | CHF2CF2CH2OCH3 | Halogenated Alcohols and Ethers | IR | 2 | 0 |  | 298 | 293(5.94), 298(0) | 450.3-3200.3 |
| HFE-7100 | CF3CF2CF2CF2OCH3 | Halogenated Alcohols and Ethers | IR | 1 | 0 | N2 | 298 | 298(0) | 700-1400 |
| HFE-7200 | CF3CF2CF2CF2OCH2CH3 | Halogenated Alcohols and Ethers | IR | 1 | 0 | N2 | 298 | 298(0) | 700-1400 |
| HFE-7300 | CH3OC(F)(CF2CF3)C(F)(CF3)2 | Halogenated Alcohols and Ethers | IR | 1 | 0 |  | 298 | 298(0) | 600-2000 |
| HFE-7500 | CH3CH2O(CF2)2(CF3)C(F)C(F)(CF3)2 | Halogenated Alcohols and Ethers | IR | 1 | 0 |  | 298 | 298(0) | 600-2000 |
| HG-10 | CHF2OCF2OCHF2 | Halogenated Alcohols and Ethers | IR | 1 | 0 |  | 296 | 296(0) | 25.1-2999.6 |
| Perfluoro-2-methyl-3-pentanone | CF3CF2C=(O)CF(CF3)2 | Halogenated Alcohols and Ethers | IR | 1 | 0 |  | 298 | 298(0) | 449.8-1999.8 |
| Trifluoroacetaldehyde | CF3CHO | Halogenated Alcohols and Ethers | IR | 2 | 0 |  | 298 | 296(700), 298(0) | 400.2-3000 |
| Vinyl 2,2,2-trifluoroacetate | CF3C=OOCH=CH2 | Halogenated Alcohols and Ethers | IR | 1 | 0 |  | 298 | 298(0) | 600-2000 |
| 2-Butene (trans) | C4H8(E) | Hydrocarbons | IR | 33 | 0.6 |  | 180 | 180(0.6), 210.1(1.4), 240.1(2.01), 278.2(4), 296.9(761.1), 297(5.44), 297.2(760.2), 297.3(12.95), 297.5(120), 297.6(5.43), 297.7(760), 297.9(234.5), 298(760.2), 298.3(759.3), 622(1208.4), 625(1223.6), 806(1900), 809(1922.8), 989(1740.4), 992(1740.4) | 800-1200 |
| Benzene | C6H6 | Hydrocarbons | IR | 16 | 0.54 |  | 263.3 | 236(175.2), 236.3(0.59), 242(0.642), 252.6(0.578), 258.7(2.43), 261.6(213.5), 263.3(0.54), 278(760), 296(0.81), 296.7(0.925), 296.8(1.354), 297.3(0.764), 298(760), 323(760) | 600-6500 |
| Benzene | C6H6 | Hydrocarbons | UV/Vis | 5 | 0 | /N2 | 253, 263, 273, 283, 293 | 253(0), 263(0), 273(0), 283(0), 293(0) | 36990-41785 |
| Butane | (CH3CH2)2 | Hydrocarbons | IR | 28 | 1.07 |  | 199.8 | 199.8(1.07), 200(97.3), 225.1(6.5), 230.5(2.56), 249.8(11.2), 278(16.35), 278.1(155.2), 294.2(2.047), 295(242.5), 295.2(21.9), 295.6(65.4), 295.8(122.4), 298(19.75), 298.1(760), 323.1(760) | 600-6500 |
| Cyclohexane | C6H12 | Hydrocarbons | IR | 5 | 0.87 |  | 221.6 | 221.6(0.87), 278.1(760), 294.2(1.06), 298.1(760), 323.1(760) | 570-6500 |
| Cyclopentane | C5H10 | Hydrocarbons | IR | 6 | 0.431 |  | 296.2 | 235.8(18.15), 278.1(760), 294.2(27.89), 296.2(0.431), 298.1(760), 323.1(760) | 510-6500 |
| Ethane | C2H6 | Hydrocarbons | IR | 56 | 0.003 |  | 201.85 | 194(103.9), 195(52.1), 201.8(0.003), 201.9(30.7), 202.1(11), 215(49.4), 232.9(10.45), 250(200.1), 262.2(30.6), 262.4(0.004), 270(376.5), 291.4(30.1), 291.8(100.3), 291.9(0.005), 292.1(10.4), 295.6(10.01), 295.8(50), 295.9(759.89), 296(5.01), 296.1(0.022), 297(0.269), 373(760), 473(0.948), 523(760), 573(1.388), 673(2.796), 773(4.867), 775(760), 921(760) | 2500-5967.8 |
| Isobutane | CH(CH3)3 | Hydrocarbons | IR | 37 | 0.017 |  | 202.45 | 202.4(0.017), 202.6(10), 202.7(30.1), 202.8(10.3), 232.6(10), 232.7(0.03), 263.4(10), 263.6(0.039), 278.1(760), 294.4(100.1), 294.6(0.041), 295(1), 298.1(760), 323.1(760), 355(1), 463(1), 573(1), 685(1), 739(1) | 600-6500 |
| Neopentane | C(CH3)4 | Hydrocarbons | IR | 32 | 0.025 |  | 203.55 | 202.2(0.03), 203.6(0.025), 232.2(0.04), 232.9(0.049), 265.1(0.045), 266.1(10.2), 266.2(0.09), 293.6(0.111), 293.8(10.2), 293.9(30.2), 297.2(0.046) | 1230-3350 |
| Pentane | CH3(CH2)3CH3 | Hydrocarbons | IR | 4 | 0.385 |  | 294.2 | 278.1(760), 294.2(0.385), 298.1(760), 323.1(760) | 570-6500 |
| Propane | CH3CH2CH3 | Hydrocarbons | IR | 136 | 0.03 |  | 201.75 | 149.2(19.95), 150(200.25), 150.6(19.95), 150.7(60.08), 150.8(60.08), 151.8(0.072), 160(3.02), 160.3(4), 170.1(60.08), 171(60.08), 171.1(0.075), 171.3(19.95), 171.7(200.25), 188.8(0.089), 189.1(60.08), 189.4(19.95), 189.6(60.08), 190(4), 190.1(200.25), 190.8(19.95), 195(40.1), 201.8(0.03), 201.9(100.4), 202.1(8), 202.2(99.9), 202.3(29), 203(60.08), 204.4(200.25), 208.9(8), 209.9(19.95), 210(200.25), 210.5(19.95), 211.7(60.08), 215(52), 229.9(20.76), 230.1(32.13), 230.2(20.09), 231.2(100), 232.2(8), 232.3(8), 232.4(28), 233.6(30.5), 233.7(9.995), 233.8(0.036), 238.2(1), 239.2(30), 240.2(10), 250(620.7), 252(203.2), 261.2(29), 261.4(8), 262.1(8), 262.2(10.35), 262.4(0.053), 262.6(9.974), 264.9(35.1), 265.1(8.54), 269(369.3), 269.6(1), 270.1(100), 278.1(760), 291.9(8), 292.1(8), 292.2(30), 292.4(29), 295.2(9.979), 295.4(0.081), 296(1.304), 296.1(1), 296.4(762.7), 296.9(21.8), 297(740.2), 297.3(209.9), 298.1(760), 323.1(760), 400(1.627), 500(1.981), 600(2.82), 700(3.215) | 600-6500 |
| Toluene | C6H5CH3 | Hydrocarbons | UV/Vis | 4 | 0 |  | 263, 273, 283, 293 | 263(0), 273(0), 283(0), 293(0) | 35990-41285 |
| m-Xylene | m-C6H4(CH3)2 | Hydrocarbons | UV/Vis | 3 | 0 |  | 273, 283, 293 | 273(0), 283(0), 293(0) | 34990-41285 |
| o-Xylene | o-C6H4(CH3)2 | Hydrocarbons | UV/Vis | 3 | 0 |  | 273, 283, 293 | 273(0), 283(0), 293(0) | 34990-41285 |
| p-Xylene | p-C6H4(CH3)2 | Hydrocarbons | UV/Vis | 3 | 0 |  | 273, 283, 293 | 273(0), 283(0), 293(0) | 34990-41285 |
| (Z)-HCFO–1233yd | CF2HCF=CHCl(Z) | Hydrochlorofluorocarbons (HCFCs) | IR | 1 | 650 | air | 296 | 296(650) | 500-3500 |
| 1,2-Dichloroethane | CH2ClCH2Cl | Hydrochlorofluorocarbons (HCFCs) | IR | 4 | 0 |  | 293 | 278.1(760), 293(0), 298.1(760), 323.1(760) | 600-6500 |
| HCFC-133a | ClCH2CF3 | Hydrochlorofluorocarbons (HCFCs) | IR | 4 | 6.96 |  | 295 | 278.1(760), 295(6.96), 298.1(760), 323.1(760) | 500-7100 |
| (E)-HFO-1438ezy | (CF3)2CFCH=CHF(E) | Hydrofluorocarbons (HFCs) | IR | 1 | 0 | He | 296 | 296(0) | 599.8-1998.9 |
| (E)-HFO-153-10mczz | CF3CF2CH=CHCF2CF3(E) | Hydrofluorocarbons (HFCs) | IR | 1 | 650 | air | 296 | 296(650) | 600-1499.9 |
| 1H-Perfluorohexane | CF3(CF2)4CHF2 | Hydrofluorocarbons (HFCs) | IR | 5 | 0 |  | 300.6, 310, 320, 329.9, 340 | 300.6(0), 310(0), 320(0), 329.9(0), 340(0) | 515-4000 |
| HFC-134 | CHF2CHF2 | Hydrofluorocarbons (HFCs) | IR | 12 | 0 |  | 203, 213, 233, 253, 273, 297 | 203(0), 213(0), 233(0), 253(0), 273(0), 278.1(760), 297(0), 298.1(760), 323.1(760) | 570-6500 |
| HFC-236ea | CHF2CHFCF3 | Hydrofluorocarbons (HFCs) | IR | 4 | 0 |  | 314.4, 336.8, 345, 364.6 | 314.4(0), 336.8(0), 345(0), 364.6(0) | 550-3100 |
| HFC-245ca | CH2FCF2CHF2 | Hydrofluorocarbons (HFCs) | IR | 5 | 0 |  | 300.2, 309.2, 328, 344.8, 364.2 | 300.2(0), 309.2(0), 328(0), 344.8(0), 364.2(0) | 550-3100 |
| HFC-43-10-mee | CF3CHFCHFCF2CF3 | Hydrofluorocarbons (HFCs) | IR | 6 | 0 |  | 305, 320, 340 | 278.1(760), 298.1(760), 305(0), 320(0), 323.1(760), 340(0) | 500-6500 |
| Cyanopropyne | C4H3N | Nitriles, amines and other nitrogenated hydrocarbons | IR | 4 | 7.5 |  | 293 | 293(7.5) | 255-3480 |
| Isobutyronitrile | C4H7N | Nitriles, amines and other nitrogenated hydrocarbons | IR | 4 | 7.5 |  | 293 | 293(7.5) | 170-4000 |
| 4-Nitroguaiacol | O2NC6H3(OCH3)OH | Other molecules | IR | 1 | 0.002 |  | 335 | 335(0.002) | 900.2-3999.9 |
| 5-Nitroguaiacol | CH3OC6H3(NO2)OH | Other molecules | IR | 1 | 0.004 |  | 335 | 335(0.004) | 900.2-3999.9 |
| Chlorine Peroxide | ClOOCl | Other molecules | IR | 4 | 14.6 | :He | 225.1 | 225.1(14.6), 249.6(15.5) | 500-835 |
| Methyl trifluoroacetate | CF3C(O)OCH3 | Other molecules | IR | 1 | 0 | air | 0 | 0(0) | 600-3499.9 |
| Nitrous Oxide | N2O | Other molecules | UV/Vis | 1 | 0 |  | 296 | 296(0) | 44925-58956 |
| Ozone | O3 | Other molecules | IR | 3 | 6 |  | 298.6 | 298(40), 298.6(6) | 9745.2-12786.9 |
| Ozone | O3 | Other molecules | UV/Vis | 6 | 0 |  | 193, 213, 233, 253, 273, 293 | 193(0), 213(0), 233(0), 253(0), 273(0), 293(0) | 28901-40999 |
| Dimethyl sulfide | S(CH3)2 | Sulfur-containing species | IR | 5 | 0.278 |  | 296 | 278.1(760), 296(0.278), 298.1(760), 323.1(760) | 600-6500 |

## 3. New to LBLRTM, only near-atmospheric (>= 700 Torr) data (486 entries)

Mostly PNNL (760 Torr N2, 278/298/323 K) and single-temperature 700 Torr air spectra. LBLRTM would have to use these as a single high-pressure cross section.

| HITRAN name | Formula | Category | Type | Sets | Min p | T at min p | All T | Range (cm-1) |
|---|---|---|---|---|---|---|---|---|
| 1,2-Dimethoxyethane | CH3O(CH2)2OCH3 | Alcohols, ethers and other oxygenated hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 520-6500 |
| 1,2-Epoxybutane | CH2OCHCH2CH3 | Alcohols, ethers and other oxygenated hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 600-6500 |
| 1,2-Epoxypropane | CH2OCHCH3 | Alcohols, ethers and other oxygenated hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 600-6500 |
| 1,4-Dioxane | O(CH2)2O(CH2)2 | Alcohols, ethers and other oxygenated hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 550-6500 |
| 1-Butanol | CH3(CH2)3OH | Alcohols, ethers and other oxygenated hydrocarbons | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 600-7300 |
| 1-Heptanol | CH3(CH2)6OH | Alcohols, ethers and other oxygenated hydrocarbons | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 600-7300 |
| 1-Hexanoic acid | CH3(CH2)4COOH | Alcohols, ethers and other oxygenated hydrocarbons | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 550-7100 |
| 1-Hexanol | CH3(CH2)5OH | Alcohols, ethers and other oxygenated hydrocarbons | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 600-7300 |
| 1-Nonanol | CH3(CH2)8OH | Alcohols, ethers and other oxygenated hydrocarbons | IR | 1 | 760 | 323.15 | 323.15-323.15 (1 T) | 600-7300 |
| 1-Pentanol | CH3(CH2)4OH | Alcohols, ethers and other oxygenated hydrocarbons | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 600-7300 |
| 1-Penten-3-ol | CH2=CHCHOHCH2CH3 | Alcohols, ethers and other oxygenated hydrocarbons | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 550-7300 |
| 1-Propanol | CH3(CH2)2OH | Alcohols, ethers and other oxygenated hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 600-7300 |
| 2,3-Butanedione | (CH3C=O)2 | Alcohols, ethers and other oxygenated hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 580-6500 |
| 2,3-Dimethylfuran | C4OH2(CH3)2(1,2) | Alcohols, ethers and other oxygenated hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 510-6500.1 |
| 2,5-Dimethylfuran | C4OH2(CH3)2(1,3) | Alcohols, ethers and other oxygenated hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 550-7000 |
| 2-Butanone | CH3C=OCH2CH3 | Alcohols, ethers and other oxygenated hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 550-6500 |
| 2-Butoxyethanol | OH(CH2)2O(CH2)3CH3 | Alcohols, ethers and other oxygenated hydrocarbons | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 550-7300 |
| 2-Ethoxyethyl acetate | C2H5OCH2CH2OCOCH3 | Alcohols, ethers and other oxygenated hydrocarbons | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 540-7100 |
| 2-Ethylhexanol | CH3(CH2)3CH(C2H5)CH2OH | Alcohols, ethers and other oxygenated hydrocarbons | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 570-7300 |
| 2-Hexanol | CHOHCH3(CH2)3CH3 | Alcohols, ethers and other oxygenated hydrocarbons | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 520-7250.1 |
| 2-Hexanone | C4H9COCH3 | Alcohols, ethers and other oxygenated hydrocarbons | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 550-6500 |
| 2-Methoxyethanol | CH3OC2H4OH | Alcohols, ethers and other oxygenated hydrocarbons | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 600-7200 |
| 2-Methyl-1,3-dioxolane | (CH2)2O2CHCH3 | Alcohols, ethers and other oxygenated hydrocarbons | IR | 4 | 742.5 | 538, 751 | 296-751 (4 T) | 911.7-1189.5 |
| 2-Methylfuran | CH3C4H3O | Alcohols, ethers and other oxygenated hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 550-6500 |
| 2-Nonanone | CH3C=O(CH2)6CH3 | Alcohols, ethers and other oxygenated hydrocarbons | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 550-6500.1 |
| 2-Pentanol | CH3(CH2)2CH(OH)CH3 | Alcohols, ethers and other oxygenated hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 600-7300 |
| 2-Pentanone | CH3C=O(CH2)2CH3 | Alcohols, ethers and other oxygenated hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 520-6500.1 |
| 2-Pentylfuran | C4H3O(CH2)4CH3 | Alcohols, ethers and other oxygenated hydrocarbons | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 550-7300 |
| 3,3-Dimethyl-2-pentanol | CH(CH3)(OH)C(CH3)2CH2CH3 | Alcohols, ethers and other oxygenated hydrocarbons | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 520-7250.1 |
| 3-Methyl-2-pentanone | CH3COC2H4C2H5 | Alcohols, ethers and other oxygenated hydrocarbons | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 540-6500 |
| 3-Pentanol | OH(CH2CH3)2 | Alcohols, ethers and other oxygenated hydrocarbons | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 570-7250 |
| 3-methylfuran | OC4H3CH3 | Alcohols, ethers and other oxygenated hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 550-6500.1 |
| 4-Methyl-1-pentanol | (CH3)2CH(CH2)3OH | Alcohols, ethers and other oxygenated hydrocarbons | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 520-7250.1 |
| 4-Methylvaleric acid | CH(CH3)2CH2CH2C=OOH | Alcohols, ethers and other oxygenated hydrocarbons | IR | 2 | 760 | 323.15, 338.15 | 323.15-338.15 (2 T) | 500-7300 |
| 4-Penten-1-ol | CH2=CHCH2CH2CH2OH | Alcohols, ethers and other oxygenated hydrocarbons | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 520-7400.1 |
| 5-Nonanol | OHCH((CH2)3CH3)2 | Alcohols, ethers and other oxygenated hydrocarbons | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 580-7200 |
| Acetic anhydride | (CH3CO)2O | Alcohols, ethers and other oxygenated hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 600-6500 |
| Acetol | CH3=OCH2OH | Alcohols, ethers and other oxygenated hydrocarbons | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 435-6500 |
| Acrolein | O=CHCH=CH2 | Alcohols, ethers and other oxygenated hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 540-6500 |
| Acrylic acid | OHC=OCH=CH2 | Alcohols, ethers and other oxygenated hydrocarbons | IR | 1 | 760 | 323.15 | 323.15-323.15 (1 T) | 525-6500.1 |
| Allyl alcohol | CH2=CHCH2OH | Alcohols, ethers and other oxygenated hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 550-7300 |
| Benzaldehyde | C6H5CH=O | Alcohols, ethers and other oxygenated hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 600-6500 |
| Benzyl alcohol | C6H5CH2OH | Alcohols, ethers and other oxygenated hydrocarbons | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 550-7400 |
| Butyraldehyde | CH3CH2CH2CHO | Alcohols, ethers and other oxygenated hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 600-6500 |
| Butyric acid | CH3(CH2)2C(O)OH | Alcohols, ethers and other oxygenated hydrocarbons | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 550-7100 |
| Cineole | OC5H5(CH2)2CH3(CH3)2 | Alcohols, ethers and other oxygenated hydrocarbons | IR | 1 | 760 | 323.15 | 323.15-323.15 (1 T) | 520-7300 |
| Crotonaldehyde | CH3CH=CHCH=O | Alcohols, ethers and other oxygenated hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 500-6500 |
| Cyclohexanol | C6H11OH | Alcohols, ethers and other oxygenated hydrocarbons | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 600-7200 |
| Cyclohexanone | C6H10(=O) | Alcohols, ethers and other oxygenated hydrocarbons | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 540-6500 |
| Diacetone alcohol | CH3C=OCH2COH(CH3)2 | Alcohols, ethers and other oxygenated hydrocarbons | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 520-7000 |
| Diethyl ether | (C2H5)2O | Alcohols, ethers and other oxygenated hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 600-6500 |
| Diethyl ketone | (C2H5)2C=O | Alcohols, ethers and other oxygenated hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 550-6500 |
| Diisopropyl ether | (CH3)2CHOCH(CH3)2 | Alcohols, ethers and other oxygenated hydrocarbons | IR | 8 | 713 | 595 | 278.15-853 (8 T) | 600-6500 |
| Diketene | C4H4O2 | Alcohols, ethers and other oxygenated hydrocarbons | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 600-6500 |
| Dimethoxymethane | CH2(OCH3)2 | Alcohols, ethers and other oxygenated hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 540-6500 |
| Dimethyl carbonate | C3H6O3 | Alcohols, ethers and other oxygenated hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 575-6500 |
| Dimethyl ether | O(CH3)2 | Alcohols, ethers and other oxygenated hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 600-6500 |
| Dipropyl ether | (CH3CH2CH2)2O | Alcohols, ethers and other oxygenated hydrocarbons | IR | 7 | 720 | 838 | 278.15-838 (7 T) | 600-6500 |
| Dipropylene glycol methyl ether | C7H16O3 | Alcohols, ethers and other oxygenated hydrocarbons | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 530-7250 |
| Ethyl acetate | CH3C=OOCH2CH3 | Alcohols, ethers and other oxygenated hydrocarbons | IR | 8 | 760 | 278.15, 298.15, 323.15 | 278.15-927 (8 T) | 565-6500 |
| Ethyl acrylate | CH2=CHC=OOCH2CH3 | Alcohols, ethers and other oxygenated hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 580-6500 |
| Ethyl benzoate | C6H5C=OOCH2CH3 | Alcohols, ethers and other oxygenated hydrocarbons | IR | 1 | 760 | 323.15 | 323.15-323.15 (1 T) | 600-6500.1 |
| Ethyl butyrate | CH3CH2CH2CO2CH2CH3 | Alcohols, ethers and other oxygenated hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 550-6500 |
| Ethyl formate | O=CHOCH2CH3 | Alcohols, ethers and other oxygenated hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 600-6500 |
| Ethyl methyl ether | CH3OCH2CH3 | Alcohols, ethers and other oxygenated hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 600-6500 |
| Ethyl tert-butyl ether | (CH3)3COC2H5 | Alcohols, ethers and other oxygenated hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 600-6500 |
| Ethylene glycol | HOCH2CH2OH | Alcohols, ethers and other oxygenated hydrocarbons | IR | 1 | 760 | 323.15 | 323.15-323.15 (1 T) | 550-7500 |
| Ethylene oxide | CH2CH2O | Alcohols, ethers and other oxygenated hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 600-7500 |
| Ethylvinyl ether | CH2=CHOCH2CH3) | Alcohols, ethers and other oxygenated hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 570-6500 |
| Formic acid, dimer | O=CHOH | Alcohols, ethers and other oxygenated hydrocarbons | IR | 2 | 760 | 278.15, 298.15 | 278.15-298.15 (2 T) | 540-7200 |
| Furfural | OC4H3CH=O | Alcohols, ethers and other oxygenated hydrocarbons | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 550-6500.1 |
| Furfuryl alcohol | C4H3OCH2OH | Alcohols, ethers and other oxygenated hydrocarbons | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 550-7300 |
| Geraniol | (CH3)2C=CH(CH2)2C(CH3)=CHCH2OH | Alcohols, ethers and other oxygenated hydrocarbons | IR | 1 | 760 | 323.15 | 323.15-323.15 (1 T) | 600-6500.1 |
| Glyoxal | O=CHCH=O | Alcohols, ethers and other oxygenated hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 600-6500 |
| Glyoxal | O=CHCH=O | Alcohols, ethers and other oxygenated hydrocarbons | UV/Vis | 2 | 760 | 296 | 296-296 (1 T) | 19000-39982.8 |
| Hexanal | C5H11COH | Alcohols, ethers and other oxygenated hydrocarbons | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 600-6500 |
| Hexyl acetate | CH3C=OO(CH2)5CH3 | Alcohols, ethers and other oxygenated hydrocarbons | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 580-6500.1 |
| Isoamyl alcohol | (CH3)2CHCH2CH2OH | Alcohols, ethers and other oxygenated hydrocarbons | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 600-7300 |
| Isobutanol | (CH3)2CHCH2OH | Alcohols, ethers and other oxygenated hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 550-7300 |
| Isobutenal | CH3C(=CH2)CH=O | Alcohols, ethers and other oxygenated hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 600-6500 |
| Isobutyl acetate | C4H9OC(=O)CH3 | Alcohols, ethers and other oxygenated hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 560-6500 |
| Isobutyraldehyde | (CH3)2CHCHO | Alcohols, ethers and other oxygenated hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 525-6500 |
| Isobutyric acid | (CH3)2CHC=OOH | Alcohols, ethers and other oxygenated hydrocarbons | IR | 1 | 760 | 340.15 | 340.15-340.15 (1 T) | 530-7250 |
| Isopentyl acetate | (CH3)2(CH2)2OC=OCH3 | Alcohols, ethers and other oxygenated hydrocarbons | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 550-6500.1 |
| Isophorone | (CH3)2CH3C6H5=O | Alcohols, ethers and other oxygenated hydrocarbons | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 600-6500 |
| Isopropanol | (CH3)2CH2O | Alcohols, ethers and other oxygenated hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 580-7300 |
| Isopropyl acetate | (CH3)2CHCOOCH3 | Alcohols, ethers and other oxygenated hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 570-6500 |
| Isovaleraldehyde | (CH3)2CHCH2CH=O | Alcohols, ethers and other oxygenated hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 500-6500 |
| Limonene oxide | C=CH2CH3C6H8OCH3 | Alcohols, ethers and other oxygenated hydrocarbons | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 510-6500.1 |
| Menthol | C6H9CH3OHCH(CH3)2 | Alcohols, ethers and other oxygenated hydrocarbons | IR | 1 | 760 | 323.15 | 323.15-323.15 (1 T) | 580-6500.1 |
| Methyl 2-methylbutyrate | CH3OC=OCH(CH3)CH2CH3 | Alcohols, ethers and other oxygenated hydrocarbons | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 520-6500.1 |
| Methyl acetate | CH3CO2CH3 | Alcohols, ethers and other oxygenated hydrocarbons | IR | 7 | 760 | 278.15, 298.15, 323.15 | 278.15-978 (7 T) | 550-6500 |
| Methyl acetoacetate | CH3C=OCH2C=OOCH3 | Alcohols, ethers and other oxygenated hydrocarbons | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 520-6500.1 |
| Methyl acrylate | CH2=CHCOOCH3 | Alcohols, ethers and other oxygenated hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 580-6500 |
| Methyl benzoate | C6H5CO2CH3 | Alcohols, ethers and other oxygenated hydrocarbons | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 550-6500 |
| Methyl butyl ether | CH3O(CH2)3CH3 | Alcohols, ethers and other oxygenated hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 600-6500 |
| Methyl butyrate | CH3OC=O(CH2)2CH3 | Alcohols, ethers and other oxygenated hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 550-6500 |
| Methyl caproate | CH3OC=O(CH2)4CH3 | Alcohols, ethers and other oxygenated hydrocarbons | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 560-6500.1 |
| Methyl formate | HCO2CH3 | Alcohols, ethers and other oxygenated hydrocarbons | IR | 13 | 760 | 278.15, 298.15, 323.15 | 278.15-982 (7 T) | 600-6500 |
| Methyl isoamyl ketone | CH3C=O(CH2)2CH(CH3)2 | Alcohols, ethers and other oxygenated hydrocarbons | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 550-6500 |
| Methyl isobutyrate | (CH3)2CHCO2CH3 | Alcohols, ethers and other oxygenated hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 560-6500 |
| Methyl isopropyl ketone | CH3C(=O)C3H7 | Alcohols, ethers and other oxygenated hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 540-6500 |
| Methyl methacrylate | CH3OC=OC=CH2CH3 | Alcohols, ethers and other oxygenated hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 550-6500 |
| Methyl pivalate | (CH3)3CC=OOCH3 | Alcohols, ethers and other oxygenated hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 550-6500 |
| Methyl propionate | CH3OC=OCH2CH3 | Alcohols, ethers and other oxygenated hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 530-6500 |
| Methyl salicylate | OHC6H4C=OOCH3 | Alcohols, ethers and other oxygenated hydrocarbons | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 550-6500 |
| Methyl vinyl ether | CH2=CHOCH3 | Alcohols, ethers and other oxygenated hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 550-6500 |
| Methyl vinyl ketone | H2C=CHC(O)CH3 | Alcohols, ethers and other oxygenated hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 540-6500 |
| Methylglyoxal | CH3C=OCH=O | Alcohols, ethers and other oxygenated hydrocarbons | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 550-6500.1 |
| Methylisobutyl ketone | (CH3)2CHCH2COCH3 | Alcohols, ethers and other oxygenated hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 550-6500 |
| Neopentyl alcohol | (CH3)3CCH2OH | Alcohols, ethers and other oxygenated hydrocarbons | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 600-7250 |
| Octanoic acid | OHC=O(CH2)6CH3 | Alcohols, ethers and other oxygenated hydrocarbons | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 550-6500.1 |
| Paraldehyde | (C2H4)3O3 | Alcohols, ethers and other oxygenated hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 510-6500 |
| Phenol | C6H5OH | Alcohols, ethers and other oxygenated hydrocarbons | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 550-7300 |
| Propargyl alcohol | HC≡CCH2OH | Alcohols, ethers and other oxygenated hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 530-7299.9 |
| Propionaldehyde | CH3CH2CH=O | Alcohols, ethers and other oxygenated hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 520-6500 |
| Propionic acid | CH3CH2C(=O)OH | Alcohols, ethers and other oxygenated hydrocarbons | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 550-7100 |
| Propyl acetate | CH3CO2CH2CH2CH3 | Alcohols, ethers and other oxygenated hydrocarbons | IR | 6 | 760 | 278.15, 298.15, 323.15 | 278.15-806 (6 T) | 560-6500 |
| Propylene carbonate | O2C3H3=OCH3 | Alcohols, ethers and other oxygenated hydrocarbons | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 600-6500 |
| Propylene glycol | CH3CH(OH)CH2OH | Alcohols, ethers and other oxygenated hydrocarbons | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 590-7400 |
| Styrene oxide | C6H5C2H3O | Alcohols, ethers and other oxygenated hydrocarbons | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 510-6500 |
| Tetrahydrofuran | (CH2)4O | Alcohols, ethers and other oxygenated hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 600-6500 |
| Texanol | C12H24O3 | Alcohols, ethers and other oxygenated hydrocarbons | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 600-6500 |
| Valeraldehyde | CH3(CH2)3CH=O | Alcohols, ethers and other oxygenated hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 600-6500 |
| Valeric acid | OHC=O(CH2)3CH3 | Alcohols, ethers and other oxygenated hydrocarbons | IR | 1 | 760 | 340.15 | 340.15-340.15 (1 T) | 520-7100.1 |
| Vinyl acetate | CH3C(=O)OCH=CH2 | Alcohols, ethers and other oxygenated hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 540-6500 |
| m-Cresol | C6H4OHCH3 | Alcohols, ethers and other oxygenated hydrocarbons | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 570-6500 |
| n-Amyl acetate | CH3(CH2)4OC=OCH3 | Alcohols, ethers and other oxygenated hydrocarbons | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 570-6500 |
| n-Butyl acrylate | CH3(CH2)3OC=OCHCH2 | Alcohols, ethers and other oxygenated hydrocarbons | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 560-6500 |
| n-Undecanol | C11H23OH | Alcohols, ethers and other oxygenated hydrocarbons | IR | 1 | 760 | 333.15 | 333.15-333.15 (1 T) | 600-6500.1 |
| sec-Butyl alcohol | CH3CH2CH(OH)CH3 | Alcohols, ethers and other oxygenated hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 560-7300 |
| tert-Amyl methyl ether | C2H5C(CH3)2OCH3 | Alcohols, ethers and other oxygenated hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 600-6500 |
| tert-Butyl alcohol | (CH3)3COH | Alcohols, ethers and other oxygenated hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 550-7250 |
| tert-Butyl methyl ether | (CH3)3COCH3 | Alcohols, ethers and other oxygenated hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 600-6500 |
| tert-Butylacetate | (CH3)3COC(=O)CH3 | Alcohols, ethers and other oxygenated hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 560-6500 |
| 1,2-Dibromo-3-chloropropane | C3H5Br2Cl | Bromocarbons, Hydrobromocarbons, and Halons | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 550-6500.1 |
| 1,2-Dibromoethane | (CH2Br)2 | Bromocarbons, Hydrobromocarbons, and Halons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 570-6500 |
| 1,2-Dibromoethylene | HBrC=CHBr | Bromocarbons, Hydrobromocarbons, and Halons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 540-6500 |
| 1-Bromopropane | CH2BrCH2CH3 | Bromocarbons, Hydrobromocarbons, and Halons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 500-6500 |
| 2-Bromopropane | CH3CHBrCH3 | Bromocarbons, Hydrobromocarbons, and Halons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 500-6500 |
| Allyl bromide | H2C=CHCH2Br | Bromocarbons, Hydrobromocarbons, and Halons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 510-6500 |
| Benzyl bromide | C6H5(CH2Br) | Bromocarbons, Hydrobromocarbons, and Halons | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 530-6500 |
| Bromobenzene | C6H5Br | Bromocarbons, Hydrobromocarbons, and Halons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 600-6500 |
| Bromochloromethane | CH2BrCl | Bromocarbons, Hydrobromocarbons, and Halons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 550-7100 |
| Bromodichloromethane | CHBrCl2 | Bromocarbons, Hydrobromocarbons, and Halons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 570-6500 |
| Bromoethane | CH2BrCH3 | Bromocarbons, Hydrobromocarbons, and Halons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 530-6500 |
| CFC-13B1 | CBrF3 | Bromocarbons, Hydrobromocarbons, and Halons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 510-6500 |
| Chlorodibromomethane | CHBr2Cl | Bromocarbons, Hydrobromocarbons, and Halons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 550-6500 |
| Dibromomethane | CH2Br2 | Bromocarbons, Hydrobromocarbons, and Halons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 540-7100 |
| Halon-1201 | CHBrF2 | Bromocarbons, Hydrobromocarbons, and Halons | IR | 1 | 700 | 296 | 296-296 (1 T) | 500-1549.8 |
| Halon-1202 | CBr2F2 | Bromocarbons, Hydrobromocarbons, and Halons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 575-6500 |
| Halon-1211 | CBrClF2 | Bromocarbons, Hydrobromocarbons, and Halons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 600-6500 |
| Halon-2311 | CH(BrCl)C(F3) | Bromocarbons, Hydrobromocarbons, and Halons | IR | 1 | 700 | 298 | 298-298 (1 T) | 600-1499.3 |
| Halon-2402 | (CBrF2)2 | Bromocarbons, Hydrobromocarbons, and Halons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 550-6500 |
| Tribromomethane | CHBr3 | Bromocarbons, Hydrobromocarbons, and Halons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 600-6500 |
| Vinyl bromide | H2C=CHBr | Bromocarbons, Hydrobromocarbons, and Halons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 525-6500 |
| 1,1,1,2-Tetrachloroethane | CCl3CH2Cl | Chlorocarbons and Hydrochlorocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 530-6500 |
| 1,1,1-Trichloroethane | CH3CCl3 | Chlorocarbons and Hydrochlorocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 500-6500 |
| 1,1,2,2-Tetrachloroethane | CHCl2CHCl2 | Chlorocarbons and Hydrochlorocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 530-6500 |
| 1,1,2-Trichloroethane | Cl2CHCH2Cl | Chlorocarbons and Hydrochlorocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 600-6500 |
| 1,1-Dichloroethane | CH(Cl2)CH3 | Chlorocarbons and Hydrochlorocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 560-6500 |
| 1,1-Dichloroethene | CCl2=CH2 | Chlorocarbons and Hydrochlorocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 560-6500 |
| 1,2-Dichlorobenzene | C6H4Cl2 | Chlorocarbons and Hydrochlorocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 600-6500 |
| 1,2-Dichloroethene | ClHC=CHCl | Chlorocarbons and Hydrochlorocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 540-6500 |
| 1,2-Dichloroethene (trans) | ClCH=CHCl | Chlorocarbons and Hydrochlorocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 540-6500 |
| 1,2-Dichloroethylene (cis) | CHCl=CHCl | Chlorocarbons and Hydrochlorocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 530-6500 |
| 1,2-Dichloropropane | ClCH2CHClCH3 | Chlorocarbons and Hydrochlorocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 590-6500 |
| 1,3-Dichlorobenzene | C6H4C2 | Chlorocarbons and Hydrochlorocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 600-6500 |
| 1,3-Dichloropropane | Cl(CH2)3Cl | Chlorocarbons and Hydrochlorocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 570-6500 |
| 1,3-Dichloropropene (cis) | ClCH(Z)=CHCH2Cl | Chlorocarbons and Hydrochlorocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 600-6500 |
| 1,3-Dichloropropene (trans) | ClCH=CHCH2Cl | Chlorocarbons and Hydrochlorocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 600-6500 |
| 1,4-Dichlorobenzene | C6H4C2 | Chlorocarbons and Hydrochlorocarbons | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 600-6500 |
| 1-Chlorobutane | CH3(CH2)3Cl | Chlorocarbons and Hydrochlorocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 540-6500 |
| 1-Chloropentane | CH3(CH2)4Cl | Chlorocarbons and Hydrochlorocarbons | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 590-6500 |
| 2,3-Dichloro-1-propene | H2C=CClCH2Cl | Chlorocarbons and Hydrochlorocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 580-6500 |
| 2-Chloropropane | CH3CHClCH3 | Chlorocarbons and Hydrochlorocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 575-6500 |
| 2-Chlorotoluene | C6H4CH3Cl | Chlorocarbons and Hydrochlorocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 600-6500 |
| 3,4-Dichloro-1-butene | C4H6Cl2 | Chlorocarbons and Hydrochlorocarbons | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 575-6500 |
| 3-Chlorotoluene | C3H3C2H3CHCCl | Chlorocarbons and Hydrochlorocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 600-6500 |
| 4-Chlorotoluene | C2H2C2H3C2H2CCl | Chlorocarbons and Hydrochlorocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 600-6500 |
| Allyl chloride | H2C=CHCH2Cl | Chlorocarbons and Hydrochlorocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 525-6500 |
| Allyl trichloride | C3H5Cl3 | Chlorocarbons and Hydrochlorocarbons | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 600-6500.1 |
| Chlorobenzene | C6H5Cl | Chlorocarbons and Hydrochlorocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 600-6500 |
| Chlorocyclohexane | C6H11Cl | Chlorocarbons and Hydrochlorocarbons | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 560-6500 |
| Chloroethane | ClCH2CH3 | Chlorocarbons and Hydrochlorocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 590-6500 |
| Dichloromethane | CH2Cl2 | Chlorocarbons and Hydrochlorocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 600-6500 |
| Ethyl chloroformate | ClC(O)OC2H5 | Chlorocarbons and Hydrochlorocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 530-6500 |
| Hexachloro-1,3-butadiene | C(Cl2)=C(Cl)C(Cl)=C(Cl2) | Chlorocarbons and Hydrochlorocarbons | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 530-6500 |
| Isobutyl chloride | (CH3)2CHCH2Cl | Chlorocarbons and Hydrochlorocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 550-6500 |
| Propargyl chloride | HC≡CCH2Cl | Chlorocarbons and Hydrochlorocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 550-6700 |
| Tetrachloroethene | Cl2C=CCl2 | Chlorocarbons and Hydrochlorocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 600-6500 |
| Trichloroethene | Cl2C=CHCl | Chlorocarbons and Hydrochlorocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 595-6500 |
| Vinyl chloride | CH2=CHCl | Chlorocarbons and Hydrochlorocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 540-6500 |
| C-56 | C5Cl6 | Chlorofluorocarbons (CFCs) | IR | 1 | 760 | 323.15 | 323.15-323.15 (1 T) | 575-6500 |
| CFC-112 | (CCl2F)2 | Chlorofluorocarbons (CFCs) | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 550-6500 |
| CFC-112a | CF2ClCCl3 | Chlorofluorocarbons (CFCs) | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 570-6500 |
| Chlorotrifluoroethylene | CF2=CClF | Chlorofluorocarbons (CFCs) | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 530-6500 |
| Trichlorofluoroethylene | CCl2=CClF | Chlorofluorocarbons (CFCs) | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 520-6500 |
| Boron trifluoride | BF3 | Fully Fluorinated Species | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 600-6500 |
| Heptafluoroisobutyronitrile | (CF3)2CFCN | Fully Fluorinated Species | IR | 1 | 700 | 296 | 296-296 (1 T) | 600-2500.1 |
| Hexafluoroacetone | CF3C(O)CF3 | Fully Fluorinated Species | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 525-6500 |
| Hexafluorobenzene | C6F6 | Fully Fluorinated Species | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 580-6500 |
| PFC-1114 | CF2=CF2 | Fully Fluorinated Species | IR | 1 | 740 | 293 | 293-293 (1 T) | 100.1-2600 |
| PFC-1216 | CF3CF=CF2 | Fully Fluorinated Species | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 500-6500 |
| Perfluorobut-1-ene | CF3CF2CF=CF2 | Fully Fluorinated Species | IR | 1 | 700 | 296 | 296-296 (1 T) | 600-2000 |
| Perfluorobuta-1,3-diene | CF2=CFCF=CF2 | Fully Fluorinated Species | IR | 1 | 740 | 293 | 293-293 (1 T) | 100.1-2600 |
| Perfluorodecalin | (C5F9)2 | Fully Fluorinated Species | IR | 1 | 740 | 293 | 293-293 (1 T) | 100.1-2600 |
| Perfluoroisobutylene | (CF3)2C=CF2 | Fully Fluorinated Species | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 520-6500 |
| Silicon tetrafluoride | SiF4 | Fully Fluorinated Species | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 600-6500 |
| Trifluoroaceticanhydride | CF3C(O)OC(O)CF3 | Fully Fluorinated Species | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 500-6500 |
| Tungsten hexafluoride | WF6 | Fully Fluorinated Species | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 600-6500 |
| 1-Chloro-2-ethoxyethane | ClCH2CH2OC2H5 | Halogenated Alcohols and Ethers | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 600-6500 |
| 2-(Perfluoroheptyl)ethanol | CF3(CF2)6CH2CH2OH | Halogenated Alcohols and Ethers | IR | 1 | 700 | 296 | 296-296 (1 T) | 500-2250 |
| 2-(Perfluorononyl)ethanol | CF3(CF2)8CH2CH2OH | Halogenated Alcohols and Ethers | IR | 1 | 700 | 296 | 296-296 (1 T) | 600-2000 |
| 2-Chlororethanol | ClCH2CH2OH | Halogenated Alcohols and Ethers | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 600-7150 |
| 3,3,4,4,5,5,6,6,7,7,7-Undecafluoroheptan-1-ol | CF3(CF2)4CH2CH2OH | Halogenated Alcohols and Ethers | IR | 1 | 700 | 296 | 296-296 (1 T) | 600-2000 |
| Chloroacetone | ClCH2C=OCH3 | Halogenated Alcohols and Ethers | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 600-6500 |
| Chloromethanol | ClCH2OH | Halogenated Alcohols and Ethers | IR | 1 | 700 | 295 | 295-295 (1 T) | 657.1-2500.3 |
| Dichloromethanol | CHCl2OH | Halogenated Alcohols and Ethers | IR | 1 | 700 | 295 | 295-295 (1 T) | 657.1-2500.3 |
| Epichlorohydrin | CH2OCHCH2Cl | Halogenated Alcohols and Ethers | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 550-6500 |
| Ethyl 2,2,2-trifluoroacetate | CF3C=OOCH2CH3 | Halogenated Alcohols and Ethers | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 500-6500 |
| HCFE-235ca2 | CHF2OCF2CHFCl | Halogenated Alcohols and Ethers | IR | 1 | 700 | 298 | 298-298 (1 T) | 600-1450.3 |
| HFE-125 | CHF2OCF3 | Halogenated Alcohols and Ethers | IR | 1 | 700 | 296 | 296-296 (1 T) | 400-1649.9 |
| HFE-143a | CH3OCF3 | Halogenated Alcohols and Ethers | IR | 1 | 700 | 296 | 296-296 (1 T) | 550-1550 |
| HFE-245fa2 | CHF2OCH2CF3 | Halogenated Alcohols and Ethers | IR | 1 | 700 | 296 | 296-296 (1 T) | 350-1549.9 |
| HFE-254cb1 | CH3OCF2CHF2 | Halogenated Alcohols and Ethers | IR | 1 | 700 | 296 | 296-296 (1 T) | 500-3700 |
| HFE-329me3 | CF3CHFCF2OCF3 | Halogenated Alcohols and Ethers | IR | 1 | 700 | 296 | 296-296 (1 T) | 600-2000 |
| HFE-338mec3 | CF3CHFCF2OCHF2 | Halogenated Alcohols and Ethers | IR | 1 | 700 | 296 | 296-296 (1 T) | 600-2000 |
| HFE-347mmy1 | (CF3)2CFOCH3 | Halogenated Alcohols and Ethers | IR | 1 | 700 | 296 | 296-296 (1 T) | 600-1500 |
| HFE-347mmz1 | (CF3)2CHOCH2F | Halogenated Alcohols and Ethers | IR | 1 | 700 | 298 | 298-298 (1 T) | 600-1999.3 |
| HFE-356mff2 | CF3CH2OCH2CF3 | Halogenated Alcohols and Ethers | IR | 1 | 700 | 296 | 296-296 (1 T) | 500-1500.1 |
| HG-01 | CH3OCF2CF2OCH3 | Halogenated Alcohols and Ethers | IR | 1 | 700 | 296 | 296-296 (1 T) | 149.9-1900.1 |
| HG-02 | CH3O(CF2CF2O)2CH3 | Halogenated Alcohols and Ethers | IR | 1 | 700 | 296 | 296-296 (1 T) | 149.9-1800.1 |
| HG-03 | CH3O(CF2CF2O)3CH3 | Halogenated Alcohols and Ethers | IR | 1 | 700 | 296 | 296-296 (1 T) | 149.9-1800.1 |
| HG-11 | CHF2OCF2OCF2CF2OCHF2 | Halogenated Alcohols and Ethers | IR | 1 | 700 | 296 | 296-296 (1 T) | 600.1-2000 |
| Heptafluorobutyraldehyde | CF3(CF2)2CH=O | Halogenated Alcohols and Ethers | IR | 1 | 700 | 296 | 296-296 (1 T) | 675-3000 |
| Hexafluoroisopropyl trifluoromethyl ether | CF3OC(CF3)2H | Halogenated Alcohols and Ethers | IR | 1 | 700 | 296 | 296-296 (1 T) | 660-1500 |
| Nonafluoropentanal | CF3(CF2)3CH=O | Halogenated Alcohols and Ethers | IR | 1 | 700 | 296 | 296-296 (1 T) | 650-3000 |
| Pentafluoropropionaldehyde | CF3CF2CH=O | Halogenated Alcohols and Ethers | IR | 1 | 700 | 296 | 296-296 (1 T) | 675-3000 |
| Perfluoropolymethylisopropyl | CF3OCF(CF3)CF2OCF2OCF3 | Halogenated Alcohols and Ethers | IR | 1 | 700 | 296 | 296-296 (1 T) | 600-1500 |
| Trichloromethanol | CCl3OH | Halogenated Alcohols and Ethers | IR | 1 | 700 | 295 | 295-295 (1 T) | 657.1-2500.3 |
| Trifluoroacetic acid | OHC=OCF3 | Halogenated Alcohols and Ethers | IR | 1 | 760 | 298.15 | 298.15-298.15 (1 T) | 540-7050 |
| bis(2-Chloroethyl) ether | ClCH2CH2OCH2CH2Cl | Halogenated Alcohols and Ethers | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 550-6500 |
| i-HFE-7100 | CH3OCF2C(F)(CF3)2 | Halogenated Alcohols and Ethers | IR | 1 | 700 | 296 | 296-296 (1 T) | 300.1-1650.1 |
| i-HFE-7200 | CH3CH2OCF2C(F)(CF3)2 | Halogenated Alcohols and Ethers | IR | 1 | 700 | 296 | 296-296 (1 T) | 400-1500.1 |
| n-HFE-7100 | CH3O(CF2)2CF3 | Halogenated Alcohols and Ethers | IR | 1 | 700 | 296 | 296-296 (1 T) | 300.1-1520 |
| 1,2,3,4-Tetramethylbenzene | (C6H2)(CH3)4 | Hydrocarbons | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 600-6500 |
| 1,2,3-Trimethylbenzene | C6H3(CH3)3 | Hydrocarbons | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 550-6500.1 |
| 1,3-Butadiene | (CH2=CH)2 | Hydrocarbons | IR | 10 | 760 | 278.15, 298.15, 323.15 | 278.15-993 (9 T) | 530-6500 |
| 1-Butene | CH3CH2CH=CH2 | Hydrocarbons | IR | 25 | 760 | 278.15, 298.15, 323.15, 326.4, 343.5, 379, 424.5, 460 | 278.15-966 (15 T) | 525-6500 |
| 1-Butene | CH3CH2CH=CH2 | Hydrocarbons | UV/Vis | 3 | 760 | 296, 418, 529 | 296-529 (3 T) | 47000-86920 |
| 1-Butyne | HC≡CCH2CH3 | Hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 500-6700 |
| 1-Decene | CH2CH(CH2)7CH3 | Hydrocarbons | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 580-6500.1 |
| 1-Heptene | CH3(CH2)4CH=CH2 | Hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 590-6500 |
| 1-Hexene | CH2CH(CH2)3CH3 | Hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 520-6500 |
| 1-Nonene | CH3(CH2)6CH=CH2 | Hydrocarbons | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 550-6500 |
| 1-Octene | H2C=CH(CH2)5CH3 | Hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 530-6500 |
| 1-Pentene | H2C=CH(CH2)2CH3 | Hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 525-6500 |
| 1-Undecene | H2C=CH(CH2)8CH3 | Hydrocarbons | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 600-6500.1 |
| 2,2-Dimethylbutane | C2H5C(CH3)3 | Hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 600-6500 |
| 2,3-Dimethylbutane | (CH3)2CHCH(CH3)2 | Hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 510-6500 |
| 2,4,4-Trimethyl-1-pentene | H3CC(=CH2)CH2C(CH3)3 | Hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 530-6500 |
| 2,4,4-Trimethyl-2-pentene | (CH3)2C=CHC(CH3)3 | Hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 540-6500 |
| 2,4-Dimethylpentane | (CH3)2CHCH2CH(CH3)2 | Hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 600-6500 |
| 2-Butene (cis and trans) | CH3CH=CHCH3 | Hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 550-6500 |
| 2-Butene (cis) | C4H8(Z) | Hydrocarbons | IR | 6 | 752.4 | 296 | 296-987 (6 T) | 907.3-1195.3 |
| 2-Carene | C6H5CH3C(CH3)2 | Hydrocarbons | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 600-7300 |
| 2-Ethyltoluene | CH3C6H4CH2CH3 | Hydrocarbons | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 520-6500 |
| 2-Methyl-1-butene | C2H5C(CH3)=CH2 | Hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 600-6500 |
| 2-Methyl-1-pentene | CH3(CH2)2C(CH3)=CH2 | Hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 500-6500 |
| 2-Methyl-2-Pentene | C2H5CH=C(CH3)2 | Hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 600-6500 |
| 2-Methyl-2-butene | H3CCH=C(CH3)2 | Hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 600-6500 |
| 2-Pentene (cis) | CH3CH=CHCH2CH3 | Hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 535-6500 |
| 2-Pentene (trans) | C2H5CH=CHCH3 | Hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 550-6500 |
| 3-Carene | CH3C6H5C(CH3)2 | Hydrocarbons | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 600-7300 |
| 3-Ethyltoluene | (CH3)C6H4(C2H5) | Hydrocarbons | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 600-6500 |
| 3-Methyl-1-butene | H2C=CHCH(CH3)2 | Hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 600-6500 |
| 3-Methylhexane | CH3CH2CH2CH(CH3)C2H5 | Hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 530-6500 |
| 3-Methylpentane | C2H5CH(CH3)C2H5 | Hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 600-6500 |
| 4-Ethyltoluene | C6H4(CH3)CH2CH3 | Hydrocarbons | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 600-6500 |
| 4-Methyl-1-pentene | H2C=CHCH2CH(CH3)CH3 | Hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 575-6500 |
| 4-Methyl-2-pentene (cis) | CH3CH=CHCH(CH3)2 | Hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 560-6500 |
| 4-Vinyl-1-cyclohexene | C8H12 | Hydrocarbons | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 590-6500 |
| Allene | H2C=C=CH2 | Hydrocarbons | IR | 5 | 760 | 278.15, 298.15, 323.15, 405, 510 | 278.15-510 (5 T) | 550-6500 |
| Cumene | C6H5CH(CH3)2 | Hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 600-6500 |
| Cyclodecane | C10H20 | Hydrocarbons | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 600-6500.1 |
| Cycloheptane | C7H14 | Hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 600-6500 |
| Cycloheptene | C7H12 | Hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 565-6500 |
| Cyclohexene | C6H10 | Hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 575-6500 |
| Cyclooctane | C8H16 | Hydrocarbons | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 600-6500 |
| Cyclopentene | C2H2C3H6 | Hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 550-6500 |
| Cyclopropane | CH2CH2CH2 | Hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 600-6500 |
| D-Limonene | CH3C6H8C=CH2CH3 | Hydrocarbons | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 520-6500.1 |
| DL-Limonene | CH3C6H8C=CH2(CH3) | Hydrocarbons | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 580-6500 |
| Ethyl benzene | (C2H5)C6H5 | Hydrocarbons | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 520-6500 |
| Ethylene | C2H4 | Hydrocarbons | IR | 13 | 760 | 373, 523, 673, 773, 920 | 373-1621.9 (13 T) | 865-3400 |
| Heptane | CH3(CH2)5CH3 | Hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 600-6500 |
| Hexadecane | CH3(CH2)14CH3 | Hydrocarbons | IR | 1 | 760 | 323.15 | 323.15-323.15 (1 T) | 550-6500.1 |
| Hexane | CH3(CH2)4CH3 | Hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 600-6500 |
| Isobutene | (CH3)2C=CH2 | Hydrocarbons | IR | 6 | 760 | 278.15, 298.15, 323.15 | 278.15-962 (6 T) | 600-6500 |
| Isocumene | C6H5C3H7 | Hydrocarbons | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 600-6500 |
| Isodurene | C6H2(CH3)4 | Hydrocarbons | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 600-6500 |
| Isohexane | CH3(CH2)2CH(CH3)2 | Hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 600-6500 |
| Isooctane | (CH3)3CCH2CH(CH3)2 | Hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 600-6500 |
| Isopentane | (CH3)2CHCH2CH3 | Hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 600-6500 |
| Mesitylene | C6H3(CH3)3 | Hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 600-6500 |
| Myrcene | (CH3)2C=CH(CH2)2C(=CH2)CH=CH2 | Hydrocarbons | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 520-6500.1 |
| Naphthalene | (C5H4)2 | Hydrocarbons | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 600-6500 |
| Octane | CH3(CH2)6CH3 | Hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 600-6500 |
| Pentadecane | CH3(CH2)13CH3 | Hydrocarbons | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 570-6500.1 |
| Propyne | CH3C≡CH | Hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 560-6700 |
| Styrene | C6H5CH=CH2 | Hydrocarbons | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 600-6500 |
| Tetralin | CC(CH2)4(CH)4 | Hydrocarbons | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 550-6500.1 |
| Toluene | C6H5CH3 | Hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 600-6500 |
| Vinyl toluene | CH2=CHC6H4CH3 | Hydrocarbons | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 550-6500.1 |
| alpha-Pinene (1S)(-) | C6H5=CH3(CH3)2CH2(1,5) | Hydrocarbons | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 600-6500 |
| beta-Pinene (1S) (-) | C6H6(CH3)2(1,5)=CH2 | Hydrocarbons | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 600-6500 |
| m-Xylene | m-C6H4(CH3)2 | Hydrocarbons | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 580-6500 |
| n-Decane | CH3(CH2)8CH3 | Hydrocarbons | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 580-6500 |
| n-Nonane | CH3(CH2)7CH3 | Hydrocarbons | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 580-6500 |
| n-Tetradecane | CH3(CH2)12CH3 | Hydrocarbons | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 570-6500.1 |
| n-Tridecane | CH3(CH2)11CH3 | Hydrocarbons | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 600-6500.1 |
| n-Undecane | CH3(CH2)9CH3 | Hydrocarbons | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 580-6500 |
| o-Xylene | o-C6H4(CH3)2 | Hydrocarbons | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 600-6500 |
| p-Xylene | p-C6H4(CH3)2 | Hydrocarbons | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 580-6500 |
| sec-Butylbenzene | C6H5C4H9 | Hydrocarbons | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 600-6500 |
| tert-Butylbenzene | (CH3)3CC6H5 | Hydrocarbons | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 520-6500 |
| (E)-HCFO-1233zd | CF3CH=CHCl(E) | Hydrochlorofluorocarbons (HCFCs) | IR | 1 | 700 | 295 | 295-295 (1 T) | 600-2000 |
| HCFC-121 | CH(Cl2)C(Cl2F) | Hydrochlorofluorocarbons (HCFCs) | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 560-6500 |
| HCFC-123a | CHClFCF2Cl | Hydrochlorofluorocarbons (HCFCs) | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 520-6500 |
| HCFC-124a | F2CHCF2Cl | Hydrochlorofluorocarbons (HCFCs) | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 525-6500 |
| HCFC-132 | CH(ClF)CH(ClF) | Hydrochlorofluorocarbons (HCFCs) | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 550-6500 |
| HCFC-132a | F2CHCHCl2 | Hydrochlorofluorocarbons (HCFCs) | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 510-6500 |
| HCFC-132b | CClH2CClF2 | Hydrochlorofluorocarbons (HCFCs) | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 525-6500 |
| HCFC-132c | C2H2Cl2F2 | Hydrochlorofluorocarbons (HCFCs) | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 550-6700 |
| HCFC-141 | CHFClCH2Cl | Hydrochlorofluorocarbons (HCFCs) | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 550-6500 |
| HCFC-225da | C3HCl2F5 | Hydrochlorofluorocarbons (HCFCs) | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 510-6500 |
| HCFC-253fb | C3H4ClF3 | Hydrochlorofluorocarbons (HCFCs) | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 500-6500 |
| HCFC-31 | CH2ClF | Hydrochlorofluorocarbons (HCFCs) | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 600-6500 |
| (E)-HFC-1225ye | CF3CF=CHF(E) | Hydrofluorocarbons (HFCs) | IR | 1 | 700 | 296 | 296-296 (1 T) | 650-2000 |
| (E)-HFC-1234ze | CF3CH=CHF(E) | Hydrofluorocarbons (HFCs) | IR | 1 | 700 | 296 | 296-296 (1 T) | 650-2000 |
| (E)-HFO-1336mzz | CF3CH=CHCF3(E) | Hydrofluorocarbons (HFCs) | IR | 1 | 700 | 296 | 296-296 (1 T) | 550.1-1799.9 |
| (Perfluoro-n-butyl)ethylene | CF3(CF2)3CH=CH2 | Hydrofluorocarbons (HFCs) | IR | 1 | 700 | 298 | 298-298 (1 T) | 650-1999.3 |
| (Perfluoro-n-octyl)ethylene | CF3(CF2)7CH=CH2 | Hydrofluorocarbons (HFCs) | IR | 1 | 700 | 298 | 298-298 (1 T) | 650-1999.3 |
| (Perfluorohexyl)ethylene | CF3(CF2)5CH=CH2 | Hydrofluorocarbons (HFCs) | IR | 1 | 700 | 298 | 298-298 (1 T) | 650-1999.3 |
| (Z)-HFC-1225ye | CF3CF=CHF(Z) | Hydrofluorocarbons (HFCs) | IR | 1 | 700 | 296 | 296-296 (1 T) | 650-2000 |
| (Z)-HFC-1234ze | CF3CH=CHF(Z) | Hydrofluorocarbons (HFCs) | IR | 1 | 700 | 296 | 296-296 (1 T) | 600-2000 |
| (Z)-HFO-1336mzz | CF3CH=CHCF3(Z) | Hydrofluorocarbons (HFCs) | IR | 1 | 700 | 296 | 296-296 (1 T) | 550.1-1799.9 |
| 1-Fluorohexane | CH3(CH2)4CH2F | Hydrofluorocarbons (HFCs) | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 600-6500 |
| Allyl fluoride | H2C=CHCH2F | Hydrofluorocarbons (HFCs) | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 500-6500 |
| Fluorobenzene | C6H5F | Hydrofluorocarbons (HFCs) | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 600-6500 |
| HFC-1141 | CH2=CHF | Hydrofluorocarbons (HFCs) | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 500-6500 |
| HFC-1234yf | CF3CF=CH2 | Hydrofluorocarbons (HFCs) | IR | 1 | 700 | 296 | 296-296 (1 T) | 700-2000 |
| HFC-1243zf | CF3CH=CH2 | Hydrofluorocarbons (HFCs) | IR | 1 | 700 | 298 | 298-298 (1 T) | 650-1999.3 |
| HFC-1345zfc | CF3CF2CH=CH2 | Hydrofluorocarbons (HFCs) | IR | 1 | 700 | 298 | 298-298 (1 T) | 650-1999.3 |
| HFC-143 | CH2FCHF2 | Hydrofluorocarbons (HFCs) | IR | 1 | 700 | 296 | 296-296 (1 T) | 350-1549.8 |
| HFC-152 | CH2FCH2F | Hydrofluorocarbons (HFCs) | IR | 1 | 700 | 296 | 296-296 (1 T) | 699.9-3100 |
| HFC-161 | CH3CH2F | Hydrofluorocarbons (HFCs) | IR | 1 | 700 | 296 | 296-296 (1 T) | 350-1599.9 |
| HFC-227ca | CF3CF2CHF2 | Hydrofluorocarbons (HFCs) | IR | 1 | 700 | 296 | 296-296 (1 T) | 400-1549.9 |
| HFC-227ea | CF3CHFCF3 | Hydrofluorocarbons (HFCs) | IR | 4 | 700 | 296 | 278.15-323.15 (4 T) | 400-6500 |
| HFC-236cb | CH2FCF2CF3 | Hydrofluorocarbons (HFCs) | IR | 1 | 700 | 296 | 296-296 (1 T) | 300.1-1549.8 |
| HFC-245cb | CF3CF2CH3 | Hydrofluorocarbons (HFCs) | IR | 1 | 700 | 296 | 296-296 (1 T) | 400-1549.8 |
| HFC-272ca | CF2(CH3)2 | Hydrofluorocarbons (HFCs) | IR | 1 | 700 | 296 | 296-296 (1 T) | 300.1-1499.9 |
| HFC-329p | CHF2(CF2)2CF3 | Hydrofluorocarbons (HFCs) | IR | 1 | 700 | 296 | 296-296 (1 T) | 500-4000 |
| HFC-365mfc | CH3CF2CH2CF3 | Hydrofluorocarbons (HFCs) | IR | 1 | 700 | 296 | 296-296 (1 T) | 600-2000 |
| Hexafluoroisobutylene | CH2=C(CF3)2 | Hydrofluorocarbons (HFCs) | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 525-6500 |
| Methyl Fluoride | CH3F | Hydrofluorocarbons (HFCs) | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 600-6500 |
| 2-Iodo-2-methylpropane | (CH3)3CI | Iodocarbons and hydroiodocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 550-6500 |
| 2-Iodopropane | (CH3)2CHI | Iodocarbons and hydroiodocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 600-6500 |
| Allyl iodide | H2C=CHCH2I | Iodocarbons and hydroiodocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 510-6500 |
| Diiodomethane | ICH2I | Iodocarbons and hydroiodocarbons | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 530-7100 |
| Iodoethane | ICH2CH3 | Iodocarbons and hydroiodocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 600-6500 |
| Methyl Iodide | CH3I | Iodocarbons and hydroiodocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 500-6900 |
| 1,1-Dimethylhydrazine | (CH3)2NNH2 | Nitriles, amines and other nitrogenated hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 600-6700 |
| 1-Nitropropane | CH3(CH2)2NO2 | Nitriles, amines and other nitrogenated hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 600-6500 |
| 2,4-Diisocyanatotoluene | CH3C6H3(NCO)2 | Nitriles, amines and other nitrogenated hydrocarbons | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 540-6500 |
| 2,6-Diethylaniline | (C2H5)2C6H3NH2 | Nitriles, amines and other nitrogenated hydrocarbons | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 600-6500 |
| 2-Nitropropane | CH3CHNO2CH3 | Nitriles, amines and other nitrogenated hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 575-6500 |
| 2-Picoline | C4H4C2H3N | Nitriles, amines and other nitrogenated hydrocarbons | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 530-6500 |
| 2-Vinylpyridine | C5H4NCH=CH2 | Nitriles, amines and other nitrogenated hydrocarbons | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 540-7300 |
| 3-Picoline | C3H3C2H4CHN | Nitriles, amines and other nitrogenated hydrocarbons | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 600-6500 |
| 4-Picoline | C2H2C2H3C2H2N | Nitriles, amines and other nitrogenated hydrocarbons | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 600-6500 |
| Acetone cyanohydrin | (CH3)2C(OH)CN | Nitriles, amines and other nitrogenated hydrocarbons | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 600-6500 |
| Acrylonitrile | CH2=CHCN | Nitriles, amines and other nitrogenated hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 550-6500 |
| Allyl Isothiocyanate | H2C=CHCH2NCS | Nitriles, amines and other nitrogenated hydrocarbons | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 580-6500 |
| Allylamine | C3H5NH2 | Nitriles, amines and other nitrogenated hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 530-6700 |
| Amyl nitrate | CH3(CH2)4ONO2 | Nitriles, amines and other nitrogenated hydrocarbons | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 540-6500 |
| Aniline | C6H5NH2 | Nitriles, amines and other nitrogenated hydrocarbons | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 570-6800 |
| Benzonitrile | C6H5CN | Nitriles, amines and other nitrogenated hydrocarbons | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 520-6500 |
| Cadaverine | H2N(CH2)5NH2 | Nitriles, amines and other nitrogenated hydrocarbons | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 550-7000 |
| Diethylamine | CH3CH2NHCH2CH3 | Nitriles, amines and other nitrogenated hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 590-7000 |
| Diethylformamide | N(CH2CH3)2CH=O | Nitriles, amines and other nitrogenated hydrocarbons | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 520-6500.1 |
| Diisopropylamine | NH(CH(CH3)2)2 | Nitriles, amines and other nitrogenated hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 550-6500 |
| Dimethylamine | NH(CH3)2 | Nitriles, amines and other nitrogenated hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 550-6700 |
| Ethyl cyanide | C2H5CN | Nitriles, amines and other nitrogenated hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 600-6500 |
| Ethyl nitrite | C2H5ONO | Nitriles, amines and other nitrogenated hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 525-6500 |
| Ethylamine | NH2CH2CH3 | Nitriles, amines and other nitrogenated hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 600-7000 |
| Ethylenediamine | (NH2)2(CH2)2 | Nitriles, amines and other nitrogenated hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 550-6500 |
| Hexamethylphosphoramide | C6H18N3OP | Nitriles, amines and other nitrogenated hydrocarbons | IR | 1 | 760 | 323.15 | 323.15-323.15 (1 T) | 560-6500 |
| Hydrazine | NH2NH2 | Nitriles, amines and other nitrogenated hydrocarbons | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 600-7000 |
| Isocyanic acid | NH=C=O | Nitriles, amines and other nitrogenated hydrocarbons | IR | 1 | 760 | 298.15 | 298.15-298.15 (1 T) | 500-7000 |
| Isopropylamine | NH2CH(CH3)2 | Nitriles, amines and other nitrogenated hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 600-6800 |
| Methyl nitrite | O=NOCH3 | Nitriles, amines and other nitrogenated hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 520-6500 |
| Methylacrylonitrile | H2C=C(CH3)CN | Nitriles, amines and other nitrogenated hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 520-6500 |
| Methylamine | CH3NH2 | Nitriles, amines and other nitrogenated hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 530-7000 |
| Methylhydrazine | CH3NHNH2 | Nitriles, amines and other nitrogenated hydrocarbons | IR | 1 | 760 | 298.15 | 298.15-298.15 (1 T) | 600-6500 |
| Methylisocyanate | CH3N=C=O | Nitriles, amines and other nitrogenated hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 575-6500 |
| Morpholine | C4H9NO | Nitriles, amines and other nitrogenated hydrocarbons | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 550-6700 |
| N,N-Diethylaniline | C6H5N(CH2)2(CH3)2 | Nitriles, amines and other nitrogenated hydrocarbons | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 550-6500 |
| N,N-Dimethylformamide | HCON(CH3)2 | Nitriles, amines and other nitrogenated hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 600-6500 |
| Nicotine | C10H14N2 | Nitriles, amines and other nitrogenated hydrocarbons | IR | 1 | 760 | 323.15 | 323.15-323.15 (1 T) | 550-6500 |
| Nitrobenzene | C6H5NO2 | Nitriles, amines and other nitrogenated hydrocarbons | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 550-6500 |
| Nitroethane | C2H5NO2 | Nitriles, amines and other nitrogenated hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 550-6500 |
| Nitromethane | CH3NO2 | Nitriles, amines and other nitrogenated hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 580-6500 |
| Nitrous Acid | HONO | Nitriles, amines and other nitrogenated hydrocarbons | IR | 1 | 760 | 298.15 | 298.15-298.15 (1 T) | 550-6500 |
| Piperidine | C5H10NH | Nitriles, amines and other nitrogenated hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 510-6700 |
| Propylenimine | NHCH2CHCH3 | Nitriles, amines and other nitrogenated hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 600-6700 |
| Pyridine | C5H5N | Nitriles, amines and other nitrogenated hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 565-6500 |
| Quinoline | C9H7N | Nitriles, amines and other nitrogenated hydrocarbons | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 570-6500 |
| Triethylamine | N(CH2CH3)3 | Nitriles, amines and other nitrogenated hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 575-7100 |
| Trimethylamine | N(CH3)3 | Nitriles, amines and other nitrogenated hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 600-6500 |
| n-Butyl isocyanate | C5H9NO | Nitriles, amines and other nitrogenated hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 530-6500 |
| n-Butylamine | NH2(CH2)3CH3 | Nitriles, amines and other nitrogenated hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 600-7000 |
| o-Toluidine | C6H4NH2CH3 | Nitriles, amines and other nitrogenated hydrocarbons | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 550-7300 |
| sec-Amylamine | CHCH3NH2(CH2)2CH3 | Nitriles, amines and other nitrogenated hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 540-6900 |
| tert-Amylamine | C2H5C(CH3)2NH2 | Nitriles, amines and other nitrogenated hydrocarbons | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 500-6800 |
| 1,1,1-Trifluoroacetone | CF3COCH3 | Other molecules | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 530-6500 |
| Acetyl chloride | CH3COCl | Other molecules | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 550-6500 |
| Acryloyl chloride | CH2=CHCOCl | Other molecules | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 510-6500 |
| Arsine | AsH3 | Other molecules | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 600-6500 |
| Benzoyl chloride | C7H5ClO | Other molecules | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 520-6500.1 |
| Boron tribromide | BBr3 | Other molecules | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 600-6500 |
| Boron trichloride | BCl3 | Other molecules | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 600-6500 |
| Chloroacetonitrile | CH2ClCN | Other molecules | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 570-6500 |
| Chloromethyl ethyl ether | ClCH2OC2H5 | Other molecules | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 560-6500 |
| Chloromethyl methyl ether | ClCH2OCH3 | Other molecules | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 560-6500 |
| Chloropicrin | CCl3NO2 | Other molecules | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 600-6500 |
| Chlorosulfonyl isocyanate | ClSO2NCO | Other molecules | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 550-6500 |
| Cyanogen chloride | ClC≡N | Other molecules | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 600-6500 |
| Decamethylcyclopentasiloxane | C10H30O5Si5 | Other molecules | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 550-6500.1 |
| Diborane | B2H6 | Other molecules | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 600-6500 |
| Dichloromethylphosphine | CH3PCl2 | Other molecules | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 520-6500 |
| Dichlorosilane | SiH2Cl2 | Other molecules | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 510-6500 |
| Dimethylcarbamoyl chloride | (CH3)2NC(O)Cl | Other molecules | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 540-6500 |
| Fluoroacetone | CH3COCH2F | Other molecules | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 520-6500 |
| Ironpentacarbonyl | Fe(CO)5 | Other molecules | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 530-6500 |
| Methacryloyl chloride | H2C=C(CH3)COCl | Other molecules | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 530-6500 |
| Methyl chloroformate | ClCO2CH3 | Other molecules | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 600-6500 |
| Methyltrichlorosilane | CH3SiCl3 | Other molecules | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 520-6500 |
| Nickel carbonyl | Ni(CO)4 | Other molecules | IR | 1 | 760 | 298.15 | 298.15-298.15 (1 T) | 600-6500 |
| Nitrosyl chloride | NOCl | Other molecules | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 545-6500 |
| Phosphorous oxychloride | POCl3 | Other molecules | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 540-6500 |
| Silane | SiH4 | Other molecules | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 600-6500 |
| Tetramethylsilane | (CH3)4Si | Other molecules | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 550-7400 |
| Titanium tetrachloride | TiCl4 | Other molecules | IR | 1 | 760 | 298.15 | 298.15-298.15 (1 T) | 500-6500 |
| Trichloroacetyl chloride | CCl3CClO | Other molecules | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 575-6500 |
| Trifluoroacetyl chloride | CF3COCl | Other molecules | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 550-6500 |
| Trifluoronitrosomethane | CF3NO | Other molecules | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 520-6500 |
| 1-Propanethiol | CH3(CH2)2SH | Sulfur-containing species | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 600-6500 |
| 2-Methyl-1-propanethiol | (CH3)2CHCH2SH | Sulfur-containing species | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 550-6500 |
| 2-Propanethiol | (CH3)2CH(HS) | Sulfur-containing species | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 580-6500 |
| Benzenethiol | C6H5SH | Sulfur-containing species | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 550-6500 |
| Carbon Disulfide | CS2 | Sulfur-containing species | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 600-6500 |
| Cyclohexanethiol | C6H11SH | Sulfur-containing species | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 600-6500 |
| Diethyl Sulfide | (CH3CH2)2S | Sulfur-containing species | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 560-6500 |
| Diethyl sulfate | (C2H5O)2SO2 | Sulfur-containing species | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 520-6500 |
| Dimethyl disulfide | S2(CH3)2 | Sulfur-containing species | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 600-6500 |
| Dimethyl sulfate | O=S=O(O2)(CH3)2 | Sulfur-containing species | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 525-6500 |
| Dimethyl sulfoxide | S=O(CH3)2 | Sulfur-containing species | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 575-6500 |
| Ethyl mercaptan | CH3CH2SH | Sulfur-containing species | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 585-6500 |
| Ethylene sulfide | CH2CH2S | Sulfur-containing species | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 560-6500 |
| Methanesulfonyl chloride | CH3SO2Cl | Sulfur-containing species | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 520-6500 |
| Methanethiol | CH3SH | Sulfur-containing species | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 600-6500 |
| Methyl isothiocyanate | CH3N=C=S | Sulfur-containing species | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 600-6500 |
| Perchloromethyl mercaptan | CCl3SCl | Sulfur-containing species | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 520-6500 |
| Propylene sulfide | C3H6S | Sulfur-containing species | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 550-6500 |
| Sulfuryl chloride | SO2Cl2 | Sulfur-containing species | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 525-6500 |
| Sulfuryl fluoride | SO2F2 | Sulfur-containing species | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 500-6500 |
| Tetrahydrothiophene | (CH2)4S | Sulfur-containing species | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 600-6500 |
| Thioglycol | HS(CH2)2OH | Sulfur-containing species | IR | 2 | 760 | 298.15, 323.15 | 298.15-323.15 (2 T) | 600-6500 |
| Thionyl fluoride | SOF2 | Sulfur-containing species | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 500-6500 |
| Thiophene | C4H4S | Sulfur-containing species | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 580-6500 |
| Thiophosgene | CCl2S | Sulfur-containing species | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 600-6500 |
| Thiophosphoryl chloride | SPCl3 | Sulfur-containing species | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 525-6500 |
| Trifluoromethyl Sulfur Pentafluoride | SF5CF3 | Sulfur-containing species | IR | 30 | 760 | 213, 243, 278, 298, 323 | 213-323 (5 T) | 599-2600 |
| tert-Butylmercaptan | (CH3)3CSH | Sulfur-containing species | IR | 3 | 760 | 278.15, 298.15, 323.15 | 278.15-323.15 (3 T) | 540-6500 |
