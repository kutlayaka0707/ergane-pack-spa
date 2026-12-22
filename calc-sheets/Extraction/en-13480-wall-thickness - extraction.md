# Extraction: EN 13480 Wall Thickness - Ergane Base.xlsx

Generated from the workbook (formulas and cached example values) with extract_calc_sheet.py. Labels and units are read from the sheet layout: check them. Company know-how: keep it in the company pack.

## Sheet: Review Notes  (A1:G18)

- EN 13480-3 Straight Pipe Wall Thickness – Ergane base version: review notes
- This is the clean base of the EN 13480-3 straight-pipe wall thickness form (clause 6.1). Two formula errors were corrected (green); the example now gives a higher, correct design stress for 11CrMo9-10. The original file in 'Calculation Forms' is unchanged.
- Legend
- Corrected · Error found and corrected in this base version (original shown in the cell comment / below).
- Check · Point to check or improve; calculation left as it was.
- Open issue · Error or gap found, not corrected automatically – needs an engineering decision.
- Cleaned · Project-specific data removed or replaced with a placeholder.
- # · Sheet · Cell · Type · Finding · Reference / source · Action in this version
- 1 · Wall Thickness Calculation · F12 · Corrected · Ambient material data (ReH, Rm, Rp0.2, Rp1.0) used VLOOKUP with approximate match (TRUE) on an unsorted text list and a range ending at row 46. It returned another material's values: for 'A335 P22 Equivalent' (11CrMo9-10) it gave ReH 205 / Rm 510 MPa instead of 355 / 540 MPa. With other materials this can give an UNCONSERVATIVE design stress. · Excel VLOOKUP approximate match needs a sorted first column; material data per EN 10216-2/-5 (Material_Ambient sheet) · Exact match (0) over the full table B5:Q174 in F10, F12–F15. Original F12: =VLOOKUP($C$3,Material_Ambient!$B$5:$Q$46,4,TRUE())
- 2 · Wall Thickness Calculation · F19 · Corrected · The nested IF used '35>F10>=30'. Excel evaluates this as (35>F10)>=30, i.e. TRUE>=30, which is always TRUE – so for every material with A ≥ 30 % the 30–35 % formula was used, never the A ≥ 35 % one. · EN 13480-3 clause 5.2.2 (austenitic steels): A ≥ 35 %: f = Rp1.0t/1.5; 30 % ≤ A < 35 %: f = min(Rp1.0t/1.5; Rm/2.4) – summary in alleima.com 'European standard' pressure calculations · =IF(F10<30,F20,IF(F10<35,F22,F21)). Original: =IF(F10<30,F20,IF(35>F10>=30,F22,F21))
- 3 · Wall Thickness Calculation · F21 · Check · For A ≥ 35 % EN 13480-3 also allows f = max(Rp1.0t/1.5; min(Rp1.0t/1.2; Rm,t/3)) when Rm at temperature is known. The form uses only Rp1.0t/1.5 – conservative. · EN 13480-3 clause 5.2.2 · Optional: add Rm,t column to Material_Temperature to use the higher allowable.
- 4 · Wall Thickness Calculation · F20 · Check · For steels other than austenitic EN 13480-3 gives f = min(ReH,t/1.5; Rm/2.4) with ReH,t (or Rp0.2,t) at calculation temperature. The extra term with ambient ReH/1.5 is conservative and normally not needed. · EN 13480-3 clause 5.2.1 · Kept (conservative).
- 5 · Wall Thickness Calculation · F6 · Check · Design temperature must be typed exactly as a table header ('150 °C' with a line break) and only 50 °C steps exist. EN 13480-3 allows linear interpolation between tabulated temperatures; otherwise use the next higher tabulated temperature. · EN 13480-3 clause 5 / EN 10216 tables · Recommend a numeric temperature input with interpolation when the form becomes an Ergane module.
- 6 · Wall Thickness Calculation · F10 · Check · Elongation is taken from the longitudinal column (l). Material standards give lower transverse values (t); EN 13480-3 refers to the minimum elongation of the material standard – check which applies for the product form. · EN 13480-3 clause 5.2; EN 10216-2/-5 tables · Confirm l or t value for pipes.
- 7 · Wall Thickness Calculation · F25, F26, F36 · Check · Wall thickness equations agree with EN 13480-3 6.1: e = pc·Do/(2fz+pc) for Do/Di ≤ 1.7 and e = Do/2·(1−√((fz−pc)/(fz+pc))) above; ordered thickness = (e + c0 + c2)/(1 − c1%). · EN 13480-3 clause 6.1 (eq. 6.1-1, 6.1-3), clause 4.3 tolerances · None.
- 8 · WT-Compare · B5, B7 · Cleaned · Row labels were in Turkish ('En Yakın Üst/Alt Değer'). · Translated to English.

## Sheet: Wall Thickness Calculation  (A1:F39)

### Inputs (constants referenced by formulas)

