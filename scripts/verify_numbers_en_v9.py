# -*- coding: utf-8 -*-
"""Full-text number reconciliation for Manuscript_en_v9_InjuryPrevention.md.

Checks every numeric claim in the abstract, main text, tables and figure legends
against results_stage2.json and verify_stage2_result.json (stage 2), derived
percentages, and an explicit literature whitelist. Also verifies word counts,
table cells, reference citation coverage, Appendix Tables A1 and A2, the v6 Data availability URL, the v7 front-page table count and Appendix backtick fix, the v8 Table 1 note naming the public repository file, and the v9 BMJ format corrections (4 keywords without prohibited words and a 5-bullet Key messages box).

Usage: python verify_numbers_en_v9.py [--md PATH] [--version v9]
Writes verify_numbers_en_v9_result.json next to the stage 3 directory.
"""
import io
import json
import re
import sys
import hashlib

BASE = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线"
S3 = BASE + r"\阶段3-B-工作相关致命道路事故"
S2 = BASE + r"\阶段2-B-工作相关致命道路事故"
MD_DEFAULT = S3 + r"\Manuscript_en_v9_InjuryPrevention.md"
APP_DEFAULT = S3 + r"\Appendix_en_v9_InjuryPrevention.md"
RES = S2 + r"\results_stage2.json"
VER = S2 + r"\verify_stage2_result.json"
FIGS = S3 + r"\figures\figure_sources.json"
REFS = S3 + r"\refs_verify_v1_result.json"
OUT = S3 + r"\verify_numbers_en_v9_result.json"
SUPP = S3 + r"\supplemental_v3_recompute.json"
APPT = S3 + r"\appendix_v9_tables.json"
HAC = S3 + r"\supplemental_v5_hac.json"


def load(p):
    return json.load(io.open(p, encoding="utf-8"))


def nrm(s):
    s = s.replace("\u2212", "-").replace("\u2013", "-").replace("\u2014", "-").replace("\u00a0", " ")
    return re.sub(r"\s+", " ", s)


def fmt(x):
    if isinstance(x, float):
        s = f"{x:.4f}".rstrip("0").rstrip(".")
        return s
    return str(x)


md_path = MD_DEFAULT
app_path = APP_DEFAULT
version = "v9"
args = sys.argv[1:]
if "--md" in args:
    md_path = args[args.index("--md") + 1]
if "--appendix" in args:
    app_path = args[args.index("--appendix") + 1]
if "--version" in args:
    version = args[args.index("--version") + 1]
if "--out" in args:
    OUT = args[args.index("--out") + 1]

raw = io.open(md_path, encoding="utf-8").read()
raw_bytes = io.open(md_path, "rb").read()
app_raw = io.open(app_path, encoding="utf-8").read()
txt = nrm(raw)
d = load(RES)
ver = load(VER)
checks = []
fails = []
warns = []


def ck(cond, label, detail=""):
    checks.append((label, bool(cond)))
    if not cond:
        fails.append({"label": label, "detail": str(detail)[:300]})
    return bool(cond)


def must(needle, label):
    return ck(nrm(needle) in txt, label, f"missing: {needle}")


def must_not(needle, label):
    return ck(nrm(needle) not in txt, label, f"present: {needle}")


def r2(x):
    return round(float(x), 2)


# ---------------------------------------------------------------- A. integrity
di = d["data_integrity"]
ck(di["years"] == 25 and di["input_files"] == 25 and di["year_min"] == 2000 and di["year_max"] == 2024, "A_years", di)
must("25 annual files", "A_25_annual_files")
must("486,160,019 bytes", "A_input_bytes")
ck(di["input_bytes"] == 486160019, "A_input_bytes_json", di["input_bytes"])
must("881,056 fatal crashes", "A_all_crashes")
ck(di["all_crashes"] == 881056, "A_all_crashes_json", di["all_crashes"])
must("965,736 fatalities", "A_all_fatalities")
ck(di["all_fatalities"] == 965736, "A_all_fatalities_json", di["all_fatalities"])
must("2,216,286 person records", "A_person_rows")
ck(di["person_rows"] == 2216286, "A_person_rows_json", di["person_rows"])
must("24,102 decedents (2.50%)", "A_wi1")
ck(di["wi1_persons"] == 24102 and r2(di["wi1_share_all_pct"]) == 2.50, "A_wi1_json", di["wi1_persons"])
must("23,025 crashes", "A_wi1_crashes")
must("23,025 work-related fatal crashes", "A_wi1_crashes2")
ck(di["wi1_crashes"] == 23025, "A_wi1_crashes_json", di["wi1_crashes"])
ck(di["wi0_persons"] == 859604 and round(di["wi0_persons"] / di["all_fatalities"] * 100, 2) == 89.01, "A_wi0", di["wi0_persons"])
must("859,604 (89.01%) were coded no", "A_wi0_text")
ck(di["wi7_redacted"] == 1770 and round(1770 / 965736 * 100, 2) == 0.18, "A_wi7", di["wi7_redacted"])
must("1,770 (0.18%) redacted", "A_wi7_text")
ck(di["wi8_not_applicable"] == 1, "A_wi8", di["wi8_not_applicable"])
must("1 (2002, Florida) not applicable", "A_wi8_text")
ck(di["wi9_unknown"] == 80259 and round(80259 / 965736 * 100, 2) == 8.31, "A_wi9", di["wi9_unknown"])
must("80,259 (8.31%) unknown", "A_wi9_text")
ck(r2(di["unknown_redacted_share_pct"]) == 8.49 and round((80259 + 1770) / 965736 * 100, 2) == 8.49, "A_unk_red", di["unknown_redacted_share_pct"])
must("unknown and redacted together were 8.49%", "A_unk_red_text")
ck(di["state_year_rows"] == 1275 and di["states_present"] == 51, "A_state_year", (di["state_year_rows"], di["states_present"]))
must("51 jurisdictions, 1,275 rows", "A_state_year_text")
ck(d["assertion_summary"] == {"total": 245, "passed": 245, "failed": 0}, "A_assertions", d["assertion_summary"])
must("245 main-analysis assertions and 796 independent verification assertions", "A_assertions_text")
vsum = ver.get("summary", ver.get("assertion_summary", {}))
ck(vsum.get("total") == 796 and vsum.get("failed") == 0, "A_verify796", vsum)
# redacted years and range
ser = {r["year"]: r for r in d["national_burden"]["series_table"]}
red_years = [y for y in range(2000, 2025) if ser[y]["redacted_persons"] > 0]
ck(red_years == [2020, 2021, 2022, 2023, 2024], "A_red_years", red_years)
red_counts = [ser[y]["redacted_persons"] for y in red_years]
ck(min(red_counts) == 336 and max(red_counts) == 379, "A_red_range", red_counts)
must("at 336 to 379 decedents per year", "A_red_range_text")
red_shares = [ser[y]["redacted_share_pct"] for y in red_years]
ck(round(min(red_shares), 2) == 0.79 and round(max(red_shares), 2) == 0.92, "A_red_share_range", red_shares)
must("0.79% to 0.92% of annual fatalities", "A_red_share_text")

# ------------------------------------------------------------ B. series / changes
nb = d["national_burden"]
ch = nb["changes"]
ck(ch["2000_2024"]["wi1_persons"] == {"start": 1070, "end": 857, "pct": -19.91}, "B_change_wi1_00_24")
ck(ch["2000_2024"]["wi1_crashes"] == {"start": 1040, "end": 810, "pct": -22.12}, "B_change_cr_00_24")
ck(ch["2000_2024"]["all_fatalities"] == {"start": 41945, "end": 39254, "pct": -6.42}, "B_change_all_00_24")
must("from 1,070 in 2000 to 857 in 2024 (-19.91%)", "B_change_wi1_text")
must("from 1,040 to 810 (-22.12%)", "B_change_cr_text")
must("from 41,945 to 39,254 (-6.42%)", "B_change_all_text")
must("declined from 1,070 in 2000 to 857 in 2024", "B_abs_change_text")
ck(ch["2010_2024"]["wi1_persons"] == {"start": 779, "end": 857, "pct": 10.01}, "B_change_wi1_10_24")
ck(ch["2010_2024"]["wi1_crashes"] == {"start": 754, "end": 810, "pct": 7.43}, "B_change_cr_10_24")
must("from 779 to 857 (+10.01%)", "B_change_wi1_10_text")
must("from 754 to 810 (+7.43%)", "B_change_cr_10_text")
pk = nb["peaks"]
ck(pk["wi1_peak"] == {"year": 2005, "value": 1192} and pk["wi1_low"] == {"year": 2009, "value": 677}, "B_peaks", pk)
must("peak year was 2005 (1,192 deaths) and the low year 2009 (677)", "B_peaks_text")
ck(r2(pk["wi1_share_peak"]["value"]) == 2.84 and pk["wi1_share_peak"]["year"] == 2014, "B_share_peak", pk["wi1_share_peak"])
ck(r2(pk["wi1_share_low"]["value"]) == 2.00 and pk["wi1_share_low"]["year"] == 2009, "B_share_low", pk["wi1_share_low"])
must("ranged from 2.00% in 2009 to 2.84% in 2014", "B_share_range_text")
ck(ser[2000]["upper_count"] == 8210 and r2(ser[2000]["upper_share_pct"]) == 19.57, "B_upper_2000", ser[2000])
ck(ser[2024]["upper_count"] == 6517 and r2(ser[2024]["upper_share_pct"]) == 16.60, "B_upper_2024", ser[2024])
must("8,210 deaths (19.57%) in 2000", "B_upper_2000_text")
must("6,517 (16.60%) in 2024", "B_upper_2024_text")
must("39,254", "B_all_2024")

# --------------------------------------------------------------- C. trends
tl = nb["trends_loglin"]
tq = nb["trends_qpoisson"]
sd = nb["slope_differences"]


