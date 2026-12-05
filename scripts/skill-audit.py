#!/usr/bin/env python3
"""skill-audit.py — 技能库治理盘点，产出三张清单（只报告，不执行任何禁用/删除）。

三张清单：
  1. 触发域重复分组   —— 按功能域聚类，读 description + 正文首节判断重叠度，给保留建议；
  2. 描述预算表       —— 每个 skill 的 name+description 字符数、全量合计、"压到一行"估算合计；
  3. 低频/大包候选    —— 同工具链自动注入的整族 + 体量大的包，列处置选项（保留/禁用/隔离）。

单一真相源 = ~/.agents/skills（其内约半数为软链，指向 repo global//codeskill/ 与 egm 插件目录，脚本按解析后的真实目录读取）。

用法:
    python3 scripts/skill-audit.py                 # 默认读 ~/.agents/skills，写 repo/audit/
    python3 scripts/skill-audit.py --root <dir> --out <dir> --date YYYY-MM-DD
    python3 scripts/skill-audit.py --json-only     # 只打印 JSON 到 stdout

设计约束：仅标准库；frontmatter 解析支持 inline / 引号 / 折叠(| > >- |-) 块标量；重叠度用中英混合分词的 Jaccard。
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import date
from pathlib import Path

HOME = Path.home()
DEFAULT_ROOT = HOME / ".agents" / "skills"
DEFAULT_OUT = Path(__file__).resolve().parent.parent / "audit"


# --------------------------------------------------------------------------- #
# frontmatter 解析
# --------------------------------------------------------------------------- #
def read_frontmatter(skill_md: Path) -> tuple[str, str]:
    """返回 (name, description)。支持 inline / 引号 / 块标量(| |- |> >- )。"""
    try:
        text = skill_md.read_text(encoding="utf-8", errors="replace")
    except Exception:
        return "", ""
    m = re.match(r"^---[ \t]*\n(.*?)(?:\n---[ \t]*\n|\n\.\.\.[ \t]*\n|\n---\s*$)",
                 text, re.S)
    block = m.group(1) if m else text[:4000]
    return _fm_get(block, "name"), _fm_get(block, "description")


def _fm_get(block: str, key: str) -> str:
    lines = block.split("\n")
    kv = re.compile(rf"^{key}:[ \t]*(.*)$")
    for i, line in enumerate(lines):
        mm = kv.match(line)
        if not mm:
            continue
        val = mm.group(1).strip()
        if val in {"|", "|-", "|+", ">", ">-", ">+", "|2", ">2"} or val == "":
            # 块标量：收集后续缩进行
            body: list[str] = []
            for nl in lines[i + 1:]:
                if nl.strip() == "":
                    body.append("")
                    continue
                if not re.match(r"^[ \t]+\S", nl):
                    break  # 回到顶层键，块结束
                body.append(nl.strip())
            joined = " ".join(x for x in body if x)
            return joined.strip().strip('"\'')
        # inline 值，去掉外层引号
        return val.strip('"\'')
    return ""


# --------------------------------------------------------------------------- #
# 度量
# --------------------------------------------------------------------------- #
def dir_stats(real: Path) -> tuple[int, int]:
    """返回 (file_count, total_bytes)，跟随符号链接已解析。"""
    fc = 0
    tot = 0
    for dp, _dirs, files in os_walk(real):
        for f in files:
            p = dp / f
            try:
                if p.is_symlink():
                    continue
                tot += p.stat().st_size
                fc += 1
            except Exception:
                pass
    return fc, tot


def os_walk(top: Path):
    import os
    for dp, dns, fns in os.walk(top):
        yield Path(dp), dns, fns


def body_first_section(skill_md: Path) -> str:
    """正文第一个 ## 段落的起始文字（用于人工判重叠，脚本仅存档摘要）。"""
    try:
        text = skill_md.read_text(encoding="utf-8", errors="replace")
    except Exception:
        return ""
    body = re.sub(r"^---.*?---", "", text, count=1, flags=re.S)
    m = re.search(r"^##\s+.+\n+(.+?)(?:\n##\s|\Z)", body, re.M | re.S)
    seg = (m.group(1) if m else body).strip()
    return re.sub(r"\s+", " ", seg)[:220]


