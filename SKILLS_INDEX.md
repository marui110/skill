# Skills Index

Runtime: `~/.agents/skills`（canonical；本表收录 202）。镜像：`global/`。路由：`SKILL_ROUTER.md`。  
各端：Grok Build `~/.cursor/skills` · Claude Desktop `~/.claude/skills`。

## 治理盘点（skill-audit）

- 脚本：`scripts/skill-audit.py`（只读盘点，产出三张清单到 `audit/`；**不执行任何禁用/删除**）
- 用法：`python3 scripts/skill-audit.py` → 写 `audit/skill-audit.json` + `audit/skill-audit.md`；加 `--json-only` 打到 stdout
- 本轮结论（2026-12-05，全文见 `audit/skill-audit.md`）：
  - **描述预算**全量 61,093 字符（远超 Codex 约 10,000 上限，靠 path 禁用收敛）；每份压到一行估算 20,833 字符（省 65.9%）。
  - **高重叠·需主人拍板**：`api-and-interface-design`≈`api-and-interface-design`；`senior-architect`≈`senior-architect`（`architecture-patterns` 独立保留）；`fixing-accessibility`≈`better-accessibility`；UI 审查簇（`impeccable` 3.6 MB 巨型、重叠最广，宜优先隔离）。
  - **实测互补·不裁**：`competitor-profiling` vs `competitors`（调研 → 生成对比页）。
  - **整族目录税**（归低频大包，按产品留用/禁用/隔离，不做族内去重）：`thcli-*` 17、`dingtalk-*` 16、`egm-*` 8；大包 `gstack` 71.6 MB/4059 文件、`modern-web-guidance` 16.5 MB 宜隔离不删。
  - **结构性事实**：`~/.agents/skills` 198 条中 99 条为软链（指向本仓 `global/`、`codeskill/` 与 `~/.agents/plugins/egm/`），「实体全在此」并不成立——repo `global/` 是运行时的一部分。

