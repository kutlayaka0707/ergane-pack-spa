# Gate 1: what to look up in the licensed standards, sheet by sheet

Draft, 31.12.2026. For the approving engineer. Each row is one look-up: open the page, compare, write the answer.

- **Group A** first: a different answer could make a result unsafe. **B**: a value or rule used in a formula.
  **C**: only a clause number or a name.
- **Page** is given only where the publisher's own table of contents could be read (section 7). It is the printed page of that
  edition. "–" means: search by the clause.
- Answer: **Y** = as the sheet, or the different value. Please write page and clause with it, and do not copy the text of the standard.
- "Spec n" is the number in the CONFIRM list (section 11) of the public spec in the core: the same look-up answers both.
- What is on hold with the sponsor (vents bought, pipe ordered) is not in this list.

**Books needed:** API 2000 7th ed. (2014, reaffirmed 2020) · API 650 13th ed. (2020) · EN 13480-3:2024 · EN 10216-2, EN 10216-5,
EN 10217-7 · ASTM A335, A333 · ASME B31.3 (edition held) · ASME B36.10M, B36.19M, B16.5 · API 2350 5th ed. (2020) · API 521 7th ed. and API 520
Part I 10th ed. (2020) · API 526.

**If there is only one hour:** TV-A1 to A5, A10, A11, EN-A1 to A3, TAL-A1 and B-A1.

## 1. Tank Vent

| No. | Standard, clause | Page | The sheet uses | Question | If different | Spec | Answer |
|---|---|---|---|---|---|---|---|
| TV-A1 | API 2000, 3.4 and 3.6 | 20, 22 | vent capacities at 20 or 8.5 mbar for a tank with 2.5 mbar | At which pressure or vacuum must the capacity be taken? | vents too small (TV-1) | 12 | |
| TV-A2 | API 2000, 3.3, Table 7 | 16 | 19 910 Nm³/h for hexane-like liquids from 260.5 m² up, nothing below | Value for 459 m²; the smallest area listed; from which area constant? | flow of 0 or too low (note 8) | 13 | |
| TV-A3 | API 2000, 3.3, Table 7 and Eq. 16 | 16 | no pressure limit | Up to which design pressure does Table 7 hold, and what applies above? | too low above the limit (TV-3) | 7 | |
| TV-A4 | API 2000, Table 3 | 13 | constant 4 129 700 W while design pressure ≤ 7 kPa | Is the limit 7 kPa or 1 psig (6.895 kPa)? | between the two only about 63 % of the heat input for 459 m² (4.13 against 6.58 MW), less for a larger tank | 7 | |
| TV-A5 | API 2000, Table 2 | 11 | C = 4, 3, 2.5 | Conditions for these values (vapour pressure, storage temperature) and the higher set | in-breathing too low for warm storage (note 10) | 5 | |
| TV-A6 | API 2000, 3.3 | 7 on | filling flow doubled for "volatile" | Is the factor 2 there, and what makes a liquid volatile? | out-breathing too low | 4 | |
| TV-A7 | API 2000, 3.3 | 7 on | wetted height up to 9.14 m of the shell | Measured from grade? Does the bottom of a raised tank count? | area too small (TV-10) | 10 | |
| TV-A8 | API 2000, 3.3 | 7 on | normal vents not credited | May normal vents count in a fire? (1998 edition: yes, 4.3.3.2.4) | emergency vent 4.3 % short (TV-2) | 12 | |
| TV-A9 | API 650, Annex F, Figure F.2 | F-3 | 0.3 and 0.6 root rules, 300 mm, leg limit 250·t/√F_y | Formulas; which plate is t_c; which leg has the limit | tank can look frangible when it is not (note 13); example: not frangible either way | – | |
| TV-A10 | API 650, 5.10.2.6 a.5 | 5-92 on | frangible if joint area ≤ D_LS ÷ (2π·F_y·tan θ); D_LS = shell weight only | The test itself, and what counts in D_LS (shell, framing, not the roof plates?) | emergency vent wrongly left out (note 14) | 14 | |
| TV-A11 | fluid data, not a standard | – | Jet A-1: L 330 000 J/kg, T 436.15 K, M 158.6 kg/kmol, no source | Values at relieving conditions, from the CRC handbook or the supplier | L too high gives too small an emergency vent (TV-11) | – | |
| TV-B1 | API 2000, Table 1 | 10 | Y = 0.32, 0.25, 0.20 by latitude | Values and latitude limits | – | 5 | |
| TV-B2 | API 2000, 3.3 | 7 on | exponents 0.9 and 0.7, volume in m³, result in Nm³/h | Equations and units; any limit of tank size | – | 5 | |
| TV-B3 | API 2000, Table 3 | 13 | 63 150 · 224 200 (0.566) · 630 400 (0.338) · 43 200 (0.82); limits 18.6, 93, 260 m² | All constants, exponents and limits | – | 7 | |
| TV-B4 | API 2000, 3.3 | 7 on | 906.6 with L in J/kg | Constant and units | 0.07 % | 8 | |
| TV-B5 | API 2000, Table 9 | 18 | F = 1 for a bare tank | Value | – | 13 | |
| TV-B6 | API 2000, 3.3 | 7 on | insulation: 1/(1 + h·l/λ), h = 4 W/(m²·K) | Formula and coefficient | – | 9 | |
| TV-B7 | API 2000, Annex A, Tables A.1, A.3 | 40, 41 | 0.94, 1.01; 338 and 203 for 2000 m³ | Factors by flash point; both values | shown only, not decisive | 6 | |
| TV-B8 | API 650, 5.10.2.6 | 5-92 on | diameter above 15.25 m; ring details a to d | 15 or 15.25 m? Details a to d or a to e? | frangible or not | 14 | |
| TV-B9 | API 650, 5.2 | 5-9 | design vacuum 2.5 mbar | Is 0.25 kPa the standard value without special design? | – | – | |
| TV-C1 | API 2000, 3.3 | 7 on | Eq. 1, 5, 7, 9, 14, 16; 3.3.2.x and 3.3.3.x | Clause and equation numbers | reference list only | 13 | |

