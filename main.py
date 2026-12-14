#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Being Late entry.

Writes one funny single-sentence excuse for being late to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

The joke: the delay is not traffic or an alarm but a hostage
negotiation at ankle height. A toddler has hidden one shoe --
only one, the detail that makes it believable -- and is holding
out for a ransom of two biscuits, so the speaker is late
because they are losing a negotiation to someone in pyjamas.
Warm, specific, and exactly the line a parent would actually
send a boss, teacher, friend or partner.

Gate: UTF-8 text of 1 to 140 characters, not only whitespace.
This line is 105 characters, one sentence, no trailing newline.
Pure standard library, deterministic, no network, no input.
"""

import os
from pathlib import Path

ENTRY = (
    "Sorry I'm late, my toddler hid one of my shoes and is "
    "currently negotiating its release for two biscuits."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert "\n" not in ENTRY, "entry must be a single line"

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    data = ENTRY.encode("utf-8")
    target.write_bytes(data)

    # Read back byte for byte: what the gate sees is what we wrote,
    # ransom note and all.
    assert target.read_bytes() == data
    print(ENTRY)


if __name__ == "__main__":
    main()
