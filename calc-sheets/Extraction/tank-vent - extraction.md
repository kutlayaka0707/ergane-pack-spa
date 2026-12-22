# Extraction: Tank Vent - Ergane Base.xlsx

Generated from the workbook (formulas and cached example values) with extract_calc_sheet.py. Labels and units are read from the sheet layout: check them. Company know-how: keep it in the company pack.

## Sheet: Review Notes  (A1:G27)

- Tank Venting (API 2000) and Frangible Roof Check (API 650) – Ergane base version: review notes
- This is the clean base of the tank venting form (API 2000 7th ed.) with the frangible-roof check (API 650 Annex F / 5.10.2.6). One tank is kept as the worked example. Hard-coded values were turned into formulas where the standard gives one (green); one gap needs a decision (red). The original file in 'Calculation Forms' is unchanged.
- Legend
- Corrected · Error found and corrected in this base version (original shown in the cell comment / below).
- Check · Point to check or improve; calculation left as it was.
- Open issue · Error or gap found, not corrected automatically – needs an engineering decision.
- Cleaned · Project-specific data removed or replaced with a placeholder.
- # · Sheet · Cell · Type · Finding · Reference / source · Action in this version
- 1 · Cover, Vent Calculation-2/-3/-4 · — · Cleaned · Cover sheet (project/client data, revision block) and three copies of the calculation for other tank groups removed. · One calculation sheet kept as the template.
- 2 · workbook · named ranges · Cleaned · 337 dead named ranges inherited from an old template. · All removed; no formula used them.
- 3 · Tanks Info, Vent Calculation · header blocks · Cleaned · Company name, project number, document number, issue date and broken logo formulas (showing a VALUE error) in the page headers. · Replaced with [Company] / [Project No.] / [Document No.]; date cleared.
- 4 · Tanks Info · rows 8–24 · Cleaned · 17 project tanks (TK-5 … TK-33) listed. · One example tank (TK-01, Jet A-1) kept; other rows cleared.
- 5 · Vent Calculation · G9 · Cleaned · Project tank tags, site name and flow sources replaced with example labels. · Example values kept.
- 6 · Vent Calculation · C153 · Check · Vendor vent capacities (Groth, Kito, Protego) are from the earlier project's selection. · Labelled as example vendor data, replace with the selected vendor's certified flow curves.
- 7 · Vent Calculation · G146 · Corrected · Heat input Q was typed in as 4 129 700 W. That value applies only for wetted area ≥ 260 m² and design pressure ≤ 7 kPa (0.07 barg). · API 2000 7th ed. Table 3 (heat input vs wetted area), SI values as reproduced in Chemical Engineering, Jan 2010 (fire-relief article) · Formula for all ranges of Table 3, result unchanged for the example (459 m², 2 kPa). Original: 4129700
- 8 · Vent Calculation · G144 · Open issue · For wetted area < 260.5 m² the formula points to L142, which is empty – the required emergency capacity would show 0 for small tanks. Table 5/7 values (hexane basis) are not in the sheet. · API 2000 7th ed. 3.3.3.3.4, Tables 5 and 7 · Add Table 7 with interpolation (or always use Equation 14 with the Table 3 heat input).
- 9 · Vent Calculation · G140 · Check · The applicability test compares ATWS > 260 and returns the dropdown helper cells G196/G197 – the logic and wording are hard to follow. · Rewrite as a plain Yes/No with the reason.
- 10 · Vent Calculation · G123 · Check · C-factor 4 / 3 / 2.5 applies only when the vapour pressure is similar to hexane AND the average storage temperature is below 25 °C. For higher or unknown vapour pressure, or storage ≥ 25 °C, C = 6.5 / 5 / 4. Jet A-1 normally qualifies, but the condition is not checked. · API 2000 7th ed. Table 2 (C-factor) – summary in 'Sizing Tank Blanketing API 2000 7th Edition' (pdfcoffee.com) · Add vapour pressure and storage temperature inputs.
- 11 · Vent Calculation · G128 · Check · Annex A thermal values (338 and 203 Nm³/h) are typed from Tables A.3 for this tank size; they do not update when the capacity changes. · API 2000 7th ed. Annex A, Table A.3 · Recommend a lookup table.
- 12 · Vent Calculation · G93 · Corrected · The 'Therefore' rows took the calculated width/projection without applying the maximum allowed in the line above (wh ≤ 300 mm, a1 ≤ ta·250/√Fy, a2 ≤ wc). · API 650 13th ed. Annex F, Figure F.2 (participating areas) · MIN() applied in G93, G102, G105, example result unchanged. Originals: =G91, =G100, =G103
- 13 · Vent Calculation · G95 · Check · Shell thickness at the roof junction (tc) is set equal to the roof plate thickness (G23). It should be the top shell course (or compression ring) thickness. · API 650 13th ed. Figure F.2 · Link tc to the top shell course thickness.
- 14 · Vent Calculation · G84 · Check · DLS is the weight of the shell only. API 650 defines it as the weight of the shell and any framing (not roof plates) supported by the shell and roof – adding framing increases the frangibility limit. · API 650 5.10.2.6 a.5; formula A = DLS/(2π·Fy·tanθ) (eng-tips thread 338992) · Include rafters/framing weight when known.
- 15 · Vent Calculation · H73 · Corrected · References said 'API 650 (7th Ed.)'. The current edition is the 13th (March 2020, with addenda). · api.org – API Standard 650, 13th Ed. · Edition corrected in H73–H78, H82, check clause numbers against your copy.
- 16 · Vent Calculation · G43 · Check · Air temperature for fire exposure (473 K) is entered but not used in any formula. · Remove or use.
- 17 · Vent Calculation · G124–G135, G150 · Check · Normal venting (Vop = Vpf for non-volatile liquids, Vip = Vpe, VOT = Y·Vtk^0.9·Ri, VIT = C·Vtk^0.7·Ri) and emergency Eq. 14 (q = 906.6·Q·F/L·√(T/M)) agree with API 2000 7th ed.; Annex A factors 0.94 / 1.01 agree with Table A.1. · API 2000 7th ed. 3.3.2, 3.3.3, Annex A · None.

