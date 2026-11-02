---
name: agent-kb
description: 个人 Agent 知识库（agent_KB）的查询与入库。当用户要求查知识库、找之前沉淀的决策/踩坑/流程、或说「记一下 / 入库 / 沉淀 / 晋升」时使用。库根：/Users/rui/Documents/code/agent_KB
---

# agent_KB — 个人 Agent 知识库

用户将 `/Users/rui/Documents/code/agent_KB` 作为默认知识库（跨 WorkBuddy / DeepSeek Harness / Cursor 共用）。

## 行为协议

唯一行为源：`/Users/rui/Documents/code/agent_KB/AGENTS.md`。执行任何库操作前先读它。

## 查询

1. 回答库内问题前：先读 `_meta/index.md`（或 `00-首页.md`）内容索引，再打开相关页；勿仅靠记忆拼答案。
2. 使用 Grep / Glob / Read 直接访问库文件（本仓库为本地 Markdown vault）。

## 写入

1. **默认只写 `inbox/`**，文件名 `YYYY-MM-DD-短标题.md`，用 `_templates/` 中模板。
2. 触发写入：用户说「记一下 / 入库 / 沉淀」；或产出可复用结论且用户未禁止。
3. 禁止写入：密钥、凭证、一次性调试噪声。
4. **通用结论可同轮自动晋升**到 `memory/`（去项目专名、`status: canon`、更新 `_meta/changelog.md` 与 `_meta/index.md`、原稿移入 `inbox/_archive/`）。
5. 新建 `playbooks/`、改 `profile/` 定稿、项目级条目：**须用户确认**。
6. `raw/` 只读。

## 维护

- 「体检 wiki / lint wiki」触发 `_meta/lint.md` / `playbooks/wiki-lint` 健康检查，报告写 `inbox/`。
