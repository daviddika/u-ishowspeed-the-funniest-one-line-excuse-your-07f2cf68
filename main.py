"""The umbrella's excuse for vanishing in the rain.

Writes one funny line (126 characters, inside the 280-character gate)
in the umbrella's own voice to /output/entry.txt. The line was picked
from 25 drafted candidates scored in the judge's order: on-voice excuse
first, then funnier on first read, umbrella voice, concrete
umbrella-specific detail, and quotability. It avoids the saturated
taxi, witness-protection, resignation and become-a-puddle angles and
turns on the one humiliation only an umbrella can suffer: being flipped
inside out in public.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

LINE = (
    "Sorry, a gust flipped me inside out, the whole street saw my "
    "underside, and I simply cannot show my canopy in this town again."
)
MAX_CHARS = 280


def main() -> None:
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise SystemExit(f"line has {len(LINE)} characters, outside the gate")
    if "\n" in LINE:
        raise SystemExit("the excuse must be one line")
    if len(LINE) != 126:
        raise SystemExit("line drifted from the verified 126 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    print(f"wrote /output/entry.txt: {len(LINE)} characters")


if __name__ == "__main__":
    main()
