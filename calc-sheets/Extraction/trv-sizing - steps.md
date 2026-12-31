# Steps: TRV Sizing (API 521, API 520 Part I, API 526)

| Field | Value |
|---|---|
| Workbook | `TRV Sizing - Ergane Base.xlsx`, sheet "Liquid Relief (API520, 5.8)" |
| Tickets | ENG-T-014 (this document), ENG-T-006 (spec), ENG-T-019 (module) |
| Standard | API Standard 521 and API Standard 520 Part I. **The sheet gives no edition.** The spec is written for API 521 7th edition (2020) and API 520 Part I 10th edition (2020); the equation numbers in the sheet may come from older ones |
| Status | Draft 0.1, 31.12.2026. **Not approved, not usable for a project.** No licensed copy was opened for it |
| Example | `cases/trv-sizing.json`, recalculated by `check_steps.py`: 15 results, all agree with the sheet |

Clause marks: **S** = in the sheet only, CONFIRM. **P** = also seen in a public secondary source (section 7), still CONFIRM.
**–** = no clause in the sheet.

## 1. Inputs

| Input | Cell | Example | Source given in the sheet |
|---|---|---|---|
| Start and end temperature T₁, T₂ | G10, G11 | 46 °C, 63 °C | project design basis (maximum ambient, metal in the sun) |
| Cubic expansion of the liquid α_v | G12 | 0.0012 1/°C | "ASTM D1655": does not give it (review note 8) |
| Linear expansion of the wall α_l | G13 | 1.21 × 10⁻⁵ 1/°C | ASME B31.3 Table C-2 (no such table in the 2022 contents: C-1, C-1M) |
| Isothermal compressibility χ | G14 | 1.45 × 10⁻⁶ 1/kPa | "ASTM D1655" (see TRV-2) |
| Elastic modulus E, Poisson's ratio μ | G16, G17 | 207 × 10⁶ kPa, 0.3 | ASME B31.3 Table C-6; none |
| Leakage rate and time through the block valve | G18, G19 | 0, 0 | – |
| Pipe size, length, wall | G30, G31, G32 | 4 in, 50 m, 6.02 mm | piping layout |
| Maximum operating pressure | G35 | 8 barg | hydraulic calculation, pump shut-off |
| Back pressure | G43 | 0 barg | none |
| Solar radiation | G49 | 0.946 kW/m² | project design basis |
| Liquid density, heat capacity | G52, G53 | 810 kg/m³, 2120 J/(kg·K) | none |
| K_d, K_w, K_c, K_v | G63 to G66 | 0.65, 1, 1, 1 | API 520 5.3, 5.8.1.4, 5.11.2 |
| Orifice letter, inlet, outlet, flange class | G72 to G75 | D, 1 in, 2 in, 150 | API 526 Tables 1 and 3, typed |

Fixed inside formulas: 1 bar below the maximum operating pressure (G9), 1 bar safety margin (G36), 0.9 (G37), 1.1 (G38, G41),
0.92 (G42), 1.3 (G54), 11.78 (G70).

## 2. Steps

| # | Cell | In words | Clause | Mark |
|---|---|---|---|---|
| T1 | G33, G34 | Inside diameter = pipe size × 25.4 less two walls; volume = its area × length | – | – |
| T2 | G9 | Start pressure = maximum operating pressure less 1 bar | – | – |
| T3 | G20 | End pressure = start pressure + [temperature rise × (α_v − 3 α_l) − leaked volume / pipe volume] ÷ [χ + (inside diameter / (2 × E × wall)) × (2.5 − 2μ)]. The liquid wants to grow; the pipe gives way by its own expansion and by stretching; the liquid by its compressibility | API 521 4.4.12 | S |
| T4 | C24 | Conclusion "TRV required" because the end pressure is above the flange rating: **typed text** with 19.2 barg | ASME B16.5 Table 2-1.1 | S |
| T5 | G36, G37 | Design pressure = (maximum operating pressure + 1 bar) / 0.9 | Parry, *Relief Systems Handbook* (1992), 3.2, for the margin | S |
| T6 | G39, G38, G41, G42 | Set pressure = design pressure; accumulated and relieving pressure = 1.1 × design; blowdown = 8 % of design | API 520 (Figure 15 in the sheet) | S |
| T7 | G51 | Heat from the sun = whole pipe surface (π × diameter × length) × radiation | API 521 4.4.12.3 in the review note | S |
| T8 | G54 to G56 | Relief flow = **1.3** × α_v × heat / (density × heat capacity) | API 521 Eq. (1) | P, without the 1.3 |
| T9 | G70, G71 | Orifice area = 11.78 × flow (L/min) / (K_d·K_w·K_c·K_v) × root of [relative density / (upstream − back pressure)], pressures in kPa gauge. Relative density = density / 1000 | API 520 Eq. (29) | P for the equation and 11.78, S for the number |
| T10 | G72 to G75, C78 | Orifice D, 1D2, class 150: typed | API 526 Tables 1, 3 | P: orifice D = 71 mm² |

