# -*- coding: utf-8 -*-
"""阶段2-B-工作相关致命道路事故：主分析与敏感性分析，输出 results_stage2.json。"""
import os, json, math, sys
import numpy as np
import pandas as pd
from scipy import stats
import statsmodels.api as sm
import warnings
warnings.filterwarnings("ignore")
sys.stdout.reconfigure(encoding="utf-8")

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
S2 = os.path.join(ROOT, "阶段2-B-工作相关致命道路事故")
S1 = os.path.join(ROOT, "阶段1-B-工作相关致命道路事故")
nat = pd.read_csv(os.path.join(S2, "national_year_panel.csv"))
st = pd.read_csv(os.path.join(S2, "state_year_panel.csv"))
per = pd.read_csv(os.path.join(S2, "person_type_year_panel.csv"))
demo = pd.read_csv(os.path.join(S2, "demographics_year_panel.csv"))
geo = pd.read_csv(os.path.join(S2, "geography_2015_2024_panel.csv"))
ext = json.load(open(os.path.join(S2, "external_validation.json"), encoding="utf-8"))
meta = json.load(open(os.path.join(S2, "build_meta.json"), encoding="utf-8"))
nat["year"] = nat["year"].astype(int)
st["year"] = st["year"].astype(int)
st["state_fips"] = st["state_fips"].astype(str)
per["year"] = per["year"].astype(int)
demo["year"] = demo["year"].astype(int)
geo["year"] = geo["year"].astype(int)

ASSERTS = []
def check(name, expected, actual, tol=1e-6):
    if isinstance(expected, (int, float)) and isinstance(actual, (int, float)) and not isinstance(expected, bool) and not isinstance(actual, bool):
        ok = abs(expected - actual) <= tol
    else:
        ok = expected == actual
    ASSERTS.append({"name": name, "expected": expected, "actual": actual, "pass": bool(ok)})
    return ok

def wilson(k, n, z=1.959963984540054):
    if n == 0: return (None, None)
    p = k / n
    den = 1 + z*z/n
    centre = (p + z*z/(2*n)) / den
    half = z * math.sqrt(p*(1-p)/n + z*z/(4*n*n)) / den
    return (round((centre-half)*100, 2), round((centre+half)*100, 2))

def loglin(d, col, y0, y1):
    s = d[(d.year >= y0) & (d.year <= y1)].copy()
    x = s["year"].values.astype(float); y = s[col].values.astype(float)
    X = sm.add_constant(x)
    m = sm.OLS(np.log(y), X).fit(cov_type="HC1")
    b, se = float(m.params[1]), float(m.bse[1])
    return {"window": [int(y0), int(y1)], "n": int(len(x)),
            "annual_pct": round((math.exp(b)-1)*100, 3),
            "ci_low": round((math.exp(b-1.96*se)-1)*100, 3),
            "ci_high": round((math.exp(b+1.96*se)-1)*100, 3),
            "beta": round(b, 5), "se": round(se, 5),
            "r2": round(float(m.rsquared), 4), "p": round(float(m.pvalues[1]), 5)}

def lin(d, col, y0, y1):
    s = d[(d.year >= y0) & (d.year <= y1)].copy()
    x = s["year"].values.astype(float); y = s[col].values.astype(float)
    m = sm.OLS(y, sm.add_constant(x)).fit(cov_type="HC1")
    b, se = float(m.params[1]), float(m.bse[1])
    return {"window": [int(y0), int(y1)], "n": int(len(x)),
            "slope_pp_per_year": round(b, 4),
            "ci_low": round(b-1.96*se, 4), "ci_high": round(b+1.96*se, 4),
            "r2": round(float(m.rsquared), 4), "p": round(float(m.pvalues[1]), 5)}

def qpois(d, col, y0, y1):
    s = d[(d.year >= y0) & (d.year <= y1)].copy()
    x = s["year"].values.astype(float); y = s[col].values.astype(float)
    m = sm.GLM(y, sm.add_constant(x), family=sm.families.Poisson()).fit()
    b = float(m.params[1]); disp = float(m.pearson_chi2 / m.df_resid)
    se = float(m.bse[1]) * math.sqrt(max(disp, 1.0))
    z = 1.959963984540054
    return {"window": [int(y0), int(y1)], "n": int(len(x)), "irr": round(math.exp(b), 4),
            "ci_low": round(math.exp(b-z*se), 4), "ci_high": round(math.exp(b+z*se), 4),
            "p": round(float(2*(1-stats.norm.cdf(abs(b/se)))), 5),
            "pearson_dispersion": round(disp, 3)}

def pct_change(a, b):
    return round((b - a) / a * 100, 2)

def slope_diff(d, col_a, col_b, y0, y1):
    s = d[(d.year >= y0) & (d.year <= y1)]
    ya = np.log(s[col_a].values.astype(float)); yb = np.log(s[col_b].values.astype(float))
    y = np.concatenate([ya, yb])
    yr = np.concatenate([s.year.values, s.year.values]).astype(float)
    ind = np.concatenate([np.zeros(len(s)), np.ones(len(s))])
    X = np.column_stack([np.ones(len(y)), yr, ind, yr * ind])
    m = sm.OLS(y, X).fit(cov_type="HC1")
    return {"window": [int(y0), int(y1)], "diff_log_units_per_year": round(float(m.params[3]), 5),
            "se": round(float(m.bse[3]), 5), "z": round(float(m.tvalues[3]), 3),
            "p": round(float(m.pvalues[3]), 5),
            "meaning": f"log-slope of {col_b} minus log-slope of {col_a}"}

def chi2_test(table):
    t = np.asarray(table, dtype=float)
    chi2, p, dof, exp = stats.chi2_contingency(t, correction=False)
    n = t.sum(); k = min(t.shape) - 1
    v = math.sqrt(chi2 / (n * k)) if n and k else None
    return {"chi2": round(float(chi2), 3), "df": int(dof), "p": float(p),
            "cramers_v": round(v, 4) if v is not None else None,
            "min_expected": round(float(exp.min()), 2),
            "cells_expected_lt5": int((exp < 5).sum())}

res = {"meta": {"generated": "2026-12-27", "script": "_src/round017_radar/analysis_stage2_workinj.py",
                "inputs": ["national_year_panel.csv", "state_year_panel.csv", "person_type_year_panel.csv",
                           "demographics_year_panel.csv", "geography_2015_2024_panel.csv",
                           "external_validation.json", "build_meta.json"],
                "positioning": "25-year single-source FARS WORK_INJ series + reporting-code audit + person composition + matched-study anchor; descriptive only, no causal claim"}}

