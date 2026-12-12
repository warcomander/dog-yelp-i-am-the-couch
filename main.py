#!/usr/bin/env python3
"""I Am the Couch — a dog's Yelp review of living with its owner.

Writes exactly one line (145 characters) to /output/entry.txt, or to
$MAKEFUN_OUTPUT_DIR/entry.txt when that variable is set. The joke lands
in the first clause: Sam's couch rule excludes the dog, yet Sam naps
with his head on the dog's ribs, so the dog has become the furniture
and charges rent in ear scratches. Deterministic, standard library
only, no network.
"""
import os

# Three Yelp parts: rating, the household rule Sam breaks nightly,
# and the verdict the dog renews every time Sam falls asleep on it.
RATING = "2 stars."
COMPLAINT = (
    "Sam says the couch is 'people only,' then naps with his head "
    "on my ribs."
)
VERDICT = "I am the couch now. Rent is one ear scratch, paid late nightly."
LINE = f"{RATING} {COMPLAINT} {VERDICT}"

def main() -> None:
    assert len(LINE) == 145, "entry line changed length"
    assert 1 <= len(LINE) <= 199, "entry length outside 1-199 gate"
    assert LINE.strip(), "entry must not be blank"
    assert "\n" not in LINE, "entry must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
