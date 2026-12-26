# 门 B 多厂商对抗审稿记录（round-017 候选 2 · 美国工作相关致命道路交通事故 2000–2024 · 英文投稿稿 v2 · Injury Prevention）

- 日期：2026-12-27
- 审稿对象：`Manuscript_en_v2_InjuryPrevention.md`（222 行，34,913 字节，34,540 字符，SHA-256 `4734975f897b222151975843aa31eb51204ba868431faa985f2ffbba81171e19`），审稿期间稿件未改动。发送外部模型厂商的提示词副本仅将通讯作者邮箱替换为脱敏标记，磁盘稿件不改。
- 依据：`质量标准.md` 第八节（不少于 3 家不同厂商独立作答、指定对抗与复核角色、分歧逐条裁决）与第九节（P0 未清零不许投、复评至少 2 家且含至少 1 家新厂商）、`00_运行手册.md` 门 B 要求、`_ops/policies/multi-model-review.md`。
- 审稿轮次：英文投稿稿 v2 初评。有效作答 4 家不同厂商：DeepSeek 为对抗角色，Moonshot Kimi-K2.6 为复核角色，智谱 glm-4-flash 为独立第三家，inclusionAI Ling-flash-2.0 为额外独立第四家。原定复核角色 Qwen3.8-27B 在 811.5 秒后返回 HTTP 503（系统繁忙），按瞬时错误记一次失败后换用 Kimi-K2.6 承担复核角色，未无限重试。四家提示词角色分工不同，互不引用，未合并成一份意见。

## 一、审稿厂商与调用记录

