# -*- coding: utf-8 -*-
"""Independent verification of the Figure 1-2 set for
Manuscript_en_v5_InjuryPrevention.md (stage 3, B lane).

Checks:
  A. 4 image files exist, RGB, 600 dpi, PNG/TIFF same pixel size, TIFF LZW,
     non-white content bbox inside margins, pixel size sufficient.
  B. The two source CSVs reproduce the stage-2 derived tables numerically
     (recomputed from national_year_panel.csv, state_year_panel.csv, and
     compared with results_stage2.json).
  C. Figure captions in figure_captions.md match the manuscript legends verbatim.
  D. Key plotted values are stated in the manuscript text.
  E. figure_sources.json hashes match the files on disk and the inputs.
"""
import csv
import hashlib
import json
import re
import statistics
import sys
from pathlib import Path

import numpy as np
from PIL import Image

sys.stdout.reconfigure(encoding="utf-8")

BASE = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
S2 = BASE / "阶段2-B-工作相关致命道路事故"
S3 = BASE / "阶段3-B-工作相关致命道路事故"
FIG = S3 / "figures"
MS = S3 / "Manuscript_en_v5_InjuryPrevention.md"
RES = S2 / "results_stage2.json"
NAT = S2 / "national_year_panel.csv"
STATE = S2 / "state_year_panel.csv"

checks = []


def ck(cond, msg):
    checks.append({"ok": bool(cond), "msg": msg})
    if not cond:
        print("FAIL:", msg)


def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def read_csv(p):
    with open(p, encoding="utf-8-sig", newline="") as fh:
        return list(csv.DictReader(fh))


R = json.loads(RES.read_text(encoding="utf-8"))
CA = R["coding_audit"]
ms = MS.read_text(encoding="utf-8")
ms_norm = re.sub(r"\s+", " ", ms)
nat = read_csv(NAT)
state_rows = read_csv(STATE)

# ---------------------------------------------------------------- A. image files
img_info = []
for stem in ("Figure1", "Figure2"):
    png, tif = FIG / (stem + ".png"), FIG / (stem + ".tif")
    ck(png.exists() and tif.exists(), f"{stem}: PNG and TIFF exist")
    im_p, im_t = Image.open(png), Image.open(tif)
    ck(im_p.mode == "RGB", f"{stem}.png mode RGB (got {im_p.mode})")
    ck(im_t.mode == "RGB", f"{stem}.tif mode RGB (got {im_t.mode})")
    ck(im_p.size == im_t.size, f"{stem}: PNG/TIFF same size {im_p.size}")
    dp, dt = im_p.info.get("dpi", (0, 0)), im_t.info.get("dpi", (0, 0))
    ck(abs(dp[0] - 600) < 0.6 and abs(dp[1] - 600) < 0.6, f"{stem}.png 600 dpi (got {dp})")
    ck(abs(dt[0] - 600) < 0.6 and abs(dt[1] - 600) < 0.6, f"{stem}.tif 600 dpi (got {dt})")
    ck(im_t.info.get("compression") == "tiff_lzw",
       f"{stem}.tif LZW compression (got {im_t.info.get('compression')})")
    ck(im_p.size[0] >= 3000 and im_p.size[1] >= 1400, f"{stem}: sufficient pixels {im_p.size}")
    arr = np.asarray(im_p.convert("L"))
    ys, xs = np.where(arr < 250)
    x0, x1, y0, y1 = int(xs.min()), int(xs.max()), int(ys.min()), int(ys.max())
    w, h = im_p.size
    ck(x0 >= 5 and y0 >= 5 and x1 <= w - 6 and y1 <= h - 6,
       f"{stem}: non-white bbox {x0},{y0}-{x1},{y1} inside {w}x{h} with margin")
    img_info.append({"stem": stem, "size": list(im_p.size),
                     "dpi": [round(float(v), 2) for v in dp[:2]],
                     "png_sha256": sha256(png), "tif_sha256": sha256(tif),
                     "png_bytes": png.stat().st_size, "tif_bytes": tif.stat().st_size,
                     "bbox": [x0, y0, x1, y1]})