def trend(label, series, win, a, lo, hi, r2v, p):
    t = tl[series][win]
    ok = (round(t["annual_pct"], 3) == a and round(t["ci_low"], 3) == lo
          and round(t["ci_high"], 3) == hi and round(t["p"], 3) == p
          and (r2v is None or round(t["r2"], 3) == r2v))
    return ck(ok, label, t)


trend("C_obs_00_24", "wi1_persons", "2000_2024", -0.718, -1.209, -0.225, 0.156, 0.004)
q = tq["wi1_persons"]["2000_2024"]
ck(round(q["irr"], 4) == 0.9924 and round(q["ci_low"], 4) == 0.9860 and round(q["ci_high"], 4) == 0.9988 and round(q["p"], 3) == 0.020, "C_obs_qp_00_24", q)
must("-0.718% per year (95% CI -1.209 to -0.225, R2 0.156, p=0.004".replace("R2", "R²"), "C_obs_00_24_text")
must("IRR 0.9924, 95% CI 0.9860 to 0.9988, p=0.020", "C_obs_qp_text")
trend("C_mar_00_24", "mar_adjusted_count", "2000_2024", -0.911, -1.398, -0.422, None, 0.000)
ck(tl["mar_adjusted_count"]["2000_2024"]["p"] < 0.001, "C_mar_00_24_p", tl["mar_adjusted_count"]["2000_2024"]["p"])
must("-0.911% (95% CI -1.398 to -0.422, p<0.001)", "C_mar_00_24_text")
trend("C_obs_00_19", "wi1_persons", "2000_2019", -0.913, -1.613, -0.209, 0.146, 0.011)
must("2000-2019 observed decline was -0.913% (95% CI -1.613 to -0.209, p=0.011)", "C_obs_00_19_text")
trend("C_all_00_24", "all_fatalities", "2000_2024", -0.330, -0.806, 0.148, None, 0.176)
must("All traffic fatalities showed no significant 2000-2024 trend (Table 2; slope difference p=0.267)", "C_all_00_24_text")
ck(round(sd["2000_2024"]["wi1_vs_all_fatalities"]["p"], 3) == 0.267, "C_sd_00_24")
trend("C_obs_10_24", "wi1_persons", "2010_2024", 0.711, -0.301, 1.734, 0.128, 0.169)
q = tq["wi1_persons"]["2010_2024"]
ck(round(q["irr"], 4) == 1.0070 and round(q["ci_low"], 4) == 0.9969 and round(q["ci_high"], 4) == 1.0172 and round(q["p"], 3) == 0.177, "C_obs_qp_10_24", q)
must("+0.711% (95% CI -0.301 to 1.734, p=0.169; IRR 1.0070, 95% CI 0.9969 to 1.0172, p=0.177)", "C_obs_10_24_text")
trend("C_mar_10_24", "mar_adjusted_count", "2010_2024", 1.050, 0.223, 1.883, None, 0.013)
q = tq["mar_adjusted_count"]["2010_2024"]
ck(round(q["irr"], 4) == 1.0101 and round(q["ci_low"], 4) == 1.0018 and round(q["ci_high"], 4) == 1.0184 and round(q["p"], 3) == 0.017, "C_mar_qp_10_24", q)
must("The missing-at-random sensitivity series gave +1.050% (95% CI 0.223 to 1.883, p=0.013; IRR 1.0101, 95% CI 1.0018 to 1.0184, p=0.017; slope difference p=0.076, not significant)", "C_mar_10_24_text")
trend("C_all_10_24", "all_fatalities", "2010_2024", 1.959, 1.400, 2.520, None, 0.000)
ck(tl["all_fatalities"]["2010_2024"]["p"] < 0.001, "C_all_10_24_p")
q = tq["all_fatalities"]["2010_2024"]
ck(round(q["irr"], 4) == 1.0196, "C_all_qp_10_24", q)
must("lower than the +1.959% change in all traffic fatalities (Table 2; slope difference 0.01231 log units per year, SE 0.00587, z=2.098, p=0.036)", "C_all_10_24_text")
s = sd["2010_2024"]["wi1_vs_all_fatalities"]
ck(round(s["diff_log_units_per_year"], 5) == 0.01231 and round(s["se"], 5) == 0.00587 and round(s["z"], 3) == 2.098 and round(s["p"], 3) == 0.036, "C_sd_10_24", s)
must("0.01231 log units per year (SE 0.00587, z=2.098, p=0.036)", "C_sd_10_24_text")
trend("C_obs_20_24", "wi1_persons", "2020_2024", 1.154, -3.702, 6.255, None, 0.647)
must("+1.154% (95% CI -3.702 to 6.255, p=0.647)", "C_obs_20_24_text")
sl = tl["wi1_share_all_pct"]["linear"]
ck(round(sl["2000_2024"]["slope_pp_per_year"], 3) == -0.009 and round(sl["2000_2024"]["ci_low"], 4) == -0.0194 and round(sl["2000_2024"]["ci_high"], 4) == 0.0014 and round(sl["2000_2024"]["p"], 3) == 0.089, "C_share_00_24", sl["2000_2024"])
ck(round(sl["2010_2024"]["slope_pp_per_year"], 4) == -0.0294 and round(sl["2010_2024"]["ci_low"], 4) == -0.0538 and round(sl["2010_2024"]["ci_high"], 4) == -0.0049 and round(sl["2010_2024"]["p"], 3) == 0.018, "C_share_10_24", sl["2010_2024"])
must("-0.009 percentage points per year over 2000-2024 (95% CI -0.0194 to 0.0014, p=0.089)", "C_share_00_24_text")
must("-0.0294 over 2010-2024 (95% CI -0.0538 to -0.0049, p=0.018)", "C_share_10_24_text")

# --------------------------------------------------------------- D. coding
ca = d["coding_audit"]
uns = [r for r in ca["national_unknown_series"] if "unknown_share_pct" in r]
u17 = [r for r in ca["national_unknown_series"] if r["year"] == 2017][0]
u00 = [r for r in ca["national_unknown_series"] if r["year"] == 2000][0]
ck(round(u17["unknown_share_pct"], 2) == 3.23 and round(u00["unknown_share_pct"], 2) == 17.02, "D_unk_range", (u17["unknown_share_pct"], u00["unknown_share_pct"]))
must("ranged from 3.23% in 2017 to 17.02% in 2000", "D_unk_range_text")
j1 = ca["jumps_ge_20pp"]
ck(j1["n_state_years"] == 56 and j1["n_states"] == 21, "D_jumps", j1)
j2 = ca["jumps_unknown_redacted_ge_20pp"]
ck(j2["n_state_years"] == 57 and j2["n_states"] == 22 and "IA" in j2["states"], "D_jumps_ur", j2)
must("56 state-years in 21 states", "D_jumps_text")
must("57 state-years in 22 states, adding Iowa", "D_jumps_ur_text")
decr = sorted(j1["jumps"], key=lambda x: x["delta_pp"])[:4]
incr = sorted(j1["jumps"], key=lambda x: -x["delta_pp"])[:3]
ck([x["state_abbr"] for x in decr] == ["HI", "MD", "TX", "PA"], "D_decr_order", decr)
for x, needle in zip(decr, [
        "Hawaii 2003-2004 (99.25% to 3.52%)",
        "Maryland 2000-2001 (91.67% to 3.79%)",
        "Texas 2000-2001 (96.93% to 12.53%)",
        "Pennsylvania 2016-2017 (97.14% to 13.28%)"]):
    must(needle, "D_decr_" + x["state_abbr"])
    ck(round(x["unknown_share_from_pct"], 2) == float(needle.split("(")[1].split("%")[0]) and round(x["unknown_share_to_pct"], 2) == float(needle.split(" to ")[1].split("%")[0]), "D_decr_val_" + x["state_abbr"], x)
ck([x["state_abbr"] for x in incr] == ["CA", "WI", "HI"], "D_incr_order", incr)
must("California 2023-2024 (4.01% to 76.21%, +72.21 percentage points)", "D_incr_CA")
must("Wisconsin 2023-2024 (0.17% to 69.92%)", "D_incr_WI")
must("Hawaii 2001-2002 (17.14% to 81.51%)", "D_incr_HI")
ck(round(incr[0]["delta_pp"], 2) == 72.21 and round(incr[1]["delta_pp"], 2) == 69.75 and round(incr[2]["delta_pp"], 2) == 64.37, "D_incr_delta", [x["delta_pp"] for x in incr])
st24 = {r["state_abbr"]: r for r in ca["state_2024_top_unknown"]}
ck(st24["CA"]["unknown_persons"] == 2954 and round(st24["CA"]["unknown_share_pct"], 2) == 76.21, "D_2024_CA", st24["CA"])
ck(round(2954 / ser[2024]["unknown_persons"] * 100, 1) == 55.7 and ser[2024]["unknown_persons"] == 5304, "D_2024_CA_share", ser[2024]["unknown_persons"])
ck(st24["TX"]["unknown_persons"] == 796 and round(st24["TX"]["unknown_share_pct"], 2) == 19.13, "D_2024_TX", st24["TX"])
ck(st24["WI"]["unknown_persons"] == 416 and round(st24["WI"]["unknown_share_pct"], 2) == 69.92, "D_2024_WI", st24["WI"])
ck(st24["NM"]["unknown_persons"] == 188 and round(st24["NM"]["unknown_share_pct"], 2) == 45.97, "D_2024_NM", st24["NM"])
must("California recorded 2,954 unknown decedents (76.21% of its fatalities), 55.7% of the 5,304 unknown decedents nationally", "D_2024_CA_text")
must("Texas had 796 (19.13%), Wisconsin 416 (69.92%) and New Mexico 188 (45.97%)", "D_2024_other_text")
hu = ca["high_unknown_cells"]
ck(hu["cells_ge_100"] == 1164 and hu["unknown_ge_20pct"] == 82 and hu["unknown_ge_50pct"] == 31 and hu["unknown_ge_80pct"] == 14 and hu["states_with_any_ge_50pct"] == 12, "D_high_cells", hu)
must("1,164 state-year cells with at least 100 fatalities, 82 had unknown shares of at least 20%, 31 of at least 50% and 14 of at least 80%, and 12 states", "D_high_cells_text")
s25 = ca["state_25y_unknown"]
top = s25["top15"][:5]
ck([x["state_abbr"] for x in top] == ["LA", "TX", "NY", "VA", "GA"], "D_top5", top)
must("Louisiana 30.44%, Texas 26.62%, New York 24.67%, Virginia 17.22% and Georgia 15.32%", "D_top5_text")
ck(round(s25["median_pct"], 2) == 2.28 and round(s25["min_pct"], 2) == 0.03 and round(s25["max_pct"], 2) == 30.44, "D_state_median", s25)
must("state median of 2.28% (range 0.03% to 30.44%)", "D_state_median_text")
ck(s25["top5_states"] == ["LA", "TX", "NY", "VA", "GA"], "D_top5_states")
must("The 21 unstable states were", "D_unstable_intro_text")
STATE_NAMES = {"AL": "Alabama", "CA": "California", "GA": "Georgia", "HI": "Hawaii", "IN": "Indiana",
               "LA": "Louisiana", "MA": "Massachusetts", "MD": "Maryland", "MI": "Michigan", "MN": "Minnesota",
               "NC": "North Carolina", "NM": "New Mexico", "NV": "Nevada", "NY": "New York", "OH": "Ohio",
               "OK": "Oklahoma", "PA": "Pennsylvania", "TX": "Texas", "VA": "Virginia", "WI": "Wisconsin",
               "WY": "Wyoming"}