## Sheet: Tanks Info  (A1:P35)

### Inputs (constants referenced by formulas)

| Cell | Label | Value | Unit |
|---|---|---|---|
| G8 | Theoritical Diameter – row 1 | 16 | m |
| H8 | Theoritical Height – row 1 | 9.95 | m |

### Formulas (cell · label · formula · example value · reference)

| Cell | Label | Formula | Example | Reference |
|---|---|---|---|---|
| F8 | Nominal Capacity – row 1 [m3] | `=(PI()*G8^2/4)*H8` | 2000.57 |  |
| K8 | Maximum Emptying Rate – row 1 [m3/h] | `=180+672` | 852 |  |

### Hard-coded numbers inside formulas (candidates for named inputs with a source)

- K8 (Maximum Emptying Rate – row 1): 180, 672

## Sheet: Vent Calculation  (A1:L202)

### Inputs (constants referenced by formulas)

| Cell | Label | Value | Unit |
|---|---|---|---|
| G9 | Tank identification | TK-01 (example) | - |
| G22 | Roof Slope | 6 | degrees |
| G23 | Roof thickness close to shell | 6 | mm |
| J25 | Top curb angle dimensions | 100 |  |
| K25 | Top curb angle dimensions | 100 |  |
| L25 | Top curb angle dimensions | 10 |  |
| G31 | Density of Shell Course | 7850 | kg/m3 |
| G32 | Shell Insulation Thickness | 0 | mm |
| G33 | Shell Course Wall Thk 01 | 8 | mm |
| G34 | Shell Course Wall Thk 02 | 8 | mm |
| G35 | Shell Course Wall Thk 03 | 8 | mm |
| G36 | Shell Course Wall Thk 04 | 8 | mm |
| G37 | Shell Course Wall Thk 05 | 8 | mm |
| G38 | Shell Course Wall Thk 06 | 8 | mm |
| G39 | Shell Course Wall Thk 07 | 8 | mm |
| G40 | Shell Course Wall Thk 08 | 8 | mm |
| G49 | Liquid Type | Nonvolatile Liquid | - |
| G50 | Latitude | Between 42° and 58° | - |
| G51 | The fluid properties are similar to those of hexane | No | - |
| G56 | h , Inside Heat-Transfer Coefficient | 4 | W/m²K |
| G57 | λIN , Thermal Conductivity | 0.126 | W/mK |
| G86 | Fy , Yield Strength | 235 | MPa |
| G92 | Maximum Allowable wh | 300 | mm |
| G128 | VIT , Venting Requirement (thermal) | 338 | Nm³/h |
| G137 | VOT , Venting Requirement (thermal) | 203 | Nm³/h |
| G143 | F , Environmental Factor | 1 |  |
| G147 | L , Latent Heat of Vaporization | 330000 | J/Kg |
| G148 | T , Absolute Temperature for Emergency Venting | 436.15 | K |
| G149 | M , Jet A-1 Molecular Weight | 158.6 | kg/kmol |
| G196 | No, Not in compliance | Applicable |  |
| G197 | Applicable | Not Applicable |  |

