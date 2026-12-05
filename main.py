"""The Excuse You Blurt Out After Wiping Production - Route A (Deadpan Literalist).

The joke: a tired dev refuses to admit the database is gone and reframes the
catastrophe as a pedantic technicality - it is not *gone*, it is merely *empty*,
which is "a different problem, and arguably a simpler one." The laugh comes
from the flat under-reaction: total data loss treated as a boring admin fact.
The line is a single spoken sentence, ASCII only, well under the 140-char
sealed gate, so byte size also helps on exact ties.
"""

import os

LINE = "The database is not gone. It's just empty now, which is a different problem, and arguably a simpler one."

# Sealed gate: 1-140 chars, UTF-8. Fail loudly here rather than shipping an invalid entry.
assert 1 <= len(LINE) <= 140, "entry line out of bounds"


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
