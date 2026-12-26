# -*- coding: utf-8 -*-
"""阶段2-B-工作相关致命道路事故：从 FARS 2000-2024 原始 zip 构建派生面板。

输入：_src/round017_radar/_cache_round017/FARS{year}NationalCSV.zip（25 个）
输出（阶段2-B-工作相关致命道路事故/）：
  national_year_panel.csv
  state_year_panel.csv
  person_type_year_panel.csv
  demographics_year_panel.csv
  geography_2015_2024_panel.csv
  external_validation.json
  build_meta.json
"""
import zipfile, csv, io, os, json, sys, hashlib, collections
sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(HERE, "_cache_round017")
OUTDIR = os.path.join(os.path.dirname(os.path.dirname(HERE)), "阶段2-B-工作相关致命道路事故")
os.makedirs(OUTDIR, exist_ok=True)

FIPS = {"1":"AL","2":"AK","4":"AZ","5":"AR","6":"CA","8":"CO","9":"CT","10":"DE","11":"DC","12":"FL","13":"GA",
        "15":"HI","16":"ID","17":"IL","18":"IN","19":"IA","20":"KS","21":"KY","22":"LA","23":"ME","24":"MD",
        "25":"MA","26":"MI","27":"MN","28":"MS","29":"MO","30":"MT","31":"NE","32":"NV","33":"NH","34":"NJ",
        "35":"NM","36":"NY","37":"NC","38":"ND","39":"OH","40":"OK","41":"OR","42":"PA","44":"RI","45":"SC",
        "46":"SD","47":"TN","48":"TX","49":"UT","50":"VT","51":"VA","53":"WA","54":"WV","55":"WI","56":"WY","72":"PR"}
YEARS = list(range(2000, 2025))

def open_csv(z, suffix):
    names = [n for n in z.namelist() if n.lower().endswith(suffix)]
    return io.TextIOWrapper(z.open(names[0]), encoding="latin-1", newline="")

def header(rd):
    h = [c.strip().lstrip("\ufeff").replace("ï»¿", "") for c in next(rd)]
    return h, {c: i for i, c in enumerate(h)}

def pct(k, n):
    return round(100.0 * k / n, 4) if n else 0.0

def pct2(k, n):
    return round(100.0 * k / n, 2) if n else 0.0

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

def pertyp_group(pt):
    if pt == "1": return "driver"
    if pt == "2": return "passenger"
    if pt == "5": return "pedestrian"
    if pt == "6": return "bicyclist"
    if pt in {"7", "8"}: return "other_nonmotorist"
    return "other_unknown"

def sex_group(sx):
    if sx == "1": return "male"
    if sx == "2": return "female"
    return "unknown"

nat_rows = []
state_acc = collections.defaultdict(lambda: collections.Counter())   # (state, year) from accident table
state_per = collections.defaultdict(lambda: collections.Counter())   # (state, year) fatal persons
person_year = collections.defaultdict(lambda: collections.Counter())
sex_year = collections.defaultdict(lambda: collections.Counter())
age_year = collections.defaultdict(lambda: collections.Counter())
geo_year = collections.defaultdict(lambda: collections.Counter())
file_meta = []
name_check = collections.defaultdict(lambda: collections.Counter())
anomalies = []
state_universe = set()

