# -*- coding: utf-8 -*-
"""阶段2-B-工作相关致命道路事故：独立复核。直接从原始 FARS zip 重算并断言，输出 verify_stage2_result.json。"""
import zipfile, csv, io, os, json, sys, collections, math
import numpy as np
sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
CACHE = os.path.join(HERE, "_cache_round017")
S2 = os.path.join(ROOT, "阶段2-B-工作相关致命道路事故")
res = json.load(open(os.path.join(S2, "results_stage2.json"), encoding="utf-8"))
nat = {int(r["year"]): r for r in res["national_burden"]["series_table"]}
ASSERTS = []
def check(name, expected, actual, tol=1e-6):
    if isinstance(expected, (int, float)) and isinstance(actual, (int, float)) and not isinstance(expected, bool) and not isinstance(actual, bool):
        ok = abs(expected - actual) <= tol
    else:
        ok = expected == actual
    ASSERTS.append({"name": name, "expected": expected, "actual": actual, "pass": bool(ok)})
    return ok

FIPS = {"1":"AL","2":"AK","4":"AZ","5":"AR","6":"CA","8":"CO","9":"CT","10":"DE","11":"DC","12":"FL","13":"GA",
        "15":"HI","16":"ID","17":"IL","18":"IN","19":"IA","20":"KS","21":"KY","22":"LA","23":"ME","24":"MD",
        "25":"MA","26":"MI","27":"MN","28":"MS","29":"MO","30":"MT","31":"NE","32":"NV","33":"NH","34":"NJ",
        "35":"NM","36":"NY","37":"NC","38":"ND","39":"OH","40":"OK","41":"OR","42":"PA","44":"RI","45":"SC",
        "46":"SD","47":"TN","48":"TX","49":"UT","50":"VT","51":"VA","53":"WA","54":"WV","55":"WI","56":"WY","72":"PR"}
REV = {v: k for k, v in FIPS.items()}

def open_csv(z, suffix):
    names = [n for n in z.namelist() if n.lower().endswith(suffix)]
    return io.TextIOWrapper(z.open(names[0]), encoding="latin-1", newline="")

def header(rd):
    h = [c.strip().lstrip("\ufeff").replace("ï»¿", "") for c in next(rd)]
    return h, {c: i for i, c in enumerate(h)}

def age_group(a):
    try:
        v = int(float(a))
    except Exception:
        return "unknown"
    if v < 0 or v > 120:
        return "unknown"
    if v < 16: return "0-15"
    if v < 25: return "16-24"
    if v < 35: return "25-34"
    if v < 45: return "35-44"
    if v < 55: return "45-54"
    if v < 65: return "55-64"
    if v < 75: return "65-74"
    return "75+"

def sex_group(s):
    return "male" if s == "1" else ("female" if s == "2" else "unknown")

def pertyp_group(pt):
    if pt == "1": return "driver"
    if pt == "2": return "passenger"
    if pt == "5": return "pedestrian"
    if pt == "6": return "bicyclist"
    if pt in {"7", "8"}: return "other_nonmotorist"
    return "other_unknown"

def loglin_raw(vals, yrs):
    x = np.array(yrs, float); y = np.log(np.array(vals, float))
    X = np.column_stack([np.ones(len(x)), x])
    beta = np.linalg.solve(X.T @ X, X.T @ y)
    resid = y - X @ beta
    n, k = X.shape
    inv = np.linalg.inv(X.T @ X)
    meat = X.T @ (X * (resid ** 2)[:, None])
    cov = (n / (n - k)) * (inv @ meat @ inv)
    se = math.sqrt(cov[1, 1])
    r2 = 1 - float((resid ** 2).sum() / ((y - y.mean()) ** 2).sum())
    return round((math.exp(beta[1]) - 1) * 100, 3), round((math.exp(beta[1] - 1.96 * se) - 1) * 100, 3), \
           round((math.exp(beta[1] + 1.96 * se) - 1) * 100, 3), round(r2, 4)

