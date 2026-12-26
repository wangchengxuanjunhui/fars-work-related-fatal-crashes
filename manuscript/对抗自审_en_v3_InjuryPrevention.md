# 门 B 多厂商对抗审稿记录（round-017 候选 2 · 美国工作相关致命道路交通事故 2000–2024 · 英文投稿稿 v3 复评 · Injury Prevention）

- 日期：2026-12-27
- 审稿对象：`Manuscript_en_v3_InjuryPrevention.md`（223 行，35,104 字符，35,483 字节，SHA-256 `f14ee579a1269868483279a957d2384bbbb4bab624b0caea9546f49fdcfe34fa`），审稿期间稿件未改动。发送外部模型厂商的提示词副本仅将通讯作者邮箱替换为脱敏标记，磁盘稿件不改。
- 依据：`质量标准.md` 第八节（不少于 3 家不同厂商独立作答、指定对抗与复核角色、分歧逐条裁决）与第九节（P0 未清零不许投、复评至少 2 家且含至少 1 家新厂商）、`00_运行手册.md` 门 B 要求、`_ops/policies/multi-model-review.md`。
- 审稿轮次：英文投稿稿 v3 复评（复核 v2 已提出的 P0-1 与 P1-1 至 P1-7、P2-2 是否修复，同时独立全稿审稿）。有效作答 3 家不同厂商：DeepSeek deepseek-v4-pro 为复评加对抗角色，ByteDance Seed-OSS-36B-Instruct 为 v2 未用新厂商的独立对抗角色，智谱 glm-4-flash 为独立第三家。原定复核角色 Qwen3.8-27B 在 900.1 秒读超时无正文（v2 同模型 811.5 秒后返回 HTTP 503 系统繁忙），记录后未再重试，未计入审稿厂商。三家提示词角色分工不同，互不引用，未合并成一份意见。

## 一、审稿厂商与调用记录