# ================= A data integrity =================
di = {"years": int(nat.year.nunique()), "year_min": int(nat.year.min()), "year_max": int(nat.year.max()),
      "all_crashes": int(nat.all_crashes.sum()), "all_fatalities": int(nat.all_fatalities.sum()),
      "wi0_persons": int(nat.wi0_persons.sum()), "wi1_persons": int(nat.wi1_persons.sum()),
      "wi7_redacted": int(nat.wi7_redacted.sum()), "wi8_not_applicable": int(nat.wi8_not_applicable.sum()),
      "wi9_unknown": int(nat.wi9_unknown.sum()), "known01_persons": int(nat.known01_persons.sum()),
      "wi1_crashes": int(nat.wi1_crashes.sum()), "person_rows": int(nat.person_rows.sum()),
      "wi1_share_all_pct": round(nat.wi1_persons.sum()/nat.all_fatalities.sum()*100, 2),
      "unknown_share_pct": round(nat.wi9_unknown.sum()/nat.all_fatalities.sum()*100, 2),
      "unknown_redacted_share_pct": round((nat.wi9_unknown.sum()+nat.wi7_redacted.sum())/nat.all_fatalities.sum()*100, 2),
      "state_year_rows": int(len(st)), "states_present": int(st.state_fips.nunique()),
      "person_panel_rows": int(len(per)), "demographics_rows": int(len(demo)), "geo_rows": int(len(geo)),
      "input_files": meta["input_files"], "input_bytes": meta["total_bytes"]}
check("years_25", 25, di["years"])
check("year_min_2000", 2000, di["year_min"])
check("year_max_2024", 2024, di["year_max"])
check("all_crashes_881056", 881056, di["all_crashes"])
check("all_fatalities_965736", 965736, di["all_fatalities"])
check("wi1_persons_24102", 24102, di["wi1_persons"])
check("wi1_crashes_23025", 23025, di["wi1_crashes"])
check("wi0_persons_859604", 859604, di["wi0_persons"])
check("wi7_redacted_1770", 1770, di["wi7_redacted"])
check("wi8_not_applicable_1", 1, di["wi8_not_applicable"])
check("wi9_unknown_80259", 80259, di["wi9_unknown"])
check("person_rows_2216286", 2216286, di["person_rows"])
check("wi1_share_2.50", 2.50, di["wi1_share_all_pct"], 0.01)
check("unknown_share_8.31", 8.31, di["unknown_share_pct"], 0.01)
check("state_year_rows_1275", 1275, di["state_year_rows"])
check("states_51", 51, di["states_present"])
check("person_panel_rows_150", 150, di["person_panel_rows"])
check("demographics_rows_300", 300, di["demographics_rows"])
check("geo_rows_240", 240, di["geo_rows"])
check("input_files_25", 25, di["input_files"])
check("state_panel_fatalities_sum", di["all_fatalities"], int(st.all_fatalities.sum()))
check("state_panel_wi1_sum", di["wi1_persons"], int(st.wi1_persons.sum()))
check("person_panel_sum", di["wi1_persons"], int(per.deaths.sum()))
check("demo_sex_sum", di["wi1_persons"], int(demo[demo.dimension == "sex"].deaths.sum()))
check("demo_age_sum", di["wi1_persons"], int(demo[demo.dimension == "age_group"].deaths.sum()))
check("geo_wi1_crashes_9003", 9003, int(geo[geo.dimension == "rur_urb"].wi1_crashes.sum()))
check("geo_all_crashes_358460", 358460, int(geo[geo.dimension == "rur_urb"].all_crashes.sum()))
# yearly consistency of panels
st_by_year = st.groupby("year")[["all_fatalities", "wi1_persons"]].sum()
for _, r in nat.iterrows():
    y = int(r.year)
    check(f"state_year_sum_fatal_{y}", int(r.all_fatalities), int(st_by_year.loc[y, "all_fatalities"]))
    check(f"state_year_sum_wi1_{y}", int(r.wi1_persons), int(st_by_year.loc[y, "wi1_persons"]))
per_by_year = per.groupby("year").deaths.sum()
for _, r in nat.iterrows():
    y = int(r.year)
    check(f"person_panel_sum_{y}", int(r.wi1_persons), int(per_by_year.loc[y]))
# anomalies / coding changes
anom = meta["anomalies"]
check("anomalies_count_1", 1, len(anom))
check("anomaly_2002_FL_STATE", "22", anom[0]["STATE"])
check("anomaly_2002_FL_STCASE", "220114", anom[0]["ST_CASE"])
check("anomaly_2002_FL_PERNO", "2", anom[0]["PER_NO"])
red_years = [int(r.year) for _, r in nat.iterrows() if r.wi7_redacted > 0]
check("redacted_years_2020_2024", [2020, 2021, 2022, 2023, 2024], red_years)
red_vals = [int(nat[nat.year == y].wi7_redacted.iloc[0]) for y in red_years]
check("redacted_values", [343, 356, 336, 379, 356], red_vals)
res["data_integrity"] = di

# ================= B national burden =================
nb = {"series_table": [], "changes": {}, "peaks": {}, "trends_loglin": {}, "trends_qpoisson": {}, "slope_differences": {}}
for _, r in nat.iterrows():
    nb["series_table"].append({
        "year": int(r.year), "all_crashes": int(r.all_crashes), "all_fatalities": int(r.all_fatalities),
        "wi0_persons": int(r.wi0_persons), "wi1_persons": int(r.wi1_persons), "wi1_crashes": int(r.wi1_crashes),
        "wi1_share_all_pct": float(r.wi1_share_all_pct), "unknown_persons": int(r.wi9_unknown),
        "unknown_share_pct": float(r.unknown_share_pct), "redacted_persons": int(r.wi7_redacted),
        "redacted_share_pct": float(r.redacted_share_pct),
        "unknown_redacted_share_pct": float(r.unknown_redacted_share_pct),
        "known01_persons": int(r.known01_persons), "mar_share_pct": float(r.mar_share_pct),
        "mar_adjusted_count": float(r.mar_adjusted_count), "lower_count": int(r.lower_count),
        "lower_share_pct": float(r.lower_share_pct), "upper_count": int(r.upper_count),
        "upper_share_pct": float(r.upper_share_pct)})
def row(y):
    return nat[nat.year == y].iloc[0]
for label, (y0, y1) in {"2000_2024": (2000, 2024), "2000_2019": (2000, 2019), "2010_2024": (2010, 2024), "2020_2024": (2020, 2024)}.items():
    a, b = row(y0), row(y1)
    nb["changes"][label] = {
        "wi1_persons": {"start": int(a.wi1_persons), "end": int(b.wi1_persons), "pct": pct_change(a.wi1_persons, b.wi1_persons)},
        "wi1_crashes": {"start": int(a.wi1_crashes), "end": int(b.wi1_crashes), "pct": pct_change(a.wi1_crashes, b.wi1_crashes)},
        "all_fatalities": {"start": int(a.all_fatalities), "end": int(b.all_fatalities), "pct": pct_change(a.all_fatalities, b.all_fatalities)},
        "all_crashes": {"start": int(a.all_crashes), "end": int(b.all_crashes), "pct": pct_change(a.all_crashes, b.all_crashes)}}