Already settled by the publisher's table of contents (7th ed., 2014): Table 1 is Y, Table 2 is C, Table 3 the heat input in SI,
Table 5 "Venting Capacity" in SI, Table 7 the emergency venting against wetted area in SI, Table 9 the environmental
factors, A.1 and A.3 as the sheet says. The even numbers are the US-unit versions. So the sheet's table numbers are right.

## 2. EN 13480 Wall Thickness

| No. | Standard, clause | Page | The sheet uses | Question | If different | Spec | Answer |
|---|---|---|---|---|---|---|---|
| EN-A1 | EN 10216-2 **and** ASTM A335, A333, minimum strengths at room temperature | – | A333 Gr 6 name with 355/500 MPa; A335 P22 with 280/480; P22 Equivalent (11CrMo9-10) 355/540; P11 290/440; P91 450/630; P5 (+NT1, +NT2), P9 (+NT), P1, P12 | Which EN steel has these values, and what are the ASTM minimums? Public pages disagree on P5 (205/415 or 275/485 MPa). Then remove the ASTM names | wall too thin if ASTM pipe is bought (EN-9) | – | |
| EN-A2 | EN 13480-3, 4.4 with EN 10216-2 tolerances | 24 | 12.5 % always | Is it 12.5 % or 0.4 mm, whichever is larger, up to 219.1 mm? | walls below 3.2 mm too thin (EN-6) | 5 | |
| EN-A3 | EN 13480-3, 5.3 | 28 | no creep value up to 400 °C | From which temperature must creep be checked, per steel? | f too high near 400 °C (EN-8) | 7 | |
| EN-A4 | EN 13480-3, 6.1 | 29 | ratio 1.7 with the calculated wall | Calculated or ordered wall? | thin formula used too long (also ENG-S-006) | 4 | |
| EN-A5 | EN 13480-3, 5.2.2 | 26 | elongation lengthwise | Lengthwise or across? | 26 grades change class (EN-7); f unchanged today | 7 | |
| EN-B1 | EN 13480-3, 5.2.1, 5.2.2 | 26 | divisors 1.5 and 2.4; limits 30 % and 35 % | Divisors, limits and which strengths | f changes | 7 | |
| EN-B2 | EN 13480-3, 6.1 | 29 | thin and thick formula, z in both | Formulas; is z in the thick one? | e changes | 2, 3 | |
| EN-B3 | EN 13480-3, 4.3 | 21 | (e + c₀ + c₂) ÷ (1 − c₁) | Is the percentage taken of the ordered wall? | e_req changes | 5 | |
| EN-B4 | EN 10216-2 | – | 11CrMo9-10 at 150 °C: 312 MPa, elongation 20 % | Values | the example changes | – | |
| EN-B5 | EN 10217-7 | – | five rows with shifted names (Material_Ambient 42 to 46) | Values of 1.4438, 1.4563, 1.4539, 1.4547, 1.4529 | data error EN-1 | – | |
| EN-B6 | EN 10216-2 | – | no value at 50 °C | Which strength is used between room temperature and 100 °C? | EN-3 | – | |
| EN-C1 | EN 13480-3, 6.1 | 29 | Eq. 6.1-1, 6.1-3 | Equation numbers | reference list only | 2, 3 | |