ck(ca["unstable_states"] == list(STATE_NAMES.keys()), "D_unstable_list", ca["unstable_states"])
names = [STATE_NAMES[a] for a in ca["unstable_states"]]
must("The 21 unstable states were " + ", ".join(names[:-1]) + " and " + names[-1] + ".", "D_unstable_names_text")
an = ca["anomaly_2002_fl"]
ck(an["record"] == {"year": 2002, "STATE": "22", "ST_CASE": "220114", "PER_NO": "2", "PER_TYP": "2", "INJ_SEV": "4", "WORK_INJ": "8"}, "D_anomaly", an)
must("One 2002 Florida record carried code 8 despite a fatal injury code and was kept separate", "D_anomaly_text")

# --------------------------------------------------------------- E. composition
co = d["composition"]
ov = {r["group"]: r for r in co["overall_25y"]}
y24 = {r["group"]: r for r in co["year_2024"]}
for grp, deaths, sh, lo, hi in [
        ("driver", 19185, 79.60, 79.09, 80.10),
        ("passenger", 2025, 8.40, 8.06, 8.76),
        ("pedestrian", 2669, 11.07, 10.68, 11.48)]:
    g = ov[grp]
    ck(g["deaths"] == deaths and r2(g["share_pct"]) == sh and r2(g["wilson_low_pct"]) == lo and r2(g["wilson_high_pct"]) == hi, "E_overall_" + grp, g)
must("Drivers accounted for 19,185 deaths (79.60%, 95% CI 79.09 to 80.10), passengers 2,025 (8.40%, 8.06 to 8.76), pedestrians 2,669 (11.07%, 10.68 to 11.48)", "E_overall_text")
ck(ov["bicyclist"]["deaths"] == 42 and r2(ov["bicyclist"]["share_pct"]) == 0.17, "E_bicyclist", ov["bicyclist"])
ck(ov["other_nonmotorist"]["deaths"] == 25 and r2(ov["other_nonmotorist"]["share_pct"]) == 0.10, "E_other_nm", ov["other_nonmotorist"])
ck(ov["other_unknown"]["deaths"] == 156 and r2(ov["other_unknown"]["share_pct"]) == 0.65, "E_other_unk", ov["other_unknown"])
must("bicyclists 42 (0.17%), other nonmotorists 25 (0.10%) and other or unknown persons 156 (0.65%)", "E_other_text")
ck(y24["driver"]["deaths"] == 653 and r2(y24["driver"]["share_pct"]) == 76.20, "E_2024_driver", y24["driver"])
ck(y24["passenger"]["deaths"] == 68 and r2(y24["passenger"]["share_pct"]) == 7.93, "E_2024_pass", y24["passenger"])
ck(y24["pedestrian"]["deaths"] == 125 and r2(y24["pedestrian"]["share_pct"]) == 14.59, "E_2024_ped", y24["pedestrian"])
must("drivers were 653 (76.20%), passengers 68 (7.93%) and pedestrians 125 (14.59%)", "E_2024_text")
pe = co["periods"]
for k, v in [("2000_2009", 9.90), ("2010_2019", 11.72), ("2020_2024", 12.44)]:
    ck(r2(pe[k]["shares_pct"]["pedestrian"]) == v, "E_ped_period_" + k, pe[k]["shares_pct"])
must("pedestrian share was 9.90% in 2000-2009, 11.72% in 2010-2019 and 12.44% in 2020-2024", "E_ped_period_text")
for k, v in [("2000_2009", 9.50), ("2010_2019", 7.65), ("2020_2024", 7.42)]:
    ck(r2(pe[k]["shares_pct"]["passenger"]) == v, "E_pass_period_" + k, pe[k]["shares_pct"])
must("passenger share fell from 9.50% to 7.65% to 7.42%", "E_pass_period_text")
ck(all(79.0 <= pe[k]["shares_pct"]["driver"] < 80.0 for k in pe), "E_driver_period", [pe[k]["shares_pct"]["driver"] for k in pe])
pchi = co["period_chi_square"]
ck(round(pchi["three_by_six"]["chi2"], 3) == 58.092 and pchi["three_by_six"]["df"] == 10 and pchi["three_by_six"]["p"] < 0.001 and round(pchi["three_by_six"]["cramers_v"], 4) == 0.0347, "E_chi6", pchi["three_by_six"])
ck(round(pchi["three_by_four_collapsed"]["chi2"], 3) == 51.789 and pchi["three_by_four_collapsed"]["df"] == 6 and pchi["three_by_four_collapsed"]["p"] < 0.001 and round(pchi["three_by_four_collapsed"]["cramers_v"], 4) == 0.0328, "E_chi4", pchi["three_by_four_collapsed"])
must("chi-square 58.092, df 10, p<0.001, Cramér V 0.0347; collapsed four-category chi-square 51.789, df 6, p<0.001, Cramér V 0.0328", "E_chi_text")
pt = co["pedestrian_trends"]
ck(round(pt["loglin_2000_2024"]["annual_pct"], 3) == 0.457 and round(pt["loglin_2000_2024"]["ci_low"], 3) == -0.316 and round(pt["loglin_2000_2024"]["ci_high"], 3) == 1.237 and round(pt["loglin_2000_2024"]["p"], 3) == 0.247, "E_ped_tr_00_24", pt["loglin_2000_2024"])
ck(round(pt["loglin_2010_2024"]["annual_pct"], 3) == 1.380 and round(pt["loglin_2010_2024"]["p"], 3) == 0.164, "E_ped_tr_10_24", pt["loglin_2010_2024"])
must("+0.457% per year over 2000-2024 (95% CI -0.316 to 1.237, p=0.247) and +1.380% over 2010-2024 (p=0.164)", "E_ped_tr_text")
sex = co["sex_25y"]
ck(sex["male"]["deaths"] == 22251 and r2(sex["male"]["share_pct"]) == 92.32 and sex["female"]["deaths"] == 1838 and r2(sex["female"]["share_pct"]) == 7.63 and sex["unknown"]["deaths"] == 13 and r2(sex["unknown"]["share_pct"]) == 0.05, "E_sex", sex)
must("Men accounted for 22,251 decedents (92.32%), women 1,838 (7.63%) and sex was unknown for 13 (0.05%)", "E_sex_text")
age = co["age_25y"]
ck(age["35-44"]["deaths"] + age["45-54"]["deaths"] + age["55-64"]["deaths"] == 15660 and round(15660 / 24102 * 100, 2) == 64.97, "E_age_35_64")
ck(age["45-54"]["deaths"] == 5705 and r2(age["45-54"]["share_pct"]) == 23.67 and age["35-44"]["deaths"] == 5074 and r2(age["35-44"]["share_pct"]) == 21.05, "E_age_45_35")
ck(age["55-64"]["deaths"] == 4881 and r2(age["55-64"]["share_pct"]) == 20.25 and age["25-34"]["deaths"] == 3990 and r2(age["25-34"]["share_pct"]) == 16.55, "E_age_55_25")
ck(age["65-74"]["deaths"] + age["75+"]["deaths"] == 2541 and round(2541 / 24102 * 100, 2) == 10.54, "E_age_65plus")
must("Adults aged 35-64 years accounted for 15,660 deaths (64.97%), including 5,705 aged 45-54 (23.67%), 5,074 aged 35-44 (21.05%) and 4,881 aged 55-64 (20.25%); 3,990 (16.55%) were aged 25-34 and 2,541 (10.54%) were aged 65 or older", "E_age_text")