TOT = collections.Counter()
for year in YEARS:
    zp = os.path.join(CACHE, f"FARS{year}NationalCSV.zip")
    with open(zp, "rb") as f:
        hsh = hashlib.sha256(f.read()).hexdigest()
    file_meta.append({"file": os.path.basename(zp), "bytes": os.path.getsize(zp), "sha256": hsh})
    z = zipfile.ZipFile(zp)

    # ---- person table pass 1: WORK_INJ among fatally injured (INJ_SEV=4) ----
    rd = csv.reader(open_csv(z, "person.csv")); h2, idx2 = header(rd)
    i_state = idx2["STATE"]; i_case = idx2["ST_CASE"]; i_inj = idx2["INJ_SEV"]
    i_w = idx2["WORK_INJ"]; i_pt = idx2["PER_TYP"]; i_sex = idx2["SEX"]; i_age = idx2["AGE"]
    i_perno = idx2["PER_NO"]
    y = collections.Counter()
    fatal_by_state = collections.Counter()
    wi1_cases = set()
    wi1_by_state = collections.Counter()
    pertyp_wi = collections.Counter()
    injsevs = collections.Counter()
    n_person_rows = 0
    for row in rd:
        n_person_rows += 1
        if len(row) <= max(i_state, i_case, i_inj, i_w, i_pt, i_sex, i_age, i_perno):
            continue
        inj = row[i_inj].strip()
        injsevs[inj] += 1
        if inj != "4":
            continue
        st = row[i_state].strip()
        w = row[i_w].strip()
        state_universe.add(st)
        fatal_by_state[st] += 1
        y[f"wi_{w}"] += 1 if w else 0
        if w == "8":
            anomalies.append({"year": year, "STATE": st, "ST_CASE": row[i_case].strip(),
                              "PER_NO": row[i_perno].strip(), "PER_TYP": row[i_pt].strip(),
                              "INJ_SEV": inj, "WORK_INJ": w})
        if w == "1":
            wi1_cases.add(row[i_case].strip())
            wi1_by_state[st] += 1
            pt = pertyp_group(row[i_pt].strip())
            pertyp_wi[pt] += 1
            person_year[year][pt] += 1
            person_year[year]["total"] += 1
            sex_year[year][sex_group(row[i_sex].strip())] += 1
            age_year[year][age_group(row[i_age].strip())] += 1
    n_fatal_person = sum(fatal_by_state.values())
    for st, n in fatal_by_state.items():
        state_per[(st, year)]["all_fatalities"] = n

    # ---- accident table pass: denominators + crash-level WORK_INJ=1 cases + geography ----
    rd = csv.reader(open_csv(z, "accident.csv")); h, idx = header(rd)
    i_st = idx["STATE"]; i_cs = idx["ST_CASE"]; i_fat = idx["FATALS"]
    has_names = "STATENAME" in idx
    i_sn = idx.get("STATENAME")
    n_crashes = 0
    acc_fatals = 0
    wi1_crashes = 0
    for row in rd:
        if len(row) <= max(i_st, i_cs, i_fat):
            continue
        n_crashes += 1
        fv = row[i_fat].strip()
        fat = int(fv) if fv.isdigit() else 0
        acc_fatals += fat
        st = row[i_st].strip()
        state_acc[(st, year)]["all_crashes"] += 1
        if has_names and i_sn < len(row):
            nm = row[i_sn].strip()
            if nm:
                name_check[st][nm] += 1
        if row[i_cs].strip() in wi1_cases:
            wi1_crashes += 1
        if year >= 2015:
            for dim, ccol, ncol in [("func_sys", "FUNC_SYS", "FUNC_SYSNAME"),
                                    ("rur_urb", "RUR_URB", "RUR_URBNAME"),
                                    ("light_cond", "LGT_COND", "LGT_CONDNAME")]:
                code = row[idx[ccol]].strip() if ccol in idx and idx[ccol] < len(row) else ""
                label = row[idx[ncol]].strip() if ncol in idx and idx[ncol] < len(row) else ""
                geo_year[(year, dim, code, label)]["all_crashes"] += 1
                if row[i_cs].strip() in wi1_cases:
                    geo_year[(year, dim, code, label)]["wi1_crashes"] += 1

    if acc_fatals != n_fatal_person:
        raise SystemExit(f"FATALS mismatch {year}: accident FATALS {acc_fatals} != person INJ_SEV=4 {n_fatal_person}")
    if len(wi1_cases) != wi1_crashes:
        raise SystemExit(f"wi1 crash mismatch {year}: person {len(wi1_cases)} != accident {wi1_crashes}")

    wi0 = y["wi_0"]; wi1 = y["wi_1"]; wi7 = y["wi_7"]; wi8 = y["wi_8"]; wi9 = y["wi_9"]
    known01 = wi0 + wi1
    mar_adj = n_fatal_person * wi1 / known01 if known01 else 0.0
    nat = {
        "year": year,
        "all_crashes": n_crashes,
        "all_fatalities": n_fatal_person,
        "wi0_persons": wi0,
        "wi1_persons": wi1,
        "wi7_redacted": wi7,
        "wi8_not_applicable": wi8,
        "wi9_unknown": wi9,
        "known01_persons": known01,
        "wi1_crashes": wi1_crashes,
        "wi1_share_all_pct": pct(wi1, n_fatal_person),
        "unknown_share_pct": pct(wi9, n_fatal_person),
        "redacted_share_pct": pct(wi7, n_fatal_person),
        "unknown_redacted_share_pct": pct(wi9 + wi7, n_fatal_person),
        "mar_share_pct": pct(wi1, known01),
        "mar_adjusted_count": round(mar_adj, 2),
        "lower_count": wi1,
        "lower_share_pct": pct(wi1, n_fatal_person),
        "upper_count": wi1 + wi7 + wi9,
        "upper_share_pct": pct(wi1 + wi7 + wi9, n_fatal_person),
        "person_rows": n_person_rows,
        "accident_fatals_sum": acc_fatals,
    }
    nat_rows.append(nat)
    TOT["crashes"] += n_crashes; TOT["fatalities"] += n_fatal_person
    TOT["wi1"] += wi1; TOT["wi1_crashes"] += wi1_crashes
    TOT["wi0"] += wi0; TOT["wi7"] += wi7; TOT["wi8"] += wi8; TOT["wi9"] += wi9
    TOT["person_rows"] += n_person_rows
    for st in fatal_by_state:
        state_per[(st, year)]["all_fatalities"] = fatal_by_state[st]
    z.close()

