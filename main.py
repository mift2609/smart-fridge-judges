#!/usr/bin/env python3
"""Write the smart fridge's 2 AM group-chat verdict to entry.txt."""
import os

# Revision: address the family group chat directly (the premise), tighten
# to contractions for chat timing, and keep the punchline on the last word.
LINE = (
    "Family, fourth time at 2 AM they're staring into my cold glow at "
    "the same leftover fries \u2014 they're not getting warmer, and "
    "neither is their willpower."
)


def main() -> None:
    assert 1 <= len(LINE) <= 180, len(LINE)
    assert "2 AM" in LINE and "fourth" in LINE
    assert "\n" not in LINE and LINE.strip() == LINE
    assert LINE.endswith(".") and LINE.count(".") == 1  # one sentence
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
