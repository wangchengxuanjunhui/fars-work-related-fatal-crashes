# 门 B 多厂商对抗审稿记录（round-017 候选 2 · 美国工作相关致命道路交通事故 2000–2024 · 英文投稿稿 v4 复评 · Injury Prevention）

- 日期：2026-12-27
- 审稿对象：`Manuscript_en_v4_InjuryPrevention.md`（224 行，35,160 字符，35,533 字节，SHA-256 `90c310247af467971c565c775eddd6bb7f1956dfd55f0d72dbf3e7502d9f479d`）与 `Appendix_en_v4_InjuryPrevention.md`（27 行，2,959 字符，3,097 字节，SHA-256 `2954423cd6c2c381bec4d13319d0266b731e2d1d479c342db49565f96047d4c0`），审稿期间两份文件未改动。发送外部模型厂商的提示词副本仅将通讯作者邮箱替换为脱敏标记，磁盘稿件不改。
- 依据：`质量标准.md` 第八节（不少于 3 家不同厂商独立作答、指定对抗与复核角色、分歧逐条裁决）与第九节（P0 未清零不许投、修订稿复评至少 2 家且含至少 1 家新厂商）、`00_运行手册.md` 门 B 要求、`_ops/policies/multi-model-review.md`。
- 审稿轮次：英文投稿稿 v4 复评（复核 v3 已提出的 P1-a 至 P1-h 是否修复，同时独立全稿审稿，并附 Appendix Table A1 供核对）。有效作答 4 家不同厂商：DeepSeek deepseek-v4-pro 为复评加对抗角色，Moonshot Kimi-K2.6 为 v3 未用厂商的独立复核角色，inclusionAI Ling-flash-2.0 为 v3 未用厂商的独立对抗角色，智谱 glm-4-flash 为独立第四家。四家提示词角色分工不同，互不引用，未合并成一份意见。

## 一、审稿厂商与调用记录

