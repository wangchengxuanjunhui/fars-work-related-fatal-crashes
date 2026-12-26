# writing-gate 检查记录 · B 车道阶段 3 英文稿 v9（Injury Prevention）

> 日期：2026-12-27 ｜ 检查对象：`Manuscript_en_v9_InjuryPrevention.md`（35,334 字符，135 段）。
> 命令：`python ~/.dsh/tools/writing-gate/writing-gate.py --json --report _cache/writing_gate_v9_manuscript.json Manuscript_en_v9_InjuryPrevention.md`。

- 判定 PASS_WITH_WARN，AI 率 25.6（low，阈值 40），警告 3 处，建议级 33 处，压制 1 处（hedge 密度未达门控）。
- 3 处警告均为 `llm_words` 命中 robust，位于 L67、L69、L217，语境为统计学术语 HC1 robust standard errors 与 Newey–West lags，属方法学固定术语，非夸大结论的高频词，逐条判断后保留。
- 建议级 32 处为长句提示，1 处为 limitation 标记，不改数字与主张。
- Appendix v9 与 STROBE v9 属表格与清单，已过 writing_check（通过），另存 `writing_gate_v9_appendix.json` 与 `writing_gate_v9_strobe.json` 备考，未以其 AI 率作门禁。
- v9 相对 v8 只压缩 Key messages 并调整关键词，AI 率与警告数与 v8 相同（25.6，3 处），正文、摘要与参考文献未改动。

结论：writing-gate 判 PASS_WITH_WARN，AI 率 25.6 低于 40，3 条警告经逐条判断保留且理由已记录。未改稿件文字，未投稿。
