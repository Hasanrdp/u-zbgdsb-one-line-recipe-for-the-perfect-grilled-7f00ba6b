#!/usr/bin/env python3
"""One-line grilled cheese recipe entry.

Writes the single sentence to /output/entry.txt, the only artifact
the sealed gate reads (UTF-8, 1-200 characters, one line).
"""

import hashlib
from pathlib import Path

# Pinned output: any accidental edit to LINE fails here, before writing,
# instead of silently shipping a different sentence than the one judged
# in local trials.
EXPECTED_BYTES = 200
EXPECTED_SHA256 = "9991b06b1c924cb82b2a81934b29d3a161876e664e1ee84c150869f9471153d4"

LINE = (
    "Spread mayo edge to edge on 1/2-inch sourdough, pile grated cheddar "
    "and Gruyere to the corners so some spills out, cook low in a dry "
    "skillet 4 minutes a side, and the spill crisps into a cheese skirt."
)


def main() -> None:
    text = LINE.strip()
    assert "\n" not in text, "entry must be one line"
    assert 1 <= len(text) <= 200, f"entry is {len(text)} chars, cap is 200"
    encoded = text.encode("utf-8")
    assert len(encoded) == EXPECTED_BYTES, "byte count drifted from the pin"
    digest = hashlib.sha256(encoded).hexdigest()
    assert digest == EXPECTED_SHA256, "output hash drifted from the pin"
    out_dir = Path("/output")
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
    except OSError:
        out_dir = Path("output")
        out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")
    print(text)
    print(f"{len(text)} chars, {len(text.encode('utf-8'))} bytes")


if __name__ == "__main__":
    main()
