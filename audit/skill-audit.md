# Skill 库治理盘点报告 · 2026-12-21

- 真相源：`/Users/rui/.agents/skills`（skill 数 254，软链条目 234）
- 描述预算全量合计：**43849 字符**（name+description）；压到一行估算 26985 字符（省 38.5%）。
- 本报告只盘点，**不执行任何禁用/删除**；处置待主人裁定。

## 清单 1 · 触发域重复分组

### 🔴 API 设计  （需主人拍板）
- 成员(1)：api-and-interface-design
- 建议保留：api-and-interface-design
- 建议禁用/合并候选：api-design-principles
- 依据：两者都触发『设计 API / REST / GraphQL / 模块边界』。api-and-interface-design 是超集（额外覆盖 module boundary、前后端契约），触发句更精准；api-design-principles 措辞偏营销（delight developers）。建议保留超集，但二者内容质量需主人二选一确认。

### 🔴 架构设计  （需主人拍板）
- 成员(2)：senior-architect, architecture-patterns
- 建议保留：architecture-designer, architecture-patterns
- 建议禁用/合并候选：senior-architect
- 依据：architecture-designer ≈ senior-architect 高度重叠（都：高层系统设计 + ADR + 图 + 权衡 + 扩展性）。architecture-patterns 是另一维度（Clean/Hexagonal/DDD 的实现模式），保留。二选一建议在 designer/architect 间由主人按内容质量定，倾向 designer（描述更完整、带评审与选型）。

### 🔴 UI 审查（六个 + better-interface）  （需主人拍板）
- 成员(7)：better-ui, improve-ui, impeccable, baseline-ui, design-review, design-taste-frontend, better-interface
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
- 重叠度(Jaccard)：competitor-profiling/competitors=0.312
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

### 🟡 [次要] UI 视觉/组件 域聚集  （自动提示·待复核）
- 成员(3)：remotion-create, remotion-render, remotion-studio
- 重叠度(Jaccard)：remotion-render/remotion-studio=0.6；remotion-create/remotion-render=0.5；remotion-create/remotion-studio=0.5
- 依据：按描述关键词聚到『UI 视觉/组件』域、且正文描述确有重叠（Jaccard≥0.28）的候选对；只列参与重叠的成员，属自动提示，未逐一读正文核实，主人复核后再定去留。

### 🟡 [次要] 计划与规格 域聚集  （自动提示·待复核）
- 成员(6)：ab-testing, content-strategy, grilling, lead-magnets, planning-and-task-breakdown, writing-plans
- 重叠度(Jaccard)：planning-and-task-breakdown/writing-plans=0.308；content-strategy/lead-magnets=0.303；ab-testing/content-strategy=0.296
- 依据：按描述关键词聚到『计划与规格』域、且正文描述确有重叠（Jaccard≥0.28）的候选对；只列参与重叠的成员，属自动提示，未逐一读正文核实，主人复核后再定去留。

### 🟡 [次要] 写作/文档 域聚集  （自动提示·待复核）
- 成员(4)：copy-editing, product-marketing, writing-for-agents, writing-skills
- 重叠度(Jaccard)：writing-for-agents/writing-skills=0.316；copy-editing/product-marketing=0.289
- 依据：按描述关键词聚到『写作/文档』域、且正文描述确有重叠（Jaccard≥0.28）的候选对；只列参与重叠的成员，属自动提示，未逐一读正文核实，主人复核后再定去留。

### 🟡 [次要] 营销增长 域聚集  （自动提示·待复核）
- 成员(3)：emails, image, popups
- 重叠度(Jaccard)：image/popups=0.312；emails/popups=0.308
- 依据：按描述关键词聚到『营销增长』域、且正文描述确有重叠（Jaccard≥0.28）的候选对；只列参与重叠的成员，属自动提示，未逐一读正文核实，主人复核后再定去留。

## 清单 2 · 描述预算表

- skill 数：254　全量合计：**43849 字符**
- Codex 已禁用 0 条 → 有效 254 条，**有效预算 43849 字符**（这才是 Codex 实际装载的目录税）。
- 压到一行估算合计：26985 字符　→ 可省 16864 字符（38.5%）
- 参考：Codex 技能清单预算官方上限约 10000 字符；当前全量 43849 远超，靠 Codex path 禁用收敛。

