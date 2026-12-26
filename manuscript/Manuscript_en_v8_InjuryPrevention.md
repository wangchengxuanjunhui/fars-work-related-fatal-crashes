# Work-related road traffic fatalities in the United States, 2000–2024: a 25-year single-source FARS series, WORK_INJ coding discontinuities, and comparison with matched studies

**Authors:** Chengxuan Wang^1

**Affiliation:** ^1 School of Safety Engineering, China University of Mining and Technology, Xuzhou 221116, Jiangsu, China

**Corresponding author:** Chengxuan Wang, School of Safety Engineering, China University of Mining and Technology, Xuzhou 221116, Jiangsu, China. E-mail: 16263597@cumt.edu.cn. ORCID: 0009-0002-9609-2968

**Word count:** 2,997 words (main text, Introduction to Conclusions, excluding abstract, key messages, references, tables and figure legends)

**Abstract word count:** 250 words

**Figures and tables:** 2 figures and 2 tables (main text); 2 supplementary tables (Appendix Tables A1 and A2)

**Keywords:** work-related injury; road traffic crash; FARS; WORK_INJ; occupational safety; coding completeness

## Abstract

**Objective:** Road crashes are a leading cause of work-related death in the United States, yet counts rely on short-window matched data or one death certificate flag. We described 25 years of these deaths in the Fatality Analysis Reporting System (FARS).

**Methods:** Retrospective analysis of 25 FARS National CSV files for 2000–2024 (881,056 fatal crashes, 965,736 fatalities). Work-related decedents were WORK_INJ=1. We estimated log-linear and quasi-Poisson trends, built a missing-at-random series, located state-year unknown-share jumps of at least 20 percentage points, and compared counts with matched studies.

**Results:** FARS recorded 24,102 work-related decedents (2.50% of fatalities) in 23,025 crashes. Deaths fell from 1,070 in 2000 to 857 in 2024 (−19.91%), or −0.718% per year (95% CI −1.209 to −0.225). Over 2010–2024 the observed change was +0.711% (not significant) and its slope was lower than all traffic fatalities (p=0.036); a missing-at-random sensitivity series gave +1.050% (p=0.013; slope difference vs all traffic fatalities p=0.076). Unknown and redacted codes were 8.31% and 0.18%, with 56 state-year jumps across 21 states. Drivers were 79.60% and pedestrians 11.07% of decedents; 64.62% of 2015–2024 crashes were rural. Of 1,044 Census of Fatal Occupational Injuries (CFOI) highway cases in 2010, 953 matched FARS; 779 FARS work-related deaths were 74.62% (81.74% of matched). Matched 2011–2014 workers gave 87.07%; constant-capture scaling suggested 27,700–32,300 deaths.

**Conclusions:** The observed series declined; after 2010 it had no significant trend but a lower slope than all traffic deaths, and direction depends on state-year coding practice. WORK_INJ analyses should report unknown shares and combine sources.

## Key messages

**What is already known on this topic**

- Work-related road traffic crashes are a leading cause of occupational death, and US national reports rely on short matched windows or on CFOI counts without vehicle and roadway detail.
- Two matched CFOI–FARS studies for 2010 and 2011–2014 provide matched-only agreement ratios (81.74% and 87.07%) for external comparison.

**What this study adds**

- A 25-year national FARS series of 24,102 work-related decedents and 23,025 crashes, declining over 2000–2024, with no significant observed trend after 2010 and a lower observed slope than all traffic deaths.
- Unknown and redacted WORK_INJ codes covered 8.49% of decedents, and unknown shares jumped by at least 20 percentage points in 56 state-years across 21 states.
- Scaling by matched-study ratios under constant capture gave a static order of 27,700–32,300 deaths, not an annual corrected count.

**How might this study affect research, practice, or policy**

- Studies using FARS WORK_INJ should report unknown and redacted shares and test for state-year coding discontinuities.
- Occupational road safety monitoring should link FARS with CFOI and other sources, with descriptive priority for rural and Interstate corridors.

## Introduction

Road traffic crashes are a leading cause of work-related injury death worldwide. The Global Burden of Disease Study 2019 found road injuries to be the leading cause of occupational injury death in every age group [1], and a comparison of Australia, New Zealand and the United States attributed 22% of US occupational injury deaths in 1989–1992 to work-related motor vehicle incidents [2]. The Census of Fatal Occupational Injuries (CFOI) combines multiple documents on fatal injuries at work, and national summaries have used CFOI and the Fatality Analysis Reporting System (FARS) for occupational highway transportation deaths in 1992–2002 and 2003–2008 [3,4]. FARS is a census of fatal crashes with vehicle, person and roadway detail; its person-table variable WORK_INJ records whether the death certificate identified the decedent as at work. CFOI lacks roadway and vehicle detail, FARS depends on death certificate judgement, and a health equity review noted how little is known about the distribution and reporting of work-related motor vehicle death [5].

