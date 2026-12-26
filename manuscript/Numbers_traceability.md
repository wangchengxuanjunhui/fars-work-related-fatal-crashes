# Numbers traceability · Manuscript_en_v1_InjuryPrevention.md

> Date: 2026-12-27 ｜ Stage: 阶段3-B-工作相关致命道路事故 ｜ Target journal: Injury Prevention (BMJ)
> Manuscript: `Manuscript_en_v1_InjuryPrevention.md` (222 lines, 34,246 characters, 34,617 bytes, SHA-256 `8f3a18e3adb732e2a55eca5eb84aaf43e0692e9d211d6d7bd3aa1a25c7a0bde3`, main text 2,949 words, abstract 246 words, 6 keywords, 2 main tables, 2 figure legends, 28 references)
> Primary source: `阶段2-B-工作相关致命道路事故/results_stage2.json` (245 assertions, 0 failed) and `verify_stage2_result.json` (796 assertions, 0 failed). Stage 1 data integrity and data-source facts: `阶段1-B-工作相关致命道路事故/stage1_workinj_check.json` and `stage1_workinj_analysis.json`.
> Rule: every number in the abstract, main text and tables must either appear in `results_stage2.json`, be a derived percentage explicitly defined in `阶段2-B-工作相关致命道路事故/数据字典.md`, or be a literature-sourced value verified at abstract level in `refs_verify_v1_result.json` and the reference metadata cache. This file maps each claim to its JSON path.
> Machine verifier: `_src/round017_workinj/stage3/verify_numbers_en_v1.py` written 2026-12-27 and run on v1: 385 checks passed, 0 failed, result `verify_numbers_en_v1_result.json` (SHA-256 of verified manuscript `8f3a18e3adb732e2a55eca5eb84aaf43e0692e9d211d6d7bd3aa1a25c7a0bde3`), 0 uncovered numeric tokens, 4 v1 known-issue warnings from §13. This document is the human-readable map. Known follow-up items are listed in §13. Manuscript v2 (`Manuscript_en_v2_InjuryPrevention.md`, SHA-256 `4734975f897b222151975843aa31eb51204ba868431faa985f2ffbba81171e19`) resolves §13 items 1–4 and is reconciled by `verify_numbers_en_v2_result.json` (389 checks passed, 0 failed, 0 uncovered numeric tokens); see §14. Manuscript v3 (`Manuscript_en_v3_InjuryPrevention.md`, SHA-256 `f14ee579a1269868483279a957d2384bbbb4bab624b0caea9546f49fdcfe34fa`, 224 lines, 35,104 characters, 35,483 bytes, 2,999 main-text words, 249 abstract words, 29 references) implements Gate B v2 P0-1 and P1-1 to P1-7 and is reconciled by `verify_numbers_en_v3_result.json` (431 checks, 0 failed, 0 uncovered numeric tokens); see §15.

## 1. Data and sample integrity

| Claim in manuscript | Manuscript value | JSON path | JSON value | Location |
|---|---:|---|---:|---|
| Annual files 2000–2024 | 25 | `data_integrity.years`, `data_integrity.input_files`, `data_integrity.year_min`, `data_integrity.year_max` | 25, 25, 2000, 2024 | Methods, Results 1 |
| Total bytes of 25 files | 486,160,019 | `data_integrity.input_bytes` | 486160019 | Methods |
| Fatal crashes in 25 files | 881,056 | `data_integrity.all_crashes` | 881056 | Abstract, Methods, Results 1 |
| Fatalities in 25 files | 965,736 | `data_integrity.all_fatalities` | 965736 | Abstract, Methods, Results 1 |
| Person records in 25 files | 2,216,286 | `data_integrity.person_rows` | 2216286 | Methods |
| WORK_INJ=1 decedents | 24,102 | `data_integrity.wi1_persons` | 24102 | Abstract, Results 1, Results 2, Table 1 |
| WORK_INJ=1 share of all fatalities | 2.50% | `data_integrity.wi1_share_all_pct` | 2.5 | Abstract, Results 1 |
| WORK_INJ=1 crashes | 23,025 | `data_integrity.wi1_crashes` | 23025 | Abstract, Results 1, Results 2 |
| WORK_INJ=0 decedents | 859,604 (89.01%) | `data_integrity.wi0_persons` | 859604 (859604/965736 = 89.01%) | Results 1 |
| WORK_INJ=7 decedents | 1,770 (0.18%) | `data_integrity.wi7_redacted` | 1770 (1770/965736 = 0.18%) | Abstract, Results 1 |
| WORK_INJ=8 decedents | 1 (2002, Florida) | `data_integrity.wi8_not_applicable`, `coding_audit.anomaly_2002_fl` | 1 | Methods, Results 1 |
| WORK_INJ=9 decedents | 80,259 (8.31%) | `data_integrity.wi9_unknown` | 80259 (80259/965736 = 8.31%) | Abstract, Results 1 |
| Unknown or redacted share | 8.49% | `data_integrity.unknown_redacted_share_pct` | 8.49 | Key messages, Results 1, Discussion |
| State-year panel rows | 1,275 | `data_integrity.state_year_rows` | 1275 | Methods, Results 1 |
| Jurisdictions | 51 | `data_integrity.states_present` | 51 | Methods, Results 1 |
| Person-type panel rows | 150 | `data_integrity.person_panel_rows` | 150 | Methods (derived panels) |
| Demographics panel rows | 300 | `data_integrity.demographics_rows` | 300 | Methods (derived panels) |
| Geography panel rows | 240 | `data_integrity.geo_rows` | 240 | Methods (derived panels) |
| 2025 file not available | no 2025 file | Stage 1 retrieval log, `阶段1-B-工作相关致命道路事故/stage1_workinj_check.json` | FARS 2025 URL returned 404 at retrieval | Methods |
| Person-table fatalities match crash-table FATALS in every year | all 25 years | `阶段2-B-工作相关致命道路事故/build_meta.json` and `results_stage2.json` assertions | validated in stage 2 (assertions 0 failed) | Results 1 |
| State-year panel aggregates to national totals in every year | 51 x 25 | `results_stage2.json` assertions and `verify_stage2_result.json` | validated (assertions 0 failed) | Results 1 |
| Main-analysis assertions | 245 | `assertion_summary.total`, `assertion_summary.passed`, `assertion_summary.failed` | 245, 245, 0 | Methods, Results 1 |
| Independent verification assertions | 796 | `阶段2-B-工作相关致命道路事故/verify_stage2_result.json` `summary` | total 796, passed 796, failed 0 | Methods, Results 1 |

Derived-percentage formulas in this section: `wi0_persons / all_fatalities`, `wi7_redacted / all_fatalities`, `wi9_unknown / all_fatalities`, `(wi9_unknown + wi7_redacted) / all_fatalities`, `wi1_persons / all_fatalities`. All denominators are 965,736.

## 2. National series and changes (Table 1 and text)

All rows of Table 1 come from `national_burden.series_table[year=YYYY]`. Selected-year values used in the table:

| Year | all_fatalities | wi1_persons | wi1_crashes | wi1_share_all_pct | unknown_persons | redacted_persons | unknown_redacted_share_pct | mar_adjusted_count | upper_count |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2000 | 41,945 | 1,070 | 1,040 | 2.55 | 7,140 | 0 | 17.02 | 1,289.50 | 8,210 |
| 2005 | 43,510 | 1,192 | 1,133 | 2.74 | 3,695 | 0 | 8.49 | 1,302.62 | 4,887 |
| 2009 | 33,883 | 677 | 653 | 2.00 | 3,330 | 0 | 9.83 | 750.79 | 4,007 |
| 2010 | 32,999 | 779 | 754 | 2.36 | 1,477 | 0 | 4.48 | 815.50 | 2,256 |
| 2014 | 32,744 | 931 | 880 | 2.84 | 1,791 | 0 | 5.47 | 984.87 | 2,722 |
| 2019 | 36,355 | 1,005 | 945 | 2.76 | 2,394 | 0 | 6.59 | 1,075.85 | 3,399 |
| 2020 | 39,007 | 837 | 801 | 2.15 | 3,504 | 343 | 9.86 | 928.58 | 4,684 |
| 2021 | 43,230 | 873 | 843 | 2.02 | 4,616 | 356 | 11.50 | 986.45 | 5,845 |
| 2024 | 39,254 | 857 | 810 | 2.18 | 5,304 | 356 | 14.42 | 1,001.39 | 6,517 |

Every cell above equals the corresponding field rounded as printed: `unknown_redacted_share_pct` is rounded to 2 decimals (2000: 17.0223, 2021: 11.5013), `wi1_share_all_pct` to 2 decimals (2000: 2.551, 2024: 2.1832), `mar_adjusted_count` to 2 decimals, counts are integers.

