# Steps: EN 13480-3 Wall Thickness

| Field | Value |
|---|---|
| Workbook | `EN 13480 Wall Thickness - Ergane Base.xlsx`, sheet "Wall Thickness Calculation"; data in "Material_Ambient", "Material_Temperature", "Pipe_Geometry"; comparison in "WT-Compare" |
| Tickets | ENG-T-014 (this document), ENG-T-003 (spec), ENG-T-016 (module) |
| Standard | EN 13480-3. **The sheet gives no edition**; the spec is written for the 2024 edition |
| Status | Draft 0.1, 31.12.2026. **Not approved, not usable for a project.** No licensed copy was opened for it |
| Example | `cases/en-13480-wall-thickness.json`, recalculated by `check_steps.py`: 7 results, all agree with the sheet |

Clause marks: **S** = in the sheet only, CONFIRM. **P** = also seen in a public secondary source (section 7), still CONFIRM.
**–** = no clause in the sheet.

## 1. Inputs

| Input | Cell | Example | Source given in the sheet |
|---|---|---|---|
| Material (list name) | C3 | "Alloy Steel, ASTM A335 P22 Equivalent" = 11CrMo9-10, 1.7383 | – |
| Nominal size | E3 | DN 100 | – |
| Design temperature | F6 | 150 °C, typed exactly as the table heading | – |
| Design pressure, gauge | F7 | 40 bar | – |
| Joint coefficient z | F28 | 1 | – |
| Corrosion c₀, tolerance c₁, thinning c₂ | F30, F31, F32 | 1.5 mm, 12.5 %, 0 mm | – |

Read from the data sheets: elongation (F10), yield R_eH (F12), tensile R_m (F13), 0.2 % and 1.0 % proof strength at
temperature (F17, F18), outside diameter (F24). F14 and F15 are read but not used.

## 2. Steps

| # | Cell | In words | Clause | Mark |
|---|---|---|---|---|
| E1 | F8 | Pressure in MPa = bar / 10 | – | – |
| E2 | F10 to F18 | Look up the material by its exact name; strength at temperature by the exact heading | EN 10216-2, 10216-5, 10217-2, 10217-7 tables | S |
| E3 | F20 | Elongation below 30 %: design stress = smallest of yield/1.5 at room temperature, 0.2 % proof strength at temperature/1.5, tensile/2.4 | 5.2.1 | P, without the room-temperature term |
| E4 | F22 | Elongation 30 % to below 35 %: smaller of 1.0 % proof strength at temperature/1.5 and tensile/2.4 | 5.2.2 | P |
| E5 | F21 | Elongation 35 % or more: 1.0 % proof strength at temperature/1.5 | 5.2.2 | P |
| E6 | F19 | Design stress f = one of E3, E4, E5 by the elongation | 5.2 | P |
| E7 | F25 | Thin wall: pressure × outside diameter ÷ (2 × f × z + pressure) | 6.1, Eq. 6.1-1 | S |
| E8 | F26 | Thick wall: half the outside diameter × [1 − root of ((f·z − pressure) ÷ (f·z + pressure))] | 6.1, Eq. 6.1-3 | S |
| E9 | F27, F35 | Ratio outside/inside diameter, with the wall of E7; above 1.7 take E8, else E7 | 6.1 | P (the limit 1.7) |
| E10 | F36 | Thickness to order = (E9 + c₀ + c₂) ÷ (1 − c₁) | 4.3; tolerances are 4.4 in the 2024 edition | P (titles only) |
| E11 | F37 | Next wall of the EN 10220 row for this size that is at least E10 | EN 10220 | – |

## 3. Example worked by hand

- E3: elongation 20 % → smallest of 355/1.5 = 236.7, 312/1.5 = 208.0, 540/2.4 = 225.0 → f = **208 MPa**.
- E7: 4 × 114.3 ÷ (2 × 208 + 4) = 457.2 ÷ 420 = **1.08857 mm**. E8: 57.15 × [1 − √(204/212)] = 1.08867 mm.
- E9: 114.3 ÷ (114.3 − 2.17714) = 1.0194 ≤ 1.7 → thin wall.
- E10: (1.08857 + 1.5 + 0) ÷ 0.875 = **2.95837 mm**. E11: 2.9 < 2.958 ≤ 3.2 → **3.2 mm**.

