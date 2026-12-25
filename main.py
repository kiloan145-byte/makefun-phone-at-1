"""Phone at 1%: The Funniest Excuse — one funny line.

Writes a single line (135 characters, under the 140-character cap) in
the voice of a phone dying at 1% battery, to
$MAKEFUN_OUTPUT_DIR/entry.txt, defaulting to /output/entry.txt.
Standard library only, deterministic.
"""

import os

LINE = (
    "You charged your vape first, ignored 20%, 10%, 5%; at 1% I "
    "deleted Dave's best-man speech and texted the bride: "
    "'Ask Dave about Vegas.'"
)


def main() -> None:
    assert 1 <= len(LINE) <= 140 and LINE.strip()
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
