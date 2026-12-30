"""Recalculate the example of each Ergane Base sheet from its inputs, step by step.

The formulas below are written from the steps documents ("<sheet> - steps.md"), not read from the workbook.
Inputs and expected values stand in cases/<sheet>.json with their cells. The script makes two comparisons:
  1. the case file against the values stored in the workbook (did the sheet change?),
  2. our own recalculation against the expected values.

Usage:  python check_steps.py [case name ...]     exit code 0 = everything agrees
Needs openpyxl. Opens the workbooks for reading only.
"""
import json
import sys
import warnings
from math import pi, radians, sin, sqrt, tan
from pathlib import Path

HERE = Path(__file__).resolve().parent
REL = 1e-9  # relative tolerance; the sheets are recalculated, not rounded


def tank_vent(i):
    o = {}
    o["V"] = pi / 4 * i["D"] ** 2 * i["H"]
    o["A_wet"] = pi * i["D"] * min(i["H"], 9.14)
    o["R_i"] = 1 / (1 + i["h"] * (i["l_in_mm"] / 1000) / i["lambda_in"])
    o["C"] = {"Below 42°": 4, "Between 42° and 58°": 3}.get(i["latitude"], 2.5)
    o["Y"] = {"Below 42°": 0.32, "Between 42° and 58°": 0.25}.get(i["latitude"], 0.2)
    o["V_ip"] = i["Q_out"]
    o["V_IT"] = o["C"] * o["V"] ** 0.7 * o["R_i"]
    o["V_I"] = o["V_ip"] + o["V_IT"]
    o["V_op"] = i["Q_in"] * (2 if i["liquid"] == "Volatile Liquid" else 1)
    o["V_OT"] = o["Y"] * o["V"] ** 0.9 * o["R_i"]
    o["V_O"] = o["V_op"] + o["V_OT"]
    o["V_I_annexA"] = 0.94 * i["Q_out"] + i["thermal_in_annexA"]
    o["V_O_annexA"] = 1.01 * i["Q_in"] + i["thermal_out_annexA"]
    a, p = o["A_wet"], 0.1 * i["p_design_mbar"]
    if a < 18.6:
        q = 63150 * a
    elif a < 93:
        q = 224200 * a ** 0.566
    elif a < 260:
        q = 630400 * a ** 0.338
    else:
        q = 4129700 if p <= 7 else 43200 * a ** 0.82
    o["Q_fire"] = q
    o["q_fire"] = 906.6 * q * i["F"] / i["L"] * sqrt(i["T"] / i["M"])
    # frangible roof joint
    o["t_avg"] = sum(i["t_shell"]) / len(i["t_shell"])
    o["DLS"] = pi * i["D"] * i["H"] * o["t_avg"] / 1000 * i["rho_steel"] * 9.80665
    th = radians(i["theta"])
    o["A_f"] = o["DLS"] / (2 * pi * i["F_y"] * tan(th))
    rc = 1000 * i["D"] / 2
    o["w_h"] = min(0.3 * sqrt(rc / sin(th) * i["t_h"]), 300)
    o["A_r"] = o["w_h"] * i["t_h"]
    tc = i["t_h"]  # as in the sheet (review note: should be the top shell course)
    o["w_c"] = 0.6 * sqrt(rc * tc)
    o["A_s"] = (o["w_c"] - i["leg_h"]) * tc
    a1 = min(i["leg_v"] - i["t_a"], i["t_a"] * 250 / sqrt(i["F_y"]))
    o["A_c"] = (a1 + min(i["leg_v"], o["w_c"])) * i["t_a"]
    o["A_d"] = o["A_r"] + o["A_s"] + o["A_c"]
    return o


def trv_sizing(i):
    o = {}
    d = o["d"] = i["nps_in"] * 0.0254 - 2 * i["wall"]
    o["P1"] = (i["p_op_max"] - 1) * 100
    comp = i["chi"] + d / (2 * i["E"] * i["wall"]) * (2.5 - 2 * i["mu"])
    o["V"] = pi / 4 * d ** 2 * i["L"]
    grow = (i["T2"] - i["T1"]) * (i["alpha_v"] - 3 * i["alpha_l"]) - i["q_leak"] * i["t_leak"] / o["V"]
    o["P2_barg"] = (o["P1"] + grow / comp) / 100
    o["p_op_margin"] = i["p_op_max"] + 1
    o["p_design"] = o["p_op_margin"] / 0.9
    o["p_accum"] = 1.1 * o["p_design"]
    o["p_set"] = o["p_design"]
    o["p_relieving"] = 1.1 * o["p_set"]
    o["blowdown"] = 0.08 * o["p_design"]
    o["phi"] = pi * i["nps_in"] * 0.0254 * i["L"] * i["I_solar"] * 1000
    o["q_m3s"] = 1.3 * i["alpha_v"] * o["phi"] / (i["rho"] * i["c"])
    o["Q_lpm"] = o["q_m3s"] * 60000
    k = i["Kd"] * i["Kw"] * i["Kc"] * i["Kv"]
    o["A_mm2"] = 11.78 * o["Q_lpm"] / k * sqrt(i["rho"] / 1000 / ((o["p_set"] - i["p_back"]) * 100))
    o["A_in2"] = o["A_mm2"] * 0.001550003
    return o


