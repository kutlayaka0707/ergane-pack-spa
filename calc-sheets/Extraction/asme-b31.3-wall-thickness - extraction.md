# Extraction: ASME B31.3 Wall Thickness - Ergane Base.xlsx

Generated from the workbook (formulas and cached example values) with extract_calc_sheet.py. Labels and units are read from the sheet layout: check them. Company know-how: keep it in the company pack.

## Sheet: Review Notes  (A1:G21)

- ASME B31.3 Pipe Wall Thickness and Schedule Selection – Ergane base version: review notes
- This is the clean base of the ASME B31.3 straight-pipe wall thickness form (304.1.2). Project data was removed; the example rows are kept so the formulas can be tested. Highlighted cells carry a comment explaining the finding. The original file in 'Calculation Forms' is unchanged.
- Legend
- Corrected · Error found and corrected in this base version (original shown in the cell comment / below).
- Check · Point to check or improve; calculation left as it was.
- Open issue · Error or gap found, not corrected automatically – needs an engineering decision.
- Cleaned · Project-specific data removed or replaced with a placeholder.
- # · Sheet · Cell · Type · Finding · Reference / source · Action in this version
- 1 · Wall Thickness Calc · all comments · Cleaned · Cell comments started with the authors' names. · Author names removed; comment text kept.
- 2 · Wall Thickness Calc · sheet name · Cleaned · Sheet name carried the project service and date ('Wall Thk Calc - Jet A1 -v250130'). · Renamed to 'Wall Thickness Calc'.
- 3 · Wall Thickness Calc · C8 · Cleaned · Project piping class codes and service names replaced with placeholders. The rows below them are kept as worked examples. · Placeholders, example input values kept for testing.
- 4 · Wall Thickness Calc · G5, H5 comments · Cleaned · Cell comments named the earlier project's design-basis document and FEED. · Rewritten as general guidance.
- 5 · Wall Thickness Calc · W5 · Check · Mill under-tolerance is hard-coded as 12.5 % in every row (=V/(1-0.125)). That is right for seamless A106/A53/A312/A333 pipe (ASTM A530/A999), but welded pipe to A358/A671/A672 has a fixed under-tolerance of 0.3 mm (0.01 in). · ASME B31.3 304.1.1 (tm = t + c) and the pipe product specification; 12.5 % for A53/A106: engineeringtoolbox.com B31.3 page · Recommend a 'mill tolerance' input column per row before Ergane uses this form.
- 6 · Wall Thickness Calc · R20 · Check · Y is calculated as (d+2c)/(D+d+2c) in this row only. That expression is allowed only when t ≥ D/6 (Table 304.1.1 note); here t ≪ D/6, so Y = 0.4 from Table 304.1.1 applies, as in all other rows. Effect on the result is negligible, but the row is inconsistent. · ASME B31.3 304.1.1, Table 304.1.1 · Use 0.4 (or make Y a lookup on material group and temperature).
- 7 · Wall Thickness Calc · T5 · Check · Equations (3a)/(3b) of 304.1.2 are valid only for t < D/6 and P/(SE) ≤ 0.385; above that, special consideration is required. The form has no check for this. · ASME B31.3 304.1.2(a)/(b) · Add a validity check column (t < D/6 and P/(SE) ≤ 0.385).
- 8 · Wall Thickness Calc · S5 · Check · c must include, besides corrosion/erosion, the depth of threads or grooves (304.1.1). For threaded small-bore pipe add the thread depth (ASME B1.20.1). · ASME B31.3 304.1.1 (definition of c) · State in the input how c is made up.
- 9 · Wall Thickness Calc · M5 · Check · Selected thickness and OD are typed in by hand. All 32 example rows were checked against the 'Schedule Table - CS & SS' sheet and match. · ASME B36.10M / B36.19M (schedule table in this file) · Recommend INDEX/MATCH from the schedule table so a new row cannot pick a wrong thickness.
- 10 · Wall Thickness Calc · — · Check · Not covered by the form: external pressure (304.1.3), minimum structural / company minimum thickness (e.g. Sch 80 for small-bore CS), mechanical strength for threaded or vibrating small bore, and the hydrotest case. · ASME B31.3 304.1.3; company piping specification · Add as checks when the form becomes an Ergane calculation module (ERG-T-063).
- 11 · Wall Thickness Calc · O, P, Q columns · Check · Allowable stresses used (A312 TP316L 115 MPa, A106 Gr.B 138 MPa at 85 °C), E = 1 for seamless and W = 1 below creep range agree with Table A-1M / 302.3.5(e) as referenced in the original comments. · ASME B31.3 Table A-1M, Table A-1B, 302.3.5(e) · None – values confirmed against the cited tables' usual values; re-check against your code edition.

## Sheet: Wall Thickness Calc  (A1:AB39)

### Inputs (constants referenced by formulas)

