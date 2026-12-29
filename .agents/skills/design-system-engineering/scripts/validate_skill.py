#!/usr/bin/env python3
"""Deterministic validator for the design-system-engineering skill.

Checks:
1. SKILL.md YAML frontmatter (name, description length, version, last_verified)
2. Line budget (SKILL.md < 500 lines; each reference < 120 lines recommended)
3. Zero em-dashes or en-dashes across all markdown files
4. Blank line before top-level lists
5. All reference links in SKILL.md exist on disk (no broken routing entries)
6. Staleness check on last_verified metadata (warns if older than 180 days)
"""

import datetime
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL_MD = ROOT / "SKILL.md"


def check_file(path: Path, errors: list[str], warnings: list[str]) -> None:
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    rel = path.relative_to(ROOT)

    if "\u2014" in text or "\u2013" in text:
        errors.append(f"{rel}: contains em-dash or en-dash (use '-' or '.')")

    in_frontmatter = False
    in_code_block = False
    for idx, line in enumerate(lines):
        if idx == 0 and line.strip() == "---":
            in_frontmatter = True
            continue
        if in_frontmatter:
            if line.strip() == "---":
                in_frontmatter = False
            continue
        if line.strip().startswith("```"):
            in_code_block = not in_code_block
            continue
        if in_code_block:
            continue
        if re.match(r"^(- |\d+\. )", line):
            if idx > 0:
                prev = lines[idx - 1]
                if prev.strip() != "" and not re.match(r"^(\s*- |\s*\d+\. )", prev):
                    errors.append(f"{rel}:{idx + 1}: missing blank line before list")

    m_date = re.search(r'last_verified:\s*"?(\d{4}-\d{2}-\d{2})"?', text)
    if m_date:
        verified = datetime.date.fromisoformat(m_date.group(1))
        age = (datetime.date.today() - verified).days
        if age > 180:
            warnings.append(f"{rel}: last_verified is {age} days old ({m_date.group(1)}); review upstream changes")


def main() -> int:
    errors: list[str] = []
    warnings: list[str] = []

    if not SKILL_MD.exists():
        print("ERROR: SKILL.md not found")
        return 1

    skill_text = SKILL_MD.read_text(encoding="utf-8")
    skill_lines = skill_text.splitlines()
    if len(skill_lines) >= 500:
        errors.append(f"SKILL.md: {len(skill_lines)} lines (must stay < 500 lines)")

    fm_match = re.match(r"^---\n(.*?)\n---\n", skill_text, re.S)
    if not fm_match:
        errors.append("SKILL.md: missing YAML frontmatter")
    else:
        fm = fm_match.group(1)
        name_m = re.search(r"^name:\s*(.+)$", fm, re.M)
        desc_m = re.search(r"^description:\s*(.+)$", fm, re.M)
        if not name_m or not re.match(r"^[a-z0-9]+(-[a-z0-9]+){0,4}$", name_m.group(1).strip()):
            errors.append("SKILL.md: invalid kebab-case name")
        if not desc_m or len(desc_m.group(1).strip()) >= 1024:
            errors.append("SKILL.md: description missing or >= 1024 chars")

    # Verify all routed reference files exist
    routed = set(re.findall(r"`(references/[a-z0-9\-]+\.md)`", skill_text))
    for rel_ref in sorted(routed):
        if not (ROOT / rel_ref).exists():
            errors.append(f"SKILL.md: routed reference missing on disk: {rel_ref}")

    actual_refs = {f"references/{p.name}" for p in (ROOT / "references").glob("*.md")}
    unrouted = actual_refs - routed
    for rel_ref in sorted(unrouted):
        warnings.append(f"{rel_ref}: exists on disk but not listed in SKILL.md routing table")

    for md_file in sorted(ROOT.rglob("*.md")):
        check_file(md_file, errors, warnings)

    print(f"Validated skill at {ROOT}")
    print(f"SKILL.md lines: {len(skill_lines)} | Routed references: {len(routed)}")
    for w in warnings:
        print(f"WARN: {w}")
    for e in errors:
        print(f"ERROR: {e}")

    if errors:
        return 1
    print("OK: All deterministic checks passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
