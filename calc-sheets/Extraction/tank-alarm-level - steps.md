# Steps: Tank Alarm Level (API 2350)

| Field | Value |
|---|---|
| Workbook | `Tank Alarm Level - Ergane Base.xlsx`, sheet "Calculation" |
| Tickets | ENG-T-014 (this document), ENG-T-005 (spec, not written yet), ENG-T-018 (module) |
| Standard | API 2350, overfill prevention. The sheet cites "Fig. A-4" without an edition; the review notes use the 5th edition (2020) |
| Status | Draft 0.1, 31.12.2026. **Not approved, not usable for a project.** No licensed copy was opened for it |
| Example | `cases/tank-alarm-level.json`, recalculated by `check_steps.py`: 17 results, all agree with the sheet |

Clause marks: **S** = in the sheet only, CONFIRM. **P** = also seen in a public secondary source (section 7), still CONFIRM.
**–** = no clause in the sheet. The basis of the response time is an open decision (ENG-S-002): this document describes, it
does not decide.

## 1. Inputs

| Input | Cell | Example | Source given in the sheet |
|---|---|---|---|
| Tank diameter, height | D4, D5 | 10.4 m, 9.85 m | tank datasheet |
| Inlet and outlet line size | D6, D7 | 6 in, 8 in | tank P&ID. **Used by no formula** |
| Foam generator, underside below the roof | D8 | 660 mm | vendor detail |
| Pump-in, pump-out flow | D9, D10 | 410, 140 m³/h | hydraulic study |

Fixed inside formulas: 5, 10 and 15 minutes (D19 to D21), 5 minutes (D25), and 350 + 219.08/2 + 50 mm (D26).

## 2. Steps

| # | Cell | In words | Clause | Mark |
|---|---|---|---|---|
| L1 | D12, D13 | Rated volume = tank area × height; volume per millimetre = area / 1000 | – | – |
| L2 | D14 to D16 | Rise per minute = pump-in flow ÷ tank area | – | – |
| L3 | D17 | Fall per minute = rise × pump-out ÷ pump-in | – | – |
| L4 | D18 | Overfill point = tank height less the foam generator offset | – | – |
| L5 | D19 | Highest alarm (HHLA) = overfill point less 5 minutes of rise | API 2350 Fig. A-4 | S |
| L6 | D20 | High alarm (HLA) = overfill point less 10 minutes | API 2350 Fig. A-4 | S |
| L7 | D21 | Operating fill level (OFL) = overfill point less 15 minutes | API 2350 Fig. A-4 | S |
| L8 | D26 | Lowest level (LLL) = nozzle height 350 + half of the 8 in pipe + 50 mm margin | – | – |
| L9 | D25 | Low level (LL) = L8 + 5 minutes of fall | "API 2350" | S, doubtful (TAL-3) |
| L10 | D28 to D33 | Volume at each level = area × level | – | – |
| L11 | D34 | Net operating volume = volume at OFL less volume at LL | – | – |

## 3. Example worked by hand

- Area π/4 × 10.4² = 84.9487 m². L1: 836.74 m³; 0.084949 m³ per mm.
- L2: 410 ÷ 60 ÷ 84.9487 = 0.0804407 m = **80.44 mm per minute**. L3: × 140/410 = 27.47 mm per minute.
- L4: 9850 − 660 = 9190 mm. L5: 9190 − 402.2 = **8787.8**. L6: 9190 − 804.4 = **8385.6**. L7: 9190 − 1206.6 = **7983.4 mm**.
- L8: 350 + 109.54 + 50 = 509.54 mm. L9: 509.54 + 137.34 = 646.88 mm.
- L11: 678.18 − 54.95 = **623.23 m³**.

## 4. New findings (not in the sheet's review notes)

