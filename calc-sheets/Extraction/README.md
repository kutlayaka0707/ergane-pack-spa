# SPA calculation sheets: source material for Ergane calculation modules

SPA know-how, for the SPA pack (`ergane-pack-spa`) only. Never copy into the Ergane core repository (D193, DoD 3c).

Prepared 28.11.2026 by the PM (ENG-T-014 groundwork, D203). Each folder holds:

- the **original sheet** (the cleaned "Ergane Base" version Kutlay approved as the base, with its Review Notes sheet),
- `extraction.md`: every input (cell, label, value, unit), every formula (cell, label, formula, example value) and
  the review notes, generated straight from the workbook,
- `references.md`: draft reference list (D202): standards named in the sheet and the references in its review notes.

The Engineering team completes each folder in ENG-T-014: formulas described in words step by step, each step with its
standard, edition and paragraph, the sheet's example as a verification case, and the differences to the public spec.

| Sheet | Module ticket | Spec ticket | Embedded data tables (E3: company data, not code) | Open points |
|---|---|---|---|---|
| ASME B31.3 Wall Thickness | ENG-T-013 | ENG-T-002 | Schedule table CS & SS (ASME B36.10/B36.19 dimensions); allowable stresses in columns O–Q (Table A-1M/A-1B) | Review notes #5–#11 (checks) |
| EN 13480 Wall Thickness | ENG-T-016 | ENG-T-003 | Pipe_Geometry, Material List, Material_Ambient, Material_Temperature, Material_Database_EN13480 | See review notes |
| Tank Vent (API 2000 + API 650 frangible roof) | ENG-T-017 | ENG-T-004 | Example vendor vent capacities (replace with certified curves); Annex A thermal values typed for one size | **Open issue #8:** wetted area < 260 m² gives 0 → ENG-S-002 (2) |
| Tank Alarm Level (API 2350) | ENG-T-018 | ENG-T-005 | none | **Open issue #7:** response-time basis → ENG-S-002 (1); LLL hard-coded (#9) |
| TRV Sizing (API 521 / API 520 / API 526) | ENG-T-019 | ENG-T-006 | none; fluid expansion coefficient to be sourced (#8) | 1.3 margin and flange rating to become inputs (#6, #12) |

Rules for turning a sheet into a module:

1. The method (formulas from public standards) goes into the core as a module, described in our own words with
   paragraph references (E1, E4). The sheet's layout, house values (margins, default fluids, response times) and the
   sheet file stay here.
2. Tables copied from standards inside the sheets (dimensions, allowable stresses, material data) are **not** code:
   they become company data tables in SPA's database, entered or imported from SPA's licensed copies (E3, ENG-S-004).
3. The sheet's example must be reproduced by the module to the shown precision; every difference is explained
   (e.g. a correction already listed in the review notes).
4. Hard-coded numbers in the sheets become named inputs with units and a source.
