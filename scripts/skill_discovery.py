"""Auto-Discovery SkillRouter — scan installed skills and generate AGENT_TAG_INDEX.md entries.

Usage:
    python scripts/skill_discovery.py                    # scan default skills dir
    python scripts/skill_discovery.py --skills-dir PATH  # scan custom dir
    python scripts/skill_discovery.py --output TABLE     # print markdown table only
"""

import argparse
import os
import re
import sys
from pathlib import Path


def parse_skill_md(skill_md_path: Path) -> dict:
    """Parse a SKILL.md file and extract metadata.

    Returns dict with keys: name, description, tags (list of strings).
    """
    content = skill_md_path.read_text(encoding="utf-8", errors="replace")
    lines = content.split("\n")

    name = skill_md_path.parent.name
    description = ""
    tags = []

    # Try to extract from YAML frontmatter
    if lines and lines[0].strip() == "---":
        for i, line in enumerate(lines[1:], 1):
            if line.strip() == "---":
                break
            if line.lower().startswith("description:"):
                description = line.split(":", 1)[1].strip().strip('"').strip("'")
            if line.lower().startswith("tags:"):
                # inline list or next lines
                inline = line.split(":", 1)[1].strip()
                if inline.startswith("["):
                    tags = [t.strip().strip('"').strip("'") for t in inline.strip("[]").split(",")]
                elif inline:
                    tags = [inline.strip('"').strip("'")]

    # Fallback: first non-empty, non-heading line as description
    if not description:
        for line in lines:
            stripped = line.strip()
            if stripped and not stripped.startswith("#") and not stripped.startswith("---"):
                description = stripped[:200]
                break

    # Auto-infer tags from description and filename
    inferred = infer_tags(name, description)
    tags = list(set(tags + inferred))

    return {
        "name": name,
        "description": description[:200],
        "tags": tags,
        "path": str(skill_md_path.parent),
    }