| Claim in manuscript | Manuscript value | JSON path | JSON value | Location |
|---|---:|---|---:|---|
| 2000 work-related deaths, crashes | 1,070, 1,040 | `national_burden.series_table[year=2000]` | 1070, 1040 | Abstract, Results 2, Table 1 |
| 2024 work-related deaths, crashes | 857, 810 | `national_burden.series_table[year=2024]` | 857, 810 | Abstract, Results 2, Table 1 |
| 2000 to 2024 death change | −19.91% | `national_burden.changes.2000_2024.wi1_persons.pct` | −19.91 | Abstract, Results 2 |
| 2000 to 2024 crash change | −22.12% | `national_burden.changes.2000_2024.wi1_crashes.pct` | −22.12 | Results 2 |
| 2000 to 2024 all-fatalities change | −6.42% (41,945 to 39,254) | `national_burden.changes.2000_2024.all_fatalities` | start 41945, end 39254, pct −6.42 | Results 2 |
| 2000 to 2024 all-crashes change | −3.28% (37,526 to 36,297) | `national_burden.changes.2000_2024.all_crashes` | start 37526, end 36297, pct −3.28 | Results 2 (implicit) |
| 2010 to 2024 death change | +10.01% (779 to 857) | `national_burden.changes.2010_2024.wi1_persons` | start 779, end 857, pct 10.01 | Results 2 |
| 2010 to 2024 crash change | +7.43% (754 to 810) | `national_burden.changes.2010_2024.wi1_crashes` | start 754, end 810, pct 7.43 | Results 2 |
| 2010 to 2024 all-fatalities change | +18.96% (32,999 to 39,254) | `national_burden.changes.2010_2024.all_fatalities` | start 32999, end 39254, pct 18.96 | Results 2 (implicit) |
| 2000 to 2019 death change | −6.07% (1,070 to 1,005) | `national_burden.changes.2000_2019.wi1_persons` | start 1070, end 1005, pct −6.07 | Results 2 (implicit) |
| 2020 to 2024 death change | +2.39% (837 to 857) | `national_burden.changes.2020_2024.wi1_persons` | start 837, end 857, pct 2.39 | Results 2 (implicit) |
| Peak year and value | 2005, 1,192 | `national_burden.peaks.wi1_peak` | year 2005, value 1192 | Results 2 |
| Low year and value | 2009, 677 | `national_burden.peaks.wi1_low` | year 2009, value 677 | Results 2 |
| Highest work-related share | 2.84% in 2014 | `national_burden.peaks.wi1_share_peak` | year 2014, value 2.8433 | Results 2 |
| Lowest work-related share | 2.00% in 2009 | `national_burden.peaks.wi1_share_low` | year 2009, value 1.9981 | Results 2 |
| 2024 share of all fatalities | 2.18% | `national_burden.series_table[year=2024].wi1_share_all_pct` | 2.1832 | Results 2, Table 1 |
| Upper bound 2000 | 8,210 (19.57%) | `national_burden.series_table[year=2000].upper_count`, `upper_share_pct` | 8210, 19.5733 | Results 2 |
| Upper bound 2024 | 6,517 (16.60%) | `national_burden.series_table[year=2024].upper_count`, `upper_share_pct` | 6517, 16.6021 | Results 2 |

## 3. Trend estimates (Table 2, Results and Discussion)

Log-linear annual change, 95% CI, R² and p come from `national_burden.trends_loglin.<series>.<window>.{annual_pct, ci_low, ci_high, r2, p}`. Quasi-Poisson IRR, 95% CI and p come from `national_burden.trends_qpoisson.<series>.<window>.{irr, ci_low, ci_high, p}`.

| Series and window | Manuscript value | JSON path | JSON value | Location |
|---|---:|---|---:|---|
| Observed WORK_INJ=1, 2000–2024 | −0.718% (−1.209 to −0.225), R² 0.156, p=0.004 | `trends_loglin.wi1_persons.2000_2024` | annual_pct −0.718, ci_low −1.209, ci_high −0.225, r2 0.1559, p 0.00438 | Abstract, Results 2, Table 2 |
| Observed WORK_INJ=1, 2000–2024 quasi-Poisson | IRR 0.9924 (0.9860 to 0.9988), p=0.020 | `trends_qpoisson.wi1_persons.2000_2024` | irr 0.9924, ci_low 0.986, ci_high 0.9988, p 0.02002 | Results 2, Table 2 |
| Observed WORK_INJ=1, 2000–2019 | −0.913% (−1.613 to −0.209), p=0.011 | `trends_loglin.wi1_persons.2000_2019` | annual_pct −0.913, ci_low −1.613, ci_high −0.209, p 0.01115, r2 0.1458 | Results 2, Table 2 |
| Observed WORK_INJ=1, 2010–2024 | +0.711% (−0.301 to 1.734), R² 0.128, p=0.169 | `trends_loglin.wi1_persons.2010_2024` | annual_pct 0.711, ci_low −0.301, ci_high 1.734, r2 0.1282, p 0.16906 | Abstract, Results 2, Table 2 |
| Observed WORK_INJ=1, 2010–2024 quasi-Poisson | IRR 1.0070 (0.9969 to 1.0172), p=0.177 | `trends_qpoisson.wi1_persons.2010_2024` | irr 1.007, ci_low 0.9969, ci_high 1.0172, p 0.17653 | Results 2, Table 2 |
| Observed WORK_INJ=1, 2020–2024 | +1.154% (−3.702 to 6.255), p=0.647 | `trends_loglin.wi1_persons.2020_2024` | annual_pct 1.154, ci_low −3.702, ci_high 6.255, p 0.64749 | Results 2 |
| MAR-adjusted, 2000–2024 | −0.911% (−1.398 to −0.422), p<0.001 | `trends_loglin.mar_adjusted_count.2000_2024` | annual_pct −0.911, ci_low −1.398, ci_high −0.422, p 0.00027, r2 0.2257 | Abstract, Results 2, Table 2 |
| MAR-adjusted, 2000–2024 quasi-Poisson | IRR 0.9902 (0.9838 to 0.9966), p=0.003 | `trends_qpoisson.mar_adjusted_count.2000_2024` | irr 0.9902, ci_low 0.9838, ci_high 0.9966, p 0.00273 | Table 2 |
| MAR-adjusted, 2010–2024 | +1.050% (0.223 to 1.883), p=0.013 | `trends_loglin.mar_adjusted_count.2010_2024` | annual_pct 1.05, ci_low 0.223, ci_high 1.883, p 0.01273, r2 0.3239 | Abstract, Results 2, Table 2 |
| MAR-adjusted, 2010–2024 quasi-Poisson | IRR 1.0101 (1.0018 to 1.0184), p=0.017 | `trends_qpoisson.mar_adjusted_count.2010_2024` | irr 1.0101, ci_low 1.0018, ci_high 1.0184, p 0.01651 | Results 2, Table 2 |
| All traffic fatalities, 2000–2024 | −0.330% (−0.806 to 0.148), p=0.176 | `trends_loglin.all_fatalities.2000_2024` | annual_pct −0.33, ci_low −0.806, ci_high 0.148, p 0.17592 | Results 2, Table 2 |
| All traffic fatalities, 2000–2024 quasi-Poisson | IRR 0.9965 (0.9911 to 1.0020), p=0.218 | `trends_qpoisson.all_fatalities.2000_2024` | irr 0.9965, ci_low 0.9911, ci_high 1.002, p 0.21822 | Table 2 |
| All traffic fatalities, 2010–2024 | +1.959% (1.400 to 2.520), p<0.001 | `trends_loglin.all_fatalities.2010_2024` | annual_pct 1.959, ci_low 1.4, ci_high 2.52, p 0.0, r2 0.8033 | Abstract, Results 2, Table 2 |
| All traffic fatalities, 2010–2024 quasi-Poisson | IRR 1.0196 (1.0142 to 1.0251), p<0.001 | `trends_qpoisson.all_fatalities.2010_2024` | irr 1.0196, ci_low 1.0142, ci_high 1.0251, p 0.0 | Results 2, Table 2 |
| Observed share trend 2000–2024 | −0.009 pp/year (−0.0194 to 0.0014), p=0.089 | `trends_loglin.wi1_share_all_pct.linear.2000_2024` | slope_pp_per_year −0.009, ci_low −0.0194, ci_high 0.0014, p 0.08923 | Results 2 |
| Observed share trend 2010–2024 | −0.0294 pp/year (−0.0538 to −0.0049), p=0.018 | `trends_loglin.wi1_share_all_pct.linear.2010_2024` | slope_pp_per_year −0.0294, ci_low −0.0538, ci_high −0.0049, p 0.01846 | Results 2 |
| Slope difference 2000–2024 (all minus observed) | p=0.267 | `slope_differences.2000_2024.wi1_vs_all_fatalities` | diff 0.0039, se 0.00352, z 1.11, p 0.26713 | Results 2 |
| Slope difference 2010–2024 (all minus observed) | 0.01231 log units/year (SE 0.00587, z=2.098, p=0.036) | `slope_differences.2010_2024.wi1_vs_all_fatalities` | diff_log_units_per_year 0.01231, se 0.00587, z 2.098, p 0.03591 | Abstract, Results 2, Table 2 note |
| Slope difference 2010–2024, MAR vs all (not printed in manuscript) | p=0.076 | `slope_differences.2010_2024.mar_adjusted_vs_all_fatalities` | diff 0.00896, se 0.00504, z 1.777, p 0.07565 | See §13 item 2 |

## 4. Coding audit