1. 对抗角色 deepseek-v4-pro（DeepSeek API，`https://api.deepseek.com/chat/completions`）：max_tokens 32,000，temperature 0.2，prompt 14,826 tokens，completion 10,986 tokens（其中 reasoning 9,278），elapsed 96.5 秒，finish stop，请求时间 2026-12-27T03:35:06。提示词 `gateB_en_v2_prompt_deepseek.txt`（51,540 字节，SHA-256 `0aee9b1455fbb6b39db23dcda9440ce5edd4c28a871fd036951654b925a6a7e9`），原始回复 `gateB_en_v2_deepseek_raw.json`（8,215 字节，SHA-256 `ddf7d0f772a7f2ee06a58aabfbc6c77b0cbe0be4b6945b83f6c47530aeaa6085`），文本转存 `gateB_en_v2_deepseek_text.txt`（7,479 字节，7,375 字符，57 行，SHA-256 `deb84907c9ecf757a0a484a6c12eea367a37d47841371ae9f3aafeae18ae9fef`）。Verdict = Major revision before submission。P0 1 项、P1 4 项、P2 3 项。
2. 复核角色 Kimi-K2.6（SiliconFlow，`Pro/moonshotai/Kimi-K2.6`）：max_tokens 12,000，temperature 0.2，prompt 14,807 tokens，completion 16,229 tokens（其中 reasoning 15,320），elapsed 509.3 秒，finish stop，请求时间 2026-12-27T03:48:44。提示词 `gateB_en_v2_prompt_kimi.txt` 与 `gateB_en_v2_prompt_qwen.txt` 相同（51,379 字节，SHA-256 `3a70b7560ef112ee8eda241da044bd37eeb3964ba9aa69e098db057ac98bd850`），原始回复 `gateB_en_v2_kimi_raw.json`（4,915 字节，SHA-256 `9698019c907fc9d6b6912bdfe066c75316fd35675307e52b0cc94c8a136f9a82`），文本转存 `gateB_en_v2_kimi_text.txt`（4,220 字节，4,182 字符，32 行，SHA-256 `a9b4d8d0d2ed499bdd0e93fcd8275e52e2abd650edc15b58af2c856cff1da59c`）。Verdict = Minor revision。无 P0，P1 3 项，P2 2 项。
3. 独立第三家 glm-4-flash（智谱 API，`https://open.bigmodel.cn/api/paas/v4/chat/completions`）：max_tokens 8,000，temperature 0.2，prompt 15,242 tokens，completion 504 tokens，elapsed 9.3 秒，finish stop，请求时间 2026-12-27T03:35:06。提示词 `gateB_en_v2_prompt_zhipu.txt`（51,086 字节，SHA-256 `35fd32707a8677091fa9900427a7e4f4b63cbaa7fedb96ba949299ddfe8cd2c7`），原始回复 `gateB_en_v2_zhipu_raw.json`（3,119 字节，SHA-256 `94312c3204490c62ee3689fdf500e2ceb4198737e51a84b41176bf7f09715b4c`），文本转存 `gateB_en_v2_zhipu_text.txt`（2,660 字节，2,660 字符，28 行，SHA-256 `1034c9b0b5cedd4469e2775af92f8016c3df1cc651b106dd99463d6d3322beca`）。Verdict = Accept。No P0，P1 2 项，P2 1 项。
4. 额外独立第四家 Ling-flash-2.0（SiliconFlow，`inclusionAI/Ling-flash-2.0`）：max_tokens 12,000，temperature 0.2，prompt 18,131 tokens，completion 1,554 tokens，elapsed 28.5 秒，finish stop，请求时间 2026-12-27T03:35:06。提示词 `gateB_en_v2_prompt_ling.txt`（51,046 字节，SHA-256 `0c46383b54d59cc35f34fb03ab810d34aae707933c2d4393edf6c11e5f0f7ba7`），原始回复 `gateB_en_v2_ling_raw.json`（6,657 字节，SHA-256 `4bedb8cd5d976209fd6d174aa48198e345bbafb7cda6881912b8464805dda2d6`），文本转存 `gateB_en_v2_ling_text.txt`（6,004 字节，5,971 字符，36 行，SHA-256 `b72b2a7a42a8684ad3fa608fc6a48b4d405176b6e19f5b665c2004ad4e4ebc38`）。Verdict = Major revision。No P0，P1 3 项，P2 3 项。
5. 复核角色尝试 Qwen3.8-27B（SiliconFlow，`Qwen/Qwen3.8-27B`）：max_tokens 12,000，temperature 0.2，prompt 18,131 tokens 级（提示词 51,379 字节，SHA-256 `3a70b7560ef112ee8eda241da044bd37eeb3964ba9aa69e098db057ac98bd850`），elapsed 811.5 秒，请求时间 2026-12-27T03:35:06，返回 HTTP 503，错误码 50508，信息 System is too busy now. Please try again later. 原始记录 `gateB_en_v2_qwen38_raw.json`（420 字节，SHA-256 `b065f3dcd017e6033bdd4355904271c849c81f0cac37cc0555b399c6895254cf`），无有效正文，未计入审稿厂商。已换用 Kimi-K2.6 完成复核角色，失败记录保留。
- 构造与调用脚本：`_src/round017_workinj/stage3/build_gateB_en_v2_prompt.py`、`run_gateB_en_v2_vendor.py`、`run_gateB_en_v2_all.py`、`collect_gateB_en_v2_meta.py`，调用元数据汇总 `_cache/gateB_en_v2_call_meta.json`。四份有效提示词均含完整主稿正文、研究摘要、期刊 scope 与投稿须知摘要、Gate 证据与待办、四问要求、P0/P1/P2 分级与 Verdict 结构。API key 从 `~/.dsh/.credentials.yaml` 运行时读取，未落盘、未写入提示词或日志。
- 四家有效厂商全部 finish stop。

## 二、四问回答摘要

### DeepSeek（对抗角色）

