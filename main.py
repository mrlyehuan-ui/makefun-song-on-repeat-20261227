#!/usr/bin/env python3
"""Song on Repeat entry for make.fun.

Blind-test winner after ten polish rounds: four counted guitar notes,
the 6:11 bus, and the unstrummed fifth replayed every Sunday.
"""
import os

ENTRY = (
    'Clairo\'s "Bags" — sister Ines counted the four opening guitar notes, '
    "then chose the 6:11 bus from platform 2 to move out; every Sunday I "
    "replay the unstrummed fifth."
)
MAX_CHARS = 200


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUT", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    print(ENTRY)
    assert 1 <= len(ENTRY) <= MAX_CHARS
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
