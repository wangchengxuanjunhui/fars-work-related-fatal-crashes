# fars-work-related-fatal-crashes

Twenty-five years (2000-2024) of work-related road traffic fatalities in the United States recorded in the Fatality Analysis Reporting System (FARS): the national burden, WORK_INJ coding discontinuities across states and years, the composition of decedents and roadway settings, and comparison with published matched CFOI-FARS studies. A retrospective census and measurement analysis of the 25 annual NHTSA FARS National CSV files.

- Author: Chengxuan Wang, School of Safety Engineering, China University of Mining and Technology, Xuzhou 221116, Jiangsu, China (ORCID 0009-0002-9609-2968).
- Target journal: Injury Prevention (BMJ Publishing Group; ISSN 1353-8047 / eISSN 1475-5785).
- Status: Manuscript v9 (English), with Appendix v9 (Tables A1-A2). Internal gates completed on v9: Gate A page-by-page proof v9 (12 main pages plus 2 appendix pages, PASS), Gate C mechanical check v9 FAIL 0 / WARN 0, writing-gate v9 PASS_WITH_WARN (AI rate 25.6, threshold 40), number reconciliation v9 651/651 assertions 0 failed, figure verification 461/461 0 failed, STROBE v9 33/33 applicable sub-items reported (100%), paper_quality_gate 100/100 PASS. Gate B multi-vendor adversarial review was completed through the v5 round on the v7 text (four vendors: DeepSeek deepseek-v4-pro, ByteDance Seed-OSS-36B-Instruct as a vendor not used in v4, inclusionAI Ling-flash-2.0, Zhipu glm-4-flash; 4/4 confirmed no P0 remains). v8 changed only the Table 1 note and the appendix filename; v9 changed only the keywords (4) and the Key messages (5 bullets, within the journal limit of 3-5 sentences), with identical claims, numbers and main text. The repository URL is backfilled in the Data availability statement (v6 onward). Remaining pre-submission work is Lane A administrative processing: lock check, journal registry entry, cover letter and ScholarOne export. No submission has been made.

## Repository contents

| Path | Content |
|---|---|
| `manuscript/` | English submission manuscript v9, standalone Appendix v9 (Tables A1-A2), STROBE checklist v9, pre-submission checklist and BMJ format review v9, numeric traceability document, quality-gate report, innovation assessment, journal selection and scope alignment, journal self-citation verification, Gate A page-by-page records v2-v9, Gate B adversarial review records v2-v5, Gate C mechanical-check records v7-v9, writing-gate records v7-v9 |
| `data/` | Derived aggregate panels (national year 2000-2024; state-year 2000-2024; person type by year; demographics by year; roadway 2015-2024), `results_stage2.json`, independent verification result (`verify_stage2_result.json`), stage-2 number reconciliation, stage-3 supplementary recomputation (`supplemental_v3_recompute.json`) and HAC recomputation (`supplemental_v5_hac.json`), Appendix v9 table data (`appendix_v9_tables.json`), external validation totals, build metadata with input file names, sizes and SHA-256 digests, stage-1 check JSON, analysis plan, data dictionary and results summary |
| `figures/` | Main figures 1-2 as 600 dpi PNG and TIFF, source CSVs, captions, source manifest (`figure_sources.json`), figure generation script, figure verification script and result (461 checks, 0 failed) |
| `scripts/` | FARS download script, stage-1 check analysis, stage-2 panel build, main analysis, independent verification and document-number reconciliation, number reconciliation v9, HAC recomputation v5 |
| `docs/` | Number reconciliation result (`verify_numbers_en_v9_result.json`, 651 checks, 0 failed), reference verification result v3 (29 references), Crossref/NCBI reference metadata, Gate A v9 layout-check and proof metadata under `docs/gateA/`, writing-gate JSON reports under `docs/writing_gate/`, and Gate B vendor raw/text reply archives v2-v5 with `gateB_call_meta.json` and per-round call metadata under `docs/gateB/` |

## Data sources

- NHTSA FARS National CSV files, 2000-2024: 25 annual archives (`FARS{year}NationalCSV.zip`) downloaded from `https://static.nhtsa.gov/nhtsa/downloads/FARS/{year}/National/FARS{year}NationalCSV.zip`, total 486,160,019 bytes, covering 881,056 fatal crashes and 965,736 fatal person records (2,216,286 person rows). The 2025 file was not available at retrieval. Raw FARS archives are public and are not redistributed here; `data/build_meta.json` records every file name, byte size and SHA-256 digest.
- External comparison values: two published CFOI-FARS matched studies (Byler et al 2016, 2010 matched window, DOI 10.1016/j.aap.2016.02.004; Rodriguez-Acosta et al 2025, 2011-2014 matched window, DOI 10.1016/j.jsr.2025.03.009). Only abstract-level totals were retrieved (full texts paywalled); `data/external_validation.json` records the anchor values.