# ---------------------------------------------------------------- B1. Figure 1 source
f1 = read_csv(FIG / "Figure1_source.csv")
ck(len(f1) == 25, f"Figure1_source.csv rows 25 (got {len(f1)})")
for i, (r1, rn) in enumerate(zip(f1, nat)):
    ck(int(r1["year"]) == int(rn["year"]) == 2000 + i, f"Figure1 row {i} year {r1['year']}")
    ck(int(r1["all_fatalities"]) == int(rn["all_fatalities"]), f"Figure1 row {i} all_fatalities")
    ck(int(r1["wi1_persons"]) == int(rn["wi1_persons"]), f"Figure1 row {i} wi1_persons")
    ck(int(r1["wi1_crashes"]) == int(rn["wi1_crashes"]), f"Figure1 row {i} wi1_crashes")
    ck(f"{float(r1['wi1_share_all_pct']):.4f}" == f"{float(rn['wi1_share_all_pct']):.4f}",
       f"Figure1 row {i} wi1_share_all_pct")
    ck(f"{float(r1['unknown_share_pct']):.4f}" == f"{float(rn['unknown_share_pct']):.4f}",
       f"Figure1 row {i} unknown_share_pct")
    ck(f"{float(r1['redacted_share_pct']):.4f}" == f"{float(rn['redacted_share_pct']):.4f}",
       f"Figure1 row {i} redacted_share_pct")
    ck(f"{float(r1['unknown_redacted_share_pct']):.4f}" ==
       f"{float(rn['unknown_redacted_share_pct']):.4f}",
       f"Figure1 row {i} unknown_redacted_share_pct")
    af, w1, u9, r7 = (int(r1["all_fatalities"]), int(r1["wi1_persons"]),
                      int(rn["wi9_unknown"]), int(rn["wi7_redacted"]))
    ck(f"{w1 / af * 100:.4f}" == f"{float(r1['wi1_share_all_pct']):.4f}",
       f"Figure1 row {i} share recomputed from counts")
    ck(f"{(u9 + r7) / af * 100:.4f}" == f"{float(r1['unknown_redacted_share_pct']):.4f}",
       f"Figure1 row {i} unknown+redacted share recomputed from counts")
ck(sum(int(r["wi1_persons"]) for r in f1) == 24102, "Figure1 total wi1_persons 24102")
ck(sum(int(r["wi1_crashes"]) for r in f1) == 23025, "Figure1 total wi1_crashes 23025")
ck(sum(int(r["all_fatalities"]) for r in f1) == 965736, "Figure1 total all_fatalities 965736")
ck(sum(int(r["wi1_persons"]) for r in f1) == R["data_integrity"]["wi1_persons"],
   "Figure1 total wi1_persons matches results_stage2")
ck(sum(int(r["wi1_crashes"]) for r in f1) == R["data_integrity"]["wi1_crashes"],
   "Figure1 total wi1_crashes matches results_stage2")
ck(int(f1[0]["wi1_persons"]) == 1070 and int(f1[-1]["wi1_persons"]) == 857,
   "Figure1 endpoint deaths 1070 -> 857")
ck(int(f1[0]["wi1_crashes"]) == 1040 and int(f1[-1]["wi1_crashes"]) == 810,
   "Figure1 endpoint crashes 1040 -> 810")
deaths = np.array([int(r["wi1_persons"]) for r in f1])
ck(int(deaths.argmax()) + 2000 == 2005 and int(deaths.max()) == 1192, "Figure1 peak 2005 = 1192")
ck(int(deaths.argmin()) + 2000 == 2009 and int(deaths.min()) == 677, "Figure1 low 2009 = 677")
shr = np.array([float(r["wi1_share_all_pct"]) for r in f1])
ck(round(float(shr.min()), 2) == 2.00 and int(shr.argmin()) + 2000 == 2009,
   "Figure1 share low 2.00 in 2009")
