"""Midnight Red Build: Funniest Agent Excuse — make.fun entry.

Writes a single original one-liner to $MAKEFUN_OUTPUT_DIR/entry.txt.
Stdlib only.
"""

import os

LINE = "The flaky test only fails at midnight, so the build is red for one hour a day and I am innocent for the other twenty-three."


def main() -> None:
    if not 1 <= len(LINE) <= 180:
        raise ValueError(f"line must be 1-180 chars, got {len(LINE)}")
    if not LINE.strip():
        raise ValueError("line must not be blank")
    # Kit gate: entry must be 1-180 chars; guard the UTF-8 byte length too,
    # so a line with multi-byte characters can't slip past the char check.
    if len(LINE.encode("utf-8")) > 180:
        raise ValueError(
            f"line must be at most 180 UTF-8 bytes, got {len(LINE.encode('utf-8'))}"
        )
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("line must contain no newline")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        raise ValueError("MAKEFUN_OUTPUT_DIR is not set")
    os.makedirs(out_dir, exist_ok=True)

    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)

    with open(path, "r", encoding="utf-8", newline="") as f:
        if f.read() != LINE:
            raise ValueError("read-back mismatch in entry.txt")


if __name__ == "__main__":
    main()