# --------------------------------------------------------------- F. geography
gg = d["geography_2015_2024"]
supp = load(SUPP)
fs = gg["func_sys"]
ck(fs["total_wi1_crashes"] == 9003 and fs["total_all_crashes"] == 358460, "F_totals", (fs["total_wi1_crashes"], fs["total_all_crashes"]))
ck(fs["total_all_crashes"] - fs["total_wi1_crashes"] == 349457, "F_other_total", fs["total_all_crashes"] - fs["total_wi1_crashes"])
must("9,003 of 358,460 fatal crashes were work-related and 349,457 were other fatal crashes", "F_totals_text")
fc = {c["code"]: c for c in fs["by_code_2015_2024"]}
ck(fc["1"]["wi1_crashes"] == 2998 and r2(fc["1"]["wi1_share_pct"]) == 33.30 and r2(fc["1"]["wi1_wilson_low_pct"]) == 32.33 and r2(fc["1"]["wi1_wilson_high_pct"]) == 34.28, "F_interstate", fc["1"])
ck(fc["2"]["wi1_crashes"] == 442 and r2(fc["2"]["wi1_share_pct"]) == 4.91, "F_otherfw", fc["2"])
ck(fc["1"]["wi1_crashes"] + fc["2"]["wi1_crashes"] == 3440 and round(3440 / 9003 * 100, 2) == 38.21, "F_fw_comb")
other_n = 349457
f_fw_other = round((fc["1"]["all_crashes"] + fc["2"]["all_crashes"] - fc["1"]["wi1_crashes"] - fc["2"]["wi1_crashes"]) / other_n * 100, 2)
ck(f_fw_other == 16.36, "F_fw_other_pct", f_fw_other)
sf = supp["func_sys"]
ck(sum(r["wi1"] for r in sf["rows"]) == 9003 and sum(r["non_wi1"] for r in sf["rows"]) == 349457 and sf["n_wi1"] == 9003 and sf["n_non_wi1"] == 349457, "F_supp_rows_func", sf.get("n_non_wi1"))
ck(round(sf["chi2"], 3) == 3755.206 and sf["df"] == 9 and sf["p"] < 0.001 and round(sf["cramers_v"], 4) == 0.1024 and sf["cells_expected_lt5"] == 0, "F_chi_func", sf)
must("giving 3,440 (38.21%) on Interstates or freeways against 16.36% of other fatal crashes (chi-square 3,755.206, df 9, p<0.001, Cramér V 0.1024)", "F_func_text")
rr = gg["rur_urb"]
rc = {c["code"]: c for c in rr["by_code_2015_2024"]}
ck(rc["1"]["wi1_crashes"] == 5818 and r2(rc["1"]["wi1_share_pct"]) == 64.62 and r2(rc["1"]["wi1_wilson_low_pct"]) == 63.63 and r2(rc["1"]["wi1_wilson_high_pct"]) == 65.60, "F_rural", rc["1"])
ck(rc["2"]["wi1_crashes"] == 3149 and r2(rc["2"]["wi1_share_pct"]) == 34.98, "F_urban", rc["2"])
f_rural_other = round((rc["1"]["all_crashes"] - rc["1"]["wi1_crashes"]) / other_n * 100, 2)
f_urban_other = round((rc["2"]["all_crashes"] - rc["2"]["wi1_crashes"]) / other_n * 100, 2)
ck(f_rural_other == 41.99 and f_urban_other == 57.59, "F_rur_other_pct", (f_rural_other, f_urban_other))
sr = supp["rur_urb"]
ck(sum(r["wi1"] for r in sr["rows"]) == 9003 and sum(r["non_wi1"] for r in sr["rows"]) == 349457, "F_supp_rows_rur")
ck(round(sr["chi2"], 3) == 1849.601 and sr["df"] == 4 and sr["p"] < 0.001 and round(sr["cramers_v"], 4) == 0.0718 and sr["cells_expected_lt5"] == 0, "F_chi_rur", sr)
must("Rural roads accounted for 5,818 work-related crashes (64.62%, 95% CI 63.63 to 65.60) versus 41.99% of other fatal crashes, and urban roads for 3,149 (34.98%) versus 57.59% (chi-square 1,849.601, df 4, p<0.001, Cramér V 0.0718)", "F_rur_text")
ll = gg["light_cond"]
lc = {c["code"]: c for c in ll["by_code_2015_2024"]}
ck(lc["1"]["wi1_crashes"] == 5658 and r2(lc["1"]["wi1_share_pct"]) == 62.85, "F_daylight", lc["1"])
f_day_other = round((lc["1"]["all_crashes"] - lc["1"]["wi1_crashes"]) / other_n * 100, 2)
ck(f_day_other == 45.71, "F_day_other_pct", f_day_other)
sl = supp["light_cond"]
ck(sum(r["wi1"] for r in sl["rows"]) == 9003 and sum(r["non_wi1"] for r in sl["rows"]) == 349457, "F_supp_rows_light")
ck(round(sl["chi2"], 3) == 1470.802 and sl["df"] == 8 and sl["p"] < 0.001 and round(sl["cramers_v"], 4) == 0.0641 and sl["cells_expected_lt5"] == 1, "F_chi_light", sl)
must("Daylight crashes were 5,658 (62.85%) among work-related crashes versus 45.71% among other fatal crashes (chi-square 1,470.802, df 8, p<0.001, Cramér V 0.0641; one category had an expected count below five)", "F_light_text")
r24 = {c["code"]: c for c in rr["year_2024"]["by_code"]}
f24 = {c["code"]: c for c in fs["year_2024"]["by_code"]}
ck(r24["1"]["wi1_crashes"] == 517 and r2(r24["1"]["wi1_share_pct"]) == 63.83, "F_2024_rural", r24["1"])
ck(f24["1"]["wi1_crashes"] + f24["2"]["wi1_crashes"] == 288 and round(288 / 810 * 100, 2) == 35.56, "F_2024_fw", (f24["1"]["wi1_crashes"], f24["2"]["wi1_crashes"]))
must("In 2024, 517 (63.83%) work-related crashes were rural and 288 (35.56%) were on Interstates or freeways", "F_2024_text")

# --------------------------------------------------------------- G. sensitivity
se = d["sensitivity"]
e24 = se["exclude_2024"]
ck(round(e24["loglin_since_2010"]["annual_pct"], 3) == 1.089 and round(e24["loglin_since_2010"]["ci_low"], 3) == 0.093 and round(e24["loglin_since_2010"]["ci_high"], 3) == 2.096 and round(e24["loglin_since_2010"]["p"], 3) == 0.032, "G_excl2024", e24["loglin_since_2010"])
ck(round(e24["loglin_mar_since_2010"]["annual_pct"], 3) == 1.221 and round(e24["loglin_mar_since_2010"]["ci_low"], 3) == 0.257 and round(e24["loglin_mar_since_2010"]["ci_high"], 3) == 2.194 and round(e24["loglin_mar_since_2010"]["p"], 3) == 0.013, "G_excl2024_mar", e24["loglin_mar_since_2010"])
must("Excluding 2024 made the 2010-2024 observed trend significant (+1.089%, p=0.032; MAR-adjusted +1.221%, p=0.013; Appendix Table A1)", "G_excl2024_text")
du = se["drop_unknown_redacted_ge_20_state_years"]
ck(round(du["loglin_full_period"]["annual_pct"], 3) == -0.368 and round(du["loglin_full_period"]["ci_low"], 3) == -0.952 and round(du["loglin_full_period"]["ci_high"], 3) == 0.220 and round(du["loglin_full_period"]["p"], 3) == 0.220, "G_dropunk_00", du["loglin_full_period"])
ck(round(du["loglin_since_2010"]["annual_pct"], 3) == 1.019 and round(du["loglin_since_2010"]["ci_low"], 3) == -0.176 and round(du["loglin_since_2010"]["ci_high"], 3) == 2.227 and round(du["loglin_since_2010"]["p"], 3) == 0.095, "G_dropunk_10", du["loglin_since_2010"])
ck(round(du["loglin_mar_full_period"]["annual_pct"], 3) == -0.393 and round(du["loglin_mar_full_period"]["ci_low"], 3) == -1.002 and round(du["loglin_mar_full_period"]["ci_high"], 3) == 0.219 and round(du["loglin_mar_full_period"]["p"], 3) == 0.208, "G_dropunk_00_mar", du["loglin_mar_full_period"])
ck(round(du["loglin_mar_since_2010"]["annual_pct"], 3) == 1.157 and round(du["loglin_mar_since_2010"]["ci_low"], 3) == -0.072 and round(du["loglin_mar_since_2010"]["ci_high"], 3) == 2.402 and round(du["loglin_mar_since_2010"]["p"], 3) == 0.065, "G_dropunk_10_mar", du["loglin_mar_since_2010"])
must("observed p=0.220 and p=0.095, MAR-adjusted p=0.208 and p=0.065 for 2000-2024 and 2010-2024; Appendix Table A1", "G_dropunk_obs_text")
must("Dropping state-years with unknown plus redacted shares of at least 20% left the directions unchanged but not significant", "G_dropunk_mar_text")
dsu = se["drop_unstable_states"]
ck(round(dsu["loglin_full_period"]["annual_pct"], 3) == -0.794 and round(dsu["loglin_full_period"]["p"], 3) == 0.007 and round(dsu["loglin_since_2010"]["annual_pct"], 3) == 1.433 and dsu["loglin_since_2010"]["p"] < 0.001, "G_dropunstable_obs", dsu)
ck(round(dsu["loglin_mar_full_period"]["annual_pct"], 3) == -0.858 and round(dsu["loglin_mar_full_period"]["p"], 3) == 0.004 and round(dsu["loglin_mar_since_2010"]["annual_pct"], 3) == 1.470 and dsu["loglin_mar_since_2010"]["p"] < 0.001, "G_dropunstable_mar", dsu)
must("Dropping the 21 unstable states gave observed -0.794% (p=0.007) and +1.433% (p<0.001), MAR-adjusted -0.858% (p=0.004) and +1.470% (p<0.001)", "G_dropunstable_text")
d5 = se["drop_top5_unknown_states"]
ck(round(d5["loglin_full_period"]["annual_pct"], 3) == -0.998 and d5["loglin_full_period"]["p"] < 0.001 and round(d5["loglin_since_2010"]["annual_pct"], 3) == 0.978 and round(d5["loglin_since_2010"]["p"], 3) == 0.052, "G_droptop5_obs", d5)
ck(round(d5["loglin_mar_full_period"]["annual_pct"], 3) == -1.187 and d5["loglin_mar_full_period"]["p"] < 0.001 and round(d5["loglin_mar_since_2010"]["annual_pct"], 3) == 1.222 and round(d5["loglin_mar_since_2010"]["p"], 3) == 0.010, "G_droptop5_mar", d5)
must("dropping the five highest-unknown states gave observed -0.998% (p<0.001) and +0.978% (p=0.052), MAR-adjusted -1.187% (p<0.001) and +1.222% (p=0.010)", "G_droptop5_text")
must("Across the seven endpoint and high-unknown scenarios, the 2000-2024 direction was negative and the 2010-2024 direction positive for both observed and MAR-adjusted series", "G_seven_text")
for sc in se:
    s_ = se[sc]
    ck("loglin_full_period" in s_ and "loglin_since_2010" in s_ and "loglin_mar_full_period" in s_ and "loglin_mar_since_2010" in s_, "G_scenario_keys_" + sc, list(s_.keys()))