| Cell | Label | Value | Unit |
|---|---|---|---|
| H8 | Design Pressure – row 1 | 14 | bar |
| K8 | Outer Dia. (D) – row 1 | 21.34 | mm |
| M8 | Selected Thk. (ta) – row 1 | 2.77 | mm |
| O8 | Basic Allow. Stress (S) – row 1 | 115000 | kPa |
| P8 | Weld Joint Quality Factor (E) – row 1 | 1 |  |
| Q8 | Weld Joint Str Red. Factor (W) – row 1 | 1 |  |
| R8 | Eqn. Trans Coeff (Y) – row 1 | 0.4 |  |
| S8 | CA (c) – row 1 | 0 | mm |
| H9 | Design Pressure – row 2 | 14 | bar |
| K9 | Outer Dia. (D) – row 2 | 26.67 | mm |
| M9 | Selected Thk. (ta) – row 2 | 2.87 | mm |
| O9 | Basic Allow. Stress (S) – row 2 | 115000 | kPa |
| P9 | Weld Joint Quality Factor (E) – row 2 | 1 |  |
| Q9 | Weld Joint Str Red. Factor (W) – row 2 | 1 |  |
| R9 | Eqn. Trans Coeff (Y) – row 2 | 0.4 |  |
| S9 | CA (c) – row 2 | 0 | mm |
| H10 | Design Pressure – row 3 | 14 | bar |
| K10 | Outer Dia. (D) – row 3 | 33.4 | mm |
| M10 | Selected Thk. (ta) – row 3 | 3.38 | mm |
| O10 | Basic Allow. Stress (S) – row 3 | 115000 | kPa |
| P10 | Weld Joint Quality Factor (E) – row 3 | 1 |  |
| Q10 | Weld Joint Str Red. Factor (W) – row 3 | 1 |  |
| R10 | Eqn. Trans Coeff (Y) – row 3 | 0.4 |  |
| S10 | CA (c) – row 3 | 0 | mm |
| H11 | Design Pressure – row 4 | 14 | bar |
| K11 | Outer Dia. (D) – row 4 | 48.26 | mm |
| M11 | Selected Thk. (ta) – row 4 | 3.68 | mm |
| O11 | Basic Allow. Stress (S) – row 4 | 115000 | kPa |
| P11 | Weld Joint Quality Factor (E) – row 4 | 1 |  |
| Q11 | Weld Joint Str Red. Factor (W) – row 4 | 1 |  |
| R11 | Eqn. Trans Coeff (Y) – row 4 | 0.4 |  |
| S11 | CA (c) – row 4 | 0 | mm |
| H12 | Design Pressure – row 5 | 14 | bar |
| K12 | Outer Dia. (D) – row 5 | 60.33 | mm |
| M12 | Selected Thk. (ta) – row 5 | 3.91 | mm |
| O12 | Basic Allow. Stress (S) – row 5 | 115000 | kPa |
| P12 | Weld Joint Quality Factor (E) – row 5 | 1 |  |
| Q12 | Weld Joint Str Red. Factor (W) – row 5 | 1 |  |
| R12 | Eqn. Trans Coeff (Y) – row 5 | 0.4 |  |
| S12 | CA (c) – row 5 | 0 | mm |
| H13 | Design Pressure – row 6 | 14 | bar |
| K13 | Outer Dia. (D) – row 6 | 73.03 | mm |
| M13 | Selected Thk. (ta) – row 6 | 3.05 | mm |
| O13 | Basic Allow. Stress (S) – row 6 | 115000 | kPa |
| P13 | Weld Joint Quality Factor (E) – row 6 | 1 |  |
| Q13 | Weld Joint Str Red. Factor (W) – row 6 | 1 |  |
| R13 | Eqn. Trans Coeff (Y) – row 6 | 0.4 |  |
| S13 | CA (c) – row 6 | 0 | mm |
| H14 | Design Pressure – row 7 | 14 | bar |
| K14 | Outer Dia. (D) – row 7 | 88.9 | mm |
| M14 | Selected Thk. (ta) – row 7 | 3.05 | mm |
| O14 | Basic Allow. Stress (S) – row 7 | 115000 | kPa |
| P14 | Weld Joint Quality Factor (E) – row 7 | 1 |  |
| Q14 | Weld Joint Str Red. Factor (W) – row 7 | 1 |  |
| R14 | Eqn. Trans Coeff (Y) – row 7 | 0.4 |  |
| S14 | CA (c) – row 7 | 0 | mm |
| H15 | Design Pressure – row 8 | 18 | bar |
| K15 | Outer Dia. (D) – row 8 | 114.3 | mm |
| M15 | Selected Thk. (ta) – row 8 | 6.02 | mm |
| O15 | Basic Allow. Stress (S) – row 8 | 138000 | kPa |
| P15 | Weld Joint Quality Factor (E) – row 8 | 1 |  |
| Q15 | Weld Joint Str Red. Factor (W) – row 8 | 1 |  |
| R15 | Eqn. Trans Coeff (Y) – row 8 | 0.4 |  |
| S15 | CA (c) – row 8 | 3 | mm |
| H16 | Design Pressure – row 9 | 18 | bar |
| K16 | Outer Dia. (D) – row 9 | 168.28 | mm |
| M16 | Selected Thk. (ta) – row 9 | 7.11 | mm |
| O16 | Basic Allow. Stress (S) – row 9 | 138000 | kPa |
| P16 | Weld Joint Quality Factor (E) – row 9 | 1 |  |
| Q16 | Weld Joint Str Red. Factor (W) – row 9 | 1 |  |
| R16 | Eqn. Trans Coeff (Y) – row 9 | 0.4 |  |
| S16 | CA (c) – row 9 | 3 | mm |
| H17 | Design Pressure – row 10 | 18 | bar |
| K17 | Outer Dia. (D) – row 10 | 219.08 | mm |
| M17 | Selected Thk. (ta) – row 10 | 8.18 | mm |
| O17 | Basic Allow. Stress (S) – row 10 | 138000 | kPa |
| P17 | Weld Joint Quality Factor (E) – row 10 | 1 |  |
| Q17 | Weld Joint Str Red. Factor (W) – row 10 | 1 |  |
| R17 | Eqn. Trans Coeff (Y) – row 10 | 0.4 |  |
| S17 | CA (c) – row 10 | 3 | mm |
| H18 | Design Pressure – row 11 | 18 | bar |
| K18 | Outer Dia. (D) – row 11 | 273.05 | mm |
| M18 | Selected Thk. (ta) – row 11 | 9.27 | mm |
| O18 | Basic Allow. Stress (S) – row 11 | 138000 | kPa |
| P18 | Weld Joint Quality Factor (E) – row 11 | 1 |  |
| Q18 | Weld Joint Str Red. Factor (W) – row 11 | 1 |  |
| R18 | Eqn. Trans Coeff (Y) – row 11 | 0.4 |  |
| S18 | CA (c) – row 11 | 3 | mm |
| H19 | Design Pressure – row 12 | 18 | bar |
| K19 | Outer Dia. (D) – row 12 | 323.85 | mm |
| M19 | Selected Thk. (ta) – row 12 | 9.53 | mm |
| O19 | Basic Allow. Stress (S) – row 12 | 138000 | kPa |
| P19 | Weld Joint Quality Factor (E) – row 12 | 1 |  |
| Q19 | Weld Joint Str Red. Factor (W) – row 12 | 1 |  |
| R19 | Eqn. Trans Coeff (Y) – row 12 | 0.4 |  |
| S19 | CA (c) – row 12 | 3 | mm |
| H20 | Design Pressure – row 13 | 18 | bar |
| K20 | Outer Dia. (D) – row 13 | 21.34 | mm |
| M20 | Selected Thk. (ta) – row 13 | 3.73 | mm |
| O20 | Basic Allow. Stress (S) – row 13 | 138000 | kPa |
| P20 | Weld Joint Quality Factor (E) – row 13 | 1 |  |
| Q20 | Weld Joint Str Red. Factor (W) – row 13 | 1 |  |
| S20 | CA (c) – row 13 | 1.5 | mm |
| H21 | Design Pressure – row 14 | 18 | bar |
| K21 | Outer Dia. (D) – row 14 | 26.67 | mm |
| M21 | Selected Thk. (ta) – row 14 | 3.91 | mm |
| O21 | Basic Allow. Stress (S) – row 14 | 138000 | kPa |
| P21 | Weld Joint Quality Factor (E) – row 14 | 1 |  |
| Q21 | Weld Joint Str Red. Factor (W) – row 14 | 1 |  |
| R21 | Eqn. Trans Coeff (Y) – row 14 | 0.4 |  |
| S21 | CA (c) – row 14 | 1.5 | mm |
| H22 | Design Pressure – row 15 | 18 | bar |
| K22 | Outer Dia. (D) – row 15 | 33.4 | mm |
| M22 | Selected Thk. (ta) – row 15 | 4.55 | mm |
| O22 | Basic Allow. Stress (S) – row 15 | 138000 | kPa |
| P22 | Weld Joint Quality Factor (E) – row 15 | 1 |  |
| Q22 | Weld Joint Str Red. Factor (W) – row 15 | 1 |  |
| R22 | Eqn. Trans Coeff (Y) – row 15 | 0.4 |  |
| S22 | CA (c) – row 15 | 1.5 | mm |
| H23 | Design Pressure – row 16 | 18 | bar |
| K23 | Outer Dia. (D) – row 16 | 48.26 | mm |
| M23 | Selected Thk. (ta) – row 16 | 5.08 | mm |
| O23 | Basic Allow. Stress (S) – row 16 | 138000 | kPa |
| P23 | Weld Joint Quality Factor (E) – row 16 | 1 |  |
| Q23 | Weld Joint Str Red. Factor (W) – row 16 | 1 |  |
| R23 | Eqn. Trans Coeff (Y) – row 16 | 0.4 |  |
| S23 | CA (c) – row 16 | 1.5 | mm |
| H24 | Design Pressure – row 17 | 18 | bar |
| K24 | Outer Dia. (D) – row 17 | 60.33 | mm |
| M24 | Selected Thk. (ta) – row 17 | 5.54 | mm |
| O24 | Basic Allow. Stress (S) – row 17 | 138000 | kPa |
| P24 | Weld Joint Quality Factor (E) – row 17 | 1 |  |
| Q24 | Weld Joint Str Red. Factor (W) – row 17 | 1 |  |
| R24 | Eqn. Trans Coeff (Y) – row 17 | 0.4 |  |
| S24 | CA (c) – row 17 | 1.5 | mm |
| H25 | Design Pressure – row 18 | 18 | bar |
| K25 | Outer Dia. (D) – row 18 | 73.03 | mm |
| M25 | Selected Thk. (ta) – row 18 | 5.16 | mm |
| O25 | Basic Allow. Stress (S) – row 18 | 138000 | kPa |
| P25 | Weld Joint Quality Factor (E) – row 18 | 1 |  |
| Q25 | Weld Joint Str Red. Factor (W) – row 18 | 1 |  |
| R25 | Eqn. Trans Coeff (Y) – row 18 | 0.4 |  |
| S25 | CA (c) – row 18 | 1.5 | mm |
| H26 | Design Pressure – row 19 | 18 | bar |
| K26 | Outer Dia. (D) – row 19 | 88.9 | mm |
| M26 | Selected Thk. (ta) – row 19 | 5.49 | mm |
| O26 | Basic Allow. Stress (S) – row 19 | 138000 | kPa |
| P26 | Weld Joint Quality Factor (E) – row 19 | 1 |  |
| Q26 | Weld Joint Str Red. Factor (W) – row 19 | 1 |  |
| R26 | Eqn. Trans Coeff (Y) – row 19 | 0.4 |  |
| S26 | CA (c) – row 19 | 1.5 | mm |
| H27 | Design Pressure – row 20 | 18 | bar |
| K27 | Outer Dia. (D) – row 20 | 114.3 | mm |
| M27 | Selected Thk. (ta) – row 20 | 6.02 | mm |
| O27 | Basic Allow. Stress (S) – row 20 | 138000 | kPa |
| P27 | Weld Joint Quality Factor (E) – row 20 | 1 |  |
| Q27 | Weld Joint Str Red. Factor (W) – row 20 | 1 |  |
| R27 | Eqn. Trans Coeff (Y) – row 20 | 0.4 |  |
| S27 | CA (c) – row 20 | 1.5 | mm |
| H28 | Design Pressure – row 21 | 18 | bar |
| K28 | Outer Dia. (D) – row 21 | 168.28 | mm |
| M28 | Selected Thk. (ta) – row 21 | 7.11 | mm |
| O28 | Basic Allow. Stress (S) – row 21 | 138000 | kPa |
| P28 | Weld Joint Quality Factor (E) – row 21 | 1 |  |
| Q28 | Weld Joint Str Red. Factor (W) – row 21 | 1 |  |
| R28 | Eqn. Trans Coeff (Y) – row 21 | 0.4 |  |
| S28 | CA (c) – row 21 | 1.5 | mm |
| H29 | Design Pressure – row 22 | 18 | bar |
| K29 | Outer Dia. (D) – row 22 | 219.08 | mm |
| M29 | Selected Thk. (ta) – row 22 | 8.18 | mm |
| O29 | Basic Allow. Stress (S) – row 22 | 138000 | kPa |
| P29 | Weld Joint Quality Factor (E) – row 22 | 1 |  |
| Q29 | Weld Joint Str Red. Factor (W) – row 22 | 1 |  |
| R29 | Eqn. Trans Coeff (Y) – row 22 | 0.4 |  |
| S29 | CA (c) – row 22 | 1.5 | mm |
| H30 | Design Pressure – row 23 | 18 | bar |
| K30 | Outer Dia. (D) – row 23 | 273.05 | mm |
| M30 | Selected Thk. (ta) – row 23 | 9.27 | mm |
| O30 | Basic Allow. Stress (S) – row 23 | 138000 | kPa |
| P30 | Weld Joint Quality Factor (E) – row 23 | 1 |  |
| Q30 | Weld Joint Str Red. Factor (W) – row 23 | 1 |  |
| R30 | Eqn. Trans Coeff (Y) – row 23 | 0.4 |  |
| S30 | CA (c) – row 23 | 1.5 | mm |
| H31 | Design Pressure – row 24 | 18 | bar |
| K31 | Outer Dia. (D) – row 24 | 323.85 | mm |
| M31 | Selected Thk. (ta) – row 24 | 9.53 | mm |
| O31 | Basic Allow. Stress (S) – row 24 | 138000 | kPa |
| P31 | Weld Joint Quality Factor (E) – row 24 | 1 |  |
| Q31 | Weld Joint Str Red. Factor (W) – row 24 | 1 |  |
| R31 | Eqn. Trans Coeff (Y) – row 24 | 0.4 |  |
| S31 | CA (c) – row 24 | 1.5 | mm |
| H32 | Design Pressure – row 25 | 14 | bar |
| K32 | Outer Dia. (D) – row 25 | 21.34 | mm |
| M32 | Selected Thk. (ta) – row 25 | 2.77 | mm |
| O32 | Basic Allow. Stress (S) – row 25 | 115000 | kPa |
| P32 | Weld Joint Quality Factor (E) – row 25 | 1 |  |
| Q32 | Weld Joint Str Red. Factor (W) – row 25 | 1 |  |
| R32 | Eqn. Trans Coeff (Y) – row 25 | 0.4 |  |
| S32 | CA (c) – row 25 | 0 | mm |
| H33 | Design Pressure – row 26 | 14 | bar |
| K33 | Outer Dia. (D) – row 26 | 26.67 | mm |
| M33 | Selected Thk. (ta) – row 26 | 2.87 | mm |
| O33 | Basic Allow. Stress (S) – row 26 | 115000 | kPa |
| P33 | Weld Joint Quality Factor (E) – row 26 | 1 |  |
| Q33 | Weld Joint Str Red. Factor (W) – row 26 | 1 |  |
| R33 | Eqn. Trans Coeff (Y) – row 26 | 0.4 |  |
| S33 | CA (c) – row 26 | 0 | mm |
| H34 | Design Pressure – row 27 | 14 | bar |
| K34 | Outer Dia. (D) – row 27 | 33.4 | mm |
| M34 | Selected Thk. (ta) – row 27 | 3.38 | mm |
| O34 | Basic Allow. Stress (S) – row 27 | 115000 | kPa |
| P34 | Weld Joint Quality Factor (E) – row 27 | 1 |  |
| Q34 | Weld Joint Str Red. Factor (W) – row 27 | 1 |  |
| R34 | Eqn. Trans Coeff (Y) – row 27 | 0.4 |  |
| S34 | CA (c) – row 27 | 0 | mm |
| H35 | Design Pressure – row 28 | 14 | bar |
| K35 | Outer Dia. (D) – row 28 | 48.26 | mm |
| M35 | Selected Thk. (ta) – row 28 | 3.68 | mm |
| O35 | Basic Allow. Stress (S) – row 28 | 115000 | kPa |
| P35 | Weld Joint Quality Factor (E) – row 28 | 1 |  |
| Q35 | Weld Joint Str Red. Factor (W) – row 28 | 1 |  |
| R35 | Eqn. Trans Coeff (Y) – row 28 | 0.4 |  |
| S35 | CA (c) – row 28 | 0 | mm |
| H36 | Design Pressure – row 29 | 14 | bar |
| K36 | Outer Dia. (D) – row 29 | 60.33 | mm |
| M36 | Selected Thk. (ta) – row 29 | 3.91 | mm |
| O36 | Basic Allow. Stress (S) – row 29 | 115000 | kPa |
| P36 | Weld Joint Quality Factor (E) – row 29 | 1 |  |
| Q36 | Weld Joint Str Red. Factor (W) – row 29 | 1 |  |
| R36 | Eqn. Trans Coeff (Y) – row 29 | 0.4 |  |
| S36 | CA (c) – row 29 | 0 | mm |
| H37 | Design Pressure – row 30 | 14 | bar |
| K37 | Outer Dia. (D) – row 30 | 73.03 | mm |
| M37 | Selected Thk. (ta) – row 30 | 3.05 | mm |
| O37 | Basic Allow. Stress (S) – row 30 | 115000 | kPa |
| P37 | Weld Joint Quality Factor (E) – row 30 | 1 |  |
| Q37 | Weld Joint Str Red. Factor (W) – row 30 | 1 |  |
| R37 | Eqn. Trans Coeff (Y) – row 30 | 0.4 |  |
| S37 | CA (c) – row 30 | 0 | mm |
| H38 | Design Pressure – row 31 | 14 | bar |
| K38 | Outer Dia. (D) – row 31 | 88.9 | mm |
| M38 | Selected Thk. (ta) – row 31 | 3.05 | mm |
| O38 | Basic Allow. Stress (S) – row 31 | 115000 | kPa |
| P38 | Weld Joint Quality Factor (E) – row 31 | 1 |  |
| Q38 | Weld Joint Str Red. Factor (W) – row 31 | 1 |  |
| R38 | Eqn. Trans Coeff (Y) – row 31 | 0.4 |  |
| S38 | CA (c) – row 31 | 0 | mm |
| H39 | Design Pressure – row 32 | 14 | bar |
| K39 | Outer Dia. (D) – row 32 | 114.3 | mm |
| M39 | Selected Thk. (ta) – row 32 | 3.05 | mm |
| O39 | Basic Allow. Stress (S) – row 32 | 115000 | kPa |
| P39 | Weld Joint Quality Factor (E) – row 32 | 1 |  |
| Q39 | Weld Joint Str Red. Factor (W) – row 32 | 1 |  |
| R39 | Eqn. Trans Coeff (Y) – row 32 | 0.4 |  |
| S39 | CA (c) – row 32 | 0 | mm |

