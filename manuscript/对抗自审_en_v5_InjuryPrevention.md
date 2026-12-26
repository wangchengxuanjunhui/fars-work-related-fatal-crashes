# 门 B 多厂商对抗审稿记录（round-017 候选 2 · 美国工作相关致命道路交通事故 2000–2024 · 英文投稿稿 v7 复评 · Injury Prevention）

- 日期：2026-12-27
- 审稿对象：`Manuscript_en_v7_InjuryPrevention.md`（224 行，35,347 字符，35,736 字节，SHA-256 `87462fe9dedbaf381c15a9d6f0040b3dbe8741a9be1d10435edb11185944c96e`）与 `Appendix_en_v7_InjuryPrevention.md`（44 行，4,784 字符，4,961 字节，SHA-256 `ae5c0b4cf34b5c6ca88467a4ec8465bb94c5152fdd638a7e01edaa36bd744137`），审稿期间两份文件未改动。发送外部模型厂商的提示词副本仅将通讯作者邮箱替换为脱敏标记，磁盘稿件不改。
- 依据：`质量标准.md` 第八节（不少于 3 家不同厂商独立作答、指定对抗与复核角色、分歧逐条裁决）与第九节（P0 未清零不许投、修订稿复评至少 2 家且含至少 1 家新厂商）、`00_运行手册.md` 门 B 要求、`_ops/policies/multi-model-review.md`。
- 审稿轮次：英文投稿稿 v7 复评（门 B v5 轮次），复核 v4 门 B 提出的 P1-a 至 P1-f、已采纳 P2 与 v6/v7 更正，同时独立全稿审稿，并附 Appendix Tables A1 and A2 供核对。有效作答 4 家不同厂商：DeepSeek deepseek-v4-pro 为复评加对抗角色，ByteDance Seed-OSS-36B-Instruct 为 v4 未用厂商的独立复核角色，inclusionAI Ling-flash-2.0 为独立对抗角色，智谱 glm-4-flash 为独立第四家。四家提示词角色分工不同，互不引用，未合并成一份意见。

## 一、审稿厂商与调用记录

