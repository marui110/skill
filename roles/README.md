# 角色 Skill 包

解决：Grok Build **不能**给每个 Agent 配置 skill 白名单；只能靠「运行时少装」+「角色 Subagent 优先列表」分流。

| 文件 | 用途 |
|------|------|
| `ROLE_SKILL_SETS.json` | 机器可读清单（同步脚本读这个） |
| `ROLE_SKILL_SETS.yaml` | 人读对照 |
| `../SKILL_ROUTER.md` | 场景 → skill（L0/L1/L2/L3），不替代本清单 |

## 同步

```bash
# 预览
python3 /Users/rui/Documents/我的代码/rule/scripts/sync-role-skills.py

# 写入 ~/.agents/skills + ~/.cursor/skills + ~/.cursor/agents
python3 /Users/rui/Documents/我的代码/rule/scripts/sync-role-skills.py --apply

# 只装共享 + 开发 + 测试
python3 /Users/rui/Documents/我的代码/rule/scripts/sync-role-skills.py --apply --roles shared,dev,test
```

源解析：`codeskill/` > `ui-skills/skills/` > `global/`。  
`global-agent-standards` 来自 `rule/agents/agent-standards-skill.md`。

## 边界

- 不把 `global/` 全量 203 装进运行时（目录税，见 agent_KB `memory/2026-11-04-skill-prune-recommendation`）。
- Subagent 仍共享已安装 skill 的发现面；未 symlink 的才真正不进目录。
- 旧文档里的 `~/Documents/code/` 已不存在，以 `/Users/rui/Documents/我的代码/` 为准。