| Claim in manuscript | Manuscript value | JSON path | JSON value | Location |
|---|---:|---|---:|---|
| National unknown share range | 3.23% in 2017 to 17.02% in 2000 | `coding_audit.national_unknown_series[year=2017].unknown_share_pct`, `[year=2000].unknown_share_pct` | 3.2317, 17.0223 | Results 3 |
| Unknown decedents range | 1,211 (2017) to 7,140 (2000) | `coding_audit.national_unknown_series[year=2017].unknown_persons`, `[year=2000].unknown_persons` | 1211, 7140 | Results 3 (implicit) |
| Redacted codes years and counts | 2020–2024, 336 to 379 per year | `coding_audit.national_unknown_series[year=2020..2024].redacted_persons` | 343, 356, 336, 379, 356 | Results 1, Results 3 |
| Redacted share range | 0.79% to 0.92% | `national_burden.series_table[year=2022].redacted_share_pct`, `[year=2023].redacted_share_pct` | 0.7865, 0.9238 | Results 1 |
| Qualifying jumps, unknown share | 56 state-years, 21 states | `coding_audit.jumps_ge_20pp.n_state_years`, `.n_states` | 56, 21 | Abstract, Key messages, Results 3, Discussion |
| Qualifying jumps, unknown plus redacted | 57 state-years, 22 states, adds Iowa | `coding_audit.jumps_unknown_redacted_ge_20pp.n_state_years`, `.n_states`, `.states` | 57, 22, states includes IA | Results 3 |
| Largest decreases | HI 2003–2004 99.25 to 3.52, MD 2000–2001 91.67 to 3.79, TX 2000–2001 96.93 to 12.53, PA 2016–2017 97.14 to 13.28 | `coding_audit.jumps_ge_20pp.jumps[...]` ordered by `delta_pp` ascending | −95.73, −87.87, −84.4, −83.86 | Results 3 |
| Largest increases | CA 2023–2024 4.01 to 76.21 (+72.21 pp), WI 2023–2024 0.17 to 69.92 (+69.75 pp), HI 2001–2002 17.14 to 81.51 (+64.37 pp) | `coding_audit.jumps_ge_20pp.jumps[...]` ordered by `delta_pp` descending | 72.21, 69.75, 64.37 | Results 3 |
| 2024 California unknown | 2,954 (76.21% of state fatalities), 55.7% of national 5,304 | `coding_audit.state_2024_top_unknown[state=CA]` | unknown_persons 2954, unknown_share_pct 76.2126, all_fatalities 3876 (2954/5304 = 55.7%) | Results 3 |
| 2024 Texas unknown | 796 (19.13%) | `coding_audit.state_2024_top_unknown[state=TX]` | unknown_persons 796, unknown_share_pct 19.1346 | Results 3 |
| 2024 Wisconsin unknown | 416 (69.92%) | `coding_audit.state_2024_top_unknown[state=WI]` | unknown_persons 416, unknown_share_pct 69.916 | Results 3 |
| 2024 New Mexico unknown | 188 (45.97%) | `coding_audit.state_2024_top_unknown[state=NM]` | unknown_persons 188, unknown_share_pct 45.9658 | Results 3 |
| High-unknown cells | 1,164 cells at least 100 fatalities, 82 at least 20%, 31 at least 50%, 14 at least 80%, 12 states with a cell at least 50% | `coding_audit.high_unknown_cells` | cells_ge_100 1164, unknown_ge_20pct 82, unknown_ge_50pct 31, unknown_ge_80pct 14, states_with_any_ge_50pct 12 | Results 3 |
| Highest 25-year state unknown shares | LA 30.44, TX 26.62, NY 24.67, VA 17.22, GA 15.32 | `coding_audit.state_25y_unknown.top15[0..4]` | 30.44, 26.62, 24.67, 17.22, 15.32 | Results 3, Discussion |
| State median and range | median 2.28% (0.03% to 30.44%) | `coding_audit.state_25y_unknown.median_pct`, `.min_pct`, `.max_pct` | 2.28, 0.03, 30.44 | Results 3 |
| Five highest-unknown states | LA, TX, NY, VA, GA | `coding_audit.state_25y_unknown.top5_states` | ["LA","TX","NY","VA","GA"] | Methods |
| 21 unstable states (names) | Alabama, California, Georgia, Hawaii, Indiana, Louisiana, Massachusetts, Maryland, Michigan, Minnesota, North Carolina, New Mexico, Nevada, New York, Ohio, Oklahoma, Pennsylvania, Texas, Virginia, Wisconsin, Wyoming | `coding_audit.unstable_states`, `.unstable_states_definition` | 21 abbrs matching the names in order | Results 3, Methods |
| 2002 Florida code 8 record | 1 record, STATE 22, ST_CASE 220114, PER_NO 2 | `coding_audit.anomaly_2002_fl.record` | year 2002, STATE 22, ST_CASE 220114, PER_NO 2, INJ_SEV 4, WORK_INJ 8 | Methods, Results 1 |

## 5. Composition of decedents

`composition.overall_25y[group=...]` and `composition.year_2024[group=...]` carry deaths, share_pct, wilson_low_pct and wilson_high_pct.

| Group | 25-year deaths (share, Wilson CI) | JSON path | 2024 deaths (share) | JSON path | Location |
|---|---:|---|---:|---|---|
| Driver | 19,185 (79.60%, 79.09 to 80.10) | `overall_25y[group=driver]` | 653 (76.20%) | `year_2024[group=driver]` | Abstract, Results 4, Discussion |
| Passenger | 2,025 (8.40%, 8.06 to 8.76) | `overall_25y[group=passenger]` | 68 (7.93%) | `year_2024[group=passenger]` | Results 4 |
| Pedestrian | 2,669 (11.07%, 10.68 to 11.48) | `overall_25y[group=pedestrian]` | 125 (14.59%) | `year_2024[group=pedestrian]` | Abstract, Results 4, Discussion |
| Bicyclist | 42 (0.17%) | `overall_25y[group=bicyclist]` | 1 (0.12%) | `year_2024[group=bicyclist]` | Results 4 |
| Other nonmotorist | 25 (0.10%) | `overall_25y[group=other_nonmotorist]` | 0 | `year_2024[group=other_nonmotorist]` | Results 4 |
| Other or unknown | 156 (0.65%) | `overall_25y[group=other_unknown]` | 10 (1.17%) | `year_2024[group=other_unknown]` | Results 4 |

| Claim in manuscript | Manuscript value | JSON path | JSON value | Location |
|---|---:|---|---:|---|
| Pedestrian share by period | 9.90%, 11.72%, 12.44% | `composition.periods.2000_2009.shares_pct.pedestrian`, `2010_2019`, `2020_2024` | 9.9, 11.72, 12.44 | Results 4, Discussion |
| Passenger share by period | 9.50%, 7.65%, 7.42% | `composition.periods.*.shares_pct.passenger` | 9.5, 7.65, 7.42 | Results 4 |
| Driver share by period | near 79% | `composition.periods.*.shares_pct.driver` | 79.68, 79.63, 79.35 | Results 4 |
| Period chi-square, six categories | 58.092, df 10, p<0.001, V 0.0347 | `composition.period_chi_square.three_by_six` | chi2 58.092, df 10, p 8.31e-09, cramers_v 0.0347 | Results 4 |
| Period chi-square, four collapsed categories | 51.789, df 6, p<0.001, V 0.0328 | `composition.period_chi_square.three_by_four_collapsed` | chi2 51.789, df 6, p 2.06e-09, cramers_v 0.0328 | Results 4 |
| Pedestrian trend 2000–2024 | +0.457% (−0.316 to 1.237), p=0.247 | `composition.pedestrian_trends.loglin_2000_2024` | annual_pct 0.457, ci_low −0.316, ci_high 1.237, p 0.24704 | Results 4 |
| Pedestrian trend 2010–2024 | +1.380% (p=0.164) | `composition.pedestrian_trends.loglin_2010_2024` | annual_pct 1.38, ci_low −0.557, ci_high 3.356, p 0.16383 | Results 4 |
| Sex 25-year | men 22,251 (92.32%), women 1,838 (7.63%), unknown 13 (0.05%) | `composition.sex_25y` | male 22251/92.32, female 1838/7.63, unknown 13/0.05 | Results 4, Discussion |
| Age 35–64 combined | 15,660 (64.97%) | `composition.age_25y.35-44`, `45-54`, `55-64` | 5074 + 5705 + 4881 = 15660, 15660/24102 = 64.97% | Results 4, Discussion |
| Age 45–54 | 5,705 (23.67%) | `composition.age_25y.45-54` | deaths 5705, share_pct 23.67 | Results 4 |
| Age 35–44 | 5,074 (21.05%) | `composition.age_25y.35-44` | deaths 5074, share_pct 21.05 | Results 4 |
| Age 55–64 | 4,881 (20.25%) | `composition.age_25y.55-64` | deaths 4881, share_pct 20.25 | Results 4 |
| Age 25–34 | 3,990 (16.55%) | `composition.age_25y.25-34` | deaths 3990, share_pct 16.55 | Results 4 |
| Age 65 or older | 2,541 (10.54%) | `composition.age_25y.65-74`, `75+` | 1900 + 641 = 2541, 2541/24102 = 10.54% | Results 4 |

## 6. Roadway environment, 2015–2024

`geography_2015_2024.{func_sys,rur_urb,light_cond}` each contain `total_wi1_crashes` (9,003), `total_all_crashes` (358,460), `by_code_2015_2024`, `chi_square_wi1_vs_all` and `year_2024`.

| Claim in manuscript | Manuscript value | JSON path | JSON value | Location |
|---|---:|---|---:|---|
| 2015–2024 work-related crashes vs all fatal crashes | 9,003 vs 358,460 | `geography_2015_2024.func_sys.total_wi1_crashes`, `.total_all_crashes` | 9003, 358460 | Results 5 |
| Interstate work-related crashes | 2,998 (33.30%, 32.33 to 34.28) | `func_sys.by_code_2015_2024[code=1]` | wi1_crashes 2998, wi1_share_pct 33.3, wilson_low 32.33, wilson_high 34.28 | Results 5, Discussion |
| Other freeways | 442 (4.91%) | `func_sys.by_code_2015_2024[code=2]` | 442, 4.91 | Results 5 |
| Interstate or freeway combined | 3,440 (38.21%) vs 16.91% all | derived from `func_sys.by_code_2015_2024[code=1,2].wi1_crashes`, `.all_share_pct` | 2998 + 442 = 3440, 3440/9003 = 38.21%, 12.5 + 4.41 = 16.91% | Results 5 |
| Functional-class chi-square | 3,455.985, df 9, p<0.001, V 0.0970 | `func_sys.chi_square_wi1_vs_all` | chi2 3455.985, df 9, p 0.0, cramers_v 0.097 | Results 5 |
| Rural crashes | 5,818 (64.62%, 63.63 to 65.60) vs 42.56% all | `rur_urb.by_code_2015_2024[code=1]` | wi1_crashes 5818, wi1_share_pct 64.62, wilson CI 63.63–65.6, all_share_pct 42.56 | Abstract, Results 5, Discussion |
| Urban crashes | 3,149 (34.98%) vs 57.02% all | `rur_urb.by_code_2015_2024[code=2]` | 3149, 34.98, all_share_pct 57.02 | Results 5 |
| Rural-urban chi-square | 1,753.597, df 4, p<0.001, V 0.0691 | `rur_urb.chi_square_wi1_vs_all` | chi2 1753.597, df 4, p 0.0, cramers_v 0.0691 | Results 5 |
| Daylight crashes | 5,658 (62.85%) vs 46.14% all | `light_cond.by_code_2015_2024[code=1]` | 5658, 62.85, all_share_pct 46.14 | Results 5 |
| Lighting chi-square | 1,403.830, df 8, p<0.001, V 0.0618 | `light_cond.chi_square_wi1_vs_all` | chi2 1403.83, df 8, p 8.41e-298, cramers_v 0.0618 | Results 5 |
| 2024 rural crashes | 517 (63.83%) | `rur_urb.year_2024.by_code[code=1]` | wi1_crashes 517, wi1_share_pct 63.83 | Results 5 |
| 2024 Interstate or freeway crashes | 288 (35.56%) | `func_sys.year_2024.by_code[code=1,2]` | 253 + 35 = 288, 288/810 = 35.56% | Results 5 |