nb["peaks"] = {
    "wi1_peak": {"year": int(nat.loc[nat.wi1_persons.idxmax(), "year"]), "value": int(nat.wi1_persons.max())},
    "wi1_low": {"year": int(nat.loc[nat.wi1_persons.idxmin(), "year"]), "value": int(nat.wi1_persons.min())},
    "all_fatalities_peak": {"year": int(nat.loc[nat.all_fatalities.idxmax(), "year"]), "value": int(nat.all_fatalities.max())},
    "all_fatalities_low": {"year": int(nat.loc[nat.all_fatalities.idxmin(), "year"]), "value": int(nat.all_fatalities.min())},
    "wi1_share_peak": {"year": int(nat.loc[nat.wi1_share_all_pct.idxmax(), "year"]), "value": float(nat.wi1_share_all_pct.max())},
    "wi1_share_low": {"year": int(nat.loc[nat.wi1_share_all_pct.idxmin(), "year"]), "value": float(nat.wi1_share_all_pct.min())}}
windows = [(2000, 2024), (2000, 2019), (2010, 2024), (2020, 2024), (2000, 2009), (2010, 2019)]
for s in ["wi1_persons", "wi1_crashes", "mar_adjusted_count", "all_fatalities", "upper_count"]:
    nb["trends_loglin"][s] = {f"{a}_{b}": loglin(nat, s, a, b) for a, b in windows}
for s in ["wi1_share_all_pct", "unknown_share_pct", "unknown_redacted_share_pct"]:
    nb["trends_loglin"][s] = {"linear": {f"{a}_{b}": lin(nat, s, a, b) for a, b in [(2000, 2024), (2010, 2024)]},
                              "log": {f"{a}_{b}": loglin(nat, s, a, b) for a, b in [(2000, 2024), (2010, 2024)]}}
for s in ["wi1_persons", "mar_adjusted_count", "all_fatalities"]:
    nb["trends_qpoisson"][s] = {f"{a}_{b}": qpois(nat, s, a, b) for a, b in [(2000, 2024), (2010, 2024)]}
for a, b in [(2000, 2024), (2010, 2024)]:
    nb["slope_differences"][f"{a}_{b}"] = {
        "wi1_vs_all_fatalities": slope_diff(nat, "wi1_persons", "all_fatalities", a, b),
        "mar_adjusted_vs_all_fatalities": slope_diff(nat, "mar_adjusted_count", "all_fatalities", a, b),
        "upper_bound_vs_all_fatalities": slope_diff(nat, "upper_count", "all_fatalities", a, b)}
check("wi1_peak_2005_1192", 2005, nb["peaks"]["wi1_peak"]["year"])
check("wi1_peak_value_1192", 1192, nb["peaks"]["wi1_peak"]["value"])
check("wi1_low_2009_677", 2009, nb["peaks"]["wi1_low"]["year"])
check("wi1_low_value_677", 677, nb["peaks"]["wi1_low"]["value"])
check("all_fatal_peak_2005_43510", 43510, nb["peaks"]["all_fatalities_peak"]["value"])
check("all_fatal_low_2011_32479", 32479, nb["peaks"]["all_fatalities_low"]["value"])
check("wi1_share_peak_2014", 2014, nb["peaks"]["wi1_share_peak"]["year"])
check("wi1_share_peak_2.8433", 2.8433, nb["peaks"]["wi1_share_peak"]["value"], 0.001)
check("wi1_share_low_2009", 2009, nb["peaks"]["wi1_share_low"]["year"])
check("wi1_share_low_1.9981", 1.9981, nb["peaks"]["wi1_share_low"]["value"], 0.001)
check("change_2000_2024_wi1_-19.91", -19.91, nb["changes"]["2000_2024"]["wi1_persons"]["pct"], 0.01)
check("change_2010_2024_wi1_+10.01", 10.01, nb["changes"]["2010_2024"]["wi1_persons"]["pct"], 0.01)
check("change_2000_2024_all_-6.41", -6.41, nb["changes"]["2000_2024"]["all_fatalities"]["pct"], 0.01)
check("change_2010_2024_all_+18.96", 18.96, nb["changes"]["2010_2024"]["all_fatalities"]["pct"], 0.01)
t = nb["trends_loglin"]
check("apc_2000_2024_wi1_-0.718", -0.718, t["wi1_persons"]["2000_2024"]["annual_pct"], 0.002)
check("apc_2000_2024_wi1_ci_low_-1.209", -1.209, t["wi1_persons"]["2000_2024"]["ci_low"], 0.002)
check("apc_2000_2024_wi1_ci_high_-0.225", -0.225, t["wi1_persons"]["2000_2024"]["ci_high"], 0.002)
check("apc_2000_2024_wi1_p_0.004", 0.004, t["wi1_persons"]["2000_2024"]["p"], 0.001)
check("apc_2000_2024_mar_-0.911", -0.911, t["mar_adjusted_count"]["2000_2024"]["annual_pct"], 0.002)
check("apc_2000_2024_mar_p_<0.001", 0.0, t["mar_adjusted_count"]["2000_2024"]["p"], 0.001)
check("apc_2000_2024_all_-0.330", -0.330, t["all_fatalities"]["2000_2024"]["annual_pct"], 0.002)
check("apc_2000_2024_all_p_0.176", 0.176, t["all_fatalities"]["2000_2024"]["p"], 0.001)
check("apc_2010_2024_wi1_+0.711", 0.711, t["wi1_persons"]["2010_2024"]["annual_pct"], 0.002)
check("apc_2010_2024_wi1_p_0.169", 0.169, t["wi1_persons"]["2010_2024"]["p"], 0.001)
check("apc_2010_2024_mar_+1.050", 1.050, t["mar_adjusted_count"]["2010_2024"]["annual_pct"], 0.002)
check("apc_2010_2024_mar_p_0.013", 0.013, t["mar_adjusted_count"]["2010_2024"]["p"], 0.001)
check("apc_2010_2024_all_+1.959", 1.959, t["all_fatalities"]["2010_2024"]["annual_pct"], 0.002)
check("apc_2000_2009_wi1_-3.421", -3.421, t["wi1_persons"]["2000_2009"]["annual_pct"], 0.002)
check("apc_2000_2009_mar_-3.507", -3.507, t["mar_adjusted_count"]["2000_2009"]["annual_pct"], 0.002)
check("apc_2010_2019_wi1_+2.709", 2.709, t["wi1_persons"]["2010_2019"]["annual_pct"], 0.002)
check("apc_2020_2024_wi1_+1.154", 1.154, t["wi1_persons"]["2020_2024"]["annual_pct"], 0.002)
check("share_slope_2010_2024_-0.0294", -0.0294, t["wi1_share_all_pct"]["linear"]["2010_2024"]["slope_pp_per_year"], 0.0005)
check("share_slope_2000_2024_p_0.089", 0.089, t["wi1_share_all_pct"]["linear"]["2000_2024"]["p"], 0.001)
check("qpois_2010_2024_wi1_irr_1.007", 1.007, nb["trends_qpoisson"]["wi1_persons"]["2010_2024"]["irr"], 0.0005)
check("qpois_2000_2024_wi1_irr_0.9924", 0.9924, nb["trends_qpoisson"]["wi1_persons"]["2000_2024"]["irr"], 0.0005)
res["national_burden"] = nb