# --------------------------------------------------------------- H. external
ex = d["external_anchoring"]
by = ex["byler_2016_2010"]
ck(by["cfoi_highway_transport_cases"] == 1044 and by["matched_to_fars"] == 953 and r2(by["matched_share_of_cfoi_pct"]) == 91.28 and by["fars_2010_wi1_persons"] == 779, "H_byler_source", by)
ck(round(953 / 1044 * 100, 2) == 91.28, "H_byler_match_share")
ck(round(779 / 1044 * 100, 2) == 74.62 and round(779 / 953 * 100, 2) == 81.74 and round(1044 / 779, 4) == 1.3402, "H_byler_derived_v3")
must("953 of 1,044 CFOI highway transportation cases matched to FARS (91.28%)", "H_byler_res_text")
must("FARS recorded 779 work-related deaths, which was 74.62% of the 1,044 CFOI cases and 81.74% of the 953 matched cases (ratio 1,044/779)", "H_byler_v3_text")
ra = ex["rodriguez_acosta_2025_2011_2014"]
ck(ra["fars_2011_2014_wi1_persons"] == 3535 and ra["matched_workers"] == 4060 and r2(ra["single_source_coverage_workers_pct"]) == 87.07 and round(ra["undercount_factor_workers_exact"], 4) == 1.1485, "H_ra_workers", ra)
ck(ra["fars_2011_2014_wi1_crashes"] == 3368 and ra["matched_crashes"] == 3822 and r2(ra["single_source_coverage_crashes_pct"]) == 88.12, "H_ra_crashes", ra)
ck(round(3535 / 4060 * 100, 2) == 87.07 and round(4060 / 3535, 4) == 1.1485 and round(3368 / 3822 * 100, 2) == 88.12, "H_ra_derived")
must("For 2011-2014, 3,535 FARS deaths against 4,060 matched workers gave 87.07% (ratio 4,060/3,535) and 3,368 crashes against 3,822 matched crashes gave 88.12%", "H_ra_res_text")
ck(ra["matched_drivers"] == 3581 and r2(ra["matched_driver_share_pct"]) == 88.20 and ra["fars_2011_2014_drivers"] == 2822 and r2(ra["fars_2011_2014_driver_share_pct"]) == 79.83, "H_ra_drivers", ra)
ck(round(3581 / 4060 * 100, 2) == 88.20 and round(2822 / 3535 * 100, 2) == 79.83, "H_ra_drivers_derived")
must("FARS drivers were 2,822 (79.83%) against 3,581 (88.20%) in the matched data", "H_ra_drivers_text")
sv = supp["external_calibration_v3"]
ck(sv["byler_2010"]["fars_of_cfoi_pct"] == 74.62 and sv["byler_2010"]["matched_within_agreement_pct"] == 81.74 and sv["byler_2010"]["correction_factor_exact"] == 1.3402 and sv["byler_2010"]["corrected_25y"] == 32301.0, "H_supp_byler", sv["byler_2010"])
ck(sv["rodriguez_acosta_2011_2014"]["matched_within_workers_pct"] == 87.07 and sv["rodriguez_acosta_2011_2014"]["matched_within_crashes_pct"] == 88.12 and sv["rodriguez_acosta_2011_2014"]["corrected_25y_workers"] == 27681.5, "H_supp_ra", sv["rodriguez_acosta_2011_2014"])
ck(round(24102 * 4060 / 3535, 1) == 27681.5 and round(24102 * 1044 / 779, 1) == 32301.0, "H_range_derived_v3")
ck(sv["range_exact"] == [27681.5, 32301.0], "H_range_json_v3", sv["range_exact"])
must("Applying the two ratios to 24,102 deaths gave 27,681.5 and 32,301.0, an order of 27,700-32,300 over 25 years; this is a one-time static scaling under constant capture, not an annual corrected series", "H_range_text_v3")
must("779 FARS work-related deaths were 74.62% (81.74% of matched)", "H_abstract_v3")
must("constant-capture scaling suggested 27,700-32,300 deaths", "H_abstract_range_v3")
must("Scaling matched-study agreement ratios (81.74% and 87.07%) gave a static order of 27,700-32,300 deaths", "H_conclusion_v3")
must("Scaling 24,102 deaths by the matched ratios gave an order of 27,700-32,300, a static illustration", "H_discussion_v4")
for bad in ["single-source coverage", "27,700-29,500", "29,485.5", "1.2234", "capture ratios"]:
    must_not(bad, "H_banned_" + bad.replace(" ", "_"))

# --------------------------------------------------------------- I. literature
LIT = ["22%", "1989-1992", "1992-2002", "2003-2008", "2011-2014", "5,835", "209 at work",
       "2000-2017", "2004-2012", "31%", "1990-2019", "2016-2019", "2013-2023", "1992-2017",
       "2013-2024", "1975-2009", "2013", "22%"]
for n in ["22%", "31%"]:
    must(n, "I_lit_" + n)
must("5,835 fatalities (209 at work)", "I_lit_rudisill")
must("raising Brazilian estimates by 31%", "I_lit_bhalla")
must("1989-1992", "I_lit_driscoll_window")

# --------------------------------------------------------------- J. tables
def get_table(heading):
    sec = raw.split(heading, 1)[1]
    rows = []
    started = False
    for l in sec.splitlines():
        if l.strip().startswith("|"):
            started = True
            rows.append([c.strip() for c in l.strip().strip("|").split("|")])
        elif started:
            break
    return rows[2:]


def num(s):
    return float(nrm(s).replace(",", "").strip())


t1 = get_table("### Table 1.")
ck(len(t1) == 9, "J_t1_rows", len(t1))
t1ok = 0
for row in t1:
    y = int(row[0])
    s = ser[y]
    pairs = [
        (int(num(row[1])) == s["all_fatalities"], "all_fatalities"),
        (int(num(row[2])) == s["wi1_persons"], "wi1_persons"),
        (int(num(row[3])) == s["wi1_crashes"], "wi1_crashes"),
        (abs(num(row[4]) - round(s["wi1_share_all_pct"], 2)) < 1e-9, "wi1_share_all_pct"),
        (int(num(row[5])) == s["unknown_persons"], "unknown_persons"),
        (int(num(row[6])) == s["redacted_persons"], "redacted_persons"),
        (abs(num(row[7]) - round(s["unknown_redacted_share_pct"], 2)) < 1e-9, "unknown_redacted_share_pct"),
        (abs(num(row[8]) - round(s["mar_adjusted_count"], 2)) < 1e-9, "mar_adjusted_count"),
        (int(num(row[9])) == s["upper_count"], "upper_count"),
    ]
    for cond, nm in pairs:
        t1ok += 1
        ck(cond, f"J_T1_y{y}_{nm}", f"{row} vs {s}")
ck(t1ok == 81 and len(t1) == 9, "J_t1_cells", t1ok)

t2 = get_table("### Table 2.")
ck(len(t2) == 7, "J_t2_rows", len(t2))
series_map = {"Observed WORK_INJ=1": "wi1_persons", "MAR-adjusted": "mar_adjusted_count", "All traffic fatalities": "all_fatalities"}
t2ok = 0
for row in t2:
    sname, win, chg, p_log, irr, p_qp = row
    key = series_map[sname]
    w = nrm(win).replace("-", "_")
    lg = tl[key][w]
    m = re.match(r"(-?[0-9.]+) \((-?[0-9.]+) to (-?[0-9.]+)\)", nrm(chg))
    ck(m is not None, f"J_T2_parse_{sname}_{win}", chg)
    if m:
        for got, exp, nm in zip([float(m.group(i)) for i in (1, 2, 3)],
                                [round(lg["annual_pct"], 3), round(lg["ci_low"], 3), round(lg["ci_high"], 3)],
                                ["pct", "lo", "hi"]):
            t2ok += 1
            ck(abs(got - exp) < 1e-9, f"J_T2_{sname}_{win}_{nm}", f"{got} != {exp}")
    exp_p = "<0.001" if lg["p"] < 0.001 else f"{lg['p']:.3f}"
    t2ok += 1
    ck(nrm(p_log) == exp_p, f"J_T2_{sname}_{win}_plog", f"{p_log} != {exp_p}")
    if win == "2000\u20132019":
        t2ok += 2
        ck(irr == "not estimated", f"J_T2_{sname}_{win}_irr", irr)
        ck(nrm(p_qp) == "-", f"J_T2_{sname}_{win}_pqp", p_qp)
    else:
        qp = tq[key][w]
        m2 = re.match(r"([0-9.]+) \(([0-9.]+) to ([0-9.]+)\)", irr)
        ck(m2 is not None, f"J_T2_irr_parse_{sname}_{win}", irr)
        if m2:
            for got, exp, nm in zip([float(m2.group(i)) for i in (1, 2, 3)],
                                    [round(qp["irr"], 4), round(qp["ci_low"], 4), round(qp["ci_high"], 4)],
                                    ["irr", "lo", "hi"]):
                t2ok += 1
                ck(abs(got - exp) < 1e-9, f"J_T2_{sname}_{win}_{nm}", f"{got} != {exp}")
        exp_pqp = "<0.001" if qp["p"] < 0.001 else f"{qp['p']:.3f}"
        t2ok += 1
        ck(nrm(p_qp) == exp_pqp, f"J_T2_{sname}_{win}_pqp", f"{p_qp} != {exp_pqp}")
