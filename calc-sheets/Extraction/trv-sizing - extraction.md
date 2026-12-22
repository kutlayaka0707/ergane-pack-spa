# Extraction: TRV Sizing - Ergane Base.xlsx

Generated from the workbook (formulas and cached example values) with extract_calc_sheet.py. Labels and units are read from the sheet layout: check them. Company know-how: keep it in the company pack.

## Sheet: Review Notes  (A1:G24)

- Thermal Relief Valve (TRV/TSV) Sizing (API 521 / API 520 / API 526) – Ergane base version: review notes
- This is the clean base of the thermal relief valve sizing form (API 521 thermal expansion, API 520 liquid sizing, API 526 designation). Corrections were limited to hard-coded values and units (green); method points are noted (amber). The original file in 'Calculation Forms' is unchanged.
- Legend
- Corrected · Error found and corrected in this base version (original shown in the cell comment / below).
- Check · Point to check or improve; calculation left as it was.
- Open issue · Error or gap found, not corrected automatically – needs an engineering decision.
- Cleaned · Project-specific data removed or replaced with a placeholder.
- # · Sheet · Cell · Type · Finding · Reference / source · Action in this version
- 1 · Cover · — · Cleaned · Cover sheet with project, client, PMC, EPC contractor, document number and revision block removed. · Sheet deleted.
- 2 · Liquid Relief (API520, 5.8) · H10 · Cleaned · References to the earlier project's design basis and document numbers replaced with the type of source. · Placeholders, example values kept.
- 3 · workbook · named ranges · Cleaned · 6858 dead named ranges inherited from an old template (broken, or linked to other projects' workbooks). · All removed; no formula used them.
- 4 · Liquid Relief (API520, 5.8) · G15 · Corrected · Internal diameter here hard-coded the 4" STD wall (6.02 mm) instead of using the wall thickness input (G32); it would stay wrong when the pipe size changes. · =G33. Original: =((G30*25.4)-(6.02*2))/1000
- 5 · Liquid Relief (API520, 5.8) · C23 · Corrected · The result sentence had the numbers typed in (137,3 barg, 17 °C); it would not follow a change of inputs. · Sentence now built from G20, G10 and G11.
- 6 · Liquid Relief (API520, 5.8) · C24 · Check · Class 150 MAWP 19.2 barg at 50 °C is the ASME B16.5 Group 1.1 value; confirm material group and the design temperature actually used. · ASME B16.5 Table 2-1.1 · Make flange class/rating an input.
- 7 · Liquid Relief (API520, 5.8) · F50 · Corrected · Unit of 'Pipe Diameter' said m3/s. · Unit changed to m.
- 8 · Liquid Relief (API520, 5.8) · G12 · Check · αv = 0.0012 1/°C is higher than typical kerosene/Jet A-1 values (about 0.0009–0.0010 1/°C at 15 °C) – conservative. ASTM D1655 is the fuel specification and does not give this property. · CRC Handbook of Aviation Fuel Properties (CRC Report 635, 2004); typical kerosene ≈ 0.00095–0.001 /°C · Change the reference to the CRC Handbook (or the fuel supplier's data).
- 9 · Liquid Relief (API520, 5.8) · G9 · Check · Initial pressure P1 is taken as maximum operating pressure minus 1 bar. For a blocked-in line the starting pressure is usually the pressure at blocking-in (e.g. pump shut-off or static head); a lower P1 slightly understates P2. · API 521 4.4.12 (thermal expansion of trapped liquid) · State the basis of P1.
- 10 · Liquid Relief (API520, 5.8) · G20 · Check · Pressure rise equation agrees with API 521: ΔP = [(αv − 3αl)ΔT − q·t/V] / [χ + d(2.5 − 2μ)/(2Eδ)]. · API 521 thermal expansion equation (blocked-in liquid) · None.
- 11 · Liquid Relief (API520, 5.8) · G51 · Check · Solar heat input uses the full circumference π·D·L. Solar radiation falls on the projected area D·L, so this overstates the heat by π (conservative). · API 521 4.4.12.3 – heat transfer rate · Keep (conservative) or use D·L and state it.
- 12 · Liquid Relief (API520, 5.8) · G54 · Check · A factor 1.3 multiplies the API 521 relief rate q = αv·φ/(1000·d·c); the standard equation has no such factor. If it is a design margin, label it. · API 521 Eq. (1); equation reproduced in scribd 'Thermal Relief PSV' for jet fuel · Make the margin an input with a label.
- 13 · Liquid Relief (API520, 5.8) · G68 · Check · API 520 Eq. (29) uses the upstream relieving pressure p1 = set pressure + allowable overpressure (G41). The form uses the set pressure (G39) – slightly conservative (larger area). · API 520 Part I, liquid sizing Eq. (29) · Use G41 for an exact result.
- 14 · Liquid Relief (API520, 5.8) · G70–G75 · Check · Required area 0.42 mm² is far below the smallest API 526 orifice (D, 71 mm² / 0.110 in²); API 521 notes that a DN 20 × DN 25 (NPS ¾ × 1) valve is commonly used for thermal relief alone. · API 526 Table 1; API 521 (thermal relief valve size note) · None.

## Sheet: Liquid Relief (API520, 5.8)  (A1:H117)

### Inputs (constants referenced by formulas)

| Cell | Label | Value | Unit |
|---|---|---|---|
| G10 | T1 , Initial Temperature | 46 | oC |
| G11 | T2 , Final Temperature | 63 | oC |
| G12 | αv , Cubic expansion Coefficient of JET A-1 | 0.0012 | 1/oC |
| G17 | µ , Poisson's Ratio | 0.3 |  |
| G18 | qll , Liquid Leakage Rate across the block valve seat | 0 | m3/s |
| G19 | t , Elapsed time for the leakage | 0 | s |
| G30 | Pipe Diameter | 4 | inch |
| G31 | Pipe Run Length | 50 | m |
| G35 | MAXIMUM OPERATING PRESSURE | 8 | barg |
| G43 | BACK PRESSURE | 0 | barg |
| G49 | Solar Radiation | 0.946 | kW/m2 |
| G52 | Liquid Density | 810 | kg/m3 |
| G63 | Kd , Coefficient of Discharge | 0.65 |  |
| G64 | Kw , Correction Factor due to Backpressure | 1 |  |
| G65 | Kc , Combination Correction Factor (for installations with a rupture disk) | 1 |  |
| G66 | Kv , Correction Factor due to Viscosity | 1 |  |

### Formulas (cell · label · formula · example value · reference)

| Cell | Label | Formula | Example | Reference |
|---|---|---|---|---|
| G9 | P1 , Initial Pressure [kPa] | `=(G35-1)*100` | 700 |  |
| G13 | αl , Linear expansion Coefficient of the metal wall [1/oC] | `=1.21*10^-5` | 1.21e-05 | (ASME B31.3; Table C-2) |
| G14 | X , Isothermal compressibility Coefficient of the liquid [1/kPa] | `=(14.5*10^-4)/1000` | 1.45e-06 | (See ASTM D1655) |
| G15 | d , Internal Pipe Diameter [m] | `=G33` | 0.08956 |  |
| G16 | E , Modulus of Elasticity for the metal wall at T2 temperature [kPa] | `=207*10^6` | 207000000 | (ASME B31.3; Table C-6) |
| G20 | P2 , Final Pressure [barg] | `=(G9+(((G11-G10)*(G12-3*G13)-(G18*G19/G34))/(G14+((G33/(2*G16*G32))*(2.5-2*G17)))))/100` | 137.298 | (See API 521; 4.4.12.4.1) |
| C23 | RESULT | `="The theoretical pressure due to thermal expansion is "&TEXT(G20,"0.0")&" barg for a "&TEXT(G11-G10,"0")&" °C temperature rise."` | The theoretical pressure due to thermal expansion is 137.3 barg for a 17 °C temperature rise. |  |
| G32 | δW , Pipe wall thickness [m] | `=6.02/1000` | 0.00602 |  |
| G33 | d , Internal Pipe Diameter [m] | `=((G30*25.4)/1000)-(G32*2)` | 0.08956 |  |
| G34 | V , Pipe Volume [m3] | `=(PI()*G33^2/4*G31)` | 0.314984 |  |
| G36 | MAXIMUM OPERATING PRESSURE with SAFETY MARGIN [barg] | `=G35+1` | 9 |  |
| G37 | DESIGN PRESSURE [barg] | `=G36/0.9` | 10 |  |
| G38 | MAXIMUM ALLOWABLE ACCUMULATED PRESSURE [barg] | `=G37*1.1` | 11 |  |
| G39 | SET PRESSURE [barg] | `=G37` | 10 |  |
| G40 | OVERPRESSURE [barg] | `=G41-G39` | 1 |  |
| G41 | RELIEVING PRESSURE [barg] | `=1.1*G39` | 11 |  |
| G42 | BLOWDOWN [barg] | `=G37-(0.92*G37)` | 0.8 |  |
| G48 | αv , Cubic expansion Coefficient of JET A-1 [1/oC] | `=G12` | 0.0012 |  |
| G50 | Pipe Diameter [m] | `=G30*25.4/1000` | 0.1016 |  |
| G51 | Heat Transfer Rate [Watt] | `=PI()*G50*G31*G49*1000` | 15097.5 |  |
| G53 | Heat Capacity [J/kgK] | `=2120` | 2120 |  |
| G54 | Volume Flow Rate [m3/s] | `=1.3*G48*G51/(1000*(G52/1000)*G53)` | 1.37154e-05 |  |
| G55 | Volume Flow Rate [L/h] | `=G54*3600*1000` | 49.3754 |  |
| G56 | Volume Flow Rate [L/min] | `=G55/60` | 0.822924 |  |
| G62 | Q , Flow Rate (L/min) [L/min] | `=G56` | 0.822924 |  |
| G67 | GI , Specific Gravity @Flowing Temperature | `=G52/1000` | 0.81 |  |
| G68 | P1 , Upstream Relieving Pressure (kPag) [kPag] | `=G39*100` | 1000 |  |
| G69 | P2 , Total Backpressure (kPag) [kPag] | `=G43*100` | 0 |  |
| G70 | A , Required Effective Discharge Area (mm2) [mm2] | `=((11.78*G62)/(G63*G64*G65*G66))*SQRT((G67/(G68-G69)))` | 0.424457 | (See API 520; Eq.29) |
| G71 | A , Required Effective Discharge Area (in2) [in2] | `=0.001550003*G70` | 0.00065791 |  |

### Hard-coded numbers inside formulas (candidates for named inputs with a source)

- G13 (αl , Linear expansion Coefficient of the metal wall): 1.21
- G14 (X , Isothermal compressibility Coefficient of the liquid): 14.5
- G16 (E , Modulus of Elasticity for the metal wall at T2 temperature): 207
- G20 (P2 , Final Pressure): 2.5
- G32 (δW , Pipe wall thickness): 6.02
- G33 (d , Internal Pipe Diameter): 25.4
- G37 (DESIGN PRESSURE): 0.9
- G38 (MAXIMUM ALLOWABLE ACCUMULATED PRESSURE): 1.1
- G41 (RELIEVING PRESSURE): 1.1
- G42 (BLOWDOWN): 0.92
- G50 (Pipe Diameter): 25.4
- G53 (Heat Capacity): 2120
- G54 (Volume Flow Rate): 1.3
- G55 (Volume Flow Rate): 3600
- G56 (Volume Flow Rate): 60
- G70 (A , Required Effective Discharge Area (mm2)): 11.78
- G71 (A , Required Effective Discharge Area (in2)): 0.001550003

