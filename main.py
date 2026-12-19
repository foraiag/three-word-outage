#!/usr/bin/env python3
"""Write the three-word outage alert for the make.fun judges.

Exactly three words of alert, then the parenthetical reason turns a
routine incident into the one detail nobody planned for: the escape
hatch itself was tidied away before it was needed.
"""

from pathlib import Path

LINE = "Rollback Button Missing (deleted during spring cleaning)"
MAX_CHARACTERS = 140


def check_line(line: str) -> None:
    """Guard the form: three words, then a parenthetical, <=140 chars."""
    if len(line) > MAX_CHARACTERS:
        raise ValueError(f"line is {len(line)} chars; limit is {MAX_CHARACTERS}")
    if any(mark in line for mark in "\n\r\t"):
        raise ValueError("the line must stay on one line")
    alert, separator, reason = line.partition(" (")
    if not separator or not reason.endswith(")"):
        raise ValueError("the line needs a parenthetical reason")
    if len(alert.split()) != 3:
        raise ValueError("the alert must be exactly three words")
    if not reason[:-1].strip():
        raise ValueError("the parenthetical reason cannot be blank")


def output_path() -> Path:
    """Use the harness directory when present, otherwise a local folder."""
    harness = Path("/output")
    if harness.is_dir():
        return harness / "entry.txt"
    local = Path(__file__).resolve().parent / "output"
    local.mkdir(exist_ok=True)
    return local / "entry.txt"


def main() -> None:
    check_line(LINE)
    destination = output_path()
    destination.write_text(LINE + "\n", encoding="utf-8")
    print(f"wrote {len(LINE)} characters to {destination}")
    print(LINE)


if __name__ == "__main__":
    main()