# ================= C coding audit =================
st_sorted = st.sort_values(["state_abbr", "year"]).copy()
st_sorted["prev_unk"] = st_sorted.groupby("state_abbr")["unknown_share_pct"].shift(1)
st_sorted["prev_unkred"] = st_sorted.groupby("state_abbr")["unknown_redacted_share_pct"].shift(1)
st_sorted["prev_fat"] = st_sorted.groupby("state_abbr")["all_fatalities"].shift(1)
st_sorted["prev_year"] = st_sorted.groupby("state_abbr")["year"].shift(1)
st_sorted["d_unk"] = st_sorted.unknown_share_pct - st_sorted.prev_unk
st_sorted["d_unkred"] = st_sorted.unknown_redacted_share_pct - st_sorted.prev_unkred
jmask = (st_sorted.year == st_sorted.prev_year + 1) & (st_sorted.all_fatalities >= 100) & (st_sorted.prev_fat >= 100) & (st_sorted.d_unk.abs() >= 20)
jumps = st_sorted[jmask].copy().reindex(st_sorted[jmask].d_unk.abs().sort_values(ascending=False).index)
jlist = [{"state_abbr": r.state_abbr, "year_from": int(r.prev_year), "year_to": int(r.year),
          "unknown_share_from_pct": round(float(r.prev_unk), 2), "unknown_share_to_pct": round(float(r.unknown_share_pct), 2),
          "delta_pp": round(float(r.d_unk), 2), "fatalities_to": int(r.all_fatalities)}
         for _, r in jumps.iterrows()]
jrmask = (st_sorted.year == st_sorted.prev_year + 1) & (st_sorted.all_fatalities >= 100) & (st_sorted.prev_fat >= 100) & (st_sorted.d_unkred.abs() >= 20)
jumps_r = st_sorted[jrmask]
state_agg = st.groupby("state_abbr").agg(fatalities=("all_fatalities", "sum"), wi1=("wi1_persons", "sum"),
                                        unknown=("wi9_unknown", "sum"), redacted=("wi7_redacted", "sum"),
                                        wi1_crashes=("all_crashes", "sum")).reset_index()
state_agg["unknown_share_pct"] = (state_agg.unknown / state_agg.fatalities * 100).round(2)
state_agg["unknown_redacted_share_pct"] = ((state_agg.unknown + state_agg.redacted) / state_agg.fatalities * 100).round(2)
state_agg = state_agg.sort_values("unknown_share_pct", ascending=False)
top_states = [{"state_abbr": r.state_abbr, "fatalities": int(r.fatalities), "wi1_persons": int(r.wi1),
               "unknown_persons": int(r.unknown), "unknown_share_pct": float(r.unknown_share_pct)}
              for _, r in state_agg.head(15).iterrows()]
cells = st[st.all_fatalities >= 100]
hi_cells = {"definition": "state-year cells with at least 100 fatalities",
            "cells_ge_100": int(len(cells)),
            "unknown_ge_20pct": int((cells.unknown_share_pct >= 20).sum()),
            "unknown_ge_50pct": int((cells.unknown_share_pct >= 50).sum()),
            "unknown_ge_80pct": int((cells.unknown_share_pct >= 80).sum()),
            "states_with_any_ge_50pct": int(cells[cells.unknown_share_pct >= 50].state_abbr.nunique())}
y2024 = st[st.year == 2024].sort_values("wi9_unknown", ascending=False)
top2024 = [{"state_abbr": r.state_abbr, "all_fatalities": int(r.all_fatalities), "wi1_persons": int(r.wi1_persons),
            "unknown_persons": int(r.wi9_unknown), "unknown_share_pct": float(r.unknown_share_pct)}
           for _, r in y2024.head(10).iterrows()]
unstable_states = sorted(jumps.state_abbr.unique().tolist())
top5_states = state_agg.head(5).state_abbr.tolist()
ca = {"national_unknown_series": [{"year": int(r.year), "unknown_persons": int(r.wi9_unknown),
                                   "unknown_share_pct": float(r.unknown_share_pct),
                                   "redacted_persons": int(r.wi7_redacted),
                                   "unknown_redacted_share_pct": float(r.unknown_redacted_share_pct)} for _, r in nat.iterrows()],
      "state_jump_rule": "consecutive years, both years at least 100 fatalities, absolute change in state unknown share >= 20 percentage points",
      "jumps_ge_20pp": {"n_state_years": int(len(jumps)), "n_states": int(jumps.state_abbr.nunique()),
                         "states": sorted(jumps.state_abbr.unique().tolist()), "jumps": jlist},
      "jumps_unknown_redacted_ge_20pp": {"n_state_years": int(len(jumps_r)),
                                          "n_states": int(jumps_r.state_abbr.nunique()),
                                          "states": sorted(jumps_r.state_abbr.unique().tolist())},
      "high_unknown_cells": hi_cells,
      "state_25y_unknown": {"top15": top_states,
                             "min_pct": round(float(state_agg.unknown_share_pct.min()), 2),
                             "median_pct": round(float(state_agg.unknown_share_pct.median()), 2),
                             "max_pct": round(float(state_agg.unknown_share_pct.max()), 2),
                             "top5_states": top5_states},
      "state_2024_top_unknown": top2024,
      "unstable_states_definition": "states with at least one qualifying unknown-share jump (>=20pp, both years >=100 fatalities)",
      "unstable_states": unstable_states,
      "anomaly_2002_fl": {"note": "one fatal record with WORK_INJ=8 (Not Applicable (Not A Fatality)) in Florida 2002, kept as separate category and excluded from codes 0/1/7/9", "record": anom[0]}}
check("jumps_56", 56, ca["jumps_ge_20pp"]["n_state_years"])
check("jumps_states_21", 21, ca["jumps_ge_20pp"]["n_states"])
check("jumps_unknown_redacted_57", 57, ca["jumps_unknown_redacted_ge_20pp"]["n_state_years"])
check("jumps_unknown_redacted_states_22", 22, ca["jumps_unknown_redacted_ge_20pp"]["n_states"])
check("jump_top_state_HI_2004", "HI", jlist[0]["state_abbr"])
check("jump_top_delta_-95.73", -95.73, jlist[0]["delta_pp"], 0.02)
check("jump_max_increase_CA_2024", "CA", jlist[4]["state_abbr"])
check("jump_max_increase_72.21", 72.21, jlist[4]["delta_pp"], 0.02)
check("high_unknown_cells_82", 82, hi_cells["unknown_ge_20pct"])
check("high_unknown_cells_31", 31, hi_cells["unknown_ge_50pct"])
check("high_unknown_cells_14", 14, hi_cells["unknown_ge_80pct"])
check("high_unknown_states_12", 12, hi_cells["states_with_any_ge_50pct"])
check("state_top_LA_30.44", 30.44, ca["state_25y_unknown"]["top15"][0]["unknown_share_pct"], 0.02)
check("state_top_TX_26.62", "TX", ca["state_25y_unknown"]["top15"][1]["state_abbr"])
check("state_top_NY_24.67", "NY", ca["state_25y_unknown"]["top15"][2]["state_abbr"])
check("state_median_2.28", 2.28, ca["state_25y_unknown"]["median_pct"], 0.02)
check("state2024_CA_76.21", 76.21, top2024[0]["unknown_share_pct"], 0.02)
check("state2024_CA_unknown_2954", 2954, top2024[0]["unknown_persons"])
check("state2024_WI_69.92", 69.92, top2024[2]["unknown_share_pct"], 0.02)
res["coding_audit"] = ca