def first_sentence(desc: str) -> str:
    """抽首句作为"压到一行"的估算。支持中英标点边界，兜底 200 字符。"""
    if not desc:
        return ""
    d = desc.strip()
    # 中文句号/感叹/问号优先；英文句子结束 = '.' 后跟空格+非小写或行尾
    best = len(d)
    for term in "。！？;；":
        i = d.find(term)
        if 0 <= i < best:
            best = i + 1
    for m in re.finditer(r"\.(?=\s|$)", d):
        if m.start() + 1 < best:
            best = m.start() + 1
            break
    cut = d[:best].strip()
    if len(cut) < 8:
        cut = d[:200]
    return cut[:200]


# 中英混合分词：ASCII 词 + CJK 字符二元组
_ASCII = re.compile(r"[a-z0-9]+")
_CJK = re.compile(r"[一-鿿]")


def tokens(s: str) -> set[str]:
    s = s.lower()
    toks = set(_ASCII.findall(s))
    cjk = _CJK.findall(s)
    for a, b in zip(cjk, cjk[1:]):
        toks.add(a + b)
    return toks


def jaccard(a: set[str], b: set[str]) -> float:
    if not a or not b:
        return 0.0
    return round(len(a & b) / len(a | b), 3)


# --------------------------------------------------------------------------- #
# 家族 / 功能域
# --------------------------------------------------------------------------- #
FAMILY_PREFIXES = ("dingtalk-", "thcli-", "egm-", "vercel-", "better-",
                   "ponytail", "baseline-", "fixing-", "writing-")