| Cell | Label | Value | Unit |
|---|---|---|---|
| C3 | Material | Alloy Steel, ASTM A335 P22 Equivalent | DN |
| E3 | Material | 100 | DN |
| F6 | Design Temperature | 150 °C | oC |
| F7 | Design Pressure | 40 | Bar |
| F28 | Joint Coefficient | 1 | - |
| F30 | Corrosion/Erosion, Tolerance | 1.5 | mm |
| F31 | Manufacturing Tolerance | 12.5 | % |
| F32 | Thinning Tolerance | 0 | mm |

Cross-sheet references: Material_Temperature!B10, Material_Temperature!B11, Material_Temperature!B12, Material_Temperature!B13, Material_Temperature!B14, Material_Temperature!B15, Material_Temperature!B16, Material_Temperature!B17, Material_Temperature!B18, Material_Temperature!B19, Material_Temperature!B20, Material_Temperature!B21, Material_Temperature!B22, Material_Temperature!B23, Material_Temperature!B24, Material_Temperature!B25, Material_Temperature!B26, Material_Temperature!B27, Material_Temperature!B28, Material_Temperature!B29, Material_Temperature!B3, Material_Temperature!B30, Material_Temperature!B31, Material_Temperature!B32, Material_Temperature!B33, Material_Temperature!B34, Material_Temperature!B35, Material_Temperature!B36, Material_Temperature!B37, Material_Temperature!B38, Material_Temperature!B39, Material_Temperature!B4, Material_Temperature!B40, Material_Temperature!B41, Material_Temperature!B42, Material_Temperature!B43, Material_Temperature!B44, Material_Temperature!B45, Material_Temperature!B46, Material_Temperature!B47, Material_Temperature!B48, Material_Temperature!B49, Material_Temperature!B5, Material_Temperature!B50, Material_Temperature!B51, Material_Temperature!B52, Material_Temperature!B53, Material_Temperature!B54, Material_Temperature!B55, Material_Temperature!B56, Material_Temperature!B57, Material_Temperature!B58, Material_Temperature!B59, Material_Temperature!B6, Material_Temperature!B60, Material_Temperature!B61, Material_Temperature!B62, Material_Temperature!B63, Material_Temperature!B64, Material_Temperature!B65, Material_Temperature!B66, Material_Temperature!B67, Material_Temperature!B7, Material_Temperature!B8, Material_Temperature!B9, Material_Temperature!F2, Material_Temperature!G2, Material_Temperature!H2, Material_Temperature!I2, Material_Temperature!J2, Material_Temperature!K2, Material_Temperature!L2, Material_Temperature!M2, Pipe_Geometry!B10, Pipe_Geometry!B11, Pipe_Geometry!B12, Pipe_Geometry!B13, Pipe_Geometry!B14, Pipe_Geometry!B15, Pipe_Geometry!B16, Pipe_Geometry!B17, Pipe_Geometry!B18, Pipe_Geometry!B19, Pipe_Geometry!B2, Pipe_Geometry!B20, Pipe_Geometry!B21, Pipe_Geometry!B22, Pipe_Geometry!B23, Pipe_Geometry!B24, Pipe_Geometry!B25, Pipe_Geometry!B26, Pipe_Geometry!B27, Pipe_Geometry!B28, Pipe_Geometry!B29, Pipe_Geometry!B3, Pipe_Geometry!B4, Pipe_Geometry!B5, Pipe_Geometry!B6, Pipe_Geometry!B7, Pipe_Geometry!B8, Pipe_Geometry!B9, Pipe_Geometry!C10, Pipe_Geometry!C11, Pipe_Geometry!C12, Pipe_Geometry!C13, Pipe_Geometry!C14, Pipe_Geometry!C15, Pipe_Geometry!C16, Pipe_Geometry!C17, Pipe_Geometry!C18, Pipe_Geometry!C19, Pipe_Geometry!C2, Pipe_Geometry!C20, Pipe_Geometry!C21, Pipe_Geometry!C22, Pipe_Geometry!C23, Pipe_Geometry!C24, Pipe_Geometry!C25, Pipe_Geometry!C26, Pipe_Geometry!C27, Pipe_Geometry!C28, Pipe_Geometry!C29, Pipe_Geometry!C3, Pipe_Geometry!C4, Pipe_Geometry!C5, Pipe_Geometry!C6, Pipe_Geometry!C7, Pipe_Geometry!C8, Pipe_Geometry!C9

### Formulas (cell · label · formula · example value · reference)

