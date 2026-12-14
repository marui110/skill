# Skill 库治理盘点报告 · 2026-12-13

- 真相源：`/Users/rui/.agents/skills`（skill 数 171，软链条目 167）
- 描述预算全量合计：**65226 字符**（name+description）；压到一行估算 18172 字符（省 72.1%）。
- 本报告只盘点，**不执行任何禁用/删除**；处置待主人裁定。

## 清单 1 · 触发域重复分组

### 🔴 API 设计  （需主人拍板）
- 成员(1)：api-and-interface-design
- 建议保留：api-and-interface-design
- 建议禁用/合并候选：api-design-principles
- 依据：两者都触发『设计 API / REST / GraphQL / 模块边界』。api-and-interface-design 是超集（额外覆盖 module boundary、前后端契约），触发句更精准；api-design-principles 措辞偏营销（delight developers）。建议保留超集，但二者内容质量需主人二选一确认。

### 🔴 架构设计  （需主人拍板）
- 成员(0)：
- 建议保留：architecture-designer, architecture-patterns
- 建议禁用/合并候选：senior-architect
- 依据：architecture-designer ≈ senior-architect 高度重叠（都：高层系统设计 + ADR + 图 + 权衡 + 扩展性）。architecture-patterns 是另一维度（Clean/Hexagonal/DDD 的实现模式），保留。二选一建议在 designer/architect 间由主人按内容质量定，倾向 designer（描述更完整、带评审与选型）。

### 🔴 UI 审查（六个 + better-interface）  （需主人拍板）
- 成员(6)：better-ui, improve-ui, baseline-ui, design-review, design-taste-frontend, better-interface
- 建议保留：design-review, improve-ui, baseline-ui
- 建议禁用/合并候选：impeccable, better-ui, design-taste-frontend, better-interface
- 依据：最密集的一组，属编辑口味判断，非零风险。design-review/better-interface/improve-ui 都是『评审既有界面→排序问题』高度同构；impeccable 是 3.4MB 巨型包且正文覆盖 design/redesign/audit/polish/animate 几乎吞掉其余全部，重叠最高，建议优先隔离；baseline-ui(快修) 与 design-taste-frontend(landing/anti-slop) 与 better-ui(原子值 polish) 三者部分重叠。lean 建议留 design-review + improve-ui(产出给别的 agent 的实施计划) + baseline-ui(快修)。

### 🔴 Vercel 部署族  （需主人拍板）
- 成员(6)：deploy-to-vercel, vercel-cli-with-tokens, vercel-react-best-practices, vercel-composition-patterns, vercel-optimize, vercel-post-deploy-verify
- 建议保留：deploy-to-vercel, vercel-react-best-practices, vercel-optimize, vercel-post-deploy-verify
- 建议禁用/合并候选：vercel-cli-with-tokens, vercel-composition-patterns
- 依据：非整族重复，而是两对重叠 + 两个独立：deploy-to-vercel ≈ vercel-cli-with-tokens（都『部署到 Vercel』，后者是 token 非交互/CI 特化，若很少用 token 流可禁）；vercel-react-best-practices ⊃ vercel-composition-patterns（都 React/Next 代码质量，composition 更窄）。vercel-optimize(成本/性能，指标驱动) 与 post-deploy-verify(部署后校验) 独立，保留。均来自 Vercel 官方上游，除非为预算否则不急砍。

### ✅ 竞品（疑似重复，实为互补）  （实测互补·建议都留）
- 成员(2)：competitor-profiling, competitors
- 建议保留：competitor-profiling, competitors
- 依据：读正文确认二者是上下游关系而非重复：competitor-profiling = 从 URL 调研竞品产出 profile；competitors = 基于 profile 生成对比/替代页(SEO)。两者描述互相指认（『For creating comparison pages, see competitors』）。建议都保留，不构成裁剪项。

### 🔴 无障碍修复  （需主人拍板）
- 成员(2)：fixing-accessibility, better-accessibility
- 建议保留：better-accessibility
- 建议禁用/合并候选：fixing-accessibility
- 依据：高度重叠：都『审计并修复 a11y（ARIA/键盘/焦点/对比/表单）vs WCAG』。better-accessibility 属 better-* 成套且明示 WCAG 2.2、含动效/缩放；fixing-accessibility 更早、口径更窄。倾向保留 better-accessibility，需主人就正文质量确认。

### 🔴 钉钉 MultiSkill 家族（族内重叠评估）  （需主人拍板）
- 成员(16)：dingtalk-aicard, dingtalk-aisearch, dingtalk-aitable, dingtalk-calendar, dingtalk-chat, dingtalk-contact, dingtalk-doc, dingtalk-drive, dingtalk-event, dingtalk-mail, dingtalk-minutes, dingtalk-misc, dingtalk-shared, dingtalk-tag, dingtalk-todo, dingtalk-wiki
- 依据：族内按钉钉产品线切分（aicard/aisearch/aitable/calendar/chat/contact/doc/drive/event/mail/minutes/misc/shared/tag/todo/wiki），描述内已互相声明边界（『不做 X 走 Y』），族内重叠低，不建议族内去重。真正的问题是整族 16 条的目录税 → 归入 list3 低频大包：若少用钉钉，按安装层整族禁用；若常用则保留全部。