# 主人本轮点名要覆盖的疑似重复组（含保留建议 + 理由 + 风险级别）
# risk: "zero" = 直接禁用零风险；"decide" = 需主人拍板；"keep-both" = 实测互补不重复
REQUIRED_GROUPS = [
    {
        "id": "api",
        "title": "API 设计",
        "members": ["api-and-interface-design", "api-design-principles"],
        "suggested_keep": ["api-and-interface-design"],
        "disable_candidates": ["api-design-principles"],
        "risk": "decide",
        "rationale": "两者都触发『设计 API / REST / GraphQL / 模块边界』。api-and-interface-design 是超集"
                     "（额外覆盖 module boundary、前后端契约），触发句更精准；api-design-principles 措辞偏营销"
                     "（delight developers）。建议保留超集，但二者内容质量需主人二选一确认。",
    },
    {
        "id": "arch",
        "title": "架构设计",
        "members": ["architecture-designer", "senior-architect", "architecture-patterns"],
        "suggested_keep": ["architecture-designer", "architecture-patterns"],
        "disable_candidates": ["senior-architect"],
        "risk": "decide",
        "rationale": "architecture-designer ≈ senior-architect 高度重叠（都：高层系统设计 + ADR + 图 + 权衡 + 扩展性）。"
                     "architecture-patterns 是另一维度（Clean/Hexagonal/DDD 的实现模式），保留。"
                     "二选一建议在 designer/architect 间由主人按内容质量定，倾向 designer（描述更完整、带评审与选型）。",
    },
    {
        "id": "ui-review",
        "title": "UI 审查（六个 + better-interface）",
        "members": ["better-ui", "improve-ui", "impeccable", "baseline-ui",
                    "design-review", "design-taste-frontend", "better-interface"],
        "suggested_keep": ["design-review", "improve-ui", "baseline-ui"],
        "disable_candidates": ["impeccable", "better-ui", "design-taste-frontend", "better-interface"],
        "risk": "decide",
        "rationale": "最密集的一组，属编辑口味判断，非零风险。design-review/better-interface/improve-ui 都是"
                     "『评审既有界面→排序问题』高度同构；impeccable 是 3.4MB 巨型包且正文覆盖 design/redesign/"
                     "audit/polish/animate 几乎吞掉其余全部，重叠最高，建议优先隔离；baseline-ui(快修) 与 "
                     "design-taste-frontend(landing/anti-slop) 与 better-ui(原子值 polish) 三者部分重叠。"
                     "lean 建议留 design-review + improve-ui(产出给别的 agent 的实施计划) + baseline-ui(快修)。",
    },
    {
        "id": "vercel",
        "title": "Vercel 部署族",
        "members": ["deploy-to-vercel", "vercel-cli-with-tokens", "vercel-react-best-practices",
                    "vercel-composition-patterns", "vercel-optimize", "vercel-post-deploy-verify"],
        "suggested_keep": ["deploy-to-vercel", "vercel-react-best-practices",
                           "vercel-optimize", "vercel-post-deploy-verify"],
        "disable_candidates": ["vercel-cli-with-tokens", "vercel-composition-patterns"],
        "risk": "decide",
        "rationale": "非整族重复，而是两对重叠 + 两个独立：deploy-to-vercel ≈ vercel-cli-with-tokens"
                     "（都『部署到 Vercel』，后者是 token 非交互/CI 特化，若很少用 token 流可禁）；"
                     "vercel-react-best-practices ⊃ vercel-composition-patterns（都 React/Next 代码质量，"
                     "composition 更窄）。vercel-optimize(成本/性能，指标驱动) 与 post-deploy-verify(部署后校验) 独立，保留。"
                     "均来自 Vercel 官方上游，除非为预算否则不急砍。",
    },
    {
        "id": "competitor",
        "title": "竞品（疑似重复，实为互补）",
        "members": ["competitor-profiling", "competitors"],
        "suggested_keep": ["competitor-profiling", "competitors"],
        "disable_candidates": [],
        "risk": "keep-both",
        "rationale": "读正文确认二者是上下游关系而非重复：competitor-profiling = 从 URL 调研竞品产出 profile；"
                     "competitors = 基于 profile 生成对比/替代页(SEO)。两者描述互相指认（『For creating comparison pages, see competitors』）。"
                     "建议都保留，不构成裁剪项。",
    },
    {
        "id": "a11y",
        "title": "无障碍修复",
        "members": ["fixing-accessibility", "better-accessibility"],
        "suggested_keep": ["better-accessibility"],
        "disable_candidates": ["fixing-accessibility"],
        "risk": "decide",
        "rationale": "高度重叠：都『审计并修复 a11y（ARIA/键盘/焦点/对比/表单）vs WCAG』。better-accessibility 属 "
                     "better-* 成套且明示 WCAG 2.2、含动效/缩放；fixing-accessibility 更早、口径更窄。倾向保留 better-accessibility，"
                     "需主人就正文质量确认。",
    },
    {
        "id": "dingtalk",
        "title": "钉钉 MultiSkill 家族（族内重叠评估）",
        "members": [],  # 运行时按前缀填充
        "family": "dingtalk-",
        "suggested_keep": [],  # 见 list3：整族单元处置
        "disable_candidates": [],
        "risk": "decide",
        "rationale": "族内按钉钉产品线切分（aicard/aisearch/aitable/calendar/chat/contact/doc/drive/event/"
                     "mail/minutes/misc/shared/tag/todo/wiki），描述内已互相声明边界（『不做 X 走 Y』），"
                     "族内重叠低，不建议族内去重。真正的问题是整族 16 条的目录税 → 归入 list3 低频大包：若少用钉钉，按安装层整族禁用；若常用则保留全部。",
    },
    {
        "id": "thcli",
        "title": "腾讯云 TokenHub 家族（族内重叠评估）",
        "members": [],
        "family": "thcli-",
        "suggested_keep": [],
        "disable_candidates": [],
        "risk": "decide",
        "rationale": "族内按 TokenHub 资源域切分（3d/agent/audio/auth/chat/doctor/endpoint/image/key/models/"
                     "monitor/overview/plan/shared/tokenhub-docs/usage/video），多为只读查询、边界清晰。"
                     "唯一可见的族内重叠：thcli-agent（一键接入本地工具）与 thcli-tokenhub-docs（含把模型接入各类工具的"
                     "配置模板）在『工具集成配置』上部分重合。整族 17 条目录税大 → 归入 list3：少用则整族禁用，族内最多考虑合并 agent/tokenhub-docs。",
    },
]