| Cell | Label | Formula | Example | Reference |
|---|---|---|---|---|
| F8 | Design Pressure [Mpa] | `=F7/10` | 4 |  |
| F10 | Elongation [% Steel] | `=VLOOKUP($C$3,Material_Ambient!$B$5:$Q$174,8,0)` | 20 |  |
| F12 | Upper Yield Strength [Mpa] | `=VLOOKUP($C$3,Material_Ambient!$B$5:$Q$174,4,0)` | 355 |  |
| F13 | Tensile Strength [Mpa] | `=VLOOKUP($C$3,Material_Ambient!$B$5:$Q$174,7,0)` | 540 |  |
| F14 | 0,2% Proof Strength [Mpa] | `=VLOOKUP($C$3,Material_Ambient!$B$5:$Q$174,4,0)` | 355 |  |
| F15 | 1,0% Proof Strength [Mpa] | `=VLOOKUP($C$3,Material_Ambient!$B$5:$Q$174,5,0)` | 0 |  |
| F17 | 0,2% Proof Strength [Mpa] | `=INDEX(Material_Temperature!$F$3:$M$67,MATCH('Wall Thickness Calculation'!$C$3,Material_Temperature!$B$3:$B$67,0),MATCH('Wall Thickness Calculation'!$F$6,Material_Temperature!$F$2:$M$2,0))` | 312 |  |
| F18 | 1,0% Proof Strength [Mpa] | `=INDEX(Material_Temperature!$N$3:$U$67,MATCH('Wall Thickness Calculation'!$C$3,Material_Temperature!$B$3:$B$67,0),MATCH('Wall Thickness Calculation'!$F$6,Material_Temperature!$F$2:$M$2,0))` | 0 |  |
| F19 | Design Stress [Mpa] | `=IF(F10<30,F20,IF(F10<35,F22,F21))` | 208 |  |
| F20 | Design Stress, A < 30% [Mpa] | `=MIN(F12/1.5,F17/1.5,F13/2.4)` | 208 |  |
| F21 | Design Stress, A ≥ 35% [Mpa] | `=F18/1.5` | 0 |  |
| F22 | Design Stress, 35% > A≥ 30% [Mpa] | `=MIN(F18/1.5,F13/2.4)` | 0 |  |
| F24 | Outside Diameter [mm] | `=VLOOKUP(E3,Pipe_Geometry!B2:C29,2,0)` | 114.3 |  |
| F25 | Nominal Wall Thickness, Do/Di ≤ 1.7 [mm] | `=F8*F24/(2*F19*F28+F8)` | 1.08857 |  |
| F26 | Nominal Wall Thickness, Do/Di > 1.7 [mm] | `=F24/2*(1-SQRT((F19*F28-F8)/(F19*F28+F8)))` | 1.08867 |  |
| F27 | Outer and Inner Diameter Ratio [-] | `=F24/(F24-2*F25)` | 1.01942 |  |
| F35 | Analyzed Wall Thickness [mm] | `=IF(F27>1.7,F26,F25)` | 1.08857 |  |
| F36 | Minimum Required Thickness of the Pipe Wall [mm] | `=(F35+F30+F32)*100/(100-F31)` | 2.95837 |  |

### Hard-coded numbers inside formulas (candidates for named inputs with a source)

- F19 (Design Stress): 30, 35
- F20 (Design Stress, A < 30%): 1.5, 2.4
- F21 (Design Stress, A ≥ 35%): 1.5
- F22 (Design Stress, 35% > A≥ 30%): 1.5, 2.4
- F35 (Analyzed Wall Thickness): 1.7

## Sheet: Pipe_Geometry  (A1:BI29)

(no formulas – data or text sheet)

## Sheet: WT-Compare  (A1:AD7)

### Inputs (constants referenced by formulas)

| Cell | Label | Value | Unit |
|---|---|---|---|
| D4 | DN | 6 |  |
| E4 | DN | 8 |  |
| F4 | DN | 10 |  |
| G4 | DN | 15 |  |
| H4 | DN | 20 |  |
| I4 | DN | 25 |  |
| J4 | DN | 32 |  |
| K4 | DN | 40 |  |
| L4 | DN | 50 |  |
| M4 | DN | 65 |  |
| N4 | DN | 80 |  |
| O4 | DN | 100 |  |
| P4 | DN | 125 |  |
| Q4 | DN | 150 |  |
| R4 | DN | 200 |  |
| S4 | DN | 250 |  |
| T4 | DN | 300 |  |
| U4 | DN | 350 |  |
| V4 | DN | 400 |  |
| W4 | DN | 450 |  |
| X4 | DN | 500 |  |
| Y4 | DN | 550 |  |
| Z4 | DN | 600 |  |
| AA4 | DN | 650 |  |
| AB4 | DN | 700 |  |
| AC4 | DN | 750 |  |
| AD4 | DN | 800 |  |
| C6 | SCH | 40 |  |

Cross-sheet references: Pipe_Geometry!AP10, Pipe_Geometry!AP11, Pipe_Geometry!AP12, Pipe_Geometry!AP13, Pipe_Geometry!AP14, Pipe_Geometry!AP15, Pipe_Geometry!AP16, Pipe_Geometry!AP17, Pipe_Geometry!AP18, Pipe_Geometry!AP19, Pipe_Geometry!AP20, Pipe_Geometry!AP21, Pipe_Geometry!AP22, Pipe_Geometry!AP23, Pipe_Geometry!AP24, Pipe_Geometry!AP25, Pipe_Geometry!AP26, Pipe_Geometry!AP27, Pipe_Geometry!AP28, Pipe_Geometry!AP29, Pipe_Geometry!AP3, Pipe_Geometry!AP4, Pipe_Geometry!AP5, Pipe_Geometry!AP6, Pipe_Geometry!AP7, Pipe_Geometry!AP8, Pipe_Geometry!AP9, Pipe_Geometry!AR2, Pipe_Geometry!AS2, Pipe_Geometry!AT2, Pipe_Geometry!AU2, Pipe_Geometry!AV2, Pipe_Geometry!AW2, Pipe_Geometry!AX2, Pipe_Geometry!AY2, Pipe_Geometry!AZ2, Pipe_Geometry!BA2, Pipe_Geometry!BB2, Pipe_Geometry!BC2, Pipe_Geometry!BD2, Pipe_Geometry!BE2, Pipe_Geometry!BF2, Pipe_Geometry!BG2, Pipe_Geometry!BH2, Pipe_Geometry!BI2

