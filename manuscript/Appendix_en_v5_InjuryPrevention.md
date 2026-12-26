# Appendix

**Work-related road traffic fatalities in the United States, 2000–2024: a 25-year single-source FARS series, WORK_INJ coding discontinuities, and comparison with matched studies**

This appendix accompanies `Manuscript_en_v5_InjuryPrevention.md` and contains Tables A1 and A2 referenced in the main text.

### Table A1. Prespecified sensitivity analyses and the 2000–2009 window for annual trends in work-related road traffic fatalities, 2000–2024 and 2010–2024

| Scenario | Years, n | Window | Observed annual change, % (95% CI) | p | MAR-adjusted annual change, % (95% CI) | p |
|---|---:|---|---:|---:|---:|---:|
| Exclude 2020–2021 | 23 | 2000–2024 | −0.639 (−1.153 to −0.122) | 0.015 | −0.900 (−1.424 to −0.373) | <0.001 |
| Exclude 2020–2021 | 13 | 2010–2024 | 1.001 (−0.231 to 2.247) | 0.112 | 1.235 (0.268 to 2.211) | 0.012 |
| Exclude 2024 | 24 | 2000–2024 | −0.694 (−1.233 to −0.151) | 0.012 | −0.985 (−1.507 to −0.460) | <0.001 |
| Exclude 2024 | 14 | 2010–2024 | 1.089 (0.093 to 2.096) | 0.032 | 1.221 (0.257 to 2.194) | 0.013 |
| Exclude 2020–2021 and 2024 | 22 | 2000–2024 | −0.589 (−1.159 to −0.015) | 0.044 | −0.989 (−1.586 to −0.390) | 0.001 |
| Exclude 2020–2021 and 2024 | 12 | 2010–2024 | 1.652 (0.549 to 2.767) | 0.003 | 1.559 (0.363 to 2.769) | 0.010 |
| Exclude 2000 | 24 | 2000–2024 | −0.690 (−1.266 to −0.111) | 0.020 | −0.802 (−1.348 to −0.252) | 0.004 |
| Exclude 2000 | 15 | 2010–2024 | 0.711 (−0.301 to 1.734) | 0.169 | 1.050 (0.223 to 1.883) | 0.013 |
| 2010–2019 only | 10 | 2010–2019 | 2.709 (1.835 to 3.590) | <0.001 | 2.647 (1.658 to 3.645) | <0.001 |
| Drop state-years with unknown plus redacted share of at least 20% | 25 | 2000–2024 | −0.368 (−0.952 to 0.220) | 0.220 | −0.393 (−1.002 to 0.219) | 0.208 |
| Drop state-years with unknown plus redacted share of at least 20% | 15 | 2010–2024 | 1.019 (−0.176 to 2.227) | 0.095 | 1.157 (−0.072 to 2.402) | 0.065 |
| Drop 21 unstable states | 25 | 2000–2024 | −0.794 (−1.365 to −0.220) | 0.007 | −0.858 (−1.443 to −0.270) | 0.004 |
| Drop 21 unstable states | 15 | 2010–2024 | 1.433 (0.876 to 1.992) | <0.001 | 1.470 (0.908 to 2.034) | <0.001 |
| Drop five highest-unknown states | 25 | 2000–2024 | −0.998 (−1.501 to −0.491) | <0.001 | −1.187 (−1.755 to −0.616) | <0.001 |
| Drop five highest-unknown states | 15 | 2010–2024 | 0.978 (−0.010 to 1.976) | 0.052 | 1.222 (0.291 to 2.162) | 0.010 |
| 2000–2009 window | 10 | 2000–2009 | −3.421 (−6.755 to 0.031) | 0.052 | −3.507 (−6.736 to −0.166) | 0.040 |

Note: Log-linear annual change from ordinary least squares of log counts on year with HC1 robust standard errors, as in Table 2 of the main text. MAR, missing-at-random (all fatalities multiplied by the work-related share among decedents coded 0 or 1 under a non-informative missingness assumption). Years, n, is the number of annual observations in each model. Scenarios dropping state-years aggregate the remaining state-years and are not national totals; they serve only as direction checks. The 2010–2019-only scenario and the 2000–2009 window each fit a 10-year window and are reported once. All 16 rows are prespecified; no multiple-comparison adjustment was applied.

### Table A2. Slope difference between work-related and all traffic fatality trends, 2010–2024: HC1 and Newey–West HAC robust standard errors

| Comparison | Covariance estimator | Slope difference (log units per year) | SE | z | p |
|---|---|---:|---:|---:|---:|
| Observed WORK_INJ=1 vs all traffic fatalities | HC1 | 0.01231 | 0.00587 | 2.098 | 0.036 |
| Observed WORK_INJ=1 vs all traffic fatalities | Newey–West HAC, lag 1 | 0.01231 | 0.00540 | 2.278 | 0.023 |
| Observed WORK_INJ=1 vs all traffic fatalities | Newey–West HAC, lag 2 | 0.01231 | 0.00474 | 2.597 | 0.009 |
| Observed WORK_INJ=1 vs all traffic fatalities | Newey–West HAC, lag 3 | 0.01231 | 0.00454 | 2.711 | 0.007 |
| MAR-adjusted vs all traffic fatalities | HC1 | 0.00896 | 0.00504 | 1.777 | 0.076 |
| MAR-adjusted vs all traffic fatalities | Newey–West HAC, lag 1 | 0.00896 | 0.00471 | 1.900 | 0.057 |
| MAR-adjusted vs all traffic fatalities | Newey–West HAC, lag 2 | 0.00896 | 0.00425 | 2.109 | 0.035 |
| MAR-adjusted vs all traffic fatalities | Newey–West HAC, lag 3 | 0.00896 | 0.00406 | 2.204 | 0.028 |

Note: Slope difference is the year × series interaction coefficient from an ordinary least squares regression of pooled log annual counts on year, a series indicator and their interaction over 2010–2024 (15 years per series, 30 observations). HC1, heteroscedasticity-consistent; HAC, Newey–West heteroscedasticity and autocorrelation consistent standard errors at the stated lag. The observed-series contrast is the primary test reported in the main text; the MAR-adjusted contrast is a sensitivity check. p values are two-sided.
