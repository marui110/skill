# 描述瘦身方案（只读·未执行）

> **处置结论（2026-12-05 主人裁定选 A）**：四步方案第③步「描述瘦身」经实测**取消**——安全可瘦空间≈0（band1 仅 0.2%），description 是 load-bearing 触发文本、抽首句会毁反触发子句，预算问题已由第②步禁用/隔离解决。本文件与 `scripts/slim-plan.py` 保留为证据，**勿再提瘦描述**。未改任何 SKILL.md。

- 有效 skill 114 个，description 合计 **30253** 字符。
- **保守法**（仅删跨指针对手句，不碰任何触发/反触发词）：可瘦身 1 个，省 **64** 字符（0.2%）。
- 激进抽首句：合计约 14481 字符，但会删掉 Enumerated 触发场景与反触发（见 git-workflow/xlsx），**不建议**。
- ⚠ 保守法中 1 个删除句含独有词，需人工确认非触发词；1 个落 repo `global/`（与协调者 91 处 in-flight dedup 冲突风险）。

## 保守法可瘦身项（按省量排）

| Skill | backing | len→cons | 省 | 删除句含独有词 |
|---|---|--:|--:|---|
| `site-architecture` | repo | 670→606 | 64 | audits, data, schema, structured |

## 结论 / 风险-收益曲线（实测 114 有效 skill，desc 合计 30,253）

| 方案 | 省字符 | 占比 | 触发影响 | 判定 |
|---|--:|--:|---|---|
| band1 仅删跨指针对手句 | 64 | 0.2% | 无 | 收益≈0，且删掉的是有用导航（"For SEO audits, see seo-audit"） |
| band2 +删括号举例 | 1,571 | 5.2% | 轻微，但会留下残句（xlsx 出现 dangling "; create…"），需逐句清理 | 边际收益、有质量代价 |
| band3 抽首句 | ~15,772 | 52% | **毁**：删掉 Enumerated 触发场景与反触发（见 git-workflow 616→31、xlsx 的 "Do NOT trigger…" 反触发） | 不可取 |

**要点**：预算大头此前靠「禁用/隔离」已解决（有效 198→114、有效预算 61K→~30K）。剩余有效描述里，可安全自动瘦的只有 0.2%；要拿到两位数百分比必须人工逐条改写触发子句（114 个上游 skill、其中 49 个 repo `global/` 与协调者 91 处 dedup 在途冲突、且改写有静默降级触发精度的风险）。故本轮**未对任何 SKILL.md 动手**，待主人在「就此收手 / 指定子集手工瘦身」间定夺。


### `site-architecture`  省 64 字符，删:
- ~~For SEO audits, see seo-audit.~~
- ~~For structured data, see schema.~~