| Skill | Source | Description |
|-------|--------|-------------|
| `ab-testing` | coreyhaines31/marketingskills | When the user wants to plan, design, or implement an A/B test or experiment, or build a growth experimentation program. Also use when the us… |
| `ad-creative` | coreyhaines31/marketingskills | When the user wants to generate, iterate, or scale ad creative — headlines, descriptions, primary text, or full ad variations — for any paid… |
| `ads` | coreyhaines31/marketingskills | When the user wants help with paid advertising campaigns on Google Ads, Meta (Facebook/Instagram), LinkedIn, Twitter/X, or other ad platform… |
| `agent-kb` | user | 个人 Agent 知识库（agent_KB）的查询与入库。当用户要求查知识库、找之前沉淀的决策/踩坑/流程，或说「记一下 / 入库 / 沉淀 / 晋升」时使用。 |
| `ai-seo` | coreyhaines31/marketingskills | When the user wants to optimize content for AI search engines, get cited by LLMs, or appear in AI-generated answers. Also use when the user … |
| `analytics` | coreyhaines31/marketingskills | When the user wants to set up, improve, or audit analytics tracking and measurement. Also use when the user mentions "set up tracking," "GA4… |
| `api-and-interface-design` | global | Guides stable API and interface design. Use when designing APIs, module boundaries, or any public interface. Use when creating REST or Graph… |
| `api-and-interface-design` | wshobson/agents | Master REST and GraphQL API design principles to build intuitive, scalable, and maintainable APIs. Use when designing new APIs, reviewing API specs… |
| `senior-architect` | jeffallan/claude-skills | Use when designing new high-level system architecture, reviewing existing designs, or making architectural decisions; diagrams + ADRs. |
| `architecture-patterns` | wshobson/agents | Implement proven backend architecture patterns including Clean Architecture, Hexagonal Architecture, and Domain-Driven Design. |
| `ask-matt` | global | Ask which skill or flow fits your situation. A router over the skills in this repo. disable-model-invocation: true |
| `aso` | coreyhaines31/marketingskills | When the user wants to audit or optimize an App Store or Google Play listing. Also use when the user mentions 'ASO audit,' 'app store optimi… |
| `attribution` | coreyhaines31/marketingskills | When the user wants to figure out which marketing actually drives conversions and revenue, choose or interpret an attribution model, or reco… |
| `auth-implementation-patterns` | wshobson/agents | Master authentication and authorization patterns including JWT, OAuth2, session management, and RBAC for secure scalable access control. |
| `baseline-status` | googlechrome/modern-web-guidance-src | Use this skill to check the browser support and Baseline status of web features. |
| `baseline-ui` | ui-skills | Quickly deslop UI code by fixing spacing, hierarchy, typography, and small layout issues. Use when the interface needs a fast cleanup or pol… |
| `better-accessibility` | jakubkrehel | Helps your project comply with accessibility standards and best practices. |
| `better-colors` | jakubkrehel | Helps you build a color system and answer anything about color in your project. You can generate palettes, use semantic tokens, convert betw… |
| `better-interface` | jakubkrehel | Combines all of the `better-*` skills into a single review across accessibility, layout, writing, typography, color and UI polish. |
| `better-layout` | jakubkrehel | Helps with grouping, alignment, reading order, progressive disclosure and other details that make a good layout. |
| `better-typography` | jakubkrehel | Focuses on type scale, spacing, sizing, variable fonts, OpenType features, wrapping, truncation and other details that make typography feel … |
| `better-ui` | jakubkrehel | Polishes and improves the UI in your project. Covers concentric border radius, optical alignment, surface depth, contextual icons, hit areas… |
| `better-writing` | jakubkrehel | Focuses on improving product copy in your project. |
| `brainstorming` | global | You MUST use this before any creative work - creating features, building components, adding functionality, or modifying behavior. Explores u… |
| `break` | jakubkrehel | Renders a component you choose in every state and scenario on a temporary page and stress tests it. |
| `browser-testing-with-devtools` | global | Tests in real browsers via Chrome DevTools MCP. Use when building or debugging anything that runs in a browser. Use when you need to inspect… |
| `cavecrew` | global | Decision guide for delegating to caveman-style subagents. Tells the main thread WHEN to spawn `cavecrew-investigator` (locate code), `cavecrew-builder |
| `caveman` | global | Ultra-compressed communication mode. Cuts output tokens 65% (measured) by speaking like caveman while keeping full technical accuracy. Supports intens |
| `caveman-compress` | global | Compress natural language memory files (CLAUDE.md, todos, preferences) into caveman format to save input tokens. Preserves all technical substance, co |
| `caveman-help` | global | Quick-reference card for all caveman modes, skills, and commands. One-shot display, not a persistent mode. Trigger: /caveman-help, "caveman help", "wh |
| `churn-prevention` | coreyhaines31/marketingskills | When the user wants to reduce churn, build cancellation flows, set up save offers, recover failed payments, or implement retention strategie… |
| `ci-cd-and-automation` | global | Automates CI/CD pipeline setup. Use when setting up or modifying build and deployment pipelines. Use when you need to automate quality gates… |
| `co-marketing` | coreyhaines31/marketingskills | When the user wants to find co-marketing partners, plan joint campaigns, or brainstorm partnership opportunities. Use when the user says 'co… |
| `code-review-and-quality` | global | Conducts multi-axis code review. Use before merging any change. Use when reviewing code written by yourself, another agent, or a human. Use … |
| `code-simplification` | global | Simplifies code for clarity. Use when refactoring code for clarity without changing behavior. Use when code works but is harder to read, mai… |
| `codebase-design` | global | Shared vocabulary for designing deep modules. Use when the user wants to design or improve a module's interface, find deepening opportunitie… |
| `cold-email` | coreyhaines31/marketingskills | Write B2B cold emails and follow-up sequences that get replies. Use when the user wants to write cold outreach emails, prospecting emails, c… |
| `community-marketing` | coreyhaines31/marketingskills | Build and leverage online communities to drive product growth and brand loyalty. Use when the user wants to create a community strategy, gro… |
| `competitor-profiling` | coreyhaines31/marketingskills | When the user wants to research, profile, or analyze competitors from their URLs. Also use when the user mentions 'competitor profile,' 'com… |
| `competitors` | coreyhaines31/marketingskills | When the user wants to create competitor comparison or alternative pages for SEO and sales enablement. Also use when the user mentions 'alte… |
| `component-canvas` | ui-skills | Build a full-screen, interactive canvas to explore existing UI components and their variants with pan and zoom. |
| `constraint-driven-development` | global | Establishes a project's quality bar as a written contract and stops agents quietly lowering it. Interviews the user on which dimensions matt… |
| `content-strategy` | coreyhaines31/marketingskills | When the user wants to plan a content strategy, decide what content to create, or figure out what topics to cover. Also use when the user me… |
| `context-engineering` | global | Optimizes agent context setup. Use when starting a new session, when agent output quality degrades, when switching between tasks, or when yo… |
| `context-mode` | mksglu/context-mode | Use context-mode tools (ctx_execute, ctx_execute_file) instead of Bash/cat when processing large outputs. Triggers: "analyze logs", "summari… |
| `context-mode-ops` | mksglu/context-mode | Manage context-mode GitHub issues, PRs, releases, and marketing with parallel subagent army. Orchestrates 10-20 dynamic agents per task. Use when tria |
| `copy-editing` | coreyhaines31/marketingskills | When the user wants to edit, review, or improve existing marketing copy, or refresh outdated content. Also use when the user mentions 'edit … |
| `copywriting` | coreyhaines31/marketingskills | When the user wants to write, rewrite, or improve marketing copy for any page — including homepage, landing pages, pricing pages, feature pa… |
| `create-canvas` | ui-skills | Build a freeform canvas to explore, compare, and iterate on anything. |
| `create-design-md` | ui-skills | Create or update a DESIGN.md from an existing product repository or public website. Use when asked to document an interface's design languag… |
| `cro` | coreyhaines31/marketingskills | When the user wants to optimize, improve, or increase conversions on any marketing page or form — including homepage, landing pages, pricing… |
| `ctx-doctor` | mksglu/context-mode | Run context-mode diagnostics. Checks runtimes, hooks, FTS5, plugin registration, npm and marketplace versions. Trigger: /context-mode:ctx-do… |
| `ctx-index` | mksglu/context-mode | Index a local file or directory into context-mode's persistent FTS5 knowledge base so future ctx_search calls can retrieve focused snippets … |
| `ctx-insight` | mksglu/context-mode | Open the context-mode Insight dashboard in your default browser. Insight is the hosted analytics layer for AI-assisted engineering teams — per-enginee |
| `ctx-purge` | mksglu/context-mode | Purge the context-mode knowledge base. Permanently deletes all indexed content and resets session stats. This is destructive and cannot be undone. Tri |
| `ctx-search` | mksglu/context-mode | Search context-mode's persistent FTS5 knowledge base for previously indexed local project content, documentation, or session memory. Trigger… |
| `ctx-stats` | mksglu/context-mode | Show how much context window context-mode saved this session. Displays token consumption, context savings ratio, and per-tool breakdown. Rea… |
| `ctx-upgrade` | mksglu/context-mode | Update context-mode from GitHub and fix hooks/settings. Pulls latest, builds, installs, updates npm global, configures hooks. Trigger: /context-mode:c |
| `customer-research` | coreyhaines31/marketingskills | When the user wants to conduct, analyze, or synthesize customer research. Use when the user mentions "customer research," "ICP research," "t… |
| `database-schema-designer` | alirezarezvani/claude-skills | Use when asked for an ERD, table relationships, normalization or a schema migration plan. Produces ERD and normalized DDL with migration steps. |
| `debugging-and-error-recovery` | global | Guides systematic root-cause debugging. Use when tests fail, builds break, something that worked yesterday broke, behavior doesn't match exp… |
| `deploy-to-vercel` | global | Deploy applications and websites to Vercel. Use when the user requests deployment actions like "deploy my app", "deploy and give me the link… |
| `deprecation-and-migration` | global | Manages deprecation and migration. Use when removing old systems, APIs, or features. Use when migrating users from one implementation to ano… |
| `design-review` | global | Run a sharp, prioritized design critique of a UI — a URL, a screenshot/image, or a component file — covering visual hierarchy, typography, s… |
| `design-taste-frontend` | global | Anti-slop frontend skill for landing pages, portfolios, and redesigns. The agent reads the brief, infers the right design direction, and shi… |
| `diagnosing-bugs` | global | Diagnosis loop for hard bugs and performance regressions. Use when the user says "diagnose"/"debug this", or reports something broken/throwi… |
| `dingtalk-aicard` | dingtalk | Create, edit, and validate DingTalk AI Card (A2UI) JSON files offline. Use for cards built from requirements or images, structural protocol errors,  |
| `dingtalk-aisearch` | dingtalk | AI搜问：人员语义搜索、跨源主题检索与行为回溯。Use when 语义找人，或目标未知时按主题或行为发现内容。原生最近列表走所属产品；完整手机号精确反查走 dingtalk-contact。前缀：dws aisearch。 |
| `dingtalk-aitable` | dingtalk | 钉钉 AI 表格（多维表）业务操作。Use when 用户需要操作 AI 表格/多维表/Base/Table、应用模式/App 页面/Widget、建表、查写记录、字段、记录评论、评论回复、访问密钥（API Key）、SQL/PostgreSQL/SELECT/JOIN、筛选、排序、公式、模板、批量 |
| `dingtalk-calendar` | dingtalk | 钉钉日历与会议室。Use when 用户说 约会议/查日程/订会议室/查闲忙/加参会人/改期/取消会议/今天的日程/本周日程/共同空闲。不做视频会议发起/邀请入会/会中控制（走 dingtalk-misc）、AI 听记（走 dingtalk-minutes）、待办任务（走 dingtalk-todo |
| `dingtalk-chat` | dingtalk | 钉钉群聊与消息。Use when 收发/搜索消息、建群、群治理、Bot/Webhook、文件、AI/A2UI 卡片流式，或仅限 IM 的消息谓词筛选。跨源主题/行为轨迹走 dingtalk-aisearch；DING/班级群走 dingtalk-misc；邮件走 dingtalk-mail。 |
| `dingtalk-contact` | dingtalk | 钉钉通讯录精确查询。Use when 已有 userId 后查详情、部门、职位或邮箱，按完整手机号反查用户，或查询自己、部门成员及角色。姓名模糊搜索、工号、职责、上下级走 dingtalk-aisearch，拿到 userId 后用本 skill 补详情。命令前缀：dws contact。 |
| `dingtalk-doc` | dingtalk | 钉钉在线文档（adoc）：查找、读写、块、评论、附件、导入导出、版本、模板、权限、分享、Markdown/JSONML；文档内白板卡片容器的插入、定位、删除。白板图形内容创建或修改走 dingtalk-misc。 |
| `dingtalk-drive` | dingtalk | 钉钉文件管理（存储层，覆盖钉盘与文档空间）。Use when 用户说 钉盘/文档空间/我的文档中的普通文件或文件夹、查找/最近访问或编辑文档列表/上传/下载/复制/移动/重命名/删除/回收站/权限/评论/元信息，或本地与钉盘文件夹比较、拉取、推送、双向同步；也承接在线文档节点的存储管理。文档正文编辑 |
| `dingtalk-event` | dingtalk | 钉钉个人 IM、OA 审批、VoIP 通话邀请、待办、互动卡片与好友事件长连接监听。Use when 用户说监听消息/@我/某人/某群/全部消息、已读/撤回/reaction、群成员加入/群成员退出，监听审批任务创建/完成/转交、审批实例发起/抄送/终止/完成、VoIP 通话邀请、待办创建/更新/删 |
| `dingtalk-mail` | dingtalk | 钉钉邮箱读写、搜索、回复与转发。Use when 用户说发邮件/查邮件/回邮件/转发邮件/未读邮件/邮件搜索/邮箱附件。一句话发邮件时先用 dingtalk-contact 解析并确认收件人，再由本 skill 发送；不做钉钉消息（走 dingtalk-chat）、紧急通知（走 dingtalk-m |
| `dingtalk-minutes` | dingtalk | 钉钉 AI 听记。Use when 查询或修改听记摘要、完整逐字稿、关键词、标签、行动项、录音、上传、思维导图、发言人洞察、ASR 热词/识别词配置或分享权限。写文档走 dingtalk-doc；建待办走 dingtalk-todo；日程走 dingtalk-calendar。命令前缀：dws mi |
| `dingtalk-misc` | dingtalk | 钉钉独立白板（白板文件）的创建、绘图、保存和修改；文档内嵌白板仅在已有承载文档 nodeId 和 partId 时提供图形内容读写（dws whiteboard）。两类目标相互独立，不互相推断或切换；文档内白板卡片容器不属于本 skill。长尾产品集合技能，覆盖低频钉钉产品：OA审批查询与处理/法务 |
| `dingtalk-shared` | dingtalk | 钉钉(DingTalk) MultiSkill 的轻量共享入口。Use when 用户泛称 DWS/钉钉操作但未明确产品、请求跨产品编排、需要 URL 类型预检或产品边界消歧。清晰的单产品操作优先使用对应 dingtalk-* 子 skill；本 skill 只提供全局执行契约和按需 referen |
| `dingtalk-tag` | dingtalk | 钉钉数字员工的自然语言创建、查询、修改、发布、删除、能力资源、执行状态、本地 Profile 落盘与 DSH 接入。Use when 用户说创建或管理数字员工、改人设/岗位/响应模式、发布或询问下线能力、查执行状态或 trace、管理数字员工 Skill/MCP、把已有数字员工转换为本地 Profi |
| `dingtalk-todo` | dingtalk | 钉钉待办 / TODO。Use when 用户说 创建待办/TODO/任务提醒/指派任务/标记完成/查待办/紧急待办/循环待办/批量建待办/逾期待办。不做日报周报（走 dingtalk-misc）、审批（走 dingtalk-misc）、日程（走 dingtalk-calendar）。命令前缀：dw |
| `dingtalk-wiki` | dingtalk | 钉钉知识库与空间管理。Use when 用户明确说 知识库/wiki/创建、查找或列出知识库/命名的团队知识空间/个人知识库/知识库成员/库内节点创建、列表、搜索、复制、移动、删除或知识库动态。仅说“文档空间/我的文档”不触发：普通存储管理与全局文件搜索走 dingtalk-drive；节点正文读写 |
| `directory-submissions` | coreyhaines31/marketingskills | When the user wants to submit their product to startup, SaaS, AI, agent, MCP, no-code, or review directories for backlinks, domain rating, and discove |
| `dispatching-parallel-agents` | global | Use when facing 2+ independent tasks that can be worked on without shared state or sequential dependencies |
| `documentation-and-adrs` | global | Records decisions and documentation. Use when you need to document an architecture decision (ADR) or the reasoning behind a design choice, w… |
| `domain-modeling` | global | Build and sharpen a project's domain model. Use when the user wants to pin down domain terminology or a ubiquitous language, record an archi… |
| `doubt-driven-development` | global | Subjects every non-trivial decision to a fresh-context adversarial review before it stands. Use when you want every assumption cross-examine… |
| `emails` | coreyhaines31/marketingskills | When the user wants to create or optimize an email sequence, drip campaign, automated email flow, or lifecycle email program. Also use when … |
| `encrypted-credential-cross-env-migration` | codeskill | Migrate encrypted third-party credentials (model platform API keys, OAuth tokens, integration secrets) between independent databases of the … |
| `events` | coreyhaines31/marketingskills | When the user wants to plan, run, sponsor, speak at, or get pipeline from events — webinars, conferences, trade shows, meetups, dinners, wor… |
| `evolve-skills` | codeskill | Evolve global Agent Skills from corrections, repeated failures, or reusable workflows. Use when the user corrects the agent, asks to improve… |
| `full-delivery-no-shortcuts` | codeskill | Enforce 100% / 1:1 task completion with no stubs, placeholders, or “good enough” cuts. Use when user asks for full parity or corrects shortcuts. |
| `dev-governance-four-gates` | codeskill | Four hard gates: risk tier before coding, no self-acceptance, hard CI + honest untested bill, fuse after two identical failures. |
| `executing-plans` | global | Use when you have a written implementation plan to execute in a separate session with review checkpoints |
| `explain-interface` | jakubkrehel | Helps you figure out how something was built on the web. |
| `find-skills` | vercel-labs/skills | Helps users discover and install agent skills when they ask questions like "how do I do X", "find a skill for X", "is there a skill that can...", or e |
| `finishing-a-development-branch` | global | Use when implementation is complete, all tests pass, and you need to decide how to integrate the work |
| `fixing-accessibility` | ui-skills | Audit and fix HTML accessibility issues including ARIA labels, keyboard navigation, focus management, color contrast, and form errors. Use w… |
| `fixing-metadata` | ui-skills | Audit and fix HTML metadata including page titles, meta descriptions, canonical URLs, Open Graph tags, Twitter cards, favicons, JSON-LD stru… |
| `fixing-motion-performance` | ui-skills | Audit and fix animation performance issues including layout thrashing, compositor properties, scroll-linked motion, and blur effects. Use wh… |
| `framer-motion-patterns` | codeskill | framer-motion 动效实现模板。用于添加列表入场、数字动画、页面区块 stagger、侧边栏 layout 动画，或新建 lib/motion.ts 时。 |
| `free-tools` | coreyhaines31/marketingskills | When the user wants to plan, evaluate, or build a free tool for marketing purposes — lead generation, SEO value, or brand awareness. Also us… |
| `frontend-design` | global | Guidance for distinctive, intentional visual design when building new UI or reshaping an existing one. Helps with aesthetic direction, typog… |
| `frontend-ui-engineering` | global | Builds production-quality, accessible, responsive user-facing UIs. Use when building or modifying interfaces and pages, creating components,… |
| `full-output-enforcement` | global | Overrides default LLM truncation behavior. Enforces complete code generation, bans placeholder patterns, and handles token-limit splits clea… |
| `git-workflow-and-versioning` | global | Structures git workflow practices. Use when making any code change. Use when committing, branching, resolving conflicts, splitting uncommitt… |
| `global-agent-standards` | global | 全局工程规范入口（Grok Build global-*.mdc 的镜像）。改代码、改 UI、提交、新建项目、跨 Agent 同步前读本 skill 取规则路径与工作流；纯问答/闲聊不要加载。 |
| `graphify` | global | Use for any question about a codebase, its architecture, file relationships, or project content — especially when graphify-out/ exists, wher… |
| `grilling` | global | Grill the user relentlessly about a plan, decision, or idea. Use when the user wants to stress-test their thinking, or uses any 'grill' trigger phrase |
| `handoff` | global | Compact the current conversation into a handoff document for another agent to pick up. argument-hint: "What will the next session be used for?" disabl |
| `idea-refine` | global | Refines raw ideas into sharp, actionable concepts through structured divergent and convergent thinking. Use when an idea is still vague, whe… |
| `image` | coreyhaines31/marketingskills | When the user wants to create, generate, edit, or optimize images for marketing — blog heroes, social graphics, product mockups, profile ban… |
| `impeccable` | global | Use when the user wants to design, redesign, shape, critique, audit, polish, clarify, distill, harden, optimize, adapt, animate, colorize, e… |
| `implement` | global | "Implement a piece of work based on a spec or set of tickets." disable-model-invocation: true |
| `improve-codebase-architecture` | global | Scan a codebase for deepening opportunities, present them as a visual HTML report, then grill through whichever one you pick. |
| `improve-ui` | ui-skills | Audit an existing product surface against its own design evidence, identify verified UI problems, and write self-contained implementation pl… |
| `incremental-implementation` | global | Delivers changes incrementally in thin, verifiable slices. Use when implementing any feature or change that touches more than one file, or w… |
| `influencer-marketing` | coreyhaines31/marketingskills | When the user wants to run influencer, creator, or ambassador partnerships to promote their product — finding and vetting partners, structur… |
| `interface-review` | jakubkrehel | Reviews your work across multiple categories like UI, typography, layout, color, writing and accessibility and gives you a detailed analysis… |
| `interview-me` | global | Extracts what the user actually wants instead of what they think they should want. Achieves this through one-question-at-a-time interview un… |
| `investigate-first` | global | Diagnose ambiguous failures before editing. Use for unknown causes, intermittent behavior, performance regressions, or investigations needin… |
| `launch` | coreyhaines31/marketingskills | When the user wants to plan a product launch, feature announcement, or release strategy. Also use when the user mentions 'launch,' 'Product … |
| `lead-magnets` | coreyhaines31/marketingskills | When the user wants to create, plan, or optimize a lead magnet for email capture or lead generation. Also use when the user mentions "lead m… |
| `lean-build` | global | Build feature work with high overbuilding risk. Use for new behavior, product slices, or integrations where repository reuse, strict scope, … |
| `local-shell-tooling-portability` | codeskill | Write shell scripts and CLI wrappers that survive a user's Mac terminal: bash 3.2 restrictions, zsh word-splitting differences, proxy-breaki… |
| `marketing-council` | coreyhaines31/marketingskills | When the user wants multiple expert perspectives on a marketing question — a simulated board of advisors staffed by legendary marketers (Seth Godin,  |
| `marketing-ideas` | coreyhaines31/marketingskills | When the user needs marketing ideas, inspiration, or strategies for their SaaS or software product. Also use when the user asks for 'marketi… |
| `marketing-loops` | coreyhaines31/marketingskills | When the user wants to set up a recurring, self-running marketing workflow — a repeatable loop an AI agent runs on a cadence (weekly, daily,… |
| `marketing-plan` | coreyhaines31/marketingskills | When the user needs a comprehensive marketing plan for a client, a company they advise, or their own product. Also use when the user mention… |
| `marketing-psychology` | coreyhaines31/marketingskills | When the user wants to apply psychological principles, mental models, or behavioral science to marketing. Also use when the user mentions 'p… |
| `migration` | global | Implement reversible compatibility-safe transitions. Use for schema, data, API, protocol, configuration, or dependency migrations requiring … |
| `nextjs-saas-feature-scaffold` | codeskill | 在 Next.js SaaS 项目中脚手架新 feature。用于新增 app 页面、Server Action、DB query、shared/domain 组件的完整切片时。 |
| `observability-and-instrumentation` | global | Instruments code so production behavior is visible and diagnosable. Use when adding logging, metrics, tracing, or alerting. Use when shippin… |
| `observability-designer` | alirezarezvani/claude-skills | Use when adding metrics, logs and traces, fixing noisy alerts or designing dashboards. SLIs via slo_designer.py, alert tuning, dashboards. |
| `offers` | coreyhaines31/marketingskills | When the user wants to design, construct, or improve an offer — the thing they actually sell — including value framing, bonus stacking, guar… |
| `onboarding` | coreyhaines31/marketingskills | When the user wants to optimize post-signup onboarding, user activation, first-run experience, or time-to-value. Also use when the user ment… |
| `paywalls` | coreyhaines31/marketingskills | When the user wants to create or optimize in-app paywalls, upgrade screens, upsell modals, or feature gates. Also use when the user mentions… |
| `performance-optimization` | global | Optimizes application performance across frontend, backend, queries, and databases. Use when performance requirements exist, when you suspec… |
| `planning-and-task-breakdown` | global | Breaks work into ordered tasks. Use when you have a spec or clear requirements and need to break work into implementable tasks. Use when a t… |
| `playwright-skill` | global | Complete browser automation with Playwright. Auto-detects dev servers, writes clean test scripts to /tmp. Test pages, fill forms, take scree… |
| `ponytail` | global | Forces the laziest solution that actually works, simplest, shortest, most minimal. Channels a senior dev who has seen everything: question w… |
| `ponytail-audit` | global | Whole-repo audit for over-engineering. Like ponytail-review, but scans the entire codebase instead of a diff: a ranked list of what to delet… |
| `ponytail-review` | global | Code review focused exclusively on over-engineering. Finds what to delete: reinvented standard library, unneeded dependencies, speculative a… |
| `popups` | coreyhaines31/marketingskills | When the user wants to create or optimize popups, modals, overlays, slide-ins, or banners for conversion purposes. Also use when the user me… |
| `prd-writer` | global | 用于撰写标准、详细的产品需求文档。当用户提到"PRD"、"需求文档"、"产品规划"、"功能设计"、"需求分析"等产品管理相关话题时触发。适用于创作或评审PRD/MRD/BRD/用户故事等产品文档；诊断产品问题（留存低、转化差、增长瓶颈）并给出可执行策略。 |
| `preview-first-sync` | codeskill | 实现「预览先展示、异步入库」三层缓存模式。用于 AI 生成内容需即时 UI 反馈、Radar/Insight 类批量生成、或用户要求 preview-first / optimistic display 时。 |
| `pricing` | coreyhaines31/marketingskills | When the user wants help with pricing decisions, packaging, or monetization strategy. Also use when the user mentions 'pricing,' 'pricing ti… |
| `prod-error-layered-triage` | codeskill | Triage production errors by layer before touching code: client stale JS, runtime env, data/dialect, build/minifier. Use when production show… |
| `product-marketing` | coreyhaines31/marketingskills | When the user wants to create or update their product marketing context document. Also use when the user mentions 'product context,' 'market… |
| `programmatic-seo` | coreyhaines31/marketingskills | When the user wants to create SEO-driven pages at scale using templates and data. Also use when the user mentions "programmatic SEO," "templ… |
| `prospecting` | coreyhaines31/marketingskills | When the user wants to find, qualify, and build a list of prospects to reach out to — across B2B SaaS, general B2B, or local small businesse… |
| `public-relations` | coreyhaines31/marketingskills | When the user wants help with public relations, earned media, press coverage, journalist outreach, or media strategy (not pull requests). Al… |
| `receiving-code-review` | global | Use when receiving code review feedback, before implementing suggestions, especially if feedback seems unclear or technically questionable -… |
| `redesign-existing-projects` | global | Upgrades existing websites and apps to premium quality. Audits current design, identifies generic AI patterns, and applies high-end design s… |
| `referrals` | coreyhaines31/marketingskills | When the user wants to create, optimize, or analyze a referral program, affiliate program, or word-of-mouth strategy. Also use when the user… |
| `remotion-best-practices` | remotion | Router for all Remotion skills |
| `remotion-captions` | remotion | Transcribing, displaying and animating captions |
| `remotion-create` | remotion | Create a new Remotion video |
| `remotion-docs` | remotion | Search Remotion documentation |
| `remotion-interactivity` | remotion | Structure Remotion markup for interactivity |
| `remotion-maps` | remotion | Remotion Map animation knowledge |
| `remotion-markup` | remotion | Content, animation and effects best practices |
| `remotion-multimedia` | remotion | Interacting with Mediabunny |
| `remotion-render` | remotion | Export a Remotion video |
| `remotion-saas` | remotion | Build an app with Remotion |
| `remotion-studio` | remotion | Preview a Remotion video |
| `remotion-upgrade` | remotion | Upgrade Remotion, and related packages |
| `requesting-code-review` | global | Use when completing tasks, implementing major features, or before merging to verify work meets requirements |
| `research` | global | Investigate a question against high-trust primary sources and capture the findings as a Markdown file in the repo. Use when the user wants a… |
| `resolving-merge-conflicts` | global | Use when you need to resolve an in-progress git merge/rebase conflict. |
| `revops` | coreyhaines31/marketingskills | When the user wants help with revenue operations, lead lifecycle management, or marketing-to-sales handoff processes. Also use when the user… |
| `runtime-config-source-of-truth` | codeskill | Resolve runtime configuration truth via online env pull -> DB rows -> code fallback chain, and align multi-environment differences with inst… |
| `saas-tenant-membership` | codeskill | Rules for SaaS multi-tenant membership provisioning. Use when designing or implementing tenant open, owner/admin assignment, or adding users… |
| `safe-refactor` | global | Restructure code while preserving behavior. Use for extraction, consolidation, ownership moves, or cleanup where verification must bracket s… |
| `saga-orchestration` | wshobson/agents | Implement saga patterns for distributed transactions and cross-aggregate workflows (2PC unavailable scenarios, compensation design). |
| `sales-enablement` | coreyhaines31/marketingskills | When the user wants to create sales collateral, pitch decks, one-pagers, objection handling docs, or demo scripts. Also use when the user me… |
| `schema` | coreyhaines31/marketingskills | When the user wants to add, fix, or optimize schema markup and structured data on their site. Also use when the user mentions "schema markup… |
| `security-and-hardening` | global | Hardens code against vulnerabilities. Use when auditing an input handler for vulnerabilities, when handling user input, authentication, data… |
| `claude-seo` | coreyhaines31/marketingskills | When the user wants to audit, review, or diagnose SEO issues on their site. Also use when the user mentions "SEO audit," "technical SEO," "w… |
| `security-review` | getsentry/skills | Security review of code changes (OWASP-oriented). Replaces the retired codex-exec wrapper from 2026-12-13 restore. |
| `gstack` | garrytan/gstack | Picks the right gstack skill: planning, review, QA, shipping, docs, security or design. 整族大包，SKILL.md 为路由器，子技能不单独出现于清单层。 |
| `wiki-agents-md` | microsoft/skills | 为缺 AGENTS.md 的仓库目录生成 agent 上下文文件（构建/测试/风格/结构/边界），Microsoft 官方 MIT。 |
| `clone-website` | JCodesMore/ai-website-cloner-template | Rebuild existing web pages as working local code (content/assets/responsive/interactions, incl. Framer); references/ 含 framer-and-motion 与 inspection-guide。 |
| `fast-anything` | EL4CTEO/fast-anything | Diagnose slow projects in any language (V3): profiling, catching bottlenecks, comparing optimizations before editing. 家族含 fast-optimize/port/verify。 |
| `fast-optimize` | EL4CTEO/fast-anything | 同一语言内对标定热点做性能改进：算法/缓存/批处理/内存/并发。 |
| `fast-port` | EL4CTEO/fast-anything | 跨语言移植评估与实施：选目标语言、对比原生扩展与同语言方案。 |
| `fast-verify` | EL4CTEO/fast-anything | 验证/对比/应用/撤销性能试验：行为保持性检查与 session 复核。 |
| `100x-engineer` | DeadInternetStudios/100x-engineer-skill | 提示词→形式化验证→生产级代码；规划/构建/打磨/验证/二审/报告六步。 |
| `rust-anything` | erkamyaman/rust-anything | Rust 移植行为一致性校验：记录原程序行为→对移植重放→标差异。 |
| `egm-bootstrap` | 本机既有（12-14 收编） | Bootstrap directory README.md files across a repository subtree. |
| `egm-brainstorm` | 本机既有（12-14 收编） | >- |
| `egm-draft` | 本机既有（12-14 收编） | >- |
| `egm-drift-report` | 本机既有（12-14 收编） | >- |
| `egm-lite` | 本机既有（12-14 收编） | >- |
| `egm-resolve` | 本机既有（12-14 收编） | >- |
| `egm-review` | 本机既有（12-14 收编） | >- |
| `egm-review-loop` | 本机既有（12-14 收编） | >- |
| `writing-beats` | 本机既有（12-14 收编） | Writing, exploit; assemble raw material into a journey of beats, grounding each term befor |
| `writing-fragments` | 本机既有（12-14 收编） | Writing, explore: mine raw fragments, no structure yet. |
| `writing-shape` | 本机既有（12-14 收编） | Writing, exploit: shape raw material into an article, paragraph by paragraph. |
| `writing-for-agents` | 本机既有（12-14 收编） | Writing documents for agents. Use when creating or editing skills, or modifying AGENTS.md  |
| `pptx` | 本机既有（12-14 收编） | Use this skill any time a .pptx or .potx file is involved in any way — as input, output, o |
| `xlsx` | 本机既有（12-14 收编） | Use this skill any time a spreadsheet file is the primary input or output. This means any  |
| `doc-coauthoring` | 本机既有（12-14 收编） | Guide users through a structured workflow for co-authoring documentation. Use when user wa |
| `algorithmic-art` | 本机既有（12-14 收编） | Creating algorithmic art using p5.js with seeded randomness and interactive parameter expl |
| `pptagent` | 本机既有（12-14 收编） | Create and revise editable PowerPoint presentations from a brief using HTML slide sources, |
| `hf-dangxiao-ppt-template` | 本机蒸馏（12-19 新建） | 「海锋总党校中青班」联通模板生成售前/上会 PPT：复制模板原页改文本，chrome 锁定，validate 门禁＋PowerPoint 原生验收。 |
| `senior-architect` | alirezarezvani/claude-skills | System architecture decisions with a written rationale: monolith vs microservices, database choice, scaling limits, ADRs, Mermaid diagrams. |
| `shadcn-app-components` | codeskill | shadcn SaaS 应用组件模板与三层分层。用于新建 shared 组件、空状态、页面头、工作区布局、或搭建 components/ui + shared + domain 结构时。 |
| `shipping-and-launch` | global | Prepares production launches. Use when preparing to deploy to production, or when asking what needs to be in place before shipping. Use when… |
| `signup` | coreyhaines31/marketingskills | When the user wants to optimize signup, registration, account creation, or trial activation flows. Also use when the user mentions "signup c… |
| `site-architecture` | coreyhaines31/marketingskills | When the user wants to plan, map, or restructure their website's page hierarchy, navigation, URL structure, or internal linking. Also use wh… |
| `sms` | coreyhaines31/marketingskills | When the user wants to plan, build, or optimize SMS or MMS marketing — including welcome flows, abandoned cart texts, post-purchase, win-bac… |
| `social` | coreyhaines31/marketingskills | When the user wants help creating, scheduling, or optimizing social media content for LinkedIn, Twitter/X, Instagram, TikTok, Facebook, or o… |
| `source-driven-development` | global | Grounds every implementation decision in official documentation. Use when you want to verify an approach against the official docs before im… |
| `spec-driven-development` | global | Creates specs before coding. Use when starting a new project, feature, or significant change and no specification exists yet. Use when draft… |
| `subagent-driven-development` | global | Use when executing implementation plans with independent tasks in the current session |
| `supabase` | global | Use when doing ANY task involving Supabase. Triggers: Supabase products (Database, Auth, Edge Functions, Realtime, Storage, Vectors, Cron, Q… |
| `supabase-postgres-best-practices` | global | Postgres performance optimization and best practices from Supabase. Use this skill when writing, reviewing, or optimizing Postgres queries, … |
| `surgical-patch` | global | Fix bugs and small behavior changes at the narrowest responsible layer. Use when regression proof, preserved surrounding behavior, and task-… |
| `systematic-debugging` | global | Use when encountering any bug, test failure, or unexpected behavior, before proposing fixes |
| `teach` | global | Teach the user a new skill or concept, within this workspace. disable-model-invocation: true argument-hint: "What would you like to learn about?" |
| `test-driven-development` | global | Use when implementing any feature or bugfix, before writing implementation code |
| `to-spec` | global | Turn the current conversation into a spec and publish it to the project issue tracker — no interview, just synthesis of what you've already discussed. |
| `to-tickets` | global | Break a plan, spec, or the current conversation into a set of tracer-bullet tickets, each declaring its blocking edges, published to the configured tr |
| `triage` | global | Move issues and external PRs through a state machine of triage roles — categorise, verify, grill if needed, and write agent-ready briefs. disable-mode |
| `ui-skills-root` | ui-skills | Use before UI-related work to select the smallest useful UI Skills context through the ui-skills CLI. |
| `using-agent-skills` | global | Discovers and invokes agent skills. Use when starting a session, or when you need to decide which skill or workflow applies to the piece of … |
| `using-git-worktrees` | global | Use when starting feature work that needs isolation from current workspace or before executing implementation plans - ensures an isolated wo… |
| `variant` | jakubkrehel | Builds multiple variants of a component you're working on and helps you iterate and pick one. |
| `vercel-cli-with-tokens` | global | Deploy and manage projects on Vercel using token-based authentication. Use when working with Vercel CLI using access tokens rather than inte… |
| `vercel-composition-patterns` | global | React composition patterns that scale. Use when refactoring components with boolean prop proliferation, building flexible component librarie… |
| `vercel-optimize` | global | Use for Vercel cost and performance optimization on deployed projects, especially Next.js, SvelteKit, Nuxt, and limited Astro apps. Collect … |
| `vercel-post-deploy-verify` | codeskill | Verify Vercel production after Ready: runtime logs, env/dialect mismatch, custom domain vs Deployment Protection. Use when deploy succeeded … |
| `vercel-react-best-practices` | global | React and Next.js performance optimization guidelines from Vercel Engineering. This skill should be used when writing, reviewing, or refacto… |
| `verification-before-completion` | global | Use when about to claim work is complete, fixed, or passing, before committing or creating PRs - requires running verification commands and … |
| `video` | coreyhaines31/marketingskills | When the user wants to create, generate, or produce video content using AI tools or programmatic frameworks. Also use when the user mentions… |
| `wayfinder` | global | Plan a huge chunk of work — more than one agent session can hold — as a shared map of decision tickets on your issue tracker, and resolve them one at  |
| `web-design-guidelines` | global | Review UI code for Web Interface Guidelines compliance. Use when asked to "review my UI", "check accessibility", "audit design", "review UX"… |
| `writing-plans` | global | Use when you have a spec or requirements for a multi-step task, before touching code |
| `writing-skills` | global | Use when creating new skills, editing existing skills, or verifying skills work before deployment |