### Formulas (cell · label · formula · example value · reference)

| Cell | Label | Formula | Example | Reference |
|---|---|---|---|---|
| U5 | EN WT – nearest higher value | `=INDEX(Wt_Table,MATCH(U$4,Size_Table,0),MATCH(TRUE(),INDEX(Wt_Table,MATCH(U$4,Size_Table,0),0)>=U$6,0))` | 0 |  |
| V5 | EN WT – nearest higher value | `=INDEX(Wt_Table,MATCH(V$4,Size_Table,0),MATCH(TRUE(),INDEX(Wt_Table,MATCH(V$4,Size_Table,0),0)>=V$6,0))` | 0 |  |
| W5 | EN WT – nearest higher value | `=INDEX(Wt_Table,MATCH(W$4,Size_Table,0),MATCH(TRUE(),INDEX(Wt_Table,MATCH(W$4,Size_Table,0),0)>=W$6,0))` | 0 |  |
| X5 | EN WT – nearest higher value | `=INDEX(Wt_Table,MATCH(X$4,Size_Table,0),MATCH(TRUE(),INDEX(Wt_Table,MATCH(X$4,Size_Table,0),0)>=X$6,0))` | 0 |  |
| Y5 | EN WT – nearest higher value | `=INDEX(Wt_Table,MATCH(Y$4,Size_Table,0),MATCH(TRUE(),INDEX(Wt_Table,MATCH(Y$4,Size_Table,0),0)>=Y$6,0))` | 0 |  |
| Z5 | EN WT – nearest higher value | `=INDEX(Wt_Table,MATCH(Z$4,Size_Table,0),MATCH(TRUE(),INDEX(Wt_Table,MATCH(Z$4,Size_Table,0),0)>=Z$6,0))` | 0 |  |
| AA5 | EN WT – nearest higher value | `=INDEX(Wt_Table,MATCH(AA$4,Size_Table,0),MATCH(TRUE(),INDEX(Wt_Table,MATCH(AA$4,Size_Table,0),0)>=AA$6,0))` | 0 |  |
| AB5 | EN WT – nearest higher value | `=INDEX(Wt_Table,MATCH(AB$4,Size_Table,0),MATCH(TRUE(),INDEX(Wt_Table,MATCH(AB$4,Size_Table,0),0)>=AB$6,0))` | 0 |  |
| AC5 | EN WT – nearest higher value | `=INDEX(Wt_Table,MATCH(AC$4,Size_Table,0),MATCH(TRUE(),INDEX(Wt_Table,MATCH(AC$4,Size_Table,0),0)>=AC$6,0))` | 0 |  |
| AD5 | EN WT – nearest higher value | `=INDEX(Wt_Table,MATCH(AD$4,Size_Table,0),MATCH(TRUE(),INDEX(Wt_Table,MATCH(AD$4,Size_Table,0),0)>=AD$6,0))` | 0 |  |
| D6 | SCH | `=INDEX(Sch_Table,MATCH('WT-Compare'!D$4,Pipe_Geometry!$AP$3:$AP$29,0),MATCH('WT-Compare'!$C$6,Pipe_Geometry!$AR$2:$BI$2,0))` | 1.73 |  |
| E6 | SCH | `=INDEX(Sch_Table,MATCH('WT-Compare'!E$4,Pipe_Geometry!$AP$3:$AP$29,0),MATCH('WT-Compare'!$C$6,Pipe_Geometry!$AR$2:$BI$2,0))` | 2.24 |  |
| F6 | SCH | `=INDEX(Sch_Table,MATCH('WT-Compare'!F$4,Pipe_Geometry!$AP$3:$AP$29,0),MATCH('WT-Compare'!$C$6,Pipe_Geometry!$AR$2:$BI$2,0))` | 2.31 |  |
| G6 | SCH | `=INDEX(Sch_Table,MATCH('WT-Compare'!G$4,Pipe_Geometry!$AP$3:$AP$29,0),MATCH('WT-Compare'!$C$6,Pipe_Geometry!$AR$2:$BI$2,0))` | 2.77 |  |
| H6 | SCH | `=INDEX(Sch_Table,MATCH('WT-Compare'!H$4,Pipe_Geometry!$AP$3:$AP$29,0),MATCH('WT-Compare'!$C$6,Pipe_Geometry!$AR$2:$BI$2,0))` | 2.87 |  |
| I6 | SCH | `=INDEX(Sch_Table,MATCH('WT-Compare'!I$4,Pipe_Geometry!$AP$3:$AP$29,0),MATCH('WT-Compare'!$C$6,Pipe_Geometry!$AR$2:$BI$2,0))` | 3.38 |  |
| J6 | SCH | `=INDEX(Sch_Table,MATCH('WT-Compare'!J$4,Pipe_Geometry!$AP$3:$AP$29,0),MATCH('WT-Compare'!$C$6,Pipe_Geometry!$AR$2:$BI$2,0))` | 3.56 |  |
| K6 | SCH | `=INDEX(Sch_Table,MATCH('WT-Compare'!K$4,Pipe_Geometry!$AP$3:$AP$29,0),MATCH('WT-Compare'!$C$6,Pipe_Geometry!$AR$2:$BI$2,0))` | 3.68 |  |
| L6 | SCH | `=INDEX(Sch_Table,MATCH('WT-Compare'!L$4,Pipe_Geometry!$AP$3:$AP$29,0),MATCH('WT-Compare'!$C$6,Pipe_Geometry!$AR$2:$BI$2,0))` | 3.91 |  |
| M6 | SCH | `=INDEX(Sch_Table,MATCH('WT-Compare'!M$4,Pipe_Geometry!$AP$3:$AP$29,0),MATCH('WT-Compare'!$C$6,Pipe_Geometry!$AR$2:$BI$2,0))` | 5.16 |  |
| N6 | SCH | `=INDEX(Sch_Table,MATCH('WT-Compare'!N$4,Pipe_Geometry!$AP$3:$AP$29,0),MATCH('WT-Compare'!$C$6,Pipe_Geometry!$AR$2:$BI$2,0))` | 5.49 |  |
| O6 | SCH | `=INDEX(Sch_Table,MATCH('WT-Compare'!O$4,Pipe_Geometry!$AP$3:$AP$29,0),MATCH('WT-Compare'!$C$6,Pipe_Geometry!$AR$2:$BI$2,0))` | 6.02 |  |
| P6 | SCH | `=INDEX(Sch_Table,MATCH('WT-Compare'!P$4,Pipe_Geometry!$AP$3:$AP$29,0),MATCH('WT-Compare'!$C$6,Pipe_Geometry!$AR$2:$BI$2,0))` | 6.55 |  |
| Q6 | SCH | `=INDEX(Sch_Table,MATCH('WT-Compare'!Q$4,Pipe_Geometry!$AP$3:$AP$29,0),MATCH('WT-Compare'!$C$6,Pipe_Geometry!$AR$2:$BI$2,0))` | 7.11 |  |
| R6 | SCH | `=INDEX(Sch_Table,MATCH('WT-Compare'!R$4,Pipe_Geometry!$AP$3:$AP$29,0),MATCH('WT-Compare'!$C$6,Pipe_Geometry!$AR$2:$BI$2,0))` | 8.18 |  |
| S6 | SCH | `=INDEX(Sch_Table,MATCH('WT-Compare'!S$4,Pipe_Geometry!$AP$3:$AP$29,0),MATCH('WT-Compare'!$C$6,Pipe_Geometry!$AR$2:$BI$2,0))` | 9.27 |  |
| T6 | SCH | `=INDEX(Sch_Table,MATCH('WT-Compare'!T$4,Pipe_Geometry!$AP$3:$AP$29,0),MATCH('WT-Compare'!$C$6,Pipe_Geometry!$AR$2:$BI$2,0))` | 9.53 |  |
| U6 | SCH | `=INDEX(Sch_Table,MATCH('WT-Compare'!U$4,Pipe_Geometry!$AP$3:$AP$29,0),MATCH('WT-Compare'!$C$6,Pipe_Geometry!$AR$2:$BI$2,0))` | 0 |  |
| V6 | SCH | `=INDEX(Sch_Table,MATCH('WT-Compare'!V$4,Pipe_Geometry!$AP$3:$AP$29,0),MATCH('WT-Compare'!$C$6,Pipe_Geometry!$AR$2:$BI$2,0))` | 0 |  |
| W6 | SCH | `=INDEX(Sch_Table,MATCH('WT-Compare'!W$4,Pipe_Geometry!$AP$3:$AP$29,0),MATCH('WT-Compare'!$C$6,Pipe_Geometry!$AR$2:$BI$2,0))` | 0 |  |
| X6 | SCH | `=INDEX(Sch_Table,MATCH('WT-Compare'!X$4,Pipe_Geometry!$AP$3:$AP$29,0),MATCH('WT-Compare'!$C$6,Pipe_Geometry!$AR$2:$BI$2,0))` | 0 |  |
| Y6 | SCH | `=INDEX(Sch_Table,MATCH('WT-Compare'!Y$4,Pipe_Geometry!$AP$3:$AP$29,0),MATCH('WT-Compare'!$C$6,Pipe_Geometry!$AR$2:$BI$2,0))` | 0 |  |
| Z6 | SCH | `=INDEX(Sch_Table,MATCH('WT-Compare'!Z$4,Pipe_Geometry!$AP$3:$AP$29,0),MATCH('WT-Compare'!$C$6,Pipe_Geometry!$AR$2:$BI$2,0))` | 0 |  |
| AA6 | SCH | `=INDEX(Sch_Table,MATCH('WT-Compare'!AA$4,Pipe_Geometry!$AP$3:$AP$29,0),MATCH('WT-Compare'!$C$6,Pipe_Geometry!$AR$2:$BI$2,0))` | 0 |  |
| AB6 | SCH | `=INDEX(Sch_Table,MATCH('WT-Compare'!AB$4,Pipe_Geometry!$AP$3:$AP$29,0),MATCH('WT-Compare'!$C$6,Pipe_Geometry!$AR$2:$BI$2,0))` | 0 |  |
| AC6 | SCH | `=INDEX(Sch_Table,MATCH('WT-Compare'!AC$4,Pipe_Geometry!$AP$3:$AP$29,0),MATCH('WT-Compare'!$C$6,Pipe_Geometry!$AR$2:$BI$2,0))` | 0 |  |
| AD6 | SCH | `=INDEX(Sch_Table,MATCH('WT-Compare'!AD$4,Pipe_Geometry!$AP$3:$AP$29,0),MATCH('WT-Compare'!$C$6,Pipe_Geometry!$AR$2:$BI$2,0))` | 0 |  |
| D7 | EN WT – nearest lower value | `=IFERROR(INDEX(Wt_Table,MATCH(D$4,Size_Table,0),MATCH(D$6,INDEX(Wt_Table,MATCH(D$4,Size_Table,0),0),1)),0)` | 1.6 |  |
| E7 | EN WT – nearest lower value | `=IFERROR(INDEX(Wt_Table,MATCH(E$4,Size_Table,0),MATCH(E$6,INDEX(Wt_Table,MATCH(E$4,Size_Table,0),0),1)),0)` | 2 |  |
| F7 | EN WT – nearest lower value | `=IFERROR(INDEX(Wt_Table,MATCH(F$4,Size_Table,0),MATCH(F$6,INDEX(Wt_Table,MATCH(F$4,Size_Table,0),0),1)),0)` | 2.3 |  |
| G7 | EN WT – nearest lower value | `=IFERROR(INDEX(Wt_Table,MATCH(G$4,Size_Table,0),MATCH(G$6,INDEX(Wt_Table,MATCH(G$4,Size_Table,0),0),1)),0)` | 2.6 |  |
| H7 | EN WT – nearest lower value | `=IFERROR(INDEX(Wt_Table,MATCH(H$4,Size_Table,0),MATCH(H$6,INDEX(Wt_Table,MATCH(H$4,Size_Table,0),0),1)),0)` | 2.6 |  |
| I7 | EN WT – nearest lower value | `=IFERROR(INDEX(Wt_Table,MATCH(I$4,Size_Table,0),MATCH(I$6,INDEX(Wt_Table,MATCH(I$4,Size_Table,0),0),1)),0)` | 3.2 |  |
| J7 | EN WT – nearest lower value | `=IFERROR(INDEX(Wt_Table,MATCH(J$4,Size_Table,0),MATCH(J$6,INDEX(Wt_Table,MATCH(J$4,Size_Table,0),0),1)),0)` | 3.2 |  |
| K7 | EN WT – nearest lower value | `=IFERROR(INDEX(Wt_Table,MATCH(K$4,Size_Table,0),MATCH(K$6,INDEX(Wt_Table,MATCH(K$4,Size_Table,0),0),1)),0)` | 3.6 |  |
| L7 | EN WT – nearest lower value | `=IFERROR(INDEX(Wt_Table,MATCH(L$4,Size_Table,0),MATCH(L$6,INDEX(Wt_Table,MATCH(L$4,Size_Table,0),0),1)),0)` | 3.6 |  |
| M7 | EN WT – nearest lower value | `=IFERROR(INDEX(Wt_Table,MATCH(M$4,Size_Table,0),MATCH(M$6,INDEX(Wt_Table,MATCH(M$4,Size_Table,0),0),1)),0)` | 5 |  |
| N7 | EN WT – nearest lower value | `=IFERROR(INDEX(Wt_Table,MATCH(N$4,Size_Table,0),MATCH(N$6,INDEX(Wt_Table,MATCH(N$4,Size_Table,0),0),1)),0)` | 5.4 |  |
| O7 | EN WT – nearest lower value | `=IFERROR(INDEX(Wt_Table,MATCH(O$4,Size_Table,0),MATCH(O$6,INDEX(Wt_Table,MATCH(O$4,Size_Table,0),0),1)),0)` | 5.6 |  |
| P7 | EN WT – nearest lower value | `=IFERROR(INDEX(Wt_Table,MATCH(P$4,Size_Table,0),MATCH(P$6,INDEX(Wt_Table,MATCH(P$4,Size_Table,0),0),1)),0)` | 6.3 |  |
| Q7 | EN WT – nearest lower value | `=IFERROR(INDEX(Wt_Table,MATCH(Q$4,Size_Table,0),MATCH(Q$6,INDEX(Wt_Table,MATCH(Q$4,Size_Table,0),0),1)),0)` | 7.1 |  |
| R7 | EN WT – nearest lower value | `=IFERROR(INDEX(Wt_Table,MATCH(R$4,Size_Table,0),MATCH(R$6,INDEX(Wt_Table,MATCH(R$4,Size_Table,0),0),1)),0)` | 8 |  |
| S7 | EN WT – nearest lower value | `=IFERROR(INDEX(Wt_Table,MATCH(S$4,Size_Table,0),MATCH(S$6,INDEX(Wt_Table,MATCH(S$4,Size_Table,0),0),1)),0)` | 8.8 |  |
| T7 | EN WT – nearest lower value | `=IFERROR(INDEX(Wt_Table,MATCH(T$4,Size_Table,0),MATCH(T$6,INDEX(Wt_Table,MATCH(T$4,Size_Table,0),0),1)),0)` | 8.8 |  |
| U7 | EN WT – nearest lower value | `=IFERROR(INDEX(Wt_Table,MATCH(U$4,Size_Table,0),MATCH(U$6,INDEX(Wt_Table,MATCH(U$4,Size_Table,0),0),1)),0)` | 0 |  |
| V7 | EN WT – nearest lower value | `=IFERROR(INDEX(Wt_Table,MATCH(V$4,Size_Table,0),MATCH(V$6,INDEX(Wt_Table,MATCH(V$4,Size_Table,0),0),1)),0)` | 0 |  |
| W7 | EN WT – nearest lower value | `=IFERROR(INDEX(Wt_Table,MATCH(W$4,Size_Table,0),MATCH(W$6,INDEX(Wt_Table,MATCH(W$4,Size_Table,0),0),1)),0)` | 0 |  |
| X7 | EN WT – nearest lower value | `=IFERROR(INDEX(Wt_Table,MATCH(X$4,Size_Table,0),MATCH(X$6,INDEX(Wt_Table,MATCH(X$4,Size_Table,0),0),1)),0)` | 0 |  |
| Y7 | EN WT – nearest lower value | `=IFERROR(INDEX(Wt_Table,MATCH(Y$4,Size_Table,0),MATCH(Y$6,INDEX(Wt_Table,MATCH(Y$4,Size_Table,0),0),1)),0)` | 0 |  |
| Z7 | EN WT – nearest lower value | `=IFERROR(INDEX(Wt_Table,MATCH(Z$4,Size_Table,0),MATCH(Z$6,INDEX(Wt_Table,MATCH(Z$4,Size_Table,0),0),1)),0)` | 0 |  |
| AA7 | EN WT – nearest lower value | `=IFERROR(INDEX(Wt_Table,MATCH(AA$4,Size_Table,0),MATCH(AA$6,INDEX(Wt_Table,MATCH(AA$4,Size_Table,0),0),1)),0)` | 0 |  |
| AB7 | EN WT – nearest lower value | `=IFERROR(INDEX(Wt_Table,MATCH(AB$4,Size_Table,0),MATCH(AB$6,INDEX(Wt_Table,MATCH(AB$4,Size_Table,0),0),1)),0)` | 0 |  |
| AC7 | EN WT – nearest lower value | `=IFERROR(INDEX(Wt_Table,MATCH(AC$4,Size_Table,0),MATCH(AC$6,INDEX(Wt_Table,MATCH(AC$4,Size_Table,0),0),1)),0)` | 0 |  |
| AD7 | EN WT – nearest lower value | `=IFERROR(INDEX(Wt_Table,MATCH(AD$4,Size_Table,0),MATCH(AD$6,INDEX(Wt_Table,MATCH(AD$4,Size_Table,0),0),1)),0)` | 0 |  |

