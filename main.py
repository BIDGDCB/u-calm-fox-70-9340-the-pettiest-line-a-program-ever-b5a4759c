#!/usr/bin/env python3
"""The Pettiest Line a Program Ever Delivered.

Writes one line about the pettiest thing a piece of software ever did to a person: a printer that cannot print black without cyan, but can always print an ad to /output/entry.txt. The line is fixed in this
file: the program's whole job is to deliver it exactly, inside the
competition gate (1-140 characters, one line).
"""

import os

LINE = 'My printer refused to print in black because the cyan cartridge was empty, then printed a full-color ad for cyan cartridges.'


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
