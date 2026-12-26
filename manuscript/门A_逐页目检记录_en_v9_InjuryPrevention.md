# 门 A 逐页目检记录 · B 车道阶段 3 英文稿 v9（Injury Prevention）

> 日期：2026-12-27 ｜ 检查对象：主稿 `GateA_proof_Manuscript_en_v9_InjuryPrevention.pdf`（12 页，202,602 字节，SHA-256 `26c0423f7b04309dc7b7d95fd27d40e3b64788b675f14d401b1f111de3761302`）与同名 Word 审阅稿 `GateA_proof_Manuscript_en_v9_InjuryPrevention.docx`（52,924 字节，SHA-256 `dbbfc67038e7286dbea6ee3cd28048c105a0c9a804616170e13e57a812667c1f`）。
> 附录检查对象：`Appendix_en_v9_InjuryPrevention.md` 的审阅稿 `GateA_proof_Appendix_en_v9_InjuryPrevention.pdf`（2 页，137,922 字节，SHA-256 `070be242c3e8ab6bcaed17f609e140d54cdb11ec72c99efb4a3e32ae750834c8`）与同名 Word 审阅稿 `GateA_proof_Appendix_en_v9_InjuryPrevention.docx`（40,120 字节，SHA-256 `044d70f97daaf16c51b7c1267bae01389dd618b52c7693423c3cf22c6e898910`）。
> 源文件：`Manuscript_en_v9_InjuryPrevention.md`（35,723 字节，SHA-256 `ee3ae04cf1179730be98d0f9bdefe8e1c418a5431a4e94da822300cf0e16d90f`）与 `Appendix_en_v9_InjuryPrevention.md`（4,961 字节，SHA-256 `2a82e8e48f67489d4df870a5ac28971a05d400cbda4215909a4164adbc30174c`），本轮均未改动。
> 方法：`_src/round017_workinj/stage3/build_gate_a_proof_v9.py` 把主稿与 Appendix 的 Markdown 原样排成 A4 审阅稿（2.54 cm 页边距，Times New Roman 12 pt，表格网格线、表头重复、行不跨页，Key messages 短点与 29 条参考文献逐条独立成段，Appendix 表格用 8 pt 紧凑排版），经 Word COM 导出 PDF 后用 `render_pages.py --dpi 110` 渲染至 `_src/round017_workinj/stage3/pages_v9_main/p001.png` 至 `p012.png` 与 `pages_v9_appendix/p001.png` 至 `p002.png`，主稿 12 页与 Appendix 2 页逐页用 read_image 目检。自动边界、未填标记与反引号扫描见 `_src/round017_workinj/stage3/gate_a_layout_check_v9.json` 与 `_src/round017_workinj/stage3/gate_a_proof_v9_meta.json`。

## 一、主稿逐页记录（12 页）