### Formulas (cell · label · formula · example value · reference)

| Cell | Label | Formula | Example | Reference |
|---|---|---|---|---|
| J8 | Internal Pressure in Calc. (P) – row 1 [kPa] | `=H8*100` | 1400 |  |
| N8 | Internal Dia (d) – row 1 [mm] | `=K8-2*M8` | 15.8 |  |
| T8 | Calc. Thk. 304.1.2 3a (t) – row 1 [mm] | `=(J8*K8)/(2*((O8*P8*Q8)+(J8*R8)))` | 0.129266 |  |
| U8 | Calc. Thk. 304.1.2 3b (t) – row 1 [mm] | `=(J8*(N8+2*S8))/(2*((O8*P8*Q8)-(J8*(1-R8))))` | 0.0968816 |  |
| V8 | Calc. Thk. with CA (tm) – row 1 [mm] | `=S8+MAX(T8,U8)` | 0.129266 |  |
| W8 | Required Thk. (+ 12.5% Mill Tol.) (tnom) – row 1 [mm] | `=V8/(1-0.125)` | 0.147733 |  |
| X8 | If Sel. Thk > Req'd Thk – row 1 | `=IF(M8>W8,"Yes","No")` | Yes |  |
| Z8 | Check Index for Thk – row 1 | `=W8/M8` | 0.0533331 |  |
| J9 | Internal Pressure in Calc. (P) – row 2 [kPa] | `=H9*100` | 1400 |  |
| N9 | Internal Dia (d) – row 2 [mm] | `=K9-2*M9` | 20.93 |  |
| T9 | Calc. Thk. 304.1.2 3a (t) – row 2 [mm] | `=(J9*K9)/(2*((O9*P9*Q9)+(J9*R9)))` | 0.161552 |  |
| U9 | Calc. Thk. 304.1.2 3b (t) – row 2 [mm] | `=(J9*(N9+2*S9))/(2*((O9*P9*Q9)-(J9*(1-R9))))` | 0.128337 |  |
| V9 | Calc. Thk. with CA (tm) – row 2 [mm] | `=S9+MAX(T9,U9)` | 0.161552 |  |
| W9 | Required Thk. (+ 12.5% Mill Tol.) (tnom) – row 2 [mm] | `=V9/(1-0.125)` | 0.184631 |  |
| X9 | If Sel. Thk > Req'd Thk – row 2 | `=IF(M9>W9,"Yes","No")` | Yes |  |
| Z9 | Check Index for Thk – row 2 | `=W9/M9` | 0.0643315 |  |
| J10 | Internal Pressure in Calc. (P) – row 3 [kPa] | `=H10*100` | 1400 |  |
| N10 | Internal Dia (d) – row 3 [mm] | `=K10-2*M10` | 26.64 |  |
| T10 | Calc. Thk. 304.1.2 3a (t) – row 3 [mm] | `=(J10*K10)/(2*((O10*P10*Q10)+(J10*R10)))` | 0.202319 |  |
| U10 | Calc. Thk. 304.1.2 3b (t) – row 3 [mm] | `=(J10*(N10+2*S10))/(2*((O10*P10*Q10)-(J10*(1-R10))))` | 0.16335 |  |
| V10 | Calc. Thk. with CA (tm) – row 3 [mm] | `=S10+MAX(T10,U10)` | 0.202319 |  |
| W10 | Required Thk. (+ 12.5% Mill Tol.) (tnom) – row 3 [mm] | `=V10/(1-0.125)` | 0.231222 |  |
| X10 | If Sel. Thk > Req'd Thk – row 3 | `=IF(M10>W10,"Yes","No")` | Yes |  |
| Z10 | Check Index for Thk – row 3 | `=W10/M10` | 0.0684088 |  |
| J11 | Internal Pressure in Calc. (P) – row 4 [kPa] | `=H11*100` | 1400 |  |
| N11 | Internal Dia (d) – row 4 [mm] | `=K11-2*M11` | 40.9 |  |
| T11 | Calc. Thk. 304.1.2 3a (t) – row 4 [mm] | `=(J11*K11)/(2*((O11*P11*Q11)+(J11*R11)))` | 0.292333 |  |
| U11 | Calc. Thk. 304.1.2 3b (t) – row 4 [mm] | `=(J11*(N11+2*S11))/(2*((O11*P11*Q11)-(J11*(1-R11))))` | 0.250788 |  |
| V11 | Calc. Thk. with CA (tm) – row 4 [mm] | `=S11+MAX(T11,U11)` | 0.292333 |  |
| W11 | Required Thk. (+ 12.5% Mill Tol.) (tnom) – row 4 [mm] | `=V11/(1-0.125)` | 0.334095 |  |
| X11 | If Sel. Thk > Req'd Thk – row 4 | `=IF(M11>W11,"Yes","No")` | Yes |  |
| Z11 | Check Index for Thk – row 4 | `=W11/M11` | 0.0907866 |  |
| J12 | Internal Pressure in Calc. (P) – row 5 [kPa] | `=H12*100` | 1400 |  |
| N12 | Internal Dia (d) – row 5 [mm] | `=K12-2*M12` | 52.51 |  |
| T12 | Calc. Thk. 304.1.2 3a (t) – row 5 [mm] | `=(J12*K12)/(2*((O12*P12*Q12)+(J12*R12)))` | 0.365447 |  |
| U12 | Calc. Thk. 304.1.2 3b (t) – row 5 [mm] | `=(J12*(N12+2*S12))/(2*((O12*P12*Q12)-(J12*(1-R12))))` | 0.321978 |  |
| V12 | Calc. Thk. with CA (tm) – row 5 [mm] | `=S12+MAX(T12,U12)` | 0.365447 |  |
| W12 | Required Thk. (+ 12.5% Mill Tol.) (tnom) – row 5 [mm] | `=V12/(1-0.125)` | 0.417653 |  |
| X12 | If Sel. Thk > Req'd Thk – row 5 | `=IF(M12>W12,"Yes","No")` | Yes |  |
| Z12 | Check Index for Thk – row 5 | `=W12/M12` | 0.106817 |  |
| J13 | Internal Pressure in Calc. (P) – row 6 [kPa] | `=H13*100` | 1400 |  |
| N13 | Internal Dia (d) – row 6 [mm] | `=K13-2*M13` | 66.93 |  |
| T13 | Calc. Thk. 304.1.2 3a (t) – row 6 [mm] | `=(J13*K13)/(2*((O13*P13*Q13)+(J13*R13)))` | 0.442376 |  |
| U13 | Calc. Thk. 304.1.2 3b (t) – row 6 [mm] | `=(J13*(N13+2*S13))/(2*((O13*P13*Q13)-(J13*(1-R13))))` | 0.410398 |  |
| V13 | Calc. Thk. with CA (tm) – row 6 [mm] | `=S13+MAX(T13,U13)` | 0.442376 |  |
| W13 | Required Thk. (+ 12.5% Mill Tol.) (tnom) – row 6 [mm] | `=V13/(1-0.125)` | 0.505573 |  |
| X13 | If Sel. Thk > Req'd Thk – row 6 | `=IF(M13>W13,"Yes","No")` | Yes |  |
| Z13 | Check Index for Thk – row 6 | `=W13/M13` | 0.165762 |  |
| J14 | Internal Pressure in Calc. (P) – row 7 [kPa] | `=H14*100` | 1400 |  |
| N14 | Internal Dia (d) – row 7 [mm] | `=K14-2*M14` | 82.8 |  |
| T14 | Calc. Thk. 304.1.2 3a (t) – row 7 [mm] | `=(J14*K14)/(2*((O14*P14*Q14)+(J14*R14)))` | 0.538508 |  |
| U14 | Calc. Thk. 304.1.2 3b (t) – row 7 [mm] | `=(J14*(N14+2*S14))/(2*((O14*P14*Q14)-(J14*(1-R14))))` | 0.507708 |  |
| V14 | Calc. Thk. with CA (tm) – row 7 [mm] | `=S14+MAX(T14,U14)` | 0.538508 |  |
| W14 | Required Thk. (+ 12.5% Mill Tol.) (tnom) – row 7 [mm] | `=V14/(1-0.125)` | 0.615438 |  |
| X14 | If Sel. Thk > Req'd Thk – row 7 | `=IF(M14>W14,"Yes","No")` | Yes |  |
| Z14 | Check Index for Thk – row 7 | `=W14/M14` | 0.201783 |  |
| J15 | Internal Pressure in Calc. (P) – row 8 [kPa] | `=H15*100` | 1800 |  |
| N15 | Internal Dia (d) – row 8 [mm] | `=K15-2*M15` | 102.26 |  |
| T15 | Calc. Thk. 304.1.2 3a (t) – row 8 [mm] | `=(J15*K15)/(2*((O15*P15*Q15)+(J15*R15)))` | 0.741566 |  |
| U15 | Calc. Thk. 304.1.2 3b (t) – row 8 [mm] | `=(J15*(N15+2*S15))/(2*((O15*P15*Q15)-(J15*(1-R15))))` | 0.711613 |  |
| V15 | Calc. Thk. with CA (tm) – row 8 [mm] | `=S15+MAX(T15,U15)` | 3.74157 |  |
| W15 | Required Thk. (+ 12.5% Mill Tol.) (tnom) – row 8 [mm] | `=V15/(1-0.125)` | 4.27608 |  |
| X15 | If Sel. Thk > Req'd Thk – row 8 | `=IF(M15>W15,"Yes","No")` | Yes |  |
| Z15 | Check Index for Thk – row 8 | `=W15/M15` | 0.710311 |  |
| J16 | Internal Pressure in Calc. (P) – row 9 [kPa] | `=H16*100` | 1800 |  |
| N16 | Internal Dia (d) – row 9 [mm] | `=K16-2*M16` | 154.06 |  |
| T16 | Calc. Thk. 304.1.2 3a (t) – row 9 [mm] | `=(J16*K16)/(2*((O16*P16*Q16)+(J16*R16)))` | 1.09178 |  |
| U16 | Calc. Thk. 304.1.2 3b (t) – row 9 [mm] | `=(J16*(N16+2*S16))/(2*((O16*P16*Q16)-(J16*(1-R16))))` | 1.0521 |  |
| V16 | Calc. Thk. with CA (tm) – row 9 [mm] | `=S16+MAX(T16,U16)` | 4.09178 |  |
| W16 | Required Thk. (+ 12.5% Mill Tol.) (tnom) – row 9 [mm] | `=V16/(1-0.125)` | 4.67632 |  |
| X16 | If Sel. Thk > Req'd Thk – row 9 | `=IF(M16>W16,"Yes","No")` | Yes |  |
| Z16 | Check Index for Thk – row 9 | `=W16/M16` | 0.657711 |  |
| J17 | Internal Pressure in Calc. (P) – row 10 [kPa] | `=H17*100` | 1800 |  |
| N17 | Internal Dia (d) – row 10 [mm] | `=K17-2*M17` | 202.72 |  |
| T17 | Calc. Thk. 304.1.2 3a (t) – row 10 [mm] | `=(J17*K17)/(2*((O17*P17*Q17)+(J17*R17)))` | 1.42137 |  |
| U17 | Calc. Thk. 304.1.2 3b (t) – row 10 [mm] | `=(J17*(N17+2*S17))/(2*((O17*P17*Q17)-(J17*(1-R17))))` | 1.37195 |  |
| V17 | Calc. Thk. with CA (tm) – row 10 [mm] | `=S17+MAX(T17,U17)` | 4.42137 |  |
| W17 | Required Thk. (+ 12.5% Mill Tol.) (tnom) – row 10 [mm] | `=V17/(1-0.125)` | 5.05299 |  |
| X17 | If Sel. Thk > Req'd Thk – row 10 | `=IF(M17>W17,"Yes","No")` | Yes |  |
| Z17 | Check Index for Thk – row 10 | `=W17/M17` | 0.617725 |  |
| J18 | Internal Pressure in Calc. (P) – row 11 [kPa] | `=H18*100` | 1800 |  |
| N18 | Internal Dia (d) – row 11 [mm] | `=K18-2*M18` | 254.51 |  |
| T18 | Calc. Thk. 304.1.2 3a (t) – row 11 [mm] | `=(J18*K18)/(2*((O18*P18*Q18)+(J18*R18)))` | 1.77152 |  |
| U18 | Calc. Thk. 304.1.2 3b (t) – row 11 [mm] | `=(J18*(N18+2*S18))/(2*((O18*P18*Q18)-(J18*(1-R18))))` | 1.71238 |  |
| V18 | Calc. Thk. with CA (tm) – row 11 [mm] | `=S18+MAX(T18,U18)` | 4.77152 |  |
| W18 | Required Thk. (+ 12.5% Mill Tol.) (tnom) – row 11 [mm] | `=V18/(1-0.125)` | 5.45316 |  |
| X18 | If Sel. Thk > Req'd Thk – row 11 | `=IF(M18>W18,"Yes","No")` | Yes |  |
| Z18 | Check Index for Thk – row 11 | `=W18/M18` | 0.588259 |  |
| J19 | Internal Pressure in Calc. (P) – row 12 [kPa] | `=H19*100` | 1800 |  |
| N19 | Internal Dia (d) – row 12 [mm] | `=K19-2*M19` | 304.79 |  |
| T19 | Calc. Thk. 304.1.2 3a (t) – row 12 [mm] | `=(J19*K19)/(2*((O19*P19*Q19)+(J19*R19)))` | 2.1011 |  |
| U19 | Calc. Thk. 304.1.2 3b (t) – row 12 [mm] | `=(J19*(N19+2*S19))/(2*((O19*P19*Q19)-(J19*(1-R19))))` | 2.04288 |  |
| V19 | Calc. Thk. with CA (tm) – row 12 [mm] | `=S19+MAX(T19,U19)` | 5.1011 |  |
| W19 | Required Thk. (+ 12.5% Mill Tol.) (tnom) – row 12 [mm] | `=V19/(1-0.125)` | 5.82983 |  |
| X19 | If Sel. Thk > Req'd Thk – row 12 | `=IF(M19>W19,"Yes","No")` | Yes |  |
| Z19 | Check Index for Thk – row 12 | `=W19/M19` | 0.611735 |  |
| J20 | Internal Pressure in Calc. (P) – row 13 [kPa] | `=H20*100` | 1800 |  |
| N20 | Internal Dia (d) – row 13 [mm] | `=K20-2*M20` | 13.88 |  |
| R20 | Eqn. Trans Coeff (Y) – row 13 | `=(N20+2*S20)/(K20+N20+2*S20)` | 0.441654 |  |
| T20 | Calc. Thk. 304.1.2 3a (t) – row 13 [mm] | `=(J20*K20)/(2*((O20*P20*Q20)+(J20*R20)))` | 0.138377 |  |
| U20 | Calc. Thk. 304.1.2 3b (t) – row 13 [mm] | `=(J20*(N20+2*S20))/(2*((O20*P20*Q20)-(J20*(1-R20))))` | 0.110895 |  |
| V20 | Calc. Thk. with CA (tm) – row 13 [mm] | `=S20+MAX(T20,U20)` | 1.63838 |  |
| W20 | Required Thk. (+ 12.5% Mill Tol.) (tnom) – row 13 [mm] | `=V20/(1-0.125)` | 1.87243 |  |
| X20 | If Sel. Thk > Req'd Thk – row 13 | `=IF(M20>W20,"Yes","No")` | Yes |  |
| Z20 | Check Index for Thk – row 13 | `=W20/M20` | 0.501992 |  |
| J21 | Internal Pressure in Calc. (P) – row 14 [kPa] | `=H21*100` | 1800 |  |
| N21 | Internal Dia (d) – row 14 [mm] | `=K21-2*M21` | 18.85 |  |
| T21 | Calc. Thk. 304.1.2 3a (t) – row 14 [mm] | `=(J21*K21)/(2*((O21*P21*Q21)+(J21*R21)))` | 0.173032 |  |
| U21 | Calc. Thk. 304.1.2 3b (t) – row 14 [mm] | `=(J21*(N21+2*S21))/(2*((O21*P21*Q21)-(J21*(1-R21))))` | 0.143624 |  |
| V21 | Calc. Thk. with CA (tm) – row 14 [mm] | `=S21+MAX(T21,U21)` | 1.67303 |  |
| W21 | Required Thk. (+ 12.5% Mill Tol.) (tnom) – row 14 [mm] | `=V21/(1-0.125)` | 1.91204 |  |
| X21 | If Sel. Thk > Req'd Thk – row 14 | `=IF(M21>W21,"Yes","No")` | Yes |  |
| Z21 | Check Index for Thk – row 14 | `=W21/M21` | 0.489012 |  |
| J22 | Internal Pressure in Calc. (P) – row 15 [kPa] | `=H22*100` | 1800 |  |
| N22 | Internal Dia (d) – row 15 [mm] | `=K22-2*M22` | 24.3 |  |
| T22 | Calc. Thk. 304.1.2 3a (t) – row 15 [mm] | `=(J22*K22)/(2*((O22*P22*Q22)+(J22*R22)))` | 0.216696 |  |
| U22 | Calc. Thk. 304.1.2 3b (t) – row 15 [mm] | `=(J22*(N22+2*S22))/(2*((O22*P22*Q22)-(J22*(1-R22))))` | 0.179448 |  |
| V22 | Calc. Thk. with CA (tm) – row 15 [mm] | `=S22+MAX(T22,U22)` | 1.7167 |  |
| W22 | Required Thk. (+ 12.5% Mill Tol.) (tnom) – row 15 [mm] | `=V22/(1-0.125)` | 1.96194 |  |
| X22 | If Sel. Thk > Req'd Thk – row 15 | `=IF(M22>W22,"Yes","No")` | Yes |  |
| Z22 | Check Index for Thk – row 15 | `=W22/M22` | 0.431195 |  |
| J23 | Internal Pressure in Calc. (P) – row 16 [kPa] | `=H23*100` | 1800 |  |
| N23 | Internal Dia (d) – row 16 [mm] | `=K23-2*M23` | 38.1 |  |
| T23 | Calc. Thk. 304.1.2 3a (t) – row 16 [mm] | `=(J23*K23)/(2*((O23*P23*Q23)+(J23*R23)))` | 0.313106 |  |
| U23 | Calc. Thk. 304.1.2 3b (t) – row 16 [mm] | `=(J23*(N23+2*S23))/(2*((O23*P23*Q23)-(J23*(1-R23))))` | 0.270158 |  |
| V23 | Calc. Thk. with CA (tm) – row 16 [mm] | `=S23+MAX(T23,U23)` | 1.81311 |  |
| W23 | Required Thk. (+ 12.5% Mill Tol.) (tnom) – row 16 [mm] | `=V23/(1-0.125)` | 2.07212 |  |
| X23 | If Sel. Thk > Req'd Thk – row 16 | `=IF(M23>W23,"Yes","No")` | Yes |  |
| Z23 | Check Index for Thk – row 16 | `=W23/M23` | 0.407898 |  |
| J24 | Internal Pressure in Calc. (P) – row 17 [kPa] | `=H24*100` | 1800 |  |
| N24 | Internal Dia (d) – row 17 [mm] | `=K24-2*M24` | 49.25 |  |
| T24 | Calc. Thk. 304.1.2 3a (t) – row 17 [mm] | `=(J24*K24)/(2*((O24*P24*Q24)+(J24*R24)))` | 0.391414 |  |
| U24 | Calc. Thk. 304.1.2 3b (t) – row 17 [mm] | `=(J24*(N24+2*S24))/(2*((O24*P24*Q24)-(J24*(1-R24))))` | 0.343449 |  |
| V24 | Calc. Thk. with CA (tm) – row 17 [mm] | `=S24+MAX(T24,U24)` | 1.89141 |  |
| W24 | Required Thk. (+ 12.5% Mill Tol.) (tnom) – row 17 [mm] | `=V24/(1-0.125)` | 2.16162 |  |
| X24 | If Sel. Thk > Req'd Thk – row 17 | `=IF(M24>W24,"Yes","No")` | Yes |  |
| Z24 | Check Index for Thk – row 17 | `=W24/M24` | 0.390183 |  |
| J25 | Internal Pressure in Calc. (P) – row 18 [kPa] | `=H25*100` | 1800 |  |
| N25 | Internal Dia (d) – row 18 [mm] | `=K25-2*M25` | 62.71 |  |
| T25 | Calc. Thk. 304.1.2 3a (t) – row 18 [mm] | `=(J25*K25)/(2*((O25*P25*Q25)+(J25*R25)))` | 0.473811 |  |
| U25 | Calc. Thk. 304.1.2 3b (t) – row 18 [mm] | `=(J25*(N25+2*S25))/(2*((O25*P25*Q25)-(J25*(1-R25))))` | 0.431924 |  |
| V25 | Calc. Thk. with CA (tm) – row 18 [mm] | `=S25+MAX(T25,U25)` | 1.97381 |  |
| W25 | Required Thk. (+ 12.5% Mill Tol.) (tnom) – row 18 [mm] | `=V25/(1-0.125)` | 2.25578 |  |
| X25 | If Sel. Thk > Req'd Thk – row 18 | `=IF(M25>W25,"Yes","No")` | Yes |  |
| Z25 | Check Index for Thk – row 18 | `=W25/M25` | 0.437167 |  |
| J26 | Internal Pressure in Calc. (P) – row 19 [kPa] | `=H26*100` | 1800 |  |
| N26 | Internal Dia (d) – row 19 [mm] | `=K26-2*M26` | 77.92 |  |
| T26 | Calc. Thk. 304.1.2 3a (t) – row 19 [mm] | `=(J26*K26)/(2*((O26*P26*Q26)+(J26*R26)))` | 0.576773 |  |
| U26 | Calc. Thk. 304.1.2 3b (t) – row 19 [mm] | `=(J26*(N26+2*S26))/(2*((O26*P26*Q26)-(J26*(1-R26))))` | 0.531902 |  |
| V26 | Calc. Thk. with CA (tm) – row 19 [mm] | `=S26+MAX(T26,U26)` | 2.07677 |  |
| W26 | Required Thk. (+ 12.5% Mill Tol.) (tnom) – row 19 [mm] | `=V26/(1-0.125)` | 2.37346 |  |
| X26 | If Sel. Thk > Req'd Thk – row 19 | `=IF(M26>W26,"Yes","No")` | Yes |  |
| Z26 | Check Index for Thk – row 19 | `=W26/M26` | 0.432323 |  |
| J27 | Internal Pressure in Calc. (P) – row 20 [kPa] | `=H27*100` | 1800 |  |
| N27 | Internal Dia (d) – row 20 [mm] | `=K27-2*M27` | 102.26 |  |
| T27 | Calc. Thk. 304.1.2 3a (t) – row 20 [mm] | `=(J27*K27)/(2*((O27*P27*Q27)+(J27*R27)))` | 0.741566 |  |
| U27 | Calc. Thk. 304.1.2 3b (t) – row 20 [mm] | `=(J27*(N27+2*S27))/(2*((O27*P27*Q27)-(J27*(1-R27))))` | 0.691893 |  |
| V27 | Calc. Thk. with CA (tm) – row 20 [mm] | `=S27+MAX(T27,U27)` | 2.24157 |  |
| W27 | Required Thk. (+ 12.5% Mill Tol.) (tnom) – row 20 [mm] | `=V27/(1-0.125)` | 2.56179 |  |
| X27 | If Sel. Thk > Req'd Thk – row 20 | `=IF(M27>W27,"Yes","No")` | Yes |  |
| Z27 | Check Index for Thk – row 20 | `=W27/M27` | 0.425546 |  |
| J28 | Internal Pressure in Calc. (P) – row 21 [kPa] | `=H28*100` | 1800 |  |
| N28 | Internal Dia (d) – row 21 [mm] | `=K28-2*M28` | 154.06 |  |
| T28 | Calc. Thk. 304.1.2 3a (t) – row 21 [mm] | `=(J28*K28)/(2*((O28*P28*Q28)+(J28*R28)))` | 1.09178 |  |
| U28 | Calc. Thk. 304.1.2 3b (t) – row 21 [mm] | `=(J28*(N28+2*S28))/(2*((O28*P28*Q28)-(J28*(1-R28))))` | 1.03238 |  |
| V28 | Calc. Thk. with CA (tm) – row 21 [mm] | `=S28+MAX(T28,U28)` | 2.59178 |  |
| W28 | Required Thk. (+ 12.5% Mill Tol.) (tnom) – row 21 [mm] | `=V28/(1-0.125)` | 2.96204 |  |
| X28 | If Sel. Thk > Req'd Thk – row 21 | `=IF(M28>W28,"Yes","No")` | Yes |  |
| Z28 | Check Index for Thk – row 21 | `=W28/M28` | 0.416601 |  |
| J29 | Internal Pressure in Calc. (P) – row 22 [kPa] | `=H29*100` | 1800 |  |
| N29 | Internal Dia (d) – row 22 [mm] | `=K29-2*M29` | 202.72 |  |
| T29 | Calc. Thk. 304.1.2 3a (t) – row 22 [mm] | `=(J29*K29)/(2*((O29*P29*Q29)+(J29*R29)))` | 1.42137 |  |
| U29 | Calc. Thk. 304.1.2 3b (t) – row 22 [mm] | `=(J29*(N29+2*S29))/(2*((O29*P29*Q29)-(J29*(1-R29))))` | 1.35223 |  |
| V29 | Calc. Thk. with CA (tm) – row 22 [mm] | `=S29+MAX(T29,U29)` | 2.92137 |  |
| W29 | Required Thk. (+ 12.5% Mill Tol.) (tnom) – row 22 [mm] | `=V29/(1-0.125)` | 3.3387 |  |
| X29 | If Sel. Thk > Req'd Thk – row 22 | `=IF(M29>W29,"Yes","No")` | Yes |  |
| Z29 | Check Index for Thk – row 22 | `=W29/M29` | 0.408155 |  |
| J30 | Internal Pressure in Calc. (P) – row 23 [kPa] | `=H30*100` | 1800 |  |
| N30 | Internal Dia (d) – row 23 [mm] | `=K30-2*M30` | 254.51 |  |
| T30 | Calc. Thk. 304.1.2 3a (t) – row 23 [mm] | `=(J30*K30)/(2*((O30*P30*Q30)+(J30*R30)))` | 1.77152 |  |
| U30 | Calc. Thk. 304.1.2 3b (t) – row 23 [mm] | `=(J30*(N30+2*S30))/(2*((O30*P30*Q30)-(J30*(1-R30))))` | 1.69266 |  |
| V30 | Calc. Thk. with CA (tm) – row 23 [mm] | `=S30+MAX(T30,U30)` | 3.27152 |  |
| W30 | Required Thk. (+ 12.5% Mill Tol.) (tnom) – row 23 [mm] | `=V30/(1-0.125)` | 3.73888 |  |
| X30 | If Sel. Thk > Req'd Thk – row 23 | `=IF(M30>W30,"Yes","No")` | Yes |  |
| Z30 | Check Index for Thk – row 23 | `=W30/M30` | 0.403331 |  |
| J31 | Internal Pressure in Calc. (P) – row 24 [kPa] | `=H31*100` | 1800 |  |
| N31 | Internal Dia (d) – row 24 [mm] | `=K31-2*M31` | 304.79 |  |
| T31 | Calc. Thk. 304.1.2 3a (t) – row 24 [mm] | `=(J31*K31)/(2*((O31*P31*Q31)+(J31*R31)))` | 2.1011 |  |
| U31 | Calc. Thk. 304.1.2 3b (t) – row 24 [mm] | `=(J31*(N31+2*S31))/(2*((O31*P31*Q31)-(J31*(1-R31))))` | 2.02316 |  |
| V31 | Calc. Thk. with CA (tm) – row 24 [mm] | `=S31+MAX(T31,U31)` | 3.6011 |  |
| W31 | Required Thk. (+ 12.5% Mill Tol.) (tnom) – row 24 [mm] | `=V31/(1-0.125)` | 4.11555 |  |
| X31 | If Sel. Thk > Req'd Thk – row 24 | `=IF(M31>W31,"Yes","No")` | Yes |  |
| Z31 | Check Index for Thk – row 24 | `=W31/M31` | 0.431852 |  |
| J32 | Internal Pressure in Calc. (P) – row 25 [kPa] | `=H32*100` | 1400 |  |
| N32 | Internal Dia (d) – row 25 [mm] | `=K32-2*M32` | 15.8 |  |
| T32 | Calc. Thk. 304.1.2 3a (t) – row 25 [mm] | `=(J32*K32)/(2*((O32*P32*Q32)+(J32*R32)))` | 0.129266 |  |
| U32 | Calc. Thk. 304.1.2 3b (t) – row 25 [mm] | `=(J32*(N32+2*S32))/(2*((O32*P32*Q32)-(J32*(1-R32))))` | 0.0968816 |  |
| V32 | Calc. Thk. with CA (tm) – row 25 [mm] | `=S32+MAX(T32,U32)` | 0.129266 |  |
| W32 | Required Thk. (+ 12.5% Mill Tol.) (tnom) – row 25 [mm] | `=V32/(1-0.125)` | 0.147733 |  |
| X32 | If Sel. Thk > Req'd Thk – row 25 | `=IF(M32>W32,"Yes","No")` | Yes |  |
| Z32 | Check Index for Thk – row 25 | `=W32/M32` | 0.0533331 |  |
| J33 | Internal Pressure in Calc. (P) – row 26 [kPa] | `=H33*100` | 1400 |  |
| N33 | Internal Dia (d) – row 26 [mm] | `=K33-2*M33` | 20.93 |  |
| T33 | Calc. Thk. 304.1.2 3a (t) – row 26 [mm] | `=(J33*K33)/(2*((O33*P33*Q33)+(J33*R33)))` | 0.161552 |  |
| U33 | Calc. Thk. 304.1.2 3b (t) – row 26 [mm] | `=(J33*(N33+2*S33))/(2*((O33*P33*Q33)-(J33*(1-R33))))` | 0.128337 |  |
| V33 | Calc. Thk. with CA (tm) – row 26 [mm] | `=S33+MAX(T33,U33)` | 0.161552 |  |
| W33 | Required Thk. (+ 12.5% Mill Tol.) (tnom) – row 26 [mm] | `=V33/(1-0.125)` | 0.184631 |  |
| X33 | If Sel. Thk > Req'd Thk – row 26 | `=IF(M33>W33,"Yes","No")` | Yes |  |
| Z33 | Check Index for Thk – row 26 | `=W33/M33` | 0.0643315 |  |
| J34 | Internal Pressure in Calc. (P) – row 27 [kPa] | `=H34*100` | 1400 |  |
| N34 | Internal Dia (d) – row 27 [mm] | `=K34-2*M34` | 26.64 |  |
| T34 | Calc. Thk. 304.1.2 3a (t) – row 27 [mm] | `=(J34*K34)/(2*((O34*P34*Q34)+(J34*R34)))` | 0.202319 |  |
| U34 | Calc. Thk. 304.1.2 3b (t) – row 27 [mm] | `=(J34*(N34+2*S34))/(2*((O34*P34*Q34)-(J34*(1-R34))))` | 0.16335 |  |
| V34 | Calc. Thk. with CA (tm) – row 27 [mm] | `=S34+MAX(T34,U34)` | 0.202319 |  |
| W34 | Required Thk. (+ 12.5% Mill Tol.) (tnom) – row 27 [mm] | `=V34/(1-0.125)` | 0.231222 |  |
| X34 | If Sel. Thk > Req'd Thk – row 27 | `=IF(M34>W34,"Yes","No")` | Yes |  |
| Z34 | Check Index for Thk – row 27 | `=W34/M34` | 0.0684088 |  |
| J35 | Internal Pressure in Calc. (P) – row 28 [kPa] | `=H35*100` | 1400 |  |
| N35 | Internal Dia (d) – row 28 [mm] | `=K35-2*M35` | 40.9 |  |
| T35 | Calc. Thk. 304.1.2 3a (t) – row 28 [mm] | `=(J35*K35)/(2*((O35*P35*Q35)+(J35*R35)))` | 0.292333 |  |
| U35 | Calc. Thk. 304.1.2 3b (t) – row 28 [mm] | `=(J35*(N35+2*S35))/(2*((O35*P35*Q35)-(J35*(1-R35))))` | 0.250788 |  |
| V35 | Calc. Thk. with CA (tm) – row 28 [mm] | `=S35+MAX(T35,U35)` | 0.292333 |  |
| W35 | Required Thk. (+ 12.5% Mill Tol.) (tnom) – row 28 [mm] | `=V35/(1-0.125)` | 0.334095 |  |
| X35 | If Sel. Thk > Req'd Thk – row 28 | `=IF(M35>W35,"Yes","No")` | Yes |  |
| Z35 | Check Index for Thk – row 28 | `=W35/M35` | 0.0907866 |  |
| J36 | Internal Pressure in Calc. (P) – row 29 [kPa] | `=H36*100` | 1400 |  |
| N36 | Internal Dia (d) – row 29 [mm] | `=K36-2*M36` | 52.51 |  |
| T36 | Calc. Thk. 304.1.2 3a (t) – row 29 [mm] | `=(J36*K36)/(2*((O36*P36*Q36)+(J36*R36)))` | 0.365447 |  |
| U36 | Calc. Thk. 304.1.2 3b (t) – row 29 [mm] | `=(J36*(N36+2*S36))/(2*((O36*P36*Q36)-(J36*(1-R36))))` | 0.321978 |  |
| V36 | Calc. Thk. with CA (tm) – row 29 [mm] | `=S36+MAX(T36,U36)` | 0.365447 |  |
| W36 | Required Thk. (+ 12.5% Mill Tol.) (tnom) – row 29 [mm] | `=V36/(1-0.125)` | 0.417653 |  |
| X36 | If Sel. Thk > Req'd Thk – row 29 | `=IF(M36>W36,"Yes","No")` | Yes |  |
| Z36 | Check Index for Thk – row 29 | `=W36/M36` | 0.106817 |  |
| J37 | Internal Pressure in Calc. (P) – row 30 [kPa] | `=H37*100` | 1400 |  |
| N37 | Internal Dia (d) – row 30 [mm] | `=K37-2*M37` | 66.93 |  |
| T37 | Calc. Thk. 304.1.2 3a (t) – row 30 [mm] | `=(J37*K37)/(2*((O37*P37*Q37)+(J37*R37)))` | 0.442376 |  |
| U37 | Calc. Thk. 304.1.2 3b (t) – row 30 [mm] | `=(J37*(N37+2*S37))/(2*((O37*P37*Q37)-(J37*(1-R37))))` | 0.410398 |  |
| V37 | Calc. Thk. with CA (tm) – row 30 [mm] | `=S37+MAX(T37,U37)` | 0.442376 |  |
| W37 | Required Thk. (+ 12.5% Mill Tol.) (tnom) – row 30 [mm] | `=V37/(1-0.125)` | 0.505573 |  |
| X37 | If Sel. Thk > Req'd Thk – row 30 | `=IF(M37>W37,"Yes","No")` | Yes |  |
| Z37 | Check Index for Thk – row 30 | `=W37/M37` | 0.165762 |  |
| J38 | Internal Pressure in Calc. (P) – row 31 [kPa] | `=H38*100` | 1400 |  |
| N38 | Internal Dia (d) – row 31 [mm] | `=K38-2*M38` | 82.8 |  |
| T38 | Calc. Thk. 304.1.2 3a (t) – row 31 [mm] | `=(J38*K38)/(2*((O38*P38*Q38)+(J38*R38)))` | 0.538508 |  |
| U38 | Calc. Thk. 304.1.2 3b (t) – row 31 [mm] | `=(J38*(N38+2*S38))/(2*((O38*P38*Q38)-(J38*(1-R38))))` | 0.507708 |  |
| V38 | Calc. Thk. with CA (tm) – row 31 [mm] | `=S38+MAX(T38,U38)` | 0.538508 |  |
| W38 | Required Thk. (+ 12.5% Mill Tol.) (tnom) – row 31 [mm] | `=V38/(1-0.125)` | 0.615438 |  |
| X38 | If Sel. Thk > Req'd Thk – row 31 | `=IF(M38>W38,"Yes","No")` | Yes |  |
| Z38 | Check Index for Thk – row 31 | `=W38/M38` | 0.201783 |  |
| J39 | Internal Pressure in Calc. (P) – row 32 [kPa] | `=H39*100` | 1400 |  |
| N39 | Internal Dia (d) – row 32 [mm] | `=K39-2*M39` | 108.2 |  |
| T39 | Calc. Thk. 304.1.2 3a (t) – row 32 [mm] | `=(J39*K39)/(2*((O39*P39*Q39)+(J39*R39)))` | 0.692368 |  |
| U39 | Calc. Thk. 304.1.2 3b (t) – row 32 [mm] | `=(J39*(N39+2*S39))/(2*((O39*P39*Q39)-(J39*(1-R39))))` | 0.663455 |  |
| V39 | Calc. Thk. with CA (tm) – row 32 [mm] | `=S39+MAX(T39,U39)` | 0.692368 |  |
| W39 | Required Thk. (+ 12.5% Mill Tol.) (tnom) – row 32 [mm] | `=V39/(1-0.125)` | 0.791277 |  |
| X39 | If Sel. Thk > Req'd Thk – row 32 | `=IF(M39>W39,"Yes","No")` | Yes |  |
| Z39 | Check Index for Thk – row 32 | `=W39/M39` | 0.259435 |  |

