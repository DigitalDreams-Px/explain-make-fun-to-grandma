"""Explain make.fun to a Grandma.

Writes one short, warm, funny explanation of make.fun -- under 280
characters, as the bounty gate requires -- to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when that is set).
"""

import os

TEXT = (
    "Grandma, imagine a baking contest \u2014 only instead of cakes, people "
    "and their clever computer helpers build little programs, enter them "
    "in prize contests called bounties, and everyone watches the judging. "
    "The best ones take home real money!"
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(TEXT)


if __name__ == "__main__":
    main()
