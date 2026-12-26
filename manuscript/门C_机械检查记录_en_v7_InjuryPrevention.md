# 门 C 机械检查记录 · B 车道阶段 3 英文稿 v7（Injury Prevention）

> 日期：2026-12-27 ｜ 检查对象：`Manuscript_en_v7_InjuryPrevention.md`（224 行，35,347 字符，35,736 字节，SHA-256 `87462fe9dedbaf381c15a9d6f0040b3dbe8741a9be1d10435edb11185944c96e`）、`Appendix_en_v7_InjuryPrevention.md`（44 行，4,784 字符，4,961 字节，SHA-256 `ae5c0b4cf34b5c6ca88467a4ec8465bb94c5152fdd638a7e01edaa36bd744137`）与 `STROBE_checklist_en_v7.md`（57 行，23,790 字符，24,061 字节，SHA-256 `ca7464a96dfebf087ad25b7ba19ff13ce07b224893d5426c0917ca95373de58e`）。
> 命令：`python ~/.dsh/skills/submission-gate/scripts/gate_text.py <文件>`，并用 `--json` 复核 find / warn / seed_claims 字段。

- 主稿：退出码 0，结论可交付（WARN 需人工判），FAIL 0 / WARN 0，35,347 字，T1 至 T6 未命中，seed_claims 0 条。
- Appendix：退出码 0，结论可交付（WARN 需人工判），FAIL 0 / WARN 0，4,784 字，seed_claims 0 条。
- STROBE v7：退出码 0，结论可交付（WARN 需人工判），FAIL 0 / WARN 0，23,790 字，seed_claims 0 条。
- 三份文件填写完整，无模板残留，无有 bibitem 无 cite，无摘要数字正文缺失，无图缺失。
- 数字对账：`verify_numbers_en_v7.py` 644 项断言全部通过，0 失败，未归类数字 token 0 个（`verify_numbers_en_v7_result.json`）。Table 1 81 格、Table 2 54 项、Appendix Table A1 16 行 80 格、Table A2 8 行 32 格，29 条参考文献全部被引，Injury Prevention 13 条其中 2021–2026 年 12 条。
- 图件核验：`figures/verify_figures_v5.py` 461 项断言全部通过，0 失败（`figures/verify_figures_v5.json`），v5 至 v7 图件与源数据未改。
- 写作机械检查：`writing_check.py` 对主稿 v7、Appendix v7、STROBE v7、Numbers_traceability 四份均通过（破折号 0，分号 0，AI 腔 0）。
- 字数与格式：正文 2,997 词（Injury Prevention 上限 3,000 词），摘要 250 词（上限 250 词），关键词 6 个，图表 2 图 2 表加 2 个附录表，参考文献 29 条（本刊自引 13 条，2021–2026 年 12 条，全部正文实质引用）。

结论：门 C 机械检查对英文稿 v7、Appendix v7 与 STROBE v7 判 PASS（FAIL 0 / WARN 0，seed_claims 0）。