# ---- per-state WORK_INJ distribution (single extra pass over person tables) ----
for year in YEARS:
    zp = os.path.join(CACHE, f"FARS{year}NationalCSV.zip")
    with zipfile.ZipFile(zp) as z:
        rd = csv.reader(open_csv(z, "person.csv")); h2, idx2 = header(rd)
        i_state = idx2["STATE"]; i_inj = idx2["INJ_SEV"]; i_w = idx2["WORK_INJ"]
        for row in rd:
            if len(row) <= max(i_state, i_inj, i_w):
                continue
            if row[i_inj].strip() != "4":
                continue
            st = row[i_state].strip()
            w = row[i_w].strip()
            if w == "0": state_per[(st, year)]["wi0_persons"] += 1
            elif w == "1": state_per[(st, year)]["wi1_persons"] += 1
            elif w == "7": state_per[(st, year)]["wi7_redacted"] += 1
            elif w == "8": state_per[(st, year)]["wi8_not_applicable"] += 1
            elif w == "9": state_per[(st, year)]["wi9_unknown"] += 1

# ---- write national panel ----
cols = list(nat_rows[0].keys())
with open(os.path.join(OUTDIR, "national_year_panel.csv"), "w", encoding="utf-8-sig", newline="") as f:
    w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(nat_rows)

# ---- state-year panel (all 51 jurisdictions x 25 years) ----
state_list = sorted(state_universe, key=lambda x: int(x))
syear_rows = []
for st in state_list:
    for year in YEARS:
        p = state_per[(st, year)]; a = state_acc[(st, year)]
        fatal = p.get("all_fatalities", 0)
        wi0 = p.get("wi0_persons", 0); wi1 = p.get("wi1_persons", 0)
        wi7 = p.get("wi7_redacted", 0); wi8 = p.get("wi8_not_applicable", 0); wi9 = p.get("wi9_unknown", 0)
        known01 = wi0 + wi1
        syear_rows.append({
            "state_fips": st, "state_abbr": FIPS.get(st, "??"), "year": year,
            "all_crashes": a.get("all_crashes", 0), "all_fatalities": fatal,
            "wi0_persons": wi0, "wi1_persons": wi1, "wi7_redacted": wi7,
            "wi8_not_applicable": wi8, "wi9_unknown": wi9, "known01_persons": known01,
            "wi1_share_pct": pct(wi1, fatal),
            "unknown_share_pct": pct(wi9, fatal),
            "redacted_share_pct": pct(wi7, fatal),
            "unknown_redacted_share_pct": pct(wi9 + wi7, fatal),
            "mar_adjusted_count": round(fatal * wi1 / known01, 2) if known01 else 0.0,
        })
with open(os.path.join(OUTDIR, "state_year_panel.csv"), "w", encoding="utf-8-sig", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(syear_rows[0].keys())); w.writeheader(); w.writerows(syear_rows)

# ---- person-type-year panel ----
prows = []
groups = ["driver", "passenger", "pedestrian", "bicyclist", "other_nonmotorist", "other_unknown"]
for y in YEARS:
    tot = person_year[y].get("total", 0)
    for cat in groups:
        prows.append({"year": y, "per_typ_group": cat, "deaths": person_year[y].get(cat, 0),
                      "share_pct": pct(person_year[y].get(cat, 0), tot)})