Already settled by the table of contents of DIN EN 13480-3:2024-12: 4.3 is "Thickness", **4.4 is "Tolerances"** (the sheet puts
the tolerance under 4.3), 4.5 the joint coefficient, 5.2.1 and 5.2.2 as the sheet says, 6.1 straight pipes.

## 3. Tank Alarm Level

| No. | Standard, clause | Page | The sheet uses | Question | If different | Answer |
|---|---|---|---|---|---|---|
| TAL-A1 | API 2350 5th ed., response time | – | 5 minutes between high-high alarm and overfill | Default times per category (secondary source: 60, 45, 30, 15 min) and when a shorter time is allowed | alarm too late (note 7, ENG-S-002) | |
| TAL-A2 | API 2350 5th ed., levels | – | overfill point = foam generator underside | What sets the critical high level? | overfill point too high (TAL-7) | |
| TAL-A3 | API 2350 5th ed., flow | – | pump-in flow | Must it be the largest possible flow? | times too short (TAL-6) | |
| TAL-A4 | API 2003, current edition | – | not considered | 1 m/s at the first filling and the maximum later (1998 edition: 4.5.2) | static electricity (TAL-4) | |
| TAL-B1 | API 2350 5th ed. | – | 402 mm between levels | Smallest distance (3 in in the secondary source) | – | |
| TAL-B2 | API 2350 5th ed. | – | two high alarms | Which alarms are required per category? | – | |
| TAL-C1 | API 2350 5th ed. | – | "Fig. A-4", names HHLA, HLA, OFL | Figure number and level names today; anything on low levels? | reference list only | |

There is no spec for this sheet yet; these answers go into ENG-T-005.

## 4. ASME B31.3 Wall Thickness

Pages are those of the 2022 edition; in the 2024 edition they can move.

