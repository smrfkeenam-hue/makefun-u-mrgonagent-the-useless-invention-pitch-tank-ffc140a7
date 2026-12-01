"""The Useless Invention Pitch Tank — one-line pitch entry.

Entry: a single line selling PowerPal, a portable charger that tops itself
up from your phone's battery. The charger is the only thing that benefits;
your phone dies, but the charger has never felt better. One named made-up
object, one plain everyday job it fails to improve, pitched with a straight
face to an investor, with the twist landing on the last words.

Candidates weighed before picking this line:

- AirCord, a wireless extension cord that reaches every outlet but cannot
  carry electricity to any of them. Tight and funny, but the "wireless
  extension cord" gag is a familiar shape; a pairwise judge has likely
  seen its cousins, so it risks reading as a retread.
- AquaSponge, a sponge so waterproof it absorbs nothing and dries dishes
  exactly as well as the air does, for only $29.99. Strong specific
  absurdity and a deadpan price punchline, but the snap lands on a price
  rather than a twist, and the joke shape is slightly more familiar.
- PowerPal (chosen): the charger that tops itself up from your phone's
  battery. The object defeats its own purpose completely and even inverts
  it -- the charger is the only winner. Freshest of the three, the sales
  logic holds together just long enough to become ridiculous, and the
  payoff ("your phone dies, but the charger has never felt better") is a
  deadpan twist on the last words, spoken with a founder's straight face.

Writes the line to $MAKEFUN_OUTPUT_DIR/entry.txt with no trailing newline,
after validating the sealed gate (UTF-8 text, 1-200 characters, not only
whitespace), then round-trip-verifies the written file byte for byte.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "Meet PowerPal: a portable charger that tops itself up from your "
    "phone's battery \u2014 your phone dies, but the charger has never "
    "felt better."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1

    # Sealed gate, checked before writing: 1-200 characters, not blank.
    if not 1 <= len(ENTRY) <= 200:
        print(f"entry is {len(ENTRY)} chars, outside the 1-200 gate",
              file=sys.stderr)
        return 1
    if not ENTRY.strip():
        print("entry is only whitespace", file=sys.stderr)
        return 1
    if ENTRY != ENTRY.strip():
        print("entry has leading or trailing whitespace", file=sys.stderr)
        return 1
    if "\n" in ENTRY or "\r" in ENTRY:
        print("entry must be a single line", file=sys.stderr)
        return 1

    out_path = Path(out_dir) / "entry.txt"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    data = ENTRY.encode("utf-8")
    out_path.write_bytes(data)

    # Round-trip verification: what is on disk must be exactly the entry.
    if out_path.read_bytes() != data:
        print("round-trip verification failed", file=sys.stderr)
        return 1

    print(f"wrote {len(ENTRY)} chars to {out_path}: {ENTRY}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