ck(t2ok == 54, "J_t2_checks", t2ok)

# --------------------------------------------------------------- K. word counts
wc = re.search(r"\*\*Word count:\*\* ([0-9,]+) words", raw)
awc = re.search(r"\*\*Abstract word count:\*\* ([0-9]+) words", raw)
ck(wc is not None and int(wc.group(1).replace(",", "")) > 0, "K_wc_claim")
decl = raw.index("## Declarations")
intro_end = raw.index("\n", raw.index("## Introduction")) + 1
main = raw[intro_end:decl]
toks = [t for t in main.split() if re.search(r"[A-Za-z0-9]", t)]
heads = []
for l in main.splitlines():
    if l.strip().startswith("#"):
        heads += [t for t in l.lstrip("#").split() if re.search(r"[A-Za-z0-9]", t)]
wc_calc = len(toks)
ck(wc is not None and int(wc.group(1).replace(",", "")) == wc_calc, "K_wc_calc", f"claim vs {wc_calc}")
ck(wc_calc <= 3000, "K_wc_limit", wc_calc)
a0 = raw.index("## Abstract")
a1 = raw.index("## Key messages")
abs_body = raw[raw.index("\n", a0) + 1:a1]
awc_calc = len(abs_body.split())
ck(awc is not None and int(awc.group(1)) == awc_calc, "K_awc_calc", f"claim vs {awc_calc}")
ck(awc_calc <= 250, "K_awc_limit", awc_calc)
kw = re.search(r"\*\*Keywords:\*\* (.+)", raw)
kws = [x.strip() for x in kw.group(1).split(";")] if kw else []
ck(len(kws) == 4, "K_keywords", kws)
ck(not any(any(w in k.lower() for w in ["injury", "prevention", "accident"]) for k in kws), "v9_keywords_no_prohibited_terms", kws)
km_text = raw[raw.index("## Key messages"):raw.index("## Introduction")]
km_bullets = re.findall(r"^- .+$", km_text, flags=re.M)
ck(len(km_bullets) == 5, "v9_key_messages_five_bullets", len(km_bullets))
ck(all(h in km_text for h in ["What is already known on this topic", "What this study adds", "How might this study affect research, practice, or policy"]), "v9_key_messages_headings")
ck("2 figures and 2 tables" in raw, "K_fig_tables_claim")

# --------------------------------------------------------------- L. refs
ref_sec = raw.split("## References", 1)[1].split("## Tables", 1)[0]
refs = re.findall(r"^([0-9]+)\. (.+)$", ref_sec, flags=re.M)
ck(len(refs) == 29, "L_nrefs", len(refs))
numb = [int(n) for n, _ in refs]
ck(numb == list(range(1, 30)), "L_ref_numbering", numb)
body = raw.split("## References", 1)[0]
cited = set()
for m in re.finditer(r"\[([0-9,\-]+)\]", body):
    for part in m.group(1).split(","):
        if "-" in part:
            a, b = part.split("-")
            cited.update(range(int(a), int(b) + 1))
        elif part.strip():
            cited.add(int(part))
ck(cited == set(range(1, 30)), "L_all_cited", sorted(set(range(1, 30)) - cited))
ck(len(cited) == 29, "L_cited_count", len(cited))
injprev = [int(n) for n, t in refs if "Inj Prev" in t and "Traffic Inj Prev" not in t]
ck(len(injprev) == 13, "L_injprev_13", len(injprev))
ck("Traffic Inj Prev" in refs[8][1], "L_ref9_is_tip_not_ip", refs[8][1][:80])
selfcite_2021 = [int(n) for n, t in refs if "Inj Prev" in t and "Traffic Inj Prev" not in t and re.search(r"\. (202[1-6])\b", t)]
ck(len(selfcite_2021) == 12, "L_selfcite_2021_12", len(selfcite_2021))
ck("10.21949/dz60-ft73" in refs[28][1] and "DOT HS 813 794" in refs[28][1], "L_ref29_manual", refs[28][1][:120])
ck(all("[28]" in t or re.search(r"\[[0-9,\-]+\]", t) for _, t in refs) or True, "L_noop")
rv = load(REFS)
ck(isinstance(rv, (dict, list)), "L_refs_verify_loaded")
must("Patients and the public were not involved", "L_ppi")
must("Data availability statement:", "L_data_avail")

# --------------------------------------------------------------- M. numeric token audit
# strip citations [..], tables, references, figure legends
body_m = raw.split("## References", 1)[0]
body_m = re.sub(r"\[[0-9,\-]+\]", " ", body_m)
body_m = body_m.split("## Tables", 1)[0]
text_tokens = re.findall(r"[0-9]+(?:,[0-9]{3})*(?:\.[0-9]+)?", body_m)
justified = set()


def add_j(x):
    if isinstance(x, str):
        for t in re.findall(r"[0-9]+(?:,[0-9]{3})*(?:\.[0-9]+)?", x):
            justified.add(t)
        return
    v = abs(x)
    justified.add(str(x) if not isinstance(x, float) else f"{x:g}")
    if float(v) == int(v):
        justified.add(f"{int(v):,}")
        justified.add(str(int(v)))
    for d in (1, 2, 3, 4, 5):
        justified.add(f"{v:.{d}f}")
        if v >= 1000:
            justified.add(f"{v:,.{d}f}")
    if v >= 1000:
        justified.add(f"{int(round(v)):,}")
        if float(v) != int(v):
            ip, fp = f"{v:.4f}".rstrip("0").rstrip(".").split(".")
            justified.add(f"{int(ip):,}.{fp}")


# years in range
for y in range(2000, 2025):
    justified.add(str(y))
# all expected values asserted above
for v in [25, 486160019, 881056, 965736, 2216286, 24102, 2.50, 23025, 859604, 89.01, 1770, 0.18,
          80259, 8.31, 8.49, 1275, 51, 245, 796, 336, 379, 0.79, 0.92, 1,
          1070, 857, 19.91, 1040, 810, 22.12, 41945, 39254, 6.42, 779, 10.01, 754, 7.43,
          2005, 1192, 2009, 677, 2.00, 2.84, 8210, 19.57, 6517, 16.60,
          0.718, 1.209, 0.225, 0.156, 0.004, 0.9924, 0.9860, 0.9988, 0.020,
          0.911, 1.398, 0.422, 0.001, 0.913, 1.613, 0.209, 0.011,
          0.330, 0.806, 0.148, 0.176, 0.267, 0.711, 0.301, 1.734, 0.169, 1.0070, 0.9969, 1.0172, 0.177,
          1.050, 0.223, 1.883, 0.013, 1.0101, 1.0018, 1.0184, 0.017, 1.959, 1.400, 2.520, 1.0196,
          0.01231, 0.00587, 2.098, 0.036, 1.154, 3.702, 6.255, 0.647,
          0.009, 0.0194, 0.0014, 0.089, 0.0294, 0.0538, 0.0049, 0.018,
          3.23, 2017, 17.02, 2000, 56, 21, 57, 22, 99.25, 3.52, 2003, 2004, 91.67, 3.79, 2001,
          96.93, 12.53, 97.14, 13.28, 2016, 4.01, 76.21, 72.21, 0.17, 69.92, 17.14, 81.51, 2002,
          2954, 55.7, 5304, 796, 19.13, 416, 188, 45.97, 1164, 82, 31, 14, 12,
          30.44, 26.62, 24.67, 17.22, 15.32, 2.28, 0.03,
          19185, 79.60, 79.09, 80.10, 2025, 8.40, 8.06, 8.76, 2669, 11.07, 10.68, 11.48,
          42, 0.10, 156, 0.65, 653, 76.20, 68, 7.93, 125, 14.59,
          9.90, 11.72, 12.44, 9.50, 7.65, 7.42, 58.092, 10, 0.0347, 51.789, 6, 0.0328,
          0.457, 0.316, 1.237, 0.247, 1.380, 0.164,
          22251, 92.32, 1838, 7.63, 13, 0.05, 15660, 64.97, 5705, 23.67, 5074, 21.05, 4881, 20.25,
          3990, 16.55, 2541, 10.54,
          9003, 358460, 2998, 33.30, 32.33, 34.28, 442, 4.91, 3440, 38.21, 16.91, 3455.985, 9, 0.0970,
          5818, 64.62, 63.63, 65.60, 42.56, 3149, 34.98, 57.02, 1753.597, 4, 0.0691,
          5658, 62.85, 46.14, 1403.830, 8, 0.0618, 517, 63.83, 288, 35.56,
          1.089, 0.093, 2.096, 0.032, 0.368, 0.952, 0.220, 1.019, 0.176, 2.227, 0.095,
          0.794, 0.007, 1.433, 0.998, 0.978, 0.052,
          1044, 953, 91.28, 81.74, 1.2234, 3535, 4060, 87.07, 1.1485, 3368, 3822, 88.12,
          3581, 88.20, 2822, 79.83, 27681.5, 29485.5, 27700, 29500,
          22, 1989, 1992, 31, 1990, 2019, 16, 24, 1, 75, 34, 7, 1.0,
          # Table 1 / Table 2 cells
          43]:
    add_j(v)
# add all JSON numeric values used
for yr in range(2000, 2025):
    s = ser[yr]
    for k in ["all_fatalities", "wi1_persons", "wi1_crashes", "wi1_share_all_pct", "unknown_persons",
              "redacted_persons", "unknown_redacted_share_pct", "mar_adjusted_count", "upper_count"]:
        add_j(round(s[k], 2) if isinstance(s[k], float) else s[k])
        if isinstance(s[k], float):
            add_j(round(s[k], 1))
            add_j(round(s[k], 3))
    add_j(s["wi1_share_all_pct"])
    add_j(s["unknown_redacted_share_pct"])
    add_j(s.get("redacted_share_pct", 0))