1. 复评加对抗角色 deepseek-v4-pro（DeepSeek API，`https://api.deepseek.com/chat/completions`）：max_tokens 32,000，temperature 0.2，prompt 17,044 tokens，completion 12,277 tokens（其中 reasoning 10,598），elapsed 102.5 秒，finish stop，请求时间 2026-12-27T04:38:48。提示词 `gateB_en_v4_prompt_deepseek.txt`（57,895 字节，SHA-256 `a9c18bbf24f41f9174836d098efe1a017290f2f39eede83950ce586cd7885c98`），原始回复 `gateB_en_v4_deepseek_raw.json`（8,195 字节，SHA-256 `a552ebc5531f2604cf9b2daf8b2dc958a1e36772f87afae2e96d11239336680c`），文本转存 `gateB_en_v4_deepseek_text.txt`（7,460 字节，7,294 字符，54 行，SHA-256 `3bb197d20aa9f7ec49f934c069a36e420e50f3a59d3b74ecae3c538f274a8745`）。Verdict = Minor revision before submission。No P0 remains，P1 3 项、P2 4 项。
2. 复核角色 Kimi-K2.6（Moonshot，经 SiliconFlow `https://api.siliconflow.cn/v1/chat/completions`，`Pro/moonshotai/Kimi-K2.6`，v3 未用厂商）：max_tokens 16,000，temperature 0.2，prompt 17,080 tokens，completion 18,063 tokens（其中 reasoning 16,609），elapsed 545.1 秒，finish stop，请求时间 2026-12-27T04:38:48。提示词 `gateB_en_v4_prompt_kimi.txt`（57,812 字节，SHA-256 `15bf3dbe4c78f8198db67829a165f1c258dde6a060363ea4c557599778a034e7`），原始回复 `gateB_en_v4_kimi_raw.json`（7,219 字节，SHA-256 `8e10faffa453206a60afe1df088223f2fc47254435762171dd985e6bc9fe531a`），文本转存 `gateB_en_v4_kimi_text.txt`（6,512 字节，6,393 字符，44 行，SHA-256 `c6c4ebf2893784696464817af96ee883d080866f4dee380f422296d908a00ec0`）。Verdict = Minor revision。No P0 remains，P1 2 项、P2 2 项。
3. 独立对抗角色 Ling-flash-2.0（inclusionAI，经 SiliconFlow `https://api.siliconflow.cn/v1/chat/completions`，`inclusionAI/Ling-flash-2.0`，v3 未用厂商）：max_tokens 12,000，temperature 0.2，prompt 20,851 tokens，completion 1,951 tokens，elapsed 33.4 秒，finish stop，请求时间 2026-12-27T04:38:48。提示词 `gateB_en_v4_prompt_ling.txt`（57,430 字节，SHA-256 `a60abc89d0439e6288e72afc51b85f428712bf7442852fcd8cf4dffb6e01b689`），原始回复 `gateB_en_v4_ling_raw.json`（7,339 字节，SHA-256 `7cc3e444b65c5d574ce692946e2c005025901803bc830aaf8b7f6cb4c0a1c6c7`），文本转存 `gateB_en_v4_ling_text.txt`（6,621 字节，6,574 字符，71 行，SHA-256 `6541d1104a746f0cdd05819b716ce6782bf5748fdaa464902c43a75d66398ebd`）。Verdict = Major revision。正文先列 1 项 P0（California 2024 未知份额跳变未在 Discussion 讨论），文末又写 No P0 remains，前后自相矛盾，P1 2 项、P2 1 项，见第四节裁决。
4. 独立第四家 glm-4-flash（智谱 API，`https://open.bigmodel.cn/api/paas/v4/chat/completions`）：max_tokens 8,000，temperature 0.2，prompt 17,608 tokens，completion 832 tokens，elapsed 14.4 秒，finish stop，请求时间 2026-12-27T04:38:48。提示词 `gateB_en_v4_prompt_zhipu.txt`（57,310 字节，SHA-256 `6009ff99b7eba1b760245b0739b253bf9932e79a92377a05d504600c30482b87`），原始回复 `gateB_en_v4_zhipu_raw.json`（4,775 字节，SHA-256 `6a27ca054adc583a528cc7318a58f6c7c8369bd9734149007ea0019d92229734`），文本转存 `gateB_en_v4_zhipu_text.txt`（4,292 字节，4,292 字符，39 行，SHA-256 `c343ae889b4f18588826efed1c3b00a1d360d354942dbfa085b5c767a275c702`）。Verdict = Accept。No P0 remains，P1 2 项（可选）、P2 1 项。
- 构造与调用脚本：`_src/round017_workinj/stage3/build_gateB_en_v4_prompt.py`、`run_gateB_en_v4_all.py`、`run_gateB_en_v3_vendor.py`、`collect_gateB_en_v4_meta.py`，调用元数据汇总 `_cache/gateB_en_v4_call_meta.json`。四份提示词均含完整 v4 主稿正文、Appendix Table A1、研究摘要、期刊 scope 与投稿须知摘要、Gate 证据、v3 遗留项清单、四问要求、P0/P1/P2 分级与 Verdict 结构。API key 从 `~/.dsh/.credentials.yaml` 运行时读取，未落盘、未写入提示词或日志。
- 四家有效厂商全部 finish stop，其中 DeepSeek、Kimi、glm-4-flash 明确写明 No P0 remains，Ling 文末也写 No P0 remains。

## 二、四问回答摘要

### DeepSeek（复评加对抗角色）

1. 贡献一句话：25 年单源 FARS `WORK_INJ=1` 序列、州年编码完整性审计与外部匹配研究比较，证据支持这一描述性贡献。
2. 比最笨合理基准强多少：明显强于逐年计数表或新闻稿数字。多窗口趋势、准泊松替代、MAR 调整、上界、州年不连续检测、人员构成、道路环境比较与完整敏感性表均为增量。观测序列与全部交通死亡的比较存在，但 Methods 列出的六个窗口未全部报告（2000–2009 未报告）。
3. 结论是否超出证据：多数没有超出，静态缩放与编码依赖表述均有假设与限制限定。两处边缘为 social-structural inequalities 超出本数据可测变量，以及未知份额跳变未用州死亡证明手册确认，已写入局限。
4. 目标刊是否接受：会送审，主题契合 Injury Prevention 职业与交通伤害预防 scope，字数、摘要、Key messages、PPI、数据声明、STROBE、ORCID、Vancouver 均满足，图表在限内。

### Kimi-K2.6（v3 未用厂商复核角色）

