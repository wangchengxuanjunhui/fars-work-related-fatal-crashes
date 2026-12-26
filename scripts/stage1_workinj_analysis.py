# -*- coding: utf-8 -*-
"""Stage 1 secondary analysis for candidate P2 (FARS WORK_INJ 2000-2024).

Reads stage1_workinj_check.json plus the cached FARS zips where needed and
computes:
  - bounds and MAR-reweighted series for at-work deaths
  - log-linear trend estimates for raw, adjusted and all-fatality series
  - per-type / sex / age composition by period
  - 2015-2024 RUR_URB / FUNC_SYS distribution for WORK_INJ=1 crashes vs all
  - state-level WORK_INJ distribution (top unknown-count states)

Outputs 阶段1-B-工作相关致命道路事故/stage1_workinj_analysis.json
"""
import csv
import io
import json
import math
import os
import sys
import zipfile
from collections import Counter, defaultdict

import numpy as np
import statsmodels.api as sm

sys.stdout.reconfigure(encoding="utf-8")

BASE = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线"
CACHE = os.path.join(BASE, "_src", "round017_radar", "_cache_round017")
D1 = os.path.join(BASE, "阶段1-B-工作相关致命道路事故")
YEARS = list(range(2000, 2025))

with open(os.path.join(D1, "stage1_workinj_check.json"), encoding="utf-8") as fh:
    chk = json.load(fh)

years = chk["years"]

# ---- series ----
series = []
for y in YEARS:
    r = years[str(y)]
    f = r["fatal_persons_injsev4"]
    fd = {k: int(v) for k, v in r["workinj_among_fatal"].items()}
    wi0 = fd.get("0", 0)
    wi1 = fd.get("1", 0)
    wi7 = fd.get("7", 0)
    wi9 = fd.get("9", 0)
    known = wi0 + wi1
    mar_share = wi1 / known if known else None
    series.append({
        "year": y,
        "fatalities": f,
        "wi1": wi1,
        "wi0": wi0,
        "redacted": wi7,
        "unknown": wi9,
        "known01": known,
        "wi1_share_all_pct": 100.0 * wi1 / f,
        "mar_pct": 100.0 * mar_share,
        "mar_adjusted_count": f * mar_share,
        "lower_count": wi1,
        "upper_count": wi1 + wi7 + wi9,
        "lower_share_pct": 100.0 * wi1 / f,
        "upper_share_pct": 100.0 * (wi1 + wi7 + wi9) / f,
        "unknown_redacted_share_pct": 100.0 * (wi7 + wi9) / f,
    })


def loglin(vals, yrs):
    x = sm.add_constant(np.array(yrs, dtype=float))
    ylog = np.log(np.array(vals, dtype=float))
    m = sm.OLS(ylog, x).fit(cov_type="HC1")
    b = m.params[1]
    se = m.bse[1]
    apc = 100.0 * (math.exp(b) - 1.0)
    lo = 100.0 * (math.exp(b - 1.96 * se) - 1.0)
    hi = 100.0 * (math.exp(b + 1.96 * se) - 1.0)
    return {
        "apc_pct_per_year": round(apc, 3),
        "ci_low": round(lo, 3),
        "ci_high": round(hi, 3),
        "p": round(float(m.pvalues[1]), 5),
        "beta": round(float(b), 5),
        "se": round(float(se), 5),
        "n": len(yrs),
    }


def lin(vals, yrs):
    x = sm.add_constant(np.array(yrs, dtype=float))
    m = sm.OLS(np.array(vals, dtype=float), x).fit(cov_type="HC1")
    return {
        "slope_pp_per_year": round(float(m.params[1]), 4),
        "ci_low": round(float(m.params[1] - 1.96 * m.bse[1]), 4),
        "ci_high": round(float(m.params[1] + 1.96 * m.bse[1]), 4),
        "p": round(float(m.pvalues[1]), 5),
        "n": len(yrs),
    }


trends = {}
for label, w in [("2000_2024", (2000, 2024)), ("2010_2024", (2010, 2024)), ("2000_2009", (2000, 2009)), ("2010_2019", (2010, 2019)), ("2020_2024", (2020, 2024))]:
    idx = [i for i, s in enumerate(series) if w[0] <= s["year"] <= w[1]]
    yrs = [series[i]["year"] for i in idx]
    trends[label] = {
        "wi1_raw": loglin([series[i]["wi1"] for i in idx], yrs),
        "wi1_mar_adjusted": loglin([series[i]["mar_adjusted_count"] for i in idx], yrs),
        "all_fatalities": loglin([series[i]["fatalities"] for i in idx], yrs),
        "wi1_share_pp": lin([series[i]["wi1_share_all_pct"] for i in idx], yrs),
        "mar_share_pp": lin([series[i]["mar_pct"] for i in idx], yrs),
    }

# ---- composition by period ----
def aggregate(keys):
    out = Counter()
    for y in YEARS:
        d = years[str(y)].get(keys, {})
        out.update(d)
    return out

pertyp = aggregate("_pertyp_wi")
sex = aggregate("_sex_wi")
age = aggregate("_age_wi")

def age_group(a):
    try:
        v = int(float(a))
    except Exception:
        return "unknown"
    if v < 0 or v > 120:
        return "unknown"
    if v < 16:
        return "0-15"
    if v < 25:
        return "16-24"
    if v < 35:
        return "25-34"
    if v < 45:
        return "35-44"
    if v < 55:
        return "45-54"
    if v < 65:
        return "55-64"
    if v < 75:
        return "65-74"
    return "75+"

age_grp = Counter()
for k, v in age.items():
    age_grp[age_group(k)] += v