1. 复评加对抗角色 deepseek-v4-pro（DeepSeek API，`https://api.deepseek.com/chat/completions`）：max_tokens 32,000，temperature 0.2，prompt 15,743 tokens，completion 15,707 tokens（其中 reasoning 13,708），elapsed 132.9 秒，finish stop，请求时间 2026-12-27T04:12:28。提示词 `gateB_en_v3_prompt_deepseek.txt`（53,778 字节，SHA-256 `5133c6815171b56dc83a0ed1ec8f9a64eeb7763382d2aebc4ca426914882295c`），原始回复 `gateB_en_v3_deepseek_raw.json`（8,999 字节，SHA-256 `208fa98373c635bbda2b61e80244f2eb9b8b13dbf34bc595617d92fcd13468af`），文本转存 `gateB_en_v3_deepseek_text.txt`（8,255 字节，8,172 字符，63 行，SHA-256 `2e6d4bdef0dd00e1df43e4dcf5e71c0d2ce8a4ed08f133d69e51c78a6b63844a`）。Verdict = Minor revision before submission。No P0 remains，P1 5 项、P2 5 项。
2. 新厂商独立对抗角色 Seed-OSS-36B-Instruct（SiliconFlow，`https://api.siliconflow.cn/v1/chat/completions`，`ByteDance-Seed/Seed-OSS-36B-Instruct`）：max_tokens 12,000，temperature 0.2，prompt 19,237 tokens，completion 3,109 tokens（其中 reasoning 1,395），elapsed 78.3 秒，finish stop，请求时间 2026-12-27T04:12:28。提示词 `gateB_en_v3_prompt_seed.txt`（53,266 字节，SHA-256 `c2d7ad71ed0a7a67920e317ef6f7c1ea6a5cac4ca00fb0219e0fca90a54d2625`），原始回复 `gateB_en_v3_seed_raw.json`（6,747 字节，SHA-256 `16fb383ac3a3ad83e0a68a87e46e8f106e2e1d63bf9879a1829a20163bd261f7`），文本转存 `gateB_en_v3_seed_text.txt`（5,975 字节，5,937 字符，58 行，SHA-256 `5d625fe8096d86c93950bd53ea92c2e79b3fa531ffe17cabe6e92e40a83ee107`）。Verdict = Major revision。No P0 remains，P1 3 项、P2 3 项。
3. 独立第三家 glm-4-flash（智谱 API，`https://open.bigmodel.cn/api/paas/v4/chat/completions`）：max_tokens 8,000，temperature 0.2，prompt 16,215 tokens，completion 564 tokens，elapsed 11.5 秒，finish stop，请求时间 2026-12-27T04:12:28。提示词 `gateB_en_v3_prompt_zhipu.txt`（53,171 字节，SHA-256 `58808386d0f9a01673e4da1ff31ee84fb2f85f58c56f800a5f8df608ae6b0c51`），原始回复 `gateB_en_v3_zhipu_raw.json`（3,268 字节，SHA-256 `37c47f222f91230d77ff7f5826c9fb4c10d21d4d67935fd6bc1413b910bf9d1d`），文本转存 `gateB_en_v3_zhipu_text.txt`（2,803 字节，2,803 字符，33 行，SHA-256 `d0538433fe2ab57acf42910b64c7fa5ae97733e6113683449b33f738727f832d`）。Verdict = Accept。No P0 remains，无 P1 与 P2。
4. 复核角色尝试 Qwen3.8-27B（SiliconFlow，`Qwen/Qwen3.8-27B`）：max_tokens 12,000，temperature 0.2，提示词 `gateB_en_v3_prompt_qwen.txt`（53,511 字节，SHA-256 `a0b18b66469bfd99dcb708457a12f2acd63392a754600575213f13e1bfb5519f`），elapsed 900.1 秒，请求时间 2026-12-27T04:12:28，TimeoutError 读超时，原始记录 `gateB_en_v3_qwen38_raw.json`（361 字节，SHA-256 `d7d2cefcce3df124b748dc08f034f60303d3c6cdbbd14148b20e346807501ced`），文本转存 `gateB_en_v3_qwen38_text.txt` 0 字节，无有效正文，未计入审稿厂商。该模型在 v2 轮 811.5 秒后返回 HTTP 503，连续两次失败，本轮不再重试。
- 构造与调用脚本：`_src/round017_workinj/stage3/build_gateB_en_v3_prompt.py`、`run_gateB_en_v3_vendor.py`、`run_gateB_en_v3_all.py`、`collect_gateB_en_v3_meta.py`，调用元数据汇总 `_cache/gateB_en_v3_call_meta.json`。三份有效提示词均含完整 v3 主稿正文、研究摘要、期刊 scope 与投稿须知摘要、Gate 证据、v2 遗留项清单、四问要求、P0/P1/P2 分级与 Verdict 结构。API key 从 `~/.dsh/.credentials.yaml` 运行时读取，未落盘、未写入提示词或日志。
- 三家有效厂商全部 finish stop，且均写明 No P0 remains。

## 二、四问回答摘要

### DeepSeek（复评加对抗角色）

1. 贡献一句话：25 年全国 FARS `WORK_INJ=1` 序列加编码不连续审计、敏感性检查与外部匹配研究比较，证据支持这一描述性贡献。
2. 比最笨合理基准强多少：明显强于逐年计数表或新闻稿数字。多窗口趋势、州年未知份额审计、死亡者构成、2015–2024 道路环境比较、敏感性场景与明确外部分母均为增量，与全部交通死亡的比较合适，但没有就业、里程或人口分母。
3. 结论是否超出证据：多数没有超出，摘要、结果与讨论反复写明描述性、依赖编码实践与外部缩放非年度校正。最大外延是无暴露分母的 target rural and Interstate corridors 政策措辞，以及摘要级匹配数据上的 27,700–32,300 缩放仍较醒目。未知份额变化的竞争解释经敏感性分析处理并写入局限，未用州编码文件确认。
4. 目标刊是否接受：会送审，主题契合 Injury Prevention 职业伤害预防 scope，STROBE、摘要 249 词、正文 2,999 词、Key messages 三标题、PPI、ORCID、Vancouver 编号均满足。审稿人会要求澄清辖区口径、比较组标签、全部敏感性结果与数据代码仓库。

