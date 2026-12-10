#!/usr/bin/env python3
"""The Most Committed Relationship I've Ever Had.

Writes one funny line about the moment a phone dies at 1% battery to
``entry.txt`` in the output directory (``MAKEFUN_OUTPUT_DIR`` when set,
otherwise ``/output``).

The joke: a phone's last percent is the most stubborn thing alive — it
hangs on for forty minutes through maps, music and doomscrolling, then
dies the very second you actually need it. The turn reframes that
stubbornness as loyalty: the most committed relationship the speaker
has ever had. Lived-in (everyone has nursed a 1% phone), surprising
(the dying phone is the faithful one), warm (the joke is on the speaker,
not on anyone else), and tight enough to land in one breath.
"""

import os
import sys

# The line. One sentence, 121 characters: a concrete, lived-in detail
# (the 1% that refuses to die for forty minutes), the universal worst
# moment (it dies the second you need it), and a turn that reframes the
# phone's stubbornness as the most committed relationship the speaker
# has ever had. "Clung to" carries the personification the punchline
# pays off: the phone that will not let go is the faithful one.
LINE = "My phone clung to 1% for forty minutes, then died the second I needed it — the most committed relationship I've ever had."


def main() -> int:
    line = " ".join(LINE.split())
    if not line or len(line) > 140:
        print(f"line must be 1-140 characters, got {len(line)}", file=sys.stderr)
        return 1
    if line.count(".") != 1 or not line.endswith("."):
        print("line must be exactly one sentence", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(f"wrote {len(line)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