1. 贡献一句话：25 年美国 FARS `WORK_INJ=1` 全国序列加编码跳变审计与外部校正。原始序列与编码审计有证据支持，但外部校正与部分调整趋势表述因分母错误和未标明序列的敏感性数值而不成立。
2. 比最笨合理基准强多少：明显强于逐年原始计数表。州年未知份额审计、MAR 调整与上界、构成与道路环境比较、敏感性检查均为真实增量。与全部交通死亡的比较合适（2010–2024 观测 +0.711% 对 +1.959%，斜率差 p=0.036），但观测序列自身增长不显著。外部校正增量因 Byler 分母问题被削弱。
3. 结论是否超出证据：多条超出。编码实践结论得到 56 与 57 个州年跳变支持，但未核对州死亡证明手册或 FARS 编码变更，coding practice 仍是合理解释而非已证机制。slower 仅作为斜率差成立，观测斜率与零无显著差异。81.74% 至 87.07% 覆盖比与 27,700 至 29,500 校正超出证据，因 Byler 覆盖比分母错误、匹配数仅摘要级、假设 25 年捕获恒定。
4. 目标刊是否接受：scope 契合（occupational injuries、FARS、public health、data-driven monitoring）。形式要求基本满足（2,977 词、摘要 249 词、2 表 2 图、28 条文献、STROBE、PPI、数据可用性、ORCID、Vancouver 编号、正文避免 accident）。审稿人会要求更正校正分母、核对敏感性数值、软化 MAR 调整表述并补码 7 当前手册依据。

### Kimi-K2.6（复核角色）

1. 贡献一句话：证据支持 25 年 24,102 名工作相关死亡者序列、56 个州年跳变、六个预设窗口与外部校正，敏感性与斜率差检验加强主发现且未过度推断。
2. 比最笨合理基准强多少：明显强于原始计数表。对数线性与准泊松趋势、与全部交通死亡的直接斜率比较、MAR 调整序列、州年不连续审计与外部校正把频数表升级为测量效度分析。
3. 结论是否超出证据：结论在证据范围内。27,700 至 29,500 明确限定为量级并假设捕获恒定，方向依赖州年编码实践有 56 个跳变与敏感性支持，slower 限于 2010–2024 观测斜率差 p=0.036，竞争性解释已写入局限，未作因果或过度政策推断。
4. 目标刊是否接受：会送审。主题契合职业伤害与数据驱动证据 scope，形式要求基本满足（2,977 词、摘要 249 词、6 关键词、4 项图表、28 条文献、STROBE、Key messages、PPI、Data Availability、ORCID、正文未用 accident）。审稿人会要求更正嵌套卡方检验、澄清 2015 年限制的变量、核对 Injury Prevention 文献计数。

### glm-4-flash（独立第三家）

1. 贡献：提供 25 年全国工作相关道路交通死亡序列，含趋势、编码实践与外部比较，填补长期单源序列空白。
2. 比基准强：含对全部交通死亡的比较、MAR 调整、上界、州年未知份额跳变审计与外部校正，比原始计数更细。
3. 结论：与证据相称，指出编码实践重要性并建议合并来源，未过度推断。
4. 目标刊：契合 scope，满足字数、摘要、Key messages 与文献格式要求。

### Ling-flash-2.0（额外独立第四家）

1. 贡献：25 年 FARS 工作相关死亡序列、缺失与 Redacted 编码影响量化、州年编码不连续识别、外部匹配研究量级校正。提供新趋势与数据质量证据，未建立因果，校准未超出量级。
2. 比基准强：超过原始 WORK_INJ=1 计数表，含 MAR 与上界、与全部交通死亡斜率比较、州年跳变审计与外部校正。但斜率差叙述不足，MAR 与上界未在主结果直接对比，且比较要素可更清楚突出报告不稳定性。
3. 结论：主要结论得到支持。但方向取决于州年编码实践与 27,700 至 29,500 校正存在过度延伸，2010–2024 方向仅在 MAR 序列显著（p=0.013），校准假设捕获恒定。未知份额上升的竞争性解释已承认但未检验。政策含义属描述性研究之外的延伸。
4. 目标刊：契合 Injury Prevention scope，字数与格式满足。数据可用性仅承诺录用后存放、无 DOI 或 URL，PPI 声明公式化，摘要缺方法细节。审稿人会要求解释 2010–2024 趋势并明确公共健康行动联系。

