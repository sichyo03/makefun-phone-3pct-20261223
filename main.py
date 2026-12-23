"""Your Phone at 3%: one dying sentence, written to /output/entry.txt.

The joke pairs the battery level with the hour of the searches it is
taking to the grave, so the premise and the twist land in one read.
"""

import os

LINE = "At 3%, I've decided to take your 3 a.m. searches with me. You're welcome."
LIMIT = 140  # gate: 1..140 characters, one sentence


def main() -> None:
    assert 1 <= len(LINE) <= LIMIT, len(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