1. 贡献一句话：25 年全国 FARS 工作相关道路交通死亡普查（24,102 人）、州年编码跳变审计、敏感性分析与外部匹配研究锚定，贡献被数据、表格与校准比值支持。
2. 比最笨合理基准强多少：远强于年度计数表，增量包括 Wilson CI、六窗口趋势（对数线性与准泊松）、MAR 调整序列、斜率差检验、1,275 个州年单元的审计、15 个预设敏感性估计与道路环境比较。
3. 结论是否超出证据：没有超出。观测下降以窗口依赖限定，2010 年后观测趋势明确标不显著，MAR 仅作敏感性，静态缩放只作量级示意，未知份额上升的竞争解释通过跳变审计与高未知州年剔除处理。
4. 目标刊是否接受：会送审，scope 与硬要求全部满足。审稿人会要求把公开仓库地址替换为录用后存放的说法，并可能追问 2025 年文件缺失原因。

### Ling-flash-2.0（v3 未用厂商独立对抗角色）

1. 贡献一句话：25 年全国 FARS 工作相关交通死亡序列、缺失与隐匿数据处理、编码不连续量化及与匹配研究比较，方法严谨，但静态缩放不能校正年度趋势。
2. 比最笨合理基准强多少：超过逐年计数表，增加 MAR 敏感性序列、上界、56 个州年跳变、外部匹配研究比较与构成和乡村高速路分析。
3. 结论是否超出证据：多数支持，但认为 2010–2024 观测 +0.711% 不显著却出现在阳性叙述中，行人趋势未强调不显著，并称 California 2023–2024 未知份额从 4.01% 跳到 76.21% 的影响未处理（此点与稿件实际内容不符，见第四节）。
4. 目标刊是否接受：契合 scope，审稿人会要求区分观测与 MAR 序列、说明 2024 年 CA 异常影响、说明斜率差比较对象并补公开仓库链接。

### glm-4-flash（独立第四家）

1. 贡献：25 年 FARS 工作相关道路交通死亡分析，覆盖趋势、编码实践与匹配研究比较，含敏感性分析，为领域内非平凡增量。
2. 比最笨合理基准强多少：包含详细统计分析、匹配研究比较与局限和含义讨论，明显强于计数表。
3. 结论是否超出证据：与证据相称，承认编码误差局限与缺少暴露分母，讨论政策含义。
4. 目标刊是否接受：契合 scope，满足格式、STROBE 与文献要求，无强制修改。

## 三、v3 门 B 遗留项复核（P1-a 至 P1-h）

| 项目 | DeepSeek | Kimi | Ling | glm-4-flash | 独立核实要点 |
|---|---|---|---|---|---|
| P1-a 比较组措辞 other fatal crashes (without a WORK_INJ=1 decedent) | FIXED | FIXED | FIXED | FIXED | Methods L73、Results L115、Discussion L129 与 Table 2 注一致，不再出现 non-work-related |
| P1-b 8 个敏感性场景与 Appendix Table A1 | FIXED | FIXED | FIXED | FIXED | Appendix 表 A1 列 15 行，含 observed 与 MAR、95% CI、p 与 Years n，Methods L75 与 Results L119 指向该表，与 `results_stage2.json` sensitivity 一致 |
| P1-c 51 个辖区定义 | FIXED | FIXED | FIXED | FIXED | Methods L71 写明 50 states and the District of Columbia (51 jurisdictions)，1,275 cells |
| P1-d Discussion 比较组份额 | FIXED | FIXED | FIXED | FIXED | Discussion L129 改为 64.62% 与 38.21% 对 41.99% 与 16.36% of other fatal crashes，与 Results 同口径 |
| P1-e MAR 假设句 | FIXED | FIXED | FIXED | FIXED | Discussion L127 写明 assumes non-informative missingness and is not an estimate of true burden，摘要仍称 sensitivity series |
| P1-f code 7 说明 | FIXED | FIXED | FIXED | FIXED | Methods L63 写明 a manual-defined redacted value，仅 Iowa 2020–2024，引 [29]，与官方手册 G-4 一致 |
| P1-g descriptive 限定 | FIXED | FIXED | FIXED | FIXED | Key messages L43 与 Discussion L131 均改为 descriptive 限定 |
| P1-h MAR 斜率差标不显著 | FIXED | FIXED | FIXED | FIXED | Results L99 与 Discussion L125 均写 p=0.076, not significant |

结论：四家均确认 P1-a 至 P1-h 全部修复，无未修复项，无新增 P0。DeepSeek、Kimi、Ling 另提出新的 P1 或 P2 事项，见下一节。

## 四、问题清单与逐条裁决

### P0

无新增 P0。DeepSeek、Kimi、glm-4-flash 三家明确写 No P0 remains。

