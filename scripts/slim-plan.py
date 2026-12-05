#!/usr/bin/env python3
"""slim-plan.py — 描述瘦身「只读方案生成器」。
为有效 skill（未被 Codex 禁用）逐一算出：
  - 当前 description 字符数
  - 保守瘦身（仅删跨指针对手句子：'For X, see Y.' / 'See Y for …'，不动任何触发词/反触发）长度+省量
  - 激进一行（抽首句，通常毁触发词，仅列数对照）长度+省量
并标注 backing=repo/realdir（repo 编辑会与协调者在途 dedup 冲突）。
不修改任何 SKILL.md，只产 audit/slim-plan.{md,json}。
用法: python3 scripts/slim-plan.py [--root ~/.agents/skills] [--audit audit/skill-audit.json] [--out audit/]
"""
from __future__ import annotations
import argparse, json, re, sys
from pathlib import Path

HOME = Path.home()
ROOT = Path(__file__).resolve().parent.parent


def is_nav_sentence(s: str) -> bool:
    t = s.strip()
    if not t:
        return False
    # 形如 "For <topic>, see <skill>." 或 "See <skill> for <topic>."（句尾的纯导航）
    if re.search(r"for [^.]{1,40}, see [^.]{1,40}\.?\s*$", t, re.I):
        return True
    if re.match(r"^(For|See)\b[^.]*\bsee\b[^.]*\.?\s*$", t, re.I) and len(t) < 120:
        return True
    return False

def split_sentences(d: str) -> list[str]:
    parts = re.split(r"(?<=[.。])\s+", d.strip())
    return [p for p in parts if p]

def conservative(d: str) -> tuple[str, list[str]]:
    kept, removed = [], []
    for s in split_sentences(d):
        if is_nav_sentence(s):
            removed.append(s)
        else:
            kept.append(s)
    return (" ".join(kept), removed)

def first_sentence(d: str) -> str:
    ss = split_sentences(d)
    return ss[0] if ss else ""

def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=str(HOME / ".agents" / "skills"))
    ap.add_argument("--audit", default=str(ROOT / "audit" / "skill-audit.json"))
    ap.add_argument("--out", default=str(ROOT / "audit"))
    a = ap.parse_args()

    root = Path(a.root).expanduser()
    audit = json.loads(Path(a.audit).expanduser().read_text(encoding="utf-8"))
    rows = []
    for rec in audit["skills"]:
        if rec["codex_disabled"]:
            continue
        n = rec["dir"]
        desc = rec["description"]
        cons, removed = conservative(desc)
        fs = first_sentence(desc)
        p = root / n
        backing = "repo" if (p.is_symlink() and str(p.resolve()).startswith(str(ROOT))) else ("realdir" if not p.is_symlink() else "plugin")
        # 触发词保留检查：保守版是否丢了原句里出现过的反斜杠技术词（启发式：ASCII 词集合）
        def toks(s):
            return set(re.findall(r"[a-z]{3,}", s.lower()))
        lost = sorted(toks(" ".join(removed)) - toks(cons))
        rows.append({
            "dir": n, "backing": backing, "len": len(desc),
            "cons_len": len(cons), "cons_save": len(desc) - len(cons),
            "nav_removed": removed, "cons_lost_tokens": lost,
            "one_line": len(n) + len(fs),
        })
    rows.sort(key=lambda r: -r["cons_save"])
    tot = sum(r["len"] for r in rows)
    cons_tot = sum(r["cons_len"] for r in rows)
    one_tot = sum(r["one_line"] for r in rows)
    apply_rows = [r for r in rows if r["cons_save"] > 0]
    risky = [r for r in apply_rows if r["cons_lost_tokens"]]

    out = Path(a.out).expanduser()
    out.mkdir(parents=True, exist_ok=True)
    (out / "slim-plan.json").write_text(json.dumps(rows, ensure_ascii=False, indent=2), encoding="utf-8")

    L = []
    L.append("# 描述瘦身方案（只读·未执行）\n")
    L.append(f"- 有效 skill {len(rows)} 个，description 合计 **{tot}** 字符。")
    L.append(f"- **保守法**（仅删跨指针对手句，不碰任何触发/反触发词）：可瘦身 {len(apply_rows)} 个，省 **{tot-cons_tot}** 字符（{(tot-cons_tot)/tot*100:.1f}%）。")
    L.append(f"- 激进抽首句：合计约 {one_tot} 字符，但会删掉 Enumerated 触发场景与反触发（见 git-workflow/xlsx），**不建议**。")
    L.append(f"- ⚠ 保守法中 {len(risky)} 个删除句含独有词，需人工确认非触发词；{sum(1 for r in apply_rows if r['backing']=='repo')} 个落 repo `global/`（与协调者 91 处 in-flight dedup 冲突风险）。")
    L.append("")
    L.append("## 保守法可瘦身项（按省量排）\n")
    L.append("| Skill | backing | len→cons | 省 | 删除句含独有词 |")
    L.append("|---|---|--:|--:|---|")
    for r in apply_rows[:40]:
        flag = ", ".join(r["cons_lost_tokens"][:6]) or "—(纯导航，安全)"
        L.append(f"| `{r['dir']}` | {r['backing']} | {r['len']}→{r['cons_len']} | {r['cons_save']} | {flag} |")
    L.append("")
    L.append("## 样例 before/after（保守法实际删除的句子）\n")
    for r in apply_rows[:6]:
        L.append(f"### `{r['dir']}`  省 {r['cons_save']} 字符，删:")
        for s in r["nav_removed"]:
            L.append(f"- ~~{s}~~")
        L.append("")
    (out / "slim-plan.md").write_text("\n".join(L), encoding="utf-8")
    print(f"[slim-plan] effective={len(rows)} desc_total={tot} conservative_save={tot-cons_tot} "
          f"(apply_to={len(apply_rows)}, needs_review={len(risky)}, repo_tracked={sum(1 for r in apply_rows if r['backing']=='repo')})")
    print(f"  wrote {out/'slim-plan.md'}")
    return 0

if __name__ == "__main__":
    sys.exit(main())