1. 复评加对抗角色 deepseek-v4-pro（DeepSeek API，`https://api.deepseek.com/chat/completions`）：max_tokens 32,000，temperature 0.2，prompt 18,209 tokens，completion 13,300 tokens（其中 reasoning 11,240），elapsed 105.3 秒，finish stop，请求时间 2026-12-27T05:10:37。提示词 `gateB_en_v5_prompt_deepseek.txt`（61,528 字节，SHA-256 `0c9f370f2cb97ee3ac8449475eb7d19f4ddd6d9fb11e98d97cb054f7fee823b2`），原始回复 `gateB_en_v5_deepseek_raw.json`（9,427 字节，SHA-256 `7375d029ea1d39f3263186a3ca186e2bce804b21e29689f221ee0d428f67a9a9`），文本转存 `gateB_en_v5_deepseek_text.txt`（8,694 字节，8,563 字符，52 行，SHA-256 `2b4d6f4955888de7f116a9bcc894e2ddc7e3aad98061cc384c6860625120241c`）。Verdict = Minor revision before submission。No P0 remains，P1 2 项、P2 3 项。
2. 独立复核角色 Seed-OSS-36B-Instruct（ByteDance Seed，经 SiliconFlow `https://api.siliconflow.cn/v1/chat/completions`，`ByteDance-Seed/Seed-OSS-36B-Instruct`，v4 未用厂商）：max_tokens 12,000，temperature 0.2，prompt 22,507 tokens，completion 2,356 tokens（其中 reasoning 910），elapsed 58.7 秒，finish stop，请求时间 2026-12-27T05:10:37。提示词 `gateB_en_v5_prompt_seed.txt`（61,550 字节，SHA-256 `9a6da46515c273184ba238ed3e467e6e164a8d20c9574656d9399979113fc86a`），原始回复 `gateB_en_v5_seed_raw.json`（6,570 字节，SHA-256 `200df4289d945fa5a4dd7b1242311b69742fa283301885eab79922d5fa9caa28`），文本转存 `gateB_en_v5_seed_text.txt`（5,803 字节，5,771 字符，58 行，SHA-256 `f5072cc7c94522cd00b0a15d3a0c9e9bf6918ba6fb937a17c75b04af21463d38`）。Verdict = Accept。No P0 remains，无 P1，P2 3 项。
3. 独立对抗角色 Ling-flash-2.0（inclusionAI，经 SiliconFlow `https://api.siliconflow.cn/v1/chat/completions`，`inclusionAI/Ling-flash-2.0`）：max_tokens 12,000，temperature 0.2，prompt 22,223 tokens，completion 1,921 tokens，elapsed 33.1 秒，finish stop，请求时间 2026-12-27T05:10:37。提示词 `gateB_en_v5_prompt_ling.txt`（61,054 字节，SHA-256 `172cf0be255c77b29aa2947cb5c30518082400c9e3588e8d300b68f4ed04f487`），原始回复 `gateB_en_v5_ling_raw.json`（7,563 字节，SHA-256 `4ed1179dd40ab6bbb46dfc94c15e3f23ae00916bdf760214ca0d687332c37f03`），文本转存 `gateB_en_v5_ling_text.txt`（6,892 字节，6,848 字符，34 行，SHA-256 `6b6c4843daad16aa2c0fc0c279b2d376c3cc48fabb03174b06c9fbdd75950f85`）。Verdict = Major revision。正文列 1 项 P0，文末写 No P0 remains after correcting the above，P1 3 项、P2 2 项，见第四节裁决。
4. 独立第四家 glm-4-flash（智谱 API，`https://open.bigmodel.cn/api/paas/v4/chat/completions`）：max_tokens 8,000，temperature 0.2，prompt 18,845 tokens，completion 629 tokens，elapsed 12.6 秒，finish stop，请求时间 2026-12-27T05:10:37。提示词 `gateB_en_v5_prompt_zhipu.txt`（60,897 字节，SHA-256 `b62768e32ca7279dcc52450ec3a887dd515b14b3bac72de311353de6b94d74ba`），原始回复 `gateB_en_v5_zhipu_raw.json`（3,573 字节，SHA-256 `5fe6266f9388f37600567d1c4d22449be5b4ca2eee0a6b9796a8d1a0a2c34432`），文本转存 `gateB_en_v5_zhipu_text.txt`（3,104 字节，3,104 字符，31 行，SHA-256 `f90a5ad965768194cf1cc1d94164e7aa6a4aa3cc2d157a29cfff2010013be200`）。Verdict = Accept。No P0 remains，无强制修改。
- 构造与调用脚本：`_src/round017_workinj/stage3/build_gateB_en_v5_prompt.py`、`run_gateB_en_v5_all.py`、`run_gateB_en_v3_vendor.py`、`collect_gateB_en_v5_meta.py`，调用元数据汇总 `_cache/gateB_en_v5_call_meta.json`。四份提示词均含完整 v7 主稿正文、Appendix Tables A1 and A2、研究摘要、期刊 scope 与投稿须知摘要、Gate 证据、v4 遗留项清单、四问要求、P0/P1/P2 分级与 Verdict 结构。API key 从 `~/.dsh/.credentials.yaml` 运行时读取，未落盘、未写入提示词或日志。
- 四家有效厂商全部 finish stop。四家均明确写出 No P0 remains。Seed 为 v4 未用厂商，满足复评至少 2 家且含至少 1 家新厂商的要求。

## 二、四问回答摘要

### DeepSeek（复评加对抗角色）

1. 贡献一句话：25 年单源 FARS `WORK_INJ=1` 描述性序列，含趋势估计、编码完整性审计、构成、道路环境比较、敏感性检验与外部匹配研究校准，证据支持这一贡献，计数、算术、趋势方向、敏感性表与 Cramér V 一致，局限反复说明 `WORK_INJ` 不是真实负担测量。
2. 比最笨合理基准强多少：明显强于逐年 FARS `WORK_INJ=1` 计数表，增加对数线性与准泊松趋势、MAR 敏感性序列、上界、州年未知份额断点检测、人员构成、2015–2024 道路环境比较、8 个预设敏感性场景与 HAC 稳健斜率差推断。主分析含与全部交通死亡的适当比较，2010–2024 斜率差是核心推断主张。
3. 结论是否超出证据：多数没有超出，方向依赖州年编码实践、MAR 非真实负担、上界仅敏感性边界、27,700–32,300 为恒定捕获下的静态量级均写清楚。最强者措辞是大型未知份额跳变 are not plausibly real mortality changes，在未核对州死亡证明手册时属合理推断但未实证，竞争者解释作为局限处理。
4. 目标刊是否接受：会送审，主题契合职业伤害预防、交通伤害监测、编码完整性与政策监测 scope，字数、摘要、Key messages、PPI、数据声明、ORCID、用词、Vancouver 文献与图表数量均满足。审稿人可能要求最终 v7 仓库文件、澄清 FARS 辖区纳入与主趋势的 HAC 稳健性。

