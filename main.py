"""One Line: The Funniest Excuse for Being Late.

Draft thinking: specific, absurd, deadpan, one image only.
Candidates: cat sat on my keys and negotiated (cat jokes are
crowded); alarm listened to like a podcast (relatable but no
event); bus stopped for a duck and the duck took the last seat
(one image, escalation lands on me standing). Starting with the
cat version, then revising to the duck.
Gate: /output/entry.txt, 1-200 characters, single line.
"""

import os

ENTRY = (
    "Sorry I'm late: my bus stopped for a duck, and then the "
    "duck got on and took the last seat."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
