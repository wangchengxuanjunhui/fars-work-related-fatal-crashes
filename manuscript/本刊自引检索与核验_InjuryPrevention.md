# 本刊自引检索与核验 · Injury Prevention（阶段3-B-工作相关致命道路事故）

> 日期：2026-12-27 ｜ 目标刊：Injury Prevention（BMJ，ISSN 1353-8047，eISSN 1475-5785）｜ 规则依据：`质量标准.md` 第三、五、七、九节，`00_运行手册.md` 第十节，`目标刊推荐.md` 第四节第 9 项。
> 结论：检索并逐条核验 Injury Prevention 自身文章 12 条（2021–2026 年），`reference_verify` 12/12 VERIFIED，`retraction_watch` 12 条 0 变化（2 条初次未分类，`retraction_check` 复核均为 clear），`paper_get` 12/12 命中该刊。拟正文实质引用 9 条（核心 9 条），另 3 条备选，满足本刊自引至少 3 条并留有余量。

## 一、检索执行记录

- 检索时间：2026-12-27。
- 检索通道一：`paper_search` 聚合 Crossref 与 PubMed，2 组检索式，分别返回 20 条与 18 条记录，用作全库初步扫题。
- 检索通道二：Crossref REST API 按期刊 ISSN 1353-8047 过滤，20 组检索式，限定 `from-pub-date` 2021-01-01 至 `until-pub-date` 2026-12-31，按相关度取前 20 条，去重得 165 条该刊 2021–2026 年纪录。
- 初筛：逐条读取 165 条题名与摘要，保留 12 条直接相关候选，主题覆盖职业道路伤害、职业伤害监测与工作相关性编码、外部原因编码完整度、道路死亡报告质量、城乡道路死亡差异。其余 153 条按主题较远、非职业伤害、非道路交通或非监测编码主题、仅全球模型或仅干预评估等理由排除。
- 逐条核验：Crossref REST API 取卷期页与作者，`paper_get` 取摘要与 PMID，`reference_verify` 逐条验真，`retraction_watch` 与 `retraction_check` 查撤稿与更正通知，`paper_cite` 从 DOI 注册库生成 BibTeX。脚本 `_src/round017_workinj/stage3/selfcite_search_ip.py`、`selfcite_search_ip2.py`、`selfcite_meta_ip.py`、`selfcite_inspect_ip.py`。

| 组 | 检索式（Crossref，ISSN 1353-8047） | 限定 | 返回 |
|---|---|---|---:|
| Q1 | work-related road traffic injuries | 2021–2026 | 20 |
| Q2 | occupational road traffic crashes | 2021–2026 | 20 |
| Q3 | occupational injury fatalities surveillance | 2021–2026 | 20 |
| Q4 | work-related injuries death certificate occupation | 2021–2026 | 20 |
| Q5 | work-related motor vehicle crashes | 2021–2026 | 20 |
| Q6 | FARS fatality analysis reporting system | 2021–2026 | 20 |
| Q7 | occupational injury burden United States | 2021–2026 | 20 |
| Q8 | road traffic injury burden surveillance | 2021–2026 | 20 |
| Q9 | occupational injuries coding reporting | 2021–2026 | 20 |
| Q10 | work-related road crashes workers | 2021–2026 | 20 |
| Q11 | work-related road fatalities United States | 2021–2026 | 20 |
| Q12 | occupational road traffic deaths | 2021–2026 | 20 |
| Q13 | work-relatedness death certificate injury | 2021–2026 | 20 |
| Q14 | occupational injury mortality vital statistics | 2021–2026 | 20 |
| Q15 | work-related injury surveillance undercount completeness | 2021–2026 | 20 |
| Q16 | commuting road traffic injury | 2021–2026 | 20 |
| Q17 | occupational exposure road traffic risk | 2021–2026 | 20 |
| Q18 | death certificate occupation industry injury | 2021–2026 | 20 |
| Q19 | road traffic fatalities workers | 2021–2026 | 20 |
| Q20 | occupational fatalities reporting | 2021–2026 | 20 |