## 三、问题清单与逐条裁决

### P0（必须改完并复评清零）

1. P0-1 Byler 单源覆盖比分母错误（DeepSeek 提出）。独立核算：稿件写 2010 年 1,044 例 CFOI Highway 病例中 953 例匹配 FARS（953/1,044 = 91.28%），同时 FARS 2010 年 `WORK_INJ=1` 死亡者为 779 人，稿件据此算 779/953 = 81.74% 并称 single-source coverage，校正因子 1.2234。问题有两层。第一，779 是 FARS 全部工作相关死亡者，不是 953 例匹配病例中 FARS 标为工作相关的数量，分子与分母来自不同总体。第二，以 CFOI Highway 全部 1,044 例为工作相关死亡的目标总体时，FARS 单源识别为 779/1,044 = 74.62%（也等于 91.28% 乘 81.74%），校正因子 1.3402，25 年量级上界为 24,102 乘 1.3402 = 32,301.0，而非 29,485.5。2011–2014 的 3,535/4,060 = 87.07% 同样是匹配工人内部的符合比例，未含未匹配的 CFOI 工作相关死亡者。该校正数字出现在摘要、Key messages、Results、Discussion 与结论，属致命的证据表述问题。裁决：采纳为 P0。v3 须改写外部校正口径，明确 953/1,044、779/1,044 = 74.62%、779/953 = 81.74% 与 3,535/4,060 = 87.07% 各自分母，将 81.74% 改称匹配内符合比例而非单源覆盖比，重算 25 年量级区间（下界 27,681.5，上界 32,301.0，约 27,700 至 32,300）并写明假设（全部 FARS 工作相关死亡落在匹配集合内、捕获恒定、摘要级数据），同步摘要、Key messages、Results、Discussion、结论、Numbers_traceability、STROBE 与 verify_numbers。P0 未清零，不得投稿。

### P1（应改，实质弱项）