Cross-sheet references: Tanks Info!E8, Tanks Info!F8, Tanks Info!G8, Tanks Info!H8, Tanks Info!I8, Tanks Info!J8, Tanks Info!K8, Tanks Info!L8, Tanks Info!M8

### Formulas (cell · label · formula · example value · reference)

| Cell | Label | Formula | Example | Reference |
|---|---|---|---|---|
| H6 | INPUTS [TANK NO] | `=G9` | TK-01 (example) |  |
| G10 | Maximum Emptying Rate [m³/h] | `='Tanks Info'!K8` | 852 |  |
| G11 | Maximum Filling Rate [m³/h] | `='Tanks Info'!L8` | 480 |  |
| G12 | Tank Diameter [m] | `='Tanks Info'!G8` | 16 |  |
| G13 | Tank Height [m] | `='Tanks Info'!H8` | 9.95 |  |
| G14 | Tank Capacity - Nominal [m³] | `='Tanks Info'!F8` | 2000.57 |  |
| G15 | Design Pressure [kPa] | `=0.1*'Tanks Info'!I8` | 2 |  |
| G16 | Design Vacuum [kPa] | `=0.1*'Tanks Info'!J8` | 0.25 |  |
| G17 | Insulation (Yes/No) [-] | `='Tanks Info'!M8` | No |  |
| G20 | ATWS, Wetted Area [m2] | `=(IF(G13>9.14,9.14,G13))*PI()*G12` | 459.427 | API 2000 (Ed.2020); Table 5,6,7 |
| G27 | Compression ring vertical leg [mm] | `=$J$25` | 100 |  |
| G28 | Compression ring horizontal leg [mm] | `=$K$25` | 100 |  |
| G29 | Compression ring thickness [mm] | `=$L$25` | 10 |  |
| G41 | Average Wall Thickness of Shell Courses [mm] | `=SUM(G33:G40)/8` | 8 |  |
| G48 | Product Stored [-] | `='Tanks Info'!E8` | Jet A-1 |  |
| G55 | lIN , Insulation Thickness [m] | `=G32/1000` | 0 |  |
| G58 | Ri , Reduction Factor | `=1/(1+(G56*G55/G57))` | 1 | API 2000 (Ed.2020); 3.3.2.4 |
| H71 | FRANGIBILITY CHECK [TANK NO] | `=G9` | TK-01 (example) |  |
| G82 | Af , Calculated required cross-sectional area for frangibility [mm2] | `=G85/(2*PI()*G86*G87)` | 1984.75 | API 650 (13th Ed., 2020); 5.10.2.6.a.5 |
| G83 | Average Wall Thickness of Shell Courses [mm] | `=G41` | 8 |  |
| G84 | DLS,Th , Theoretical Weight of Shell Courses [kg] | `=PI()*G12*G13*G41/1000*G31` | 31408.9 |  |
| G85 | DLS,Th , Theoretical Weight of Shell Courses [N] | `=G84*9.80665` | 308016 |  |
| G87 | Roof Angle [tanθ] | `=TAN(G22*PI()/180)` | 0.105104 |  |
| G88 | Ad=Ar+As+Ac , Calculated total available area [mm2] | `=G94+G98+G106` | 3308.48 |  |
| G89 | Rc , Tank Radius [mm] | `=1000*(G12/2)` | 8000 |  |
| G90 | R2=Rc/sinθ [mm] | `=G89/SIN(RADIANS(G22))` | 76534.2 |  |
| G91 | wh=0.3√(R2.th) where th: roof thickness [mm] | `=0.3*SQRT(G90*G23)` | 203.294 |  |
| G93 | Therefore wh [mm] | `=MIN(G91,G92)` | 203.294 |  |
| G94 | Available Area From Roof, Ar = th.wh [mm] | `=G93*G23` | 1219.76 |  |
| G95 | Shell thickness close to roof, tc [mm] | `=G23` | 6 |  |
| G96 | wc=0.6√(Rc.tc) [mm] | `=0.6*SQRT(G89*G95)` | 131.453 |  |
| G97 | Distance from top of angle to top of shell, b [mm] | `=G28` | 100 |  |
| G98 | Available area from shell, As=(wc-b).tc [mm] | `=(G96-G97)*G95` | 188.72 |  |
| G99 | Compression Ring Thickness, ta [mm] | `=G29` | 10 |  |
| G100 | Horizontal Projection of Angle, a1 [mm] | `=G27-G29` | 90 |  |
| G101 | Maximum Allowable Horizontal Projection of Angle, a1=ta*250/√(Fy) [mm] | `=G99*250/SQRT(G86)` | 163.082 |  |
| G102 | Therefore a1 [mm] | `=MIN(G100,G101)` | 90 |  |
| G103 | Vertical Projection of Angle, a1 [mm] | `=G27` | 100 |  |
| G104 | Maximum Allowable Vertical Projection of Angle, a2=wc [mm] | `=G96` | 131.453 |  |
| G105 | Therefore a2 [mm] | `=MIN(G103,G104)` | 100 |  |
| G106 | Available area from compression ring, Ac=(a1+a2).ta [mm] | `=(G102+G105)*G99` | 1900 |  |
| H120 | OUTPUTS [TANK NO] | `=G9` | TK-01 (example) |  |
| G123 | C Factor | `=IF(G50="Below 42°",4,IF(G50="Between 42° and 58°",3,2.5))` | 3 | API 2000 (Ed.2020); 3.3.2.3.3; Table 2 |
| G124 | Vip , Venting Requirement (air) [Nm³/h] | `=G10` | 852 | API 2000 (Ed.2020); 3.3.2.2.2; Equation 5 |
| G125 | VIT , Venting Requirement (thermal) [Nm³/h] | `=G123*(G14^0.7)*G58` | 613.661 | API 2000 (Ed.2020); 3.3.2.3.3; Equation 9 |
| G126 | VI , Total Required Venting Capacity [Nm³/h] | `=G124+G125` | 1465.66 |  |
| G127 | Vip , Venting Requirement (air) [Nm³/h] | `=0.94*G10` | 800.88 | API 2000 (Ed.2020); Annex A; Table A.1 |
| G129 | VI , Total Required Venting Capacity [Nm³/h] | `=G127+G128` | 1138.88 | Vacuum: Inbreathing (Annex A) |
| G131 | Correction Factor | `=IF(G49="Volatile Liquid",2,1)` | 1 | API 2000 (Ed.2020); 3.3.2.2.1 |
| G132 | Y Factor | `=IF(G50="Below 42°",0.32,IF(G50="Between 42° and 58°",0.25,0.2))` | 0.25 | API 2000 (Ed.2020); 3.3.2.3.2; Table 1 |
| G133 | Vop , Venting Requirement (air) [Nm³/h] | `=G131*G11` | 480 | API 2000 (Ed.2020); 3.3.2.2.1; Equation 1 |
| G134 | VOT , Venting Requirement (thermal) [Nm³/h] | `=G132*(G14^0.9)*G58` | 233.872 | API 2000 (Ed.2020); 3.3.2.3.2; Equation 7 |
| G135 | VO , Total Required Venting Capacity [Nm³/h] | `=G133+G134` | 713.872 |  |
| G136 | Vop , Venting Requirement (air) [Nm³/h] | `=1.01*G11` | 484.8 | API 2000 (Ed.2020); Annex A; Table A.1 |
| G138 | VO , Total Required Venting Capacity [Nm³/h] | `=G136+G137` | 687.8 | Pressure: Outbreathing (Annex A) |
| G140 | Tank Emergency Venting Requirement for Fire Exposure | `=IF(G142>260,G197,G196)` | Not Applicable | API 2000 (Ed.2020); Equation 16 (For services similar to Hexane) |
| G141 | H , Tank Fill Height (Max 9,14m) [m] | `=G13` | 9.95 | See API 2000; 3.3.3.3 |
| G142 | ATWS , Wetted Surface Area [m2] | `=G20` | 459.427 |  |
| G144 | q , Required Venting Capacity [Nm³/h] | `=G143*IF(G142<260.5,L142,19910)` | 19910 | API 2000 (Ed.2020); 3.3.3.3.4; Table 5, Table 7 |
| G146 | Q , Heat Input from Fire Exposure [W] | `=IF(G142<18.6,63150*G142,IF(G142<93,224200*G142^0.566,IF(G142<260,630400*G142^0.338,IF(G15<=7,4129700,43200*G142^0.82))))` | 4129700 | API 2000 (Ed.2020); Table 3 |
| G150 | q , Required Venting Capacity [Nm³/h] | `=906.6*(G146*G143/(G147))*((G148/G149)^0.5)` | 18814.2 | API 2000 (Ed.2020); 3.3.3.3.2; Equation 14 |
| G152 | Total Required Outbreathing Vent Capacity [Nm³/h] | `=G135` | 713.872 |  |
| G156 | Total Required Inbreathing Vent Capacity [Nm³/h] | `=G126` | 1465.66 |  |
| G165 | Total Required Emergency Vent Capacity [Nm³/h] | `=IF(G51="No",G150,G144)` | 18814.2 | (Eq.14 was taken into account) |