## Key data rules

- Study population: FARS person records with fatal injury severity (INJ_SEV=4). Work-related decedents are `WORK_INJ=1` (coded from the death certificate). Records with `WORK_INJ=9` (unknown) are counted separately: 80,259 decedents (8.31%); `WORK_INJ=7` (redacted, Iowa from 2020) 1,770 decedents (0.18%). One 2002 Florida decedent has `WORK_INJ=8` (not applicable) despite fatal injury status and is listed in `data/build_meta.json`.
- Fatalities are counted at person level; crashes are distinct crash records containing at least one `WORK_INJ=1` decedent. The crash table's `PEDS` field is a form count, not deaths.
- Unknown-share sensitivity: a missing-at-random (MAR) adjusted series assumes non-informative missingness under a stated assumption; it is a sensitivity analysis, not an estimate of true burden. Bounds are reported.
- State-year discontinuities: state-year cells with at least 100 fatalities and unknown-share jumps of at least 20 percentage points between adjacent years (56 jumps across 21 states, or 57 across 22 jurisdictions when redacted records are included).
- Trends: log-linear OLS on log annual counts in four main windows (2000-2024, 2000-2019, 2010-2024, 2020-2024) plus two supplementary 10-year windows (2000-2009, 2010-2019) in Appendix Table A1; quasi-Poisson count-ratio models without offset; formal slope-difference test for 2010-2024 with HC1 and Newey-West HAC (lag 1-3) as robustness (Appendix Table A2).
- Roadway variables (functional class, rural-urban) are available from 2015 only and are analysed for 2015-2024; lighting is analysed for the same window.
- External scaling: FARS matched-within agreement ratios from the two matched studies are used for a static order-of-magnitude scaling under constant capture (27,681.5-32,301.0 decedents; about 27,700-32,300), not an annual corrected count. Exact ratios: 1,044/779 and 4,060/3,535.

## Reproducing the analysis

The scripts were run in a workspace where the project root contained sibling folders `阶段1-B-工作相关致命道路事故/`, `阶段2-B-工作相关致命道路事故/` and `阶段3-B-工作相关致命道路事故/`, and the raw archives in `_src/round017_radar/_cache_round017/`. To rerun from a clone:

1. Download the 25 annual FARS National CSV archives into `_src/round017_radar/_cache_round017/` (run `scripts/download_fars_all.py`; verify each file against the SHA-256 digests in `data/build_meta.json`).
2. Place `scripts/stage1_workinj_check.py` and `scripts/stage1_workinj_analysis.py` in `_src/round017_radar/` and run them to rebuild the stage-1 files in `阶段1-B-工作相关致命道路事故/`.
3. Place `scripts/build_stage2_workinj_panels.py`, `scripts/analysis_stage2_workinj.py` and `scripts/verify_stage2_workinj.py` in `_src/round017_radar/`, place the `data/` files in `阶段2-B-工作相关致命道路事故/`, then run `python build_stage2_workinj_panels.py` (rebuilds the five derived panels and `build_meta.json`), `python analysis_stage2_workinj.py` (writes `results_stage2.json`) and `python verify_stage2_workinj.py` (independent verification).
4. Place `scripts/verify_stage2_doc_numbers_workinj.py` in `_src/round017_radar/` and run it to reconcile the stage-2 documents.
5. Number reconciliation: place `scripts/verify_numbers_en_v9.py`, the v9 manuscript and the Appendix next to the stage-2 folder and run it (651 checks, 0 failed).
6. Figures: run `figures/make_figures.py` then `figures/verify_figures_v5.py` (461 checks, 0 failed).
7. HAC recomputation: run `scripts/compute_hac_v5.py` (writes `supplemental_v5_hac.json`).

The analysis is deterministic (no random seed is used; all outputs are deterministic functions of the 25 input archives and the scripts).

## License and citation

Code and derived aggregate tables are provided for reuse under the MIT License; the manuscript text is the author's work. If you use these data or code before the article is published, please cite this repository and the FARS source: National Highway Traffic Safety Administration. Fatality Analysis Reporting System (FARS) Analytical User's Manual and National CSV files, 2000-2024.
