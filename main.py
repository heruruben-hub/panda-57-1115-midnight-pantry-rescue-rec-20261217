#!/usr/bin/env python3
"""Midnight Pantry Rescue Recipe Cards entry.

Writes one recipe card to /output/entry.txt (UTF-8, 600-950 characters).
"""
import os

ENTRY = """MIDNIGHT KECAP EGG FRIED RICE
1 hungry person, 10 minutes, one wok

PANTRY (exact ratios)
250 g cold cooked rice (1.5 cups), 1 egg, 2 shallots + 2 garlic
cloves sliced, 1-2 bird chillies, 2 tbsp oil, 1.5 tbsp kecap
manis (sweet soy), 0.5 tsp salt, pinch of white pepper,
spring onion if handy.

METHOD
1. 1 tbsp shimmering oil: scramble egg 30 seconds, lift out
   while still soft and glossy.
2. Remaining oil: fry shallot, garlic, chilli 90 seconds to
   pale gold, never brown.
3. Rice in. Spread flat 60 seconds to crisp, then toss
   2 minutes, pressing clumps apart with the spoon's back.
4. Kecap round the hot wok edge to caramelise; salt, pepper;
   toss 60 seconds till every grain is glossy amber.
5. Fold egg back in, spring onion over, eat at once.

PRO TIP: Wet rice steams, dry rice fries. No leftovers? Spread
fresh rice on a plate, microwave 5 minutes to dry it first.
No kecap? Stir 1 tbsp soy sauce with 2 tsp sugar instead.
"""


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    print(f"Wrote {path}: {len(ENTRY)} characters")


if __name__ == "__main__":
    main()