National analyses examined short matched windows. Byler et al matched 2010 CFOI highway deaths to FARS, finding 953 of 1,044 cases (91.28%) matched [6]; Rodríguez-Acosta et al matched 2011–2014 data (3,822 crashes, 4,060 workers, 3,581 drivers) [7]. Neither provides a 25-year single-source series or audits reporting codes. State and industry studies cover a 2000–2017 West Virginia analysis of 5,835 fatalities (209 at work) [8], a Utah record linkage [9], a 50-state quarterly panel for 2004–2012 [10], truck and sales drivers [11], construction vehicle deaths [12], parcel delivery drivers [13], Kentucky crashes [14], France [15], Chile [16] and US Medicare claims [17].

WORK_INJ is coded from the death certificate and includes unknown values and, from 2020, redacted values. External cause coding completeness varies across health systems and states [19,20]. If the share of unknown codes changes over time or across states, a raw annual series mixes mortality and coding change.

We used the 25 annual FARS files for 2000–2024 to ask four questions: the 25-year burden across windows, the size and state-year discontinuities of unknown and redacted codes, the composition of decedents and roadway settings, and the consistency of FARS counts with published CFOI–FARS matched records. The analysis is descriptive and follows STROBE [18].

## Methods

### Data source and study population

FARS is a public, de-identified census of fatal motor vehicle traffic crashes on US roads. We retrieved the National Highway Traffic Safety Administration (NHTSA) FARS National CSV files for 2000–2024 in December 2026: 25 annual files totalling 486,160,019 bytes. The 2025 file was not available. We used the crash and person tables. Fatalities were person records with injury severity fatal (INJ_SEV=4). The 25 files contained 881,056 fatal crashes, 965,736 fatalities and 2,216,286 person records.

### Definitions

Work-related injury was WORK_INJ in the person table. Documented codes are 0 no, 1 yes (at work), 8 not applicable and 9 unknown [28]; code 7 is a manually defined redacted value that appears only in Iowa records in the 2020–2024 files [29]. Work-related deaths were decedents with WORK_INJ=1, and a work-related fatal crash had at least one such decedent. One 2002 Florida record carried code 8 despite a fatal injury code and was kept separate. Unknown and redacted codes were retained separately from work-related deaths. Person type (PER_TYP) was grouped as driver (code 1), passenger (2), pedestrian (5), bicyclist (6), other nonmotorist (7–8) and other or unknown (remaining codes). Age was grouped into 0–15, 16–24, 25–34, 35–44, 45–54, 55–64, 65–74, 75 years or older and unknown. Roadway functional class (FUNC_SYS) and rural-urban location (RUR_URB) are available from 2015, while lighting condition (LGT_COND) is available for all years; all three were analysed for 2015–2024.

### Statistical analysis

Counts, percentages and Wilson 95% confidence intervals (CIs) were used. An ordinary least squares regression of log annual counts on year with HC1 robust standard errors gave the annual percentage change as (exp(β)−1)×100 and R². A Poisson model with year alone, adjusted for Pearson overdispersion, gave quasi-Poisson incidence rate ratios (IRRs). We report four main windows (2000–2024, 2000–2019, 2010–2024 and 2020–2024); 2000–2009 and 2010–2019 are in Appendix Table A1.

Three series were compared: observed WORK_INJ=1 deaths; a missing-at-random (MAR) adjusted series that, under a non-informative missingness assumption, applied the work-related share among classified decedents (WORK_INJ 0 or 1) to all fatalities; and an upper bound that assigned all unknown and redacted decedents to work-related death. The upper bound is a sensitivity boundary, not a burden estimate. Slope differences between series were tested with a year-by-series interaction on pooled log counts with HC1 robust standard errors (Newey–West lags 1–3 in Appendix Table A2). Trends in percentages are expressed as percentage points per year.