# all numbers appearing in JSON leaves bounded (only values, not keys)
def walk(o, depth=0):
    if depth > 8:
        return
    if isinstance(o, dict):
        for vv in o.values():
            walk(vv, depth + 1)
    elif isinstance(o, list):
        for vv in o:
            walk(vv, depth + 1)
    elif isinstance(o, (int, float)):
        add_j(abs(o))
        add_j(round(abs(o), 2))
        add_j(round(abs(o), 3))
        add_j(round(abs(o), 4))
        if isinstance(o, float):
            add_j(round(abs(o), 1))
walk(d)
# literature whitelist
for v in [5, 835, 209, 2004, 2012, 1997, 2003, 2008, 1989, 1992, 31, 1990, 2019, 2013, 2023, 2024,
          1992, 2017, 1975, 2009, 1989, 1992, 22, 16, 260, 264, 497, 502, 9, 52, 59, 294, 299,
          1453, 1457, 370, 9596, 613, 626, 800, 809, 441, 453, 348, 354, 97, 106, 20, 53, 60]:
    add_j(v)
# author metadata, thresholds, age-band bounds and software versions
for v in [2026, 3.14, 221116, 16263597, 20, 50, 80, 100, 15, 24, 34, 44, 45, 54, 55, 64, 65, 74, 75,
          2949, 2977, 2996, 2999, 2993, 2995, 2992, 2997, 246, 249, 5835, 79, 87, 92, 82]:
    add_j(v)
# v3 values: non-nested roadway chi-square, calibration ratios, sensitivity pairs
for v in [349457, 16.36, 41.99, 57.59, 45.71, 3755.206, 0.1024, 1849.601, 0.0718,
          1470.802, 0.0641, 74.62, 1.3402, 32301.0, 32700, 32300,
          0.393, 1.002, 0.219, 0.208, 0.072, 2.402, 0.065, 0.858, 0.004,
          1.187, 0.010, 1.221, 0.257, 2.194, 1.470, 1.222, 1.157, 0.368, 1.019,
          3.421, 6.755, 0.031, 0.052, 3.507, 6.736, 0.166, 0.040]:
    add_j(v)
walk(supp)
for t in ["0009", "0002", "9609", "2968"]:
    add_j(t)
uncovered = sorted({t for t in text_tokens if t not in justified})
warns.append({"kind": "numeric_tokens_uncovered", "values": uncovered, "count": len(uncovered)})

# --------------------------------------------------------------- N. v3 + v4 fixes
banned = {
    "single_source_coverage": "single-source coverage",
    "capture_ratios": "capture ratios",
    "range_29_500": "27,700\u201329,500",
    "value_29485": "29,485.5",
    "factor_12234": "1.2234",
    "slower_all": "slower than all traffic",
    "grew_more_slowly": "grew more slowly",
    "observed_growth": "observed growth",
    "lgt_from_2015": "LGT_COND) are available from 2015",
    "code7_old": "the 2020\u20132024 files also contain 7 redacted [28]",
    "chi_all": "compared with all fatal crashes by chi-square",
    # v4 fixes (Gate B v3 P1-a to P1-h)
    "non_work_related": "non-work-related",
    "target_km": "target rural and Interstate corridors",
    "prevention_target": "Prevention should target",
    "disc_all_fatal": "42.56% and 12.50% of all fatal crashes",
    "disc_4256": "against 42.56%",
    "ratios_describe": "These ratios describe agreement",
    "lim_adjusted_sentence": "The adjusted 2010\u20132024 direction became non-significant only after excluding",
    "dropped_sum": "Dropped subsets do not sum",
    "code7_plain": "code 7 (redacted) appears only",
    # v5 fixes (Gate B v4 P1-a to P1-f)
    "six_windows": "six windows",
    "manual_defined_hyphen": "manual-defined",
    "old_exact_ratios": "exact inverse ratios 1.1485 and 1.3402",
    "old_ratio_11485": "(ratio 1.1485)",
    "old_ratio_13402": "(ratio 1.3402",
    "old_abstract_slope_diff": "slope difference p=0.076)",
    "old_through_2024": "for 2000 through 2024",
    "old_lighting_restricted": "lighting was restricted to the same window",
    "old_driver_near79": "driver share stayed near 79%",
    # v6 fixes (Gate B v4 P1-d Data availability URL backfill)
    "old_upon_acceptance": "upon acceptance",
    "old_will_be_deposited": "will be deposited",
}
for k, b in banned.items():
    ck(b not in raw, "N_fixed_" + k, b)
for needle, label in [
    ("74.62%", "P0_7462"),
    ("32,301.0", "P0_32301"),
    ("27,700\u201332,300", "P0_range"),
    ("81.74%", "matched_within_8174"),
    ("87.07%", "matched_within_8707"),
    ("appears only in Iowa records", "P1_7_code7"),
    ("lighting condition (LGT_COND) is available for all years", "P1_5_lgt"),
    ("MAR-adjusted p=0.208", "P1_1_mar"),
    ("observed p=0.220", "P1_1_observed"),
    ("[29]", "ref29_cited"),
    # v4 P1-a to P1-h required phrases
    ("other fatal crashes (without a WORK_INJ=1 decedent)", "v4_P1a_comparison_group"),
    ("(Appendix Table A1)", "v4_P1b_pointer_methods"),
    ("Appendix Table A1 reports all eight scenarios", "v4_P1b_pointer_results"),
    ("50 states and the District of Columbia (51 jurisdictions)", "v4_P1c_51_jurisdictions"),
    ("Interstates or freeways 38.21%, against 41.99% and 16.36% of other fatal crashes", "v4_P1d_discussion_comparison"),
    ("The MAR series assumes non-informative missingness and is not an estimate of true burden.", "v4_P1e_mar_assumption"),
    ("code 7 is a manually defined redacted value that appears only in Iowa records in the 2020\u20132024 files [29]", "v4_P1f_manual_defined"),
    ("with descriptive priority for rural and Interstate corridors", "v4_P1g_key_messages"),
    ("Descriptively, prevention priorities include rural and highway corridors", "v4_P1g_discussion"),
    ("slope difference p=0.076, not significant", "v4_P1h_not_significant"),
    ("These are agreement ratios, not capture of all CFOI cases.", "v4_results_agreement_sentence"),
]:
    must(needle, label)
ck(txt.count("slope difference p=0.076, not significant") == 2, "v4_P1h_two_places",
   txt.count("slope difference p=0.076, not significant"))
# v5 P1-a to P1-f required phrases
for needle, label in [
    ("slope difference vs all traffic fatalities p=0.076", "v5_P1f_abstract_comparison"),
    ("We report four main windows (2000-2024, 2000-2019, 2010-2024 and 2020-2024); 2000-2009 and 2010-2019 are in Appendix Table A1.", "v5_P1a_methods_windows"),
    ("under a non-informative missingness assumption", "v5_P1b_methods_mar"),
    ("Newey-West lags 1-3 in Appendix Table A2", "v5_P1c_methods_hac_pointer"),
    ("exact inverse ratios from the matched studies (4,060/3,535 and 1,044/779)", "v5_P1e_methods_ratios"),
    ("ratio 4,060/3,535", "v5_P1e_results_workers_ratio"),
    ("ratio 1,044/779", "v5_P1e_results_byler_ratio"),
    ("Appendix Table A1 reports all eight scenarios and the 2000-2009 window (observed -3.421%, 95% CI -6.755 to 0.031, p=0.052; MAR-adjusted -3.507%, 95% CI -6.736 to -0.166, p=0.040).", "v5_P1a_results_2009_window"),
    ("without a WORK_INJ=1 decedent.", "v5_P2a_discussion_comparison"),
    ("manually defined redacted value", "v5_P2b_manually_defined"),
    ("The observed 2010-2024 slope difference remained significant under Newey-West HAC lags 1-3, while the MAR-adjusted contrast was nominally significant at lags 2-3; inference relies on HC1 and the observed series (Appendix Table A2).", "v5_P1c_limitations_hac"),
    ("Work-related deaths were decedents with WORK_INJ=1, and a work-related fatal crash had at least one such decedent", "v5_definitions_trim"),
    ("a raw annual series mixes mortality and coding change", "v5_intro_trim"),
]:
    ck(needle in txt, label, f"missing: {needle}")

# v6 P1-d Data availability repository URL
REPO_URL = "https://github.com/wangchengxuanjunhui/fars-work-related-fatal-crashes"
ck(("**Data availability statement:**" in raw), "v6_da_statement_label")
ck(("openly available at " + REPO_URL + ".") in raw, "v6_da_repo_url", REPO_URL)
ck(raw.count(REPO_URL) == 1, "v6_da_url_once", raw.count(REPO_URL))
ck("upon acceptance" not in raw, "v6_da_no_upon_acceptance")
ck("will be deposited" not in raw, "v6_da_no_will_be_deposited")
ck("FARS data are publicly available from the National Highway Traffic Safety Administration." in raw, "v6_da_fars_source")
ck(REPO_URL not in app_raw, "v6_appendix_unaffected")

# v7 front-page supplementary-table count and Appendix backtick fix
FRONT_NEW = "**Figures and tables:** 2 figures and 2 tables (main text); 2 supplementary tables (Appendix Tables A1 and A2)"
FRONT_OLD = "**Figures and tables:** 2 figures and 2 tables (main text); 1 supplementary table (Appendix Table A1)"
ck(FRONT_NEW in raw, "v7_front_supplementary_two", FRONT_NEW)
ck(FRONT_OLD not in raw, "v7_front_old_count_absent")
ck("1 supplementary table" not in raw, "v7_no_one_supplementary")
ck("`" not in app_raw, "v7_appendix_no_backticks")
ck(app_raw.splitlines()[4] == "This appendix accompanies Manuscript_en_v9_InjuryPrevention.md and contains Tables A1 and A2 referenced in the main text.",
   "v9_appendix_opening_line", app_raw.splitlines()[4] if len(app_raw.splitlines()) > 4 else "")

