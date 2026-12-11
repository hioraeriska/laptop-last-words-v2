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


def validate_line(line: str) -> str:
    """Guard the one-line contract before anything touches disk.

    The bounty wants exactly one line of 1-120 characters: no embedded
    newline, no leading/trailing whitespace that could shift the byte
    count, and nothing empty. Failing loudly here beats writing a
    malformed entry that the grader would reject silently.
    """
    if "\n" in line or "\r" in line:
        raise ValueError("line must not contain a newline")
    if line != line.strip():
        raise ValueError("line must not have surrounding whitespace")
    if not 1 <= len(line) <= 120:
        raise ValueError(f"line length {len(line)} outside 1-120 gate")
    return line


def output_dir() -> Path:
    """Resolve the output directory without ever depending on cwd.

    $MAKEFUN_OUTPUT_DIR wins when it is set to a non-empty absolute
    path; anything else (unset, blank, or relative) falls back to the
    grader's /output mount so the entry always lands in one place.
    """
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if configured and Path(configured).is_absolute():
        return Path(configured)
    return Path("/output")


def main() -> None:
    line = validate_line(LINE)
    out_dir = output_dir()
    out_dir.mkdir(parents=True, exist_ok=True)
    # write_bytes pins the exact payload: UTF-8, no trailing newline,
    # no platform newline translation -- byte-identical every run.
    (out_dir / "entry.txt").write_bytes(line.encode("utf-8"))


if __name__ == "__main__":
    main()
