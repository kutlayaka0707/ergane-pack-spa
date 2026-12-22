#!/usr/bin/env python3
"""Extract an engineering calculation workbook into <name> - extraction.md and <name> - references.md.

Usage:  python extract_calc_sheet.py "<workbook>.xlsx" [output_folder] [--slug tank-vent]

What it writes (the Ergane extraction format):
  extraction.md  - per sheet: review notes (if a 'Review Notes' sheet exists), inputs (constant cells that formulas
                   use: cell, label, value, unit), formulas (cell, label [unit], formula, cached example value,
                   reference cited next to the cell), cross-sheet references, hard-coded numbers inside formulas.
  references.md  - draft reference list: standards named anywhere in the workbook, per-step references found next
                   to formula cells, and the references column of the review notes.

Needs openpyxl. Example values are Excel's cached results: save the workbook in Excel before extracting.
"""
import re
import sys
from collections import OrderedDict
from pathlib import Path

import openpyxl
from openpyxl.utils import column_index_from_string, get_column_letter

STD_RE = re.compile(
    r"\b(API\s?(?:RP\s?|Std\s?)?\d{2,4}|ASME\s?(?:B\d{1,2}(?:\.\d{1,2})?|Sec(?:tion)?\.?\s?[IVX]+)|"
    r"EN\s?\d{3,5}(?:-\d{1,2})?|ISO\s?\d{3,5}(?:-\d{1,2})?|ASTM\s?[A-Z]\d{1,4}|NFPA\s?\d{1,4}|"
    r"BS\s?\d{3,5}|DIN\s?\d{3,5}|TS\s?EN\s?\d{3,5}|JIG\s?\d|EI\s?\d{4}|MSS\s?SP-?\d{1,3})", re.I)
REF_HINT = re.compile(r"(\b(API|ASME|EN|ISO|ASTM|NFPA|BS|DIN|JIG|EI|MSS)\b.*(\d)|\b(para|clause|table|figure|eq|equation|annex)\b)", re.I)
CELL_RE = re.compile(r"(?:(?:'([^']+)'|([A-Za-z_][\w\. ]*))!)?\$?([A-Z]{1,3})\$?(\d{1,7})(?![\w(])")
RANGE_RE = re.compile(r"(?:(?:'([^']+)'|([A-Za-z_][\w\.]*))!)?\$?([A-Z]{1,3})\$?(\d+):\$?([A-Z]{1,3})\$?(\d+)")
NUM_IN_FORMULA = re.compile(r"(?<![A-Z$\d.])(\d+\.\d+|\d{2,})(?![\d.]*[A-Z(:])")
UNIT_MAX = 14


def clean(v):
    s = str(v).replace("\n", " ").replace("|", "/").strip()
    return re.sub(r"\s+", " ", s)


def fmt(v):
    if isinstance(v, float):
        return f"{v:.6g}"
    return clean(v) if v is not None else ""


def is_text(v):
    return isinstance(v, str) and v.strip() and not v.startswith("=")


_HEADER_CACHE = {}


def header_block(ws):
    """For table-style sheets: the text rows just above the first formula row (header, symbol, unit rows)."""
    if ws.title in _HEADER_CACHE:
        return _HEADER_CACHE[ws.title]
    first = min((c.row for r in ws.iter_rows() for c in r
                 if isinstance(c.value, str) and c.value.startswith("=")), default=None)
    rows, unit_row, sym_row = [], None, None
    if first:
        for r in range(first - 1, max(0, first - 8), -1):
            vals = [ws.cell(r, c).value for c in range(1, ws.max_column + 1)]
            ntext = sum(1 for v in vals if is_text(v))
            if ntext < 4:
                if rows:
                    break
                continue
            rows.append(r)
            joined = " ".join(clean(v).lower() for v in vals if is_text(v))
            if "unit" in joined and unit_row is None:
                unit_row = r
            elif "symbol" in joined and sym_row is None:
                sym_row = r
    wide = max((sum(1 for c in range(1, ws.max_column + 1) if is_text(ws.cell(r, c).value)) for r in rows), default=0)
    if wide < 6 or (rows and first - max(rows) > 2):
        rows = []  # label-per-row sheet, not a table
    _HEADER_CACHE[ws.title] = (sorted(rows), unit_row, sym_row, first)
    return _HEADER_CACHE[ws.title]


def table_label(ws, cell):
    rows, unit_row, sym_row, first = header_block(ws)
    if not rows or cell.row < (first or 0):
        return None
    col = cell.column
    named = [(r, clean(ws.cell(r, col).value)) for r in rows
             if r not in (unit_row, sym_row) and is_text(ws.cell(r, col).value)]
    if not named:
        return None
    label = named[-1][1]
    sym = clean(ws.cell(sym_row, col).value) if sym_row and is_text(ws.cell(sym_row, col).value) else ""
    unit = clean(ws.cell(unit_row, col).value) if unit_row and is_text(ws.cell(unit_row, col).value) else ""
    if not unit:
        m = re.match(r"(.*?)\s*\(([^)]{1,14})\)\s*$", label)
        if m:
            label, unit = m.group(1), m.group(2)
    if sym and sym != "-":
        label = f"{label} ({sym})"
    rowid = next((clean(ws.cell(cell.row, c).value) for c in range(1, col)
                  if ws.cell(cell.row, c).value is not None and "\n" not in str(ws.cell(cell.row, c).value)
                  and len(clean(ws.cell(cell.row, c).value)) <= 12), "")
    if rowid:
        label = f"{label} – row {rowid}"
    return label, ("" if unit == "-" else unit)