State-year reporting was audited over 50 states and the District of Columbia (51 jurisdictions) and 25 years (1,275 cells), including cells with no work-related death. The unknown share was unknown codes divided by all fatalities in a state-year. A qualifying jump was an adjacent-year absolute change of at least 20 percentage points in a state with at least 100 fatalities in both years. We repeated the rule including redacted codes and counted high-unknown cells. The 25-year state unknown share was unknown deaths divided by all state fatalities.

Composition across the 2000–2009, 2010–2019 and 2020–2024 periods was compared with chi-square tests and Cramér V for six categories and for four collapsed categories. The 2015–2024 distributions of functional class, rural-urban location and lighting for work-related crashes were compared with other fatal crashes (without a WORK_INJ=1 decedent) by chi-square tests and Cramér V.

Eight prespecified sensitivity scenarios re-estimated the 2000–2024 and 2010–2024 log-linear trends for the observed and MAR-adjusted series: excluding 2020–2021, 2024, or both; excluding 2000; restricting to 2010–2019; dropping state-years with an unknown plus redacted share of at least 20%; dropping the 21 unstable states; and dropping the five states with the highest 25-year unknown shares (Appendix Table A1). Dropped subsets are not national totals and serve only as direction checks.

External comparison used published matched counts from Byler et al [6] and Rodríguez-Acosta et al [7], read at abstract level. We report agreement ratios with explicit denominators against or within the published matched sets, not capture of all CFOI cases. A one-time static scaling of 24,102 deaths used the exact inverse ratios from the matched studies (4,060/3,535 and 1,044/779), assuming constant capture and that FARS deaths correspond to the published target populations; it is an order-of-magnitude illustration, not an annual correction.

### Patient and public involvement

Patients and the public were not involved in this research, which used publicly available de-identified administrative data.

### Ethics and reproducibility

FARS is a public de-identified dataset, so this analysis required no ethical approval and involved no identifiable information. The analysis plan was written before analysis. Main analysis scripts embedded 245 assertions and an independent script that re-parsed the 25 original files without using derived data embedded 796 assertions; all passed. Analyses used Python 3.14 (pandas, NumPy, SciPy, statsmodels).

## Results

### Data validation and coding distribution

All 25 annual files were complete. Person-table fatalities (965,736) matched crash-table FATALS totals in every year. In total, 24,102 decedents (2.50%) had WORK_INJ=1, involving 23,025 work-related fatal crashes. Among decedents, 859,604 (89.01%) were coded no, 1,770 (0.18%) redacted, 1 (2002, Florida) not applicable and 80,259 (8.31%) unknown; unknown and redacted together were 8.49%. Redacted codes appeared only in Iowa in 2020–2024, at 336 to 379 decedents per year (0.79% to 0.92% of annual fatalities). The state-year panel aggregated to national totals every year (51 jurisdictions, 1,275 rows). All 245 main-analysis assertions and 796 independent verification assertions passed.

### National burden and trends

Work-related deaths declined from 1,070 in 2000 to 857 in 2024 (−19.91%) and crashes from 1,040 to 810 (−22.12%), while all traffic fatalities fell from 41,945 to 39,254 (−6.42%). The peak year was 2005 (1,192 deaths) and the low year 2009 (677); the share of all fatalities that were work-related ranged from 2.00% in 2009 to 2.84% in 2014 (Table 1, Figure 1A).

For 2000–2024, the observed series declined by −0.718% per year (95% CI −1.209 to −0.225, R² 0.156, p=0.004; quasi-Poisson IRR 0.9924, 95% CI 0.9860 to 0.9988, p=0.020), and the missing-at-random sensitivity series by −0.911% (95% CI −1.398 to −0.422, p<0.001); the 2000–2019 observed decline was −0.913% (95% CI −1.613 to −0.209, p=0.011). All traffic fatalities showed no significant 2000–2024 trend (Table 2; slope difference p=0.267).

For 2010–2024, deaths rose from 779 to 857 (+10.01%) and crashes from 754 to 810 (+7.43%). The observed annual change was +0.711% (95% CI −0.301 to 1.734, p=0.169; IRR 1.0070, 95% CI 0.9969 to 1.0172, p=0.177), lower than the +1.959% change in all traffic fatalities (Table 2; slope difference 0.01231 log units per year, SE 0.00587, z=2.098, p=0.036). The missing-at-random sensitivity series gave +1.050% (95% CI 0.223 to 1.883, p=0.013; IRR 1.0101, 95% CI 1.0018 to 1.0184, p=0.017; slope difference p=0.076, not significant). For 2020–2024 the observed change was +1.154% (95% CI −3.702 to 6.255, p=0.647). The work-related share changed by −0.009 percentage points per year over 2000–2024 (95% CI −0.0194 to 0.0014, p=0.089) and −0.0294 over 2010–2024 (95% CI −0.0538 to −0.0049, p=0.018) (Table 2, Figure 1B). The upper bound was 8,210 deaths (19.57%) in 2000 and 6,517 (16.60%) in 2024.