def infer_tags(name: str, description: str) -> list[str]:
    """Infer domain/function/method tags from skill name and description."""
    tags = []
    text = f"{name} {description}".lower()

    # Manual overrides — skills whose descriptions don't contain routing keywords
    OVERRIDES = {
        "systematic-debugging": ["fn.debug", "fn.verify", "method:root-cause"],
        "test-driven-development": ["fn.test", "fn.verify", "method:tdd"],
        "cc-tdd": ["fn.test", "method:tdd"],
        "cc-debug": ["fn.debug", "fn.verify", "method:root-cause"],
        "cc-refactor": ["fn.refactor", "fn.verify"],
        "cc-code-reading": ["fn.read", "fn.review"],
        "playwright": ["fn.debug", "fn.automate", "method:browser"],
        "graphify": ["fn.visualize", "fn.analyze", "method:knowledge-graph"],
        "nature-polishing": ["fn.write", "fn.polish", "method:nature-standard"],
        "nature-writing": ["fn.write", "fn.plan", "method:nature-standard"],
        "nature-reviewer": ["fn.review", "fn.audit", "method:nature-standard"],
        "nature-response": ["fn.write", "fn.review", "method:nature-standard"],
        "nature-data": ["fn.write", "fn.data", "method:nature-standard"],
        "nature-figure": ["fn.visualize", "fn.write", "method:nature-standard"],
        "nature-paper2ppt": ["fn.export", "fn.visualize", "method:nature-standard"],
        "nature-reader": ["fn.read", "fn.translate", "method:nature-standard"],
        "nature-academic-search": ["fn.search", "fn.write"],
        "nature-citation": ["fn.write", "fn.cite"],
        "pdf": ["fn.convert", "fn.read"],
        "md2docx": ["fn.convert", "fn.export"],
        "document-review": ["fn.review", "fn.format"],
        "nuwa-skill-main": ["fn.meta", "fn.create"],
        "brainstorming": ["fn.brainstorm", "fn.explore"],
        "using-superpowers": ["fn.meta", "method:socratic"],
        "writing-skills": ["fn.meta", "fn.write"],
        "writing-plans": ["fn.plan", "fn.write"],
        "executing-plans": ["fn.execute", "fn.plan", "method:checkpoint"],
        "subagent-driven-development": ["fn.execute", "fn.plan"],
        "dispatching-parallel-agents": ["fn.execute", "fn.parallel"],
        "using-git-worktrees": ["fn.isolate", "fn.plan"],
        "finishing-a-development-branch": ["fn.finish", "fn.verify"],
        "verification-before-completion": ["fn.verify", "fn.audit"],
        "receiving-code-review": ["fn.review", "fn.verify"],
        "requesting-code-review": ["fn.review", "fn.verify"],
        "migrate-to-codex": ["fn.meta"],
        "karpathy-guidelines": ["fn.discipline", "fn.review", "method:simplicity"],
        "andrej-karpathy-perspective": ["fn.consult", "fn.audit", "method:engineering-realism"],
        "feynman-perspective": ["fn.consult", "fn.verify", "method:anti-cargo-cult"],
        "ilya-sutskever-perspective": ["fn.consult", "method:compression"],
        "munger-perspective": ["fn.audit", "fn.review", "method:inversion"],
        "pangguanqun-perspective": ["fn.consult", "method:historiography"],
        "zhan_na-perspective": ["fn.consult", "method:regional-lens"],
        "zdz-perspective": ["fn.decide", "fn.synthesize", "method:hardware-translation"],
        "zdz-model-zero": ["fn.review", "fn.consult", "method:three-questions"],
        "zdz-hardware-translate": ["fn.reference", "method:hardware-translate"],
        "zdz-skillrouter-ops": ["fn.dispatch", "fn.ops", "method:tag-matching"],
    }

    if name in OVERRIDES:
        return OVERRIDES[name]

    # Domain inference
    domain_map = {
        "test": "fn.test", "tdd": "fn.test",
        "debug": "fn.debug", "troubleshoot": "fn.debug",
        "verify": "fn.verify", "verification": "fn.verify",
        "review": "fn.review", "code-review": "fn.review",
        "brainstorm": "fn.brainstorm", "ideation": "fn.brainstorm",
        "plan": "fn.plan", "planning": "fn.plan",
        "execute": "fn.execute", "execution": "fn.execute",
        "parallel": "fn.parallel", "concurrent": "fn.parallel",
        "feedback": "fn.feedback",
        "worktree": "fn.isolate", "git": "fn.isolate",
        "merge": "fn.finish", "branch": "fn.finish",
        "subagent": "fn.execute", "dispatch": "fn.execute",
        "skill": "fn.meta", "writing": "fn.write",
        "refactor": "fn.refactor", "clean": "fn.refactor",
        "read": "fn.read", "code-reading": "fn.read",
        "pdf": "fn.convert", "docx": "fn.convert",
        "academic": "fn.write", "paper": "fn.write",
        "cnki": "fn.search", "search": "fn.search",
        "nature": "fn.write", "citation": "fn.write",
        "figure": "fn.visualize", "ppt": "fn.export",
    }

    for keyword, tag in domain_map.items():
        if keyword in text:
            tags.append(tag)

    # Method inference
    if "tdd" in text or "test-driven" in text:
        tags.append("method:tdd")
    if "red-green" in text or "failing test" in text:
        tags.append("method:tdd")
    if "root-cause" in text or "systematic" in text:
        tags.append("method:root-cause")
    if "socratic" in text or "questions" in text:
        tags.append("method:socratic")
    if "ears" in text:
        tags.append("method:ears")
    if "checkpoint" in text:
        tags.append("method:checkpoint")
    if "two-stage" in text or "spec compliance" in text:
        tags.append("method:two-stage")
    if "divergent" in text:
        tags.append("method:divergent")
    if "hardware" in text and "translation" in text:
        tags.append("method:hardware-translation")
    if "inversion" in text or "blind-spot" in text:
        tags.append("method:inversion")

    return tags