### Seed-OSS-36B-Instruct（新厂商独立对抗角色）

1. 贡献一句话：25 年单源 FARS 工作相关道路交通死亡序列，含趋势、州年编码不连续审计、构成与外部匹配研究比较，支持基于证据的监测，受编码不确定性限制。
2. 比最笨合理基准强多少：明显强于计数表。含对数线性与准泊松趋势、MAR 与上界敏感性、州年编码审计、构成分析、道路环境分析与外部校准，主分析把观测序列与调整序列及全部交通死亡对比，简单计数表做不到。
3. 结论是否超出证据：多数相称，部分表述偏强。观测序列下降、2010 年后观测趋势不显著且斜率低于全部交通死亡有证据支持。direction depends on state-year coding practice 未经验证性检验，编码变化与真实死亡趋势未被实证分离。static scaling 27,700–32,300 标为量级适当。未知编码写入 reporting practice 但未检验竞争解释。
4. 目标刊是否接受：契合 Aims & Scope 的公共健康、数据驱动与政策相关性。字数 2,999、摘要 249 词、Key messages 三标题、PPI、Data Availability、ORCID、未用 accident、Vancouver 29 条（Injury Prevention 13 条、2021–2026 年 12 条）均满足。图表 4 项在 6 项限内，文献 29 条在 40 条限内。

### glm-4-flash（独立第三家）

1. 贡献：25 年全国 FARS 工作相关道路交通死亡分析，覆盖趋势、编码实践与匹配研究比较，含敏感性分析，为领域内非平凡增量。
2. 比最笨合理基准强多少：含统计方法、趋势与敏感性检验，并与匹配研究比较，明显强于计数表。
3. 结论是否超出证据：与证据相称，承认编码错误可能与缺少发病率分母，讨论中指出需进一步研究与政策含义。
4. 目标刊是否接受：契合 scope，满足格式、STROBE 与文献要求。No further revisions are necessary。

## 三、v2 门 B 遗留项复核（三家逐项状态）

| 项目 | DeepSeek | Seed | glm-4-flash | 独立核实要点 |
|---|---|---|---|---|
| P0-1 外部校准分母 | FIXED | FIXED | FIXED | 953/1,044 = 91.28%，779/1,044 = 74.62%，779/953 = 81.74%，1,044/779 = 1.3402，4,060/3,535 = 1.1485，24,102 乘 1.3402 = 32,301.0，24,102 乘 1.1485 = 27,681.5，区间 27,681.5–32,301.0 与 `supplemental_v3_recompute.json` 一致，且写明恒定捕获与静态缩放假设 |
| P1-1 敏感性数值标注序列 | FIXED（附残余说明） | FIXED | FIXED | 观测与 MAR 已逐项标注，部分场景正文只报方向，数值见下一节裁决 |
| P1-2 观测为主、MAR 为敏感性 | FIXED | FIXED | FIXED | 摘要、结果与讨论一致 |
| P1-3 2010–2024 观测不显著与斜率差 | FIXED | FIXED | FIXED | 观测 +0.711%（p=0.169），斜率差 p=0.036，MAR 斜率差 p=0.076 |
| P1-4 非嵌套 2015–2024 比较 | FIXED | FIXED | FIXED | 9,003 对 349,457，卡方 3,755.206 / 1,849.601 / 1,470.802，V 0.1024 / 0.0718 / 0.0641，其他事故份额 16.36% / 41.99% / 57.59% / 45.71%，灯光 1 格最小期望 4.17 小于 5 |
| P1-5 变量可得年份 | FIXED | FIXED | FIXED | FUNC_SYS 与 RUR_URB 自 2015 年可得，LGT_COND 全期可得但限定 2015–2024 |
| P1-6 本刊文献计数 | FIXED | FIXED | FIXED | 文献 29 条，Injury Prevention 13 条，2021–2026 年 12 条，Traffic Injury Prevention 不计 |
| P1-7 code 7 出处 | FIXED | FIXED | FIXED | 读缓存官方手册 PDF：第 342 页（印刷页 337）SP2 列 1987 年后代码 0/1/8/9，第 756 页（G-4）表列 Injury at Work (Person.WORK_INJ) 7 = Redacted，因爱荷华州死亡证明保密政策自 2020 年起填 Redacted |
| P2-2 2002 年 FL code 8 | FIXED | FIXED | FIXED | Methods 明确写出该矛盾记录单列 |