### Unknown and redacted coding

The national unknown share ranged from 3.23% in 2017 to 17.02% in 2000. Under the jump rule, 56 state-years in 21 states had an adjacent-year change of at least 20 percentage points, and including redacted codes gave 57 state-years in 22 states, adding Iowa. The largest decreases were Hawaii 2003–2004 (99.25% to 3.52%), Maryland 2000–2001 (91.67% to 3.79%), Texas 2000–2001 (96.93% to 12.53%) and Pennsylvania 2016–2017 (97.14% to 13.28%); the largest increases were California 2023–2024 (4.01% to 76.21%, +72.21 percentage points), Wisconsin 2023–2024 (0.17% to 69.92%) and Hawaii 2001–2002 (17.14% to 81.51%). In 2024, California recorded 2,954 unknown decedents (76.21% of its fatalities), 55.7% of the 5,304 unknown decedents nationally; Texas had 796 (19.13%), Wisconsin 416 (69.92%) and New Mexico 188 (45.97%).

Among 1,164 state-year cells with at least 100 fatalities, 82 had unknown shares of at least 20%, 31 of at least 50% and 14 of at least 80%, and 12 states had at least one cell at or above 50%. The highest 25-year state unknown shares were Louisiana 30.44%, Texas 26.62%, New York 24.67%, Virginia 17.22% and Georgia 15.32%, against a state median of 2.28% (range 0.03% to 30.44%) (Figure 2). The 21 unstable states were Alabama, California, Georgia, Hawaii, Indiana, Louisiana, Massachusetts, Maryland, Michigan, Minnesota, North Carolina, New Mexico, Nevada, New York, Ohio, Oklahoma, Pennsylvania, Texas, Virginia, Wisconsin and Wyoming.

### Composition of decedents

Drivers accounted for 19,185 deaths (79.60%, 95% CI 79.09 to 80.10), passengers 2,025 (8.40%, 8.06 to 8.76), pedestrians 2,669 (11.07%, 10.68 to 11.48), bicyclists 42 (0.17%), other nonmotorists 25 (0.10%) and other or unknown persons 156 (0.65%). In 2024, drivers were 653 (76.20%), passengers 68 (7.93%) and pedestrians 125 (14.59%). The pedestrian share was 9.90% in 2000–2009, 11.72% in 2010–2019 and 12.44% in 2020–2024, while the passenger share fell from 9.50% to 7.65% to 7.42%. Period distributions differed (chi-square 58.092, df 10, p<0.001, Cramér V 0.0347; collapsed four-category chi-square 51.789, df 6, p<0.001, Cramér V 0.0328). Pedestrian deaths increased by +0.457% per year over 2000–2024 (95% CI −0.316 to 1.237, p=0.247) and +1.380% over 2010–2024 (p=0.164), neither significant.

Men accounted for 22,251 decedents (92.32%), women 1,838 (7.63%) and sex was unknown for 13 (0.05%). Adults aged 35–64 years accounted for 15,660 deaths (64.97%), including 5,705 aged 45–54 (23.67%), 5,074 aged 35–44 (21.05%) and 4,881 aged 55–64 (20.25%); 3,990 (16.55%) were aged 25–34 and 2,541 (10.54%) were aged 65 or older.

### Roadway environment, 2015–2024

In 2015–2024, 9,003 of 358,460 fatal crashes were work-related and 349,457 were other fatal crashes. Interstates accounted for 2,998 work-related crashes (33.30%, 95% CI 32.33 to 34.28) and other freeways for 442 (4.91%), giving 3,440 (38.21%) on Interstates or freeways against 16.36% of other fatal crashes (chi-square 3,755.206, df 9, p<0.001, Cramér V 0.1024). Rural roads accounted for 5,818 work-related crashes (64.62%, 95% CI 63.63 to 65.60) versus 41.99% of other fatal crashes, and urban roads for 3,149 (34.98%) versus 57.59% (chi-square 1,849.601, df 4, p<0.001, Cramér V 0.0718). Daylight crashes were 5,658 (62.85%) among work-related crashes versus 45.71% among other fatal crashes (chi-square 1,470.802, df 8, p<0.001, Cramér V 0.0641; one category had an expected count below five). In 2024, 517 (63.83%) work-related crashes were rural and 288 (35.56%) were on Interstates or freeways.