def scan_skills(skills_dir: str) -> list[dict]:
    """Scan all SKILL.md files in the skills directory."""
    skills = []
    skills_path = Path(skills_dir)

    if not skills_path.exists():
        print(f"Warning: skills directory not found: {skills_dir}", file=sys.stderr)
        return skills

    for skill_md in sorted(skills_path.glob("**/SKILL.md")):
        try:
            info = parse_skill_md(skill_md)
            skills.append(info)
        except Exception as e:
            print(f"Warning: failed to parse {skill_md}: {e}", file=sys.stderr)

    return skills


def to_markdown_table(skills: list[dict]) -> str:
    """Convert skill list to AGENT_TAG_INDEX.md compatible markdown table."""
    lines = []
    lines.append("| Entity | type | domain | function | method |")
    lines.append("|--------|------|--------|----------|--------|")

    for s in skills:
        name = s["name"]
        tags = s["tags"]
        domain = next((t.replace("fn.", "") for t in tags if t.startswith("fn.") or "." not in t), "-")
        function = next((t for t in tags if t.startswith("fn.")), "-")
        method = next((t.replace("method:", "") for t in tags if t.startswith("method:")), "-")
        lines.append(f"| {name} | skill | {domain} | {function} | {method} |")

    return "\n".join(lines)


def find_existing_section(index_path: Path, section_header: str) -> tuple[int, int]:
    """Find the start and end line numbers of a section in AGENT_TAG_INDEX.md."""
    lines = index_path.read_text(encoding="utf-8").split("\n")
    start = None
    end = len(lines)

    for i, line in enumerate(lines):
        if section_header in line and line.strip().startswith("##"):
            start = i
        elif start is not None and line.strip().startswith("##") and i > start:
            end = i
            break

    return start, end


def update_agent_tag_index(index_path: Path, skills: list[dict]):
    """Update AGENT_TAG_INDEX.md with auto-discovered skills."""
    content = index_path.read_text(encoding="utf-8")
    lines = content.split("\n")

    # Find Tool Skills section
    tool_skills_start = None
    tool_skills_end = len(lines)

    for i, line in enumerate(lines):
        if "Tool Skills" in line and line.strip().startswith("##"):
            tool_skills_start = i
        elif tool_skills_start is not None and line.strip().startswith("##") and i > tool_skills_start:
            tool_skills_end = i
            break

    if tool_skills_start is None:
        print("Warning: Tool Skills section not found in AGENT_TAG_INDEX.md", file=sys.stderr)
        return

    # Build new section
    new_section = [
        "## Tool Skills（auto-discovered + manual）",
        "",
        "| Entity | type | domain | function | method |",
        "|--------|------|--------|----------|--------|",
    ]

    # Add auto-discovered skills
    for s in skills:
        tags = s["tags"]
        domain_parts = [t.replace("fn.", "") for t in tags if t.startswith("fn.")]
        domain = ", ".join(domain_parts) if domain_parts else "-"
        function = next((t for t in tags if t.startswith("fn.")), "-")
        method_parts = [t.replace("method:", "") for t in tags if t.startswith("method:")]
        method = ", ".join(method_parts) if method_parts else "-"
        new_section.append(f"| {s['name']} | skill | {domain} | {function} | {method} |")

    # Add manual entries that don't conflict
    manual_lines = lines[tool_skills_start:tool_skills_end]
    for line in manual_lines:
        if line.startswith("|") and not line.startswith("| Entity") and not line.startswith("|--"):
            parts = [p.strip() for p in line.split("|") if p.strip()]
            if len(parts) >= 2:
                entity = parts[0]
                # Check if already in auto-discovered
                if not any(s["name"] == entity for s in skills):
                    new_section.append(line)

    new_section.append("")

    # Replace old section
    new_lines = lines[:tool_skills_start] + new_section + lines[tool_skills_end:]
    index_path.write_text("\n".join(new_lines), encoding="utf-8")
    print(f"Updated {index_path} with {len(skills)} auto-discovered skills")


