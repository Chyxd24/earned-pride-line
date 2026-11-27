#!/usr/bin/env python3
"""Write the One Line of Earned Pride entry to MAKEFUN_OUTPUT_DIR/entry.txt."""

import os

ENTRY = (
    "Two years bussing, he'd memorised the tasting menu off discarded tickets; "
    "tonight, mid-service, the chef turned and asked what he thought of the sauce."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()