### Sensitivity analyses and external calibration

Across the seven endpoint and high-unknown scenarios, the 2000–2024 direction was negative and the 2010–2024 direction positive for both observed and MAR-adjusted series; an additional 2010–2019-only window was positive (+2.709% observed, +2.647% MAR-adjusted). Appendix Table A1 reports all eight scenarios and the 2000–2009 window (observed −3.421%, 95% CI −6.755 to 0.031, p=0.052; MAR-adjusted −3.507%, 95% CI −6.736 to −0.166, p=0.040). Excluding 2024 made the 2010–2024 observed trend significant (+1.089%, p=0.032; MAR-adjusted +1.221%, p=0.013; Appendix Table A1). Dropping state-years with unknown plus redacted shares of at least 20% left the directions unchanged but not significant (observed p=0.220 and p=0.095, MAR-adjusted p=0.208 and p=0.065 for 2000–2024 and 2010–2024; Appendix Table A1). Dropping the 21 unstable states gave observed −0.794% (p=0.007) and +1.433% (p<0.001), MAR-adjusted −0.858% (p=0.004) and +1.470% (p<0.001); dropping the five highest-unknown states gave observed −0.998% (p<0.001) and +0.978% (p=0.052), MAR-adjusted −1.187% (p<0.001) and +1.222% (p=0.010).

In 2010, 953 of 1,044 CFOI highway transportation cases matched to FARS (91.28%). FARS recorded 779 work-related deaths, which was 74.62% of the 1,044 CFOI cases and 81.74% of the 953 matched cases (ratio 1,044/779). For 2011–2014, 3,535 FARS deaths against 4,060 matched workers gave 87.07% (ratio 4,060/3,535) and 3,368 crashes against 3,822 matched crashes gave 88.12%; FARS drivers were 2,822 (79.83%) against 3,581 (88.20%) in the matched data. These are agreement ratios, not capture of all CFOI cases. Applying the two ratios to 24,102 deaths gave 27,681.5 and 32,301.0, an order of 27,700–32,300 over 25 years; this is a one-time static scaling under constant capture, not an annual corrected series.

## Discussion

This 25-year census gives a national single-source series of 24,102 work-related road traffic deaths in 23,025 fatal crashes, 2000–2024. Observed deaths declined over the full period by about 0.7% per year, and the missing-at-random sensitivity series by about 0.9%. After 2010 the observed change was +0.711% per year (not significant), with a slope lower than all traffic fatalities (p=0.036); the MAR series changed by +1.050% per year (p=0.013; slope difference p=0.076, not significant). This window dependence echoes earlier CFOI summaries [3,4] and would be hidden by a single 25-year slope.

Two measurement findings qualify the series. First, unknown (8.31%) and redacted (0.18%) codes represented 8.49% of decedents, and unknown shares jumped by at least 20 percentage points in 56 state-years across 21 states. The MAR-adjusted 2010–2024 trend persisted after removing the 21 unstable states (+1.470% per year, p<0.001) or the five highest-unknown states (+1.222%, p=0.010) and became non-significant only after excluding high-unknown state-years (+1.157%, p=0.065). The MAR series assumes non-informative missingness and is not an estimate of true burden. These jumps are not plausibly real mortality changes and align with documented variation in external cause coding completeness [19,20]. California alone recorded 2,954 unknown decedents in 2024, over half the national total. Second, matched studies show agreement of 81.74% among the 953 matched 2010 cases and 87.07% among 4,060 matched 2011–2014 workers; FARS work-related deaths were 74.62% of the 1,044 CFOI 2010 highway cases. These ratios are consistent with limited overlap between workers' compensation and trauma registry records [21] and with completeness adjustment raising Brazilian estimates by 31% [22]. Scaling 24,102 deaths by the matched ratios gave an order of 27,700–32,300, a static illustration, not a corrected annual count.

Drivers made up about 80% and pedestrians 11%; the pedestrian share rose from 9.90% to 12.44% across periods, a non-significant trend echoing attention to vulnerable road users in France [15] and Chile [16]. Men accounted for 92%, and adults aged 35–64 years for 65%. Rural roads carried 64.62% of work-related fatal crashes and Interstates or freeways 38.21%, against 41.99% and 16.36% of other fatal crashes without a WORK_INJ=1 decedent. This rural concentration echoes county-level FARS analyses of higher death rates in non-metropolitan and socially vulnerable counties [23].