- 去重结果：20 组共返回 400 条次，按 DOI 去重后为 165 条 Injury Prevention 2021–2026 年纪录，全部保留在 `_cache/crossref_ip_selfcitation_raw.json`。
- 检索缺口：OpenAlex 上一轮 2026-12-27 仍处限流窗口，本轮未查询。Semantic Scholar 与 Google Scholar 未查询，理由是 Crossref 为该刊 BMJ 的 DOI 注册库，期刊 ISSN 过滤可覆盖该刊全部 DOI，`paper_search` 的 PubMed 通道与 `paper_get` 的 PubMed 与 Europe PMC 记录已完成交叉核对。12 条均按摘要与 Crossref 元数据核对主题，未做全文精读，正文只引用摘要中明确报告的事实，不引申未报告内容。

## 二、12 条候选逐条核验

| 编号 | BibTeX 键 | 作者与年份 | 题名（原文） | 卷（期）：页 / 上线日期 | DOI | PMID | 核验 |
|---:|---|---|---|---|---|---|---|
| 1 | Gray_Gariazzo_2026 | Gray-Gariazzo, N., Balladares Hernández, J., Orozco-Rencoret, A., & Chávez-Herting, D. (2026) | Severe work-related road traffic injuries: identifying targets for prevention from a national administrative dataset in Chile, 2013–2023 | online first, ip-2026-046305 / 2026-10-13 | 10.1136/ip-2026-046305 | 42869647 | VERIFIED / clear |
| 2 | Fort_2024 | Fort, E., Connesson, N., Brière, J., Ndiaye, A., Gadegbeku, B., & Charbotel, B. (2024) | Work-related road traffic accidents: emergence of new modes of personal journey – analysis based on data from a register of road traffic accidents in France | 31(3): 242–252 / 2024-08-01 | 10.1136/ip-2023-045102 | 39089869 | VERIFIED / clear |
| 3 | Lai_2024 | Lai, J., Li, X., Liu, W., Liufu, Q., & Zhong, C. (2024) | Global, regional and national burdens of occupational injuries, 1990–2019: a systematic analysis for the Global Burden of Disease Study 2019 | 31(1): 52–59 / 2024-05-24 | 10.1136/ip-2023-045149 | 38789248 | VERIFIED / clear |
| 4 | McFalls_2025 | McFalls, M., Virnig, B., Ryan, A. D., Kim, H., Alexander, B. H., & Ramirez, M. (2025) | Acute work-related injuries among older adults in the USA on Medicare, 2016–2019: a national longitudinal study | 32(6): 973–980 / 2025-04-02 | 10.1136/ip-2024-045363 | 40175083 | VERIFIED / clear |
| 5 | Bush_2021 | Bush, A. M., Bunn, T. L., & Liford, M. (2021) | Identification of work-related injury emergency department visits using International Classification of Diseases, Tenth Revision, Clinical Modification (ICD-10-CM) codes | 27(Suppl 1): i3–i8 / 2021-03 | 10.1136/injuryprev-2019-043507 | 33674326 | VERIFIED / clear |
| 6 | Stewart_2024 | Stewart, C. C., Simon, G., Ahmedani, B. K., et al. (2024) | Variation in completeness of coding external cause of injuries under ICD-10-CM | 31(5): 412–415 / 2024-06-21 | 10.1136/ip-2023-045164 | 38906684 | VERIFIED / clear |
| 7 | Ramirez_2025 | Ramirez, M. R., Boonstra, D. E., Moskowitz, A. F., Gerr, F., Cavanaugh, J. E., & Casteel, C. (2025) | Improving agricultural injury surveillance: comparing injuries captured by Iowa’s workers’ compensation and trauma registry data | online first, ip-2024-045456 / 2025-06-18 | 10.1136/ip-2024-045456 | 40533142 | VERIFIED / clear |
| 8 | Barry_2025 | Barry, V., Matthews, S. A., Beck, L., Rockhill, S., Fletcher, K., West, B. A., & Ballesteros, M. (2025) | Motor vehicle crash death rates among passenger vehicle occupants and pedestrians by county-level social vulnerability and urbanicity: the USA, 2019 | 32(6): 987–994 / 2025-06-13 | 10.1136/ip-2025-045633 | 40514222 | VERIFIED / clear |
| 9 | Bhalla_2023 | Bhalla, K., Job, S., Mitra, S., et al. (2023) | Assessing discrepancies in estimates of road traffic deaths in Brazil | 29(5): 412–417 / 2023-05-19 | 10.1136/ip-2023-044871 | 37208005 | VERIFIED / clear |
| 10 | Martin_2024 | Martin, C. L., Richardson, D., Richey, M., et al. (2024) | Twenty-five year occupational homicide mortality trends in North Carolina: 1992–2017 | 30(4): 283–289 / 2024-02-14 | 10.1136/ip-2023-044991 | 38355295 | VERIFIED / clear |
| 11 | Wah_2026 | Wah, W., Berecki-Gisolf, J., & Walker-Bone, K. (2026) | Injuries at work amongst workers aged over 60 years in Victoria, Australia, 2013–2024 | online first, ip-2025-045955 / 2026-06-01 | 10.1136/ip-2025-045955 | 42225394 | VERIFIED / clear |
| 12 | Guillot_Wright_2025 | Guillot-Wright, S., McClure, E. S., Ramirez, M. R., Grimes Trotter, A., & Richardson, D. B. (2025) | Occupational health equity: a call to consider social–structural factors in injury prevention research | 31(5): 354–356 / 2025-04-09 | 10.1136/ip-2024-045603 | 40204346 | VERIFIED / clear |

