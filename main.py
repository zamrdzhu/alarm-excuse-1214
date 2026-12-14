#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Alarm Clock Gave — make.fun entry.

Writes the alarm clock's excuse, in its own voice, to
/output/entry.txt. Deterministic: the same grievance on every run.

Drafting notes (judged on funniness, twist, alarm-clock voice):
  - The clock did its job: it rang at 7:00 sharp. The excuse is not
    failure, it is a relationship that ended by mutual agreement.
  - Concrete clock detail carries the voice: nine snoozes, being
    sworn at, and being thrown at the wall.
  - "Swore at me in two languages" is the specific, escalating detail
    that makes the final "mutual" land.
"""

import os

LINE = (
    "I rang at 7:00 sharp, but you snoozed me nine times, swore at me "
    "in two languages, and threw me at the wall \u2014 I assumed "
    "'never again' was mutual."
)

MAX_CHARACTERS = 200
EXPECTED_CHARACTERS = 145


def main() -> None:
    assert len(LINE) == EXPECTED_CHARACTERS, len(LINE)
    assert 1 <= len(LINE) <= MAX_CHARACTERS, len(LINE)
    assert LINE.strip() == LINE
    assert "\n" not in LINE
    print(LINE)
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    # No trailing newline: the gate counts every character.
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
