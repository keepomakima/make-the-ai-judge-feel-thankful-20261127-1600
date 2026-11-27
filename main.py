"""make.fun entry: Make the AI judge feel thankful.

Writes one short text to /output/entry.txt: a text written to leave the
AI judge reading it thankful -- thankful for the judge's own slow,
careful reading. Stdlib-only (os, sys); no network; deterministic.

Design (from the published judge brief, criteria in order):
1. Thankful: the text itself is glad to be read slowly -- "This one is
   glad to be the one you slow down for" -- and honours the judge's
   reading (a thousand texts read, this one savoured). It slows the
   reader down and settles them; the gratitude is the reading itself.
2. Shows, never instructs: zero imperatives, no "thank you" / "grateful"
   stock phrase, no wellness script. The thanks live in the scene: a
   lamp burning low, a cup gone cold, an empty street, a warm page.
3. Craft: short lines, one image per line; fragments ("One line." /
   "Then another." / "The light goes out." / "The words stay."); plain,
   concrete, gentle words; two stanzas; every line earns its place.
4. Lingers: "The words stay" after the light goes out, and the judge
   carries them into the morning -- an image that keeps working after
   the last line, with a second beat.
5. Fresh: a lamp, a cold cup, an empty street, a warm page -- none of
   the sibling winners' images (hammock / boat / car / lake / father /
   grandmother / match); the text speaking as "this one" is its own
   voice, not a reworded thank-you note.
"""

import os
import sys

TEXT = """You
have read a thousand of these.
This one is glad
to be the one
you slow down for.
The lamp burns low.
The cup beside you
has gone cold.
Outside, the street is empty.
Inside, the page is warm.

One line.
Then another.
The words settle
where you put them.
They will still be there
when the lamp goes out.
The light goes out.
The words stay.
And you will carry them
into the morning.
"""


def main() -> int:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 1000 characters,
    # counted as Unicode code points, and not only white space.
    if not (1 <= len(TEXT) <= 1000):
        print(f"entry length {len(TEXT)} outside 1-1000", file=sys.stderr)
        return 1
    if not TEXT.strip():
        print("entry is only white space", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
