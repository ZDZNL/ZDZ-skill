"""ZDZ SkillRouter — tag matcher + router for the four-layer primitive index.

Usage:
    from scripts.skillrouter import match, route, load_index

    # 关键词→skill 匹配
    matches = match("因果推断")
    # 完整路由建议
    decision = route("帮我看下这个架构方案")

CLI:
    python scripts/skillrouter.py match "因果推断"
    python scripts/skillrouter.py route "重构 entity extractor"
    python scripts/skillrouter.py list --layer engineering
"""

from __future__ import annotations

import re
import sys
from pathlib import Path
from typing import Literal

ROOT = Path(__file__).resolve().parent.parent
INDEX_PATH = ROOT / "AGENT_TAG_INDEX.md"


# ── Intent classification ─────────────────────────────

Intent = Literal["coding", "verification", "philosophy", "history", "product", "unknown"]

# Domain-specific signals (weight 2) vs generic signals (weight 1)
# domain-specific = 哲学/历史/验证等强意图信号; generic = 通用工程词
INTENT_SIGNALS_DOMAIN: dict[str, list[str]] = {
    "verification": ["测试", "验证", "审计", "回归", "通过标准", "gate", "verify", "test"],
    "philosophy": ["因果", "话语", "范式", "前见", "方法论", "语言游戏", "家族相似", "档案", "沉默", "本体论", "诠释", "多元", "权力"],
    "history": ["历史学家", "庞冠群", "邢来顺", "詹娜", "法国史", "德国史", "史学", "史料"],
    "product": ["产品", "用户场景", "市场方向", "产品定位"],
}

INTENT_SIGNALS_GENERIC: dict[str, list[str]] = {
    "coding": ["架构", "方案", "重构", "代码", "实现", "模块", "函数", "bug", "修复", "性能", "优化",
               "功能", "开发", "任务", "规划", "维护", "新功能", "大任务"],
}


def classify_intent(query: str) -> Intent:
    """自然语言意图分类。返回 5 类之一. domain-specific 信号权重 2."""
    q = query.lower()
    scores: dict[str, int] = {k: 0 for k in set(
        list(INTENT_SIGNALS_DOMAIN.keys()) + list(INTENT_SIGNALS_GENERIC.keys())
    )}
    for intent, signals in INTENT_SIGNALS_DOMAIN.items():
        scores[intent] += 2 * sum(1 for s in signals if s.lower() in q)
    for intent, signals in INTENT_SIGNALS_GENERIC.items():
        scores[intent] += sum(1 for s in signals if s.lower() in q)
    best = max(scores, key=scores.get)
    return best if scores[best] > 0 else "unknown"


# ── AGENT_TAG_INDEX.md parser ─────────────────────────

def load_index(path: Path | str | None = None) -> list[dict]:
    """Parse AGENT_TAG_INDEX.md four-layer structure.

    Returns list of skills with: name, layer, type, domain, function, method, path.
    Tolerates both four-layer (target) and legacy flat structure.
    """
    p = Path(path) if path else INDEX_PATH
    if not p.exists():
        return []

    content = p.read_text(encoding="utf-8", errors="replace")
    skills: list[dict] = []
    current_layer: str | None = None

    for line in content.split("\n"):
        stripped = line.strip()

        # Detect layer header
        if stripped.startswith("## ") and ("Layer" in stripped or "Primitives" in stripped or "Subagents" in stripped):
            header = stripped.lstrip("# ").strip()
            current_layer = _normalize_layer(header)

        # Detect table row
        if stripped.startswith("|") and not stripped.startswith("|--") and not stripped.startswith("|-"):
            parts = [c.strip() for c in stripped.split("|")]
            parts = [p for p in parts if p != ""]
            if len(parts) >= 2 and parts[0] not in ("Entity", "Name"):
                skill = _parse_row(parts, current_layer)
                if skill:
                    skills.append(skill)

    return skills


def _normalize_layer(header: str) -> str | None:
    h = header.lower()
    if "subagent" in h or "agents（" in h or "agents(" in h: return "subagents"
    if "engineering" in h or "mattpocock" in h or "karpathy" in h: return "engineering"
    if "philosoph" in h: return "philosophical"
    if "product" in h: return "product"
    if "perspective skill" in h: return "perspective"
    if "tool skill" in h or "tool" in h: return "tool"
    if "dispatch rule" in h: return None  # 非表格段
    return None


def _parse_row(parts: list[str], layer: str | None) -> dict | None:
    """Parse a table row into a skill dict. Tolerates 4-7 column variants."""
    name = parts[0]
    if name in ("---", ""):
        return None
    skill = {
        "name": name,
        "layer": layer or "unknown",
        "type": parts[1] if len(parts) > 1 else "-",
        "domain": parts[2] if len(parts) > 2 else "-",
        "function": parts[3] if len(parts) > 3 else "-",
        "method": parts[4] if len(parts) > 4 else "-",
        "path": parts[5] if len(parts) > 5 else "-",
    }
    return skill


# ── Matcher ───────────────────────────────────────────

