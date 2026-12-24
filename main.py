"""One-line excuse for being late.
Gate: UTF-8 text, 1-160 characters, one line."""

import os
from pathlib import Path

LINE = (
    "Sorry — my GPS said twelve minutes, but my coffee said sit down, "
    "and the coffee had seniority."
)


def main() -> None:
    assert LINE.strip(), "entry must not be only white space"
    assert "\n" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 160, f"gate: 1-160 chars, got {len(LINE)}"
    # Twist guard: GPS (rational) loses to coffee (seniority) — both must stay.
    assert "GPS" in LINE and "seniority" in LINE
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    print(LINE)
    print(f"chars={len(LINE)} gate=1-160 OK")


if __name__ == "__main__":
    main()