- 第 1 页：题名三行完整，Authors、Affiliation、Corresponding author（邮箱、ORCID 0009-0002-9609-2968）、Word count（2,997 words）、Abstract word count（250 words）、4 个关键词（work-related road traffic crashes、FARS、occupational mortality、coding completeness）完整。首页 `Figures and tables` 为 2 figures and 2 tables（main text）与 2 supplementary tables（Appendix Tables A1 and A2）。Abstract 四段 Objective、Methods、Results、Conclusions 中的主数字清楚，无越界。
- 第 2 页：Abstract Conclusions 完整。Key messages 三个小标题与 5 条短点逐条独立成段，悬挂缩进正常，均为单句，合计 5 句，符合期刊 3 至 5 句上限：What is already known 2 条、What this study adds 2 条、How might this study affect research, practice, or policy 1 条。Introduction 前两段起排，[1] 至 [5] 编号引用完整，无重叠。
- 第 3 页：Introduction 余段（West Virginia、Utah、50-state panel、行业研究 [8] 至 [17]、WORK_INJ 编码来源 [19,20]、四问与 STROBE [18]）完整。Methods 标题，Data source and study population 段（486,160,019 bytes、881,056、965,736、2,216,286），Definitions 段（codes 0/1/8/9 与 [28]，code 7 与 2020–2024 files [29]，2002 Florida code 8，PER_TYP 分组，FUNC_SYS 与 RUR_URB 自 2015、LGT_COND 全期），Statistical analysis 段起排，R² 上标正常。
- 第 4 页：Statistical analysis 余段（四个主窗口加附录 2000–2009 与 2010–2019、observed 与 MAR 与 upper bound 三序列、斜率差与 Newey–West lags 1–3、50 states and the District of Columbia（51 jurisdictions）与 1,275 cells、≥20 百分点跳变规则、卡方与 Cramér V、八个预设敏感性场景、other fatal crashes 比较口径、外部比较 [6][7] 与 exact inverse ratios 4,060/3,535 和 1,044/779、245 与 796 assertions），Patient and public involvement 段。Cramér 的 é 与 R² 显示正常，段落完整。
- 第 5 页：Ethics and reproducibility 段（245 与 796 assertions），Results 标题，Data validation and coding distribution 段（965,736、24,102 与 2.50%、23,025 crashes、859,604/89.01%、1,770/0.18%、2002 Florida 1、80,259/8.31%、8.49%、336 至 379 与 0.79% 至 0.92%、51 jurisdictions、1,275 rows）。National burden and trends 三段（1,070 至 857 与 −19.91%、1,040 至 810 与 −22.12%、41,945 至 39,254 与 −6.42%、2005 年 1,192、2009 年 677、2.00% 至 2.84%、Table 1 与 Figure 1A、−0.718%、−0.911%、−0.913%、+0.711%、+1.959%、0.01231、SE 0.00587、z=2.098、p=0.036、+1.050%、p=0.076、+1.154%、Table 2 与 Figure 1B、8,210 与 6,517）。负号与 en dash 无换行错位。
- 第 6 页：Unknown and redacted coding 两段（3.23% 至 17.02%、56 与 21、57 与 22、Hawaii、Maryland、Texas、Pennsylvania、California 与 Wisconsin 的跳变、California 2,954/76.21% 与全国 5,304 的 55.7%、Texas 796/19.13%、Wisconsin 416/69.92%、New Mexico 188/45.97%、1,164 cells 与 82/31/14、12 states、前五州 25 年份额、median 2.28%、range 0.03% 至 30.44%、Figure 2、21 个不稳定州名单）。Composition of decedents 两段（19,185/79.60%、2,025/8.40%、2,669/11.07%、42/25/156、2024 年 653/68/125、行人份额 9.90%/11.72%/12.44%、卡方与 Cramér V、22,251/92.32%、1,838/7.63%、13、15,660/64.97%、5,705/5,074/4,881、3,990、2,541）。Roadway environment, 2015–2024 段起排（9,003 of 358,460、349,457、2,998/33.30%、442/4.91%、3,440/38.21%、16.36%）。
- 第 7 页：道路环境余段（chi-square 3,755.206 df 9、V 0.1024、rural 5,818/64.62% 对 41.99%、urban 3,149/34.98% 对 57.59%、1,849.601 df 4、V 0.0718、daylight 5,658/62.85% 对 45.71%、1,470.802 df 8、V 0.0641、2024 年 517/63.83% 与 288/35.56%）。Sensitivity analyses and external calibration 段（Appendix Table A1 八场景、2000–2009 observed −3.421% 与 MAR −3.507%、exclude 2024、high-unknown cells、21 州、五州方向、2010 年 953 of 1,044（91.28%）、779 与 74.62%、81.74% of the 953 matched cases、2011–2014 年 3,535 of 4,060（87.07%）、3,368 of 3,822（88.12%）、2,822/79.83% 对 3,581/88.20%、27,681.5 与 32,301.0、27,700–32,300、static scaling）。Discussion 标题与两段起排，无文字压边。
- 第 8 页：Discussion 余段（非信息缺失假设、74.62% 与 81.74%、[21]、+31% [22]、27,700–32,300 static illustration、驾驶员约 80% 与行人 11% 与 9.90% 至 12.44%、[15][16]、男性 92%、35–64 岁 65%、rural 64.62% 与 Interstates or freeways 38.21% 对 41.99% 与 16.36% of other fatal crashes without a WORK_INJ=1 decedent、[10]、[23]、[24,25]、[26,27]、三段局限、结论段）。比较组口径与 Results 一致，无遗留 42.56% 或 12.50%。Limitations 提及 Appendix Table A2 的 Newey–West HAC 结果，无裁切。
- 第 9 页：Declarations 标题与 Contributors、Funding、Competing interests、Patient consent for publication、Ethics approval、Data availability statement（写明 FARS 公开可得，分析计划、派生面板、分析代码与结果文件在 `https://github.com/wangchengxuanjunhui/fars-work-related-fatal-crashes` 开放，URL 跨行但字符完整，无待填标记）、Provenance and peer review、Use of artificial intelligence。References 标题与第 1 至 11 条完整，每条独立成段，悬挂缩进正常，DOI 与 PMID 换行未截断。
- 第 10 页：References 第 12 条至第 29 条，29 条编号连续无重复、无粘连，DOI 与 PMID 正常换行，[29] DOI 10.21949/dz60-ft73 完整。
- 第 11 页：Tables 标题，Table 1 表题、表头 10 列、9 个年份行与 Note 完整同页，未跨页断表。Note 末句为 `The full 25-year series is available in the public repository (data/national_year_panel.csv).`。Table 2 表题、表头 6 列、7 行趋势与 Note 完整同页，CI 与 IRR 数值对齐，无截断错位。
- 第 12 页：Figure legends 标题与 Figure 1、Figure 2 两段图注完整，均未跨页断开。全稿页码 Page 1 of 12 至 Page 12 of 12 连续，无空白页。