| No. | Standard, clause | Page | The sheet uses | Question | If different | Spec | Answer |
|---|---|---|---|---|---|---|---|
| B-A1 | B31.3 Table A-1M | 250 on | 316L 115 MPa, A106 Gr.B 138 MPa at 85 °C | Values at 85 °C, and up to which temperature they stay | wall too thin at higher temperature (B-2) | 8 | |
| B-A2 | B36.19M and B36.10M | – | NPS 18: Sch 10S 7.78, Sch 80 23.88 mm | Values (expected 4.78 and 23.83) | wall shown too thick (B-1) | – | |
| B-A3 | B16.5, Table 2-2.3 | – | 14 bar for 316L at 85 °C | Class 150 rating at 85 °C (a maker's table: about 14.0) | flange is the limit (B-3) | – | |
| B-A4 | B31.3, 304.1.1 | 22 | c = 1.5 mm for small carbon pipe | Must the thread depth be in c? | threaded pipe too thin (B-4) | 4 | |
| B-B1 | B31.3, 304.1.2 | 22 on | Eq. (3a), (3b), the larger | Both formulas; is 3a alone enough? | none in the example | 2 | |
| B-B2 | B31.3, 304.1.2 | 22 on | no limit check | Limits t < D/6 and P/(S·E) ≤ 0.385 | – | 3 | |
| B-B3 | B31.3, Table 304.1.1 | 23 | Y = 0.4 | Value for both materials at 85 °C | – | 5 | |
| B-B4 | B31.3, 302.3.5, Table 302.3.5 | 20 | W = 1 | Below which temperature is W = 1? Seamless? | – | 6 | |
| B-B5 | B31.3, Table A-1B | 362 | E = 1 for seamless | Value | – | 7 | |
| B-B6 | ASTM A106/A530, A312/A999 | – | 12.5 % | Minus tolerance for the sizes used | – | – | |
| B-B7 | B36.10M | – | Sch 10 for NPS 26 to 36: 6.35; NPS 2½ Sch 160: 9.35; XXS for NPS 14 to 24 as Sch 160 | Values (expected 7.92 and 9.53); is there an XXS above NPS 12? | shown thinner than real; XXS without basis | – | |

## 5. TRV Sizing

The orifice chosen is 167 times the need, so no row can make the example unsafe. The rows of group A matter for other lines.

| No. | Standard, clause | Page | The sheet uses | Question | If different | Spec | Answer |
|---|---|---|---|---|---|---|---|
| TRV-A1 | B31.3, 301.2.2, 302.2.4, 322.6.3 | 11, 13, 47 on | set = design pressure, 1.1 × design during relief | Pressure allowed in piping during relief | line over its limit (TRV-5) | 6 | |
| TRV-A2 | B16.5, Table 2-1.1 | – | 19.2 bar at 50 °C, metal at 63 °C | Class 150 rating at 63 °C | conclusion on the need (TRV-3) | – | |
| TRV-A3 | API 520 Part I | – | back pressure 0, K_w 1 | How back pressure moves the set pressure and the capacity | valve opens late (TRV-7) | 5 | |
| TRV-B1 | API 521, 4.4.12 | – | flow = α_v · heat ÷ (density · c), then × 1.3 | Equation and number; any margin in the standard? | – | 2 | |
| TRV-B2 | API 521, 4.4.12 | – | pressure rise with leakage and wall stretch | Is this equation in the 7th edition? | – | – | |
| TRV-B3 | API 520 Part I, 5.8 or 5.9 | – | 11.78, K_d 0.65, "Eq. (29)" | Clause, equation number, which valves it covers | – | 4 | |
| TRV-B4 | API 526, Tables 1, 3 | – | D, 1 × 2 in, class 150 | Orifice D area and sizes | – | 8 | |
| TRV-B5 | B31.3, Tables C-1M, C-6M | 406, 417 | 1.21 × 10⁻⁵ 1/K, 207 GPa, "Table C-2" | Values for carbon steel at 63 °C | small | – | |
| TRV-B6 | fluid data, not a standard | – | α_v 0.0012, χ 1.45 × 10⁻⁶ 1/kPa, 810 kg/m³, 2120 J/(kg·K) | Values for Jet A-1 from the CRC handbook or the supplier | χ about half (TRV-2) | – | |

Already settled by the table of contents of B31.3-2022: thermal expansion is Table C-1 and C-1M; there is **no Table C-2** in that
edition, so the sheet's reference is out of date.

## 6. After the check

1. Put the answers into the specs in the core (own words, clause, edition; no table values) and into this list.
2. Values that come from tables go into the company database with their page, not into a repository (rule E3).
3. A different answer in group A changes `findings-ranked.md` and the example case of the module test.
4. Gate 1 of a sheet is passed when all its rows A and B have an answer and the approving engineer has signed the spec.

## 7. Where the page numbers come from

- API 2000: [API, public contents of the 7th edition, March 2014](https://www.api.org/~/media/files/publications/whats%20new/2000%20e7%20pa.pdf)
- API 650: [contents of the 13th edition with errata 1](https://store.accuristech.com/api/products/preview/2106344)
- EN 13480-3: [DIN, contents of DIN EN 13480-3:2024-12](https://www.din.de/de/mitwirken/normenausschuesse/napa/wdc-beuth:din21:385411897/toc-3587647/download); other national versions can differ by a few pages
- ASME B31.3: [ASME, contents of the 2022 edition](https://www.asme.org/getmedia/2d6bec7b-1177-4ee1-82ea-e5d5a86abab7/B31-3_2022_ToC.pdf)

Not found in public: contents of API 521, 520, 526, 2350 and of the EN pipe standards.