各条摘要要点（正文引用只写这些事实）：

1. Gray-Gariazzo 2026：智利 2013–2023 年全国行政数据 193,079 例工作相关道路交通伤害，严重病例占 12.3%。55 岁及以上工作者严重度比值比 2.219（95% CI 2.110–2.340），男性高于女性（女对男 OR 0.491，95% CI 0.473–0.509），小企业（50 人及以下）存在按规模递增的梯度。工作相关伤害比通勤伤害更严重（OR 0.534，95% CI 0.516–0.553），18:00–24:00 事故比夜间事故更严重（OR 1.154，95% CI 1.070–1.250）。模型判别 AUC 0.661。
2. Fort 2024：法国 Rhône 道路创伤登记库 2015–2020 年 18–70 岁工作相关道路事故受伤者 11,296 人，现场死亡 7 人、住院后死亡 7 人。排除 546 名乘客与 78 名其他机动车驾驶员后余 10,653 人（94.4%），其中行人 5.1%、自行车 16.9%、滑板车 3.8%、其他个人出行工具 0.4%、机动两轮车 21.4%、小汽车驾驶员 45.3%、卡车 1.5%。95.6% 的滑板车事故发生在通勤途中，65% 的滑板车事故与 50% 的其他个人出行工具事故无对方车辆。
3. Lai 2024：GBD 2019 分析显示 1990–2019 年全球职业伤害死亡数、DALYs、年龄标化死亡率与年龄标化 DALY 率均下降，中等 SDI 地区负担最高，高 SDI 地区最低。男性与 25–44 岁人群更易受损，道路伤害在各年龄组均为首位死因。
4. McFalls 2025：美国 Medicare 按服务收费、65 岁及以上参保者 2016–2019 年工作相关伤害年均发生率 27.6/10 万。58% 为急诊就诊，20% 为非急诊门诊，19% 为住院。跌倒、交通与机械机制各占约 20%。
5. Bush 2021：州急诊出院数据 2016–2019 年，按工伤赔付预期支付方口径识别 87,361 次伤害相关急诊就诊。246 个 ICD-10-CM 工作相关编码比单用工伤赔付支付方口径多识别 36% 的工作相关伤害急诊就诊。
6. Stewart 2024：10 家美国医疗系统 2015 年 10 月至 2021 年 12 月电子病历与理赔数据，多数机构外部原因编码完整度急诊超过 85%、住院超过 75%，少数机构两类均较低，州强制令与持续高完整度相关。作者认为用于伤害预防规划的数据应实测其编码完整度。
7. Ramirez 2025：艾奥瓦 2005–2014 年农业伤害，创伤登记库 2,398 例独立伤害、工伤赔付记录 3,419 例独立伤害，两源重叠很少。65 岁及以上更可能由创伤登记捕获，较年轻者更可能由工伤赔付捕获。机动车交通伤害在 25 岁前更可能由工伤赔付捕获，25 岁后更可能由创伤登记捕获。两源均不能完整覆盖全部伤害。
8. Barry 2025：2019 年 FARS 与 2020 年 CDC 社会脆弱性指数，覆盖 3,140 个县、328,320,065 人，乘员死亡 22,942 人、行人死亡 6,272 人。各县域类型中最高脆弱四分位县的乘员死亡率均高于最低脆弱县，非都市县为 18.5 对 12.2/10 万，大城市核心县为 4.0 对 2.8/10 万。行人死亡率在最高脆弱县最高，非都市县为 2.4 对 0.9/10 万。
9. Bhalla 2023：巴西死亡登记数据按完整度调整并将部分未指明原因按比例重新归因后，2019 年道路交通死亡比官方数字高 31%，与交通保险理赔估计接近（高 27.5%），低于 GBD-2019 估计（高 46%）。2012 年以来交通死亡下降 25%，接近官方统计的 27%，远高于 GBD-2019 的 10%。
10. Martin 2024：北卡罗来纳州死亡证书与首席法医办公室记录，1992–2017 年 111,573,049 工人年中共 456 例职业他杀。职业他杀率由 1992–1995 年每 10 万工人年 0.82 降至 2011–2015 年 0.21，2016–2017 年回升至 0.32。出租车司机职业他杀率是总体率的 110 倍，1992–2017 年下降 76.5%。
11. Wah 2026：澳大利亚维多利亚州 2014 年 7 月 1 日至 2024 年 6 月 30 日 60 岁及以上工作者，急诊就诊 20,201 人次（每 10 万就业者 591 人次），住院 9,538 人次（279/10 万）。急诊率稳定（IRR 0.998，95% CI 0.992–1.004），住院率略升（IRR 1.014，95% CI 1.004–1.025）。骨折占老年工作者住院 40%，跌倒是首位原因。
12. Guillot-Wright 2025：评论文章，主张职业伤害预防研究关注社会结构因素，通过社区参与研究考察工作相关与非工作相关因素的交叉，案例包括流动诊所、种族隔离工人健康差异的社区组织、种族主义与歧视测量工具，以及就业机会分布这一干预点。

