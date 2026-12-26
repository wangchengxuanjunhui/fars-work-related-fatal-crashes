# -*- coding: utf-8 -*-
"""阶段2-B-工作相关致命道路事故：文档数字对账。核对 结果.md 中引用的关键数字与 results_stage2.json 一致。"""
import os, json, sys
sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
S2 = os.path.join(ROOT, "阶段2-B-工作相关致命道路事故")
res = json.load(open(os.path.join(S2, "results_stage2.json"), encoding="utf-8"))
doc = open(os.path.join(S2, "结果.md"), encoding="utf-8").read()
CHECKS = []
def c(name, token, cond=True):
    present = token in doc
    CHECKS.append({"name": name, "token": token, "present_in_doc": present, "pass": bool(present and cond)})
di = res["data_integrity"]
c("total_crashes", "881,056", di["all_crashes"] == 881056)
c("total_fatalities", "965,736", di["all_fatalities"] == 965736)
c("wi1_persons", "24,102", di["wi1_persons"] == 24102)
c("wi1_crashes", "23,025", di["wi1_crashes"] == 23025)
c("unknown_total", "80,259", di["wi9_unknown"] == 80259)
c("redacted_total", "1,770", di["wi7_redacted"] == 1770)
c("wi1_share_2.50", "2.50%", abs(di["wi1_share_all_pct"] - 2.50) < 0.01)
c("unknown_share_8.31", "8.31%", abs(di["unknown_share_pct"] - 8.31) < 0.01)
c("unknown_redacted_8.49", "8.49%", abs(di["unknown_redacted_share_pct"] - 8.49) < 0.01)
nb = res["national_burden"]
c("apc_wi1_2000", "−0.718%", nb["trends_loglin"]["wi1_persons"]["2000_2024"]["annual_pct"] == -0.718)
c("apc_mar_2000", "−0.911%", nb["trends_loglin"]["mar_adjusted_count"]["2000_2024"]["annual_pct"] == -0.911)
c("apc_mar_2010", "+1.050%", nb["trends_loglin"]["mar_adjusted_count"]["2010_2024"]["annual_pct"] == 1.05)
c("apc_all_2010", "+1.959%", nb["trends_loglin"]["all_fatalities"]["2010_2024"]["annual_pct"] == 1.959)
c("change_wi1_2000_2024", "−19.91%", nb["changes"]["2000_2024"]["wi1_persons"]["pct"] == -19.91)
c("change_wi1_2010_2024", "+10.01%", nb["changes"]["2010_2024"]["wi1_persons"]["pct"] == 10.01)
c("peak_wi1", "1,192", nb["peaks"]["wi1_peak"]["value"] == 1192)
c("low_wi1", "677", nb["peaks"]["wi1_low"]["value"] == 677)
c("slope_diff_2010", "0.01231", nb["slope_differences"]["2010_2024"]["wi1_vs_all_fatalities"]["diff_log_units_per_year"] == 0.01231)
ca = res["coding_audit"]
c("jumps_56", "56 个", ca["jumps_ge_20pp"]["n_state_years"] == 56)
c("jumps_states_21", "21 个州", ca["jumps_ge_20pp"]["n_states"] == 21)
c("jump_top_HI", "99.25%", ca["jumps_ge_20pp"]["jumps"][0]["unknown_share_from_pct"] == 99.25)
c("jump_top_CA", "76.21%", any(j["state_abbr"] == "CA" and j["unknown_share_to_pct"] == 76.21 for j in ca["jumps_ge_20pp"]["jumps"]))
c("high_cells_82", "82 个", ca["high_unknown_cells"]["unknown_ge_20pct"] == 82)
c("high_cells_31", "31 个", ca["high_unknown_cells"]["unknown_ge_50pct"] == 31)
c("high_cells_14", "14 个", ca["high_unknown_cells"]["unknown_ge_80pct"] == 14)
c("state_top_LA", "30.44%", ca["state_25y_unknown"]["top15"][0]["unknown_share_pct"] == 30.44)
c("state_top_TX", "26.62%", ca["state_25y_unknown"]["top15"][1]["unknown_share_pct"] == 26.62)
c("state2024_CA", "2,954", ca["state_2024_top_unknown"][0]["unknown_persons"] == 2954)
comp = res["composition"]
c("comp_driver", "79.60%", comp["overall_25y"][0]["share_pct"] == 79.6)
c("comp_pedestrian", "11.07%", comp["overall_25y"][2]["share_pct"] == 11.07)
c("comp_passenger", "8.40%", comp["overall_25y"][1]["share_pct"] == 8.4)
c("comp_2024_ped", "14.59%", [x for x in comp["year_2024"] if x["group"] == "pedestrian"][0]["share_pct"] == 14.59)
c("period_ped_2020", "12.44%", comp["periods"]["2020_2024"]["shares_pct"]["pedestrian"] == 12.44)
c("sex_male", "92.32%", comp["sex_25y"]["male"]["share_pct"] == 92.32)
c("sex_female", "7.63%", comp["sex_25y"]["female"]["share_pct"] == 7.63)
c("age_35_64", "15,660", comp["age_25y"]["35-44"]["deaths"] + comp["age_25y"]["45-54"]["deaths"] + comp["age_25y"]["55-64"]["deaths"] == 15660)
ge = res["geography_2015_2024"]
rr = {x["code"]: x for x in ge["rur_urb"]["by_code_2015_2024"]}
fn = {x["code"]: x for x in ge["func_sys"]["by_code_2015_2024"]}
c("geo_rural", "64.62%", rr["1"]["wi1_share_pct"] == 64.62)
c("geo_urban", "34.98%", rr["2"]["wi1_share_pct"] == 34.98)
c("geo_interstate", "33.30%", fn["1"]["wi1_share_pct"] == 33.3)
c("geo_chi_func", "3,455.985", ge["func_sys"]["chi_square_wi1_vs_all"]["chi2"] == 3455.985)
c("geo_chi_rur", "1,753.597", ge["rur_urb"]["chi_square_wi1_vs_all"]["chi2"] == 1753.597)
sens = res["sensitivity"]
c("sens_excl_pandemic", "−0.639%", sens["exclude_2020_2021"]["loglin_full_period"]["annual_pct"] == -0.639)
c("sens_excl_2024", "−0.694%", sens["exclude_2024"]["loglin_full_period"]["annual_pct"] == -0.694)
c("sens_drop_high", "−0.368%", sens["drop_unknown_redacted_ge_20_state_years"]["loglin_full_period"]["annual_pct"] == -0.368)
c("sens_drop_unstable", "−0.794%", sens["drop_unstable_states"]["loglin_full_period"]["annual_pct"] == -0.794)
c("sens_drop_top5", "−0.998%", sens["drop_top5_unknown_states"]["loglin_full_period"]["annual_pct"] == -0.998)
an = res["external_anchoring"]
c("anchor_2010", "81.74%", an["byler_2016_2010"]["single_source_coverage_pct"] == 81.74)
c("anchor_1114", "87.07%", an["rodriguez_acosta_2025_2011_2014"]["single_source_coverage_workers_pct"] == 87.07)
c("anchor_corrected_high", "29,485.5", an["byler_2016_2010"]["corrected_25y_exact"] == 29485.5)
c("anchor_corrected_low", "27,681.5", an["rodriguez_acosta_2025_2011_2014"]["corrected_25y_workers_exact"] == 27681.5)
c("assertion_summary_245", "245 项断言", res["assertion_summary"]["total"] == 245)
c("verify_summary_796", "796 项断言", json.load(open(os.path.join(S2, "verify_stage2_result.json"), encoding="utf-8"))["summary"]["total"] == 796)
passed = sum(1 for x in CHECKS if x["pass"])
out = {"meta": {"generated": "2026-12-27", "script": "_src/round017_radar/verify_stage2_doc_numbers_workinj.py",
                "purpose": "check key numbers cited in 结果.md are present and equal to results_stage2.json"},
       "summary": {"total": len(CHECKS), "passed": passed, "failed": len(CHECKS) - passed},
       "checks": CHECKS}
with open(os.path.join(S2, "stage2_numbers_reconciliation.json"), "w", encoding="utf-8") as fh:
    json.dump(out, fh, ensure_ascii=False, indent=1)
print("DOC NUMBER CHECKS", len(CHECKS), "passed", passed, "failed", len(CHECKS) - passed)
for x in CHECKS:
    if not x["pass"]:
        print("FAIL", x["name"], x["token"])
