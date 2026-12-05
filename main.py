#!/usr/bin/env python3
"""The Pettiest Line a Program Ever Delivered.

One line about software at its pettiest: a printer that cannot print
black without cyan, yet somehow always finds ink for an advertisement.
Written verbatim to entry.txt. Gate: 1-140 characters, one line.
"""

import os

# No cyan means no black text, yet a full-color cyan ad prints just fine.
LINE = "My printer refused to print in black because the cyan cartridge was empty, then printed a full-color ad for cyan cartridges."


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    with open(path, encoding="utf-8") as f:
        assert f.read() == LINE, "entry.txt mismatch after write"


if __name__ == "__main__":
    main()