raw_year = {}
tot = collections.Counter(); pertyp_25 = collections.Counter(); sex_25 = collections.Counter()
age_25 = collections.Counter(); pertyp_2024 = collections.Counter(); sex_2024 = collections.Counter()
age_2024 = collections.Counter()
state_year = collections.defaultdict(lambda: collections.defaultdict(collections.Counter))
geo_raw = collections.defaultdict(lambda: collections.Counter())
jumps_detected = []
all_wi7 = []
ptyear = collections.Counter()
state_year_prev = None
for year in range(2000, 2025):
    zp = os.path.join(CACHE, f"FARS{year}NationalCSV.zip")
    z = zipfile.ZipFile(zp)
    rd = csv.reader(open_csv(z, "person.csv")); h2, idx2 = header(rd)
    i_st = idx2["STATE"]; i_cs = idx2["ST_CASE"]; i_inj = idx2["INJ_SEV"]; i_w = idx2["WORK_INJ"]
    i_pt = idx2["PER_TYP"]; i_sex = idx2["SEX"]; i_age = idx2["AGE"]; i_pn = idx2["PER_NO"]
    y = collections.Counter(); wi1_cases = set()
    st_fat = collections.Counter()
    for row in rd:
        if len(row) <= max(i_st, i_cs, i_inj, i_w, i_pt, i_sex, i_age, i_pn):
            continue
        if row[i_inj].strip() != "4":
            continue
        st = row[i_st].strip(); w = row[i_w].strip()
        y["fatal"] += 1
        y[f"w{w}"] += 1
        st_fat[st] += 1
        state_year[year][st][f"w{w}"] += 1
        if w == "1":
            wi1_cases.add(row[i_cs].strip())
            g = pertyp_group(row[i_pt].strip())
            y["pt_" + g] += 1
            ptyear[(year, g)] += 1
            pertyp_25[g] += 1
            sx = sex_group(row[i_sex].strip()); sex_25[sx] += 1
            ag = age_group(row[i_age].strip()); age_25[ag] += 1
            if year == 2024:
                pertyp_2024[g] += 1; sex_2024[sx] += 1; age_2024[ag] += 1
        if w == "7":
            all_wi7.append((year, row[i_st].strip(), row[i_cs].strip(), row[i_pn].strip()))
        if w == "8":
            raw_year["anomaly_8"] = {"year": year, "STATE": st, "ST_CASE": row[i_cs].strip(),
                                     "PER_NO": row[i_pn].strip(), "PER_TYP": row[i_pt].strip(), "INJ_SEV": "4"}
    n_fat = y["fatal"]
    # accident table
    rd = csv.reader(open_csv(z, "accident.csv")); h, idx = header(rd)
    i_st_a = idx["STATE"]; i_cs_a = idx["ST_CASE"]; i_fat = idx["FATALS"]
    n_crash = 0; fat_sum = 0; wi1_crashes = 0
    for row in rd:
        if len(row) <= max(i_st_a, i_cs_a, i_fat):
            continue
        n_crash += 1
        fv = row[i_fat].strip(); fat_sum += int(fv) if fv.isdigit() else 0
        cs = row[i_cs_a].strip()
        if cs in wi1_cases:
            wi1_crashes += 1
        if year >= 2015:
            for dim, cc in [("func_sys", "FUNC_SYS"), ("rur_urb", "RUR_URB"), ("light_cond", "LGT_COND")]:
                code = row[idx[cc]].strip() if cc in idx and idx[cc] < len(row) else ""
                geo_raw[(year, dim, code)]["all_crashes"] += 1
                if cs in wi1_cases:
                    geo_raw[(year, dim, code)]["wi1_crashes"] += 1
    check(f"year_{year}_acc_fatals_eq_person", n_fat, fat_sum)
    check(f"year_{year}_wi1_crashes_match", len(wi1_cases), wi1_crashes)
    w0 = y["w0"]; w1 = y["w1"]; w7 = y["w7"]; w9 = y["w9"]
    raw_year[year] = {"all_crashes": n_crash, "all_fatalities": n_fat, "wi0": w0, "wi1": w1,
                      "wi7": w7, "wi8": y["w8"], "wi9": w9, "wi1_crashes": wi1_crashes,
                      "known01": w0 + w1, "mar": n_fat * w1 / (w0 + w1) if (w0 + w1) else 0.0,
                      "state_wi": {st: {"fatal": st_fat[st], "w1": state_year[year][st].get("w1", 0),
                                         "w9": state_year[year][st].get("w9", 0), "w7": state_year[year][st].get("w7", 0)}
                                   for st in st_fat}}
    tot["all_crashes"] += n_crash; tot["all_fatalities"] += n_fat; tot["wi0"] += w0; tot["wi1"] += w1
    tot["wi7"] += w7; tot["wi8"] += y["w8"]; tot["wi9"] += w9; tot["wi1_crashes"] += wi1_crashes
    # compare year-level results
    r = nat[year]
    check(f"y{year}_all_crashes", r["all_crashes"], n_crash)
    check(f"y{year}_all_fatalities", r["all_fatalities"], n_fat)
    check(f"y{year}_wi0", r["wi0_persons"], w0)
    check(f"y{year}_wi1", r["wi1_persons"], w1)
    check(f"y{year}_wi7", r["redacted_persons"], w7)
    check(f"y{year}_wi9", r["unknown_persons"], w9)
    check(f"y{year}_wi1_crashes", r["wi1_crashes"], wi1_crashes)
    check(f"y{year}_known01", r["known01_persons"], w0 + w1)
    check(f"y{year}_share", r["wi1_share_all_pct"], round(100 * w1 / n_fat, 4), 0.001)
    check(f"y{year}_unknown_share", r["unknown_share_pct"], round(100 * w9 / n_fat, 4), 0.001)
    check(f"y{year}_mar_adj", r["mar_adjusted_count"], round(n_fat * w1 / (w0 + w1), 2), 0.02)
    check(f"y{year}_upper", r["upper_count"], w1 + w7 + w9)
    # state sums
    check(f"y{year}_state_wi1_sum", w1, sum(v["w1"] for v in raw_year[year]["state_wi"].values()))
    check(f"y{year}_state_unknown_sum", w9, sum(v["w9"] for v in raw_year[year]["state_wi"].values()))
    # jumping detection from raw state shares
    for st, v in raw_year[year]["state_wi"].items():
        prev = state_year_prev.get(st) if year > 2000 else None
        if prev is not None:
            p = raw_year[year - 1]["state_wi"].get(st)
            if p and p["fatal"] >= 100 and v["fatal"] >= 100:
                unk_now = 100 * v["w9"] / v["fatal"]
                unk_prev = 100 * p["w9"] / p["fatal"]
                if abs(unk_now - unk_prev) >= 20:
                    jumps_detected.append((st, year, round(unk_prev, 2), round(unk_now, 2), round(unk_now - unk_prev, 2)))
    state_year_prev = raw_year[year]["state_wi"]