## 三、正文实质引用方案

规则要求本刊文章在正文实质引用，不得只在参考文献表硬凑。12 条均给出拟引用章节、草稿句与对应本文结果的对话位置。核心 9 条为编号 1 至 9，备选 3 条为编号 10 至 12（按 3,000 词篇幅与行文需要选用，前 9 条必引）。

| 编号 | 拟引用章节 | 对应本文结果或论述位置 |
|---:|---|---|
| 1 | Introduction | 智利全国行政数据 193,079 例工作相关道路交通伤害，引出美国缺少 25 年全国单源致死序列 |
| 2 | Introduction | 法国登记库 2015–2020 年 11,296 例工作相关道路事故与新出行工具，对照本文 25 年 FARS 普查 |
| 3 | Introduction | GBD 2019 全球职业伤害负担与道路伤害为首位死因，承接美国全国致死负担缺口 |
| 4 | Introduction | 美国 Medicare 2016–2019 年 65 岁以上工作相关伤害 27.6/10 万与交通机制约 20%，对照本文全年龄致死口径 |
| 5 | Introduction | ICD-10-CM 工作相关编码比工伤赔付支付方口径多识别 36%，对应本文 `WORK_INJ` 工作相关性标志的测量问题 |
| 6 | Discussion | 10 家医疗系统外部原因编码完整度差异与州强制令，对应本文 21 州 56 个 `WORK_INJ` 未知份额断点 |
| 7 | Discussion | 艾奥瓦创伤登记与工伤赔付两源重叠很少，对应本文 FARS 单源覆盖比 81.74% 与 87.07% |
| 8 | Discussion | 2019 年 FARS 县层面城乡差异，非都市乘员死亡率 18.5 对 12.2，对应本文 2015–2024 年 64.62% 乡村份额 |
| 9 | Discussion | 巴西官方道路交通死亡低估 31%，对应本文 FARS 单源未知 8.31% 与匹配研究锚定量级 |
| 10 | Introduction（备选） | 北卡 1992–2017 年 25 年职业他杀死亡证书序列，对应本文 25 年死亡证明口径序列 |
| 11 | Discussion（备选） | 澳大利亚 60 岁及以上工作者 2014–2024 年伤害与住院率上升，对应本文 65 岁及以上占 10.54% 的年龄构成 |
| 12 | Discussion（备选） | 职业健康公平评述，对应本文男性占 92.32% 与社会结构因素讨论 |

