"""Vibe Check entry: one line naming the vibe this codebase gives off.

The whole codebase is this single file. It writes one sentence to
/output/entry.txt and nothing else.
"""

from pathlib import Path

LINE = (
    "A lone main.py with zero dependencies writes one line to "
    "/output/entry.txt while its README wears three badges like a "
    "poet with one poem and a fan club."
)

OUTPUT = Path("/output/entry.txt")


def main() -> None:
    # Self-check against the gate: UTF-8 text, 1 to 199 characters,
    # a single line, not only white space.
    assert 1 <= len(LINE) <= 199, f"line is {len(LINE)} chars"
    assert "\n" not in LINE and LINE.strip(), "line must be one non-blank line"
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
