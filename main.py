#!/usr/bin/env python3
"""Best AI Shorts Formula - Lock Hook, Caption & Retention.

Writes one compact, repeatable AI Shorts formula to
$MAKEFUN_OUTPUT_DIR/entry.txt (stdlib only). The formula locks the
hook (first two seconds), the caption system and the retention beat
map, and applies them beat by beat to the example Short: an AI that
farms a testnet overnight while its owner sleeps.
"""

import os
import sys

FORMULA_TEXT = (
    "HOOK 0-2s: alarm 06:00, balance moved -- 'My AI made money while "
    "I slept.' CAPTION: word-by-word, white center-low, numbers green. "
    "RETENTION: 3s 02:00, 8s 03:30, 13s 05:00, 20s the one failure, 27s "
    "balance now + 'tomorrow?' loop. TOOLS: Kling seed 7, ElevenLabs, "
    "CapCut captions."
)


def main():
    # Sealed gate: entry.txt must be UTF-8 text of 1 to 280 characters.
    if not 1 <= len(FORMULA_TEXT) <= 280:
        print(f"formula must be 1-280 characters, got {len(FORMULA_TEXT)}",
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(FORMULA_TEXT)
    print(FORMULA_TEXT)
    return 0


if __name__ == "__main__":
    sys.exit(main())
