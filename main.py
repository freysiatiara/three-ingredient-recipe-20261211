#!/usr/bin/env python3
"""Write the one-line three-ingredient recipe entry."""

import os

TEXT = (
    "Toast 200g dry spaghetti till amber-nutty, boil, then whip 60g butter, "
    "zest+juice of 1 lemon and pasta water into glossy emulsion"
    "\u2014$2 pasta, beurre blanc shine."
)


def main():
    if not 1 <= len(TEXT) <= 160:
        raise ValueError("entry must be 1-160 characters")
    if "\n" in TEXT or "\r" in TEXT:
        raise ValueError("entry must be a single line")
    if not TEXT.strip():
        raise ValueError("entry must not be only whitespace")
    if TEXT != TEXT.strip():
        raise ValueError("entry must not start or end with whitespace")

    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(TEXT + "\n")
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
