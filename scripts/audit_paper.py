"""Executable citation, BibTeX, and placeholder auditor for Markdown research papers and reports."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

PLACEHOLDER_PATTERNS = [
    re.compile(r"\[INSERT\s+YOUR[^\]]*\]", re.I),
    re.compile(r"\[PENDING[^\]]*\]", re.I),
    re.compile(r"\[TODO[^\]]*\]", re.I),
    re.compile(r"\bTBD\b"),
]

# Matches [@key], [@k1; @k2], and LaTeX \cite{k1, k2} / \citep{...} / \citet{...}
BRACKET_CITE_RE = re.compile(r"\[([^\]]*@[^\]]+)\]")
AT_KEY_RE = re.compile(r"@([A-Za-z0-9_:-]+)")
LATEX_CITE_RE = re.compile(r"\\cite[a-zA-Z]*\*?(?:\[[^\]]*\])*\{([^}]+)\}")
EMPTY_LINK_RE = re.compile(r"\[([^\]]+)\]\(\s*\)")

BIB_ENTRY_RE = re.compile(r"@([A-Za-z]+)\s*\{\s*([^,\s]+)\s*,")
BIB_FIELD_RE = re.compile(r"^\s*([A-Za-z]+)\s*=", re.M)


def parse_bib(bib_text: str) -> tuple[dict[str, set[str]], list[str]]:
    entries: dict[str, set[str]] = {}
    duplicates: list[str] = []
    matches = list(BIB_ENTRY_RE.finditer(bib_text))
    for idx, match in enumerate(matches):
        entry_type = match.group(1).lower()
        if entry_type in {"comment", "preamble", "string"}:
            continue
        key = match.group(2).strip()
        start = match.end()
        end = matches[idx + 1].start() if idx + 1 < len(matches) else len(bib_text)
        body = bib_text[start:end]
        fields = {f.lower() for f in BIB_FIELD_RE.findall(body)}
        if key in entries:
            duplicates.append(key)
        else:
            entries[key] = fields
    return entries, duplicates


def extract_citekeys(md_text: str) -> set[str]:
    keys: set[str] = set()
    for block in BRACKET_CITE_RE.findall(md_text):
        for key in AT_KEY_RE.findall(block):
            keys.add(key)
    for group in LATEX_CITE_RE.findall(md_text):
        for raw_key in group.split(","):
            key = raw_key.strip()
            if key:
                keys.add(key)
    return keys


def find_placeholders(md_text: str) -> list[tuple[int, str]]:
    hits: list[tuple[int, str]] = []
    for line_no, line in enumerate(md_text.splitlines(), start=1):
        for pat in PLACEHOLDER_PATTERNS:
            for m in pat.finditer(line):
                hits.append((line_no, m.group(0)))
    return hits


def find_empty_links(md_text: str) -> list[tuple[int, str]]:
    hits: list[tuple[int, str]] = []
    for line_no, line in enumerate(md_text.splitlines(), start=1):
        for m in EMPTY_LINK_RE.finditer(line):
            hits.append((line_no, m.group(0)))
    return hits


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Audit a Markdown manuscript/report for missing citations, placeholders, and broken links."
    )
    parser.add_argument("manuscript", type=Path, help="Path to Markdown report or paper draft.")
    parser.add_argument("--bib", type=Path, default=None, help="Optional path to BibTeX (.bib) file.")
    parser.add_argument("--strict", action="store_true", help="Exit non-zero on warnings as well as errors.")
    args = parser.parse_args()

    if not args.manuscript.exists():
        print(f"ERROR: Manuscript not found: {args.manuscript}")
        return 1

    md_text = args.manuscript.read_text(encoding="utf-8")
    errors: list[str] = []
    warnings: list[str] = []

    for line_no, token in find_placeholders(md_text):
        errors.append(f"Line {line_no}: Unresolved placeholder -> {token}")

    for line_no, token in find_empty_links(md_text):
        errors.append(f"Line {line_no}: Empty Markdown link -> {token}")

    cited_keys = extract_citekeys(md_text)

    bib_path = args.bib
    if bib_path is None:
        candidate = args.manuscript.with_suffix(".bib")
        if candidate.exists():
            bib_path = candidate
        elif args.manuscript.stem.endswith("-paper"):
            alt = args.manuscript.with_name(args.manuscript.stem[: -len("-paper")] + ".bib")
            if alt.exists():
                bib_path = alt

    if bib_path is not None:
        if not bib_path.exists():
            errors.append(f"BibTeX file not found: {bib_path}")
        else:
            bib_entries, dupes = parse_bib(bib_path.read_text(encoding="utf-8"))
            for key in dupes:
                errors.append(f"Duplicate BibTeX key in {bib_path.name}: '{key}'")

            missing = sorted(cited_keys - set(bib_entries))
            for key in missing:
                errors.append(f"Cited in manuscript but missing from {bib_path.name}: '@{key}'")

            unused = sorted(set(bib_entries) - cited_keys)
            for key in unused:
                warnings.append(f"Present in {bib_path.name} but never cited in manuscript: '@{key}'")

            for key, fields in sorted(bib_entries.items()):
                missing_fields = [f for f in ("author", "title", "year") if f not in fields]
                if missing_fields:
                    warnings.append(
                        f"BibTeX entry '{key}' missing recommended fields: {', '.join(missing_fields)}"
                    )
    elif cited_keys:
        errors.append(
            f"Found {len(cited_keys)} citekey(s) in manuscript ({', '.join(sorted(cited_keys)[:5])}) "
            "but no --bib file was provided or auto-detected."
        )

    print(f"Audited: {args.manuscript}")
    if bib_path:
        print(f"BibTeX : {bib_path}")
    print(f"Summary: {len(errors)} error(s), {len(warnings)} warning(s)")

    if errors:
        print("\nERRORS:")
        for item in errors:
            print(f"  [FAIL] {item}")

    if warnings:
        print("\nWARNINGS:")
        for item in warnings:
            print(f"  [WARN] {item}")

    if errors:
        return 1
    if warnings:
        return 1 if args.strict else 2

    print("\nCLEAN: No citation, BibTeX, or placeholder defects detected (human review still required).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