2. P1-1 敏感性数值未标明观测或 MAR（DeepSeek P1-2）。独立核对 `阶段2-B-工作相关致命道路事故/results_stage2.json`：`sensitivity/drop_unstable_states/loglin_mar_since_2010/annual_pct` = 1.47，`drop_top5_unknown_states` 为 1.222，`drop_unknown_redacted_ge_20_state_years` 为 1.157，与 Discussion 的 +1.470%、+1.222%、+1.157% 及各自 p 值一致。问题不在数值无出处，而在 Results 只报告观测序列的 −0.794% 与 +1.433%、−0.998% 与 +0.978%、−0.368% 与 +1.019% 且未标 observed，Discussion 直接引用 MAR 数值而未说明。裁决：采纳。v3 在 Results 显式标注 observed 与 MAR-adjusted 并补齐对应数值，或在表注列出。
3. P1-2 MAR 调整序列作为头号调整结果（DeepSeek P1-1）。稿件已写明 missing-at-random 假设并报告上界，但摘要与讨论把 MAR 调整作为主要调整结论，而 56 个州年跳变显示缺失机制非随机。裁决：采纳为表述调整。v3 以观测序列为主，MAR 明确定位为敏感性假设，摘要与结论降低其主结果地位。
4. P1-3 observed deaths grew more slowly 措辞（DeepSeek P1-3，Ling P1-1）。观测 2010–2024 斜率 +0.711%，95% CI −0.301 至 1.734，p=0.169，不显著。摘要已写 not significant，Key messages 与结论的 observed growth slower 仍易读作观测增长显著而仅速度较慢。裁决：采纳。v3 改为观测无显著增长、斜率显著低于全部交通死亡（p=0.036），MAR 序列另述并标 p=0.076。
5. P1-4 2015–2024 道路环境卡方为嵌套比较（Kimi P1-1）。独立核对：全部致命事故 358,460 起包含工作相关 9,003 起，2 乘 k 列联表把子集与包含自己的总体比较，违反独立样本假设，卡方与 Cramér V 值失效。裁决：采纳。v3 改为工作相关 9,003 起与非工作相关 349,457 起比较后重算卡方与 Cramér V，或删除卡方与 V 仅报告工作相关份额与 Wilson CI，并同步数字对账与 STROBE。
6. P1-5 三个道路变量可用年份表述错误（Kimi P1-2）。独立读取 25 个原始 FARS 压缩包事故表表头：LGT_COND 在 2000、2005、2010、2014、2015、2020、2024 年均存在，RUR_URB 与 FUNC_SYS 仅 2015 年起存在（2000 至 2014 年无此两列）。稿件 Methods 称三者均从 2015 年起可得，对 LGT_COND 不实。裁决：部分采纳。v3 改为 FUNC_SYS 与 RUR_URB 自 2015 年起可得，LGT_COND 全期可得但为与道路变量同窗比较限定 2015–2024，并说明理由。
7. P1-6 Injury Prevention 文献数 14 对 13（Kimi P1-3）。独立清点 v2 参考文献：标签为 `Inj Prev.` 的共 13 条（第 1、2、15、16、17、19、20、21、22、23、24、25、26 条），其中 2021–2026 年 12 条。第 9 条为 `Traffic Inj Prev.`，属 Traffic Injury Prevention 而非 Injury Prevention。`verify_numbers_en_v1.py` 用子串 `Inj Prev` 计数，把 Traffic Inj Prev 混入，输出 14。Gate B 提示词沿用了 14 的口径。裁决：采纳。v3 改计数逻辑为排除 Traffic Inj Prev 后计 13 条（2021–2026 年 12 条，仍不少于 3 条），在 Numbers_traceability 更正，并在本记录说明提示词元数据错误。稿件正文未写 14 条。
8. P1-7 码 7 缺当前手册出处（DeepSeek P1-4）。稿件把码 0、1、8、9 归于 1975–2009 手册 [28]，码 7 写为 2020–2024 年文件出现，各管各的，但未给码 7 的当前 FARS 手册或数据字典出处。裁决：部分采纳。v3 增补 NHTSA 当前年度 FARS Analytical Reference Guide 或数据字典引文，或明确写为对 2020–2024 原始文件的字段观测并补官方说明。
9. P1-8 校正为静态外推可能被读作年度估计（Ling P1-2）。并入 P0-1 改写，v3 明确 25 年一次性量级换算不是逐年校正值。
10. P1-9 2.50% 与 2.55% 口径矛盾（Ling P1-3）。独立核算：24,102/965,736 = 2.50% 为 25 年合计份额，1,070/41,945 = 2.55% 为 2000 年份额，均正确，非同口径矛盾。裁决：不采纳为错误，可作 P2 在表注补分母说明。

### P2（可选改进）

11. 未知份额跳变阈值 20 个百分点与 100 例门槛未做阈值敏感性（DeepSeek P2-1）。可选。当前规则已预设并写明，v3 若时间允许补 10 与 15 个百分点阈值敏感性，否则在局限说明。
12. 2002 年 Florida 码 8 记录解释不足（DeepSeek P2-2）。同意，v3 在 Methods 加一句其与死亡状态矛盾并按单独类别保留。
13. 数据可用性仅写录用后存放（DeepSeek P2-3，Ling P2，Kimi P2-2）。v3 在公开仓库建好后回填真实 URL 与匿名回读，投稿前复过门 A。
14. 行人趋势非显著结果未在 Key messages 突出（Ling P2-1），21 个不稳定州名单与高未知州名单关系未说明（Ling P2-2），上界趋势未进 Table 2（Kimi P2-1），PPI 声明公式化（Ling 第 4 问），glm-4-flash 建议扩展偏倚与敏感性讨论（glm-4-flash P1 与 P2）。均为可选，不构成阻断。21 个不稳定州按 56 个跳变规则定义，自洽，无需改动。
15. Ling 称 Rodríguez-Acosta 2025 为预印本或 in press（Ling P2-3）。核实为正式期刊论文 J Safety Res 2025;93:354–364，DOI 10.1016/j.jsr.2025.03.009，PMID 40483073，Crossref 与 PubMed 均 VERIFIED，非预印本。裁决：不成立，不改。