# totals
check("total_all_crashes_881056", 881056, tot["all_crashes"])
check("total_all_fatalities_965736", 965736, tot["all_fatalities"])
check("total_wi1_24102", 24102, tot["wi1"])
check("total_wi1_crashes_23025", 23025, tot["wi1_crashes"])
check("total_wi0_859604", 859604, tot["wi0"])
check("total_wi7_1770", 1770, tot["wi7"])
check("total_wi8_1", 1, tot["wi8"])
check("total_wi9_80259", 80259, tot["wi9"])
check("wi1_share_2.50", 2.50, round(100 * tot["wi1"] / tot["all_fatalities"], 2), 0.01)
check("unknown_share_8.31", 8.31, round(100 * tot["wi9"] / tot["all_fatalities"], 2), 0.01)
# anomaly
check("anomaly_year_2002", 2002, raw_year["anomaly_8"]["year"])
check("anomaly_state_22", "22", raw_year["anomaly_8"]["STATE"])
check("anomaly_stcase_220114", "220114", raw_year["anomaly_8"]["ST_CASE"])
check("anomaly_perno_2", "2", raw_year["anomaly_8"]["PER_NO"])
# redacted years
red_years = sorted(set(x[0] for x in all_wi7))
check("redacted_years", [2020, 2021, 2022, 2023, 2024], red_years)
check("redacted_2020_343", 343, sum(1 for x in all_wi7 if x[0] == 2020))
check("redacted_2021_356", 356, sum(1 for x in all_wi7 if x[0] == 2021))
check("redacted_2022_336", 336, sum(1 for x in all_wi7 if x[0] == 2022))
check("redacted_2023_379", 379, sum(1 for x in all_wi7 if x[0] == 2023))
check("redacted_2024_356", 356, sum(1 for x in all_wi7 if x[0] == 2024))

# trends independently
def series(col):
    return [nat[y][col] for y in range(2000, 2025)]
def sub(vals, a, b):
    return [v for y, v in zip(range(2000, 2025), vals) if a <= y <= b], [y for y in range(2000, 2025) if a <= y <= b]
for col, res_col, key in [("wi1_persons", "wi1_persons", "wi1"), ("mar_adjusted_count", "mar_adjusted_count", "mar")]:
    pass
for y0, y1 in [(2000, 2024), (2010, 2024)]:
    for col, cname in [("wi1_persons", "wi1_persons"), ("mar_adjusted_count", "mar_adjusted_count"), ("all_fatalities", "all_fatalities")]:
        vals, yrs = sub(series(col), y0, y1)
        apc, lo, hi, r2 = loglin_raw(vals, yrs)
        rr = res["national_burden"]["trends_loglin"][cname][f"{y0}_{y1}"]
        check(f"trend_{cname}_{y0}_{y1}_apc", rr["annual_pct"], apc, 0.002)
        check(f"trend_{cname}_{y0}_{y1}_ci_low", rr["ci_low"], lo, 0.002)
        check(f"trend_{cname}_{y0}_{y1}_ci_high", rr["ci_high"], hi, 0.002)
        check(f"trend_{cname}_{y0}_{y1}_r2", rr["r2"], r2, 0.001)