# per-type by period
period_pertyp = {}
for pname, (a, b) in {"2000_2009": (2000, 2009), "2010_2019": (2010, 2019), "2020_2024": (2020, 2024)}.items():
    c = Counter()
    for y in range(a, b + 1):
        c.update(years[str(y)].get("_pertyp_wi", {}))
    period_pertyp[pname] = dict(sorted(c.items()))

# ---- 2015-2024 geo vs all crashes ----
geo_all = {}
for y in range(2015, 2025):
    with zipfile.ZipFile(os.path.join(CACHE, f"FARS{y}NationalCSV.zip")) as zf:
        names = [n for n in zf.namelist() if n.lower().endswith("accident.csv")]
        acc = csv.DictReader(io.TextIOWrapper(zf.open(names[0]), encoding="latin1"))
        rur = Counter()
        func = Counter()
        for row in acc:
            rur[(row.get("RUR_URB") or "").strip()] += 1
            func[(row.get("FUNC_SYS") or "").strip()] += 1
        geo_all[str(y)] = {"rur_urb": dict(rur), "func_sys": dict(func)}

# ---- state WORK_INJ distribution over all years ----
state_wi = defaultdict(Counter)
for y in YEARS:
    with zipfile.ZipFile(os.path.join(CACHE, f"FARS{y}NationalCSV.zip")) as zf:
        names = [n for n in zf.namelist() if n.lower().endswith("person.csv")]
        per = csv.DictReader(io.TextIOWrapper(zf.open(names[0]), encoding="latin1"))
        for row in per:
            if (row.get("INJ_SEV") or "").strip() != "4":
                continue
            st = (row.get("STATE") or "").strip()
            w = (row.get("WORK_INJ") or "").strip()
            state_wi[st][w] += 1

state_rows = []
for st, c in state_wi.items():
    fatal = sum(c.values())
    state_rows.append({
        "state": st, "fatal": fatal, "wi1": c.get("1", 0), "unknown": c.get("9", 0),
        "redacted": c.get("7", 0), "unknown_share_pct": round(100.0 * c.get("9", 0) / fatal, 2) if fatal else None,
        "wi1_share_pct": round(100.0 * c.get("1", 0) / fatal, 2) if fatal else None,
    })
state_rows.sort(key=lambda x: -x["unknown"])

# crash-level: multiple workinj deaths per crash
# compute from check json? not stored; compute quick from years? skip, use wi persons vs crashes
tot = chk["totals"]
extra = {
    "series": series,
    "trends": trends,
    "composition": {
        "pertyp_total": dict(sorted(pertyp.items())),
        "pertyp_period": period_pertyp,
        "sex_total": dict(sorted(sex.items())),
        "age_group_total": dict(sorted(age_grp.items())),
        "age_mean_numeric": None,
    },
    "geo": {"workinj_crashes": {k: v for k, v in chk["geo_2015_2024"].items()}, "all_crashes": geo_all},
    "state_unknown_top15": state_rows[:15],
    "state_wi1_top15": sorted(state_rows, key=lambda x: -x["wi1"])[:15],
    "anchors": {
        "byler_2016_2010": {"fars_wi1_2010": years["2010"]["workinj_yes_persons"], "cfoi_highway_cases": 1044, "matched": 953, "fars_to_matched_pct": round(100.0 * years["2010"]["workinj_yes_persons"] / 953, 2), "undercount_factor": round(953 / years["2010"]["workinj_yes_persons"], 3)},
        "rodriguez_acosta_2025_2011_2014": {
            "fars_wi1_2011_2014": sum(years[str(y)]["workinj_yes_persons"] for y in range(2011, 2015)),
            "fars_wi1_crashes_2011_2014": sum(years[str(y)]["workinj_yes_crashes"] for y in range(2011, 2015)),
            "matched_workers": 4060, "matched_crashes": 3822, "matched_drivers": 3581,
            "fars_to_matched_workers_pct": round(100.0 * sum(years[str(y)]["workinj_yes_persons"] for y in range(2011, 2015)) / 4060, 2),
            "fars_to_matched_crashes_pct": round(100.0 * sum(years[str(y)]["workinj_yes_crashes"] for y in range(2011, 2015)) / 3822, 2),
            "undercount_factor": round(4060 / sum(years[str(y)]["workinj_yes_persons"] for y in range(2011, 2015)), 3),
        },
    },
    "totals_check": tot,
}

with open(os.path.join(D1, "stage1_workinj_analysis.json"), "w", encoding="utf-8") as fh:
    json.dump(extra, fh, ensure_ascii=False, indent=1)

print("=== trends (APC %) ===")
for k, v in trends.items():
    print(k, "raw", v["wi1_raw"], "| MAR", v["wi1_mar_adjusted"], "| allfatal", v["all_fatalities"])
    print("   share pp:", v["wi1_share_pp"], "| mar pp:", v["mar_share_pp"])
print("=== period shares ===")
for s in series:
    if s["year"] in (2000, 2005, 2009, 2010, 2014, 2019, 2020, 2024):
        print(s["year"], "fatal", s["fatalities"], "wi1", s["wi1"], "unk", s["unknown"], "red", s["redacted"], "share", round(s["wi1_share_all_pct"], 2), "MAR", round(s["mar_pct"], 2), "adj", round(s["mar_adjusted_count"], 1), "bounds", s["lower_count"], s["upper_count"])
print("=== anchors ===")
print(json.dumps(extra["anchors"], ensure_ascii=False, indent=1))
print("=== pertyp ===")
print(dict(sorted(pertyp.items())))
print("=== sex ===", dict(sorted(sex.items())))
print("=== age grp ===", dict(sorted(age_grp.items())))
print("=== top unknown states ===")
for r in state_rows[:10]:
    print(r)
print("=== top wi1 states ===")
for r in sorted(state_rows, key=lambda x: -x["wi1"])[:10]:
    print(r)
