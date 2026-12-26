# -*- coding: utf-8 -*-
"""Stage 3 (B lane): work-related road traffic fatalities, United States, 2000-2024.

Builds Figure 1 and Figure 2 for Manuscript_en_v1_InjuryPrevention.md from
the stage-2 derived tables only (no network, no raw FARS re-parsing).

Inputs (阶段2-B-工作相关致命道路事故):
  results_stage2.json, national_year_panel.csv, state_year_panel.csv

Outputs (阶段3-B-工作相关致命道路事故/figures):
  Figure1.png / Figure1.tif / Figure1_source.csv
  Figure2.png / Figure2.tif / Figure2_source.csv
  figure_captions.md, figure_sources.json
"""
import csv
import hashlib
import json
import re
import sys
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from PIL import Image

sys.stdout.reconfigure(encoding="utf-8")

BASE = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
S2 = BASE / "阶段2-B-工作相关致命道路事故"
S3 = BASE / "阶段3-B-工作相关致命道路事故"
OUT = S3 / "figures"
OUT.mkdir(parents=True, exist_ok=True)
RES = S2 / "results_stage2.json"
NAT = S2 / "national_year_panel.csv"
STATE = S2 / "state_year_panel.csv"
MS = S3 / "Manuscript_en_v1_InjuryPrevention.md"

# Okabe-Ito colour-blind-safe palette
BLUE = "#0072B2"
SKY = "#56B4E9"
VERM = "#D55E00"
GREEN = "#009E73"
GREY = "#4D4D4D"
BAND = "#E6EEF5"

plt.rcParams.update({
    "font.family": "Arial",
    "font.sans-serif": ["Arial", "DejaVu Sans"],
    "axes.unicode_minus": False,
    "font.size": 7.3,
    "axes.labelsize": 7.2,
    "xtick.labelsize": 6.8,
    "ytick.labelsize": 6.8,
    "legend.fontsize": 6.0,
    "figure.dpi": 150,
    "savefig.dpi": 600,
    "axes.linewidth": 0.6,
    "xtick.major.width": 0.6,
    "ytick.major.width": 0.6,
    "xtick.major.size": 2.3,
    "ytick.major.size": 2.3,
    "mathtext.default": "regular",
})


def read_csv(path):
    with open(path, encoding="utf-8-sig", newline="") as fh:
        return list(csv.DictReader(fh))


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def save(fig, stem):
    p_png = OUT / (stem + ".png")
    p_tif = OUT / (stem + ".tif")
    fig.savefig(p_png, dpi=600, bbox_inches="tight", facecolor="white", pad_inches=0.03)
    fig.savefig(p_tif, dpi=600, bbox_inches="tight", facecolor="white", pad_inches=0.03,
                pil_kwargs={"compression": "tiff_lzw"})
    plt.close(fig)
    # enforce RGB (no alpha) and keep 600 dpi metadata; TIFF keeps LZW compression
    for p in (p_png, p_tif):
        im = Image.open(p)
        if im.mode != "RGB":
            im = im.convert("RGB")
        kw = {"dpi": (600, 600)}
        if p.suffix.lower() in (".tif", ".tiff"):
            kw["compression"] = "tiff_lzw"
        im.save(p, **kw)
    return p_png, p_tif


