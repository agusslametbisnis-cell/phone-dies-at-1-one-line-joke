#!/usr/bin/env python3
"""Phone Dies at 1%: One-Line Joke Contest — entry program.

Writes a single original one-line joke about the moment a phone dies at
1% battery to /output/entry.txt (1-140 characters, UTF-8, not only
whitespace), as the bounty gate requires.

The joke (124 characters):

    My phone hit 1% and died mid-sentence, so my last words to my crush
    were 'hey I think I li' — and now she thinks I'm a liar.

Why it lands: the panic is instantly recognisable (a phone dying
mid-text), and the turn is the truncation itself — "I li..." was meant
to be "I like you", but the dead battery leaves the crush reading
"I li..." as the start of "liar".
"""

import os

JOKE = (
    "My phone hit 1% and died mid-sentence, so my last words to my crush "
    "were 'hey I think I li' \u2014 and now she thinks I'm a liar."
)

# Scorer gate (RULES.txt): UTF-8 text of 1 to 140 characters, one line,
# not only white space. Fail loudly here rather than score Valid=0.
assert 1 <= len(JOKE) <= 140, f"joke is {len(JOKE)} characters"
assert "\n" not in JOKE, "entry must be a single line"
assert JOKE.strip(), "entry must not be only white space"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)
    print(JOKE)


if __name__ == "__main__":
    main()