### Hard-coded numbers inside formulas (candidates for named inputs with a source)

- G15 (Design Pressure): 0.1
- G16 (Design Vacuum): 0.1
- G20 (ATWS, Wetted Area): 9.14
- G85 (DLS,Th , Theoretical Weight of Shell Courses): 9.80665
- G87 (Roof Angle): 180
- G91 (wh=0.3√(R2.th) where th: roof thickness): 0.3
- G96 (wc=0.6√(Rc.tc)): 0.6
- G101 (Maximum Allowable Horizontal Projection of Angle, a1=ta*250/√(Fy)): 250
- G123 (C Factor): 2.5
- G125 (VIT , Venting Requirement (thermal)): 0.7
- G127 (Vip , Venting Requirement (air)): 0.94
- G132 (Y Factor): 0.2, 0.25, 0.32
- G134 (VOT , Venting Requirement (thermal)): 0.9
- G136 (Vop , Venting Requirement (air)): 1.01
- G140 (Tank Emergency Venting Requirement for Fire Exposure): 260
- G144 (q , Required Venting Capacity): 19910, 260.5
- G146 (Q , Heat Input from Fire Exposure): 0.338, 0.566, 0.82, 18.6, 224200, 260, 4129700, 43200, 630400, 63150, 93
- G150 (q , Required Venting Capacity): 0.5, 906.6

