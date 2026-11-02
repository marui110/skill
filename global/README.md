# global — runtime skills mirror

Full copy of `~/.agents/skills` for Git backup.

- **Do not edit here** as the primary source.
- Edit `../codeskill/<name>/` for engineering skills, `../ui-skills/skills/<name>/` for UI Skills, or `~/.agents/skills/<name>/` for other globals.
- Then run `~/Documents/code/rule/sync-global-agent-standards.sh`.

## 本机端（2026-11）

| 端 | 入口 |
|----|------|
| WorkBuddy | `~/.workbuddy/skills`（symlink → `~/.agents/skills/*`） |
| DeepSeek Harness | 原生读 `~/.agents/skills`；全局指令 `~/.dsh/AGENTS.md` |
| Cursor | `~/.cursor/skills`（symlink） |

已移除（本机未安装）：Claude Code · Codex · VS Code Copilot · CC Switch · Trae · Windsurf · Gemini CLI · opencode。
