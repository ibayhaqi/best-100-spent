#!/usr/bin/env python3
"""Write the Best $100 entry to /output/entry.txt (or argv[1] / ENTRY_OUTPUT)."""
import os
import sys

# Revision 2, final (see docs/kandidat.md): revision 1 fixed the time
# span and the closing punch, but the payoff stopped at one summer.
# The landlord now books every spring — the payoff compounds — and the
# line ends on "that same O-ring", so the last words sharpen the $6
# fix in the first sentence. Trimmed to 278 characters to carry both.
ENTRY = (
    "In March I paid $100 for a pawnshop pressure washer, its wand "
    "cracked; a $6 O-ring fixed it, and by August 14 neighbours paid "
    "me $2,300 for their driveways. The 14th was my old landlord, who "
    "kept my deposit over a dirty patio — now he books me every "
    "spring, on that same O-ring."
)


def main() -> None:
    output = sys.argv[1] if len(sys.argv) > 1 else os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(output)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
