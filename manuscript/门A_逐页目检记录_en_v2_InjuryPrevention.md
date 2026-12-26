# 门 A 逐页目检记录 · B 车道阶段 3 英文稿 v2（Injury Prevention）

> 日期：2026-12-27 ｜ 检查对象：主稿 `GateA_proof_Manuscript_en_v2_InjuryPrevention.pdf`（12 页，201,479 字节，SHA-256 `60ccc4acc7f91b3a83c662b63fe395e396a3a141b200257ff0d03ce3c81ab406`）与同名 Word 审阅稿 `GateA_proof_Manuscript_en_v2_InjuryPrevention.docx`（52,679 字节，SHA-256 `f5514bfb8e046a461843abac2fc9657228016aea45517d2ce1ff34a653c64c53`）。
> 源文件：`Manuscript_en_v2_InjuryPrevention.md`（34,913 字节，SHA-256 `4734975f897b222151975843aa31eb51204ba868431faa985f2ffbba81171e19`，本轮未改动）。
> 方法：`_src/round017_workinj/stage3/build_gate_a_proof_v2.py` 把 Markdown 原样排成 A4 审阅稿（2.54 cm 页边距，Times New Roman 12 pt，表格网格线、表头重复、行不跨页，参考文献与 Key messages 条目逐条独立成段），经 Word COM 导出 PDF 后，用 `render_pages.py --dpi 110` 渲染至 `_src/round017_workinj/stage3/pages_v2/p001.png` 至 `p012.png`，12 页逐页用 read_image 目检。自动边界与未填标记扫描见 `_src/round017_workinj/stage3/gate_a_layout_check_v2.json` 与 `_src/round017_workinj/stage3/gate_a_proof_v2_meta.json`。

## 一、逐页记录（12 页）

