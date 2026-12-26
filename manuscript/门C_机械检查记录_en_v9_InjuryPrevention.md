# 门 C 机械检查记录 · B 车道阶段 3 英文稿 v9（Injury Prevention）

> 日期：2026-12-27 ｜ 检查对象：`Manuscript_en_v9_InjuryPrevention.md`（224 行，35,334 字符，35,723 字节，SHA-256 `ee3ae04cf1179730be98d0f9bdefe8e1c418a5431a4e94da822300cf0e16d90f`）、`Appendix_en_v9_InjuryPrevention.md`（44 行，4,784 字符，4,961 字节，SHA-256 `2a82e8e48f67489d4df870a5ac28971a05d400cbda4215909a4164adbc30174c`）与 `STROBE_checklist_en_v9.md`（57 行，24,057 字符，24,328 字节，SHA-256 `745128ed2279210d9e9eaeebc2cd3b9d5492b0f99778023d2b7a2f548511061d`）。
> 命令：`python ~/.dsh/skills/submission-gate/scripts/gate_text.py <文件>`，并用 `--json` 复核 find / warn / seed_claims 字段。

- 主稿：退出码 0，结论可交付（WARN 需人工判），FAIL 0 / WARN 0，35,334 字，T1 至 T6 未命中，seed_claims 0 条。
- Appendix：退出码 0，结论可交付（WARN 需人工判），FAIL 0 / WARN 0，4,784 字，seed_claims 0 条。
- STROBE v9：退出码 0，结论可交付（WARN 需人工判），FAIL 0 / WARN 0，24,057 字，seed_claims 0 条。
- 三份文件填写完整，无模板残留，无有 bibitem 无 cite，无摘要数字正文缺失，无图缺失。
- 数字对账：`verify_numbers_en_v9.py` 651 项断言全部通过，0 失败，未归类数字 token 0 个（`verify_numbers_en_v9_result.json`）。Table 1 81 格、Table 2 54 项、Appendix Table A1 16 行 80 格、Table A2 8 行 32 格，29 条参考文献全部被引，Injury Prevention 13 条其中 2021–2026 年 12 条。v9 相对 v8 只改关键词与 Key messages，数字断言未减少，新增 3 项断言（关键词 4 个且不含 injury/prevention/accident、Key messages 恰 5 条且三个标题齐全）。
- 图件核验：`figures/verify_figures_v5.py` 461 项断言全部通过，0 失败（`figures/verify_figures_v5.json`），v5 至 v9 图件与源数据未改。
- 写作机械检查：`writing_check.py` 对主稿 v9、Appendix v9、STROBE v9、Numbers_traceability 四份均通过（破折号 0，分号 0，AI 腔 0）。
- 字数与格式：正文 2,997 词（Injury Prevention 上限 3,000 词），摘要 250 词（上限 250 词），关键词 4 个（无 injury/prevention/accident 受限词），Key messages 5 条（期刊上限 3 至 5 句），图表 2 图 2 表加 2 个附录表，参考文献 29 条（本刊自引 13 条，2021–2026 年 12 条，全部正文实质引用）。

结论：门 C 机械检查对英文稿 v9、Appendix v9 与 STROBE v9 判 PASS（FAIL 0 / WARN 0，seed_claims 0）。