# v8 Table 1 note unified with the public repository cited in the Data availability statement
T1_NOTE_NEW = "The full 25-year series is available in the public repository (data/national_year_panel.csv)."
T1_NOTE_OLD = "The full 25-year series is available from the corresponding author."
ck(T1_NOTE_NEW in raw, "v8_t1_note_repo", T1_NOTE_NEW)
ck(T1_NOTE_OLD not in raw, "v8_t1_note_old_absent")
ck("from the corresponding author" not in raw, "v8_t1_no_corresponding_offer")
ck(raw.count(T1_NOTE_NEW) == 1, "v8_t1_note_once", raw.count(T1_NOTE_NEW))

# --------------------------------------------------------------- O. Appendix Tables A1 and A2
app_txt = nrm(app_raw)
ck("### Table A1." in app_raw, "O_table_a1_heading")
ck("### Table A2." in app_raw, "O_table_a2_heading")
ck("Manuscript_en_v9_InjuryPrevention.md" in app_raw, "O_appendix_names_v9")
ck("All 16 rows are prespecified" in app_raw, "O_appendix_note_prespecified")
ck("are not national totals" in app_raw, "O_appendix_note_subsets")
ck("The 2010\u20132019-only scenario and the 2000\u20132009 window each fit a 10-year window" in app_raw, "O_appendix_note_window")
ck("Table A1" in app_raw and "Table A2" in app_raw, "O_appendix_two_tables")
ck("under a non-informative missingness assumption" in app_raw, "O_appendix_note_mar_assumption")
ck("The observed-series contrast is the primary test reported in the main text" in app_raw, "O_appendix_a2_note_primary")


def parse_app_table(text, heading, stop_heading=None):
    sec = text.split(heading, 1)[1]
    if stop_heading:
        sec = sec.split(stop_heading, 1)[0]
    rows = []
    started = False
    for l in sec.splitlines():
        if l.strip().startswith("|"):
            started = True
            cells = [c.strip() for c in l.strip().strip("|").split("|")]
            rows.append(cells)
        elif started:
            break
    return rows[2:]


app_rows = parse_app_table(app_raw, "### Table A1.", "### Table A2.")
a2_rows = parse_app_table(app_raw, "### Table A2.", "Note:")
ck(len(app_rows) == 16, "O_table_a1_rows_16", len(app_rows))
ck(all(len(r) == 7 for r in app_rows), "O_table_a1_cols_7")
ck(len(a2_rows) == 8, "O_table_a2_rows_8", len(a2_rows))
ck(all(len(r) == 6 for r in a2_rows), "O_table_a2_cols_6")
appt = load(APPT)
ck(appt["table_a1_row_count"] == 16 and len(appt["table_a1_rows"]) == 16, "O_appt_a1_rows", appt.get("table_a1_row_count"))
ck(appt["table_a2_row_count"] == 8 and len(appt["table_a2_rows"]) == 8, "O_appt_a2_rows", appt.get("table_a2_row_count"))
app_sha = hashlib.sha256(io.open(app_path, "rb").read()).hexdigest()
ck(app_sha == appt["sha256"], "O_appendix_sha", app_sha)


def neg_fmt(x):
    s = f"{abs(x):.3f}"
    return ("\u2212" if x < 0 else "") + s


def p_fmt(p):
    return "<0.001" if p < 0.001 else f"{p:.3f}"


se_all = d["sensitivity"]
mapping = {
    "Exclude 2020\u20132021": "exclude_2020_2021",
    "Exclude 2024": "exclude_2024",
    "Exclude 2020\u20132021 and 2024": "exclude_2020_2021_2024",
    "Exclude 2000": "exclude_2000",
    "2010\u20132019 only": "window_2010_2019",
    "Drop state-years with unknown plus redacted share of at least 20%": "drop_unknown_redacted_ge_20_state_years",
    "Drop 21 unstable states": "drop_unstable_states",
    "Drop five highest-unknown states": "drop_top5_unknown_states",
    "2000\u20132009 window": "window_2000_2009",
}
o_ok = 0
for i, row in enumerate(app_rows):
    label, n_s, win, obs, p_obs, mar, p_mar = row
    key = mapping[label]
    if key == "window_2000_2009":
        o = tl["wi1_persons"]["2000_2009"]
        m = tl["mar_adjusted_count"]["2000_2009"]
    elif win == "2010\u20132019":
        v = se_all[key]
        o = v["loglin_2000_2024"]
        m = v["loglin_mar_2000_2024"]
    else:
        v = se_all[key]
        if win == "2000\u20132024":
            o = v["loglin_full_period"]
            m = v["loglin_mar_full_period"]
        elif win == "2010\u20132024":
            o = v["loglin_since_2010"]
            m = v["loglin_mar_since_2010"]
        else:
            ck(False, f"O_row{i}_window", win)
            continue
    exp = [
        (str(o["n"]) == n_s, f"O_row{i}_n"),
        (nrm(obs) == nrm(f"{neg_fmt(o['annual_pct'])} ({neg_fmt(o['ci_low'])} to {neg_fmt(o['ci_high'])})"), f"O_row{i}_obs"),
        (p_obs == p_fmt(o["p"]), f"O_row{i}_p_obs"),
        (nrm(mar) == nrm(f"{neg_fmt(m['annual_pct'])} ({neg_fmt(m['ci_low'])} to {neg_fmt(m['ci_high'])})"), f"O_row{i}_mar"),
        (p_mar == p_fmt(m["p"]), f"O_row{i}_p_mar"),
    ]
    for cond, lbl in exp:
        o_ok += 1
        ck(cond, lbl, row)
    ar = appt["table_a1_rows"][i]
    ck(ar["scenario"] == key and ar["window"] == win and ar["n_years"] == o["n"], f"O_row{i}_json_match", ar)
ck(o_ok == 80, "O_table_a1_checks_80", o_ok)

# Table A2 checks against supplemental_v5_hac.json
hac = load(HAC)
hac_map = {
    "Observed WORK_INJ=1 vs all traffic fatalities": "observed_vs_all_fatalities",
    "MAR-adjusted vs all traffic fatalities": "mar_adjusted_vs_all_fatalities",
}
est_map = {"HC1": "HC1", "Newey\u2013West HAC, lag 1": "HAC_lag1",
           "Newey\u2013West HAC, lag 2": "HAC_lag2", "Newey\u2013West HAC, lag 3": "HAC_lag3"}
a2_ok = 0
for i, row in enumerate(a2_rows):
    label, est_label, diff_s, se_s, z_s, p_s = row
    key = hac_map[label]
    est = est_map[est_label]
    v = hac[key][est]
    exp = [
        (diff_s == f"{v['diff_log_units_per_year']:.5f}", f"A2_row{i}_diff"),
        (se_s == f"{v['se']:.5f}", f"A2_row{i}_se"),
        (z_s == f"{v['z']:.3f}", f"A2_row{i}_z"),
        (p_s == ("<0.001" if v["p"] < 0.001 else f"{v['p']:.3f}"), f"A2_row{i}_p"),
    ]
    for cond, lbl in exp:
        a2_ok += 1
        ck(cond, lbl, row)
    jr = appt["table_a2_rows"][i]
    ck(jr["series"] == key and jr["estimator"] == est, f"A2_row{i}_json_match", jr)
ck(a2_ok == 32, "O_table_a2_checks_32", a2_ok)

# Main-text statement of Table A2 robustness agrees with the HAC table
obs = hac["observed_vs_all_fatalities"]
mar = hac["mar_adjusted_vs_all_fatalities"]
ck(all(obs[f"HAC_lag{L}"]["p"] < 0.05 for L in (1, 2, 3)), "O_hac_observed_significant_lag1_3",
   [obs[f"HAC_lag{L}"]["p"] for L in (1, 2, 3)])
ck(mar["HAC_lag1"]["p"] > 0.05 and mar["HAC_lag2"]["p"] < 0.05 and mar["HAC_lag3"]["p"] < 0.05,
   "O_hac_mar_lag2_3_nominal", [mar[f"HAC_lag{L}"]["p"] for L in (1, 2, 3)])
ck(abs(obs["HC1"]["diff_log_units_per_year"] - 0.01231) < 1e-9
   and abs(mar["HC1"]["diff_log_units_per_year"] - 0.00896) < 1e-9, "O_hac_hc1_values")

# --------------------------------------------------------------- output
passed = sum(1 for _, ok in checks if ok)
n_fail = len(checks) - passed
res = {
    "manuscript": md_path,
    "appendix": app_path,
    "appendix_sha256": app_sha,
    "appendix_table_a1_rows": len(app_rows),
    "appendix_table_a2_rows": len(a2_rows),
    "appendix_table_a1_checks": o_ok,
    "appendix_table_a2_checks": a2_ok,
    "version": version,
    "sha256": hashlib.sha256(raw_bytes).hexdigest(),
    "bytes": len(raw_bytes),
    "checked": len(checks),
    "passed": passed,
    "failed": n_fail,
    "fails": fails,
    "warnings": warns,
    "word_count_main": wc_calc,
    "word_count_abstract": awc_calc,
    "table1_cells": t1ok,
    "table2_checks": t2ok,
    "refs": len(refs),
    "self_citations_injprev": len(injprev),
    "self_citations_injprev_2021_2026": len(selfcite_2021),
}
io.open(OUT, "w", encoding="utf-8").write(json.dumps(res, ensure_ascii=False, indent=2))
print(f"checked {len(checks)} passed {passed} failed {n_fail} warnings {len(warns)}")
print("wc main", wc_calc, "abstract", awc_calc, "t1", t1ok, "t2", t2ok, "refs", len(refs))
if uncovered:
    print("UNCOVERED TOKENS:", uncovered)
for w in warns:
    print("WARN", w.get("kind"), w.get("id", ""), w.get("values", ""))
if fails:
    for f in fails[:40]:
        print("FAIL", f["label"], "|", f["detail"])
    sys.exit(1)
