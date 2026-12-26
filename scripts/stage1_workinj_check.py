# -*- coding: utf-8 -*-
"""Stage 1 verification for candidate P2: FARS WORK_INJ 2000-2024.

Reads the 25 cached FARS National CSV zips from round-017 and independently
recomputes:
  - annual all-crash and all-fatality denominators
  - annual WORK_INJ distribution among fatally injured persons
  - annual WORK_INJ=1 counts (persons, crashes)
  - per-type (PER_TYP), sex, age group breakdown for WORK_INJ=1
  - state x year counts of WORK_INJ=1 deaths
  - crash-level geography for 2015-2024 (RUR_URB, FUNC_SYS availability)
  - cross-year coding checks (INJ_SEV, WORK_INJ code 7 from 2020)

Outputs:
  阶段1-B-工作相关致命道路事故/stage1_workinj_check.json
  阶段1-B-工作相关致命道路事故/workinj_state_year.csv
"""
import csv
import io
import json
import os
import sys
import zipfile
from collections import Counter, defaultdict

sys.stdout.reconfigure(encoding="utf-8")

BASE = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线"
CACHE = os.path.join(BASE, "_src", "round017_radar", "_cache_round017")
OUTDIR = os.path.join(BASE, "阶段1-B-工作相关致命道路事故")
YEARS = list(range(2000, 2025))
os.makedirs(OUTDIR, exist_ok=True)


def open_csv(zf, suffix):
    names = [n for n in zf.namelist() if n.lower().endswith(suffix)]
    if not names:
        return None
    return csv.DictReader(io.TextIOWrapper(zf.open(names[0]), encoding="latin1"))


def fnum(v):
    try:
        return int(float(v))
    except Exception:
        return None


per_year = {}
state_year = defaultdict(Counter)
pertyp_total = Counter()
sex_total = Counter()
age_total = Counter()
workinj_labels = {}

for yr in YEARS:
    zp = os.path.join(CACHE, f"FARS{yr}NationalCSV.zip")
    with zipfile.ZipFile(zp) as zf:
        # accident table
        acc = open_csv(zf, "accident.csv")
        n_crashes = 0
        for row in acc:
            n_crashes += 1
        # person table
        per = open_csv(zf, "person.csv")
        injsev_workinj = defaultdict(Counter)
        wi = Counter()
        pertyp_wi = Counter()
        sex_wi = Counter()
        age_wi = Counter()
        injsev_all = Counter()
        crashes_wi = set()
        crashes_all = set()
        n_person = 0
        for row in per:
            n_person += 1
            if not n_person == 1:
                pass
            label = row.get("WORK_INJNAME") or ""
            if label:
                code = (row.get("WORK_INJ") or "").strip()
                if yr >= 2020 and code == "7":
                    workinj_labels["7"] = label
                elif code == "1" and "1" not in workinj_labels:
                    workinj_labels["1"] = label
                elif code == "9" and "9" not in workinj_labels:
                    workinj_labels["9"] = label
                elif code == "8" and "8" not in workinj_labels:
                    workinj_labels["8"] = label
                elif code == "0" and "0" not in workinj_labels:
                    workinj_labels["0"] = label
            inj = (row.get("INJ_SEV") or "").strip()
            wcode = (row.get("WORK_INJ") or "").strip()
            injsev_all[inj] += 1
            injsev_workinj[inj][wcode] += 1
            if wcode == "1":
                wi["1"] += 1
                crashes_wi.add(row.get("ST_CASE"))
                pertyp_wi[(row.get("PER_TYP") or "").strip()] += 1
                sex_wi[(row.get("SEX") or "").strip()] += 1
                age_wi[(row.get("AGE") or "").strip()] += 1
                st = (row.get("STATE") or "").strip()
                state_year[yr][st] += 1
            elif wcode:
                wi[wcode] += 1
            crashes_all.add(row.get("ST_CASE"))

        fatal_persons = sum(injsev_all.get(k, 0) for k in ("4",))
        # WORK_INJ among fatal persons only (INJ_SEV == 4)
        fatal_wi = Counter()
        for row in []:
            pass
        # recompute fatal-only WORK_INJ counts in a single pass using stored cross-tab
        # injsev_workinj["4"] holds the workinj distribution among fatal persons
        fatal_dist = injsev_workinj.get("4", Counter())

        per_year[str(yr)] = {
            "crashes": n_crashes,
            "person_rows": n_person,
            "fatal_persons_injsev4": fatal_persons,
            "injsev_dist": dict(sorted(injsev_all.items())),
            "workinj_all_person_rows": dict(sorted(wi.items())),
            "workinj_among_fatal": dict(sorted(fatal_dist.items())),
            "workinj_yes_persons": wi.get("1", 0),
            "workinj_yes_crashes": len(crashes_wi),
            "workinj_yes_in_fatal_dist": fatal_dist.get("1", 0),
            "unknown_fatal_share_pct": round(100.0 * fatal_dist.get("9", 0) / fatal_persons, 2) if fatal_persons else None,
            "redacted_fatal_share_pct": round(100.0 * fatal_dist.get("7", 0) / fatal_persons, 2) if fatal_persons else None,
            "unknown_or_redacted_fatal_share_pct": round(100.0 * (fatal_dist.get("9", 0) + fatal_dist.get("7", 0)) / fatal_persons, 2) if fatal_persons else None,
            "unknown_all_person_share_pct": round(100.0 * wi.get("9", 0) / n_person, 2) if n_person else None,
            "workinj_yes_share_of_fatal_pct": round(100.0 * wi.get("1", 0) / fatal_persons, 2) if fatal_persons else None,
        }
        pertyp_total.update(pertyp_wi)
        sex_total.update(sex_wi)
        age_total.update(age_wi)

        # per-year per type / sex for workinj=1 are needed for pooling below
        per_year[str(yr)]["_pertyp_wi"] = dict(pertyp_wi)
        per_year[str(yr)]["_sex_wi"] = dict(sex_wi)
        per_year[str(yr)]["_age_wi"] = dict(age_wi)

