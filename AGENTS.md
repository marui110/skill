# Agent 指令

## 运行端（本机）

| 端 | 全局入口 | skill 位置 |
|----|----------|-----------|
| Claude Desktop | `~/.claude/` | `~/.claude/skills`（symlink → `~/.agents/skills/*`） |
| Grok Build | `~/.cursor/rules/global-*.mdc` | `~/.cursor/skills`（symlink） |

canonical skill 库：`~/.agents/skills`；本仓 `global/` 是它的 Git 镜像。  
已移除（本机未安装）：Claude Code · Codex · VS Code Copilot · CC Switch · Trae · DeepSeek Harness。  
完整规则摘要见 [`.github/agent-instructions.md`](./.github/agent-instructions.md)。

## 个人知识库

- 根目录：`/Users/rui/Documents/我的代码/agent_KB`
- 协议：`/Users/rui/Documents/我的代码/agent_KB/AGENTS.md`
- 本项目页：`/Users/rui/Documents/我的代码/agent_KB/projects/skill.md`
- 写入：仅 `inbox/`；正式区需用户确认晋升

## 角色分流

- 清单：`roles/ROLE_SKILL_SETS.json`
- 同步：`python3 /Users/rui/Documents/我的代码/rule/scripts/sync-role-skills.py --apply`
- 场景路由仍用 `SKILL_ROUTER.md`（同轮 L1 ≤ 1）