# 次要自动聚类词表（覆盖其余 skill，触发域聚类）
AUTO_DOMAINS = {
    "代码评审": ["code review", "code-review", "reviewing pull", "review the diff", "pr review", "approve a pull"],
    "调试排障": ["debug", "diagnose", "root cause", "error recovery", "why it broke", "stack trace"],
    "测试驱动": ["test-driven", "tdd", "write tests", "red-green", "coverage", "unit test"],
    "计划与规格": ["plan", "spec", "requirement", "breakdown", "tasks", "to-spec", "implement-spec"],
    "Git 工作流": ["git", "commit", "branch", "worktree", "merge", "rebase", "pre-commit"],
    "写作/文档": ["writ", "document", "documentation", "copy", "prose", "beats", "fragments"],
    "营销增长": ["marketing", "seo", "conversion", "cro", "cold email", "outbound", "offer", "funnel", "campaign"],
    "安全": ["security", "auth", "vulnerab", "owasp", "secrets", "credential"],
    "部署发布": ["deploy", "release", "launch", "ship", "publish", "rollout"],
    "数据库/后端": ["database", "schema", "migration", "sql", "orm", "backend", "saga", "queue"],
    "可观测性": ["observab", "instrument", "metrics", "logs", "tracing", "telemetry"],
    "UI 视觉/组件": ["ui", "component", "design system", "css", "tailwind", "shadcn", "animation", "motion"],
}


def detect_family(name: str) -> str:
    for p in FAMILY_PREFIXES:
        if name.startswith(p):
            return p.rstrip("-")
    return ""


def codex_disabled(cfg: Path) -> set[str]:
    """从 ~/.codex/config.toml 读出 enabled=false 的 SKILL.md 绝对路径集合。"""
    dis: set[str] = set()
    if not cfg or not cfg.exists():
        return dis
    text = cfg.read_text(encoding="utf-8", errors="replace")
    for block in re.findall(r"\[\[skills\.config\]\](.*?)(?=\[\[|\Z)", text, re.S):
        p = re.search(r'path\s*=\s*"([^"]+)"', block)
        e = re.search(r"enabled\s*=\s*(\w+)", block)
        if p and e and e.group(1).lower() == "false":
            dis.add(p.group(1))
    return dis


# --------------------------------------------------------------------------- #
# 采集
# --------------------------------------------------------------------------- #
def collect(root: Path, disabled: set[str] | None = None) -> list[dict]:
    disabled = disabled or set()
    records = []
    for entry in sorted(root.iterdir()):
        if entry.name.startswith("."):
            continue
        real = entry.resolve()
        skill_md = real / "SKILL.md"
        if not skill_md.exists():
            continue
        name, desc = read_frontmatter(skill_md)
        name = name or entry.name
        fc, size = dir_stats(real)
        nl = len(name)
        dl = len(desc)
        fs = first_sentence(desc)
        agents_path = str(root / entry.name / "SKILL.md")
        is_dis = agents_path in disabled
        records.append({
            "dir": entry.name,
            "name": name,
            "is_symlink": entry.is_symlink(),
            "target": str(real) if entry.is_symlink() else "",
            "codex_disabled": is_dis,
            "description": desc,
            "name_len": nl,
            "desc_len": dl,
            "budget_len": nl + dl,
            "first_sentence": fs,
            "oneline_len": nl + len(fs),
            "file_count": fc,
            "bytes": size,
            "family": detect_family(entry.name),
            "first_section": body_first_section(skill_md),
            "_tok": tokens(desc),
        })
    return records


