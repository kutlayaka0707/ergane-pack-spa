# Steps: ASME B31.3 Wall Thickness

| Field | Value |
|---|---|
| Workbook | `ASME B31.3 Wall Thickness - Ergane Base.xlsx`, sheet "Wall Thickness Calc"; dimensions in "Schedule Table - CS & SS" |
| Tickets | ENG-T-014 (this document), ENG-T-002 (spec), ENG-T-013 (module) |
| Standard | ASME B31.3. **The sheet gives no edition**; the spec is written for the 2024 edition |
| Status | Draft 0.1, 31.12.2026. **Not approved, not usable for a project.** No licensed copy was opened for it |
| Example | `cases/asme-b31.3-wall-thickness.json`: all 32 rows, 192 results, recalculated by `check_steps.py`, all agree with the sheet |

Clause marks: **S** = in the sheet only, CONFIRM. **–** = no clause in the sheet. The core spec already names the same
clauses for the method (its section 10); they are unconfirmed there too.

## 1. Inputs (one row per pipe size, rows 8 to 39)

| Input | Column | Example values | Source given in the sheet |
|---|---|---|---|
| Material, seam | E, F | A312-TP316L, A106 Gr.B; seamless | – |
| Design temperature | G | 85 °C | project design basis. **Used by no formula** |
| Design pressure, gauge | H | 14 bar (stainless), 18 bar (carbon) | design basis and flange rating, ASME B16.5 Tables 2-1.1, 2-2.3 |
| Nominal size | I | ½ to 12 in | – |
| Outside diameter, schedule, selected wall | K, L, M | typed from the schedule table | ASME B36.10M, B36.19M |
| Allowable stress S | O | 115 000 kPa (316L), 138 000 kPa (A106 Gr.B) | Table A-1M |
| Quality factor E | P | 1 (seamless) | Table A-1B |
| Weld strength factor W | Q | 1 | 302.3.5(e) |
| Coefficient Y | R | 0.4; calculated in row 20 | Table 304.1.1 |
| Allowance c | S | 0, 1.5 or 3 mm | – |

Fixed inside the formula: 12.5 % mill tolerance (column W).

## 2. Steps

| # | Column | In words | Clause | Mark |
|---|---|---|---|---|
| B1 | J | Pressure in kPa = bar × 100 | – | – |
| B2 | N | Inside diameter = outside diameter less two selected walls | – | – |
| B3 | T | Pressure thickness, outside-diameter form = pressure × outside diameter ÷ [2 × (S·E·W + pressure × Y)] | 304.1.2, Eq. (3a) | S |
| B4 | U | Pressure thickness, inside-diameter form = pressure × (inside diameter + 2c) ÷ [2 × (S·E·W − pressure × (1 − Y))] | 304.1.2, Eq. (3b) | S |
| B5 | V | Minimum thickness = c + the larger of B3 and B4 | 304.1.1 | S |
| B6 | W | Thickness to order = B5 ÷ (1 − 0.125) | 304.1.1 with the pipe specification | S |
| B7 | X | "Yes" if the selected wall is larger than B6 | – | – |
| B8 | Z | Use = B6 ÷ selected wall | – | – |

B4 uses the **selected** nominal wall for the inside diameter. In all 32 rows B4 is smaller than B3, so B3 decides and
the result does not depend on this choice.

## 3. Example worked by hand: row 15 (the most used row)

A106 Gr.B, NPS 4, STD, 18 bar, c = 3 mm.

- B1: 1800 kPa. B2: 114.3 − 2 × 6.02 = 102.26 mm.
- B3: 1800 × 114.3 ÷ [2 × (138 000 + 720)] = 205 740 ÷ 277 440 = 0.74157 mm.
- B4: 1800 × (102.26 + 6) ÷ [2 × (138 000 − 1080)] = 194 868 ÷ 273 840 = 0.71161 mm.
- B5: 3 + 0.74157 = 3.74157 mm. B6: 3.74157 ÷ 0.875 = **4.2761 mm**.
- B7: 6.02 > 4.2761 → Yes. B8: 0.710.

Over all rows: largest use 0.710; largest P/(S·E) 0.0130 (limit 0.385); largest t/D 0.0065 (limit 1/6). The missing
validity check (review note 7) changes nothing in the example.

## 4. New findings (not in the sheet's review notes)

