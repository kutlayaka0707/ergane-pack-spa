# Steps: Tank Vent (API 2000, API 650 frangible roof)

| Field | Value |
|---|---|
| Workbook | `Tank Vent - Ergane Base.xlsx`, sheet "Vent Calculation" (inputs partly from "Tanks Info") |
| Tickets | ENG-T-014 (this document), ENG-T-004 (spec), ENG-T-017 (module) |
| Standard | API Standard 2000, 7th edition, reaffirmed 2020 (ENG-S-008); API Standard 650 for the roof joint, the sheet says 13th edition, 2020 |
| Status | Draft 0.1, 31.12.2026. **Not approved, not usable for a project.** No licensed copy was opened for it |
| Example | `cases/tank-vent.json`, recalculated by `check_steps.py`: 24 results, all agree with the sheet |

Confirmation marks in the clause column:

- **S** = the clause stands in the sheet only. CONFIRM against the licensed copy.
- **P** = the same clause, equation or value was also seen in a public secondary source (section 7). Still CONFIRM.
- **–** = no clause given in the sheet; geometry or our own step.

## 1. Inputs

| Input | Cell | Example | Source given in the sheet |
|---|---|---|---|
| Maximum emptying rate | G10 (Tanks Info K8) | 852 m³/h (180 + 672) | example flows |
| Maximum filling rate | G11 (L8) | 480 m³/h | example flow |
| Tank diameter, shell height | G12, G13 (G8, H8) | 16 m, 9.95 m | none |
| Design pressure, design vacuum | G15, G16 (I8, J8) | 20 mbar, 2.5 mbar | none |
| Latitude band | G50 | between 42° and 58° | site |
| Liquid type (volatile or not) | G49 | nonvolatile | flash point 38 °C (G52), boiling point 130 °C (G53): notes only |
| Similar to hexane | G51 | No | none |
| Insulation thickness, inside coefficient, conductivity | G32, G56, G57 | 0 mm, 4 W/(m²·K), 0.126 W/(m·K) | API 2000 3.3.2.4 |
| Environmental factor F | G143 | 1 (bare tank) | API 2000 Table 9 |
| Latent heat L, relieving temperature T, molar mass M | G147 to G149 | 330 000 J/kg, 436.15 K, 158.6 kg/kmol | **none** |
| Annex A thermal flows | G128, G137 | 338 and 203 Nm³/h, typed | API 2000 Table A.3 |
| Roof slope, roof plate at shell, curb angle | G22, G23, J25 to L25 | 6°, 6 mm, 100 × 100 × 10 mm | assumption |
| Shell courses 1 to 8, steel density, yield strength | G33 to G40, G31, G86 | 8 mm each, 7850 kg/m³, 235 MPa | assumption |
| Vendor vent capacities and numbers | G153 to G168 | example vendor data | vendor catalogues of an earlier project |

Entered but used by no formula: insulation yes/no (G17), Annex A compliance (G18), flash and boiling point (G52, G53),
air properties (G43 to G46), design vacuum (G16), insulation thickness on "Tanks Info" (O8).

## 2. Steps

### 2.1 Normal venting

| # | Cell | In words | Clause | Mark |
|---|---|---|---|---|
| N1 | G14 | Tank volume = circle area of the diameter times shell height | – | – |
| N2 | G58 | Insulation reduction = 1 divided by (1 + inside coefficient × insulation thickness / conductivity). 1 for a bare tank | API 2000 3.3.2.4 (Eq. 11 in the public source) | P |
| N3 | G124 | In-breathing by pumping out = maximum emptying rate, one to one | 3.3.2.2.2, Eq. 5 | P |
| N4 | G123, G125 | Thermal in-breathing = latitude factor C × volume to the power 0.7 × insulation reduction. C is 4, 3 or 2.5 by latitude band | 3.3.2.3.3, Eq. 9, Table 2 | P |
| N5 | G126 | Total in-breathing = N3 + N4 | – | – |
| N6 | G131, G133 | Out-breathing by filling = maximum filling rate, doubled for a volatile liquid | 3.3.2.2.1, Eq. 1 | P |
| N7 | G132, G134 | Thermal out-breathing = latitude factor Y × volume to the power 0.9 × insulation reduction. Y is 0.32, 0.25 or 0.20 | 3.3.2.3.2, Eq. 7, Table 1 | P |
| N8 | G135 | Total out-breathing = N6 + N7 | – | – |
| N9 | G127 to G129 | Annex A in-breathing = 0.94 × emptying rate + typed thermal value | Annex A, Tables A.1, A.3 | P (0.94) / S (338) |
| N10 | G136 to G138 | Annex A out-breathing = 1.01 × filling rate + typed thermal value. The 1.01 is the factor for a flash point of 37.8 °C or more; the other class (2.02) is not in the sheet | Annex A, Tables A.1, A.3 | P (1.01) / S (203) |