def resolve_skill_dirs() -> list[str]:
    """Resolve all skills directories: project-local + opencode config + global."""
    home = Path.home()
    dirs = []

    # 1. Project-local: .opencode/skills + .agents/skills (highest priority)
    project_local = Path("E:/J.E.N.N.E.R/.opencode/skills")
    if project_local.exists():
        dirs.append(str(project_local))
    project_agents = Path("E:/J.E.N.N.E.R/.agents/skills")
    if project_agents.exists():
        dirs.append(str(project_agents))

    # 2. OpenCode config-level: ~/.config/opencode/skills
    opencode_config = home / ".config" / "opencode" / "skills"
    if opencode_config.exists():
        dirs.append(str(opencode_config))

    # 3. Global: ~/.codex/skills
    global_codex = home / ".codex" / "skills"
    if global_codex.exists():
        dirs.append(str(global_codex))

    # 4. OpenCode package cache: ~/.cache/opencode/packages/*/node_modules/*/skills/
    # Skip third-party packages (ecc-universal adds 200+ generic coding skills as noise)
    _SKIP_CACHE_PKGS = {"ecc-universal", "ecc-universal@latest"}
    pkg_cache = home / ".cache" / "opencode" / "packages"
    if pkg_cache.exists():
        for pkg_dir in sorted(pkg_cache.iterdir()):
            if pkg_dir.name in _SKIP_CACHE_PKGS:
                continue
            nm_dir = pkg_dir / "node_modules"
            if nm_dir.exists():
                for mod_dir in sorted(nm_dir.iterdir()):
                    skills_dir = mod_dir / "skills"
                    if skills_dir.exists():
                        dirs.append(str(skills_dir))

    return dirs


def scan_multiple(dirs: list[str]) -> list[dict]:
    """Scan multiple dirs, dedup by name (first occurrence wins = project-local)."""
    seen = set()
    merged = []
    for d in dirs:
        for s in scan_skills(d):
            if s["name"] not in seen:
                seen.add(s["name"])
                merged.append(s)
    return merged


def main():
    parser = argparse.ArgumentParser(description="Auto-discover installed skills")
    parser.add_argument("--skills-dir", default=None, action="append",
                        help="Skills directory to scan (repeatable; default: auto-detect all)")
    parser.add_argument("--output", choices=["table", "update"], default="update",
                        help="Output mode: table (print only) or update (modify AGENT_TAG_INDEX.md)")
    parser.add_argument("--index-path", default=None,
                        help="Path to AGENT_TAG_INDEX.md (default: project root)")
    args = parser.parse_args()

    # Resolve skills directories
    if args.skills_dir:
        skill_dirs = [d for d in args.skills_dir if Path(d).exists()]
    else:
        skill_dirs = resolve_skill_dirs()

    if not skill_dirs:
        print("Error: no skills directory found", file=sys.stderr)
        sys.exit(1)

    # Scan all directories
    skills = scan_multiple(skill_dirs)
    print(f"Discovered {len(skills)} skills from {len(skill_dirs)} dirs: {skill_dirs}")

    if args.output == "table":
        print(to_markdown_table(skills))
    else:
        # Update AGENT_TAG_INDEX.md
        if args.index_path:
            index_path = Path(args.index_path)
        else:
            candidates = [
                Path("E:/J.E.N.N.E.R/AGENT_TAG_INDEX.md"),
                Path.cwd() / "AGENT_TAG_INDEX.md",
            ]
            index_path = None
            for c in candidates:
                if c.exists():
                    index_path = c
                    break
            if not index_path:
                print("Error: AGENT_TAG_INDEX.md not found", file=sys.stderr)
                sys.exit(1)

        update_agent_tag_index(index_path, skills)


if __name__ == "__main__":
    main()