FARS alone has vehicle, road-user and roadway detail for every fatal crash, while CFOI identifies work-relatedness from multiple documents without those details [6,7]. Analyses treating WORK_INJ as error-free, including state-year panel models of economic conditions [10], inherit state-year shifts in unknown coding. Reporting unknown and redacted shares alongside yearly counts, publishing state-year discontinuities, and linking FARS with CFOI, death certificates and state registries would make trends interpretable [24,25]. Descriptively, prevention priorities include rural and highway corridors and social-structural inequalities in occupational road safety [26,27]. High unknown shares in Louisiana, Texas and New York warrant investigation with state vital records agencies.

This study has limitations. FARS includes only fatal crashes and provides no population, mileage or employment denominator, so no incidence rate, risk ratio or causal effect is estimated. WORK_INJ reflects a death certificate judgement that does not distinguish working drivers from other road users at work or commuting. Reasons for state-year coding jumps were not confirmed with state death certificate manuals or FARS coding archives, and we interpret them as reporting practice rather than real burden change. Matched counts were abstract-level, and the illustrative scaling assumes constant capture and correspondence of FARS deaths to the published target populations. Functional class and rural-urban fields were available only from 2015; one 2002 record carried a contradictory code. The observed 2010–2024 slope difference remained significant under Newey–West HAC lags 1–3, while the MAR-adjusted contrast was nominally significant at lags 2–3; inference relies on HC1 and the observed series (Appendix Table A2).

FARS recorded 24,102 work-related road traffic deaths over 25 years, a declining series overall, with no significant observed trend after 2010 and a lower observed slope than all traffic deaths. Unknown and redacted codes reached 8.49% of decedents with 56 large state-year jumps. Scaling matched-study agreement ratios (81.74% and 87.07%) gave a static order of 27,700–32,300 deaths. National monitoring should report coding completeness and combine sources before drawing conclusions about trends.

## Declarations

**Contributors:** Chengxuan Wang designed the study, analysed the data, wrote the manuscript and approved the final version. No other contributors.

**Funding:** This research received no specific grant from any funding agency.

**Competing interests:** None declared.

**Patient consent for publication:** Not required.

**Ethics approval:** Not required, because the study used publicly available de-identified administrative data.

**Data availability statement:** FARS data are publicly available from the National Highway Traffic Safety Administration. The analysis plan, derived panels, analytic code and result files are openly available at https://github.com/wangchengxuanjunhui/fars-work-related-fatal-crashes.

**Provenance and peer review:** Not commissioned; externally peer reviewed.

**Use of artificial intelligence:** A language model was used to assist with language editing and code checking. The author reviewed all content and takes full responsibility.

## References