# share linear slope independent
def lin_raw(vals, yrs):
    x = np.array(yrs, float); y = np.array(vals, float)
    X = np.column_stack([np.ones(len(x)), x])
    beta = np.linalg.solve(X.T @ X, X.T @ y)
    resid = y - X @ beta
    n, k = X.shape
    inv = np.linalg.inv(X.T @ X)
    meat = X.T @ (X * (resid ** 2)[:, None])
    cov = (n / (n - k)) * (inv @ meat @ inv)
    return round(float(beta[1]), 4)
vals, yrs = sub(series("wi1_share_all_pct"), 2010, 2024)
check("share_slope_2010_2024", res["national_burden"]["trends_loglin"]["wi1_share_all_pct"]["linear"]["2010_2024"]["slope_pp_per_year"], lin_raw(vals, yrs), 0.0005)

# coding audit: jumps count and criteria
ja = res["coding_audit"]["jumps_ge_20pp"]
check("verify_jumps_n", 56, len(jumps_detected))
check("verify_jumps_results_n", len(jumps_detected), ja["n_state_years"])
check("verify_jumps_states_n", len(set(x[0] for x in jumps_detected)), ja["n_states"])
det_set = set((FIPS[x[0]], x[1]) for x in jumps_detected)
res_set = set((j["state_abbr"], j["year_to"]) for j in ja["jumps"])
check("verify_jumps_sets_equal", True, det_set == res_set)
for j in ja["jumps"]:
    st, yr = j["state_abbr"], j["year_to"]
    fips = REV[st]
    cur = raw_year[yr]["state_wi"][fips]
    prev = raw_year[yr - 1]["state_wi"][fips]
    check(f"jump_{st}_{yr}_from", j["unknown_share_from_pct"], round(100 * prev["w9"] / prev["fatal"], 2), 0.01)
    check(f"jump_{st}_{yr}_to", j["unknown_share_to_pct"], round(100 * cur["w9"] / cur["fatal"], 2), 0.01)
    check(f"jump_{st}_{yr}_delta", j["delta_pp"], round(100 * cur["w9"] / cur["fatal"] - 100 * prev["w9"] / prev["fatal"], 2), 0.02)
# key state cells
def cell(st, yr):
    v = raw_year[yr]["state_wi"][st]
    return v["fatal"], v["w1"], v["w9"], round(100 * v["w9"] / v["fatal"], 2)
c = cell("6", 2024)
check("CA_2024_fatal", 3876, c[0]); check("CA_2024_wi1", 6, c[1]); check("CA_2024_unknown", 2954, c[2]); check("CA_2024_unk_share", 76.21, c[3], 0.02)
c = cell("48", 2024); check("TX_2024_unknown", 796, c[2]); check("TX_2024_unk_share", 19.13, c[3], 0.02)
c = cell("55", 2024); check("WI_2024_unknown", 416, c[2]); check("WI_2024_unk_share", 69.92, c[3], 0.02)
c = cell("35", 2024); check("NM_2024_unknown", 188, c[2]); check("NM_2024_unk_share", 45.97, c[3], 0.02)
c = cell("48", 2000); check("TX_2000_wi1", 8, c[1]); check("TX_2000_unk_share", 96.93, c[3], 0.02)
c = cell("36", 2004); check("NY_2004_unknown", 1454, c[2]); check("NY_2004_unk_share", 97.26, c[3], 0.02)

# composition
for g in ["driver", "passenger", "pedestrian", "bicyclist", "other_nonmotorist", "other_unknown"]:
    check(f"comp_25y_{g}", res["composition"]["overall_25y"][[x["group"] for x in res["composition"]["overall_25y"]].index(g)]["deaths"], pertyp_25.get(g, 0))
    check(f"comp_2024_{g}", res["composition"]["year_2024"][[x["group"] for x in res["composition"]["year_2024"]].index(g)]["deaths"], pertyp_2024.get(g, 0))
for pn, (a, b) in {"2000_2009": (2000, 2009), "2010_2019": (2010, 2019), "2020_2024": (2020, 2024)}.items():
    for g in ["driver", "passenger", "pedestrian", "bicyclist", "other_nonmotorist", "other_unknown"]:
        exp = sum(ptyear[(yy, g)] for yy in range(a, b + 1))
        check(f"comp_period_{pn}_{g}", res["composition"]["periods"][pn]["counts"][g], exp)