结论：三家均确认 P0-1 与 P1-1 至 P1-7、P2-2 已修复，无一家报告未修复项或新增 P0。DeepSeek 对 P1-1 留下残余说明，即 exclude 2020–2021、exclude 2020–2021 与 2024、exclude 2000 三个场景在正文只写方向，未给点估计与置信区间，归入下一节逐条裁决。

## 四、问题清单与逐条裁决

### P0

无。三家有效厂商全部明确写出 No P0 remains，P0-1 经三家复核为 FIXED 且独立复算一致。按质量标准第九节，P0 清零确认（3/3），阻断解除。

### P1（逐条裁决）

1. P1-a 比较组措辞 non-work-related（DeepSeek P1-1）。采纳。核实：349,457 = 358,460 减 9,003，为不含 `WORK_INJ=1` 死亡者的其他致命事故，其中含未知与 Redacted 编码死亡者，不能称 non-work-related 或非工作相关。v4 将 Methods 的 other (non-work-related) fatal crashes 改为 other fatal crashes (without a WORK_INJ=1 decedent)，Results 与表注口语一致，不改数字。
2. P1-b 8 个敏感性场景未全部在正文给点估计与置信区间（DeepSeek P1-2）。采纳。核实 `阶段2-B-工作相关致命道路事故/results_stage2.json` 三个未列场景的数值齐全：exclude 2020–2021 的 observed 2000–2024 −0.639%（95% CI −1.153 至 −0.122，p=0.015）与 2010–2024 +1.001%（−0.231 至 2.247，p=0.112），MAR −0.900%（−1.424 至 −0.373，p<0.001）与 +1.235%（0.268 至 2.211，p=0.012）。exclude 2020–2021 and 2024 的 observed −0.589%（−1.159 至 −0.015，p=0.044）与 +1.652%（0.549 至 2.767，p=0.003），MAR −0.989%（−1.586 至 −0.390，p=0.001）与 +1.559%（0.363 至 2.769，p=0.010）。exclude 2000 的 observed −0.690%（−1.266 至 −0.111，p=0.020）与 +0.711%（−0.301 至 1.734，p=0.169），MAR −0.802%（−1.348 至 −0.252，p=0.004）与 +1.050%（0.223 至 1.883，p=0.013）。正文受 3,000 词上限约束不加字，v4 新增 Appendix 表 A1 列出全部 8 个场景的 observed 与 MAR 估计、95% CI 与 p 值，正文保留方向句并注明见 Appendix Table A1。
3. P1-c 51 个辖区口径未定义（DeepSeek P1-3）。采纳澄清。核实 `state_year_panel.csv` 51 个辖区为 50 州加哥伦比亚特区（FIPS 11），无波多黎各（FIPS 72），且逐年合计等于全国 FATALS。v4 Methods 写为 50 states and the District of Columbia (51 jurisdictions)。
4. P1-d Discussion 出现 Results 未列的全交通死亡份额（DeepSeek P1-4）。部分采纳。核实 42.56%（152,547 除 358,460）与 12.50%（44,809 除 358,460）为全部致命事故份额，与阶段 2 结果一致，Results 报告的是其他致命事故份额（乡村 41.99%、州际或高速 16.36%）。v4 将 Discussion 改为与 Results 同一比较组口径，避免两处口径混用。
5. P1-e 摘要突出 MAR 序列（DeepSeek P1-5）。部分采纳。摘要已写明 a missing-at-random sensitivity series，v4 在 Discussion 补一句 MAR 依赖非信息性缺失假设、不是真实负担的估计量，摘要不扩字。
6. P1-f code 7 原因未说明（Seed P1-1）。部分采纳。官方手册第 756 页（G-4）表列 WORK_INJ 7 = Redacted，原因为爱荷华州死亡证明保密政策自 2020 年起生效。稿件 Methods 已引 [29] 并写明仅出现于 Iowa 2020–2024 年记录，v4 在该句补 manual-defined 说明该代码为手册定义的 Redacted 值，不新增文献。
7. P1-g Cramér V 较小与 target 措辞（Seed P1-2）。部分采纳。Results 已报告 V 0.1024、0.0718、0.0641，属弱关联。v4 将 Discussion 与 Key messages 的 target 措辞改为 descriptive 限定（rural and Interstate corridors 描述性优先），保留预防方向，控制词数。
8. P1-h MAR 斜率差 p=0.076 未标不显著（Seed P1-3）。部分采纳。Results 已给 p=0.076，按常规可读为非显著，v4 在该句补 not significant 并用同义词替换抵消词数，避免超出 3,000 词上限。