## 7. Sensitivity analyses

All values come from `sensitivity.<scenario>.loglin_full_period` (2000–2024 observed), `.loglin_since_2010` (2010–2024 observed), `.loglin_mar_full_period` (2000–2024 MAR) and `.loglin_mar_since_2010` (2010–2024 MAR). The manuscript text prints the observed values for selected scenarios and only states direction for the rest.

| Scenario | 2000–2024 observed | p | 2010–2024 observed | p | Source key |
|---|---:|---:|---:|---:|---|
| Main analysis | −0.718% (−1.209 to −0.225) | 0.004 | +0.711% (−0.301 to 1.734) | 0.169 | `national_burden.trends_loglin.wi1_persons` |
| Exclude 2020–2021 | −0.639% | 0.015 | +1.001% | 0.112 | `sensitivity.exclude_2020_2021` |
| Exclude 2024 | −0.694% | 0.012 | +1.089% (0.093 to 2.096) | 0.032 | `sensitivity.exclude_2024` |
| Exclude 2020–2021 and 2024 | −0.589% | 0.044 | +1.652% | 0.003 | `sensitivity.exclude_2020_2021_2024` |
| Exclude 2000 | −0.690% | 0.020 | +0.711% | 0.169 | `sensitivity.exclude_2000` |
| 2010–2019 only | not estimated | not estimated | +2.709% (1.835 to 3.590) | <0.001 | `sensitivity.window_2010_2019` (all fields are the 2010–2019 estimate) |
| Drop state-years with unknown plus redacted at least 20% | −0.368% (−0.952 to 0.220) | 0.220 | +1.019% (−0.176 to 2.227) | 0.095 | `sensitivity.drop_unknown_redacted_ge_20_state_years` |
| Drop 21 unstable states | −0.794% | 0.007 | +1.433% | <0.001 | `sensitivity.drop_unstable_states` |
| Drop five highest-unknown states | −0.998% | <0.001 | +0.978% | 0.052 | `sensitivity.drop_top5_unknown_states` |

MAR-adjusted sensitivity values cited or checked:

| Scenario | 2000–2024 MAR | 2010–2024 MAR | JSON path |
|---|---:|---:|---|
| Main analysis | −0.911% (p<0.001) | +1.050% (p=0.013) | `national_burden.trends_loglin.mar_adjusted_count` |
| Drop state-years with unknown plus redacted at least 20% | −0.393% (p=0.208) | +1.157% (p=0.065) | `sensitivity.drop_unknown_redacted_ge_20_state_years.loglin_mar_*` |
| Drop 21 unstable states | −0.858% (p=0.004) | +1.470% (p<0.001) | `sensitivity.drop_unstable_states.loglin_mar_*` |
| Drop five highest-unknown states | −1.187% (p<0.001) | +1.222% (p=0.010) | `sensitivity.drop_top5_unknown_states.loglin_mar_*` |
| Exclude 2024 | −0.985% (p<0.001) | +1.221% (p=0.013) | `sensitivity.exclude_2024.loglin_mar_*` |
| 2010–2019 only | not applicable | +2.647% (p<0.001) | `sensitivity.window_2010_2019.loglin_mar_*` |

## 8. External calibration

| Claim in manuscript | Manuscript value | JSON path | JSON value | Location |
|---|---:|---|---:|---|
| 2010 CFOI highway transportation cases | 1,044 | `external_anchoring.byler_2016_2010.cfoi_highway_transport_cases` | 1044 | Methods, Results 6, Discussion |
| 2010 matched cases | 953 | `external_anchoring.byler_2016_2010.matched_to_fars` | 953 | Results 6 |
| Matched share | 91.28% | `external_anchoring.byler_2016_2010.matched_share_of_cfoi_pct` | 91.28 | Results 6 (and Introduction 953 of 1,044) |
| FARS 2010 work-related deaths | 779 | `external_anchoring.byler_2016_2010.fars_2010_wi1_persons` | 779 | Results 6 |
| Single-source coverage 2010 | 81.74% | `external_anchoring.byler_2016_2010.single_source_coverage_pct` | 81.74 | Abstract, Key messages, Results 6, Discussion |
| Exact factor 2010 | 1.2234 | `external_anchoring.byler_2016_2010.undercount_factor_exact` | 1.2234 | Results 6 |
| 2011–2014 FARS deaths | 3,535 | `external_anchoring.rodriguez_acosta_2025_2011_2014.fars_2011_2014_wi1_persons` | 3535 | Results 6 |
| 2011–2014 matched workers | 4,060 | `external_anchoring.rodriguez_acosta_2025_2011_2014.matched_workers` | 4060 | Introduction, Results 6 |
| Worker coverage | 87.07% | `external_anchoring.rodriguez_acosta_2025_2011_2014.single_source_coverage_workers_pct` | 87.07 | Abstract, Key messages, Results 6, Discussion |
| Exact worker factor | 1.1485 | `external_anchoring.rodriguez_acosta_2025_2011_2014.undercount_factor_workers_exact` | 1.1485 | Results 6 |
| 2011–2014 matched crashes | 3,822 | `external_anchoring.rodriguez_acosta_2025_2011_2014.matched_crashes` | 3822 | Introduction, Results 6 |
| 2011–2014 FARS crashes | 3,368 | `external_anchoring.rodriguez_acosta_2025_2011_2014.fars_2011_2014_wi1_crashes` | 3368 | Results 6 |
| Crash coverage | 88.12% | `external_anchoring.rodriguez_acosta_2025_2011_2014.single_source_coverage_crashes_pct` | 88.12 | Results 6 |
| Matched drivers | 3,581 (88.20%) | `matched_drivers`, `matched_driver_share_pct` | 3581, 88.2 | Introduction, Results 6 |
| FARS 2011–2014 drivers | 2,822 (79.83%) | `fars_2011_2014_drivers`, `fars_2011_2014_driver_share_pct` | 2822, 79.83 | Results 6 |
| 25-year calibrated range | 27,681.5 and 29,485.5, order 27,700–29,500 | `external_anchoring.corrected_25y_range_exact` | [27681.5, 29485.5] | Abstract, Key messages, Results 6, Discussion |

Derived formula for the exact range: `24,102 x 4,060 / 3,535 = 27,681.5` and `24,102 x 953 / 779 = 29,485.5`. The rounded-factor range `[27693.2, 29476.7]` is stored in `corrected_25y_range_rounded_factor` and is not used in the manuscript text.

## 9. Literature-sourced numbers

These numbers do not come from `results_stage2.json`. They are values stated in cited publications or manuals and were checked against the publication abstract or title on 2026-12-27. Existence and bibliographic metadata were verified for all 28 references in `refs_verify_v1_result.json` (25 DOI VERIFIED, 2 PMID VERIFIED_PMID, 1 report without identifier).

| Number in manuscript | Source in manuscript | Verification source | Status |
|---|---|---|---|
| 22% (US share of work-related deaths from motor vehicle traffic incidents, 1989–1992) | Driscoll et al 2005 [2] | `paper_get` abstract 2026-12-27: "16% (NZ), 22% (US), and 31% (Australia) of all work related deaths" | Confirmed |
| 1989–1992 (US window) | Driscoll et al 2005 [2] | same abstract | Confirmed |
| 1992–2002 and 2003–2008 MMWR windows | CDC MMWR [3,4] | reference titles in `refs_verify_v1_result.json` | Confirmed from title |
| 2011–2014 matched window, 3,822 crashes, 4,060 workers, 3,581 drivers | Rodríguez-Acosta et al 2025 [7] | `external_anchoring` JSON and stage 1 extraction | Confirmed |
| 2010 matched window, 1,044 cases, 953 matched | Byler et al 2016 [6] | `external_anchoring` JSON and stage 1 extraction | Confirmed |
| 5,835 fatalities and 209 at work, West Virginia 2000–2017 | Rudisill et al 2019 [8] | `paper_get` abstract 2026-12-27: "Among the 5,835 individuals fatally injured in crashes, 209 were designated 'at work'" | Confirmed |
| 50-state quarterly panel 2004–2012 | French and Gumus 2021 [10] | stage 1 literature table (`阶段1-B-工作相关致命道路事故/...简报.md` line 117) | Recorded from abstract |
| 31% (Brazil road traffic deaths exceeded official figure by 31% in 2019) | Bhalla et al 2023 [22] | `paper_get` abstract 2026-12-27: "road traffic deaths in 2019 exceeded the official figure by 31%" | Confirmed |
| 1990–2019 GBD window | Lai et al 2024 [1] | reference title | Confirmed from title |
| 2016–2019 Medicare window | McFalls et al 2025 [17] | reference title | Confirmed from title |
| 2013–2023 Chile window | Gray-Gariazzo et al 2026 [16] | reference title | Confirmed from title |
| 1992–2017 North Carolina window | Martin et al 2024 [24] | reference title | Confirmed from title |
| 2013–2024 Victoria window | Wah et al 2026 [25] | reference title | Confirmed from title |
| 1975–2009 FARS analytical reference guide | NHTSA [28] | reference entry and manual excerpts cache | Confirmed as title |

No other numeric claim from the literature appears in the abstract, main text, tables or figure legends. References [5,9,11–15,18–21,23,26,27] are cited without a numeric value attached, except [19,20] for the general statement on coding completeness and [26,27] for prevention and equity, both qualitative.

## 10. Reference and metadata counts