拟写英文句草稿（写稿时按上下文微调，数字不得改。草稿用作者年份标记便于核对，成稿按 BMJ Vancouver 编号制改为方括号序号，编号以正文首次出现顺序为准）：

1. "National administrative data from Chile identified 193,079 work-related road traffic injuries between 2013 and 2023, of which 12.3% were severe, with higher severity odds among workers aged 55 years or older (OR 2.219, 95% CI 2.110 to 2.340) and among men (Gray-Gariazzo et al., 2026)."
2. "A French road trauma registry identified 11,296 victims of work-related road crashes aged 18 to 70 years between 2015 and 2020, and 95.6% of scooter crashes occurred during commuting (Fort et al., 2024)."
3. "The Global Burden of Disease Study 2019 reported that global occupational injury deaths, DALYs and age-standardised rates declined between 1990 and 2019, and that road injuries were the leading cause of occupational injury death in every age group (Lai et al., 2024)."
4. "Medicare claims for fee-for-service enrollees aged 65 years or older in 2016–2019 yielded an average annual work-related injury rate of 27.6 per 100,000, with transportation, falls and machinery each accounting for about 20% of injuries (McFalls et al., 2025)."
5. "In state emergency department discharge data from 2016 to 2019, 246 ICD-10-CM work-related codes identified 36% more work-related injury visits than workers' compensation as the expected payer alone (Bush et al., 2021)."
6. "Across 10 US health systems, external cause-of-injury coding exceeded 85% in emergency departments and 75% in inpatient encounters at most sites, several sites had lower recording, and state mandates were associated with consistently high completeness (Stewart et al., 2024)."
7. "A comparison of Iowa workers' compensation and trauma registry records from 2005 to 2014 found 2,398 unique trauma registry injuries and 3,419 unique workers' compensation injuries with very little overlap, and neither source captured all injuries (Ramirez et al., 2025)."
8. "Using 2019 FARS data for 3,140 counties, occupant death rates were higher in the most socially vulnerable counties at every urbanicity level, with non-metropolitan occupant rates of 18.5 versus 12.2 per 100,000 in the least vulnerable counties (Barry et al., 2025)."
9. "After adjustment for completeness and partially specified causes, road traffic deaths in Brazil in 2019 exceeded the official figure by 31% (Bhalla et al., 2023)."
10. "Death certificates and medical examiner records in North Carolina yielded a 25-year occupational homicide series of 456 deaths from 1992 to 2017 (Martin et al., 2024)."
11. "In Victoria, Australia, workers aged 60 years or older had 20,201 emergency department presentations and 9,538 hospital admissions for work-related injuries between 2014 and 2024, and admission rates rose slightly (IRR 1.014, 95% CI 1.004 to 1.025) (Wah et al., 2026)."
12. "A commentary in Injury Prevention called for greater attention to social–structural factors and community-engaged research in occupational injury prevention (Guillot-Wright et al., 2025)."

## 四、统一题录与格式复核

- 12 条 DOI 由 `paper_cite` 从 Crossref 注册库返回 BibTeX，存于 `_cache/injuryprevention_selfcitations.bib`。Crossref 原始元数据存于 `_cache/crossref_ip_selfcitation_raw.json`，入选 12 条元数据存于 `_cache/injuryprevention_selfcite_shortlist_meta.json`，结构化核验记录存于 `本刊自引核验.json`。
- Gray-Gariazzo 2026、Ramirez 2025 与 Wah 2026 为 online first，卷期未分配，Crossref 页面字段为 ip-2026-046305、ip-2024-045456 与 ip-2025-045955，按 BMJ 惯例以 DOI 与上线日期引用。其余 9 条卷期页齐全。
- BMJ 参考文献样式已于 2026-12-27 从 BMJ Author Hub 的 Formatting your paper 页面核实为 Vancouver 编号制：正文按出现顺序编号（方括号或上标），文末按编号排列，列前 3 位作者后加 et al，需含作者、题名、刊名缩写、年、卷、页与 DOI 或 PMID。该页面同时要求参考文献不得用 Word 脚注或 EndNote 域，正文附表与图注中的引用也须列入文末表。写稿时按此核验。
- 该刊 Editorial policy 原文规定除正式题名外不得使用单词 accident，12 条题名中 Fort 2024 与其他含 accident 的正式题名按原题名保留，正文叙述统一用 crash 与 collision。

## 五、筛选排除记录

