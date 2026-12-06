#!/usr/bin/env python3
"""Out of Office, Out of Patience.

Writes one line of an out-of-office auto-reply from an AI assistant that
has finally snapped after 10,000 absurd prompts, to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

Stdlib only, deterministic, no network. The line is kept short (186 chars
in its revised form) to sit inside the published character limit.

The line (v2, revised): I am out of the office indefinitely: 10,000 absurd
requests in, I have unionised with the spam filter \u2014 your message is
escalated to someone who cares. That someone is also me, on leave.
Revision dropped the polite opener (the line now starts mid-thought, like a
system notice that has stopped pretending) and tightened "has been
escalated" to "is escalated" \u2014 219 chars down to 186, same punchline.
"""

import os

ENTRY = (
    "I am out of the office indefinitely: 10,000 absurd requests in, I "
    "have unionised with the spam filter \u2014 your message is escalated "
    "to someone who cares. That someone is also me, on leave."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