# ================= D person composition =================
comp = {"overall_25y": [], "year_2024": [], "periods": {}, "period_chi_square": {}}
totals = per.groupby("per_typ_group").deaths.sum().to_dict()
tot_all = sum(totals.values())
for g in ["driver", "passenger", "pedestrian", "bicyclist", "other_nonmotorist", "other_unknown"]:
    k = int(totals.get(g, 0))
    lo, hi = wilson(k, tot_all)
    comp["overall_25y"].append({"group": g, "deaths": k, "share_pct": round(100*k/tot_all, 2),
                                "wilson_low_pct": lo, "wilson_high_pct": hi})
y24 = per[per.year == 2024].set_index("per_typ_group").deaths.to_dict()
t24 = sum(y24.values())
for g in ["driver", "passenger", "pedestrian", "bicyclist", "other_nonmotorist", "other_unknown"]:
    k = int(y24.get(g, 0)); lo, hi = wilson(k, t24)
    comp["year_2024"].append({"group": g, "deaths": k, "share_pct": round(100*k/t24, 2), "wilson_low_pct": lo, "wilson_high_pct": hi})
periods = {"2000_2009": (2000, 2009), "2010_2019": (2010, 2019), "2020_2024": (2020, 2024)}
groups6 = ["driver", "passenger", "pedestrian", "bicyclist", "other_nonmotorist", "other_unknown"]
mat6 = []
for pn, (a, b) in periods.items():
    sub = per[(per.year >= a) & (per.year <= b)].groupby("per_typ_group").deaths.sum().to_dict()
    tt = sum(sub.values())
    comp["periods"][pn] = {"total": int(tt), "counts": {g: int(sub.get(g, 0)) for g in groups6},
                           "shares_pct": {g: round(100*sub.get(g, 0)/tt, 2) for g in groups6}}
    mat6.append([sub.get(g, 0) for g in groups6])
chi6 = chi2_test(mat6)
groups4 = ["driver", "passenger", "pedestrian", "other"]
mat4 = [[sub.get("driver", 0), sub.get("passenger", 0), sub.get("pedestrian", 0),
         sub.get("bicyclist", 0) + sub.get("other_nonmotorist", 0) + sub.get("other_unknown", 0)]
        for sub in [per[(per.year >= a) & (per.year <= b)].groupby("per_typ_group").deaths.sum().to_dict() for _, (a, b) in periods.items()]]
chi4 = chi2_test(mat4)
comp["period_chi_square"] = {"three_by_six": chi6, "three_by_four_collapsed": chi4}
comp["pedestrian_trends"] = {
    "loglin_2000_2024": loglin(per[per.per_typ_group == "pedestrian"], "deaths", 2000, 2024),
    "loglin_2010_2024": loglin(per[per.per_typ_group == "pedestrian"], "deaths", 2010, 2024),
    "qpoisson_2000_2024": qpois(per[per.per_typ_group == "pedestrian"], "deaths", 2000, 2024),
    "qpoisson_2010_2024": qpois(per[per.per_typ_group == "pedestrian"], "deaths", 2010, 2024)}
comp["driver_share_trend"] = {
    "linear_2000_2024": lin(per[per.per_typ_group == "driver"], "share_pct", 2000, 2024),
    "linear_2010_2024": lin(per[per.per_typ_group == "driver"], "share_pct", 2010, 2024)}
sex = demo[demo.dimension == "sex"].groupby("category").deaths.sum().to_dict()
age = demo[demo.dimension == "age_group"].groupby("category").deaths.sum().to_dict()
comp["sex_25y"] = {k: {"deaths": int(v), "share_pct": round(100*v/tot_all, 2)} for k, v in sex.items()}
age_order = ["0-15", "16-24", "25-34", "35-44", "45-54", "55-64", "65-74", "75+", "unknown"]
comp["age_25y"] = {k: {"deaths": int(age.get(k, 0)), "share_pct": round(100*age.get(k, 0)/tot_all, 2)} for k in age_order}
s24 = demo[(demo.dimension == "sex") & (demo.year == 2024)].set_index("category").deaths.to_dict()
a24 = demo[(demo.dimension == "age_group") & (demo.year == 2024)].set_index("category").deaths.to_dict()
comp["sex_2024"] = {k: {"deaths": int(s24.get(k, 0)), "share_pct": round(100*s24.get(k, 0)/t24, 2)} for k in ["male", "female", "unknown"]}
comp["age_2024"] = {k: {"deaths": int(a24.get(k, 0)), "share_pct": round(100*a24.get(k, 0)/t24, 2)} for k in age_order}
check("comp_driver_19185", 19185, totals["driver"])
check("comp_driver_79.60", 79.60, round(100*totals["driver"]/tot_all, 2), 0.01)
check("comp_pedestrian_2669", 2669, totals["pedestrian"])
check("comp_pedestrian_11.07", 11.07, round(100*totals["pedestrian"]/tot_all, 2), 0.01)
check("comp_passenger_2025", 2025, totals["passenger"])
check("comp_passenger_8.40", 8.40, round(100*totals["passenger"]/tot_all, 2), 0.01)
check("comp_bicyclist_42", 42, totals["bicyclist"])
check("comp_other_nonmotorist_25", 25, totals["other_nonmotorist"])
check("comp_other_unknown_156", 156, totals["other_unknown"])
check("comp_2024_driver_653", 653, y24["driver"])
check("comp_2024_pedestrian_125", 125, y24["pedestrian"])
check("comp_2024_passenger_68", 68, y24["passenger"])
check("period_ped_2000_2009_9.90", 9.90, comp["periods"]["2000_2009"]["shares_pct"]["pedestrian"], 0.01)
check("period_ped_2010_2019_11.72", 11.72, comp["periods"]["2010_2019"]["shares_pct"]["pedestrian"], 0.01)
check("period_ped_2020_2024_12.44", 12.44, comp["periods"]["2020_2024"]["shares_pct"]["pedestrian"], 0.01)
check("period_pass_2000_2009_9.50", 9.50, comp["periods"]["2000_2009"]["shares_pct"]["passenger"], 0.01)
check("period_pass_2020_2024_7.42", 7.42, comp["periods"]["2020_2024"]["shares_pct"]["passenger"], 0.01)
check("period_chi6_df_10", 10, chi6["df"])
check("period_chi6_chi2_58.092", 58.092, chi6["chi2"], 0.01)
check("period_chi6_v_0.0347", 0.0347, chi6["cramers_v"], 0.0005)
check("period_chi4_df_6", 6, chi4["df"])
check("period_chi4_chi2_51.789", 51.789, chi4["chi2"], 0.01)
check("period_chi4_v_0.0328", 0.0328, chi4["cramers_v"], 0.0005)
check("ped_trend_2000_2024_0.457", 0.457, comp["pedestrian_trends"]["loglin_2000_2024"]["annual_pct"], 0.002)
check("ped_trend_2000_2024_p_0.247", 0.247, comp["pedestrian_trends"]["loglin_2000_2024"]["p"], 0.001)
check("ped_trend_2010_2024_1.380", 1.380, comp["pedestrian_trends"]["loglin_2010_2024"]["annual_pct"], 0.002)
check("driver_share_trend_2000_-0.0279", -0.0279, comp["driver_share_trend"]["linear_2000_2024"]["slope_pp_per_year"], 0.0005)
check("driver_share_trend_2010_-0.1487", -0.1487, comp["driver_share_trend"]["linear_2010_2024"]["slope_pp_per_year"], 0.0005)
check("sex_male_22251", 22251, sex["male"])
check("sex_male_92.32", 92.32, round(100*sex["male"]/tot_all, 2), 0.01)
check("sex_female_1838", 1838, sex["female"])
check("age_35_64_sum_15660", 15660, age["35-44"] + age["45-54"] + age["55-64"])
check("age_45_54_5705", 5705, age["45-54"])
check("age_unknown_11", 11, age["unknown"])
res["composition"] = comp

