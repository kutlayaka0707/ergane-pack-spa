# Findings of the five sheets, ranked

Ranked on 31.12.2026. A second reader (Release & Quality) recalculated the main figures and read the findings of all five
sheets the same day; their corrections are built in here. No licensed standard was opened. Numbers refer to the "<sheet> - steps.md" documents; "note" is a review note already in the workbook.

## A. Possibly unsafe: the sheet can give too small a vent, too thin a wall or too high a level

| Rank | Finding | Why | Shows in the sheet's own example? |
|---|---|---|---|
| 1 | Tank Vent TV-1 | vent capacity taken at 20 or 8.5 mbar, tank allows 2.5 mbar vacuum | **Yes**, one 6 in vent is not enough; two are borderline |
| 2 | EN 13480 EN-9 | ASTM names with the strength of stronger EN steels | **Yes, if** the pipe bought is ASTM: more than 3.6 mm needed, 3.2 chosen |
| 3 | Tank Alarm note 7, TAL-1 | high-high alarm only 5 minutes below overfill | **Yes**, unless a tank-specific study supports 5 minutes (ENG-S-002) |
| 4 | Tank Vent TV-3 | hexane-like liquid above 7 kPa: shows a believable 19 910 where 31 732 is needed | No, other tanks |
| 5 | Tank Vent note 8 | hexane-like liquid and wetted area below 260.5 m²: required flow shows 0 (visible) | No, other tanks (ENG-S-002) |
| 6 | Tank Vent note 13 | shell plate at the roof joint taken as the roof plate (G95): joint area too small, so a tank can look frangible when it is not, and the emergency vent is left out | No, "not frangible" with 6 and with 8 mm |
| 7 | Tank Vent note 10 | C factor too low for warm storage or volatile liquids | No, if storage is below 25 °C: not stated |
| 8 | ASME B31.3 B-2 | allowable stress does not follow the temperature | No, right at 85 °C |
| 9 | EN 13480 EN-6 | absolute tolerance of 0.4 mm missing below 3.2 mm; acts in every thin-wall result | No, 3.2 mm stays right |
| 10 | EN 13480 EN-8 | no creep limit near 400 °C | No |
| 11 | EN 13480 EN-4 | "Std", "XS" and "10s" columns show thicker walls than the real ones: XS from DN 250, Std from DN 300, 10s for DN 350 to 550 | No, used by no wall calculation |
| 12 | ASME B31.3 B-1 | NPS 18 Sch 10S and Sch 80 shown too thick | No, not used |
| 13 | ASME B31.3 B-3 | class 150 rating of 316L at 85 °C against 14 bar design | **Yes, no margin**: about 14.0 bar, between 15.5 at 50 °C and 13.4 at 100 °C in a maker's table (Velan, read by the second reader). CONFIRM in ASME B16.5 |
| 14 | Tank Alarm TAL-6, TAL-7 | flow may not be the largest possible; other overfill points not asked | Not known |
| 15 | Tank Alarm TAL-4 | inlet velocity 6.1 m/s, first filling limit not mentioned | Only a warning, not an error of the levels |
| 16 | ASME B31.3 B-4, note 8 | thread depth not checked | Not known |
| 17 | TRV TRV-3, TRV-5, TRV-7 | conclusion typed, piping limit and back pressure not asked | No: the orifice is 167 times the need |
| 18 | Tank Vent TV-9 | insulation thickness counts even with insulation "No" | No |

**On hold with the sponsor (31.12.2026), both stay open, do not ask again:** rank 1 (which vents were bought, are both always
open) and rank 2 (was ASTM A335 P22 pipe ordered). The sponsor will check them later.

## B. Wrong or not shown, but on the safe side or without effect on the result

TV-2, TV-4, TV-6, TV-8 · TRV-1 (area 11 % low, the true need is 12.5 % higher, against a surplus of 167 times), TRV-2 (makes the need for a valve stronger),
heat over the whole pipe surface, factor 1.3 · B-1 for the Sch 10 and Sch 160 cells (shown thinner than real) and the XXS cells without basis, B31.3 note 6 ·
EN-1 (wrong grade's data, not used today), EN-2 and EN-3 (visible error), EN-5, EN-7 · TV-5 (equal legs in the example; with
unequal legs it can go either way).

TV-7, TV-10, TV-11 and TRV-9 are questions to the standard or the source, not errors yet.

## C. Form only

TV-12 · TRV-4, TRV-6, TRV-8 · B-5, B-6, B-7 · EN-10 · TAL-2, TAL-3, TAL-5, TAL-8, TAL-9.

## What this means for use

None of the five sheets should be used for a new project before group A is settled for it. Until the modules exist, these
checks by hand cover the first three ranks: vent capacity at the tank's own vacuum; strength values of the pipe standard
really ordered; a written reason for the response time.