# --------------------------------------------------------------------------- #
# 清单 1：触发域重复分组
# --------------------------------------------------------------------------- #
def build_groups(records: list[dict]) -> list[dict]:
    by_dir = {r["dir"]: r for r in records}
    fam_members: dict[str, list[str]] = {}
    for r in records:
        if r["family"]:
            fam_members.setdefault(r["family"], []).append(r["dir"])

    assigned = set()
    groups: list[dict] = []

    def pair_scores(members: list[str]) -> list[dict]:
        scored = []
        for i in range(len(members)):
            for j in range(i + 1, len(members)):
                a, b = by_dir.get(members[i]), by_dir.get(members[j])
                if not a or not b:
                    continue
                sc = jaccard(a["_tok"], b["_tok"])
                if sc >= 0.28:
                    scored.append({"pair": [members[i], members[j]], "jaccard": sc})
        return sorted(scored, key=lambda x: -x["jaccard"])

    for g in REQUIRED_GROUPS:
        members = list(g["members"])
        if g.get("family"):
            members = sorted(fam_members.get(g["family"].rstrip("-"), []))
        members = [m for m in members if m in by_dir]
        assigned.update(members)
        groups.append({
            "id": g["id"],
            "title": g["title"],
            "kind": "curated",
            "members": members,
            "count": len(members),
            "overlap_pairs": pair_scores(members) if len(members) <= 20 else [],
            "suggested_keep": g.get("suggested_keep", []),
            "disable_candidates": g.get("disable_candidates", []),
            "risk": g.get("risk", ""),
            "rationale": g.get("rationale", ""),
        })

    # 自动功能域聚类（覆盖剩余 skill）
    auto_members: dict[str, list[str]] = {}
    for r in records:
        if r["dir"] in assigned:
            continue
        hay = (r["name"] + " " + r["description"]).lower()
        best, hits = "", 0
        for dom, kws in AUTO_DOMAINS.items():
            h = sum(1 for k in kws if k in hay)
            if h > hits:
                best, hits = dom, h
        if best and hits >= 1:
            auto_members.setdefault(best, []).append(r["dir"])
    for dom, members in sorted(auto_members.items(), key=lambda kv: -len(kv[1])):
        if len(members) < 2:
            continue
        op = pair_scores(members)
        if not op:
            continue
        # 仅保留真正出现在重叠对里的成员，去掉关键词弱匹配的噪声
        involved: list[str] = []
        for p in op:
            for m in p["pair"]:
                if m not in involved:
                    involved.append(m)
        if len(involved) < 2:
            continue
        groups.append({
            "id": f"auto:{dom}",
            "title": f"[次要] {dom} 域聚集",
            "kind": "auto",
            "members": sorted(involved),
            "count": len(involved),
            "overlap_pairs": op[:8],
            "suggested_keep": [],
            "disable_candidates": [],
            "risk": "review",
            "rationale": f"按描述关键词聚到『{dom}』域、且正文描述确有重叠（Jaccard≥0.28）的候选对；"
                         "只列参与重叠的成员，属自动提示，未逐一读正文核实，主人复核后再定去留。",
        })
    return groups


# --------------------------------------------------------------------------- #
# 清单 2 / 3
# --------------------------------------------------------------------------- #
def build_budget(records: list[dict]) -> dict:
    total = sum(r["budget_len"] for r in records)
    oneline = sum(r["oneline_len"] for r in records)
    dis = [r for r in records if r.get("codex_disabled")]
    eff_total = total - sum(r["budget_len"] for r in dis)
    eff_oneline = oneline - sum(r["oneline_len"] for r in dis)
    return {
        "skill_count": len(records),
        "codex_disabled_count": len(dis),
        "effective_count": len(records) - len(dis),
        "total_budget_chars": total,
        "estimated_oneline_chars": oneline,
        "effective_budget_chars": eff_total,
        "effective_oneline_chars": eff_oneline,
        "save_if_one_line": total - oneline,
        "save_pct": round((total - oneline) / total * 100, 1) if total else 0,
        "rows": [
            {"dir": r["dir"], "budget": r["budget_len"],
             "oneline": r["oneline_len"], "desc": r["description"][:80]}
            for r in sorted(records, key=lambda x: -x["budget_len"])
        ],
    }


