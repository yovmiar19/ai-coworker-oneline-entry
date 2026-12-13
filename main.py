"""AI Coworker One-Liner Sprint entry.

Writes one funny line about working with an AI coworker to
/output/entry.txt (gate: UTF-8, 1-120 characters).
"""

import os

LINE = (
    "My AI coworker hallucinated a client, scheduled a call "
    "with him, and now I miss him."
)


def main() -> None:
    assert 1 <= len(LINE) <= 120, "line must fit the 1-120 char gate"
    assert LINE.strip(), "line must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