### 🔴 腾讯云 TokenHub 家族（族内重叠评估）  （需主人拍板）
- 成员(0)：
- 依据：族内按 TokenHub 资源域切分（3d/agent/audio/auth/chat/doctor/endpoint/image/key/models/monitor/overview/plan/shared/tokenhub-docs/usage/video），多为只读查询、边界清晰。唯一可见的族内重叠：thcli-agent（一键接入本地工具）与 thcli-tokenhub-docs（含把模型接入各类工具的配置模板）在『工具集成配置』上部分重合。整族 17 条目录税大 → 归入 list3：少用则整族禁用，族内最多考虑合并 agent/tokenhub-docs。

### 🟡 [次要] 写作/文档 域聚集  （自动提示·待复核）
- 成员(2)：copy-editing, copywriting
- 重叠度(Jaccard)：copy-editing/copywriting=0.327
- 依据：按描述关键词聚到『写作/文档』域、且正文描述确有重叠（Jaccard≥0.28）的候选对；只列参与重叠的成员，属自动提示，未逐一读正文核实，主人复核后再定去留。

## 清单 2 · 描述预算表

- skill 数：171　全量合计：**65226 字符**
- Codex 已禁用 0 条 → 有效 171 条，**有效预算 65226 字符**（这才是 Codex 实际装载的目录税）。
- 压到一行估算合计：18172 字符　→ 可省 47054 字符（72.1%）
- 参考：Codex 技能清单预算官方上限约 10000 字符；当前全量 65226 远超，靠 Codex path 禁用收敛。

最吃预算 Top 20（name+description 字符）：

| Skill | budget | 压一行 | 描述前 60 字 |
|---|--:|--:|---|
| `attribution` | 1028 | 190 | When the user wants to figure out which marketing actually d |
| `ads` | 1023 | 145 | When the user wants help with paid advertising campaigns on  |
| `ai-seo` | 1010 | 122 | When the user wants to optimize content for AI search engine |
| `dingtalk-misc` | 1008 | 38 | 钉钉独立白板（白板文件）的创建、绘图、保存和修改；文档内嵌白板仅在已有承载文档 nodeId 和 partId 时提供图 |
| `orchestration` | 1004 | 80 | Run work in separate Orca worker agents and get their result |
| `ad-creative` | 1001 | 173 | When the user wants to generate, iterate, or scale ad creati |
| `copywriting` | 1000 | 185 | When the user wants to write, rewrite, or improve marketing  |
| `offers` | 975 | 206 | When the user wants to design, construct, or improve an offe |
| `customer-research` | 970 | 90 | When the user wants to conduct, analyze, or synthesize custo |
| `marketing-plan` | 963 | 123 | When the user needs a comprehensive marketing plan for a cli |
| `context-mode` | 957 | 117 | Use context-mode tools (ctx_execute, ctx_execute_file) inste |
| `xlsx` | 954 | 78 | Use this skill any time a spreadsheet file is the primary in |
| `directory-submissions` | 926 | 174 | When the user wants to submit their product to startup, SaaS |
| `constraint-driven-development` | 909 | 124 | Establishes a project's quality bar as a written contract an |
| `analytics` | 902 | 93 | When the user wants to set up, improve, or audit analytics t |
| `copy-editing` | 897 | 113 | When the user wants to edit, review, or improve existing mar |
| `cold-email` | 894 | 163 | Write and run B2B cold outbound that gets replies, from cold |
| `orca-cli` | 877 | 158 | Operate Orca-managed worktrees, folder contexts, terminals,  |
| `events` | 876 | 191 | When the user wants to plan, run, sponsor, speak at, or get  |
| `chrome-extensions` | 875 | 86 | Build and publish Chrome Extensions using Manifest V3 best p |

## 清单 3 · 低频 / 大包候选

### 同工具链自动注入的整族

| 家族 | 条数 | 合计预算字符 | 合计包体 |
|---|--:|--:|--:|
| `dingtalk-*` | 16 | 4184 | 3.4 MB |
| `egm-*` | 8 | 2214 | 208 KB |
| `better-*` | 7 | 1081 | 178 KB |
| `vercel-*` | 5 | 1770 | 1.1 MB |
| `fixing-*` | 3 | 841 | 15 KB |
| `writing-*` | 2 | 208 | 194 KB |
| `baseline-*` | 1 | 160 | 3 KB |

整族多为同一工具链自动注入（如 thcli/dingtalk/egm），族内已按产品/资源切分；治理点在『整族是否留用』而非族内去重。大包（gstack 嵌套 72 子技能、modern-web-guidance 等）宜隔离不删除。

### 体量大的包（≥300KB 或 ≥100 文件）

| Skill | 包体 | 文件数 | budget |
|---|--:|--:|--:|
| `dingtalk-misc` | 1.5 MB | 183 | 1008 |
| `pptx` | 1.4 MB | 68 | 742 |
| `xlsx` | 1.2 MB | 53 | 954 |
| `claude-seo` | 912 KB | 174 | 628 |
| `vercel-optimize` | 827 KB | 156 | 581 |
| `dingtalk-aicard` | 419 KB | 32 | 305 |
| `dingtalk-aitable` | 353 KB | 45 | 594 |