最吃预算 Top 20（name+description 字符）：

| Skill | budget | 压一行 | 描述前 60 字 |
|---|--:|--:|---|
| `observability-and-instrumentation` | 253 | 100 | Instruments code so production behavior is visible and diagn |
| `runtime-config-source-of-truth` | 250 | 230 | Resolve runtime configuration truth via online env pull -> D |
| `constraint-driven-development` | 249 | 124 | Establishes a project's quality bar as a written contract an |
| `vercel-react-best-practices` | 247 | 105 | React and Next.js performance optimization guidelines from V |
| `git-workflow-and-versioning` | 246 | 61 | Structures git workflow practices. Use when making any code  |
| `dev-governance-four-gates` | 245 | 221 | Four hard gates for code work: risk tier before coding, sepa |
| `full-delivery-no-shortcuts` | 245 | 81 | Enforce 100% / 1:1 task completion with no cut corners. Use  |
| `source-driven-development` | 245 | 89 | Grounds every implementation decision in official documentat |
| `api-and-interface-design` | 244 | 63 | Guides stable API and interface design. Use when designing A |
| `doubt-driven-development` | 244 | 115 | Subjects every non-trivial decision to a fresh-context adver |
| `performance-optimization` | 243 | 107 | Optimizes application performance across frontend, backend,  |
| `frontend-ui-engineering` | 242 | 89 | Builds production-quality, accessible, responsive user-facin |
| `observability-designer` | 242 | 121 | Use when adding metrics, logs and traces to a service, fixin |
| `security-and-hardening` | 242 | 59 | Hardens code against vulnerabilities. Use when auditing an i |
| `documentation-and-adrs` | 241 | 58 | Records decisions and documentation. Use when you need to do |
| `competitor-profiling` | 240 | 101 | When the user wants to research, profile, or analyze competi |
| `influencer-marketing` | 240 | 220 | When the user wants to run influencer, creator, or ambassado |
| `marketing-psychology` | 240 | 125 | When the user wants to apply psychological principles, menta |
| `receiving-code-review` | 240 | 221 | Use when receiving code review feedback, before implementing |
| `community-marketing` | 239 | 99 | Build and leverage online communities to drive product growt |

## 清单 3 · 低频 / 大包候选

### 同工具链自动注入的整族

| 家族 | 条数 | 合计预算字符 | 合计包体 |
|---|--:|--:|--:|
| `dingtalk-*` | 16 | 2954 | 4.1 MB |
| `egm-*` | 8 | 1394 | 209 KB |
| `better-*` | 7 | 1081 | 178 KB |
| `writing-*` | 6 | 615 | 222 KB |
| `vercel-*` | 5 | 1010 | 1.1 MB |
| `fixing-*` | 3 | 586 | 15 KB |
| `ponytail-*` | 3 | 544 | 8 KB |
| `baseline-*` | 2 | 255 | 4 KB |

整族多为同一工具链自动注入（如 thcli/dingtalk/egm），族内已按产品/资源切分；治理点在『整族是否留用』而非族内去重。大包（gstack 嵌套 72 子技能、modern-web-guidance 等）宜隔离不删除。

### 体量大的包（≥300KB 或 ≥100 文件）

| Skill | 包体 | 文件数 | budget |
|---|--:|--:|--:|
| `gstack` | 107.9 MB | 5839 | 163 |
| `ltszppt` | 55.2 MB | 23 | 101 |
| `impeccable` | 3.6 MB | 130 | 230 |
| `dingtalk-misc` | 1.6 MB | 192 | 190 |
| `pptx` | 1.4 MB | 68 | 101 |
| `xlsx` | 1.2 MB | 53 | 223 |
| `remotion-best-practices` | 1.1 MB | 137 | 53 |
| `claude-seo` | 912 KB | 174 | 230 |
| `vercel-optimize` | 827 KB | 156 | 146 |
| `dingtalk-aicard` | 791 KB | 45 | 233 |
| `remotion-markup` | 585 KB | 63 | 60 |
| `remotion-maps` | 488 KB | 32 | 45 |
| `dingtalk-aitable` | 480 KB | 46 | 165 |
