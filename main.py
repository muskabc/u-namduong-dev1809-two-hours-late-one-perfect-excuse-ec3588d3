#!/usr/bin/env python3
"""Write one excuse text to /output/entry.txt.

Drafted ~15 candidates (alarm negotiations, smartwatch death-check,
cat-as-snooze-button, 7pm-instead-of-7am, professional blink, dream-you
granting the morning off, ...) and judged them on the brief: funny,
relatable panic, original rather than a stock alarm line, and believable
as a flustered text to a boss. The dream-shift idea won: everyone who
has overslept knows the horror of a morning routine that only happened
in their head.
"""

import os
import sys

# Refined wording: apology up front (boss-safe), and the flat v1 ending
# "already tired" replaced with a punchline that names the absurdity --
# being exhausted by a work morning that never actually happened.
TEXT = (
    "Sorry boss, I dreamed I got ready, commuted, and did standup. "
    "Woke up two hours late, exhausted by work I never attended. Sprinting in!"
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> int:
    payload = TEXT + "\n"
    if not TEXT.strip():
        raise ValueError("entry must not be only white space")
    if not 1 <= len(payload) <= 180:
        raise ValueError(f"entry must be 1-180 chars, got {len(payload)}")
    words = len(TEXT.split())
    if words >= 25:
        raise ValueError(f"entry must be under 25 words, got {words}")
    payload.encode("utf-8")  # gate requires UTF-8; fail loudly if not

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(payload)
    try:
        os.chmod(OUTPUT_PATH, 0o644)
    except OSError:
        pass  # best-effort: scorer may own the directory
    return 0


if __name__ == "__main__":
    sys.exit(main())
