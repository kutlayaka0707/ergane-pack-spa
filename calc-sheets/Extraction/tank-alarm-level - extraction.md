# Extraction: Tank Alarm Level - Ergane Base.xlsx

Generated from the workbook (formulas and cached example values) with extract_calc_sheet.py. Labels and units are read from the sheet layout: check them. Company know-how: keep it in the company pack.

## Sheet: Review Notes  (A1:G19)

- Tank Alarm Levels (API 2350) – Ergane base version: review notes
- This is the clean base of the tank alarm level form (API 2350). Converted from the old .xls format to .xlsx. Three formula/label errors were corrected; the response-time basis needs an engineering decision (red). The original file in 'Calculation Forms' is unchanged.
- Legend
- Corrected · Error found and corrected in this base version (original shown in the cell comment / below).
- Check · Point to check or improve; calculation left as it was.
- Open issue · Error or gap found, not corrected automatically – needs an engineering decision.
- Cleaned · Project-specific data removed or replaced with a placeholder.
- # · Sheet · Cell · Type · Finding · Reference / source · Action in this version
- 1 · Cover · — · Cleaned · Cover sheet with project, client/contractor names, document number and revision block removed. · Sheet deleted; Ergane adds its own cover/title block.
- 2 · Calculation · E3 · Cleaned · Project tank numbers and document numbers in the reference column replaced with the document type. · Placeholders, example values kept.
- 3 · Calculation · D12 · Corrected · Tank rated capacity used the diameter twice: 3.14·(D/2)²·D. It must be ·H (tank height). Example: 883 m³ shown, correct 837 m³. · Geometry of a vertical cylinder · =PI()*(D4/2)^2*D5. Original: =3.14*(D4/2)^2*D4
- 4 · Calculation · D13 · Corrected · π was written as 3.14 (0.05 % low). · Replaced with PI() in D13 and D28–D33.
- 5 · Calculation · C6 · Corrected · Inlet/outlet line size values (6, 8) are nominal pipe sizes in inches but the unit said 'm'. · Unit changed to 'in'.
- 6 · Calculation · B11 · Corrected · Label said 'Flow Velocity' but the value is a volumetric flow rate (m³/s). · Label corrected.
- 7 · Calculation · D19 · Open issue · HH, H and operating fill levels are set 5, 10 and 15 minutes of filling below the overfill point. API 2350 (5th ed., 2020) requires the response time between High-High (HH) and Critical High (CH) to be set per tank; where no tank-specific response time is established, the default minimums are Category 0: 60 min, Category 1: 45 min, Category 2: 30 min, Category 3: 15 min. It also requires at least 75 mm between levels of concern. A 5-minute HH margin needs a documented tank-specific response-time assessment. · API 2350 5th ed. – default response times: inspenet.com 'API 2350 for tanks overfill prevention'; 75 mm margin: Emerson 'How changes to API 2350 standard increase plant and worker safety' · Decide the tank category and response time, recommend making the response time (min) an input cell and adding the 75 mm minimum check.
- 8 · Calculation · B19 · Check · Level names (HHLA, HLA, OFL, Overfill point) differ from API 2350 terms: Critical High (CH), High-High (HH), Maximum Working level (MW). The "5' min" text reads like 5 feet; it means 5 minutes. · API 2350 5th ed. levels of concern · Recommend using the API 2350 names in the Ergane version.
- 9 · Calculation · D26 · Check · LLL is hard-coded as 350 + 219.08/2 + 50 mm (nozzle elevation + half the 8" OD + margin). The low-low level should also cover pump submergence / vortex prevention at the outlet. · ANSI/HI 9.8 (pump intake design) – submergence · Make nozzle elevation and margin inputs.

## Sheet: Calculation  (A1:G45)

### Inputs (constants referenced by formulas)

| Cell | Label | Value | Unit |
|---|---|---|---|
| D4 | Tank Diameter | 10.4 | m |
| D5 | Tank Height | 9.85 | m |
| D8 | Bottom of Foam Generator from Roof | 660 | mm |
| D9 | Pump-in Flow Rate | 410 | m3/h |
| D10 | Pump-out Flow Rate | 140 | m3/h |

### Formulas (cell · label · formula · example value · reference)

| Cell | Label | Formula | Example | Reference |
|---|---|---|---|---|
| D11 | Flow Rate - Inlet [m3/s] | `=D9/3600` | 0.113889 |  |
| D12 | Tank Rated Capacity [m3] | `=PI()*(D4/2)^2*D5` | 836.744 |  |
| D13 | 1 mm Level [m3] | `=PI()*(D4/2)^2/1000` | 0.0849487 |  |
| D14 | 1 mm Filling Time [sec] | `=D13/D11` | 0.745891 |  |
| D15 | 1 sec Filling Height [mm] | `=1/D14` | 1.34068 |  |
| D16 | 1 min Filling Height [mm] | `=D15*60` | 80.4407 |  |
| D17 | 1 min Emptying Height [mm] | `=D16*D10/D9` | 27.4676 |  |
| D18 | Overfill Point (Lower point of measure C in the schematic drawing) [mm] | `=(D5*1000)-D8` | 9190 |  |
| D19 | HHLA (= Overfill Level - 5' min) [mm] | `=SUM(D$18-(D$16*5))` | 8787.8 | API 2350 Fig.A-4 |
| D20 | HLA (= HHLA - 5' min) (Adjusted from Tank Gauging) [mm] | `=SUM(D$18-(D$16*10))` | 8385.59 | API 2350 Fig.A-4 |
| D21 | OFL, Operational Filling Level (= HLA - 5' min) (Adjusted from Tank Gauging) [mm] | `=SUM(D$18-(D$16*15))` | 7983.39 | API 2350 Fig.A-4 |
| D25 | LL (Low Level) [mm] | `=SUM(D$26+(D$17*5))` | 646.878 | API 2350 |
| D26 | LLL (Low Low Level) [mm] | `=350+219.08/2+50` | 509.54 |  |
| D28 | TANK OVERFILL VOLUME [m3] | `=(PI()*($D$4/2)*($D$4/2)*D18)/1000` | 780.678 |  |
| D29 | TANK HHL VOLUME [m3] | `=(PI()*($D$4/2)*($D$4/2)*D19)/1000` | 746.512 |  |
| D30 | TANK HLA VOLUME [m3] | `=(PI()*($D$4/2)*($D$4/2)*D20)/1000` | 712.345 |  |
| D31 | TANK OFL VOLUME - MAX [m3] | `=(PI()*($D$4/2)*($D$4/2)*D21)/1000` | 678.178 |  |
| D32 | TANK LL VOLUME [m3] | `=(PI()*($D$4/2)*($D$4/2)*D25)/1000` | 54.9514 |  |
| D33 | TANK LLL VOLUME [m3] | `=(PI()*($D$4/2)*($D$4/2)*D26)/1000` | 43.2847 |  |
| D34 | TANK NET OPERATING VOLUME [m3] | `=D31-D32` | 623.227 |  |

### Hard-coded numbers inside formulas (candidates for named inputs with a source)

- D11 (Flow Rate - Inlet): 3600
- D16 (1 min Filling Height): 60
- D21 (OFL, Operational Filling Level (= HLA - 5' min) (Adjusted from Tank Gauging)): 15
- D26 (LLL (Low Low Level)): 219.08, 350, 50

## Sheet: Schematic View  (A1:Q64)

(no formulas – data or text sheet)

