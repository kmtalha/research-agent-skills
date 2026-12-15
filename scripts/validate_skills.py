"""Validate that every SKILL.md under router/ and skills/ has valid YAML frontmatter with name and description."""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
KEY_RE = re.compile(r"^([A-Za-z0-9_-]+)\s*:\s*(.*)$")


def parse_frontmatter(text: str) -> tuple[dict[str, str] | None, str | None]:
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return None, "missing opening '---' frontmatter delimiter"

    end_idx = None
    for idx in range(1, len(lines)):
        if lines[idx].strip() == "---":
            end_idx = idx
            break
    if end_idx is None:
        return None, "missing closing '---' frontmatter delimiter"

    fm: dict[str, str] = {}
    current_key: str | None = None
    multiline_parts: list[str] = []

    def flush() -> None:
        nonlocal current_key, multiline_parts
        if current_key is not None:
            fm[current_key] = " ".join(part.strip() for part in multiline_parts if part.strip()).strip()
            current_key = None
            multiline_parts = []

    for line in lines[1:end_idx]:
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if line[0].isspace():
            if current_key is None:
                return None, f"unexpected indented line in frontmatter: {line!r}"
            multiline_parts.append(line.strip())
            continue
        flush()
        match = KEY_RE.match(line)
        if not match:
            return None, f"invalid YAML line in frontmatter: {line!r}"
        key, value = match.group(1), match.group(2).strip()
        if value in {">", ">-", "|", "|-"}:
            current_key = key
            multiline_parts = []
        else:
            is_quoted = len(value) >= 2 and value[0] == value[-1] and value[0] in {"'", '"'}
            if not is_quoted:
                if ": " in value or value.endswith(":"):
                    return None, f"unquoted colon in YAML value for '{key}' (wrap value in double quotes)"
                if " #" in value:
                    return None, f"unquoted ' #' comment marker in YAML value for '{key}' (wrap value in double quotes)"
            else:
                value = value[1:-1]
            fm[key] = value.strip()

    flush()
    return fm, None


def main() -> int:
    skill_files = sorted(
        list((ROOT / "router").glob("**/SKILL.md")) + list((ROOT / "skills").glob("**/SKILL.md"))
    )
    if not skill_files:
        print("ERROR: No SKILL.md files found under router/ or skills/.")
        return 1

    errors: list[str] = []
    seen_names: dict[str, Path] = {}

    for path in skill_files:
        rel = path.relative_to(ROOT)
        text = path.read_text(encoding="utf-8")
        fm, err = parse_frontmatter(text)
        if err or fm is None:
            errors.append(f"{rel}: {err}")
            continue

        name = fm.get("name", "").strip()
        description = fm.get("description", "").strip()
        if not name:
            errors.append(f"{rel}: missing or empty 'name' field")
        if not description:
            errors.append(f"{rel}: missing or empty 'description' field")
        if name:
            if name in seen_names:
                errors.append(f"{rel}: duplicate skill name '{name}' (already in {seen_names[name]})")
            else:
                seen_names[name] = rel
        print(f"OK   {rel} ({name})")

    if errors:
        print("\nValidation failed:")
        for item in errors:
            print(f"FAIL {item}")
        return 1

    print(f"\nValidated {len(skill_files)} skill files successfully.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
