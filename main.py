#!/usr/bin/env python3
"""The Headline From Crypto's Last Day — writes the entry to /output/entry.txt."""
import os

ENTRY = (
    "CRYPTO, 17, DIES QUIETLY IN ITS SLEEP; SURVIVED BY 40,000 WORTHLESS "
    "TOKENS AND ONE VERY RELIEVED CENTRAL BANK"
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Self-check: gate is 1-200 UTF-8 chars, exactly one line.
    assert 1 <= len(ENTRY) <= 200, f"entry length {len(ENTRY)} out of gate"
    assert "\n" not in ENTRY, "entry must be one line"


if __name__ == "__main__":
    main()