## 二、Appendix 逐页记录（2 页）

- 第 1 页：Appendix 标题、副题、伴随说明（`This appendix accompanies Manuscript_en_v9_InjuryPrevention.md and contains Tables A1 and A2 referenced in the main text.`，无 Markdown 反引号残留）完整。Table A1 表题、7 列表头、16 行数据与完整 Note 全部同页，8 pt 紧凑表体与 9 pt 表注清楚可读，无跨页断表或表注截断。
- 第 2 页：Table A2 表题、6 列表头、8 行数据与完整 Note 全部同页。表注给出 HC1 与 HAC 定义、15 years per series 与 30 observations、primary test 与 sensitivity check 的区分、双侧 p 值。页码 Page 2 of 2 正常。

## 三、发现与处理

1. v9 相对 v8 只改两处格式项：关键词由 6 个改为 4 个并移除受限词，Key messages 由 7 条压缩为 5 条（均保留原数字与主张，不新增结论），另将 Key messages 后的空行补齐以保持 224 行与正文行锚点不变。目检确认第 1 页 4 个关键词与第 2 页 5 条短点完整可读，Introduction 仍从第 45 行起排。
2. 主稿正文、摘要、参考文献、Table 1 与 Table 2 数值、Appendix 表格均未改动。图件按 BMJ 投稿惯例以独立 TIF 与 PNG 交付，主稿保留 Figure legends 节。
3. 版式定位说明：本次为 Gate A 内部审阅稿（A4，12 pt，1.15 倍行距，单栏，Appendix 表格 8 pt 紧凑），不是最终期刊投稿排版。

## 四、自动检查与结论

- 自动检查 `gate_a_layout_check_v9.json`：主稿 12 页与 Appendix 2 页全部 A4（595.3×841.9 pt），越出页面边界文本块 0 个，图线边界越界 0 个，未填标记命中 0 处，字面反引号 0 处。
- 文本抽取核对 `gate_a_proof_v9_meta.json`：主稿 46 项全部命中（新增 4 关键词整行与合并后的 56 state-years/21 states 短句断言），Appendix 28 项全部命中（含 `Manuscript_en_v9_InjuryPrevention.md`）。负向核对全部通过：主稿不含 `1 supplementary table`、`from the corresponding author` 与 `corresponding author`，Appendix 不含反引号。
- 主稿 12 页与 Appendix 2 页逐页目检完成，未见整段正文塞入表格、图件缺失、表头错位、文字裁切、公式溢出、页眉页脚异常或空白页。
- 本轮只新增审阅稿 Word 与 PDF、排版脚本、自动检查与渲染图，未改动稿件正文、Appendix、STROBE v9、Numbers_traceability、图件、阶段 1 与阶段 2 文件、A 车道目录与共享台账。

结论：门 A 渲染目检对 `Manuscript_en_v9_InjuryPrevention.md` 与 `Appendix_en_v9_InjuryPrevention.md` 判 PASS（主稿 12 页加 Appendix 2 页已看，0 未填标记，0 反引号，Table 1 与 Table 2 各完整同页，Appendix Table A1 与 Table A2 各完整同页，29 条参考文献逐条成段，46+28 项文本检查全中）。