- 第 1 页：题名三行完整（Work-related road traffic fatalities in the United States, 2000–2024: a 25-year single-source series, WORK_INJ coding discontinuities, and external capture ratios），Authors、Affiliation、Corresponding author（含邮箱 16263597@cumt.edu.cn 与 ORCID 0009-0002-9609-2968）、Word count（2,977 words）、Abstract word count（249 words）、Figures and tables（2 figures and 2 tables）与 Keywords 六词齐全，无越界。Abstract 四段 **Objective**、**Methods**、**Results**、**Conclusions** 完整，核心数字 881,056、965,736、24,102、2.50%、23,025、−19.91%、−0.718%、−0.911%、+0.711%、+1.050%、56、21、79.60%、11.07%、64.62%、81.74%、87.07%、27,700–29,500 显示正常。
- 第 2 页：Key messages 三个小标题（What is already known on this topic、What this study adds、How might this study affect research, practice, or policy）与 7 条短点逐条独立成段，悬挂缩进正常。Introduction 标题与前两段起排，[1] 至 [17] 编号引用完整，22%、91.28%、953/1,044、3,822/4,060/3,581 等数字清楚，无重叠。
- 第 3 页：Introduction 余段（WORK_INJ 编码来源 [19,20]、四问与 STROBE [18]）完整。Methods 标题，Data source and study population 段（486,160,019 字节、881,056 起事故、965,736 人死亡、2,216,286 人员记录），Definitions 段（WORK_INJ 代码 0/1/8/9 与 [28]、码 7 自 2020 年、2002 年 Florida 1 条码 8、PER_TYP 六类、年龄段、FUNC_SYS 与 RUR_URB 与 LGT_COND 自 2015 年），Statistical analysis 小标题与首段起排。上标 R² 与乘号显示正常。
- 第 4 页：Statistical analysis 余四段（OLS 对数线性 HC1、准泊松 IRR、六个窗口、观察序列与 MAR 调整与上界三序列、斜率差检验、51 辖区 25 年 1,275 州年单元与 ≥20 百分点跳变规则、卡方与 Cramér V、八个敏感性场景、外部校准 [6][7] 与 24,102 校准口径），Patient and public involvement 段，Ethics and reproducibility 段（245 与 796 项断言、Python 3.14 及四个库）起排。Cramér 的 é 与 β 符号显示正常。
- 第 5 页：Results 标题，Data validation and coding distribution 段（965,736 一致、24,102 与 2.50%、23,025 起事故、859,604 与 89.01%、1,770 与 0.18%、2002 年 Florida 1 条、80,259 与 8.31%、8.49%、336 至 379 与 0.79% 至 0.92%、51 辖区 1,275 行、245 与 796 项断言）。National burden and trends 三段（1,070 至 857 与 −19.91%、事故 1,040 至 810 与 −22.12%、全部交通死亡 41,945 至 39,254 与 −6.42%、峰值 2005 年 1,192、低点 2009 年 677、份额 2.00% 至 2.84%、Table 1 与 Figure 1A、各窗口趋势与 IRR、斜率差 0.01231 与 SE 0.00587 与 z=2.098 与 p=0.036、Table 2 与 Figure 1B、上界 8,210 与 6,517）。Unknown and redacted coding 首段起排（3.23% 至 17.02%、56 州年 21 州、57 州年 22 州、最大下降三例）。负号与 en dash 显示正常，无换行错位。
- 第 6 页：编码段余文（California 2023–2024 4.01% 至 76.21% 与 +72.21 百分点、Wisconsin、Hawaii、2024 年加州 2,954 与 76.21% 与全国 5,304 的 55.7%、得州 796/19.13%、威州 416/69.92%、新墨西哥 188/45.97%、1,164 单元与 82/31/14、12 州、前五州 30.44%/26.62%/24.67%/17.22%/15.32%、中位 2.28%、范围 0.03% 至 30.44%、Figure 2、21 个不稳定州名单）。Composition of decedents 两段（19,185/79.60%、2,025/8.40%、2,669/11.07%、42、25、156、2024 年 653/68/125、三段行人份额、卡方 58.092 与 df 10、Cramér V 0.0347、合并四类 51.789 与 df 6、行人趋势 +0.457% 与 +1.380%、男性 22,251 与 92.32%、女性 1,838 与 7.63%、性别未知 13、各年龄组）。Roadway environment, 2015–2024 段（9,003 对 358,460、州际 2,998 与 33.30%、其他高速 442 与 4.91%、3,440 与 38.21% 对 16.91%、卡方 3,455.985 与 df 9、Cramér V 0.0970、乡村 5,818 与 64.62% 对 42.56%、城市 3,149 与 34.98% 对 57.02%、卡方 1,753.597 与 df 4、日照 5,658 与 62.85% 对 46.14%、卡方 1,403.830 与 df 8、2024 年 517/63.83% 与 288/35.56%）。表格行内数字无重叠。
- 第 7 页：Sensitivity analyses and external calibration 两段（七组终点与高未知场景方向、2010–2019 窗口 +2.709% 与 +2.647%、排除 2024 年 +1.089% 与 p=0.032、高未知州年 −0.368% 与 +1.019%、剔除 21 州 −0.794% 与 +1.433%、剔除五州 −0.998% 与 +0.978%、1,044 与 953 与 779 与 91.28% 与 81.74% 与因子 1.2234、3,535 与 4,060 与 87.07% 与因子 1.1485、3,368 与 3,822 与 88.12%、驾驶员 2,822/79.83% 对 3,581/88.20%、27,681.5 与 29,485.5）。Discussion 标题与两段起排（24,102 与 23,025、约 0.7% 与 0.9%、2010–2024 反向与 p=0.036 与 p=0.076、[3,4]、8.31%/0.18%/8.49%、56/21、+1.470% 与 +1.222% 与 +1.157%、[19,20]、加州 2,954、81.74% 与 87.07%、[21] 与 [22]、27,700–29,500）。段落完整，无文字压边。
- 第 8 页：Discussion 余三段（驾驶员 80% 与行人 11% 与 9.90% 至 12.44%、[15][16]、男性 92% 与 35–64 岁 65%、乡村 64.62% 与州际 33.30%、42.56% 与 12.50%、[23]、FARS 与 CFOI [6,7]、[10]、[24,25]、[26,27]、三段局限、收尾段）。Declarations 标题与 Contributors、Funding、Competing interests、Patient consent for publication、Ethics approval 五项完整。文字无裁切。
- 第 9 页：Data availability statement（写明数据公开可得、分析计划与面板与代码与结果在录用后存入公开仓库，无方括号未填标记）、Provenance and peer review、Use of artificial intelligence 三段完整。References 标题与第 1 至 15 条及第 16 条开头完整（Lai 2024 至 Gray-Gariazzo 2026），每条独立成段，悬挂缩进正常，DOI 与 PMID 换行未截断。
- 第 10 页：References 第 16 条余文至第 28 条（Chile 2013–2023 至 NHTSA FARS analytical reference guide 2009）完整，28 条编号连续无重复，无一条粘连。页面余白，无空白异常。
- 第 11 页：Tables 标题，Table 1 表题、表头 10 列、9 个年份行（2000 至 2024）与 Note 完整同页，未见跨页断表，列宽适配，负数与 1,289.50 等小数正常。Table 2 表题、表头 6 列、7 行趋势数据与 Note 完整同页，CI 与 IRR 数值右对齐，无截断错位。
- 第 12 页：Figure legends 标题与 Figure 1、Figure 2 两段图注完整，两段图注均未跨页断开。无多余页眉页脚，页码 Page 1 of 12 至 Page 12 of 12 连续。