## 4. New findings (not in the sheet's review notes)

All 65 materials × 8 temperatures were run through the sheet's rules by script.

| # | Kind | Finding | Proposal for the module |
|---|---|---|---|
| EN-1 | **Data error** | **Five welded stainless grades carry another grade's room-temperature values.** In "Material_Ambient" rows 42 to 46 the names are one line off from the steel numbers: "317L" has the data of 1.4563, "Alloy 28" of 1.4539, "904L" of 1.4547, "254 SMO" of 1.4529, "Alloy 926" of 1.4558. Example: 904L shows yield 300 and tensile 650 MPa; a mill data sheet gives 220 and 520. No effect on f today: these grades use only the strength at temperature (step E5), which stands on the right line | Key the table by steel number, never by a trade name |
| EN-2 | Error | **Six materials cannot be calculated**: 316, 316Ti (two), Alloy 28 and 254 SMO seamless, 316L high-molybdenum welded. Their names differ between the two data sheets (a leading space, "AISI" missing, a doubled word), so the exact lookup gives #N/A. Before review note 1 was applied they silently took another material's values | As EN-1 |
| EN-3 | Error | All carbon and alloy steels (rows 43 to 67) have an empty cell at 50 °C. The sheet reads it as 0, so f = 0 and the "thickness" becomes the whole diameter. Wrong but visible. Three steels have "-" at 100 °C or 150 °C and give an error | "No value" must stop the calculation with a message |
| EN-4 | **Data error** | **Schedule columns are mixed up in "Pipe_Geometry".** DN 300: "40" shows 9.53 and "Std" 10.31; it is the other way round. DN 250 and DN 300: "80" and "XS" are exchanged. From DN 350 the "Std" and "XS" columns hold the Sch 40 and Sch 80 walls and the columns 40 and 80 are empty; "10" and "10s" are exchanged, so "10s" shows 6.35 where Sch 10S is 4.78 (DN 350 to 450) or 5.54 (DN 500, 550): on the unsafe side. Three cells are texts with typing errors (BC15 "9,53", BA21 "i6.66", BG22 "39,67") | Load ASME B36.10M/B36.19M once, shared with the B31.3 module |
| EN-5 | Error | "WT-Compare" uses these columns: for Sch 40 it shows 9.53 instead of 10.31 mm at DN 300, and 0 or #N/A from DN 350 up | Drop this table or rebuild it on EN-4 |
| EN-6 | Check | **Tolerance on thin walls.** For seamless pipe to EN 10216-2 up to 219.1 mm the minus tolerance is, as far as we know, 12.5 % **or 0.4 mm, whichever is larger** (no source opened: CONFIRM). Below 3.2 mm the 0.4 mm decides. In the example: 1.08857 + 1.5 + 0.4 = 2.989 instead of 2.958 mm; 3.2 mm stays right | Tolerance rule by product standard: percent, millimetre or the larger |
| EN-7 | Check | **Elongation direction** (sharpens review note 6). A public summary uses the **transverse** value. Twenty-six grades have 35 to 40 % lengthwise and 30 % across: they move from E5 to E4. By script this changes f for none of them with the values in the sheet, except "Alloy 926", whose data are wrong (EN-1) | Use the transverse value; note the source |
| EN-8 | Check | The table ends at 400 °C and no creep value is used. Alloy steels are bought for higher temperatures, and f near the end of the table may be limited by creep | Refuse above the table; creep strength as its own input |
| EN-9 | **Safety** | **ASTM names stand beside stronger EN steels.** If the pipe bought is really the ASTM grade, f is too high. Room-temperature minimum yield / tensile, sheet against public ASTM values: A333 Gr 6 355/500 against 240/415; A335 P22 280/480 and "P22 Equivalent" 355/540 against 205/415; P11 290/440 against 205/415; P91 450/630 against 415/585 MPa. The same fault: P5 (+NT1), P5 (+NT2) and P9 (+NT), with f at 150 °C of 158, 233 and 232 MPa against 137 at most from 205/415; to a smaller degree P1 and P12. The sheet's own example with 205/415 (room temperature values, so still favourable) gives f 137 instead of 208 MPa and **more than 3.6 mm** instead of 2.96 mm: 3.598 mm is only the lower bound, because the yield at 150 °C is lower than at room temperature. The chosen 3.2 mm would **not** be enough, 3.6 mm most likely not either, 4.0 is the next wall | Choose by EN steel number; show ASTM names only as "similar, not the same strength" |
| EN-10 | Note | The list holds steels for bolts and shafts (rows 48, 54, 55) beside pressure pipe | Mark what is allowed for pipe |