## Sheet: Material_Temperature  (A1:U68)

### Inputs (constants referenced by formulas)

| Cell | Label | Value | Unit |
|---|---|---|---|
| A3 | # | 1 | X2CrNi18-9 |

### Formulas (cell · label · formula · example value · reference)

| Cell | Label | Formula | Example | Reference |
|---|---|---|---|---|
| A4 | # [X2CrNi19-11] | `=A3+1` | 2 |  |
| A5 | # [X2CrNiN18-10] | `=A4+1` | 3 |  |
| A6 | # [X5CrNi18-10] | `=A5+1` | 4 |  |
| A7 | # | `=A6+1` | 5 |  |
| A8 | # | `=A7+1` | 6 |  |
| A9 | # [X6CrNiNb18-10] | `=A8+1` | 7 |  |
| A10 | # [X1CrNi25-21] | `=A9+1` | 8 |  |
| A11 | # | `=A10+1` | 9 |  |
| A12 | # | `=A11+1` | 10 |  |
| A13 | # | `=A12+1` | 11 |  |
| A14 | # | `=A13+1` | 12 |  |
| A15 | # | `=A14+1` | 13 |  |
| A16 |  | `=A15+1` | 14 |  |
| A17 |  | `=A16+1` | 15 |  |
| A18 |  | `=A17+1` | 16 |  |
| A19 |  | `=A18+1` | 17 |  |
| A20 |  | `=A19+1` | 18 |  |
| A21 |  | `=A20+1` | 19 |  |
| A22 |  | `=A21+1` | 20 |  |
| A23 |  | `=A22+1` | 21 |  |
| A24 |  [X2CrNi18-9] | `=A23+1` | 22 |  |
| A25 |  [X2CrNi19-11] | `=A24+1` | 23 |  |
| A26 |  [X2CrNiN18-10] | `=A25+1` | 24 |  |
| A27 |  [X5CrNi18-10] | `=A26+1` | 25 |  |
| A28 |  [X6CrNiTi18-10] | `=A27+1` | 26 |  |
| A29 |  [X6CrNiNb18-10] | `=A28+1` | 27 |  |
| A30 |  | `=A29+1` | 28 |  |
| A31 |  | `=A30+1` | 29 |  |
| A32 |  | `=A31+1` | 30 |  |
| A33 |  | `=A32+1` | 31 |  |
| A34 |  | `=A33+1` | 32 |  |
| A35 |  | `=A34+1` | 33 |  |
| A36 |  | `=A35+1` | 34 |  |
| A37 |  | `=A36+1` | 35 |  |
| A38 |  | `=A37+1` | 36 |  |
| A39 |  | `=A38+1` | 37 |  |
| A40 |  | `=A39+1` | 38 |  |
| A41 |  | `=A40+1` | 39 |  |
| A42 |  | `=A41+1` | 40 |  |
| A43 |  [P195GH] | `=A42+1` | 41 | Carbon Steel, ASTM A106 Gr A, Seamless |
| A44 |  [P235GH] | `=A43+1` | 42 | Carbon Steel, ASTM A106 Gr B, Seamless |
| A45 |  [P265GH] | `=A44+1` | 43 | Carbon Steel, ASTM A106 Gr C, Seamless |
| A46 |  [20MnNb6] | `=A45+1` | 44 | Carbon Steel, ASTM A333 Gr 6, Seamless |
| A47 |  [16Mo3] | `=A46+1` | 45 | Alloy Steel, ASTM A335 P1 / DIN 16Mo3 |
| A48 |  [8MoB5-4] | `=A47+1` | 46 |  |
| A49 |  [14MoV6-3] | `=A48+1` | 47 |  |
| A50 |  [10CrMo5-5] | `=A49+1` | 48 | Alloy Steel, ASTM A335 P12 |
| A51 |  [13CrMo4-5] | `=A50+1` | 49 | Alloy Steel, ASTM A335 P11 (1.25Cr-0.5Mo) |
| A52 |  [10CrMo9-10] | `=A51+1` | 50 | Alloy Steel, ASTM A335 P22 (2.25Cr-1Mo) |
| A53 |  [11CrMo9-10] | `=A52+1` | 51 | Alloy Steel, ASTM A335 P22 Equivalent |
| A54 |  [25CrMo4] | `=A53+1` | 52 |  |
| A55 |  [20CrMoV13-5-5] | `=A54+1` | 53 |  |
| A56 |  | `=A55+1` | 54 | Alloy Steel, ASTM A335 P36 (WB36) |
| A57 |  [7CrWVMoNb9-6] | `=A56+1` | 55 | Alloy Steel, ASTM A335 P23 (T23) |
| A58 |  [7CrMoVTiB10-10] | `=A57+1` | 56 |  |
| A59 |  [X11CrMo5+1] | `=A58+1` | 57 | Alloy Steel, ASTM A335 P5 (5% Cr) |
| A60 |  [X11CrMo5+NT1] | `=A59+1` | 58 | Alloy Steel, ASTM A335 P5 (+NT1 Heat Treat) |
| A61 |  [X11CrMo5+NT2] | `=A60+1` | 59 | Alloy Steel, ASTM A335 P5 (+NT2 Heat Treat) |
| A62 |  [X11CrMo9-1+I] | `=A61+1` | 60 | Alloy Steel, ASTM A335 P9 (9% Cr) |
| A63 |  [X11CrMo9-1+NT] | `=A62+1` | 61 | Alloy Steel, ASTM A335 P9 (+NT Heat Treat) |
| A64 |  [X10CrMoVNb9-1] | `=A63+1` | 62 | Alloy Steel, ASTM A335 P91 (Creep Strength) |
| A65 |  [X10CrWMoVNb9-2] | `=A64+1` | 63 | Alloy Steel, ASTM A335 P92 |
| A66 |  | `=A65+1` | 64 | Alloy Steel, ASTM A335 P911 |
| A67 |  [X20CrMoV11-1] | `=A66+1` | 65 | Alloy Steel, DIN X20 (High Temp Power) |

## Sheet: Material List  (A1:D36)

(no formulas – data or text sheet)

## Sheet: Material_Ambient  (A1:Q174)

(no formulas – data or text sheet)

## Sheet: Material_Database_EN13480  (A1:M16)

(no formulas – data or text sheet)