The results table (G152, G156) uses the general method (N5, N8). Annex A is shown but decides nothing.

### 2.2 Emergency venting (fire)

| # | Cell | In words | Clause | Mark |
|---|---|---|---|---|
| F1 | G20 | Wetted area = circumference × shell height, the height counted up to 9.14 m | 3.3.3.3, Tables 5 to 7 | S |
| F2 | G146 | Fire heat input from four ranges of wetted area (limits 18.6, 93 and 260 m²); from 260 m² up a constant 4 129 700 W while the design pressure is 7 kPa or less, above it a power law of the area | Table 3 | P |
| F3 | G150 | Required flow = 906.6 × heat input × F / latent heat × square root of (relieving temperature / molar mass) | 3.3.3.3.2, Eq. 14 | P |
| F4 | G144 | Hexane-like liquids: fixed 19 910 Nm³/h from 260.5 m² up; below that an **empty cell** (review note, ENG-S-002) | 3.3.3.3.4, Tables 5, 7 | S |
| F5 | G165 | Chosen result: F3 if "similar to hexane" is No, else F4 | – | – |

### 2.3 Frangible roof joint

| # | Cell | In words | Clause | Mark |
|---|---|---|---|---|
| R1 | G73 to G77 | Five conditions **typed** as yes/no: diameter, roof slope, no attachment to supports, weld size, compression ring detail | API 650 5.10.2.6 a, a.1 to a.4 | P (12th ed.) |
| R2 | G41, G84, G85 | Shell weight = circumference × height × mean of eight course thicknesses × density × g | 5.10.2.6 a.5 | S |
| R3 | G82 | Largest allowed joint area A_f = shell weight / (2π × yield strength × tangent of the roof slope) | 5.10.2.6 a.5 | P (12th ed.) |
| R4 | G91, G93, G94 | Participating roof: width = 0.3 × root of (R₂ × roof plate), at most 300 mm, R₂ = tank radius / sine of the slope; area = width × roof plate | Annex F, Figure F-2 | P (12th ed.) |
| R5 | G96, G98 | Participating shell: width = 0.6 × root of (radius × shell plate), less the angle leg; area = width × plate | Figure F-2 | P (12th ed.) |
| R6 | G100 to G106 | Curb angle: (limited horizontal leg + limited vertical leg) × thickness. Horizontal limit = thickness × 250 / root of yield; vertical limit = shell width of R5 | none in the sheet; probably Figure F-2 | S |
| R7 | G88, G78 | Available area A_d = R4 + R5 + R6. Frangible only if A_d is not larger than A_f. The answer (G78) and conclusion (B107) are **typed** | 5.10.2.6 a.5 | S |

## 3. Example worked by hand

Values rounded here; `check_steps.py` compares the unrounded ones.

- N1: π/4 × 16² × 9.95 = 201.062 × 9.95 = 2000.57 m³.
- N4: 2000.57^0.7 = 204.55; × 3 = 613.66 Nm³/h. N5: 852 + 613.66 = **1465.66 Nm³/h**.
- N7: 2000.57^0.9 = 935.49; × 0.25 = 233.87 Nm³/h. N8: 480 + 233.87 = **713.87 Nm³/h**.
- N9: 0.94 × 852 + 338 = 1138.88 Nm³/h. N10: 1.01 × 480 + 203 = 687.80 Nm³/h.
- F1: π × 16 × 9.14 = 459.43 m². F2: above 260 m², 2 kPa ≤ 7 kPa → 4 129 700 W.
- F3: 906.6 × (4 129 700 / 330 000 = 12.5142) × √(436.15 / 158.6 = 2.75) = 906.6 × 12.5142 × 1.65831 = **18 814 Nm³/h**.
- R2: π × 16 × 9.95 × 0.008 × 7850 = 31 408.9 kg; × 9.80665 = 308 016 N.
- R3: 308 016 / (2π × 235 × 0.105104) = **1984.7 mm²**.
- R4: R₂ = 8000 / 0.104528 = 76 534 mm; 0.3 × √(76 534 × 6) = 203.29 mm; × 6 = 1219.8 mm².
- R5: 0.6 × √(8000 × 6) = 131.45 mm; (131.45 − 100) × 6 = 188.7 mm².
- R6: (90 + 100) × 10 = 1900 mm². R7: 1219.8 + 188.7 + 1900 = **3308.5 mm²** > 1984.7 → not frangible.

## 4. New findings (not in the sheet's review notes)

Numbered TV-1 and on. "Safety" means the sheet can show too small a vent.