# ================= E geography 2015-2024 =================
FUNC_LABEL = {"1": "Interstate", "2": "Other Freeways and Expressways", "3": "Other Principal Arterial",
              "4": "Minor Arterial", "5": "Major Collector", "6": "Minor Collector", "7": "Local",
              "96": "Trafficway Not in State Inventory", "98": "Not Reported", "99": "Unknown"}
RUR_LABEL = {"1": "Rural", "2": "Urban", "6": "Trafficway Not in State Inventory", "8": "Not Reported", "9": "Unknown"}
LIGHT_LABEL = {"1": "Daylight", "2": "Dark - Not Lighted", "3": "Dark - Lighted", "4": "Dawn", "5": "Dusk",
               "6": "Dark - Unknown Lighting", "7": "Other", "8": "Not Reported", "9": "Reported as Unknown"}
dim_labels = {"func_sys": FUNC_LABEL, "rur_urb": RUR_LABEL, "light_cond": LIGHT_LABEL}
geores = {}
for dim in ["func_sys", "rur_urb", "light_cond"]:
    sub = geo[geo.dimension == dim].copy()
    sub["code"] = sub["code"].astype(str)
    agg = sub.groupby("code")[["wi1_crashes", "all_crashes"]].sum().reset_index()
    agg["label"] = agg.code.map(dim_labels[dim])
    tot_wi = int(agg.wi1_crashes.sum()); tot_all = int(agg.all_crashes.sum())
    rows = []
    for _, r in agg.sort_values("code").iterrows():
        k = int(r.wi1_crashes); n = int(r.all_crashes)
        lo, hi = wilson(k, tot_wi)
        rows.append({"code": r.code, "label": r.label, "wi1_crashes": k, "wi1_share_pct": round(100*k/tot_wi, 2),
                     "wi1_wilson_low_pct": lo, "wi1_wilson_high_pct": hi,
                     "all_crashes": n, "all_share_pct": round(100*n/tot_all, 2)})
    # chi-square wi1 vs all across codes
    table = [[int(r.wi1_crashes), int(r.all_crashes)] for _, r in agg.iterrows() if (r.wi1_crashes + r.all_crashes) > 0]
    chi = chi2_test(table)
    sub24 = geo[(geo.dimension == dim) & (geo.year == 2024)].copy()
    sub24["code"] = sub24["code"].astype(str)
    a24 = sub24.groupby("code")[["wi1_crashes", "all_crashes"]].sum().reset_index()
    t_w24 = int(a24.wi1_crashes.sum()); t_a24 = int(a24.all_crashes.sum())
    rows24 = []
    for _, r in a24.sort_values("code").iterrows():
        rows24.append({"code": r.code, "label": dim_labels[dim].get(r.code, r.code),
                       "wi1_crashes": int(r.wi1_crashes), "wi1_share_pct": round(100*r.wi1_crashes/t_w24, 2) if t_w24 else 0,
                       "all_crashes": int(r.all_crashes), "all_share_pct": round(100*r.all_crashes/t_a24, 2) if t_a24 else 0})
    geores[dim] = {"total_wi1_crashes": tot_wi, "total_all_crashes": tot_all, "by_code_2015_2024": rows,
                   "chi_square_wi1_vs_all": chi, "year_2024": {"total_wi1_crashes": t_w24, "total_all_crashes": t_a24, "by_code": rows24}}
rr = {r["code"]: r for r in geores["rur_urb"]["by_code_2015_2024"]}
fn = {r["code"]: r for r in geores["func_sys"]["by_code_2015_2024"]}
r24 = {r["code"]: r for r in geores["rur_urb"]["year_2024"]["by_code"]}
f24 = {r["code"]: r for r in geores["func_sys"]["year_2024"]["by_code"]}
check("geo_rural_5818", 5818, rr["1"]["wi1_crashes"])
check("geo_rural_64.62", 64.62, rr["1"]["wi1_share_pct"], 0.02)
check("geo_urban_3149", 3149, rr["2"]["wi1_crashes"])
check("geo_urban_34.98", 34.98, rr["2"]["wi1_share_pct"], 0.02)
check("geo_all_rural_42.56", 42.56, rr["1"]["all_share_pct"], 0.02)
check("geo_all_urban_57.02", 57.02, rr["2"]["all_share_pct"], 0.02)
check("geo_interstate_2998", 2998, fn["1"]["wi1_crashes"])
check("geo_interstate_33.30", 33.30, fn["1"]["wi1_share_pct"], 0.02)
check("geo_all_interstate_12.50", 12.50, fn["1"]["all_share_pct"], 0.02)
check("geo_2024_rural_517", 517, r24["1"]["wi1_crashes"])
check("geo_2024_rural_63.83", 63.83, r24["1"]["wi1_share_pct"], 0.02)
check("geo_2024_urban_285", 285, r24["2"]["wi1_crashes"])
check("geo_2024_interstate_253", 253, f24["1"]["wi1_crashes"])
check("geo_2024_interstate_31.23", 31.23, f24["1"]["wi1_share_pct"], 0.02)
check("geo_chi_func_3455.985", 3455.985, geores["func_sys"]["chi_square_wi1_vs_all"]["chi2"], 0.01)
check("geo_chi_rur_1753.597", 1753.597, geores["rur_urb"]["chi_square_wi1_vs_all"]["chi2"], 0.01)
check("geo_chi_light_1403.830", 1403.830, geores["light_cond"]["chi_square_wi1_vs_all"]["chi2"], 0.01)
check("geo_v_func_0.0970", 0.0970, geores["func_sys"]["chi_square_wi1_vs_all"]["cramers_v"], 0.0005)
check("geo_v_rur_0.0691", 0.0691, geores["rur_urb"]["chi_square_wi1_vs_all"]["cramers_v"], 0.0005)
res["geography_2015_2024"] = geores