def write_csv(name, header, rows):
    p = OUT / name
    with open(p, "w", encoding="utf-8-sig", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(header)
        w.writerows(rows)
    return p


# ------------------------------------------------------------------ data
R = json.loads(RES.read_text(encoding="utf-8"))
D = R["data_integrity"]
CA = R["coding_audit"]

nat = read_csv(NAT)
years = [int(r["year"]) for r in nat]
assert years == list(range(2000, 2025)), years
all_fatalities = np.array([int(r["all_fatalities"]) for r in nat])
all_crashes = np.array([int(r["all_crashes"]) for r in nat])
wi1_persons = np.array([int(r["wi1_persons"]) for r in nat])
wi1_crashes = np.array([int(r["wi1_crashes"]) for r in nat])
wi9_unknown = np.array([int(r["wi9_unknown"]) for r in nat])
wi7_redacted = np.array([int(r["wi7_redacted"]) for r in nat])
wi1_share = np.array([float(r["wi1_share_all_pct"]) for r in nat])
unknown_red_pct = np.array([float(r["unknown_redacted_share_pct"]) for r in nat])

assert int(wi1_persons.sum()) == D["wi1_persons"] == 24102
assert int(wi1_crashes.sum()) == D["wi1_crashes"] == 23025
assert int(all_fatalities.sum()) == D["all_fatalities"] == 965736
assert int(all_crashes.sum()) == D["all_crashes"] == 881056
assert int(wi9_unknown.sum()) + int(wi7_redacted.sum()) == D["wi9_unknown"] + D["wi7_redacted"] == 80259 + 1770
for i in range(25):
    assert f"{wi1_persons[i] / all_fatalities[i] * 100:.4f}" == f"{wi1_share[i]:.4f}", years[i]
    assert f"{(wi9_unknown[i] + wi7_redacted[i]) / all_fatalities[i] * 100:.4f}" == f"{unknown_red_pct[i]:.4f}", years[i]
assert wi1_persons[0] == 1070 and wi1_persons[-1] == 857
assert wi1_crashes[0] == 1040 and wi1_crashes[-1] == 810
assert int(np.argmax(wi1_persons)) + 2000 == 2005 and wi1_persons.max() == 1192
assert int(np.argmin(wi1_persons)) + 2000 == 2009 and wi1_persons.min() == 677

# state-year table: 51 jurisdictions x 25 years
st = read_csv(STATE)
assert len(st) == 1275
state_agg = {}
for r in st:
    a = state_agg.setdefault(r["state_abbr"], [0, 0, 0])
    a[0] += int(r["all_fatalities"])
    a[1] += int(r["wi9_unknown"])
    a[2] += int(r["wi1_persons"])
assert sum(v[0] for v in state_agg.values()) == 965736
assert sum(v[1] for v in state_agg.values()) == 80259
assert sum(v[2] for v in state_agg.values()) == 24102
top15 = CA["state_25y_unknown"]["top15"]
assert len(top15) == 15
for rec in top15:
    s = rec["state_abbr"]
    assert state_agg[s][0] == rec["fatalities"]
    assert state_agg[s][1] == rec["unknown_persons"]
    assert state_agg[s][2] == rec["wi1_persons"]
    assert f"{state_agg[s][1] / state_agg[s][0] * 100:.2f}" == f"{rec['unknown_share_pct']:.2f}"
assert [t["state_abbr"] for t in top15[:5]] == ["LA", "TX", "NY", "VA", "GA"]
assert CA["state_25y_unknown"]["median_pct"] == 2.28
assert CA["state_25y_unknown"]["min_pct"] == 0.03
assert CA["state_25y_unknown"]["max_pct"] == 30.44

# threshold counts recomputed from the state-year panel
cells_ge_100 = [r for r in st if int(r["all_fatalities"]) >= 100]
assert len(cells_ge_100) == 1164 == CA["high_unknown_cells"]["cells_ge_100"]
for thr in (20, 50, 80):
    n = sum(1 for r in cells_ge_100 if float(r["unknown_share_pct"]) >= thr)
    assert n == CA["high_unknown_cells"][f"unknown_ge_{thr}pct"], (thr, n)
states_ge_50 = sorted({r["state_abbr"] for r in cells_ge_100 if float(r["unknown_share_pct"]) >= 50})
assert len(states_ge_50) == 12 == CA["high_unknown_cells"]["states_with_any_ge_50pct"]

# largest adjacent-year jumps recomputed from state-year panel and matched to results
lookup = {(r["state_abbr"], int(r["year"])): r for r in st}
assert len(lookup) == 1275
jumps = CA["jumps_ge_20pp"]["jumps"]
assert len(jumps) == 56 == CA["jumps_ge_20pp"]["n_state_years"]
assert len(CA["jumps_ge_20pp"]["states"]) == 21 == CA["jumps_ge_20pp"]["n_states"]
for j in jumps:
    a = lookup[(j["state_abbr"], int(j["year_from"]))]
    b = lookup[(j["state_abbr"], int(j["year_to"]))]
    assert int(a["all_fatalities"]) >= 100 and int(b["all_fatalities"]) >= 100
    assert f"{float(a['unknown_share_pct']):.2f}" == f"{j['unknown_share_from_pct']:.2f}"
    assert f"{float(b['unknown_share_pct']):.2f}" == f"{j['unknown_share_to_pct']:.2f}"
    assert abs((float(b["unknown_share_pct"]) - float(a["unknown_share_pct"])) - j["delta_pp"]) < 0.015
    assert abs(j["delta_pp"]) >= 20.0
    assert int(b["all_fatalities"]) == int(j["fatalities_to"])
jumps_top10 = sorted(jumps, key=lambda x: (-abs(x["delta_pp"]), x["state_abbr"], x["year_from"]))[:10]
t15 = sorted(top15, key=lambda x: (-x["unknown_share_pct"], x["state_abbr"]))
median = CA["state_25y_unknown"]["median_pct"]
assert [f"{j['state_abbr']} {j['year_from']}-{j['year_to']}" for j in jumps_top10[:6]] == [
    "HI 2003-2004", "MD 2000-2001", "TX 2000-2001", "PA 2016-2017", "CA 2023-2024", "WI 2023-2024"]


# ------------------------------------------------------------------ Figure 1
def figure1():
    fig, (axA, axB) = plt.subplots(1, 2, figsize=(6.5, 2.95))
    fig.subplots_adjust(left=0.082, right=0.925, top=0.855, bottom=0.155, wspace=0.36)

    # (A) annual counts: work-related deaths and work-related fatal crashes
    axA.plot(years, wi1_persons, color=VERM, lw=1.35, marker="s", ms=2.0, mew=0.5,
             label="Work-related deaths", zorder=3)
    axA.plot(years, wi1_crashes, color=BLUE, lw=1.35, marker="o", ms=2.2, mew=0.5,
             label="Work-related fatal crashes", zorder=3)
    axA.set_xlim(1999.2, 2026.8)
    axA.set_ylim(0, 1400)
    axA.set_yticks([0, 300, 600, 900, 1200])
    axA.set_xticks([2000, 2005, 2010, 2015, 2020, 2024])
    axA.set_ylabel("Annual count")
    axA.tick_params(axis="both", labelsize=6.8)
    axA.spines[["top", "right"]].set_visible(False)
    axA.legend(loc="lower left", frameon=False, fontsize=6.0, handlelength=1.5,
               borderaxespad=0.25, labelspacing=0.35)
    # endpoint labels
    axA.text(1999.8, wi1_persons[0] + 55, "1,070", ha="left", va="bottom",
             fontsize=5.8, color=VERM)
    axA.text(2024.7, 885, "857", ha="left", va="center", fontsize=5.8, color=VERM)
    axA.text(1999.8, wi1_crashes[0] - 60, "1,040", ha="left", va="top",
             fontsize=5.8, color=BLUE)
    axA.text(2024.7, 775, "810", ha="left", va="center", fontsize=5.8, color=BLUE)
    axA.text(0.0, 1.035, "(A)", transform=axA.transAxes, fontsize=8.4,
             fontweight="bold", va="bottom")

    # (B) work-related share of all fatalities + unknown or redacted share
    axB2 = axB.twinx()
    ln1, = axB.plot(years, wi1_share, color=BLUE, lw=1.35, marker="o", ms=2.2, mew=0.5,
                    label="Work-related share of all fatalities", zorder=3)
    ln2, = axB2.plot(years, unknown_red_pct, color=VERM, lw=1.35, marker="^", ms=2.3,
                     mew=0.5, label="Unknown or redacted share", zorder=3)
    axB.set_xlim(1999.2, 2024.8)
    axB.set_ylim(1.80, 3.05)
    axB.set_yticks([2.0, 2.2, 2.4, 2.6, 2.8])
    axB2.set_ylim(0, 21)
    axB2.set_yticks([0, 5, 10, 15, 20])
    axB.set_xticks([2000, 2005, 2010, 2015, 2020, 2024])
    axB.set_ylabel("Work-related share of all fatalities (%)", color=BLUE)
    axB2.set_ylabel("Coded unknown or redacted (%)", color=VERM)
    axB.tick_params(axis="y", colors=BLUE, labelsize=6.8)
    axB2.tick_params(axis="y", colors=VERM, labelsize=6.8)
    axB.tick_params(axis="x", labelsize=6.8)
    axB.spines["top"].set_visible(False)
    axB.spines["right"].set_visible(False)
    axB2.spines["top"].set_visible(False)
    axB.legend([ln1, ln2], [ln1.get_label(), ln2.get_label()], loc="upper right",
               frameon=False, fontsize=5.7, handlelength=1.5, borderaxespad=0.3,
               labelspacing=0.35)
    # key annotations: share peak (2014) and low (2009); unknown/redacted 2000 and 2024
    i2014 = years.index(2014)
    i2009 = years.index(2009)
    axB.text(2013.5, wi1_share[i2014], "2.84", ha="right", va="center",
             fontsize=5.6, color=BLUE)
    axB.text(2009, wi1_share[i2009] - 0.06, "2.00", ha="center", va="top",
             fontsize=5.6, color=BLUE)
    axB2.text(2000.4, unknown_red_pct[0] + 0.5, "17.02", ha="left", va="bottom",
              fontsize=5.6, color=VERM)
    axB2.text(2024.2, unknown_red_pct[-1] + 0.5, "14.42", ha="right", va="bottom",
              fontsize=5.6, color=VERM)
    axB.text(0.0, 1.035, "(B)", transform=axB.transAxes, fontsize=8.4,
             fontweight="bold", va="bottom")

    p_png, p_tif = save(fig, "Figure1")
    header = ["year", "all_fatalities", "wi1_persons", "wi1_crashes",
              "wi1_share_all_pct", "unknown_share_pct", "redacted_share_pct",
              "unknown_redacted_share_pct"]
    rows = []
    for i, y in enumerate(years):
        rows.append([y, int(all_fatalities[i]), int(wi1_persons[i]), int(wi1_crashes[i]),
                     f"{wi1_share[i]:.4f}",
                     f"{float(nat[i]['unknown_share_pct']):.4f}",
                     f"{float(nat[i]['redacted_share_pct']):.4f}",
                     f"{unknown_red_pct[i]:.4f}"])
    p_csv = write_csv("Figure1_source.csv", header, rows)
    return p_png, p_tif, p_csv


# ------------------------------------------------------------------ Figure 2
def figure2():
    fig, (axA, axB) = plt.subplots(
        1, 2, figsize=(6.5, 3.45), gridspec_kw={"width_ratios": [1.0, 1.12]})
    fig.subplots_adjust(left=0.070, right=0.985, top=0.905, bottom=0.135, wspace=0.30)

    # (A) 25-year state unknown share, top 15 states
    labels = [t["state_abbr"] for t in t15][::-1]  # highest at top
    vals = [t["unknown_share_pct"] for t in t15][::-1]
    ypos = np.arange(len(labels))
    axA.barh(ypos, vals, height=0.72, color=BLUE, edgecolor="none", zorder=2)
    for yi, v in zip(ypos, vals):
        axA.text(v + 0.6, yi, f"{v:.2f}", va="center", ha="left",
                 fontsize=5.6, color="#333333", zorder=3)
    median = CA["state_25y_unknown"]["median_pct"]
    axA.axvline(median, color=GREY, lw=0.7, ls=(0, (3, 2)), zorder=4)
    axA.text(median + 0.7, len(labels) - 0.35, f"All-state median {median:.2f}%",
             fontsize=5.3, color=GREY, ha="left", va="top")
    axA.set_yticks(ypos)
    axA.set_yticklabels(labels, fontsize=6.6)
    axA.set_ylim(-0.65, len(labels) - 0.25)
    axA.set_xlim(0, 36)
    axA.set_xticks([0, 10, 20, 30])
    axA.set_xlabel("25-year unknown share (%)")
    axA.tick_params(axis="x", labelsize=6.7)
    axA.tick_params(axis="y", length=0, pad=2)
    axA.spines[["top", "right"]].set_visible(False)
    axA.grid(axis="x", color="#DCDCDC", lw=0.45, zorder=0)
    axA.set_axisbelow(True)
    axA.text(0.0, 1.020, "(A)", transform=axA.transAxes, fontsize=8.4,
             fontweight="bold", va="bottom")

    # (B) largest adjacent-year jumps (diverging bars) + threshold counts inset
    jl = [f"{j['state_abbr']} {j['year_from']}-{str(j['year_to'])[2:]}"
          for j in jumps_top10][::-1]
    jv = [j["delta_pp"] for j in jumps_top10][::-1]
    jy = np.arange(len(jl))
    cols = [BLUE if v < 0 else VERM for v in jv]
    axB.barh(jy, jv, height=0.68, color=cols, edgecolor="none", zorder=2)
    axB.axvline(0, color="#333333", lw=0.7, zorder=3)
    for yi, v in zip(jy, jv):
        if v < 0:
            axB.text(v - 2.5, yi, f"{v:.1f}", va="center", ha="right",
                     fontsize=5.6, color="#333333", zorder=3)
        else:
            axB.text(v + 2.5, yi, f"+{v:.1f}", va="center", ha="left",
                     fontsize=5.6, color="#333333", zorder=3)
    axB.set_yticks(jy)
    axB.set_yticklabels(jl, fontsize=6.4)
    axB.set_ylim(-0.65, len(jl) - 0.25)
    axB.set_xlim(-125, 90)
    axB.set_xticks([-100, -50, 0, 50])
    axB.set_xlabel("Adjacent-year change in unknown share (percentage points)")
    axB.tick_params(axis="x", labelsize=6.7)
    axB.tick_params(axis="y", length=0, pad=2)
    axB.spines[["top", "right"]].set_visible(False)
    axB.grid(axis="x", color="#DCDCDC", lw=0.45, zorder=0)
    axB.set_axisbelow(True)
    axB.text(0.0, 1.020, "(B)", transform=axB.transAxes, fontsize=8.4,
             fontweight="bold", va="bottom")

    # inset: state-year cells with >=100 fatalities by unknown-share threshold
    axi = axB.inset_axes([0.60, 0.62, 0.39, 0.30])
    th_labels = ["\u226520%", "\u226550%", "\u226580%"]
    th_vals = [CA["high_unknown_cells"]["unknown_ge_20pct"],
               CA["high_unknown_cells"]["unknown_ge_50pct"],
               CA["high_unknown_cells"]["unknown_ge_80pct"]]
    assert th_vals == [82, 31, 14]
    xi = np.arange(3)
    axi.bar(xi, th_vals, width=0.60, color=[SKY, BLUE, "#08306B"], edgecolor="none", zorder=2)
    for x_, v_ in zip(xi, th_vals):
        axi.text(x_, v_ + 3.0, str(v_), ha="center", va="bottom", fontsize=5.5, color="#333333")
    axi.set_xticks(xi)
    axi.set_xticklabels(th_labels, fontsize=5.4)
    axi.set_ylim(0, 105)
    axi.set_yticks([])
    axi.tick_params(axis="x", length=0, pad=1.5)
    axi.set_title("Cells with \u2265100 fatalities\n(n = 1,164)", fontsize=5.3, pad=2.0)
    axi.spines[["top", "right", "left"]].set_visible(False)
    axi.set_facecolor("white")

    p_png, p_tif = save(fig, "Figure2")
    header = ["block", "state_abbr", "year_from", "year_to", "fatalities",
              "unknown_persons", "wi1_persons", "unknown_share_pct",
              "unknown_share_from_pct", "unknown_share_to_pct", "delta_pp",
              "threshold", "n_cells"]
    rows = []
    for t in t15:
        rows.append(["A_state_25y", t["state_abbr"], "", "", t["fatalities"],
                     t["unknown_persons"], t["wi1_persons"],
                     f"{t['unknown_share_pct']:.2f}", "", "", "", "", ""])
    for j in jumps_top10:
        rows.append(["B_jump_top10", j["state_abbr"], j["year_from"], j["year_to"],
                     j["fatalities_to"], "", "",
                     "", f"{j['unknown_share_from_pct']:.2f}",
                     f"{j['unknown_share_to_pct']:.2f}", f"{j['delta_pp']:.2f}", "", ""])
    for thr, key in (("ge_20", "unknown_ge_20pct"), ("ge_50", "unknown_ge_50pct"),
                     ("ge_80", "unknown_ge_80pct")):
        rows.append(["C_threshold", "", "", "", "", "", "", "", "", "", "", thr,
                     CA["high_unknown_cells"][key]])
    rows.append(["C_threshold", "", "", "", "", "", "", "", "", "", "", "cells_ge_100",
                 CA["high_unknown_cells"]["cells_ge_100"]])
    p_csv = write_csv("Figure2_source.csv", header, rows)
    return p_png, p_tif, p_csv


# ------------------------------------------------------------------ run
out = {"Figure1": figure1(), "Figure2": figure2()}

# captions: take the Figure legends verbatim from the manuscript
ms_text = MS.read_text(encoding="utf-8")
cap_lines = re.findall(r"^\*\*Figure [12]\.\*\*.*$", ms_text, flags=re.M)
assert len(cap_lines) == 2, cap_lines
cap_out = ["# Figure captions (verbatim from Manuscript_en_v1_InjuryPrevention.md)", ""]
for i, c in enumerate(cap_lines, 1):
    cap_out += [c, f"Data file: Figure{i}_source.csv.", ""]
(OUT / "figure_captions.md").write_text("\n".join(cap_out), encoding="utf-8")

# figure_sources.json
fig_meta = {}
for stem in ("Figure1", "Figure2"):
    p_png, p_tif, p_csv = out[stem]
    im = Image.open(p_png)
    dpi = im.info.get("dpi", (0, 0))
    fig_meta[stem] = {
        "png": {"name": p_png.name, "bytes": p_png.stat().st_size,
                "sha256": sha256(p_png), "size_px": list(im.size),
                "mode": im.mode, "dpi": [round(float(dpi[0]), 2), round(float(dpi[1]), 2)]},
        "tif": {"name": p_tif.name, "bytes": p_tif.stat().st_size,
                "sha256": sha256(p_tif), "size_px": list(Image.open(p_tif).size),
                "compression": Image.open(p_tif).info.get("compression"),
                "dpi": [round(float(x), 2) for x in Image.open(p_tif).info.get("dpi", (0, 0))]},
        "source_csv": {"name": p_csv.name, "bytes": p_csv.stat().st_size,
                       "sha256": sha256(p_csv)},
    }

sources = {
    "generated_from": str(RES),
    "generated_at": "2026-12-27",
    "script": "figures/make_figures.py",
    "inputs": {
        "results_stage2.json": sha256(RES),
        "national_year_panel.csv": sha256(NAT),
        "state_year_panel.csv": sha256(STATE),
    },
    "figures": fig_meta,
    "key_values": {
        "wi1_persons_2000_2024": int(wi1_persons.sum()),
        "wi1_crashes_2000_2024": int(wi1_crashes.sum()),
        "all_fatalities_2000_2024": int(all_fatalities.sum()),
        "annual_series": {
            "year": years,
            "wi1_persons": [int(v) for v in wi1_persons],
            "wi1_crashes": [int(v) for v in wi1_crashes],
            "all_fatalities": [int(v) for v in all_fatalities],
            "wi1_share_all_pct": [round(float(v), 4) for v in wi1_share],
            "unknown_redacted_share_pct": [round(float(v), 4) for v in unknown_red_pct],
        },
        "state_25y_top15": [
            {"state": t["state_abbr"], "fatalities": t["fatalities"],
             "unknown_persons": t["unknown_persons"], "wi1_persons": t["wi1_persons"],
             "unknown_share_pct": t["unknown_share_pct"]} for t in t15],
        "state_25y_median_pct": median,
        "jumps_top10": [
            {"state": j["state_abbr"], "year_from": j["year_from"],
             "year_to": j["year_to"], "from_pct": j["unknown_share_from_pct"],
             "to_pct": j["unknown_share_to_pct"], "delta_pp": j["delta_pp"],
             "fatalities_to": j["fatalities_to"]} for j in jumps_top10],
        "threshold_counts": {
            "cells_ge_100": CA["high_unknown_cells"]["cells_ge_100"],
            "ge_20pct": CA["high_unknown_cells"]["unknown_ge_20pct"],
            "ge_50pct": CA["high_unknown_cells"]["unknown_ge_50pct"],
            "ge_80pct": CA["high_unknown_cells"]["unknown_ge_80pct"],
            "states_with_any_ge_50pct": CA["high_unknown_cells"]["states_with_any_ge_50pct"],
        },
    },
}
(OUT / "figure_sources.json").write_text(
    json.dumps(sources, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

for stem in ("Figure1", "Figure2"):
    p_png, p_tif, p_csv = out[stem]
    print(f"{stem}: PNG {p_png.stat().st_size} B, TIF {p_tif.stat().st_size} B, "
          f"CSV {p_csv.stat().st_size} B")
print("figures done:", OUT)