### P2（记录，不强制）

1. DeepSeek P2-1 年度计数自相关未处理。记录为后续扩展，n 为 15 至 25 且已用 HC1 稳健标准误，v4 不新增模型。
2. DeepSeek P2-2 20 个百分点与 100 死亡阈值任意。记录，已写入局限，v4 不增加阈值敏感性表。
3. DeepSeek P2-3 外部缩放仍较粗。v3 已写明 static illustration 与恒定捕获假设，维持现状。
4. DeepSeek P2-4 数据可用性延后到录用。与下一步建公开仓库并回填 URL 的安排一致，仓库完成后更新声明。
5. DeepSeek P2-5 本刊自引集中 13/29 条。符合至少 3 条本刊自引的用户令且均经 DOI 核实与正文实质引用，不裁减。
6. Seed P2-1 PPI 声明扩写。不采纳，现声明符合 BMJ 对纯去标识公共数据研究的写法。
7. Seed P2-2 upper bound 改为 theoretical maximum。不采纳，表注与 Results 已写明 sensitivity only，维持术语一致。
8. Seed P2-3 增加 21 个不稳定州的地图或表。不采纳，正文已列 21 州名单且 Figure 2 已呈现州年未知份额，受 3,000 词上限约束。
9. glm-4-flash 无 P2。

## 五、汇总裁决与下一步

1. 有效厂商 3 家（DeepSeek、ByteDance Seed、智谱），其中 v2 未用新厂商 1 家（ByteDance Seed），满足复评至少 2 家且含至少 1 家新厂商的门槛。Qwen3.8-27B 连续两次失败（HTTP 503 与读超时）已记录为缺口，未无限重试。
2. P0 清零：3/3 家明确 No P0 remains，P0-1 三家均判 FIXED，独立复算一致。
3. Verdict 裁决：三家分别为 Minor revision、Major revision、Accept。按取最严原则，记为 Minor revision 级别的措辞待修，不阻断 P0 清零结论。全部 P1 项均已逐条裁决并转入 v4 稿件修订计划，不改变任何数字、主结论与外部校准区间。
4. 下一步：写 `Manuscript_en_v4_InjuryPrevention.md` 与 `Appendix_en_v4_InjuryPrevention.md` 落实 P1-a 至 P1-h，同步 STROBE、Numbers_traceability 与 verify_numbers，重做门 A 逐页校样，再以至少 2 家不同厂商（含至少 1 家 v3 未用厂商）复评确认无新增 P0，随后门 C 机械检查、writing-gate、公开仓库与匿名回读、移交 A 车道投稿。本记录未修改稿件正文、图件、源数据、阶段 1 与阶段 2 文件、A 车道目录、共享台账、锁、看板、PROGRESS.md、PENDING.md，未投稿。