def b31_3(i):
    o = {}
    p, d_o, sew = i["p_bar"] * 100, i["D"], i["S"] * i["E"] * i["W"]
    d = o["d"] = d_o - 2 * i["t_sel"]
    y = i["Y"] if i["Y"] is not None else (d + 2 * i["c"]) / (d_o + d + 2 * i["c"])
    o["t_3a"] = p * d_o / (2 * (sew + p * y))
    o["t_3b"] = p * (d + 2 * i["c"]) / (2 * (sew - p * (1 - y)))
    o["t_m"] = i["c"] + max(o["t_3a"], o["t_3b"])
    o["T_req"] = o["t_m"] / (1 - 0.125)
    o["ok"] = "Yes" if i["t_sel"] > o["T_req"] else "No"
    return o


def en_13480(i):
    o = {}
    p = o["p_MPa"] = i["p_bar"] / 10
    a = i["A_l"]
    if a < 30:
        f = min(i["R_eH"] / 1.5, i["Rp02_T"] / 1.5, i["R_m"] / 2.4)
    elif a < 35:
        f = min(i["Rp10_T"] / 1.5, i["R_m"] / 2.4)
    else:
        f = i["Rp10_T"] / 1.5
    o["f"] = f
    fz, d = f * i["z"], i["D_o"]
    thin = o["e_thin"] = p * d / (2 * fz + p)
    thick = o["e_thick"] = d / 2 * (1 - sqrt((fz - p) / (fz + p)))
    o["ratio"] = d / (d - 2 * thin)
    o["e"] = thick if o["ratio"] > 1.7 else thin
    o["e_req"] = (o["e"] + i["c0"] + i["c2"]) / (1 - i["c1_pct"] / 100)
    return o


def tank_alarm_level(i):
    o = {}
    area = pi / 4 * i["D"] ** 2
    o["V_rated"] = area * i["H"]
    o["V_per_mm"] = area / 1000
    o["fill_mm_min"] = i["Q_in"] / 60 / area * 1000
    o["empty_mm_min"] = i["Q_out"] / 60 / area * 1000
    o["overfill"] = i["H"] * 1000 - i["foam_offset"]
    o["HHLA"], o["HLA"], o["OFL"] = (o["overfill"] - n * o["fill_mm_min"] for n in (5, 10, 15))
    o["LLL"] = i["nozzle_el"] + i["nozzle_od"] / 2 + i["ll_margin"]
    o["LL"] = o["LLL"] + 5 * o["empty_mm_min"]
    for n, l in (("overfill", "overfill"), ("HHLA", "HHLA"), ("HLA", "HLA"), ("OFL", "OFL"), ("LL", "LL"), ("LLL", "LLL")):
        o["V_" + n] = area * o[l] / 1000
    o["V_net"] = o["V_OFL"] - o["V_LL"]
    return o


FUNCS = {"tank-vent": tank_vent, "trv-sizing": trv_sizing, "asme-b31.3-wall-thickness": b31_3,
         "en-13480-wall-thickness": en_13480, "tank-alarm-level": tank_alarm_level}


def same(a, b):
    if isinstance(a, (int, float)) and isinstance(b, (int, float)):
        return abs(a - b) <= REL * max(abs(a), abs(b), 1e-12)
    return a == b


def main(names):
    import openpyxl
    warnings.filterwarnings("ignore")
    bad = 0
    for name in names or sorted(p.stem for p in (HERE / "cases").glob("*.json")):
        data = json.loads((HERE / "cases" / f"{name}.json").read_text(encoding="utf-8"))
        ws = openpyxl.load_workbook(HERE.parent / data["workbook"], data_only=True)[data["sheet"]]
        n = 0
        for case in data["cases"]:
            res = FUNCS[name]({k: v["value"] for k, v in case["inputs"].items()})
            for group in ("inputs", "expected"):
                for key, v in case[group].items():
                    cells = [v["cell"]] if isinstance(v.get("cell"), str) else v.get("cell") or []
                    vals = [ws[c].value for c in cells]
                    if cells and not all(same(x, y) for x, y in zip(vals, v["value"] if len(cells) > 1 else [v["value"]])):
                        print(f"{name} {case['id']} {key}: workbook {vals}, case file {v['value']}")
                        bad += 1
            for key, v in case["expected"].items():
                n += 1
                if not same(res[key], v["value"]):
                    print(f"{name} {case['id']} {key}: recalculated {res[key]}, expected {v['value']}")
                    bad += 1
        print(f"{name}: {len(data['cases'])} case(s), {n} results compared")
    print("ALL AGREE" if not bad else f"{bad} DIFFERENCES")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