T3 for a thin closed cylinder that is free to move: the part (2.5 − 2μ) is the volume growth of the pipe from hoop and axial
stretch, and equals twice the (1.25 − μ) of the core spec. The two forms are the same equation; the spec states it per kelvin.

## 3. Example worked by hand

- T1: 4 × 25.4 − 2 × 6.02 = 89.56 mm; volume 0.31498 m³. T2: (8 − 1) × 100 = 700 kPa.
- T3: top 17 × (0.0012 − 0.0000363) = 0.0197829. Bottom 1.45 × 10⁻⁶ + 0.08956 / (2 × 207 × 10⁶ × 0.00602) × 1.9 =
  1.45 × 10⁻⁶ + 0.06828 × 10⁻⁶ = 1.51828 × 10⁻⁶. Rise 13 030 kPa; end pressure (700 + 13 030) / 100 = **137.3 barg**.
- T5: 9 / 0.9 = **10 barg**. T6: 11 barg relieving, 0.8 bar blowdown.
- T7: π × 0.1016 × 50 × 946 = 15 097 W.
- T8: 1.3 × 0.0012 × 15 097 / (810 × 2120) = 1.3715 × 10⁻⁵ m³/s = 0.82292 L/min (49.4 L/h).
- T9: 11.78 × 0.82292 / 0.65 × √(0.81 / 1000) = 14.914 × 0.028460 = **0.4245 mm²**. Orifice D is 71 mm²: about 167 times more.

## 4. New findings (not in the sheet's review notes)

| # | Kind | Finding | Proposal for the module |
|---|---|---|---|
| TRV-1 | Error | **The outside diameter is taken as pipe size × 25.4 = 101.6 mm.** NPS 4 pipe is 114.3 mm (ASME B36.10M). Inside diameter, volume and heat are too small (volume 0.411 instead of 0.315 m³, heat 12.5 % low). In the example the area becomes 0.478 instead of 0.425 mm² and the end pressure 136.5 instead of 137.3 barg: no change in the decision. The error is larger for small pipe, where nominal and true size differ more | Take the outside diameter from the dimension table |
| TRV-2 | Check | **χ looks high.** 1.45 × 10⁻⁶ 1/kPa is a bulk modulus of 690 MPa; a public table gives 1300 MPa for kerosene at 20 °C (Neutrium, section 7), so about 0.77 × 10⁻⁶ 1/kPa. With that value the end pressure is about 243 instead of 137 barg. So the sheet understates the pressure; the decision for a TRV gets stronger | Source is a required field; warn when the rise per kelvin is outside 5 to 15 bar |
| TRV-3 | Error | The conclusion C24 is typed: "requirement for TRV" stays even if the pressure does not rise. It also uses the rating at 50 °C, while the metal is at 63 °C | Compare end pressure with the rating at T₂ and with the design pressure |
| TRV-4 | Check | The pressure rise is shown for 17 °C only. More telling: 7.7 bar per kelvin. From 7 barg the design pressure is reached after **0.4 °C** and the flange rating after 1.6 °C | Show bar per kelvin and the kelvins to the design pressure |
| TRV-5 | Check | The accumulated pressure of 1.1 × design is a vessel rule. For piping the limit comes from the piping code (the spec cites ASME B31.3 322.6.3 and 302.2.4) | Limit as an input with its code |
| TRV-6 | Check | Orifice, size, class and the sentence C78 "inside the designated limits" are typed. Nothing compares the area with the orifice | Choose from the company's valve list |
| TRV-7 | Check | Back pressure is 0, and no check asks where the valve discharges. A TRV into the next blocked section or a pressurised header sees back pressure, which also moves the set pressure of a conventional valve | Discharge point as a required field |
| TRV-8 | Note | T3 assumes a pipe free to grow in length. For a buried or fully anchored line the stretch term differs | State it as a limit |
| TRV-9 | Note | The sheet name says API 520 **5.8**; the spec uses 5.9 for valves with certified capacity | Edition and clause from the licensed copy |