### Seed-OSS-36B-Instruct（v4 未用厂商复核角色）

1. 贡献一句话：25 年单源 FARS 工作相关交通死亡序列，记录总体下降、州年编码不连续与匹配 CFOI 研究的外部一致性，数据验证、趋势、16 行敏感性表与州级审计支持。
2. 比最笨合理基准强多少：远强于计数表，增加趋势推断、测量验证（MAR 调整、未知与隐匿审计）、构成分析、道路环境比较与外部校准，含与全部交通死亡的比较。
3. 结论是否超出证据：大体审慎，编码不连续以报告实践而非真实死亡解释，并有剔除不稳定州与高未知州年的敏感性。静态缩放写为 order of magnitude 且明确 illustrative，非负担估计。
4. 目标刊是否接受：契合 scope，字数 2,997、摘要 250、Key messages 三标题、PPI、Data availability、STROBE、ORCID、无正文误用 accident、Vancouver 29 条含 13 条 Injury Prevention 均满足，2 表 2 图加 2 个补充表在限内。审稿人可能要求更新仓库至 v7、略展开 code 7 说明、再强调上界非效度主张。

### Ling-flash-2.0（独立对抗角色）

1. 贡献一句话：25 年 FARS 描述性序列、州年未知编码差异与匹配研究外部比较，但认为缺少因果推断，可靠性受缺失与编码不一致影响。
2. 比最笨合理基准强多少：超过简单年度计数表，含趋势建模、缺失处理与匹配研究比较，但认为主分析缺 transparent benchmark，外部比较用非年度匹配数据不能验证趋势，静态缩放作为 order of magnitude 弱。
3. 结论是否超出证据：认为 2010 后无显著趋势的结论偏强，称 MAR 调整与州剔除后方向翻转，称行人趋势 +1.380%/yr p=0.164 未标不显著，政策监测建议缺证据，未知份额未量化负担不确定性。
4. 目标刊是否接受：契合 scope，称字数、摘要、关键词、图表与文献数量满足，但要求说明 2025 年缺失影响、区分 observed 与 MAR、核对 56/57 跳变、删除 Introduction 里的 accident。

### glm-4-flash（独立第四家）

1. 贡献：25 年 FARS 工作相关道路交通死亡综合分析，长期视角与统计分析、匹配研究比较构成真实且非平凡的增量。
2. 比最笨合理基准强多少：明显强于年度计数表，含综合趋势、编码完整性与匹配研究比较，主分析有 MAR 调整与敏感性分析。
3. 结论是否超出证据：与证据相称，承认编码误差与缺分母，讨论编码解释与匹配研究比较局限。
4. 目标刊是否接受：契合 scope，满足格式与投稿要求，审稿人可能要求进一步解释 MAR 序列与匹配研究比较局限。

## 三、v4 门 B 遗留项与 v6/v7 更正复核

| 项目 | DeepSeek | Seed | Ling | glm-4-flash | 独立核实要点 |
|---|---|---|---|---|---|
| P1-a 全部预设窗口报告，含 2000–2009 | FIXED | FIXED | FIXED | FIXED | Methods 写明四个主窗口加 Appendix Table A1 的 2000–2009 与 2010–2019，Results 报告 2000–2009 observed −3.421% 与 MAR −3.507%，Appendix Table A1 含 16 行 |
| P1-b MAR 名称与假设 | FIXED | FIXED | FIXED | FIXED | Methods 写 under a non-informative missingness assumption，Discussion 写 assumes non-informative missingness and is not an estimate of true burden |
| P1-c 斜率差序列相关稳健性 | FIXED | FIXED | FIXED | FIXED | Appendix Table A2 列 2010–2024 HC1 与 Newey–West HAC lag 1–3 共 8 行，observed p=0.036、0.023、0.009、0.007，MAR p=0.076、0.057、0.035、0.028，Limitations 说明 observed 在 lag 1–3 仍显著、MAR 在 lag 2–3 转名义显著 |
| P1-d Data availability | FIXED（仓库待更新至 v7） | FIXED | FIXED | FIXED | v7 不再写录用后存放，明确分析计划、派生面板、分析代码与结果文件在公开 GitHub URL 开放。仓库现有 v5 包 85 个文件且匿名回读 85/85 一致，尚待更新至 v7 并做最终匿名回读 |
| P1-e exact inverse ratios | FIXED | FIXED | FIXED | FIXED | Methods 与 Results 用 exact inverse ratios（4,060/3,535 与 1,044/779），不再把 1.1485 与 1.3402 四位小数称为 exact，保留 27,681.5 与 32,301.0 |
| P1-f 摘要 slope difference 比较对象 | FIXED | FIXED | FIXED | FIXED | Abstract 明确写 slope difference vs all traffic fatalities p=0.076 |
| 已采纳 P2：比较组措辞与 manually defined | FIXED | FIXED | FIXED | FIXED | Discussion 写 other fatal crashes without a WORK_INJ=1 decedent，Methods 写 code 7 is a manually defined redacted value |
| v6/v7 更正：首页补充表计数与 Appendix 反引号 | FIXED | FIXED | FIXED | FIXED | 首页写 2 supplementary tables (Appendix Tables A1 and A2)，Appendix 首段无 Markdown 反引号且指向 `Manuscript_en_v7_InjuryPrevention.md` |

