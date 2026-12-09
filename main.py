"""The Office One-Liner Open — entry program.

Writes one short joke about office life to the output entry file.
Deterministic, standard library only, no network.
"""

import os

JOKE = (
    "The deadline was \"end of day,\" so I asked whose — Ken in "
    "Auckland finished his yesterday, and I'd like to borrow it."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(JOKE + "\n")


if __name__ == "__main__":
    main()
