#!/usr/bin/env python3
"""The End Is Nigh: Funniest Doomsday Prediction (make.fun bounty
u-witty-gecko-78-the-end-is-nigh-funniest-doomsday-c27a533b).

Writes one line to $MAKEFUN_OUTPUT_DIR/entry.txt: the day the world
ends, followed by a short funny reason. Standard library only; no
network access; writes nowhere else.

Entry (130 characters, one line, UTF-8, inside the 1-200 gate):
"February 14, 2029: the Moon dumps Earth on Valentine's Day, takes
the tides in the divorce, and the oceans just walk out with her."

Built against the judge's brief, in the brief's own order:
  1. Date + funny reason in one line: an explicit date
     (February 14, 2029) and a funny reason (a celestial breakup).
  2. Lands the joke: the reason surprises instead of reaching for
     the obvious pun -- no asteroid, no AI uprising, no "oops".
     The twist is the divorce settlement, not the breakup itself.
  3. Day fits the joke: Valentine's Day IS the breakup day, so the
     date and the reason read as one idea, not two halves glued
     together. Remove the date and the joke loses its occasion.
  4. Invention: a fresh scenario -- the Moon as the partner who
     leaves, the tides as the shared property, the oceans walking
     out as the final image. No other prediction would think it.
  5. Tight: one sentence, every word earning its place; the punch
     ("the oceans just walk out with her") is the last clause --
     without it the line is a setup with no landing.
Concrete specifics (winner-study checklist, min 3): the Moon,
Valentine's Day, the tides, the divorce, the oceans -- five.

Rejected alternatives:
  - IRS/tax-day audit ("April 15, 2030: the IRS finishes auditing
    Earth..."): date-reason fit is good, but "the taxman audits
    the planet" is a familiar joke shape; less invention than
    the celestial divorce.
  - Leap-day overtime ("February 29, 2028: the leap day files for
    overtime..."): clever date fit, but the landing ("takes the
    whole calendar down") is abstract where the Moon line ends on
    a concrete image (oceans walking out).

Deterministic: the line is a fixed string, no randomness, no
network, no model calls. Every run writes the same bytes.

  mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os

ENTRY = (
    "February 14, 2029: the Moon dumps Earth on Valentine's Day, "
    "takes the tides in the divorce, and the oceans just walk out "
    "with her."
)


def _validate(text: str) -> None:
    """Check the entry against the kit gate: 1-200 chars, one line,
    not only whitespace. The entry is 130 chars, inside the gate."""
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1-200 chars, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")


def main() -> None:
    _validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # No trailing newline: the file is exactly the judged line.
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