def label_unit_ref(ws, cell):
    """Label = first text cell left of the cell in its row; unit = a short text cell between label and value;
    reference = text to the right that looks like a code reference. Table-style sheets use the header block."""
    row, col = cell.row, cell.column
    left = [(c, ws.cell(row, c).value) for c in range(1, col)]
    texts = [(c, v) for c, v in left if is_text(v)]
    label, unit = "", ""
    filled_left = sum(1 for _c, v in left if v is not None)
    if filled_left >= 1:
        t = table_label(ws, cell)
        if t:
            return t[0], t[1], ""
    if texts:
        label = clean(texts[0][1])
        if len(texts) > 1 and len(clean(texts[-1][1])) <= UNIT_MAX:
            unit = clean(texts[-1][1])
    if not label:  # table layout: header above in the same column + first text in the row
        for r in range(row - 1, max(0, row - 15), -1):
            v = ws.cell(r, col).value
            if is_text(v):
                h = clean(v)
                m = re.match(r"(.*?)\s*\(([^)]{1,14})\)\s*$", h)
                label, unit = (m.group(1), m.group(2)) if m else (h, "")
                break
        rowname = next((clean(v) for c, v in left if is_text(v)), "")
        if rowname and rowname != label:
            label = f"{label} – {rowname}" if label else rowname
    ref = ""
    for c in range(col + 1, min(col + 4, ws.max_column + 1)):
        v = ws.cell(row, c).value
        if is_text(v) and REF_HINT.search(v):
            ref = clean(v)
            break
    if not unit:
        for c in range(col + 1, min(col + 3, ws.max_column + 1)):
            v = ws.cell(row, c).value
            if is_text(v) and len(clean(v)) <= UNIT_MAX and not REF_HINT.search(v):
                unit = clean(v)
                break
    return label, unit, ref


def refs_in(formula, own_sheet):
    """Cells a formula reads, as (sheet, coordinate); ranges are expanded (capped)."""
    out = set()
    f = formula
    for m in RANGE_RE.finditer(formula):
        sh = m.group(1) or m.group(2) or own_sheet
        c1, r1, c2, r2 = column_index_from_string(m.group(3)), int(m.group(4)), column_index_from_string(m.group(5)), int(m.group(6))
        if (c2 - c1 + 1) * (r2 - r1 + 1) <= 400:
            for cc in range(c1, c2 + 1):
                for rr in range(r1, r2 + 1):
                    out.add((sh, f"{get_column_letter(cc)}{rr}"))
        f = f.replace(m.group(0), " ")
    f = re.sub(r'"[^"]*"', " ", f)  # strings like "Below 42°"
    for m in CELL_RE.finditer(f):
        out.add((m.group(1) or m.group(2) or own_sheet, f"{m.group(3)}{m.group(4)}"))
    return out