| # | Kind | Finding | Proposal for the module |
|---|---|---|---|
| TAL-1 | Information for ENG-S-002 | What the published default response times would mean for this tank (table below). The sheet's OFL (15 minutes) is where the **high-high alarm** would stand in the most automated category, not the fill level | The response time as an input with its basis: tank-specific study or category default |
| TAL-2 | Check | By a public guide to the 5th edition only **one** high alarm (high-high) is required; the maximum working level needs no alarm. The sheet has two alarms | Names and number of alarms from the standard; extra alarms as a house rule |
| TAL-3 | Check | The same guide says nothing on low levels. API 2350 is about overfill, so it is a doubtful source for LL and LLL. They need another basis: pump suction, vortex, minimum level for a floating roof or heater | Source for L8, L9; keep them outside the API 2350 module part |
| TAL-4 | Check | **Inlet velocity.** 410 m³/h through a 6 in pipe (154.06 mm inside for STD wall, assumed) is **6.1 m/s**. API RP 2003 (1998 edition, 4.5.2 b and g) limits the first filling to 1 m/s until the inlet is covered, and mentions 7 to 10 m/s as the usual maximum later. 1 m/s here is 67 m³/h. Water in the product keeps the limit at 1 m/s | Show the velocity; ask how the first filling is limited |
| TAL-5 | Error | The nozzle numbers in D26 are typed; a change of the outlet size in D7 does nothing | Three inputs |
| TAL-6 | Check | The pump-in flow must be the **largest possible** flow into the tank (all sources together), or the minutes are too short. The sheet does not say which flow it is | Label "maximum possible receipt flow" |
| TAL-7 | Check | The overfill point is set by the foam generator only. A lower one can come from an overflow, a roof seal, an internal floating roof or the strength of the shell | List of candidates, take the lowest |
| TAL-8 | Note | Volumes ignore the bottom slope, internals and thermal growth of the product | State as a limit; use the calibration table when there is one |
| TAL-9 | Note | Tank number shown as "v01.2" heading and the probe and reel lengths as "TBD": not part of the calculation | Leave out |

High-high level in this tank if the default times applied (critical high = 9190 mm):

| Response time | Category (default, 5th edition) | Level | Volume |
|---|---|---|---|
| 5 min | sheet today | 8787.8 mm | 746.5 m³ |
| 15 min | 3 | 7983.4 mm | 678.2 m³ |
| 30 min | 2 | 6776.8 mm | 575.7 m³ |
| 45 min | 1 | 5570.2 mm | 473.2 m³ |
| 60 min | 0 | 4363.6 mm | 370.7 m³ |

The smallest distance between levels (3 inches, 76 mm; the review note says 75 mm) is met: 5 minutes are 402 mm.

## 5. Differences to the public spec

There is no spec yet (ENG-T-005, waits for gate 1). This document is the source for it. Points it has to settle: names of the
levels, the response-time basis (ENG-S-002), where the low levels belong, and whether the tank geometry comes from the
register or from the form.

## 6. Numbers that must become named inputs

5, 10, 15 minutes · 5 minutes for LL · 350 mm, 219.08 mm, 50 mm.

House values for the pack: the company's own times and margin, with the reason for them.

What the module test needs: this example; one tank per category; a flow so small that the 3 inch distance decides; a tank where
the levels cross (high-high below the low level), which must be refused.

## 7. References

| Steps | Standard | Clause | Seen in |
|---|---|---|---|
| L5 to L7 | API 2350 | Fig. A-4 (sheet, edition not given) | sheet |
| TAL-1, TAL-2, TAL-3 | API 2350, 5th ed. | Table 2 of the guide; clause of the standard not known | [Emerson, Complete Guide to API 2350](https://www.emerson.com/documents/automation/guide-complete-guide-to-api-2350-rosemount-en-81138.pdf), pages 14, 15, 17 and checklist XXV, XXVI |
| TAL-4 | API RP 2003, 1998 edition | 4.5.2 b, c, g | [copy published by law.resource.org as part of US federal rules](https://law.resource.org/pub/us/cfr/ibr/002/api.2003.1998.pdf). A newer edition exists: CONFIRM |

## 8. CONFIRM list for gate 1

The full look-up list is `gate-1-check.md`, section 3.

1. API 2350 5th ed.: level names, default times per category, smallest distance, number of alarms, and the figure that
   replaces "Fig. A-4".
2. API RP 2003, current edition: velocity limits (TAL-4).
3. Source for the low levels.