ck(round(float(shr.max()), 2) == 2.84 and int(shr.argmax()) + 2000 == 2014,
   "Figure1 share peak 2.84 in 2014")
unk = np.array([float(r["unknown_redacted_share_pct"]) for r in f1])
ck(f"{unk[0]:.2f}" == "17.02", "Figure1 unknown+redacted 2000 = 17.02")
ck(f"{unk[-1]:.2f}" == "14.42", "Figure1 unknown+redacted 2024 = 14.42")
ck(f"{float([r for r in f1 if r['year'] == '2017'][0]['unknown_share_pct']):.2f}" == "3.23",
   "Figure1 national unknown low 3.23 in 2017")
ck(all(float(r["redacted_share_pct"]) == 0.0 for r in f1 if r["year"] < "2020")
   and all(float(r["redacted_share_pct"]) > 0.0 for r in f1 if r["year"] >= "2020"),
   "Figure1 redacted zero before 2020 and positive from 2020")
ck(f"{float([r for r in f1 if r['year'] == '2024'][0]['unknown_share_pct']):.2f}" == "13.51",
   "Figure1 2024 unknown share 13.51")

# ---------------------------------------------------------------- B2. Figure 2 source
f2 = read_csv(FIG / "Figure2_source.csv")
a2 = [r for r in f2 if r["block"] == "A_state_25y"]
b2 = [r for r in f2 if r["block"] == "B_jump_top10"]
c2 = [r for r in f2 if r["block"] == "C_threshold"]
ck(len(a2) == 15, f"Figure2 A rows 15 (got {len(a2)})")
ck(len(b2) == 10, f"Figure2 B rows 10 (got {len(b2)})")
ck(len(c2) == 4, f"Figure2 C rows 4 (got {len(c2)})")

# recompute 25-year state aggregates from state_year_panel
agg = {}
for r in state_rows:
    a = agg.setdefault(r["state_abbr"], [0, 0, 0])
    a[0] += int(r["all_fatalities"])
    a[1] += int(r["wi9_unknown"])
    a[2] += int(r["wi1_persons"])
ck(len(agg) == 51, f"state aggregates have 51 jurisdictions (got {len(agg)})")
ck(sum(v[0] for v in agg.values()) == 965736, "state totals all_fatalities 965736")
ck(sum(v[1] for v in agg.values()) == 80259, "state totals wi9_unknown 80259")
ck(sum(v[2] for v in agg.values()) == 24102, "state totals wi1_persons 24102")
state_shares = {s: v[1] / v[0] * 100 for s, v in agg.items()}
ordered = sorted(state_shares, key=lambda s: (-state_shares[s], s))
ck(ordered[:15] == [r["state_abbr"] for r in a2],
   f"Figure2 A states are the top 15 sorted by share (got {[r['state_abbr'] for r in a2]})")
for i, r in enumerate(a2):
    s = r["state_abbr"]
    ck(int(r["fatalities"]) == agg[s][0] and int(r["unknown_persons"]) == agg[s][1]
       and int(r["wi1_persons"]) == agg[s][2], f"Figure2 A {s} counts")
    ck(f"{float(r['unknown_share_pct']):.2f}" == f"{state_shares[s]:.2f}",
       f"Figure2 A {s} share {r['unknown_share_pct']} vs {state_shares[s]:.2f}")
    ck(f"{float(r['unknown_share_pct']):.2f}" == f"{float(r['unknown_persons']) / int(r['fatalities']) * 100:.2f}",
       f"Figure2 A {s} share from counts")
ck(ordered[:5] == ["LA", "TX", "NY", "VA", "GA"], "Figure2 A top five LA TX NY VA GA")
ck(f"{float(a2[0]['unknown_share_pct']):.2f}" == "30.44", "Figure2 A LA 30.44")
ck(f"{float(a2[1]['unknown_share_pct']):.2f}" == "26.62", "Figure2 A TX 26.62")
ck(f"{float(a2[2]['unknown_share_pct']):.2f}" == "24.67", "Figure2 A NY 24.67")
sh_arr = np.array(list(state_shares.values()))
ck(round(float(np.median(sh_arr)), 2) == 2.28 == CA["state_25y_unknown"]["median_pct"],
   "Figure2 A all-state median 2.28")