| Item | Manuscript value | Check | JSON or file source |
|---|---:|---|---|
| Reference entries | 28 | all 28 cited in text, no out-of-range citation | manuscript `## References`, `refs_verify_v1_result.json` |
| Injury Prevention articles | 13 (refs 1, 2, 15, 16, 17, 19–26) | of which 12 published 2021–2026 (all except Driscoll 2005, ref 2) | manuscript reference list |
| Note on self-citation count | 12 in 2021–2026 | >= 3 required. Ref 9 is Traffic Injury Prevention, not Injury Prevention, and is not counted as a self-citation | audit script `audit_citations_v1.py` |
| Keywords | 6 | work-related injury, road traffic crash, FARS, WORK_INJ, occupational safety, coding completeness | manuscript `**Keywords:**` line |
| Main tables | 2 | Table 1 and Table 2 | manuscript `## Tables` |
| Figure legends | 2 | Figure 1 and Figure 2, captions only, figures not yet generated | manuscript `## Figure legends` |
| Word count claim | 2,949 | Introduction body (after `## Introduction` heading) to Conclusions, tokens containing letters or digits, excluding 14 Markdown heading markers. Raw whitespace split of same span is 2,963. Both below 3,000 | counted by `check_wordcounts_v3.py` |
| Abstract word count claim | 246 | text after `## Abstract` heading to `## Key messages`, whitespace split. Below 250 | counted by `check_wordcounts_v3.py` |
| Lines, characters, bytes | 222, 34,246, 34,617 | fixed on 2026-12-27 | file properties |

## 11. Derived percentages and rounding conventions

All percentages not directly stored in JSON are simple ratios of two JSON counts and are rounded to two decimals, except where noted.

| Derived value | Formula | Result | Location |
|---|---:|---:|---|
| WORK_INJ=0 share | 859,604 / 965,736 | 89.01% | Results 1 |
| WORK_INJ=7 share | 1,770 / 965,736 | 0.18% | Results 1 |
| WORK_INJ=9 share | 80,259 / 965,736 | 8.31% | Results 1 |
| Unknown plus redacted share | (80,259 + 1,770) / 965,736 | 8.49% | Results 1 |
| WORK_INJ=1 share | 24,102 / 965,736 | 2.50% | Results 1 |
| 2017 unknown share | 1,211 / 37,473 | 3.23% | Results 3 (matches field 3.2317) |
| California share of 2024 national unknown | 2,954 / 5,304 | 55.7% | Results 3, Discussion |
| Interstate or freeway share 2015–2024 | (2,998 + 442) / 9,003 | 38.21% | Results 5 |
| All-crash Interstate or freeway share | 12.50% + 4.41% | 16.91% | Results 5 |
| 2024 rural share | 517 / 810 | 63.83% | Results 5 |
| 2024 Interstate or freeway share | (253 + 35) / 810 | 35.56% | Results 5 |
| Age 35–64 combined | (5,074 + 5,705 + 4,881) / 24,102 | 64.97% | Results 4 |
| Age 65 or older combined | (1,900 + 641) / 24,102 | 10.54% | Results 4 |
| Excess deaths calibration lower | 24,102 x 4,060 / 3,535 | 27,681.5 | Results 6, Table 2 note |
| Excess deaths calibration upper | 24,102 x 953 / 779 | 29,485.5 | Results 6 |

Rounding rule: percentages stored with four decimals in JSON are printed with two decimals in the text except p values and CIs, which keep three decimals. p values below 0.001 are printed as `<0.001`. Numbers in the 27,700–29,500 summary are rounded from 27,681.5 and 29,485.5 to the nearest hundred.

## 12. Table-level checks

| Table | Rows and columns checked | Result |
|---|---|---|
| Table 1 | 9 selected years x 10 columns, all cells match `national_burden.series_table` | 90/90 match |
| Table 2 | 7 rows x 6 columns, all cells match `trends_loglin`, `trends_qpoisson` and `slope_differences` | 42/42 match |
| Table 1 note | MAR definition, upper-bound definition, source wording | Wording matches `数据字典.md` definitions |
| Table 2 note | slope difference 0.01231, SE 0.00587, z 2.098, p 0.036 | Matches `slope_differences.2010_2024.wi1_vs_all_fatalities` |

## 13. Known mismatches and follow-up items for v2

Four items below are recorded rather than silently corrected. Items 1 to 3 are wording or claim errors relative to `results_stage2.json` and must be fixed in the v2 manuscript before gate B. Item 4 is a citation attribution issue.

1. **Discussion and Limitations misstate the unstable-state sensitivity.** Manuscript line 127 says "the 21 unstable states drove the positive adjusted trend for 2010–2024", and line 133 says the adjusted 2010–2024 direction "was sensitive to unstable states". In `results_stage2.json`, `sensitivity.drop_unstable_states.loglin_mar_2010_2024.annual_pct` is +1.470 (p<0.001) and `sensitivity.drop_top5_unknown_states.loglin_mar_2010_2024.annual_pct` is +1.222 (p=0.010), so removing the 21 unstable states does not remove the positive adjusted trend. The adjusted trend becomes non-significant only under `drop_unknown_redacted_ge_20_state_years` (+1.157, p=0.065). Fix in v2: replace "drove the positive adjusted trend" with a statement that the positive adjusted 2010–2024 trend persisted after removing unstable or top-five states (MAR +1.470% and +1.222%, both p<0.05) and became non-significant only when high-unknown state-years were excluded (+1.157%, p=0.065). Update the Limitations sentence in the same way.

2. **Sensitivity summary sentence overstates the direction across all eight scenarios.** Manuscript line 119 says "Across the eight sensitivity scenarios, the 2000–2024 direction was negative and the 2010–2024 direction positive for both observed and MAR-adjusted series." The `window_2010_2019` scenario estimates only 2010–2019 (+2.709% observed, +2.647% MAR), so it does not provide a 2000–2024 estimate and its full-period field is positive, not negative. Fix in v2: say that across the seven endpoint and high-unknown scenarios the 2000–2024 direction remained negative and the 2010–2024 direction positive, and that a further 2010–2019-only window was positive.

3. **Slope-difference significance is printed only for the observed series, but one sentence reads as if it covers both.** Abstract line 23 and Discussion line 125 state that the observed and adjusted series were "slower than all traffic fatalities" with slope difference p=0.036. In `slope_differences.2010_2024`, p=0.03591 is for `wi1_vs_all_fatalities`, while `mar_adjusted_vs_all_fatalities` has p=0.07565. Fix in v2: attach p=0.036 explicitly to the observed series and note that the MAR-vs-all difference had p=0.076 (direction consistent, not formally significant at 0.05).

4. **Reference [28] attribution for WORK_INJ code 7.** Manuscript Methods line 63 lists code 7 (redacted) together with codes 0, 1, 8 and 9 under reference [28], the FARS Analytical Reference Guide 1975 to 2009. The 1975–2009 guide documents 0, 1, 8 and 9 but predates code 7, which appears in the 2020–2024 files (`WORK_INJNAME`, per stage 2 data dictionary). Fix in v2: place [28] after the 0/1/8/9 definitions and attribute code 7 to the 2020–2024 FARS files or to a current FARS manual, then re-run reference verification.

5. **Figures 1 and 2 are not yet generated.** The manuscript has captions and source-data descriptions only. Next step after this document: generate both figures with source CSV and a figure verification script.

6. **Machine verifier done for v1.** `_src/round017_workinj/stage3/verify_numbers_en_v1.py` implements every mapping in §1–§12, asserts all table cells, checks word counts, citation coverage, table cells, and treats §9 literature numbers as an explicit whitelist. v1 run: 385/385 passed, 0 failed, 0 uncovered numeric tokens, 4 v1 known-issue warnings. Pass `--version v2` (or later) to turn §13 items 1–4 into hard failures. Negative test with a mutated count (24,102 to 24,103) produced 1 failure as intended. Result saved in `verify_numbers_en_v1_result.json`.

7. **Public repository not yet created.** The Data availability statement currently says the analysis files "will be deposited in a public repository upon acceptance". If the target journal or the quality standard requires a public repository with anonymous readback before submission, create it and insert the URL in v2.

8. **Injury Prevention formatting details to re-verify before submission.** The 3,000-word and 250-word limits and the Vancouver style were checked from the BMJ Author Hub in the previous round. The final v2 submission package must re-check the current Instructions for Authors and the word count, key messages, PPI statement and data availability statement against the current page.

## 14. v2 reconciliation record

`Manuscript_en_v2_InjuryPrevention.md` applies section 13 items 1 to 4 (222 lines, 34,540 characters, 34,913 bytes, 2,977 main-text words, 249 abstract words, SHA-256 `4734975f897b222151975843aa31eb51204ba868431faa985f2ffbba81171e19`).

1. Section 13 item 1: Discussion and Limitations now state that the positive adjusted 2010–2024 trend persisted after removing the 21 unstable states (+1.470% per year, p<0.001) or the five highest-unknown states (+1.222%, p=0.010) and became non-significant only after excluding state-years with an unknown plus redacted share of at least 20% (+1.157%, p=0.065); source `sensitivity.drop_unstable_states.loglin_mar_2010_2024`, `sensitivity.drop_top5_unknown_states.loglin_mar_2010_2024`, `sensitivity.drop_unknown_redacted_ge_20_state_years.loglin_mar_2010_2024`.
2. Section 13 item 2: Results sensitivity summary now says seven endpoint and high-unknown scenarios had the negative 2000–2024 and positive 2010–2024 directions, and reports the 2010–2019-only window as positive (+2.709% observed, +2.647% MAR-adjusted; `sensitivity.window_2010_2019`).
3. Section 13 item 3: Abstract and Discussion attach slope-difference p=0.036 to the observed series and p=0.076 to the MAR-adjusted-versus-all comparison (`national_burden.slope_differences.2010_2024`), with Conclusions, Key messages and the closing sentence qualified to the observed series.
4. Section 13 item 4: Methods places reference [28] after codes 0, 1, 8 and 9 and attributes code 7 to the 2020–2024 FARS files.

Machine verifier: `_src/round017_workinj/stage3/verify_numbers_en_v1.py --md Manuscript_en_v2_InjuryPrevention.md --version v2 --out verify_numbers_en_v2_result.json`; 389 checks passed, 0 failed, 0 uncovered numeric tokens, 0 v1 known-issue warnings. Figure verifier `figures/verify_figures_v2.py`: 461 checks passed, 0 failed. STROBE checklist: `STROBE_checklist_en_v2.md`.


## 15. v3 reconciliation record (Gate B v2 P0-1 and P1-1 to P1-7)

`Manuscript_en_v3_InjuryPrevention.md` applies the Gate B v2 adjudication recorded in `对抗自审_en_v2_InjuryPrevention.md` (224 lines, 35,104 characters, 35,483 bytes, 2,999 main-text words, 249 abstract words, 29 references, SHA-256 `f14ee579a1269868483279a957d2384bbbb4bab624b0caea9546f49fdcfe34fa`).

