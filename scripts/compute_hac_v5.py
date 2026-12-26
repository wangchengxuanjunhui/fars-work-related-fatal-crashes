# -*- coding: utf-8 -*-
"""Recompute 2010-2024 slope differences (2010-2024) under HC1 and Newey-West HAC
(maxlags 1-3) for the observed and MAR-adjusted series versus all traffic fatalities.
Writes supplemental_v5_hac.json next to stage 2 panels."""
import io
import json
import numpy as np
import pandas as pd
import statsmodels.api as sm

S2 = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段2-B-工作相关致命道路事故"
S3 = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-B-工作相关致命道路事故"
d = pd.read_csv(S2 + r"\national_year_panel.csv")
res = json.load(io.open(S2 + r"\results_stage2.json", encoding="utf-8"))


def fit(col_a, col_b, y0, y1, cov_type, maxlags=None):
    s = d[(d.year >= y0) & (d.year <= y1)]
    ya = np.log(s[col_a].values.astype(float))
    yb = np.log(s[col_b].values.astype(float))
    y = np.concatenate([ya, yb])
    yr = np.concatenate([s.year.values, s.year.values]).astype(float)
    ind = np.concatenate([np.zeros(len(s)), np.ones(len(s))])
    X = np.column_stack([np.ones(len(y)), yr, ind, yr * ind])
    if cov_type == "HC1":
        m = sm.OLS(y, X).fit(cov_type="HC1")
    else:
        m = sm.OLS(y, X).fit(cov_type="HAC", cov_kwds={"maxlags": maxlags})
    return {
        "diff_log_units_per_year": round(float(m.params[3]), 5),
        "se": round(float(m.bse[3]), 5),
        "z": round(float(m.tvalues[3]), 3),
        "p": round(float(m.pvalues[3]), 5),
        "n_obs": int(len(y)),
        "n_years": int(len(s)),
    }


out = {"window": [2010, 2024], "source_panel": "national_year_panel.csv", "date": "2026-12-27",
       "model": "pooled OLS of log annual counts on year, series indicator and year x series; slope difference = interaction coefficient"}
for name, col in [("observed_vs_all_fatalities", "wi1_persons"),
                  ("mar_adjusted_vs_all_fatalities", "mar_adjusted_count")]:
    rows = {"HC1": fit(col, "all_fatalities", 2010, 2024, "HC1")}
    for L in (1, 2, 3):
        rows[f"HAC_lag{L}"] = fit(col, "all_fatalities", 2010, 2024, "HAC", L)
    out[name] = rows
    # cross-check against stage2 results_stage2.json (HC1)
    key = "wi1_vs_all_fatalities" if name.startswith("observed") else "mar_adjusted_vs_all_fatalities"
    ref = res["national_burden"]["slope_differences"]["2010_2024"][key]
    print(name, "HC1 computed", rows["HC1"], "| stage2", {k: ref[k] for k in ("diff_log_units_per_year", "se", "z", "p")})
    assert abs(rows["HC1"]["diff_log_units_per_year"] - ref["diff_log_units_per_year"]) < 1e-9
    assert abs(rows["HC1"]["se"] - ref["se"]) < 1e-9
    assert abs(rows["HC1"]["z"] - ref["z"]) < 1e-9
    assert abs(rows["HC1"]["p"] - ref["p"]) < 1e-9
    for k, v in rows.items():
        print("  ", k, v)

io.open(S3 + r"\supplemental_v5_hac.json", "w", encoding="utf-8").write(json.dumps(out, ensure_ascii=False, indent=2))
print("written supplemental_v5_hac.json")
