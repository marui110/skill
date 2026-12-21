---
name: agent-kb
description: >-
  个人知识库 agent_KB（/Users/rui/Documents/我的代码/agent_KB）的对话时检索与沉淀入口。 当用户提出实质性问题时使用——决策、方案、经验教训、历史口径、"为什么/如何/是否/对比/评估/规范"类问题、 涉及过往项目（龙门、省博、智慧文化平台、stockanalysis、Claude Desktop 配置等）的追问， 或用户说"记一下/入库/沉淀/查知识库/知识库里有没有"

---

# agent_KB 对话检索与沉淀

知识库根：`/Users/rui/Documents/我的代码/agent_KB`（协议唯一行为源：根目录 `AGENTS.md`；三环设计：`docs/specs/2026-11-06-kb-four-loops.md`）。

## 零、每轮自检（强制）

1. **回答前**：实质问题先检索；回答里保留 `[KB 检索] 命中 N 页：<页路径>` 或 `[KB 检索] 未命中`。
2. **回答中**：引用页路径 + 结论 + 边界；多页冲突明示双方与时间，不静默择一；只命中 inbox 标「草稿级」。
3. **回答后立即**：判断本轮是否产生判断 / 口径 / 参数 / 踩坑。有 → 写 `inbox/YYYY-MM-DD-短标题.md`（`sessions:` + `sources:`）；无 → 记录不沉淀理由。不等到会话结束，Claude Desktop 没有可靠的结束钩子。
4. **完成前自问**：检索了吗？有 `[KB 检索]` 标记吗？沉淀或 dismiss 了吗？

## 〇b、写侧别名三律（新建沉淀页强制；2026-12-19 三列裁决实测背书，commit ac657ff）

1. **tags 放口语碎片**：每页 tags 必须含 2-4 条「用户将来会怎么问这页」的口语问法碎片（含疑问词/同义说法）。内核计分只吃 tags/headline/body/project/path——**frontmatter keywords 是死字段，写了不生效**。实测：19 页补口语别名，口语题集命中 5/20 → 17/20，金标零回退。
2. **易错专名双写**：页面涉及易误写专名（如「地质院」常被打成「地址院」）时，正写与常见错写**都**进 tags。
3. **首行一句话结论**：正文顶部保留「> 一句话结论」引用行（headline 槽吃它，权重高于正文命中）；无结论行的页在 lint 中会被点名。

## 一、问前检索（每个实质问题先做）

```bash
# 主会话
python3 "/Users/rui/Documents/我的代码/agent_KB/scripts/kb-retrieve.py" "<问题核心词>" --top 4
# 子智能体必须带角色视图（product|design|dev|test|ops|presales）
python3 "/Users/rui/Documents/我的代码/agent_KB/scripts/kb-retrieve.py" "<问题核心词>" --top 4 --role <角色>
```

- 关键词取**实体 + 主题**，不整段灌入；问题太泛先问清对象。
- `--role`：硬过滤页 `audience`（含本角色或 `shared`；未标=shared）+ `skill/roles/ROLE_KB_FACETS.json` 软加权。**禁止按角色拆物理子库**。
- 库不可达（脚本报错）→ 明确报告，不假装查过。

### 命中后的回答规则

| 情形 | 行为 |
|---|---|
| 命中 1–2 页且一致 | 引用页路径 + 结论 + 边界（页含「不适用/边界」段必须带出） |
| 多页一致 | 取 `updated` 最新、`status: canon`、未 `invalid_at` 一条为准，其余列作补充证据 |
| 多页冲突 | **明示冲突**：给双方页路径与时间，指出哪条该走取代流程，不静默择一 |
| 仅命中 inbox/ 草稿 | 注明「仅草稿级依据，未经晋升」 |
| 未命中 | 开头声明「知识库无相关沉淀」，正常作答，结题时评估入库（见下） |

## 二、结题沉淀（有价值结论必须落盘）

判断标准——本轮是否做出了**判断、口径、参数、踩坑修正**？是 → 写库；纯执行/一次性问答 → 不写。

**筛选五问**（全过才进 `memory/`，判据详见库内 `docs/specs/2026-11-06-kb-four-loops.md` §1.2）：复用性 / 判断性 / 新颖性 / 可执行性 / 可信度。

**禁止入库**：密钥凭证、网络翻墙类环境判断、一次性调试噪声。

**写入步骤**：
1. `inbox/YYYY-MM-DD-短标题.md`（文件名日期=事实发生日；用 `_templates/` 对应模板）
2. frontmatter：`type/status/layer/tags/project/sessions/sources/valid_from/updated`；可选 `audience: [shared|角色…]`（缺省 shared）；`sessions:` 必须写本轮会话 id 前 8 位（取自 Claude Desktop jsonl 或 Cursor `~/.cursor/projects/*/agent-transcripts/<uuid>.jsonl` 文件名）——这是唯一溯源凭证
3. 正文四段：**一句话结论 → 参数(值+边界) → 不适用/边界 → 相关**(至少一条 `[[projects/…]]` wikilink)
4. 通用结论（跨项目仍成立）→ 同轮自动晋升：`python3 scripts/kb-promote.py --apply`（在库根执行），或按 AGENTS.md「自动晋升」步骤手写 memory 页
5. 结论推翻旧页：新页 `supersedes`，旧页加 `invalid_at` + 顶部警告行，**不删旧页**

## 三、会话防漏收（≥10 轮会话收尾时）

```

### 链题拆问（答案跨多页/流程+配置+实例类问题，2026-12-19 v2 实验定论）
多跳类问题**不要一次问完**：把原问题拆成 2-3 个子查询（如「配置在哪改」/「操作步骤」/「实例口径」）分别跑 kb-retrieve，合并各子查询 top 页再作答；命中弱时按〇b 的口语说法重组子查询。内核不做查询分解（防自创机制红线），拆问是 agent 义务。

bash
python3 "/Users/rui/Documents/我的代码/agent_KB/scripts/kb-session-audit.py" --dump <会话id前8位>
python3 "/Users/rui/Documents/我的代码/agent_KB/scripts/kb-session-audit.py" --days 14
```

每个会话二选一：蒸馏出页（带 `sessions:`）或 `--dismiss <id> --reason "…"` 留理由。不许默默消失。

## 注意

- 只写 `inbox/`（默认可写区）；`playbooks/` 新建、`profile/` 定稿、`raw/` 修改均须用户确认。
- 检索输出要求与库内规则冲突时，以库内 `AGENTS.md` 为准（本 skill 是其摘要而非替代）。

## 何时使用（触发与边界全文）

对话结束产生可复用结论时，按本 skill 的沉淀规范写入知识库。 每次回答后立即沉淀或记录不沉淀理由；回答前先检索并标 [KB 检索]。 跳过：寒暄、单步执行指令、纯格式转换、通用语法问答。