1. Lai J, Li X, Liu W, et al. Global, regional and national burdens of occupational injuries, 1990–2019: a systematic analysis for the Global Burden of Disease Study 2019. Inj Prev. 2024;31(1):52–59. doi:10.1136/ip-2023-045149. PMID: 38789248.
2. Driscoll T, Marsh S, McNoe B, et al. Comparison of fatalities from work related motor vehicle traffic incidents in Australia, New Zealand, and the United States. Inj Prev. 2005;11(5):294–299. doi:10.1136/ip.2004.008094.
3. Centers for Disease Control and Prevention (CDC). Work-related roadway crashes—United States, 1992–2002. MMWR Morb Mortal Wkly Rep. 2004;53(12):260–264. PMID: 15057191.
4. Centers for Disease Control and Prevention (CDC). Occupational highway transportation deaths—United States, 2003–2008. MMWR Morb Mortal Wkly Rep. 2011;60(16):497–502. PMID: 21527886.
5. Pratt S, Hagan-Haynes K. Applying a health equity lens to work-related motor vehicle safety in the United States. Int J Environ Res Public Health. 2023;20(20):6909. doi:10.3390/ijerph20206909.
6. Byler C, Kesy L, Richardson S, et al. Work-related fatal motor vehicle traffic crashes: matching of 2010 data from the Census of Fatal Occupational Injuries and the Fatality Analysis Reporting System. Accid Anal Prev. 2016;92:97–106. doi:10.1016/j.aap.2016.02.004.
7. Rodríguez-Acosta RL, Byler CG, Pratt SG. Fatal work-related motor vehicle crashes in the United States, 2011–2014: analysis of matched data from the Census of Fatal Occupational Injuries and the Fatality Analysis Reporting System. J Safety Res. 2025;93:354–364. doi:10.1016/j.jsr.2025.03.009.
8. Rudisill TM, Menon S, Hendricks B, et al. Differences between occupational and non-occupational-related motor vehicle collisions in West Virginia: a cross-sectional and spatial analysis. PLoS One. 2019;14(12):e0227388. doi:10.1371/journal.pone.0227388.
9. Thomas AM, Thygerson SM, Merrill RM, Cook LJ. Identifying work-related motor vehicle crashes in multiple databases. Traffic Inj Prev. 2012;13(4):348–354. doi:10.1080/15389588.2012.658480.
10. French MT, Gumus G. Death on the job: the Great Recession and work-related traffic fatalities. Soc Sci Med. 2021;280:113979. doi:10.1016/j.socscimed.2021.113979.
11. Chen GX, Amandus HE, Wu N. Occupational fatalities among driver/sales workers and truck drivers in the United States, 2003–2008. Am J Ind Med. 2014;57(7):800–809. doi:10.1002/ajim.22320.
12. Ore T, Fosbroke DE. Motor vehicle fatalities in the United States construction industry. Accid Anal Prev. 1997;29(5):613–626. doi:10.1016/S0001-4575(97)00013-4.
13. Iacobucci E, McDonald NC, Naumann RB, Kucera KL. Examining injury trends in parcel delivery drivers in the United States: challenges and opportunities. Am J Ind Med. 2023;66(6):441–453. doi:10.1002/ajim.23473.
14. Northcutt CA, Stamatiadis N, Fields MA, Souleyrette R. Estimating occupation-related crashes in light and medium size vehicles in Kentucky: a text mining and data linkage approach. Accid Anal Prev. 2024;207:107749. doi:10.1016/j.aap.2024.107749.
15. Fort E, Connesson N, Brière J, et al. Work-related road traffic accidents: emergence of new modes of personal journey – analysis based on data from a register of road traffic accidents in France. Inj Prev. 2024;31(3):242–252. doi:10.1136/ip-2023-045102.
16. Gray-Gariazzo N, Balladares Hernández J, Orozco-Rencoret A, Chávez-Herting D. Severe work-related road traffic injuries: identifying targets for prevention from a national administrative dataset in Chile, 2013–2023. Inj Prev. 2026 Oct 13:ip-2026-046305. doi:10.1136/ip-2026-046305. PMID: 42869647.
17. McFalls M, Virnig B, Ryan AD, et al. Acute work-related injuries among older adults in the USA on Medicare, 2016–2019: a national longitudinal study. Inj Prev. 2025;32(6):973–980. doi:10.1136/ip-2024-045363.
18. von Elm E, Altman DG, Egger M, et al. The Strengthening the Reporting of Observational Studies in Epidemiology (STROBE) statement: guidelines for reporting observational studies. Lancet. 2007;370(9596):1453–1457. doi:10.1016/S0140-6736(07)61602-X.
19. Stewart CC, Simon G, Ahmedani BK, et al. Variation in completeness of coding external cause of injuries under ICD-10-CM. Inj Prev. 2024;31(5):412–415. doi:10.1136/ip-2023-045164.
20. Bush AM, Bunn TL, Liford M. Identification of work-related injury emergency department visits using International Classification of Diseases, Tenth Revision, Clinical Modification (ICD-10-CM) codes. Inj Prev. 2021;27(Suppl 1):i3–i8. doi:10.1136/injuryprev-2019-043507.
21. Ramirez MR, Boonstra DE, Moskowitz AF, et al. Improving agricultural injury surveillance: comparing injuries captured by Iowa's workers' compensation and trauma registry data. Inj Prev. 2025 Jun 18:ip-2024-045456. doi:10.1136/ip-2024-045456. PMID: 40533142.
22. Bhalla K, Job S, Mitra S, et al. Assessing discrepancies in estimates of road traffic deaths in Brazil. Inj Prev. 2023;29(5):412–417. doi:10.1136/ip-2023-044871.
23. Barry V, Matthews SA, Beck L, et al. Motor vehicle crash death rates among passenger vehicle occupants and pedestrians by county-level social vulnerability and urbanicity: the USA, 2019. Inj Prev. 2025;32(6):987–994. doi:10.1136/ip-2025-045633.
24. Martin CL, Richardson D, Richey M, et al. Twenty-five year occupational homicide mortality trends in North Carolina: 1992–2017. Inj Prev. 2024;30(4):283–289. doi:10.1136/ip-2023-044991.
25. Wah W, Berecki-Gisolf J, Walker-Bone K. Injuries at work amongst workers aged over 60 years in Victoria, Australia, 2013–2024. Inj Prev. 2026 Jun 1:ip-2025-045955. doi:10.1136/ip-2025-045955. PMID: 42225394.
26. Guillot-Wright S, McClure ES, Ramirez MR, et al. Occupational health equity: a call to consider social–structural factors in injury prevention research. Inj Prev. 2025;31(5):354–356. doi:10.1136/ip-2024-045603.
27. National Institute for Occupational Safety and Health. Preventing work-related motor vehicle crashes. Atlanta (GA): Centers for Disease Control and Prevention, NIOSH; 2015. doi:10.26616/NIOSHPUB2015111.
28. National Highway Traffic Safety Administration. FARS analytical reference guide, 1975 to 2009. Washington (DC): US Department of Transportation; 2009.
29. National Center for Statistics and Analysis. Fatality Analysis Reporting System analytical user’s manual, 1975–2024 (Report No. DOT HS 813 794). Washington (DC): National Highway Traffic Safety Administration; 2026. doi:10.21949/dz60-ft73.