| # | Kind | Finding | Proposal for the module |
|---|---|---|---|
| TV-1 | **Safety** | **The vacuum side is not shown to be enough** (checked twice, see 4.1). The free-vent capacities for in-breathing (1880 and 2060 Nm³/h, G157, G158) are given at 20 mbar and the third (1500, G159) at 8.5 mbar pressure drop. The design vacuum is 2.5 mbar (Tanks Info J8), and its cell G16 is used by no formula | Compare capacity at the **allowed** vacuum and pressure, never at the catalogue point; refuse a capacity without its pressure |
| TV-2 | Check | **No comparison of needed and installed capacity, for any vent.** The emergency vent alone (18 000, G166) is 4.3 % below the need (18 814.24, G150 and G165). Probably covered: the 1998 edition gives full credit for the normal vents during a fire (4.3.3.2.4), and those add far more than the missing 814 Nm³/h. The sheet does not say so, nor at which pressure 18 000 holds (4.3.3.2.4 to be found in the 7th edition: CONFIRM) | A check line: (emergency + normal vents) ÷ required ≥ 1, all at the same stated pressure |
| TV-3 | **Safety** | The hexane branch (F4) gives 19 910 for any design pressure. Public sources limit the table to low design pressure and give a formula of the area above it (Eq. 16: 208.2 × F × area^0.82). For this area that is 31 732 | Use the pressure limit in this branch too |
| TV-4 | Error | The area limit is 260 in G140 and G146 but 260.5 in G144 | One named limit |
| TV-5 | Error | The two legs of the curb angle are swapped: the horizontal projection (G100) uses the vertical leg, and the shell deduction b (G97) the horizontal leg. No effect for equal legs, wrong for unequal ones | Name the legs once |
| TV-6 | Error | The frangibility answers G73 to G78 and the conclusion B107 are typed. They stay the same when the tank changes. Weld answer G76 "No" contradicts input G30 "< 5 mm" | Calculate them from inputs |
| TV-7 | Error | The wording of G75 can be read both ways: "not welded to the supports" is the condition being **met**, but the cell shows "Not in compliance" | Ask positively: "roof plates free of the supports?" |
| TV-8 | Check | The mean shell thickness always divides by eight courses; a 9.95 m shell has fewer. Weighted by height only if all courses are equal | List of courses with height and thickness |
| TV-9 | Check | Insulation: "yes/no" and the thickness on "Tanks Info" are not linked to the calculation. A user can write "Yes" and still get a bare tank (safe side), or type a thickness in G32 with "No" (unsafe side) | One input |
| TV-10 | Check | Wetted height is the shell height, with no allowance for the tank bottom above grade; the 9.14 m limit counts from grade | Input for the bottom elevation, with the clause |
| TV-11 | Check | L, T and M have no source. They set the emergency flow directly: 10 % lower L gives 11 % more flow | Source is a required field |
| TV-12 | Note | H141 says "max 9.14 m" beside the value 9.95; the area itself is right | Show the height used |

Effect of the known review note on t_c (shell plate at the joint taken equal to the roof plate): with 8 mm instead of 6 mm,
shell width 151.8 mm, shell area 414.3 mm², A_d 3534 mm². The answer stays "not frangible".

### 4.1 TV-1 checked a second time

- **Units.** "Tanks Info" I8 = 20 and J8 = 2.5, both headed mbar. G15 and G16 multiply by 0.1: 2 kPa and 0.25 kPa, right.
  0.25 kPa is 2.5 mbar or about 1 inch of water, the usual design vacuum of an API 650 tank (CONFIRM: API 650 5.2.1).
  "Gauge" is not written; the vacuum is entered as a positive number. No sign error, because G16 is not used at all.
- **Compared with what.** Need: G126 = 1465.66 Nm³/h, repeated in G156. Beside it stand G157 to G159. No cell compares them;
  there is no pass or fail. Only the sentence C163 says that the size suits.
- **Physical limit, independent of any catalogue.** A 6 in pipe (154.06 mm inside) with no loss at all lets in at most
  about 1285 Nm³/h of air (15 °C) at 2.5 mbar. That is below 1466. So **one** 6 in vent cannot do it, whatever the make.
  At 20 mbar the same limit is about 3600, so 1880 and 2060 are believable as 20 mbar values, and not as 2.5 mbar values.

| Vent (6 in) | Estimate at 2.5 mbar, one | two together | Vacuum that two would need for 1466 Nm³/h |
|---|---|---|---|
| 1880 at 20 mbar | 665 | 1329 | 3.0 mbar |
| 2060 at 20 mbar | 728 | 1457 | 2.5 mbar |
| 1500 at 8.5 mbar | 813 | 1627 | 2.0 mbar |

  One vent alone would need 8 to 12 mbar. Estimates by the root of the pressure, not flow curves.