| # | Kind | Finding | Proposal for the module |
|---|---|---|---|
| B-1 | Error | **Schedule table: 15 doubtful cells** (against a public chart and the EN workbook). Six: NPS 26, 28, 30, 32, 34 and 36 Sch 10 show 6.35 mm, the chart gives 7.92. One: NPS 2½ Sch 160 shows 9.35, chart 9.53. Two on the unsafe side: NPS 18 Sch 80 shows 23.88, chart 23.83; NPS 18 Sch 10S shows 7.78, the EN workbook holds 4.78 for this size (Pipe_Geometry, DN 450, column "10", which holds the 10S values). Six: XXS for NPS 14 to 24 repeats Sch 160, but the chart has no XXS above NPS 12. None is used by the 32 rows | Load the dimension table from the licensed B36.10M and B36.19M, not from the sheet |
| B-2 | Error | The design temperature drives nothing: S stays 115 or 138 MPa when the temperature is changed to 400 °C | S from the company table by material and temperature |
| B-3 | Check | **No margin on the flange.** The design pressure is 14 bar. A maker's table (Velan, read by the second reader) gives class 150 F316L 15.5 bar at 50 °C and 13.4 at 100 °C, so about 14.0 at 85 °C. The pipe wall is fine; the flange is the limit | Show the flange rating beside the pressure; CONFIRM: ASME B16.5 Table 2-2.3 |
| B-4 | Check | Rows 20 to 24 (small carbon pipe, ½ to 2 in) take c = 1.5 mm. If any of them is threaded, the thread depth must be added: for ½ in that is more than 1 mm (review note 8 states the rule, not the rows) | End type as an input |
| B-5 | Note | "Larger than" in B7 rejects a wall exactly equal to the need; the spec accepts it | "At least", as in the spec |
| B-6 | Note | Size column I mixes numbers (4, 12) and texts ("6", "1 1/2") | One format, or a lookup fails |
| B-7 | Note | The third block repeats the first (rows 32 to 38 = rows 8 to 14) with one more size | As test cases, 25 rows are different |

## 5. Differences to the public spec (`docs/engineering/specs/piping-b31-3-wall-thickness.md` in the core)

| Point | Sheet | Spec | Effect on the example |
|---|---|---|---|
| Equation | larger of 3a and 3b | 3a only | none, 3a is larger in every row |
| Y in row 20 | 0.4417, from the thick-wall expression | 0.4 | 0.05 %: t = 0.13838 instead of 0.13845 mm |
| Limits t < D/6 and P/(S·E) ≤ 0.385 | not checked | refuse | none |
| Tolerance | 12.5 % fixed | fraction or absolute value | none for seamless |
| Selection | typed, then checked | smallest sufficient wall | the sheet's walls are the usual schedules, not the smallest |
| Use | needed ÷ selected nominal wall | pressure thickness ÷ wall left after allowances | different numbers: row 15 gives 0.710 and 0.327 |

The two definitions of "use" must not be mixed in a report. The module should reproduce the sheet's column Z as a named
extra result, or the pack decides to drop it.

## 6. Numbers that must become named inputs

12.5 % per pipe specification · S by material and temperature · c split into corrosion, erosion and thread.

House values for the pack: c per line class; minimum schedule for small sizes (the example uses Sch 80 up to 2 in for
carbon steel, which is not explained by pressure).

What the module test needs: the 32 rows (row 20 with Y entered as calculated), one welded pipe with an absolute
tolerance, one row refused by each limit.

## 7. References

| Steps | Standard | Clause (as in the sheet) | Seen in |
|---|---|---|---|
| B3, B4 | ASME B31.3 | 304.1.2, Eq. (3a), (3b) | sheet comment, review note 7 |
| B5, B6 | ASME B31.3 | 304.1.1 | review notes 5, 8 |
| S, E, W, Y | ASME B31.3 | Tables A-1M, A-1B; 302.3.5(e); Table 304.1.1 | sheet comments |
| Dimensions | ASME B36.10M, B36.19M | dimension tables | sheet; [Projectmaterials pipe chart](https://blog.projectmaterials.com/pipes/pipe-dimensions-asme-36-10-19/) for B-1 |
| Tolerance | ASTM A106, A312 (general rules A530, A999) | permissible variations | review note 5 |

## 8. CONFIRM list for gate 1

The full look-up list is `gate-1-check.md`, section 4.

1. ASME B31.3 edition held; Eq. (3a) and (3b), their limits, and whether 3a alone is enough.
2. Tables A-1M, A-1B and 304.1.1 for the two materials at 85 °C.
3. ASME B36.10M and B36.19M: the 15 cells of B-1.
4. ASME B16.5 Table 2-2.3 at 85 °C (B-3).
5. ASTM A999, A530: 12.5 % for the sizes used.