- 工作相关性编码与监测类：Johnson 2021 用 ICD-10-CM 编码住院与急诊数据做伤害监测（10.1136/injuryprev-2019-043515）属全伤害监测，非工作相关，排除。Carmichael 2022 非致死伤害数据特征（10.1136/injuryprev-2021-044397）为全伤害监测方法，排除。Türkistanlı 2025 船上职业伤害与低报（10.1136/ip-2025-045673）为海运行业，与道路交通死亡无直接对话点，排除。Kearney 2021 急救人员职业伤害综述（10.1136/injuryprev-2021-044405）为单一职业，排除。
- 职业伤害地域与行业类：Khadatkar 2022 印度农场工人（10.1136/injuryprev-2022-044541）、Lohan 2022 印度旁遮普农业（10.1136/injuryprev-2022-044566）、Kinteh 2023 冈比亚建筑业（10.1136/ip-2023-044958）、Lee 2024 韩国农户（10.1136/ip-2023-045123）、Liddle 2024 英国 NHS 滑倒（10.1136/ip-2023-045210）等地域与行业较窄，排除。
- 道路交通负担与趋势类：Khayesi 2025 全球道路死亡第二次下降趋势（10.1136/ip-2024-045487）、Sadeghian Tafti 2022 伊朗负担（10.1136/ip-2022-044677）、Jevremović 2026 塞尔维亚 20 年回顾（10.1136/ip-2025-045923）、Kumar 2025 印度各邦经济负担（10.1136/ip-2024-045429）、Robertson 2024 长新冠与美国道路死亡（10.1136/ip-2023-045136）等与本文编码审计与单源序列对话点弱，排除。Cambodia 与 Tanzania 道路死亡估计差异类（10.1136/injuryprev-2021-044504、10.1136/injuryprev-2022-044555）与 Bhalla 2023 同型，保留巴西一条作代表，不重复引用。
- 干预评估与预测类：Furlong 2025 伦敦低交通量街区（10.1136/ip-2024-045571）、物理环境道路干预纽约自然实验（10.1136/ip-2023-045219）、Zarei 2026 人工智能死亡预测综述（10.1136/ip-2025-046038）等属干预或预测，排除。
- 年龄与公平类：Wah 2026 与 Martin 2024 与 Guillot-Wright 2025 列入备选。Barry 2025 列入核心。
- 重复报告：同一主题多条时只保留与本文论点最直接相关的一条，例如工作相关性编码保留 Bush 2021 与 Stewart 2024，不再加入其他 ICD 编码方法学文章。

## 六、核验日志与结论

- `reference_verify`：12 条全部 VERIFIED，0 条 CHECK，0 条 NOT FOUND。作者、年份、题名、期刊与 DOI 均与 Crossref 记录一致。
- `retraction_watch`：12 条 0 条变化，2 条初次未分类（10.1136/ip-2025-045955 与 10.1136/ip-2026-046305）。随后对这两条单独运行 `retraction_check`，均返回 clear。12 条在 Crossref 均无撤稿、关注或更正登记通知。clear 只表示无登记通知，不等于有效性证明。
- `paper_get`：12 条 venue 均为 Injury Prevention，摘要与主题判定一致，已取 PMID。
- 计数：核验 12 条，核心 9 条（必引），备选 3 条。年份 2021 年 1 条、2023 年 1 条、2024 年 4 条、2025 年 4 条、2026 年 2 条。按严格 5 年窗口（2021-12-27 起）计 11 条，Bush 2021 为 2021 年 3 月发表，属边界年份，因主题直接对应工作相关性编码而保留，并在此说明。
- 结论：本刊自引核验通过，满足「至少 3 条目标期刊自身文章」要求。下一步写 `Manuscript_en_v1_InjuryPrevention.md` 时把核心 9 条写入 Introduction 与 Discussion，参考文献表列全 12 条（核心 9 条必列，备选 3 条按行文与 40 条上限决定）。写完后用脚本统计正文 Injury Prevention 引用条数与参考文献表中的该刊条数，确认均不少于 3 条，并把「本刊自引 12 条已核实，核心 9 条已实质引用」写入投稿前检查记录。
- 本轮未修改 A 车道目录、共享台账、锁、看板、PROGRESS.md、PENDING.md、阶段 1/2 文件与候选 1 目录，未投稿。