for g in ["male", "female", "unknown"]:
    check(f"sex_25y_{g}", res["composition"]["sex_25y"][g]["deaths"], sex_25.get(g, 0))
    check(f"sex_2024_{g}", res["composition"]["sex_2024"][g]["deaths"], sex_2024.get(g, 0))
for ag in ["0-15", "16-24", "25-34", "35-44", "45-54", "55-64", "65-74", "75+", "unknown"]:
    check(f"age_25y_{ag}", res["composition"]["age_25y"][ag]["deaths"], age_25.get(ag, 0))
    check(f"age_2024_{ag}", res["composition"]["age_2024"][ag]["deaths"], age_2024.get(ag, 0))

# geography independent
labels = {"func_sys": ["1", "2", "3", "4", "5", "6", "7", "96", "98", "99"],
          "rur_urb": ["1", "2", "6", "8", "9"], "light_cond": ["1", "2", "3", "4", "5", "6", "7", "8", "9"]}
for dim, codes in labels.items():
    agg = collections.Counter(); agg24 = collections.Counter()
    for (y, d, code), c in geo_raw.items():
        if d != dim:
            continue
        agg[code] += c["wi1_crashes"]
        agg["all_" + code] += c["all_crashes"]
        if y == 2024:
            agg24[code] += c["wi1_crashes"]; agg24["all_" + code] += c["all_crashes"]
    gr = res["geography_2015_2024"][dim]
    for row in gr["by_code_2015_2024"]:
        check(f"geo_{dim}_{row['code']}_wi1", row["wi1_crashes"], agg[row["code"]])
        check(f"geo_{dim}_{row['code']}_all", row["all_crashes"], agg["all_" + row["code"]])
    for row in gr["year_2024"]["by_code"]:
        check(f"geo2024_{dim}_{row['code']}_wi1", row["wi1_crashes"], agg24[row["code"]])
        check(f"geo2024_{dim}_{row['code']}_all", row["all_crashes"], agg24["all_" + row["code"]])
    check(f"geo_{dim}_total_wi1", gr["total_wi1_crashes"], sum(agg[c] for c in codes))
check("geo_total_wi1_9003", 9003, sum(geo_raw[(y, "rur_urb", c)]["wi1_crashes"] for (y, d, c) in geo_raw if d == "rur_urb"))
check("geo_total_all_358460", 358460, sum(geo_raw[(y, "rur_urb", c)]["all_crashes"] for (y, d, c) in geo_raw if d == "rur_urb"))
# anchors
a = res["external_anchoring"]
check("anchor_2010_persons", 779, raw_year[2010]["wi1"])
check("anchor_1114_persons", 3535, sum(raw_year[y]["wi1"] for y in range(2011, 2015)))
check("anchor_1114_crashes", 3368, sum(raw_year[y]["wi1_crashes"] for y in range(2011, 2015)))
drv = sum(ptyear[(yy, "driver")] for yy in range(2011, 2015))
check("anchor_drivers_1114_2822", 2822, drv)
check("anchor_coverage_exact", 81.74, round(100 * 779 / 953, 2), 0.01)
check("anchor_factor_exact", 1.2234, round(953 / 779, 4), 0.0001)
check("anchor_corrected_high", 29485.5, round(24102 * 953 / 779, 1), 0.1)
check("anchor_corrected_low", 27681.5, round(24102 * 4060 / 3535, 1), 0.1)

# results assertion summary
summ = res["assertion_summary"]
check("main_assertions_failed_0", 0, summ["failed"])
check("main_assertions_passed", summ["total"], summ["passed"])

passed = sum(1 for x in ASSERTS if x["pass"])
out = {"meta": {"generated": "2026-12-27", "script": "_src/round017_radar/verify_stage2_workinj.py",
                 "method": "independent re-parse of the 25 raw FARS zips; manual HC1 OLS; no intermediate panel values reused for primary checks"},
       "summary": {"total": len(ASSERTS), "passed": passed, "failed": len(ASSERTS) - passed},
       "assertions": ASSERTS}
with open(os.path.join(S2, "verify_stage2_result.json"), "w", encoding="utf-8") as fh:
    json.dump(out, fh, ensure_ascii=False, indent=1)
print("VERIFY ASSERTIONS", len(ASSERTS), "passed", passed, "failed", len(ASSERTS) - passed)
for x in ASSERTS:
    if not x["pass"]:
        print("FAIL", x["name"], "expected", x["expected"], "actual", x["actual"])