## 二、发现与处理

1. 首次生成的审阅稿（11 页）在目检中发现两处版式问题。第一处是 Key messages 的 7 条短点因源 Markdown 每行一条而被合并成三段连排。第二处是 References 的 28 条因源文件单行排列而被合并成一大段。两处均为审阅稿排版脚本的段落切分问题，源文件文字与数字未改动。已修改 `build_gate_a_proof_v2.py`，按行首 `- ` 切出短点、按行首数字加点切出每条参考文献，逐条独立成段并加悬挂缩进。重建后页数由 11 增至 12，全部 12 页重新渲染并逐页复看。
2. 第二次生成的审阅稿在目检中发现 Figure 1 图注跨第 11 至第 12 页断开。已给图注段落加 keep_together 并重建，两段图注现完整同在第 12 页，第 11 页两表仍完整同页。重建前后源 Markdown 哈希一致，未改动任何单词、数字、标点或表格单元。
3. 未填标记检查：自动扫描 `gate_a_layout_check_v2.json` 为主稿 0 处未填标记命中，无待填方括号 URL。Data availability statement 写明仓库于录用后存放，属作者既定表述，不视为版面未填标记。若 A 车道按 BMJ 投稿流程要求在投稿时提交公开仓库地址，可在投稿包阶段评估是否提前建库并回填，该事项不影响本次目检结论。
4. 图件未嵌入主稿：按 Injury Prevention 与 BMJ 投稿惯例，图件为独立文件（Figure1 与 Figure2 的 TIF 与 PNG 已在前轮生成并目检），主稿保留 Figure legends 节。本门禁核对了主稿两段图注与页面显示一致。
5. 版式定位说明：本次为 Gate A 内部审阅稿（A4，12 pt，1.15 倍行距，单栏），不是最终期刊投稿排版。正式投稿排版待门 B 复评、门 C、writing-gate 与公开仓库完成后，由 A 车道按 BMJ Author Hub 最新要求制作并重新过门 A。

## 三、自动检查与结论

- 自动检查 `gate_a_layout_check_v2.json`：共 12 页，全部 A4（595.3×841.9 pt），越出页面边界的文本块 0 个，图线边界越界 0 个，未填标记命中 0 处。
- 文本抽取核对 `gate_a_proof_v2_meta.json`：22 项全部命中（题名、Abstract、Key messages 三个小标题、Introduction、Methods、Results、Discussion、Declarations、References、Table 1、Table 2、Figure 1、Figure 2、24,102、23,025、8.31、81.74、27,700、Data availability statement、Patient and public involvement、STROBE），无缺节缺表。
- 12 页逐页目检完成，未见整段正文塞入表格、图件缺失、表头错位、文字裁切、公式溢出、页眉页脚异常或空白页。
- 本轮只新增审阅稿 Word/PDF、排版脚本、自动检查与渲染图，未改动稿件正文、STROBE v2、Numbers_traceability、图件、阶段 1 与阶段 2 文件、A 车道目录与共享台账。

结论：门 A 渲染目检对 `Manuscript_en_v2_InjuryPrevention.md` 判 PASS（12 页已看，0 未填标记，表 1 与表 2 各完整同页，28 条参考文献逐条成段）。下一步：门 B 三家不同厂商独立对抗审稿与复评（P0 清零），随后门 C、writing-gate、公开仓库与匿名回读。