## 四、分歧裁决

1. Verdict 分歧：DeepSeek 判 Major revision before submission，Ling 判 Major revision，Kimi 判 Minor revision，glm-4-flash 判 Accept。裁决：取最严 Major revision before submission。依据：DeepSeek 的 P0-1 经独立核算成立，校正分母与量级区间确实错误，出现在摘要与结论。glm-4-flash 未识别该问题，仅作参考，不采纳其 Accept。
2. P0 分歧：仅 DeepSeek 提出 P0。独立核算 779/953、779/1,044、953/1,044、因子 1.3402 与 24,102 乘 1.3402 = 32,301.0，采纳为 P0-1。其余三家未列 P0 不构成否定。
3. 敏感性数值是否无出处：DeepSeek 称 Discussion 的 1.470、1.222、1.157 无法从稿件追溯。核对 `results_stage2.json` 确认数值存在且为 MAR 序列，问题在 Results 未标注与未列 MAR 对照。裁决：按 P1-1 采纳澄清，不判定为编造。
4. 变量可用年份：Kimi 称 RUR_URB 与 LGT_COND 全期可用。核对 FARS 原始表头确认仅 LGT_COND 全期可用，RUR_URB 自 2015 年才有。裁决：部分采纳，只改 LGT_COND。
5. 参考文献数与预印本：Kimi 的 13 对 14 与独立清点一致，采纳。Ling 的预印本说法与 Crossref、PubMed 记录不符，不成立。Ling 的 2.50% 对 2.55% 为不同分母，不成立，仅作表注补充。
6. 卡方嵌套问题仅 Kimi 提出，独立核对成立，采纳为 P1-4。是否升为 P0？该检验只服务 2015–2024 道路环境的辅助比较，主结论不依赖它，且改正后方向不变，维持 P1。

## 五、结论与下一步

- 门 B v2 结论：4 家不同厂商独立完成四问与分级（DeepSeek 对抗、Kimi-K2.6 复核、智谱 glm-4-flash 独立第三家、inclusionAI Ling-flash-2.0 独立第四家），Qwen3.8-27B 一次尝试因 HTTP 503 失败并已记录。P0 1 项（Byler 校正分母与量级区间）经独立核算成立，P1 7 项，P2 若干。P0 未清零，不得投稿。
- 下一步：写 `Manuscript_en_v3_InjuryPrevention.md`，落实 P0-1 校正口径与量级区间 27,700 至 32,300、P1-1 至 P1-7，同步 `STROBE_checklist_en_v3.md`、`Numbers_traceability.md` 与 `verify_numbers_en_v3.py`。若道路环境卡方改为非嵌套比较，补 stage 3 复算脚本并更新数字。随后重过门 A 逐页目检，再用至少 2 家（含至少 1 家 v2 未用厂商，拟用 ByteDance Seed-OSS-36B-Instruct 加 DeepSeek 或 Kimi）复评确认 P0 清零，再跑门 C、writing-gate、公开仓库与匿名回读。
- 本轮未改稿件正文、图件、源数据、阶段 1 与阶段 2 文件、其他候选、公开仓库、投稿台账与锁，未投稿。稿件文件哈希保持 `4734975f…1e19`。