def match(query: str, top_k: int = 3, path: Path | str | None = None) -> list[dict]:
    """Match query keywords to skills. Returns top_k by score.

    Scoring: domain match (3) > function match (2) > method match (1) > name substring (1).
    """
    skills = load_index(path)
    if not skills:
        return []

    q = query.lower()
    q_tokens = set(re.split(r"[\s,，。、;；]+", q))
    q_tokens = {t for t in q_tokens if t}

    scored: list[tuple[int, dict]] = []
    for s in skills:
        score = 0
        domain = s.get("domain", "").lower()
        function = s.get("function", "").lower()
        method = s.get("method", "").lower()
        name = s.get("name", "").lower()

        for tok in q_tokens:
            if tok in domain and domain != "-":
                score += 3
            if tok in function and function != "-":
                score += 2
            if tok in method and method != "-":
                score += 1
            if tok in name:
                score += 1

        if score > 0:
            scored.append((score, s))

    scored.sort(key=lambda x: x[0], reverse=True)
    results = []
    for score, s in scored[:top_k]:
        out = dict(s)
        out["score"] = score
        results.append(out)
    return results


# ── Router (full dispatch suggestion) ─────────────────

# 固定召集规则：什么 intent 必调谁
FIXED_DISPATCH: dict[str, list[str]] = {
    "coding": ["mattpocock-perspective", "karpathy-guidelines", "ask-matt"],  # ask-matt = coding 子路由
    "verification": ["qa-verifier", "qa-verifier"],  # 两实例：Spec + Standards
}

# 弹性召集：ZDZ 询问用户后决定
OPTIONAL_DISPATCH: dict[str, list[str]] = {
    "philosophy": ["hume-perspective", "quine-perspective", "gadamer-perspective",
                   "feyerabend-perspective", "foucault-perspective", "latour-perspective",
                   "kuhn-perspective", "wittgenstein-perspective"],
    "history": ["pangguanqun-perspective", "xing-laishun-perspective", "zhan_na-perspective"],
    "product": [],  # 待定
}

# ── Subrouter (plan v16.1 D2) ─────────────────────────
# ask-matt 作为 coding 子路由, 细分到具体 Matt skill.
# single source = ask-matt SKILL.md (5 条路: 新功能/bug/大任务/外来issue/维护)
# 本表只声明 coding→ask-matt 映射, 不重复 ask-matt 内部 5 条路 (router 不 lie).
CODING_SUBROUTER = "ask-matt"
CODING_SUBROUTER_SKILLS = [
    "grill", "wayfinder", "diagnosing-bugs", "handoff",
    "to-tickets", "prototype",  # ask-matt 可能路由到的 Matt skills
    "harness-to-spec", "harness-implement", "harness-code-review",  # HARNESS 工件
]

# ── Model tier mapping (plan v16.1 C1) ────────────────
# Matt "动态中途切换": skill 静态映射 + skill 内子任务动态 + ZDZ 手动覆盖
# 重量级 = deepseek-v4-pro (高 Reasoning Effort, 慢思考)
# 轻量级 = deepseek-v4-flash (低 Reasoning Effort, 极速响应)

MODEL_TIER: dict[str, str] = {
    # 重量级 — planning / hard debugging / codebase-design / grill / 哲学家历史学家 / qa-verifier
    "harness-to-spec": "deepseek-v4-pro",
    "wayfinder": "deepseek-v4-pro",
    "diagnosing-bugs": "deepseek-v4-pro",
    "grill": "deepseek-v4-pro",
    "harness-code-review": "deepseek-v4-pro",
    "mattpocock-perspective": "deepseek-v4-pro",
    "andrej-karpathy-perspective": "deepseek-v4-pro",
    "karpathy-guidelines": "deepseek-v4-pro",
    # 弹性召集的哲学家/历史学家默认重量级 (深度模拟需推理深度)
    "hume-perspective": "deepseek-v4-pro",
    "quine-perspective": "deepseek-v4-pro",
    "gadamer-perspective": "deepseek-v4-pro",
    "feyerabend-perspective": "deepseek-v4-pro",
    "foucault-perspective": "deepseek-v4-pro",
    "latour-perspective": "deepseek-v4-pro",
    "kuhn-perspective": "deepseek-v4-pro",
    "wittgenstein-perspective": "deepseek-v4-pro",
    "pangguanqun-perspective": "deepseek-v4-pro",
    "xing-laishun-perspective": "deepseek-v4-pro",
    "zhan_na-perspective": "deepseek-v4-pro",
    # 轻量级 — mechanical changes / lookups / 压缩 / throwaway / 工具性
    "ask-matt": "deepseek-v4-flash",  # 子路由, 极速匹配
    "to-tickets": "deepseek-v4-flash",  # 机械拆分
    "handoff": "deepseek-v4-flash",  # 上下文压缩 (总结式, 非决策)
    "prototype": "deepseek-v4-flash",  # throwaway 快迭代
    "harness-implement": "deepseek-v4-flash",  # 实现是模型本职, 默认轻量
    "harness-to-spec": "deepseek-v4-pro",  # SCOPE 起草是决策, 重量级 (覆盖上面)
}