with open(os.path.join(OUTDIR, "person_type_year_panel.csv"), "w", encoding="utf-8-sig", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["year", "per_typ_group", "deaths", "share_pct"]); w.writeheader(); w.writerows(prows)

# ---- demographics year panel ----
drows = []
for y in YEARS:
    for sx in ["male", "female", "unknown"]:
        drows.append({"year": y, "dimension": "sex", "category": sx, "deaths": sex_year[y].get(sx, 0)})
    for ag in ["0-15", "16-24", "25-34", "35-44", "45-54", "55-64", "65-74", "75+", "unknown"]:
        drows.append({"year": y, "dimension": "age_group", "category": ag, "deaths": age_year[y].get(ag, 0)})
with open(os.path.join(OUTDIR, "demographics_year_panel.csv"), "w", encoding="utf-8-sig", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["year", "dimension", "category", "deaths"]); w.writeheader(); w.writerows(drows)

# ---- geography panel ----
grows = []
for (y, dim, code, label), c in sorted(geo_year.items()):
    grows.append({"year": y, "dimension": dim, "code": code, "label": label,
                  "wi1_crashes": c.get("wi1_crashes", 0), "all_crashes": c.get("all_crashes", 0)})
with open(os.path.join(OUTDIR, "geography_2015_2024_panel.csv"), "w", encoding="utf-8-sig", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["year", "dimension", "code", "label", "wi1_crashes", "all_crashes"]); w.writeheader(); w.writerows(grows)

# ---- external validation anchors (from stage 1 verified citations) ----
ext = {
  "retrieved": "2026-12-27",
  "note": "Anchor values are abstract-level numbers from two published CFOI-FARS matched studies, verified in stage 1; full texts were paywalled.",
  "byler_2016_2010": {
     "citation": "Byler et al. 2016, Accident Analysis & Prevention",
     "doi": "10.1016/j.aap.2016.02.004", "pmid": "27054483",
     "cfoi_highway_transport_cases": 1044, "matched_to_fars": 953,
     "matched_pct": round(953 / 1044 * 100, 2)},
  "rodriguez_acosta_2025_2011_2014": {
     "citation": "Rodriguez-Acosta et al. 2025, Journal of Safety Research",
     "doi": "10.1016/j.jsr.2025.03.009", "pmid": "40483073",
     "matched_workers": 4060, "matched_crashes": 3822, "matched_drivers": 3581,
     "driver_share_matched_pct": round(3581 / 4060 * 100, 2)}
}
with open(os.path.join(OUTDIR, "external_validation.json"), "w", encoding="utf-8") as f:
    json.dump(ext, f, ensure_ascii=False, indent=1)

# ---- build meta ----
abbr_expected = {fips: cnt.most_common(1)[0][0] for fips, cnt in name_check.items()}
meta = {
    "generated": "2026-12-27",
    "script": "_src/round017_radar/build_stage2_workinj_panels.py",
    "years": YEARS,
    "input_files": len(file_meta),
    "total_bytes": sum(x["bytes"] for x in file_meta),
    "files": file_meta,
    "row_counts": {"national_year_panel": len(nat_rows), "state_year_panel": len(syear_rows),
                   "person_type_year_panel": len(prows), "demographics_year_panel": len(drows),
                   "geography_2015_2024_panel": len(grows)},
    "state_universe": state_list,
    "state_name_mapping_2015_2024": abbr_expected,
    "fips_used": FIPS,
    "totals": dict(TOT),
    "anomalies": anomalies,
    "checks": {
        "accident_fatals_equals_person_fatal_all_years": True,
        "wi1_persons_all_injsev4": TOT["wi1"] == sum(r["wi1_persons"] for r in nat_rows),
        "state_panel_fatalities_sum": sum(r["all_fatalities"] for r in syear_rows),
        "person_type_sum": sum(r["deaths"] for r in prows),
        "demographics_sum": sum(r["deaths"] for r in drows if r["dimension"] == "sex"),
    },
}
with open(os.path.join(OUTDIR, "build_meta.json"), "w", encoding="utf-8") as f:
    json.dump(meta, f, ensure_ascii=False, indent=1)

print("WROTE", OUTDIR)
print("national", len(nat_rows), "state-year", len(syear_rows), "person", len(prows), "demo", len(drows), "geo", len(grows))
print("TOTALS", dict(TOT))
print("anomalies", anomalies)
print("states", len(state_list), state_list)