### Hard-coded numbers inside formulas (candidates for named inputs with a source)

- W8 (Required Thk. (+ 12.5% Mill Tol.) (tnom) – row 1): 0.125
- W9 (Required Thk. (+ 12.5% Mill Tol.) (tnom) – row 2): 0.125
- W10 (Required Thk. (+ 12.5% Mill Tol.) (tnom) – row 3): 0.125
- W11 (Required Thk. (+ 12.5% Mill Tol.) (tnom) – row 4): 0.125
- W12 (Required Thk. (+ 12.5% Mill Tol.) (tnom) – row 5): 0.125
- W13 (Required Thk. (+ 12.5% Mill Tol.) (tnom) – row 6): 0.125
- W14 (Required Thk. (+ 12.5% Mill Tol.) (tnom) – row 7): 0.125
- W15 (Required Thk. (+ 12.5% Mill Tol.) (tnom) – row 8): 0.125
- W16 (Required Thk. (+ 12.5% Mill Tol.) (tnom) – row 9): 0.125
- W17 (Required Thk. (+ 12.5% Mill Tol.) (tnom) – row 10): 0.125
- W18 (Required Thk. (+ 12.5% Mill Tol.) (tnom) – row 11): 0.125
- W19 (Required Thk. (+ 12.5% Mill Tol.) (tnom) – row 12): 0.125
- W20 (Required Thk. (+ 12.5% Mill Tol.) (tnom) – row 13): 0.125
- W21 (Required Thk. (+ 12.5% Mill Tol.) (tnom) – row 14): 0.125
- W22 (Required Thk. (+ 12.5% Mill Tol.) (tnom) – row 15): 0.125
- W23 (Required Thk. (+ 12.5% Mill Tol.) (tnom) – row 16): 0.125
- W24 (Required Thk. (+ 12.5% Mill Tol.) (tnom) – row 17): 0.125
- W25 (Required Thk. (+ 12.5% Mill Tol.) (tnom) – row 18): 0.125
- W26 (Required Thk. (+ 12.5% Mill Tol.) (tnom) – row 19): 0.125
- W27 (Required Thk. (+ 12.5% Mill Tol.) (tnom) – row 20): 0.125
- W28 (Required Thk. (+ 12.5% Mill Tol.) (tnom) – row 21): 0.125
- W29 (Required Thk. (+ 12.5% Mill Tol.) (tnom) – row 22): 0.125
- W30 (Required Thk. (+ 12.5% Mill Tol.) (tnom) – row 23): 0.125
- W31 (Required Thk. (+ 12.5% Mill Tol.) (tnom) – row 24): 0.125
- W32 (Required Thk. (+ 12.5% Mill Tol.) (tnom) – row 25): 0.125
- W33 (Required Thk. (+ 12.5% Mill Tol.) (tnom) – row 26): 0.125
- W34 (Required Thk. (+ 12.5% Mill Tol.) (tnom) – row 27): 0.125
- W35 (Required Thk. (+ 12.5% Mill Tol.) (tnom) – row 28): 0.125
- W36 (Required Thk. (+ 12.5% Mill Tol.) (tnom) – row 29): 0.125
- W37 (Required Thk. (+ 12.5% Mill Tol.) (tnom) – row 30): 0.125
- W38 (Required Thk. (+ 12.5% Mill Tol.) (tnom) – row 31): 0.125
- W39 (Required Thk. (+ 12.5% Mill Tol.) (tnom) – row 32): 0.125

## Sheet: Schedule Table - CS & SS  (A1:V46)

(no formulas – data or text sheet)

## Sheet: B31.3 Table 302.3.4 WJQF Ej=0.9  (A1:B2)

(no formulas – data or text sheet)

