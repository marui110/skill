# Agent 指令

## 运行端（本机）

| 端 | 全局入口 | skill 位置 |
|----|----------|-----------|
| WorkBuddy | `~/.workbuddy/` | `~/.workbuddy/skills`（symlink → `~/.agents/skills/*`） |
| DeepSeek Harness | `~/.dsh/AGENTS.md` | 原生读 `~/.agents/skills`（rank 500） |
| Cursor | `~/.cursor/rules/global-*.mdc` | `~/.cursor/skills`（symlink） |

canonical skill 库：`~/.agents/skills`；本仓 `global/` 是它的 Git 镜像。  
已移除（本机未安装）：Claude Code · Codex · VS Code Copilot · CC Switch · Trae。  
完整规则摘要见 [`.github/agent-instructions.md`](./.github/agent-instructions.md)。

## 个人知识库

- 根目录：`/Users/rui/Documents/code/agent_KB`
- 协议：`/Users/rui/Documents/code/agent_KB/AGENTS.md`
- 本项目页：`/Users/rui/Documents/code/agent_KB/projects/skill.md`
- 写入：仅 `inbox/`；正式区需用户确认晋升