Ling 在问题清单里列 1 项 P0（California 2024 未知份额 76.21%，占全国未知 55.7%，认为 Discussion 未讨论其是否使近年趋势失效），但同一条回复的 Verdict 又写 No P0 remains，前后矛盾。独立核实判该 P0 不成立：v4 Results L103 已写明 CA 2023–2024 从 4.01% 升至 76.21% 为最大跳变，2024 年 CA 记录 2,954 名未知死者占全国 55.7%。v4 Results L105 的 21 个不稳定州名单含 California。v4 Results L119 与 Appendix Table A1 已报告剔除 21 个不稳定州（含 CA）后的结果，observed −0.794%（p=0.007）与 +1.433%（p<0.001），MAR −0.858%（p=0.004）与 +1.470%（p<0.001）。已报告剔除 2024 年后的 observed +1.089%（p=0.032）与 MAR +1.221%（p=0.013），剔除 2020–2021 与 2024 后的 observed +1.652%（p=0.003）与 MAR +1.559%（p=0.010）。v4 Discussion L127 写明 California alone recorded 2,954 unknown decedents in 2024, over half the national total。Ling 称稿件未处理该问题与 L119、L127 及 Appendix Table A1 相矛盾，按 P2 可选表述记录，不构成 P0，不阻断投稿。

结论：P0 清零确认（4/4 家 No P0 remains，Ling 所列 P0 经核实不成立）。

### P1（逐条裁决）

1. P1-a Methods 列出六个窗口但 2000–2009 未报告（DeepSeek P1-1）。采纳。核实：v4 Methods L67 写 We report six windows (2000–2024, 2000–2019, 2010–2024, 2020–2024, 2000–2009 and 2010–2019)。Results 与 Table 2 报告 2000–2024、2000–2019、2010–2024、2020–2024，Appendix Table A1 只列 2010–2019，2000–2009 在正文、表 2 与附录均未报告。`results_stage2.json` 中该窗口数值齐全：observed −3.421%（95% CI −6.755 to 0.031，p=0.052），MAR −3.507%（−6.736 to −0.166，p=0.040），全部交通死亡 −1.781%（−3.365 to −0.171，p=0.030）。v5 在 Appendix Table A1 增补 2000–2009 的 observed 与 MAR 两行，并把 Methods 该句改为四个主窗口加附录表中的两个 10 年窗口，正文等量压缩字词守住 3,000 词上限。
2. P1-b MAR 名称与技术含义（DeepSeek P1-2）。部分采纳。核实：v4 Methods L69 已给出操作定义，把 WORK_INJ 为 0 或 1 的已分类死者中工作相关占比应用到全部死亡者，Discussion L127 写明 MAR series assumes non-informative missingness and is not an estimate of true burden。在无协变量的无条件非信息性缺失假设下，用已分类占比外推即该假设下的估计，无需条件缺失模型。v5 在 Methods 定义句补 under a non-informative missingness assumption 明确假设，保留 MAR 缩写避免全稿改名影响摘要与表格一致性。理由：方法含义已在正文与局限说明，改名会连带摘要、表 2、附表 A1 与图注十余处，收益低于一致性风险。
3. P1-c 2010–2024 斜率差检验对序列相关稳健性（DeepSeek P1-3）。采纳，v5 补附录稳健性检验。独立复核（statsmodels，`national_year_panel.csv`，对 2010–2024 池化对数计数做序列与年份交互，Newey-West HAC）：observed 对全部交通死亡的斜率差 0.01231 log units/年，HC1 SE 0.00587，p=0.036，HAC lag 1 SE 0.00540，p=0.023，lag 2 SE 0.00474，p=0.009，lag 3 SE 0.00454，p=0.007，观测序列结论不变。MAR 对全部交通死亡斜率差 0.00896，HC1 p=0.076（v4 报告的 not significant），HAC lag 1 p=0.057，lag 2 p=0.035，lag 3 p=0.028，lag 2 与 3 转 nominal 显著。n=15 下 HAC 标准误本身不稳，v5 在 Appendix 增 Table A2 列出 HC1 与 HAC lag 1 至 3 结果，并在 Limitations 写明推断基于 HC1、序列相关稳健检验下观测序列斜率差仍显著而 MAR 序列斜率差在 lag 2 以上转 nominal 显著，结论以观测序列为主。
4. P1-d Data availability 仅有录用后存放表述（Kimi P1-1，DeepSeek P2-4 同向）。采纳。下一步建公开 GitHub 仓库，上传代码、派生面板、图源与稿件后，把 v5 的 Data availability statement 改为仓库 URL 并写明实际可用内容，删除录用后存放的说法，再跑门 A 复检与匿名回读。
5. P1-e external scaling 用 exact inverse ratios 指代四位小数（Kimi P1-2，DeepSeek P2-4）。采纳。独立复算：24,102 × 4,060/3,535 = 27,681.50495 取 27,681.5，24,102 × 1,044/779 = 32,301.01155 取 32,301.0。若按四位小数直接乘：24,102 × 1.1485 = 27,681.147，24,102 × 1.3402 = 32,301.5004，与正文不一致。v5 把 Methods L77 与 Results L121 改为 exact inverse ratios from the matched studies (4,060/3,535 and 1,044/779)，保留 27,681.5 与 32,301.0 两个已核实数值，删去对 1.1485 与 1.3402 两处四位小数的 exact 称谓。
6. P1-f 摘要中 slope difference p=0.076 的比较对象（Ling P1-1）。部分采纳。核实：v4 摘要 L23 前句已写 observed change ... its slope was lower than all traffic fatalities (p=0.036)，随后 a missing-at-random sensitivity series gave +1.050% (p=0.013; slope difference p=0.076)，比较对象承接前句，上下文可读。为消除歧义，v5 在摘要 250 词上限内尝试把该处写为 slope difference vs all fatalities p=0.076，等量删词守住上限，若字数不允许则保留现有语境并在回复中说明。
7. Ling P1-2 称 Results 的 +10.01% 与 p=0.169 自相矛盾。不成立。Results L99 同一句给出 observed annual change +0.711%（95% CI −0.301 to 1.734，p=0.169），摘要 L23 与 Key messages 均写 not significant，点估计与不显著并不矛盾，不修改。