# skill 内子任务梯度 (Matt "动态中途" 落地)
# 例: diagnosing-bugs 的"建 tight feedback loop"用 flash, "根因分析"用 pro
SUBTASK_TIER: dict[str, dict[str, str]] = {
    "diagnosing-bugs": {
        "build_feedback_loop": "deepseek-v4-flash",  # 建命令, 机械
        "hypothesize": "deepseek-v4-pro",  # 3-5 ranked hypotheses 需推理
        "instrument": "deepseek-v4-flash",  # 加探针, 机械
        "fix": "deepseek-v4-pro",  # 修复需判断
    },
    "grill": {
        "explore_fact": "deepseek-v4-flash",  # 查文件/工具, 机械
        "decision_question": "deepseek-v4-pro",  # 决策提问需推理
    },
}


def get_model(skill_name: str, subtask: str | None = None) -> str:
    """返回 skill 应用的模型. 优先级: subtask > skill > 默认 pro.

    ZDZ 可手动覆盖 (用户觉得当前任务需更深 → 显式说"用重模型").
    """
    if subtask and skill_name in SUBTASK_TIER and subtask in SUBTASK_TIER[skill_name]:
        return SUBTASK_TIER[skill_name][subtask]
    return MODEL_TIER.get(skill_name, "deepseek-v4-pro")  # 默认重量级 (安全)


def route(query: str, path: Path | str | None = None) -> dict:
    """Full routing suggestion. Returns fixed + optional dispatch + subrouter + reasoning.

    Returns:
        {
            "intent": "coding" | "verification" | ...,
            "fixed_dispatch": [skill names],
            "optional_dispatch": [skill names],
            "subrouter": str | None,  # coding → "ask-matt"
            "subrouter_skills": [str],  # ask-matt 可路由到的 skills
            "matches": [top matched skills from tag index],
            "reasoning": "..."
        }
    """
    intent = classify_intent(query)
    fixed = FIXED_DISPATCH.get(intent, [])
    optional = OPTIONAL_DISPATCH.get(intent, [])
    matches = match(query, top_k=3, path=path)

    # coding 意图 → ask-matt 子路由 (D2)
    subrouter = CODING_SUBROUTER if intent == "coding" else None
    subrouter_skills = CODING_SUBROUTER_SKILLS if intent == "coding" else []

    reasoning = f"意图分类: {intent}"
    if fixed:
        reasoning += f" → 固定召集: {', '.join(fixed)}"
    if subrouter:
        reasoning += f" → 子路由 {subrouter} 细分到具体 Matt skill"
    if optional:
        reasoning += f" → 弹性召集候选 (询问用户): {', '.join(optional[:3])}..."

    return {
        "intent": intent,
        "fixed_dispatch": fixed,
        "optional_dispatch": optional,
        "subrouter": subrouter,
        "subrouter_skills": subrouter_skills,
        "matches": matches,
        "reasoning": reasoning,
    }


# ── CLI ───────────────────────────────────────────────

def _cli() -> int:
    if len(sys.argv) < 2:
        print(__doc__)
        return 1

    cmd = sys.argv[1]
    if cmd == "match" and len(sys.argv) >= 3:
        query = " ".join(sys.argv[2:])
        results = match(query)
        if not results:
            print("(no match)")
            return 0
        for r in results:
            print(f"  {r['name']:<40} layer={r['layer']:<14} score={r['score']}")
        return 0

    if cmd == "route" and len(sys.argv) >= 3:
        query = " ".join(sys.argv[2:])
        decision = route(query)
        print(decision["reasoning"])
        print(f"\nFixed dispatch:   {decision['fixed_dispatch'] or '(none)'}")
        if decision.get("subrouter"):
            print(f"Subrouter:        {decision['subrouter']} → {decision['subrouter_skills']}")
        print(f"Optional dispatch: {decision['optional_dispatch'][:5] or '(none)'}")
        if decision["matches"]:
            print("\nTag-index matches:")
            for m in decision["matches"]:
                print(f"  {m['name']:<40} score={m['score']}")
        return 0

    if cmd == "list":
        skills = load_index()
        layer_filter = None
        if "--layer" in sys.argv:
            idx = sys.argv.index("--layer")
            if idx + 1 < len(sys.argv):
                layer_filter = sys.argv[idx + 1]
        for s in skills:
            if layer_filter and s["layer"] != layer_filter:
                continue
            print(f"  {s['name']:<40} layer={s['layer']:<14} domain={s['domain']}")
        return 0

    if cmd == "model" and len(sys.argv) >= 3:
        skill_name = sys.argv[2]
        subtask = sys.argv[3] if len(sys.argv) >= 4 else None
        model = get_model(skill_name, subtask)
        print(f"  {skill_name} (subtask={subtask or 'default'}): {model}")
        return 0

    print(f"Unknown command: {cmd}")
    print(__doc__)
    return 1


if __name__ == "__main__":
    sys.exit(_cli())