# 2015-2024 crash-level geography for WORK_INJ=1 crashes
geo = {}
for yr in range(2015, 2025):
    zp = os.path.join(CACHE, f"FARS{yr}NationalCSV.zip")
    with zipfile.ZipFile(zp) as zf:
        per = open_csv(zf, "person.csv")
        wi_crash = {}
        for row in per:
            if (row.get("WORK_INJ") or "").strip() == "1":
                wi_crash[row.get("ST_CASE")] = 1
        acc = open_csv(zf, "accident.csv")
        rur = Counter()
        func = Counter()
        hdr = acc.fieldnames or []
        has_rur = "RUR_URB" in hdr
        has_func = "FUNC_SYS" in hdr
        for row in acc:
            if row.get("ST_CASE") in wi_crash:
                rur[(row.get("RUR_URB") or "").strip()] += 1
                func[(row.get("FUNC_SYS") or "").strip()] += 1
        geo[str(yr)] = {
            "has_rur_urb": has_rur,
            "has_func_sys": has_func,
            "rur_urb": dict(sorted(rur.items())),
            "func_sys": dict(sorted(func.items())),
            "wi_crashes": len(wi_crash),
        }

# totals
tot_fatal = sum(per_year[str(y)]["fatal_persons_injsev4"] for y in YEARS)
tot_person_rows = sum(per_year[str(y)]["person_rows"] for y in YEARS)
tot_wi = sum(per_year[str(y)]["workinj_yes_persons"] for y in YEARS)
tot_crashes = sum(per_year[str(y)]["crashes"] for y in YEARS)
tot_wi_crashes = sum(per_year[str(y)]["workinj_yes_crashes"] for y in YEARS)
tot_fatal_dist = Counter()
for y in YEARS:
    tot_fatal_dist.update(per_year[str(y)]["workinj_among_fatal"])

out = {
    "meta": {
        "source": "NHTSA FARS National CSV 2000-2024 (25 annual zips, round-017 cache)",
        "field": "person WORK_INJ; INJ_SEV=4 fatally injured; ST_CASE crash id",
        "generated": "2026-12-27",
        "script": "_src/round017_radar/stage1_workinj_check.py",
        "denominator_note": "unknown share computed among fatally injured persons (INJ_SEV=4), NOT all person rows",
    },
    "years": per_year,
    "geo_2015_2024": geo,
    "totals": {
        "years": "2000-2024",
        "crashes": tot_crashes,
        "person_rows": tot_person_rows,
        "fatal_persons_injsev4": tot_fatal,
        "workinj_yes_persons": tot_wi,
        "workinj_yes_crashes": tot_wi_crashes,
        "workinj_among_fatal_total": dict(sorted(tot_fatal_dist.items())),
        "workinj_yes_share_of_fatal_pct": round(100.0 * tot_wi / tot_fatal, 2),
        "pertyp_wi_total": dict(sorted(pertyp_total.items())),
        "sex_wi_total": dict(sorted(sex_total.items())),
        "age_wi_top15": age_total.most_common(15),
    },
    "labels": workinj_labels,
}

with open(os.path.join(OUTDIR, "stage1_workinj_check.json"), "w", encoding="utf-8") as fh:
    json.dump(out, fh, ensure_ascii=False, indent=1)

# state x year csv (workinj=1 deaths)
states = sorted({s for y in YEARS for s in state_year[y]})
with open(os.path.join(OUTDIR, "workinj_state_year.csv"), "w", encoding="utf-8-sig", newline="") as fh:
    w = csv.writer(fh)
    w.writerow(["state"] + [str(y) for y in YEARS] + ["total"])
    for s in states:
        row = [s] + [state_year[y].get(s, 0) for y in YEARS]
        row.append(sum(state_year[y].get(s, 0) for y in YEARS))
        w.writerow(row)

# print summary
print("YEAR  crashes  fatal    WI=1   WI_cr  unknown%  redacted%  unk+red%  WI_share%")
for y in YEARS:
    r = per_year[str(y)]
    print(f"{y}  {r['crashes']:6d}  {r['fatal_persons_injsev4']:6d}  {r['workinj_yes_persons']:6d}  {r['workinj_yes_crashes']:6d}  "
          f"{r['unknown_fatal_share_pct']:6.2f}  {r['redacted_fatal_share_pct'] if r['redacted_fatal_share_pct'] is not None else 0:6.2f}  "
          f"{r['unknown_or_redacted_fatal_share_pct']:6.2f}  {r['workinj_yes_share_of_fatal_pct']:6.2f}")
print("TOTALS", json.dumps(out["totals"], ensure_ascii=False)[:800])
print("LABELS", workinj_labels)
print("geo 2015-2024 keys ok:", all(geo[str(y)]["has_rur_urb"] for y in range(2015, 2025)))