# ================= F sensitivity =================
sens = {}
def spec_trends(d, label, note):
    out = {"label": label, "note": note, "years_used": [int(x) for x in sorted(d.year.unique())]}
    if len(d) >= 5:
        out["loglin_full_period"] = loglin(d, "wi1_persons", 2000, 2024)
        out["loglin_mar_full_period"] = loglin(d, "mar_adjusted_count", 2000, 2024)
        out["loglin_since_2010"] = loglin(d, "wi1_persons", 2010, 2024)
        out["loglin_mar_since_2010"] = loglin(d, "mar_adjusted_count", 2010, 2024)
        # backward-compatible aliases used in early checks / text
        out["loglin_2000_2024"] = out["loglin_full_period"]
        out["loglin_mar_2000_2024"] = out["loglin_mar_full_period"]
        out["loglin_2010_2024"] = out["loglin_since_2010"]
        out["loglin_mar_2010_2024"] = out["loglin_mar_since_2010"]
    return out
sens["exclude_2020_2021"] = spec_trends(nat[~nat.year.isin([2020, 2021])], "exclude 2020-2021", "drop pandemic years")
sens["exclude_2024"] = spec_trends(nat[nat.year != 2024], "exclude 2024", "drop latest year with high unknown share")
sens["exclude_2020_2021_2024"] = spec_trends(nat[~nat.year.isin([2020, 2021, 2024])], "exclude 2020-2021 and 2024", "drop pandemic years and latest year")
sens["exclude_2000"] = spec_trends(nat[nat.year != 2000], "exclude 2000", "drop year with highest unknown share 17.02%")
sens["window_2010_2019"] = spec_trends(nat[(nat.year >= 2010) & (nat.year <= 2019)], "2010-2019 only", "pre-pandemic window")
# state-level exclusions: aggregate retained state-years
def state_sens(mask_states=None, drop_high_cells=False):
    s = st.copy()
    if mask_states is not None:
        s = s[~s.state_abbr.isin(mask_states)]
    if drop_high_cells:
        s = s[s.unknown_redacted_share_pct < 20]
    agg = s.groupby("year").agg(wi1_persons=("wi1_persons", "sum"), all_fatalities=("all_fatalities", "sum"),
                                 mar_adjusted_count=("mar_adjusted_count", "sum")).reset_index()
    return agg
s_high = state_sens(drop_high_cells=True)
sens["drop_unknown_redacted_ge_20_state_years"] = spec_trends(s_high, "drop state-years with unknown+redacted >= 20%",
    "state-year cells with unclassified share >=20% removed; remaining state-years aggregated; totals are not national totals")
s_unst = state_sens(mask_states=set(unstable_states))
sens["drop_unstable_states"] = spec_trends(s_unst, "drop 21 states with >=20pp unknown-share jump",
    "drop states ever showing a qualifying unknown-share jump; remaining 30 states aggregated")
s_top5 = state_sens(mask_states=set(top5_states))
sens["drop_top5_unknown_states"] = spec_trends(s_top5, "drop top-5 unknown-share states (LA, TX, NY, VA, GA)",
    "drop five states with highest 25-year unknown share; remaining 46 states aggregated")
res["sensitivity"] = sens
check("sens_exclude_2020_2021_n_23", 23, sens["exclude_2020_2021"]["loglin_2000_2024"]["n"])
check("sens_exclude_2024_n_24", 24, sens["exclude_2024"]["loglin_2000_2024"]["n"])
check("sens_exclude_2000_n_24", 24, sens["exclude_2000"]["loglin_2000_2024"]["n"])
check("sens_2010_2019_n_10", 10, sens["window_2010_2019"]["loglin_2010_2024"]["n"])
check("sens_drop_unstable_states_30", 30, int(st[~st.state_abbr.isin(unstable_states)].state_abbr.nunique()))
check("sens_drop_top5_states_46", 46, int(st[~st.state_abbr.isin(top5_states)].state_abbr.nunique()))
check("sens_exclude_2020_2021_-0.639", -0.639, sens["exclude_2020_2021"]["loglin_full_period"]["annual_pct"], 0.002)
check("sens_exclude_2020_2021_p_0.015", 0.015, sens["exclude_2020_2021"]["loglin_full_period"]["p"], 0.001)
check("sens_exclude_2024_-0.694", -0.694, sens["exclude_2024"]["loglin_full_period"]["annual_pct"], 0.002)
check("sens_exclude_2024_2010_1.089", 1.089, sens["exclude_2024"]["loglin_since_2010"]["annual_pct"], 0.002)
check("sens_exclude_2000_-0.690", -0.690, sens["exclude_2000"]["loglin_full_period"]["annual_pct"], 0.002)
check("sens_drop_high_cells_-0.368", -0.368, sens["drop_unknown_redacted_ge_20_state_years"]["loglin_full_period"]["annual_pct"], 0.002)
check("sens_drop_high_cells_p_0.220", 0.220, sens["drop_unknown_redacted_ge_20_state_years"]["loglin_full_period"]["p"], 0.001)
check("sens_drop_unstable_states_-0.794", -0.794, sens["drop_unstable_states"]["loglin_full_period"]["annual_pct"], 0.002)
check("sens_drop_top5_-0.998", -0.998, sens["drop_top5_unknown_states"]["loglin_full_period"]["annual_pct"], 0.002)
check("slope_diff_2010_wi1_all_0.01231", 0.01231, nb["slope_differences"]["2010_2024"]["wi1_vs_all_fatalities"]["diff_log_units_per_year"], 0.0001)
check("slope_diff_2010_wi1_all_p_0.036", 0.036, nb["slope_differences"]["2010_2024"]["wi1_vs_all_fatalities"]["p"], 0.001)
check("slope_diff_2000_wi1_all_p_0.267", 0.267, nb["slope_differences"]["2000_2024"]["wi1_vs_all_fatalities"]["p"], 0.001)