### P2（记录，不强制）

1. DeepSeek P2-5 social-structural inequalities 超出本数据所测变量，v4 已引 [26,27] 作语境，可保留，v5 视字数微调措辞。
2. DeepSeek P2-6 跳变规则 20 个百分点与 100 死亡阈值未做敏感性，已写入局限，v5 不新增阈值表。
3. DeepSeek P2-7 题名 comparison with matched studies 实为已发表匹配计数比较，记录不改。
4. Kimi P2-1 Discussion 比较组可补 (without a WORK_INJ=1 decedent)，v5 采纳，简短补语保持口径一致。
5. Kimi P2-2 manual-defined 改 manually defined，v5 采纳。
6. Ling P2 Table 1 未列 MAR 年变化，Table 2 已列趋势，不采纳。
7. glm-4-flash 的 P1 两项与 P2 一项（匹配研究偏倚讨论、不同道路使用者含义、按行业或职业细分）为可选建议，受 3,000 词上限与 FARS 无行业字段限制，记录不强制。

## 五、汇总裁决与下一步

1. 有效厂商 4 家（DeepSeek、Moonshot Kimi、inclusionAI Ling、智谱），其中 v3 未用厂商 2 家（Kimi、Ling），超过复评至少 2 家且含至少 1 家新厂商的门槛。
2. P0 清零：4/4 家明确 No P0 remains，Ling 自列 P0 经独立核实不成立（California 已在 21 个不稳定州名单与剔除敏感性分析中处理），P0 清零确认。
3. Verdict 裁决：DeepSeek Minor revision、Kimi Minor revision、Ling Major revision、glm-4-flash Accept。取最严原则记为 Major revision 级别的表述待修，无 P0 阻断。P1 六项（含 DeepSeek P1-1、P1-2、P1-3，Kimi P1-1、P1-2，Ling P1-1）逐条裁决并转入 v5 修订计划，其中 P1-a、P1-c、P1-d、P1-e 为必改，P1-b、P1-f 为部分采纳并记录理由，不改主结论与已核实数字。
4. 下一步：写 `Manuscript_en_v5_InjuryPrevention.md` 与 `Appendix_en_v5_InjuryPrevention.md` 落实上述裁决，同步 STROBE v5、Numbers_traceability §17、verify_numbers_en_v5 与图件核验，建公开 GitHub 仓库并回填 Data availability URL，重做门 A 逐页校样，再以至少 2 家不同厂商（含至少 1 家 v4 未用厂商）确认无新增 P0，随后门 C 机械检查、writing-gate、匿名回读与移交 A 车道投稿。
5. 本轮未改稿件正文、Appendix、图件、源数据、阶段 1 与阶段 2 文件、A 车道目录、共享台账、锁、看板、PROGRESS.md、PENDING.md，未投稿，B 车道任务池 B-07 仍为 [ ]。