- **Another reading.** "1 + 1 spare" (H160): open vents are both always open, so two may count. Then the result is about right
  or up to 9 % short, not a factor of two. With the Annex A need (1138.88) two vents of any make are enough, one is not.
- **Result.** Certain: the sheet does not prove the vacuum side, and one 6 in vent is not enough at these inputs. Open:
  whether the real tank has this vacuum rating, flow and vent, and whether both vents are always open.

What to look up in the project documents: design vacuum on the tank data sheet; number, size and make of the vents bought,
and whether one can be shut or blinded; the maker's flow curve at 2.5 mbar; the largest pump-out rate.

## 5. Differences to the public spec (`docs/engineering/specs/tank-venting-api2000.md` in the core)

| Point | Sheet | Spec | Effect |
|---|---|---|---|
| Constant of the fire equation | 906.6 (API value) | 907.24, derived | sheet 0.07 % lower |
| Heat input constants | typed from the table | own unit conversion | below 0.01 % |
| Volatile liquid | filling flow doubled | extra vapour flow entered by the engineer | the spec has this as CONFIRM 4; the sheet and the public source support the factor 2 |
| Insulation | full insulation only | also partly insulated tanks | none for the example |
| Annex A | shown beside the general method | not used | none, results use the general method |
| Frangible roof | calculated | not covered: the engineer states it | needs its own spec or an input. No new spec before gate 1 |
| Vendor capacity | listed, not compared | selection outside the module | TV-1 and TV-2 argue for a comparison step |

Plausibility of the typed Annex A values: 2000.57 m³ is 12 583 barrels. The customary rule of one cubic foot of air per hour
per barrel gives 12 583 SCFH, or 337 Nm³/h (37.32 SCFH per Nm³/h): agrees with 338. The out-breathing 203 is 0.6 of it.

## 6. Numbers that must become named inputs

0.94, 1.01, 338, 203 (Annex A factors and values, by flash-point class) · 9.14 m · 260 m² and the other range limits ·
906.6 · 19 910 · divisor 8 · 300 mm · all vendor capacities, each with its pressure.

What the module test needs: this example; one tank per heat-input range; a tank above 7 kPa; an unequal curb angle; a
case where the vent is too small and must be reported.

## 7. References

| Steps | Standard, edition | Clause (as in the sheet) | Seen in |
|---|---|---|---|
| N2 to N8 | API 2000, 7th ed. (R2020) | 3.3.2.2.1, 3.3.2.2.2, 3.3.2.3.2, 3.3.2.3.3, 3.3.2.4; Eq. 1, 5, 7, 9, 11; Tables 1, 2 | sheet; [aceinteca](https://www.aceinteca.com); [open-source API 2000 code, pull request 14](https://github.com/Syncyclic-lab/API-2000/pull/14) |
| N9, N10 | API 2000 Annex A | Tables A.1, A.3 | sheet; same pull request |
| F1 to F4 | API 2000 | 3.3.3.3, 3.3.3.3.2, 3.3.3.3.4; Eq. 14, 16; Tables 3, 5, 7, 9 | sheet; same pull request; a Cheresources forum thread (Eq. 14, constant 906.6) |
| TV-1, TV-2 | API 2000, 1998 edition | 4.3.3.2.4 (credit for normal vents), 4.5.1.2 (vacuum not above the design vacuum), 4.6.1.6 (capacity given with its pressure) | [copy published by law.resource.org](https://law.resource.org/pub/us/cfr/ibr/002/api.2000.1998.pdf). Old edition: clause numbers differ in the 7th |
| R1 to R7 | API 650, 13th ed. (2020) in the sheet | 5.10.2.6 a, a.1 to a.5; Annex F, Figure F-2 | sheet; [API's own errata to the 12th ed., July 2013](https://www.api.org/~/media/files/publications/addenda-and-errata/650%20e12%20errata.pdf) |

## 8. CONFIRM list for gate 1

The full look-up list with pages is `gate-1-check.md`, section 1.

1. API 2000 7th ed.: every clause, equation and table number above; Tables 1, 2 and 3 values.
2. API 2000 Annex A: factors by flash-point class and the table for 2000 m³; when Annex A may be used at all.
3. API 2000: design-pressure limit of the hexane tables and of Eq. 16 (TV-3).
4. API 2000: from where the 9.14 m is measured (TV-10); whether normal vents count towards emergency venting (TV-2).
5. API 650 5.10.2.6: diameter limit. The sheet says 15.25 m, the 12th edition errata 15 m; and ring details a to d (sheet)
   or a to e (12th edition). Read both in the 13th edition.
6. API 650 Figure F-2: limits of the curb angle legs (R6).
7. Source for L, T and M of Jet A-1.