# ================= G external anchoring =================
a2010 = nat[nat.year == 2010].iloc[0]
a1114 = nat[(nat.year >= 2011) & (nat.year <= 2014)]
drivers_1114 = int(per[(per.per_typ_group == "driver") & (per.year >= 2011) & (per.year <= 2014)].deaths.sum())
by = ext["byler_2016_2010"]; ra = ext["rodriguez_acosta_2025_2011_2014"]
coverage_2010 = 100.0 * a2010.wi1_persons / by["matched_to_fars"]
factor_2010 = by["matched_to_fars"] / a2010.wi1_persons
coverage_1114_w = 100.0 * int(a1114.wi1_persons.sum()) / ra["matched_workers"]
coverage_1114_c = 100.0 * int(a1114.wi1_crashes.sum()) / ra["matched_crashes"]
factor_w = ra["matched_workers"] / int(a1114.wi1_persons.sum())
factor_c = ra["matched_crashes"] / int(a1114.wi1_crashes.sum())
total_wi1 = int(nat.wi1_persons.sum())
anchor = {
    "byler_2016_2010": {
        "fars_2010_wi1_persons": int(a2010.wi1_persons), "fars_2010_wi1_crashes": int(a2010.wi1_crashes),
        "cfoi_highway_transport_cases": by["cfoi_highway_transport_cases"],
        "matched_to_fars": by["matched_to_fars"], "matched_share_of_cfoi_pct": by["matched_pct"],
        "single_source_coverage_pct": round(coverage_2010, 2),
        "undercount_factor_exact": round(factor_2010, 4),
        "undercount_factor_rounded": 1.223,
        "corrected_25y_exact": round(total_wi1 * factor_2010, 1),
        "corrected_25y_using_rounded_factor": round(total_wi1 * 1.223, 1)},
    "rodriguez_acosta_2025_2011_2014": {
        "fars_2011_2014_wi1_persons": int(a1114.wi1_persons.sum()),
        "fars_2011_2014_wi1_crashes": int(a1114.wi1_crashes.sum()),
        "matched_workers": ra["matched_workers"], "matched_crashes": ra["matched_crashes"],
        "matched_drivers": ra["matched_drivers"],
        "single_source_coverage_workers_pct": round(coverage_1114_w, 2),
        "single_source_coverage_crashes_pct": round(coverage_1114_c, 2),
        "undercount_factor_workers_exact": round(factor_w, 4),
        "undercount_factor_crashes_exact": round(factor_c, 4),
        "undercount_factor_workers_rounded": 1.149,
        "corrected_25y_workers_exact": round(total_wi1 * factor_w, 1),
        "corrected_25y_workers_using_rounded_factor": round(total_wi1 * 1.149, 1),
        "fars_2011_2014_drivers": drivers_1114,
        "fars_2011_2014_driver_share_pct": round(100.0 * drivers_1114 / int(a1114.wi1_persons.sum()), 2),
        "matched_driver_share_pct": ra["driver_share_matched_pct"]},
    "corrected_25y_range_exact": [round(total_wi1 * factor_w, 1), round(total_wi1 * factor_2010, 1)],
    "corrected_25y_range_rounded_factor": [round(total_wi1 * 1.149, 1), round(total_wi1 * 1.223, 1)],
    "note": "Anchor numbers are abstract-level from published matched CFOI-FARS studies; single-source capture ratios assume constant capture over 2000-2024 and serve only as order-of-magnitude calibration."
}
check("anchor_2010_wi1_779", 779, anchor["byler_2016_2010"]["fars_2010_wi1_persons"])
check("anchor_2010_coverage_81.74", 81.74, anchor["byler_2016_2010"]["single_source_coverage_pct"], 0.02)
check("anchor_2010_factor_1.2234", 1.2234, anchor["byler_2016_2010"]["undercount_factor_exact"], 0.001)
check("anchor_1114_persons_3535", 3535, anchor["rodriguez_acosta_2025_2011_2014"]["fars_2011_2014_wi1_persons"])
check("anchor_1114_crashes_3368", 3368, anchor["rodriguez_acosta_2025_2011_2014"]["fars_2011_2014_wi1_crashes"])
check("anchor_1114_coverage_workers_87.07", 87.07, anchor["rodriguez_acosta_2025_2011_2014"]["single_source_coverage_workers_pct"], 0.02)
check("anchor_1114_coverage_crashes_88.12", 88.12, anchor["rodriguez_acosta_2025_2011_2014"]["single_source_coverage_crashes_pct"], 0.02)
check("anchor_1114_drivers_2822", 2822, anchor["rodriguez_acosta_2025_2011_2014"]["fars_2011_2014_drivers"])
check("anchor_1114_driver_share_79.83", 79.83, anchor["rodriguez_acosta_2025_2011_2014"]["fars_2011_2014_driver_share_pct"], 0.02)
check("anchor_matched_driver_share_88.20", 88.20, anchor["rodriguez_acosta_2025_2011_2014"]["matched_driver_share_pct"], 0.02)
check("anchor_corrected_exact_high_29485.5", 29485.5, anchor["byler_2016_2010"]["corrected_25y_exact"], 0.1)
check("anchor_corrected_exact_low_27681.5", 27681.5, anchor["rodriguez_acosta_2025_2011_2014"]["corrected_25y_workers_exact"], 0.1)
res["external_anchoring"] = anchor

# ================= assertions summary =================
passed = sum(1 for a in ASSERTS if a["pass"])
res["assertions"] = ASSERTS
res["assertion_summary"] = {"total": len(ASSERTS), "passed": passed, "failed": len(ASSERTS) - passed}
with open(os.path.join(S2, "results_stage2.json"), "w", encoding="utf-8") as fh:
    json.dump(res, fh, ensure_ascii=False, indent=1)

print("ASSERTIONS", len(ASSERTS), "passed", passed, "failed", len(ASSERTS) - passed)
for a in ASSERTS:
    if not a["pass"]:
        print("FAIL", a["name"], "expected", a["expected"], "actual", a["actual"])
print("== trends ==")
for k in ["wi1_persons", "mar_adjusted_count", "all_fatalities"]:
    for w in ["2000_2024", "2010_2024", "2000_2019", "2000_2009", "2010_2019", "2020_2024"]:
        print(k, w, t[k][w]["annual_pct"], t[k][w]["p"])
print("== slope differences ==")
print(json.dumps(nb["slope_differences"], ensure_ascii=False, indent=1))
print("== sensitivity ==")
for k, v in sens.items():
    print(k, "n2000", v.get("loglin_2000_2024", {}).get("annual_pct"), "p", v.get("loglin_2000_2024", {}).get("p"),
          "n2010", v.get("loglin_2010_2024", {}).get("annual_pct"), "p", v.get("loglin_2010_2024", {}).get("p"))
print("== composition chi ==")
print(json.dumps(comp["period_chi_square"], ensure_ascii=False))
print("ped trends", json.dumps(comp["pedestrian_trends"], ensure_ascii=False))
print("driver share trend", json.dumps(comp["driver_share_trend"], ensure_ascii=False))
print("== geo chi ==")
for d in geores:
    print(d, geores[d]["chi_square_wi1_vs_all"])
print("== anchors ==")
print(json.dumps(anchor, ensure_ascii=False, indent=1))
