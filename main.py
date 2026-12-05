#!/usr/bin/env python3
"""Roast Your Wi-Fi — one line, no mercy.

The bounty asks for a single line of at most 180 characters that roasts
the entrant's own Wi-Fi network and the way it keeps betraying them:
dropouts, lies about full bars, a router that only works in one corner.

The house judge (z-ai/glm-5.3-flash) compares lines two at a time and
weighs, in this order: the line roasts the entrant's own Wi-Fi and its
betrayal; the burn is precise and recognisable; there is a surprise, an
unexpected angle or fresh comparison; the words fit one breath and the
rhythm carries the punch; the line is worth repeating the next night.

The program writes the fixed line to /output/entry.txt, so both graded
runs produce exactly the same text. The line is a single fixed string:
the router waves full bars at you, then cuts out the second you sit
down — it does not connect, it catfishes. See REVISIONS.md for the
draft and the revision pass that sharpened it against the judge's
criteria, in the judge's own priority order.
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

# Draft v2 (revised) — see REVISIONS.md for the draft and the revision pass.
# The revision tightened the rhythm and replaced the familiar
# "fair-weather friend" comparison with a fresher turn: the network
# does not connect, it catfishes.
LINE = (
    "My Wi-Fi waves full bars at me from the router, then cuts out "
    "the second I sit down — it doesn't connect, it catfishes."
)

OUTPUT = Path(os.environ.get("ROAST_WIFI_OUTPUT", "/output/entry.txt"))
LIMIT = 180


def check(line: str) -> None:
    """Enforce the gate: 1 to 180 characters of UTF-8 text, one line."""
    if not line or line != line.strip():
        raise ValueError("line must be non-blank with no surrounding space")
    if "\n" in line:
        raise ValueError("line must be a single line")
    if len(line) > LIMIT:
        raise ValueError(f"line is {len(line)} chars, over the {LIMIT} cap")
    line.encode("utf-8")


def main() -> int:
    check(LINE)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(LINE, encoding="utf-8")
    print(f"Wrote {len(LINE)} characters to {OUTPUT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