def review_notes(ws):
    lines, refs, header, ref_col = [], [], None, None
    for row in ws.iter_rows(values_only=True):
        vals = [clean(v) for v in row if v is not None and clean(v)]
        if not vals:
            continue
        low = [v.lower() for v in vals]
        if header is None and "#" in low and any("finding" in v or "issue" in v for v in low):
            header = [clean(v).lower() if v is not None else "" for v in row]
            ref_col = next((i for i, h in enumerate(header) if "reference" in h or "source" in h), None)
        elif header is not None and ref_col is not None and row[ref_col]:
            cells = {h: clean(row[i]) for i, h in enumerate(header) if h and i < len(row) and row[i] is not None}
            no = cells.get("#", "?")
            cellref = next((v for k, v in cells.items() if k == "cell"), "")
            refs.append(f"#{no} · {cellref} · {clean(row[ref_col])}")
        lines.append(" · ".join(vals))
    return lines, refs


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args:
        sys.exit(__doc__)
    src = Path(args[0])
    out = Path(args[1]) if len(args) > 1 else src.parent / "Extraction"
    slug = None
    if "--slug" in sys.argv:
        slug = sys.argv[sys.argv.index("--slug") + 1]
        args = [a for a in args if a != slug]
        out = Path(args[1]) if len(args) > 1 else src.parent / "Extraction"
    slug = slug or re.sub(r"[^a-z0-9.]+", "-", src.stem.lower().replace("ergane base", "")).strip("-")
    out.mkdir(parents=True, exist_ok=True)

    wbf = openpyxl.load_workbook(src, data_only=False)
    wbv = openpyxl.load_workbook(src, data_only=True)
    md = [f"# Extraction: {src.name}", "",
          "Generated from the workbook (formulas and cached example values) with extract_calc_sheet.py. "
          "Labels and units are read from the sheet layout: check them. Company know-how: keep it in the company pack.", ""]
    standards = OrderedDict()
    step_refs, note_refs, missing_cache = [], [], 0

    for ws in wbf.worksheets:
        for row in ws.iter_rows():
            for c in row:
                if is_text(c.value):
                    for m in STD_RE.finditer(c.value):
                        key = re.sub(r"\s+", " ", m.group(1).upper())
                        key = re.sub(r"^([A-Z]+?)(?=B?\d)", r"\1 ", key) if " " not in key else key
                        key = key.replace("ASME B ", "ASME B").replace("ASTM D ", "ASTM D")
                        standards.setdefault(key, set()).add(clean(c.value)[:80])

    for ws in wbf.worksheets:
        wv = wbv[ws.title]
        md.append(f"## Sheet: {ws.title}  ({ws.dimensions})")
        md.append("")
        if "review" in ws.title.lower() and "note" in ws.title.lower():
            lines, refs = review_notes(ws)
            note_refs += refs
            md += [f"- {l}" for l in lines] + [""]
            continue
        formulas = [c for row in ws.iter_rows() for c in row if isinstance(c.value, str) and c.value.startswith("=")]
        if not formulas:
            md += ["(no formulas – data or text sheet)", ""]
            continue
        used, cross = set(), set()
        for c in formulas:
            for sh, coord in refs_in(c.value, ws.title):
                (used if sh == ws.title else cross).add((sh, coord))
        inputs = []
        for _sh, coord in sorted(used, key=lambda t: (int(re.sub(r"\D", "", t[1])), column_index_from_string(re.sub(r"\d", "", t[1])))):
            cell = ws[coord]
            if cell.value is not None and not (isinstance(cell.value, str) and cell.value.startswith("=")):
                if isinstance(cell.value, (int, float)) or (is_text(cell.value) and len(cell.value) < 40):
                    lab, unit, _ = label_unit_ref(ws, cell)
                    inputs.append((coord, lab, fmt(cell.value), unit))
        if inputs:
            md += ["### Inputs (constants referenced by formulas)", "", "| Cell | Label | Value | Unit |", "|---|---|---|---|"]
            md += [f"| {a} | {b} | {c} | {d} |" for a, b, c, d in inputs] + [""]
        if cross:
            md += ["Cross-sheet references: " + ", ".join(f"{s}!{c}" for s, c in sorted(cross)), ""]
        md += ["### Formulas (cell · label · formula · example value · reference)", "",
               "| Cell | Label | Formula | Example | Reference |", "|---|---|---|---|---|"]
        hard = []
        for c in formulas:
            lab, unit, ref = label_unit_ref(ws, c)
            val = wv[c.coordinate].value
            if val is None:
                missing_cache += 1
            label = f"{lab} [{unit}]" if unit else lab
            md.append(f"| {c.coordinate} | {label} | `{c.value.replace('|', '¦')}` | {fmt(val)} | {ref} |")
            if ref:
                step_refs.append(f"{ws.title}!{c.coordinate} · {lab} · {ref}")
            nums = [n for n in NUM_IN_FORMULA.findall(re.sub(r'"[^"]*"', "", c.value)) if n not in ("100", "1000", "10")]
            if nums:
                hard.append(f"- {c.coordinate} ({lab}): {', '.join(sorted(set(nums)))}")
        md.append("")
        if hard:
            md += ["### Hard-coded numbers inside formulas (candidates for named inputs with a source)", ""] + hard + [""]

    if missing_cache:
        md.insert(3, f"> **Warning:** {missing_cache} formula cells have no cached value – open and save the workbook "
                     f"in Excel, then run the extraction again.\n")

    refs = ["## Reference list (draft, D202) – complete per calculation step before gate 1", "",
            "### Standards named in the workbook", ""]
    refs += [f"- **{k}** – " + "; ".join(sorted(v)[:3]) for k, v in standards.items()] or ["- none found"]
    refs += ["", "### References written next to calculation steps (sheet!cell · step · reference)", ""]
    refs += [f"- {r}" for r in step_refs] or ["- none found"]
    refs += ["", "### References given in the review notes (finding # · cell · reference)", ""]
    refs += [f"- {r}" for r in note_refs] or ["- none found"]
    refs += ["", "Every reference must be confirmed against the licensed copy (edition and clause) and linked to the "
                 "standards register entry before gate 1."]

    (out / f"{slug} - extraction.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    (out / f"{slug} - references.md").write_text("\n".join(refs) + "\n", encoding="utf-8")
    print(f"Wrote {out / (slug + ' - extraction.md')} and references.md "
          f"({sum(1 for l in md if l.startswith('| ') and '`' in l)} formulas, {len(standards)} standards, "
          f"{len(step_refs)} step references, {len(note_refs)} review-note references)")


if __name__ == "__main__":
    main()