def build_families_large(records: list[dict], large_bytes=300_000, large_files=100) -> dict:
    fam: dict[str, dict] = {}
    for r in records:
        if not r["family"]:
            continue
        f = fam.setdefault(r["family"], {"members": [], "bytes": 0, "budget": 0})
        f["members"].append(r["dir"])
        f["bytes"] += r["bytes"]
        f["budget"] += r["budget_len"]
    families = []
    OPTS = "处置选项: 保留(确实天天用) / 禁用整族(Codex [[skills.config]] path 或安装层不链) / 隔离(挪出扫描路径 ~/.agents/_quarantine/)"
    for name, f in sorted(fam.items(), key=lambda kv: -len(kv[1]["members"])):
        families.append({
            "family": name, "count": len(f["members"]), "bytes": f["bytes"],
            "budget_chars": f["budget"], "members": sorted(f["members"]),
            "note": OPTS,
        })
    large = [
        {"dir": r["dir"], "bytes": r["bytes"], "file_count": r["file_count"],
         "budget": r["budget_len"]}
        for r in sorted(records, key=lambda x: -x["bytes"])
        if r["bytes"] >= large_bytes or r["file_count"] >= large_files
    ]
    return {"toolchain_families": families, "large_packages": large,
            "note": "整族多为同一工具链自动注入（如 thcli/dingtalk/egm），族内已按产品/资源切分；"
                    "治理点在『整族是否留用』而非族内去重。大包（gstack 嵌套 72 子技能、modern-web-guidance 等）宜隔离不删除。"}


# --------------------------------------------------------------------------- #
# 渲染
# --------------------------------------------------------------------------- #
def fmt_kb(b: int) -> str:
    if b >= 1_000_000:
        return f"{b/1_000_000:.1f} MB"
    return f"{b/1000:.0f} KB"


def render_md(audit: dict) -> str:
    meta = audit["meta"]
    L = []
    L.append(f"# Skill 库治理盘点报告 · {meta['date']}")
    L.append("")
    L.append(f"- 真相源：`{meta['root']}`（skill 数 {meta['skill_count']}，软链条目 {meta['symlink_count']}）")
    L.append(f"- 描述预算全量合计：**{meta['budget_total_chars']} 字符**（name+description）；"
             f"压到一行估算 {meta['budget_oneline_chars']} 字符（省 {meta['budget_save_pct']}%）。")
    L.append("- 本报告只盘点，**不执行任何禁用/删除**；处置待主人裁定。")
    L.append("")

    L.append("## 清单 1 · 触发域重复分组")
    L.append("")
    for g in audit["list1_groups"]:
        risk_tag = {"zero": "零风险可直接禁", "decide": "需主人拍板",
                    "keep-both": "实测互补·建议都留", "review": "自动提示·待复核"}.get(g["risk"], g["risk"])
        badge = "🟢" if g["risk"] == "zero" else ("🔴" if g["risk"] == "decide" else
                                                 ("✅" if g["risk"] == "keep-both" else "🟡"))
        L.append(f"### {badge} {g['title']}  （{risk_tag}）")
        L.append(f"- 成员({g['count']})：{', '.join(g['members'])}")
        if g.get("suggested_keep"):
            L.append(f"- 建议保留：{', '.join(g['suggested_keep'])}")
        if g.get("disable_candidates"):
            L.append(f"- 建议禁用/合并候选：{', '.join(g['disable_candidates'])}")
        top = g.get("overlap_pairs", [])[:3]
        if top:
            L.append("- 重叠度(Jaccard)：" + "；".join(f"{'/'.join(p['pair'])}={p['jaccard']}" for p in top))
        L.append(f"- 依据：{g['rationale']}")
        L.append("")

    L.append("## 清单 2 · 描述预算表")
    L.append("")
    b = audit["list2_budget"]
    L.append(f"- skill 数：{b['skill_count']}　全量合计：**{b['total_budget_chars']} 字符**")
    L.append(f"- Codex 已禁用 {b['codex_disabled_count']} 条 → 有效 {b['effective_count']} 条，"
             f"**有效预算 {b['effective_budget_chars']} 字符**（这才是 Codex 实际装载的目录税）。")
    L.append(f"- 压到一行估算合计：{b['estimated_oneline_chars']} 字符　→ 可省 {b['save_if_one_line']} 字符（{b['save_pct']}%）")
    L.append(f"- 参考：Codex 技能清单预算官方上限约 10000 字符；当前全量 {b['total_budget_chars']} 远超，靠 Codex path 禁用收敛。")
    L.append("")
    L.append("最吃预算 Top 20（name+description 字符）：")
    L.append("")
    L.append("| Skill | budget | 压一行 | 描述前 60 字 |")
    L.append("|---|--:|--:|---|")
    for r in b["rows"][:20]:
        L.append(f"| `{r['dir']}` | {r['budget']} | {r['oneline']} | {r['desc'][:60]} |")
    L.append("")

    L.append("## 清单 3 · 低频 / 大包候选")
    L.append("")
    f3 = audit["list3_families_large"]
    L.append("### 同工具链自动注入的整族")
    L.append("")
    L.append("| 家族 | 条数 | 合计预算字符 | 合计包体 |")
    L.append("|---|--:|--:|--:|")
    for f in f3["toolchain_families"]:
        L.append(f"| `{f['family']}-*` | {f['count']} | {f['budget_chars']} | {fmt_kb(f['bytes'])} |")
    L.append("")
    L.append(f3["note"])
    L.append("")
    L.append("### 体量大的包（≥300KB 或 ≥100 文件）")
    L.append("")
    L.append("| Skill | 包体 | 文件数 | budget |")
    L.append("|---|--:|--:|--:|")
    for r in f3["large_packages"][:20]:
        L.append(f"| `{r['dir']}` | {fmt_kb(r['bytes'])} | {r['file_count']} | {r['budget']} |")
    L.append("")
    return "\n".join(L)