## 5. Differences to the public spec (`docs/engineering/specs/piping-en13480-3-wall-thickness.md` in the core)

| Point | Sheet | Spec | Effect on the example |
|---|---|---|---|
| Design stress f | calculated from strengths | entered from company data (ENG-S-007) | the sheet's step E3 to E6 is the extra part |
| Room-temperature yield | included in E3 | – | none, 208 decides |
| Tolerance | percent only | percent or absolute | EN-6 |
| Pressure limit, near-limit warning | none | refuse and warn | none |
| Limit ratio 1.7 | with the calculated wall | same | none |
| Selection | EN 10220 row | company list | none |
| Used share of the wall | not shown | U = 1.08857 ÷ (3.2 × 0.875 − 1.5) = 0.837 | extra result |

The equations E7 and E8 are identical to the spec's S6a and S6b.

## 6. Numbers that must become named inputs

1.5 and 2.4 (safety factors, per standard) · 30 % and 35 % limits · 1.7 · c₁ as a rule per product standard.

What the module test needs: this example; one stainless grade in each elongation class; a missing value; a thick wall;
a wall below 3.2 mm with the absolute tolerance.

## 7. References

| Steps | Standard | Clause (as in the sheet) | Seen in |
|---|---|---|---|
| E3 to E6 | EN 13480-3 | 5.2.1, 5.2.2 | review notes 2 to 6; [Alleima, European standard](https://alleima.com/en/technical-center/pressure-calculations/read-more-about-pressure-calculations/european-standard) (limits, 1.5, 2.4, transverse elongation; the page names no clause) |
| E7 to E9 | EN 13480-3 | 6.1, Eq. 6.1-1, 6.1-3 | review note 7; Alleima for the limit 1.7 (its formulas are pictures, not read) |
| E10 | EN 13480-3 | 4.3 | review note 7 |
| E2 | EN 10216-2, 10216-5, 10217-2, 10217-7 | strength tables | data sheets of the workbook |
| EN-1 | EN 10217-7 | strength table | [Schoeller data sheet, austenitic steels](https://schoellerwerk.de/wp-content/uploads/2024/12/24-11-21_Schoeller_Material-Data-Sheet_Austenitic-Steels_EN.pdf) (1.4539: 220/520; 1.4547: 300/650; 1.4529: 300/600 MPa) |
| EN-9 | ASTM A333, A335 | minimum strengths | Projectmaterials pages on [A335 P11, P22, P91](https://blog.projectmaterials.com/quick-answers/materials/a335-p11-vs-p22-vs-p91/) and [A333 Gr 6](https://blog.projectmaterials.com/quick-answers/pipes/what-is-astm-a333-grade-6/) |
| E11 | EN 10220 | dimension table | data sheet of the workbook |
| EN-4 | ASME B36.10M | dimension table | [Projectmaterials pipe chart](https://blog.projectmaterials.com/pipes/pipe-dimensions-asme-36-10-19/) |

## 8. CONFIRM list for gate 1

The full look-up list is `gate-1-check.md`, section 2.

1. EN 13480-3 edition held; clauses 4.3, 4.4, 5.2.1, 5.2.2, 6.1 and the equation numbers.
2. Lengthwise or transverse elongation (EN-7).
3. EN 10216-2: minus tolerance by size (EN-6).
4. EN 10217-7 and EN 10216-5: all values of the rows named in EN-1 and EN-2.
5. EN 10216-2: strength at 50 °C, or the rule to use for it (EN-3); creep values (EN-8).