## Tables

### Table 1. National work-related road traffic fatalities and fatal crashes, selected years, 2000–2024

| Year | All fatalities | Work-related deaths (WORK_INJ=1) | Work-related fatal crashes | Share of all fatalities, % | Unknown, n | Redacted, n | Unknown or redacted, % | MAR-adjusted deaths | Upper bound, n |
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

Note: Work-related deaths were decedents with WORK_INJ=1 (Fatal Injury at Work) in the person table. Work-related fatal crashes were crashes with at least one such decedent. MAR, missing-at-random: all fatalities multiplied by the work-related share among decedents coded 0 or 1. Upper bound: all unknown (9) and redacted (7) decedents counted as work-related; sensitivity only. The full 25-year series is available in the public repository (data/national_year_panel.csv).

### Table 2. Annual trends in work-related road traffic fatalities, 2000–2024

| Series | Window | Annual change, % (95% CI) | p | Quasi-Poisson IRR (95% CI) | p |
|---|---|---:|---:|---:|---:|
| Observed WORK_INJ=1 | 2000–2024 | −0.718 (−1.209 to −0.225) | 0.004 | 0.9924 (0.9860 to 0.9988) | 0.020 |
| Observed WORK_INJ=1 | 2000–2019 | −0.913 (−1.613 to −0.209) | 0.011 | not estimated | – |
| Observed WORK_INJ=1 | 2010–2024 | 0.711 (−0.301 to 1.734) | 0.169 | 1.0070 (0.9969 to 1.0172) | 0.177 |
| MAR-adjusted | 2000–2024 | −0.911 (−1.398 to −0.422) | <0.001 | 0.9902 (0.9838 to 0.9966) | 0.003 |
| MAR-adjusted | 2010–2024 | 1.050 (0.223 to 1.883) | 0.013 | 1.0101 (1.0018 to 1.0184) | 0.017 |
| All traffic fatalities | 2000–2024 | −0.330 (−0.806 to 0.148) | 0.176 | 0.9965 (0.9911 to 1.0020) | 0.218 |
| All traffic fatalities | 2010–2024 | 1.959 (1.400 to 2.520) | <0.001 | 1.0196 (1.0142 to 1.0251) | <0.001 |

Note: Log-linear annual change from ordinary least squares of log counts on year with HC1 robust standard errors. Quasi-Poisson IRR from Poisson regression with year, scaled by Pearson dispersion. MAR, missing-at-random. The 2010–2024 slope difference (all traffic fatalities minus observed work-related deaths) was 0.01231 log units per year (SE 0.00587, z=2.098, p=0.036).

## Figure legends

**Figure 1.** National work-related road traffic fatalities and reporting shares, 2000–2024. (A) Annual counts of work-related deaths (WORK_INJ=1) and work-related fatal crashes. (B) Work-related deaths as a percentage of all traffic fatalities and the percentage of fatalities coded unknown or redacted. Source data: NHTSA FARS National CSV, 2000–2024.

**Figure 2.** State-year reporting of WORK_INJ, 2000–2024. (A) Twenty-five-year unknown share by state, 15 states with the highest shares. (B) State-year cells with at least 100 fatalities by unknown-share threshold and largest adjacent-year jumps. Source data: NHTSA FARS National CSV, 2000–2024, person table.