结论：四家均确认 v4 的 P1-a 至 P1-f、已采纳 P2 与 v6/v7 更正全部修复，无未修复项。Seed 与 glm-4-flash 未另行提出 P1。Ling 另提 3 项 P1，DeepSeek 另提 2 项 P1，逐条裁决见下一节。

## 四、问题清单与逐条裁决

### P0

四家均在回复中明确写 No P0 remains。Ling 在问题清单列 1 项 P0，称摘要 8.49% 与 Table 1 的 2024 年 14.42% 矛盾，判数据完整性违规，同时在 Verdict 又写 No P0 remains after correcting the above。独立核实判该 P0 不成立：8.49% =（80,259 + 1,770）/ 965,736 = 8.4939%，为 25 年全部死亡者中未知加隐匿编码的累计份额。14.42% =（5,304 + 356）/ 39,254 = 14.4189%，为 2024 年单年未知加隐匿编码份额。摘要、Results 与 Table 1 均按年份和累计口径分别报告，两者不矛盾，Table 1 的 2024 行在 Share of all fatalities 与 Unknown or redacted 两列分别列 2.18 与 14.42，数值正确。

结论：P0 清零确认（4/4 家明确 No P0 remains，Ling 所列 P0 经独立核实不成立）。

### P1（逐条裁决）

1. DeepSeek P1-1：FARS 辖区分母与 Puerto Rico。不成立。独立读取 2000–2024 全部 25 个原始 `FARS*NationalCSV.zip` 的 accident 与 person 表 STATE 字段，两个表均只出现 50 州加哥伦比亚特区的 51 个代码，没有任何 STATE=72（Puerto Rico）行，`check_pr_jurisdiction.py` 输出 PR(72) rows 为空。`build_meta.json` 的 state_universe 为 51 个值，state_year_panel 为 1,275 行，state_panel_fatalities_sum 为 965,736，等于全国死亡总数。FIPS 映射表里保留 72 只是字典覆盖范围，不表示数据含 PR。Methods 写 50 states and the District of Columbia (51 jurisdictions) 与数据一致，无需改为 52 或 1,300 格。可选改进仅是在 Methods 加一句这些全国文件仅含 51 个辖区，非强制。
2. DeepSeek P1-2：公开仓库仍是 v5 包，Table 1 注写全 25 年序列可向通讯作者索取。采纳为提交前操作项，不判为稿件科学缺陷。仓库在 Gate B 前已建并匿名回读 85/85 一致，Data availability 的 URL 真实可访问，但仓库内容需在投稿前更新到 v7 全套文件并做最终匿名回读。全 25 年派生序列已在仓库 data 目录的 `national_year_panel.csv` 与 `state_year_panel.csv`，更新 v7 时一并保留。Table 1 注的可向通讯作者索取表述与仓库开放不冲突，但弱于 Data availability。该句改动会引出 v8 与门 A、数字对账、STROBE 重跑，本轮不改稿件，记为最终校样待办，由 B 车道提交前统一或由 A 车道在投稿前确认。
3. Ling P1-1：称 56/21 与 57/22 不一致且未解释。不成立。Results L105 已写明 Under the jump rule, 56 state-years in 21 states had an adjacent-year change of at least 20 percentage points, and including redacted codes gave 57 state-years in 22 states, adding Iowa，两个口径均有标签与差异原因，不修改。
4. Ling P1-2：称外部比较分母未在正文核实，缺 1,044 与 4,060 来源。不成立。Results 写明 In 2010, 953 of 1,044 CFOI highway transportation cases matched to FARS 与 FARS recorded 779 work-related deaths，2011–2014 写明 3,535 FARS deaths against 4,060 matched workers、3,368 crashes against 3,822 matched crashes，References [6,7] 给出 Byler 2016 与 Rodríguez-Acosta 2025，分母与算术均可核对，不修改。
5. Ling P1-3：称结论暗示 2010 后趋势稳定且行人趋势未标不显著。不成立。Abstract、Results 与 Discussion 均写 observed 2010–2024 change not significant，并同时报告 MAR +1.050% p=0.013 与 observed 斜率差 p=0.036、MAR 斜率差 p=0.076 not significant。Results 对行人趋势明确写 neither significant。Ling 同时称 MAR 与州剔除后方向翻转，与 Appendix Table A1 矛盾，剔除 21 个不稳定州后 observed 与 MAR 在 2010–2024 仍为正且 p<0.001，仅剔除高未知州年后不显著。不修改。
6. Ling 其余两项 P2：Table 1 列标签误读与 Introduction 用 accident。核查后均不成立或为非问题。Table 1 的 2024 行分列报告 work-related share 2.18% 与 unknown or redacted 14.42%，标签正确。正文 accident 检索只命中参考文献 [15] 的正式题名及其两次出现，属期刊允许的正式题名例外，正文无 accident，不修改。