1. **P0-1 external calibration denominators and range.** The v2 wording called 779/953 = 81.74% "single-source coverage". v3 reports explicit denominators: 953/1,044 = 91.28% matched; 779/1,044 = 74.62% of CFOI cases; 779/953 = 81.74% of matched cases (renamed matched-within agreement); 3,535/4,060 = 87.07% and 3,368/3,822 = 88.12% matched-within; 2,822/3,535 = 79.83% vs 3,581/4,060 = 88.20% drivers. Exact inverse ratios are 1,044/779 = 1.3402 and 4,060/3,535 = 1.1485; 24,102 x 1.3402 = 32,301.0 and 24,102 x 1.1485 = 27,681.5, so the 25-year static scaling range is 27,681.5–32,301.0 (order of 27,700–32,300), superseding the v2 range 27,681.5–29,485.5. v3 states the assumptions (constant capture, FARS deaths correspond to the published target populations, abstract-level counts) and that this is a one-time illustration, not an annual corrected series. Source: `supplemental_v3_recompute.json` key `external_calibration_v3`; script `_src/round017_workinj/stage3/supp_v3_recompute.py`.

2. **P1-1 sensitivity values labelled by series.** Results now label observed and MAR-adjusted estimates for every scenario: excluding 2024, 2010–2024 observed +1.089% (95% CI 0.093 to 2.096, p=0.032) and MAR +1.221% (0.257 to 2.194, p=0.013); dropping state-years with unknown plus redacted share >=20%, observed 2000–2024 -0.368% (-0.952 to 0.220, p=0.220) and 2010–2024 +1.019% (-0.176 to 2.227, p=0.095), MAR -0.393% (-1.002 to 0.219, p=0.208) and +1.157% (-0.072 to 2.402, p=0.065); dropping the 21 unstable states, observed -0.794% (p=0.007) and +1.433% (p<0.001), MAR -0.858% (p=0.004) and +1.470% (p<0.001); dropping the five highest-unknown states, observed -0.998% (p<0.001) and +0.978% (p=0.052), MAR -1.187% (p<0.001) and +1.222% (p=0.010). Source: `results_stage2.json` key `sensitivity.*` (`loglin_*` and `loglin_mar_*`).

3. **P1-2 and P1-3 claim strength.** Observed WORK_INJ=1 is the primary series; the missing-at-random series is labelled a sensitivity series throughout the abstract, Results, Discussion and Conclusions. The 2010–2024 observed change is reported as +0.711% (not significant, p=0.169) with slope lower than all traffic fatalities (slope difference p=0.036); the MAR sensitivity series is +1.050% (p=0.013) with slope difference p=0.076. Phrases implying significant observed growth ("grew more slowly", "observed growth", "slower than all traffic") were removed and are banned by the v3 verifier.

4. **P1-4 non-nested roadway chi-square.** The 2015–2024 comparison now uses 9,003 work-related crashes against 349,457 other (non-work-related) fatal crashes, not against all 358,460 fatal crashes that include the 9,003. Recalculated: functional class chi-square 3,755.206, df 9, p<0.001, Cramér V 0.1024 (min expected 9.67, 0 cells <5); rural-urban chi-square 1,849.601, df 4, p<0.001, Cramér V 0.0718 (min expected 6.28, 0 cells <5); lighting chi-square 1,470.802, df 8, p<0.001, Cramér V 0.0641 (min expected 4.17, 1 cell <5, noted in text). Other-crash shares: Interstates or freeways 16.36%, rural 41.99%, urban 57.59%, daylight 45.71%. Sources: `supplemental_v3_recompute.json` keys `func_sys`, `rur_urb`, `light_cond`; script recomputes `chi2_contingency` from `geography_2015_2024_panel.csv`.

5. **P1-5 variable availability.** FUNC_SYS and RUR_URB are available from 2015; LGT_COND is available for all years and was restricted to 2015–2024 to compare the same crashes. Methods and Limitations updated.

6. **P1-6 reference count.** v3 has 29 references. There are 13 Injury Prevention articles (refs 1, 2, 15, 16, 17, 19–26), of which 12 were published 2021–2026; ref 9 is Traffic Injury Prevention and is excluded. The v2 machine verifier reported 14 because its substring test "Inj Prev" matched "Traffic Inj Prev"; the v3 verifier uses `"Traffic Inj Prev" not in t` and asserts 13 and 12. The human-readable §10 statement was already correct.

7. **P1-7 code 7 source.** Reference [29] added: National Center for Statistics and Analysis, FARS Analytical User's Manual, 1975–2024 (Report No. DOT HS 813 794, April 2026, DOI 10.21949/dz60-ft73). The official PDF (823 pages, retrieved 2026-12-27 from crashstats.nhtsa.dot.gov, DataCite DOI resolves to the same PDF) lists WORK_INJ codes 0, 1, 8, 9 on p.337 (SP2) and states in Appendix G p.G-4 that Injury at Work (Person.WORK_INJ) is coded 7 Redacted for Iowa beginning 2020. The stage 2 state-year panel confirms all 1,770 code-7 decedents are Iowa 2020–2024. Verification recorded in `refs_verify_v3_result.json` (29 references: 25 Crossref, 2 PubMed, 1 report without identifier, 1 DataCite DOI verified against official PDF). P2-2 also noted in Methods that the 2002 Florida code 8 record contradicts its fatal injury code.

8. **Word limit.** Main text is 2,999 words (limit 3,000) and abstract 249 words (limit 250). Trims removed repeated restatements only; all analytical numbers remain in the text or tables and in the verifier. Note that the figure verifier requires the four largest decreases including Texas 2000–2001 (96.93% to 12.53%), restored in text.

Checks: `verify_numbers_en_v3.py` 431/431 passed, 0 failed, 0 uncovered numeric tokens (`verify_numbers_en_v3_result.json`); `figures/verify_figures_v3.py` 461/461 passed (`figures/verify_figures_v3.json`); STROBE checklist `STROBE_checklist_en_v3.md` (33/33 applicable sub-items reported, 100%).


## 16. v4 reconciliation record (Gate B v3 P1-a to P1-h)

`Manuscript_en_v4_InjuryPrevention.md` applies the Gate B v3 adjudication recorded in `对抗自审_en_v3_InjuryPrevention.md` (224 lines, 35,160 characters, 35,533 bytes, 2,995 main-text words, 249 abstract words, 29 references, SHA-256 `90c310247af467971c565c775eddd6bb7f1956dfd55f0d72dbf3e7502d9f479d`). No number, reference, table cell or conclusion direction changed relative to v3 beyond the wording and Appendix items below.

1. **P1-a comparison-group label.** Methods line 73 now reads "other fatal crashes (without a WORK_INJ=1 decedent)" instead of "other (non-work-related) fatal crashes". `results_stage2.json` does not separate work-relatedness for decedents coded unknown or redacted, so the old label overstated the comparison group. 349,457 remains 358,460 minus 9,003.
2. **P1-b Appendix Table A1.** New `Appendix_en_v4_InjuryPrevention.md` (28 lines, 3,097 bytes, SHA-256 `2954423cd6c2c381bec4d13319d0266b731e2d1d479c342db49565f96047d4c0`) reports all eight prespecified sensitivity scenarios (15 rows) with observed and MAR-adjusted annual change, 95% CI and p for 2000–2024 and 2010–2024, with the 2010–2019-only window reported once. All 75 table cells are verified against `results_stage2.json` `sensitivity` (`appendix_v4_table_a1.json`). Main text Methods line 75 and Results line 119 point to Appendix Table A1.
3. **P1-c jurisdictional frame.** Methods line 71 now states "50 states and the District of Columbia (51 jurisdictions)", matching `state_year_panel.csv` (FIPS 11 present, FIPS 72 absent) and `data_integrity.states_present = 51`.
4. **P1-d Discussion comparison shares.** Discussion line 129 now uses the Results comparison group: rural 64.62% and Interstates or freeways 38.21% versus 41.99% and 16.36% of other fatal crashes. Derived checks: (152,547 − 5,818)/349,457 = 41.99% and (44,809 + 15,797 − 2,998 − 442)/349,457 = 16.36%. The all-crash shares 42.56% and 12.50% no longer appear in the Discussion.
5. **P1-e MAR assumption.** Discussion line 127 adds "The MAR series assumes non-informative missingness and is not an estimate of true burden." The abstract is unchanged at 249 words.
6. **P1-f code 7 definition.** Methods line 63 now describes code 7 as "a manual-defined redacted value", based on the FARS Analytical User's Manual 1975–2024 (ref [29]) G-4 table.
7. **P1-g descriptive priority wording.** Key messages now say "with descriptive priority for rural and Interstate corridors", and Discussion line 131 says "Descriptively, prevention priorities include rural and highway corridors and social-structural inequalities in occupational road safety [26,27]". The word "target" is removed from both places.
8. **P1-h MAR slope difference.** Results line 99 and Discussion line 125 now add "not significant" after "slope difference p=0.076", giving two checked occurrences. The value 0.076 is unchanged from `national_burden.slope_differences`.
9. **Word limit and trims.** Main text is 2,995 words (limit 3,000) and abstract 249 words (limit 250). Trims removed duplicate restatements only: the duplicate Results opening sentence, the Methods sensitivity sentence, the Results validation sentence, the Results MAR sentence, the Results external-ratio caution sentence, the Results composition opening, the Discussion coding-jump and scaling sentences, the repeated limitation sentence and the Discussion error-free outcome sentence. All values remain in Tables 1–2, Appendix Table A1 or Results.
10. **Checks.** `verify_numbers_en_v4.py` 551/551 passed, 0 failed, 0 uncovered numeric tokens (`verify_numbers_en_v4_result.json`, Appendix Table A1 75/75). `figures/verify_figures_v4.py` 461/461 passed (`figures/verify_figures_v4.json`). `STROBE_checklist_en_v4.md` reports 33/33 applicable sub-items Reported (100%, 33/34 all sub-items 97.1%). writing_check and gate_text pass on the v4 manuscript, Appendix and STROBE. Gate A proof, Gate B v4 re-review, Gate C and writing-gate on the rendered proof are the next steps.


