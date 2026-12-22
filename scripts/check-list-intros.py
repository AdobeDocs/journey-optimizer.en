#!/usr/bin/env python3
"""Flag section-opening numbered lists that lack introductory prose."""

from __future__ import annotations

import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SECTION = re.compile(r"^ {0,3}(?:#{1,6}\s+|>\[!TAB\s+|\+\+\+\s+\S)")
NUMBERED_LIST = re.compile(r"^ {0,3}\d+[.)](?:\s+|$)")
FENCE = re.compile(r"^\s*(`{3,}|~{3,})(.*)$")


def find_gaps(text: str) -> list[int]:
    """Return one-based line numbers; leave existing prose and bullet lists alone."""
    lines = text.splitlines()
    in_metadata = bool(lines and lines[0].strip() == "---")
    in_comment = False
    fence = ""
    needs_intro = True
    gaps: list[int] = []

    for number, line in enumerate(lines, start=1):
        if in_metadata:
            if number > 1 and line.strip() in ("---", "..."):
                in_metadata = False
            continue

        marker = FENCE.match(line) if not in_comment else None
        if fence:
            if (
                marker
                and marker[1][0] == fence[0]
                and len(marker[1]) >= len(fence)
                and not marker[2].strip()
            ):
                fence = ""
            continue
        if marker:
            fence = marker[1]
            continue

        visible = ""
        remaining = line
        while remaining:
            if in_comment:
                _, end, remaining = remaining.partition("-->")
                in_comment = not bool(end)
            else:
                before, start, remaining = remaining.partition("<!--")
                visible += before
                in_comment = bool(start)
        line = visible
        if not line.strip():
            continue
        if SECTION.match(line):
            needs_intro = True
        elif line.lstrip().startswith((">", "![", "{{$include")):
            continue
        elif NUMBERED_LIST.match(line):
            if needs_intro:
                gaps.append(number)
            needs_intro = False
        else:
            needs_intro = False

    return gaps


def main() -> int:
    findings = 0
    for path in sorted((ROOT / "help").rglob("*.md")):
        for number in find_gaps(path.read_text(encoding="utf-8")):
            print(
                f"{path.relative_to(ROOT)}:{number}: "
                "Add a purpose-specific introduction before this numbered list."
            )
            findings += 1
    if findings:
        print(f"Found {findings} numbered list(s) without introductory prose.")
        return 1
    print("No section-opening numbered lists lack introductory prose.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