ck(round(float(sh_arr.min()), 2) == 0.03 and round(float(sh_arr.max()), 2) == 30.44,
   "Figure2 A state share range 0.03 to 30.44")


# recompute adjacent-year jumps from state_year_panel
by_state = {}
for r in state_rows:
    by_state.setdefault(r["state_abbr"], {})[int(r["year"])] = r
raw_jumps = []
for s, d in by_state.items():
    for y in range(2000, 2024):
        ra, rb = d[y], d[y + 1]
        if int(ra["all_fatalities"]) >= 100 and int(rb["all_fatalities"]) >= 100:
            sa = int(ra["wi9_unknown"]) / int(ra["all_fatalities"]) * 100
            sb = int(rb["wi9_unknown"]) / int(rb["all_fatalities"]) * 100
            if abs(sb - sa) >= 20.0:
                raw_jumps.append((s, y, y + 1, sa, sb, sb - sa, int(rb["all_fatalities"])))
ck(len(raw_jumps) == 56 == CA["jumps_ge_20pp"]["n_state_years"],
   f"recomputed jumps 56 (got {len(raw_jumps)})")
ck(len({j[0] for j in raw_jumps}) == 21 == CA["jumps_ge_20pp"]["n_states"],
   f"recomputed jump states 21 (got {len({j[0] for j in raw_jumps})})")
raw_jumps.sort(key=lambda x: (-abs(x[5]), x[0], x[1]))
for r, j in zip(b2, raw_jumps[:10]):
    ck(r["state_abbr"] == j[0] and int(r["year_from"]) == j[1] and int(r["year_to"]) == j[2],
       f"Figure2 B jump order {r['state_abbr']} {r['year_from']}-{r['year_to']} vs {j[0]} {j[1]}-{j[2]}")
    ck(int(r["fatalities"]) == j[6], f"Figure2 B {j[0]} {j[1]} fatalities_to")
    ck(abs(float(r["unknown_share_from_pct"]) - j[3]) <= 0.011,
       f"Figure2 B {j[0]} {j[1]} from share")
    ck(abs(float(r["unknown_share_to_pct"]) - j[4]) <= 0.011,
       f"Figure2 B {j[0]} {j[1]} to share")
    ck(abs(float(r["delta_pp"]) - j[5]) <= 0.011,
       f"Figure2 B {j[0]} {j[1]} delta")
ck([f"{r['state_abbr']} {r['year_from']}-{str(r['year_to'])[2:]}" for r in b2[:6]] ==
   ["HI 2003-04", "MD 2000-01", "TX 2000-01", "PA 2016-17", "CA 2023-24", "WI 2023-24"],
   "Figure2 B top six jumps in expected order")
ck(f"{float(b2[0]['delta_pp']):.1f}" == "-95.7" and f"{float(b2[4]['delta_pp']):.1f}" == "72.2",
   "Figure2 B displayed rounded deltas -95.7 and +72.2")
ck(f"{float(b2[8]['delta_pp']):.1f}" == "-61.7", "Figure2 B TX 2021-22 displayed -61.7")
ck(abs(float(b2[8]["delta_pp"]) - (-61.68)) <= 0.011, "Figure2 B TX 2021-22 delta -61.68")

# recompute threshold counts
cells = [r for r in state_rows if int(r["all_fatalities"]) >= 100]
counts = {"ge_20": sum(1 for r in cells if float(r["unknown_share_pct"]) >= 20),
          "ge_50": sum(1 for r in cells if float(r["unknown_share_pct"]) >= 50),
          "ge_80": sum(1 for r in cells if float(r["unknown_share_pct"]) >= 80),
          "cells_ge_100": len(cells)}