## 17. v5 reconciliation record (Gate B v4 P1-a to P1-f and adopted P2)

`Manuscript_en_v5_InjuryPrevention.md` applies the Gate B v4 adjudication recorded in `对抗自审_en_v4_InjuryPrevention.md` (224 lines, 35,300 characters, 35,689 bytes, 2,997 main-text words, 250 abstract words, 29 references, SHA-256 `f81643d94a386f2b1625cc6febb7e51b420ade9d9c3a9f3a74f12e2698e1eb0d`). `Appendix_en_v5_InjuryPrevention.md` (4,963 bytes, SHA-256 `535a92347839a21c17af2f36b904b6b2f2b539196c6b9169fbc5ba7ed9bcf4b9`) contains Table A1 (16 rows) and the new Table A2 (8 rows). No number, reference, main table cell or conclusion direction changed relative to v4 beyond the items below.

1. **P1-a windows.** Methods line 67 now reads "We report four main windows (2000–2024, 2000–2019, 2010–2024 and 2020–2024); 2000–2009 and 2010–2019 are in Appendix Table A1." Results line 119 now reports the 2000–2009 window: observed −3.421% per year (95% CI −6.755 to 0.031, p=0.052) and MAR-adjusted −3.507% (95% CI −6.736 to −0.166, p=0.040), read from `national_burden.trends_loglin.wi1_persons.2000_2009` and `.mar_adjusted_count.2000_2009` in `results_stage2.json` (n=10, annual_pct −3.421, ci_low −6.755, ci_high 0.031, p 0.05208; annual_pct −3.507, ci_low −6.736, ci_high −0.166, p 0.03984). Appendix Table A1 adds the 2000–2009 window row (now 16 rows) and its note states all 16 rows are prespecified. All 80 Table A1 cell checks pass in `verify_numbers_en_v5.py`.
2. **P1-b MAR definition.** Methods line 69 now reads "a missing-at-random (MAR) adjusted series that, under a non-informative missingness assumption, applied the work-related share among classified decedents (WORK_INJ 0 or 1) to all fatalities". Discussion line 127 already states that the MAR series assumes non-informative missingness and is not an estimate of true burden. The MAR abbreviation is unchanged.
3. **P1-c HAC robustness.** New script `_src/round017_workinj/stage3/compute_hac_v5.py` re-estimates the 2010–2024 year-by-series interaction from `national_year_panel.csv` and reproduces the stage 2 HC1 slope differences exactly: observed vs all traffic fatalities 0.01231 log units per year (SE 0.00587, z 2.098, p 0.03591; stage 2 reports p 0.036), MAR-adjusted vs all traffic fatalities 0.00896 (SE 0.00504, z 1.777, p 0.07565; stage 2 reports p 0.076). Newey–West HAC standard errors at lags 1–3: observed SE 0.00540, 0.00474, 0.00454 with z 2.278, 2.597, 2.711 and p 0.023, 0.009, 0.007; MAR-adjusted SE 0.00471, 0.00425, 0.00406 with z 1.900, 2.109, 2.204 and p 0.057, 0.035, 0.028. Results are stored in `supplemental_v5_hac.json`, tabulated in Appendix Table A2 (8 rows, 32 cell checks plus consistency checks in `verify_numbers_en_v5.py`), referenced in Methods line 69 and summarised in Limitations line 133: the observed 2010–2024 slope difference remained significant under Newey–West HAC lags 1–3, while the MAR-adjusted contrast was nominally significant at lags 2–3; inference relies on HC1 and the observed series.
4. **P1-d Data availability.** Still states that the repository will be deposited upon acceptance. Public repository creation, URL backfill in the Data availability statement, re-verification and anonymous readback remain the next step; no placeholder or fabricated URL was inserted.
5. **P1-e matched-study ratios.** Methods line 77 now reads "used the exact inverse ratios from the matched studies (4,060/3,535 and 1,044/779)" and Results line 121 now reads "(ratio 4,060/3,535)" for 2011–2014 workers and "(ratio 1,044/779)" for 2010 CFOI cases. The four-decimal labels 1.1485 and 1.3402 no longer appear in the main text. Derived values unchanged: 24,102 × 4,060/3,535 = 27,681.50495 → 27,681.5; 24,102 × 1,044/779 = 32,301.01155 → 32,301.0.
6. **P1-f abstract comparison object.** Abstract Results now reads "a missing-at-random sensitivity series gave +1.050% (p=0.013; slope difference vs all traffic fatalities p=0.076)". Abstract word count is 250 (limit 250); three equivalent trims kept it at the limit: "yet counts rely", "a missing-at-random series", and "953 matched FARS".
7. **Adopted P2 wording.** Discussion line 129 now writes "other fatal crashes without a WORK_INJ=1 decedent"; Methods line 63 now writes "manually defined redacted value". Methods definitions were tightened to "Work-related deaths were decedents with WORK_INJ=1, and a work-related fatal crash had at least one such decedent." (same definition).
8. **Word limit and trims.** Main text is 2,997 words (limit 3,000; 14 markdown heading markers excluded), abstract 250 words (limit 250). Equivalent trims removed sentence-level duplication only: "Two US systems describe this burden.", "for 2000 through 2024" to "for 2000–2024", "mixes changes in work-related mortality with changes in coding practice" to "mixes mortality and coding change", "The 25 annual files were complete for 2000–2024." to "All 25 annual files were complete.", "and the driver share stayed near 79%", "from 2000 to 2024" to ", 2000–2024", "From 2015 to 2024" to "In 2015–2024", "in every year" to "every year", "A total of 24,102 decedents" to "In total, 24,102 decedents", "Work-related injury was taken from WORK_INJ" to "Work-related injury was WORK_INJ", "and points to where prevention could focus", "under constant capture" in the Discussion restatement, "lighting was restricted to the same window" in Limitations, and duplication of sensitivity point estimates and CIs in Results that remain cell-verified in Appendix Table A1 (exclusions of 2024 and high-unknown state-years now give p values and point to Appendix Table A1; the CIs 0.093–2.096 and 0.257–2.194 and the four high-unknown CIs 0.952–0.220, 0.176–2.227, 1.002–0.219 and 0.072–2.402 remain verified in Table A1).
9. **Checks.** `verify_numbers_en_v5.py` 630/630 passed, 0 failed, 0 uncovered numeric tokens (`verify_numbers_en_v5_result.json`; Appendix Table A1 80/80 checks, Appendix Table A2 32/32 checks). `figures/verify_figures_v5.py` 461/461 passed (`figures/verify_figures_v5.json`). `STROBE_checklist_en_v5.md` reports 33/33 applicable sub-items Reported (100%, 33/34 all sub-items 97.1%). writing_check and gate_text are run on the v5 manuscript, Appendix and STROBE; Gate A proof, Gate B v5 re-review, Gate C, writing-gate on the rendered proof, public repository and anonymous readback remain.


## 18. v6 reconciliation record (Data availability repository URL backfill, Gate B v4 P1-d)

`Manuscript_en_v6_InjuryPrevention.md` differs from v5 on exactly one line (line 149, Data availability statement): 224 lines, 35,338 characters, 35,727 bytes, 2,997 main-text words, 250 abstract words, 29 references, SHA-256 `7a7e699a315198bcb99a196176db0a6cd039159efdf014d0738795b710480730`. Every other line, number, table cell, reference and figure legend is character-identical to `Manuscript_en_v5_InjuryPrevention.md`.

1. **Data availability URL.** Line 149 now reads "**Data availability statement:** FARS data are publicly available from the National Highway Traffic Safety Administration. The analysis plan, derived panels, analytic code and result files are openly available at https://github.com/wangchengxuanjunhui/fars-work-related-fatal-crashes." The phrase "will be deposited in a public repository upon acceptance" no longer appears. The repository was created in the previous round as a public GitHub repository (private=false, default_branch=main) with the v5 package uploaded (85 files, commit `4a49fc890ad8080c33c83dca66709bbb8a318dc2`) and anonymous codeload readback 85/85 SHA-256 matched (`_src/round017_workinj/stage3/public_repo_readback_v5.json`). Anonymous GitHub API re-check on 2026-12-27 returned HTTP 200, private=false. The v6 upload and its readback remain a later step.
2. **Appendix v6.** `Appendix_en_v6_InjuryPrevention.md` (44 lines, 4,786 characters, 4,963 bytes, SHA-256 `39f83261055747485d71bf0ca895872d47c3fd3d9decba36fd9841d0a4b361a6`) changes only the companion filename from v5 to v6 in its opening line; Table A1 (16 rows) and Table A2 (8 rows) are identical to v5 and recorded in `appendix_v6_tables.json`.
3. **STROBE v6.** `STROBE_checklist_en_v6.md` (57 lines, 23,742 characters, 24,013 bytes, SHA-256 `c7b5a69f4678c53246ef804172de7679ab479adfe7f3c3066f074f5464f09fdd`) updates the manuscript header/hash, item 22 (Data availability now names the repository URL) and the open-items line; line anchors are unchanged (224 lines). Status unchanged: 33/33 applicable sub-items Reported (100%, 33/34 all sub-items 97.1%).
4. **Checks.** `verify_numbers_en_v6.py` 639/639 passed, 0 failed, 0 uncovered numeric tokens (`verify_numbers_en_v6_result.json`; Appendix Table A1 80/80 checks, Appendix Table A2 32/32 checks; main text 2,997 words, abstract 250 words, Table 1 81 cells, Table 2 54 checks, 29 references, Injury Prevention 13 with 12 in 2021–2026). New v6 assertions: Data availability label present, "openly available at https://github.com/wangchengxuanjunhui/fars-work-related-fatal-crashes." present, URL appears exactly once in the manuscript, "upon acceptance" and "will be deposited" absent, FARS source sentence retained, URL absent from the Appendix. writing_check passed (0 dashes, 0 semicolons, 0 AI-style tokens) and gate_text returned FAIL 0 / WARN 0 on the v6 manuscript, Appendix and STROBE.
5. **Still open.** Gate A page-by-page proof and inspection for v6, Gate B v5 re-review by at least 2 vendors (at least 1 not used in v4), Gate C mechanical check, writing-gate on the rendered proof, public repository update to v6 with anonymous readback, and handoff to Lane A.