### P2（记录，不强制）

1. DeepSeek P2-1：主单序列趋势可补 HAC 或自举，或说明主估计量选择。记录，不改稿。Methods 已明确 slope differences 同时用 HC1 与 Newey–West lag 1–3，主趋势按预设用 HC1 与准泊松 Pearson 离散调整，审稿人若追问可在 A 车道返修时补做，不改本轮主分析。
2. DeepSeek P2-2：摘要 static scaling 可加 illustrative 或 static。记录，不改稿。摘要已写 constant-capture scaling，Methods 与 Results 明确 static order-of-magnitude illustration，非年度校正。
3. DeepSeek P2-3：Discussion 的 not plausibly real mortality changes 可改为更缓和措辞。记录，不改稿。Limitations 已说明未向州死亡证明手册或 FARS 编码档案确认，解释为报告实践而非真实负担变化。
4. Seed P2：code 7 说明可再展开，仓库需更新至 v7，上界可再强调为敏感性。记录。code 7 已引 [29]，上界在 Methods、Results 与 Table 1 注均标 sensitivity only，仓库更新纳入下一行动作。
5. Ling P2：仓库 README 需确认文件版本，Table 1 标签误读。记录。README 在 v5 包内，更新 v7 时同步 README 与文件清单。

## 五、汇总裁决与下一步

1. 有效厂商 4 家（DeepSeek、ByteDance Seed、inclusionAI、智谱），其中 v4 未用厂商 1 家（ByteDance Seed），达到修订稿复评至少 2 家且含至少 1 家新厂商的门槛。全部 finish stop，未合并意见。
2. P0 清零：4/4 家明确 No P0 remains，Ling 自列 P0 经独立核实不成立，P0 清零确认。
3. Verdict 记录：DeepSeek Minor revision、Seed Accept、Ling Major revision、glm-4-flash Accept。逐条裁决后，DeepSeek 两项 P1 中一项不成立、一项为提交前仓库操作与最终校样待办，Ling 三项 P1 与 Ling 自列 P0 均不成立，无经核实的 P0 或需改稿 P1，Gate B v5 复评通过。
4. 下一步：跑门 C 机械检查与 writing-gate，更新公开仓库至 v7（含 README、全 25 年序列、门禁记录）并做最终匿名回读，处理 Table 1 注与 Data availability 的文字一致性，完成最终 BMJ 格式复核后移交 A 车道投稿。未投稿。
5. 本轮未改稿件正文、Appendix、STROBE v7、Numbers_traceability、图件、源数据、阶段 1 与阶段 2 文件、A 车道目录、共享台账、锁、看板、PROGRESS.md、PENDING.md，未投稿，B 车道任务池 B-07 仍为 [ ]。