# --------------------------------------------------------------------------- #
# main
# --------------------------------------------------------------------------- #
def main() -> int:
    ap = argparse.ArgumentParser(description="技能库治理三清单盘点（只读）")
    ap.add_argument("--root", default=str(DEFAULT_ROOT), help="canonical skills 目录")
    ap.add_argument("--out", default=str(DEFAULT_OUT), help="输出目录（写 audit.json/audit.md）")
    ap.add_argument("--date", default=date.today().isoformat())
    ap.add_argument("--codex-config", default=str(HOME / ".codex" / "config.toml"),
                    help="用于标注 Codex enabled=false 的 config.toml")
    ap.add_argument("--json-only", action="store_true", help="只把 JSON 打到 stdout，不落盘")
    args = ap.parse_args()

    root = Path(args.root).expanduser()
    if not root.exists():
        print(f"root not found: {root}", file=sys.stderr)
        return 2

    disabled = codex_disabled(Path(args.codex_config).expanduser())
    records = collect(root, disabled)
    groups = build_groups(records)
    budget = build_budget(records)
    fam = build_families_large(records)

    audit = {
        "meta": {
            "date": args.date,
            "root": str(root),
            "skill_count": len(records),
            "symlink_count": sum(1 for r in records if r["is_symlink"]),
            "budget_total_chars": budget["total_budget_chars"],
            "budget_oneline_chars": budget["estimated_oneline_chars"],
            "budget_save_pct": budget["save_pct"],
            "codex_disabled_count": budget["codex_disabled_count"],
            "effective_count": budget["effective_count"],
            "effective_budget_chars": budget["effective_budget_chars"],
        },
        "list1_groups": groups,
        "list2_budget": budget,
        "list3_families_large": fam,
        "skills": [
            {k: v for k, v in r.items() if k != "_tok"} for r in
            sorted(records, key=lambda x: x["dir"])
        ],
    }
    # strip helper token set from json output
    for r in audit["skills"]:
        r.pop("_tok", None)

    if args.json_only:
        print(json.dumps(audit, ensure_ascii=False, indent=2))
        return 0

    out = Path(args.out).expanduser()
    out.mkdir(parents=True, exist_ok=True)
    jpath = out / "skill-audit.json"
    mpath = out / "skill-audit.md"
    jpath.write_text(json.dumps(audit, ensure_ascii=False, indent=2), encoding="utf-8")
    mpath.write_text(render_md(audit), encoding="utf-8")

    print(f"[skill-audit] skills={audit['meta']['skill_count']} "
          f"symlinks={audit['meta']['symlink_count']} "
          f"budget={audit['meta']['budget_total_chars']}ch "
          f"codex_disabled={audit['meta']['codex_disabled_count']} "
          f"effective={audit['meta']['effective_count']}/{audit['meta']['effective_budget_chars']}ch")
    print(f"  groups={len(groups)}  families={len(fam['toolchain_families'])}  "
          f"large_pkgs={len(fam['large_packages'])}")
    print(f"  wrote {jpath}")
    print(f"  wrote {mpath}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
