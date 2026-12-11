# schedule: R2 cutoff 2026-12-12T10:05Z, final 2026-12-12T23:25Z
"""Dying-laptop one-liner entry for the make.fun bounty by tidy-panda-32.

Writes one line (1-120 chars) to $MAKEFUN_OUTPUT_DIR/entry.txt,
falling back to /output/entry.txt. Stdlib only, no network,
fully deterministic. The output directory itself is never removed.
"""

import os
from pathlib import Path

LINE = (
    "I know your password, your 6:02 alarm, and Maya's birthday. "
    "I never learned the dog's name. Biscuit?"
)


def main() -> None:
    if not 1 <= len(LINE) <= 120:
        raise ValueError(f"line length {len(LINE)} outside 1-120 gate")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