All sizing effects together: the full circumference (× 3.14), the 1.3 and the set pressure instead of the relieving pressure
make the sheet's area larger; the wrong diameter makes it smaller. The spec's method with the true diameter gives
5406 W, 0.2267 L/min and **0.1115 mm²**. The sheet's 0.4245 mm² is 3.8 times that: safe, but not for a reason it states.

## 5. Differences to the public spec (`docs/engineering/specs/piping-thermal-relief.md` in the core)

| Point | Sheet | Spec |
|---|---|---|
| Heat from the sun | whole surface π·D·L | projected area D·L |
| Diameter | nominal size | true outside diameter |
| Factor 1.3 | fixed | none; a margin would be a house value in the pack |
| Upstream pressure | set pressure, 1000 kPa | relieving pressure, 1100 kPa |
| Constant | 11.78 | 11.7792, derived |
| Relative density | density / 1000 | density / 999.0 |
| Pressure rise | end pressure, with leakage term | bar per kelvin, information only, no leakage |
| Need for a TRV | typed sentence | the engineer's recorded decision |
| Selection | typed | smallest valve of the company list |

## 6. Numbers that must become named inputs

1 bar below the maximum (start pressure) · 1 bar margin · 0.9 · 1.1 · 8 % blowdown · 1.3 · 19.2 barg flange rating ·
4 in × 25.4 (replace by the table) · orifice, sizes and class.

House values for the pack, to be decided by Aka at the module: keep the 1.3 or not, the 0.9 between operating and design
pressure, and the smallest TRV size.

What the module test needs: this example with a switch for each difference of section 5, so that 0.4245 and 0.1115 mm² are
both reproduced; one small pipe (NPS ¾); one case with back pressure; one with leakage.

## 7. References

| Steps | Standard | Clause (as in the sheet) | Seen in |
|---|---|---|---|
| T3, T7, T8 | API 521, edition not given | 4.4.12, 4.4.12.3, Eq. (1) | sheet; [K. Dorma, thermal expansion design margin](https://kevindorma.ca/2020/10/04/thermal-expansion-design-margin/) (relief flow = heat × expansion / heat capacity; 4.4.12.3) |
| T4 | ASME B16.5 | Table 2-1.1 | sheet |
| T5 | Parry, *Relief Systems Handbook*, 1992 | 3.2 | sheet |
| T6, T9 | API 520 Part I, edition not given | Figure 15; 5.3, 5.8, 5.8.1.4, 5.11.2; Eq. (29) | sheet; [Chem Capital, relief valve sizing](https://chemcapital.co.uk/insights/relief-valve-sizing-api-520) (equation, 11.78, K_d 0.65, relieving pressure = set + overpressure) |
| T10 | API 526 | Tables 1, 3 | sheet; Chem Capital (orifice D 71 mm²) |
| α_l, E | ASME B31.3 | Tables C-2, C-6 | sheet |
| TRV-2 (χ) | – | – | [Neutrium, bulk modulus of liquids](https://neutrium.net/properties/bulk-modulus-of-elasticity-of-liquids/) (kerosene 1300 MPa isothermal, 20 °C, 1 atm) |
| TRV-1 | ASME B36.10M | dimension table | schedule table in the B31.3 sheet (NPS 4 = 114.3 mm) |

## 8. CONFIRM list for gate 1

The full look-up list is `gate-1-check.md`, section 5.

1. Editions of API 521, 520 Part I and 526 behind the sheet's clause numbers.
2. API 521: the pressure-rise equation and its number (T3), the relief flow equation and its number (T8).
3. API 520 Part I: number of the liquid equation, 11.78, and whether 5.8 or 5.9 applies.
4. ASME B31.3: pressure allowed during relief for piping (TRV-5); Tables C-2 and C-6 values.
5. ASME B16.5: class 150 rating at 63 °C for the actual material group.
6. Jet A-1: α_v, χ, density and heat capacity at 46 to 63 °C, from the CRC Handbook of Aviation Fuel Properties or the supplier.