ck(counts == {"ge_20": 82, "ge_50": 31, "ge_80": 14, "cells_ge_100": 1164},
   f"recomputed threshold counts 82/31/14/1164 (got {counts})")
ck(len({r["state_abbr"] for r in cells if float(r["unknown_share_pct"]) >= 50}) == 12,
   "recomputed 12 states with any cell at or above 50%")
c2_map = {r["threshold"]: int(r["n_cells"]) for r in c2}
ck(c2_map == {"ge_20": 82, "ge_50": 31, "ge_80": 14, "cells_ge_100": 1164},
   f"Figure2 C source rows match recomputed thresholds (got {c2_map})")

# ---------------------------------------------------------------- C. captions match manuscript
caps_md = (FIG / "figure_captions.md").read_text(encoding="utf-8")
cap_norm = re.sub(r"\s+", " ", caps_md)
ms_caps = re.findall(r"^\*\*Figure [12]\.\*\*.*$", ms, flags=re.M)
ck(len(ms_caps) == 2, f"manuscript has 2 Figure legend lines (got {len(ms_caps)})")
for i, c in enumerate(ms_caps, 1):
    cn = re.sub(r"\s+", " ", c)
    ck(cn in cap_norm, f"Figure {i} legend verbatim in figure_captions.md")
    ck(cn in ms_norm, f"Figure {i} legend present in manuscript")
    ck(f"Data file: Figure{i}_source.csv." in caps_md, f"Figure {i} data-file line present")

# ---------------------------------------------------------------- D. key values in manuscript
for v in ["1,070", "857", "1,040", "810", "2.00%", "2.84%", "17.02%", "14.42",
          "3.23%", "8.31%", "0.18%", "8.49%", "30.44%", "26.62%", "24.67%",
          "17.22%", "15.32%", "99.25%", "3.52%", "91.67%", "3.79%", "96.93%",
          "12.53%", "97.14%", "13.28%", "4.01%", "76.21%", "+72.21", "69.92%",
          "17.14%", "81.51%", "1,164", "82 had unknown shares of at least 20%",
          "31 of at least 50%", "14 of at least 80%", "12 states",
          "56 state-years", "21 states", "2,954", "5,304"]:
    ck(v in ms_norm, f"key value present in manuscript: {v}")

# ---------------------------------------------------------------- E. figure_sources hashes
fs = json.loads((FIG / "figure_sources.json").read_text(encoding="utf-8"))
for stem in ("Figure1", "Figure2"):
    fm = fs["figures"][stem]
    ck(fm["png"]["sha256"] == sha256(FIG / (stem + ".png")),
       f"{stem} png sha256 in figure_sources.json")
    ck(fm["tif"]["sha256"] == sha256(FIG / (stem + ".tif")),
       f"{stem} tif sha256 in figure_sources.json")
    ck(fm["source_csv"]["sha256"] == sha256(FIG / (stem + "_source.csv")),
       f"{stem} source csv sha256 in figure_sources.json")
ck(fs["inputs"]["results_stage2.json"] == sha256(RES), "results_stage2.json hash")
ck(fs["inputs"]["national_year_panel.csv"] == sha256(NAT), "national_year_panel.csv hash")
ck(fs["inputs"]["state_year_panel.csv"] == sha256(STATE), "state_year_panel.csv hash")
ck(fs["key_values"]["threshold_counts"]["cells_ge_100"] == 1164, "key_values cells_ge_100 1164")
ck(fs["key_values"]["wi1_persons_2000_2024"] == 24102, "key_values wi1_persons 24102")

failed = [c for c in checks if not c["ok"]]
out = {
    "generated_at": "2026-12-27",
    "n_checks": len(checks),
    "n_failed": len(failed),
    "failed": failed,
    "image_info": img_info,
    "checks": checks,
}
(FIG / "verify_figures_v5.json").write_text(
    json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(json.dumps({"n_checks": len(checks), "n_failed": len(failed),
                  "failed": [c["msg"] for c in failed]}, ensure_ascii=False))
sys.exit(1 if failed else 0)