## 19. v7 reconciliation record (front-page appendix table count and Appendix backtick fix)

`Manuscript_en_v7_InjuryPrevention.md` differs from v6 on exactly one line (line 13, the front-page Figures and tables line): 224 lines, 35,347 characters, 35,736 bytes, 2,997 main-text words, 250 abstract words, 29 references, SHA-256 `87462fe9dedbaf381c15a9d6f0040b3dbe8741a9be1d10435edb11185944c96e`. The line now reads "**Figures and tables:** 2 figures and 2 tables (main text); 2 supplementary tables (Appendix Tables A1 and A2)" and matches the STROBE header, Appendix Tables A1 and A2, and the Results pointers; no number in the abstract, main text, tables, figures or references changed.

1. **Front-page count (v6 Gate A observation).** v6 line 13 said "1 supplementary table (Appendix Table A1)" while the Appendix contains Tables A1 and A2. v7 corrects the count to two supplementary tables and names both. Main-text word count (2,997) and abstract word count (250) are unchanged because the line lies outside both counted ranges.
2. **Appendix v7.** `Appendix_en_v7_InjuryPrevention.md` (4961 bytes, SHA-256 `ae5c0b4cf34b5c6ca88467a4ec8465bb94c5152fdd638a7e01edaa36bd744137`) changes only the opening companion line: the Markdown backticks around the filename (which rendered literally on page 1 of the v6 Gate A proof) are removed and the filename becomes `Manuscript_en_v7_InjuryPrevention.md`. Table A1 (16 rows) and Table A2 (8 rows) are identical to v6 and recorded in `appendix_v7_tables.json`.
3. **STROBE v7.** `STROBE_checklist_en_v7.md` (24,061 bytes, SHA-256 `ca7464a96dfebf087ad25b7ba19ff13ce07b224893d5426c0917ca95373de58e`) updates the manuscript name, hash, verification basis and open-items line; line anchors are unchanged (224 lines). Status unchanged: 33/33 applicable sub-items Reported (100%, 33/34 all sub-items 97.1%).
4. **Checks.** `verify_numbers_en_v7.py` 644/644 passed, 0 failed, 0 uncovered numeric tokens (`verify_numbers_en_v7_result.json`; Appendix Table A1 80/80 checks, Appendix Table A2 32/32 checks; main text 2,997 words, abstract 250 words, Table 1 81 cells, Table 2 54 checks, 29 references, Injury Prevention 13 with 12 in 2021–2026). New v7 assertions: front-page "2 supplementary tables (Appendix Tables A1 and A2)" present, old "1 supplementary table (Appendix Table A1)" absent, no backticks in the Appendix, Appendix opening line names `Manuscript_en_v7_InjuryPrevention.md` and both tables.
5. **Still open.** Gate A page-by-page proof and inspection for v7, Gate B v5 re-review by at least 2 vendors (at least 1 not used in v4), Gate C mechanical check, writing-gate, public repository update to v7 with anonymous readback, and handoff to Lane A.


## 20. v8 reconciliation record (Table 1 note unified with the public repository)

`Manuscript_en_v8_InjuryPrevention.md` differs from v7 on exactly one line (line 203, the Table 1 note): 224 lines, 35,373 characters, 35,762 bytes, 2,997 main-text words, 250 abstract words, 29 references, SHA-256 `3c8238822bde87e0ef62f1b2e919f2fc6af4a5c7c6565392d8ee9ce9ef22e9e8`. The note's final sentence changes from "The full 25-year series is available from the corresponding author." to "The full 25-year series is available in the public repository (data/national_year_panel.csv)." so the note matches the Data availability statement, which names https://github.com/wangchengxuanjunhui/fars-work-related-fatal-crashes. The repository already contains `data/national_year_panel.csv` (25 annual rows, 2000–2024), as verified in the v7 anonymous readback (`_src/round017_workinj/stage3/public_repo_readback_v7.json`). No number, direction, table cell, figure, reference or analytic statement changed; main-text and abstract word counts are unchanged because the Tables section lies outside both counted ranges.

1. **Table 1 note (Gate B v5 P1-2).** v7 Table 1 note offered the full 25-year series from the corresponding author while the Data availability statement pointed to the public repository. v8 replaces that sentence with the repository file name; the repository URL still appears exactly once in the manuscript (Data availability statement).
2. **Appendix v8.** `Appendix_en_v8_InjuryPrevention.md` (4961 bytes, SHA-256 `4ee46f1635c4ecfef6b4f76c43f0035e140e9c4893d4cb89d1168c28691e474a`) changes only the opening companion line to name `Manuscript_en_v8_InjuryPrevention.md`; Table A1 (16 rows) and Table A2 (8 rows) are identical to v7 and recorded in `appendix_v8_tables.json`.
3. **STROBE v8.** `STROBE_checklist_en_v8.md` (24,141 bytes, SHA-256 `81821dad20177253927edc6387797e614158dad1d2d1f6c509633ef57570e06d`) updates the manuscript name, hash, verification basis and open-items status; line anchors are unchanged (224 lines). Status unchanged: 33/33 applicable sub-items Reported (100%, 33/34 all sub-items 97.1%).
4. **Checks.** `verify_numbers_en_v8.py` 648/648 passed, 0 failed, 0 uncovered numeric tokens (`verify_numbers_en_v8_result.json`; Appendix Table A1 80/80 checks, Appendix Table A2 32/32 checks; main text 2,997 words, abstract 250 words, Table 1 81 cells, Table 2 54 checks, 29 references, Injury Prevention 13 with 12 in 2021–2026). New v8 assertions: the Table 1 note names the public repository file, the corresponding-author sentence is absent, the note appears once, and the Appendix opening names `Manuscript_en_v8_InjuryPrevention.md`.
5. **Still open.** Gate A page-by-page proof and inspection for v8, public repository update to v8 with anonymous readback, final BMJ format review, and handoff to Lane A. Gate B v5 re-review, Gate C v7 and writing-gate v7 were completed on the v7 text and are recorded separately.


## 21. v9 reconciliation record (BMJ format corrections: 4 keywords and 5 Key messages bullets)

`Manuscript_en_v9_InjuryPrevention.md` changes only two BMJ format items from v8: the keywords line (6 keywords including work-related injury, changed to 4 keywords with no injury, prevention or accident term) and the Key messages box (7 bullets, changed to 5 single-sentence bullets across the same three headings, with identical numbers, directions and claims). The manuscript remains 224 lines, 35,334 characters, 35,723 bytes, SHA-256 `ee3ae04cf1179730be98d0f9bdefe8e1c418a5431a4e94da822300cf0e16d90f`. Main text is still 2,997 words and abstract 250 words because both edited sections lie outside the counted ranges. Line 45 (Introduction) and all main-text, reference and table line anchors are unchanged. Appendix v9 changes only the companion manuscript filename and is 4,961 bytes, SHA-256 `2a82e8e48f67489d4df870a5ac28971a05d400cbda4215909a4164adbc30174c`. STROBE v9 updates the manuscript hash, keyword count, key-message count and final gate/repository status and is 24,328 bytes, SHA-256 `745128ed2279210d9e9eaeebc2cd3b9d5492b0f99778023d2b7a2f548511061d`.

1. **Key messages sentence limit.** The Injury Prevention Authors page read on 2026-12-27 states that the Key messages section should be no more than 3-5 sentences distinct from the Abstract. v8 had 7 bullets. v9 compresses them to 5 bullets: 2 under What is already known on this topic, 2 under What this study adds, and 1 under How might this study affect research, practice, or policy. Every number (24,102; 23,025; 8.49%; 56 state-years; 21 states; 27,700-32,300; 81.74%; 87.07%) and every direction or limitation is preserved.
2. **Keywords.** The official older Author Guidelines and the BMJ China official translation specify 3-4 keywords and prohibit injury, prevention and accident as keywords. v9 uses 4 keywords: work-related road traffic crashes, FARS, occupational mortality, coding completeness.
3. **Checks.** `verify_numbers_en_v9.py` passed 651/651 checks with 0 failed and 0 uncovered numeric tokens (`verify_numbers_en_v9_result.json`). New v9 assertions cover 4 keywords, absence of prohibited keyword terms, exactly 5 Key messages bullets and the three required headings. Table 1 81 cells, Table 2 54 checks, Appendix Table A1 80 checks, Table A2 32 checks, 29 references, Injury Prevention 13 with 12 in 2021-2026.
4. **Gate records.** Gate A v9 (12 main pages plus 2 appendix pages inspected, PASS): 10,954 bytes, SHA-256 `73ec0a9e4ba90702c55164a8bda1b01c033cf1fe5b4fc2949c27f9ad5842a6f6`. Gate C v9 (FAIL 0 / WARN 0 on manuscript, Appendix and STROBE): 2,585 bytes, SHA-256 `3cd9502dd8cfff26e1475a38c00eeab0ad8888e2ee329dc1b8c4d513dd4fc835`. writing-gate v9 (PASS_WITH_WARN, AI rate 25.6, 3 fixed-terminology warnings retained): 1,322 bytes, SHA-256 `f5cc626ea27c7d993b6e24a578f53b671670bfd0ea9271092691140c2b4e0a23`. Pre-submission checklist and BMJ format review: 9,362 bytes, SHA-256 `a35b17155e4556231b26d60061dab0ffea1f701fda80293efa393be12f6adf56`.
5. **Scope of change.** No main-text, abstract, result, table value, figure, reference or analysis changed. Gate B v5 was completed on the v7 text with four vendors and 4/4 confirmed no P0 remains. v8 changed only the Table 1 note and appendix filename, v9 only keywords and Key messages, so the Gate B scientific review covers the unchanged analysis.
6. **Repository and remaining.** The public repository https://github.com/wangchengxuanjunhui/fars-work-related-fatal-crashes is updated to v9 (115 files), with anonymous readback 115/115 SHA-256 matches recorded in `_src/round017_workinj/stage3/public_repo_readback_v9.json`. Remaining work is handoff to Lane A for submission administration. No submission by Lane B.
