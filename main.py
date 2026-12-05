#!/usr/bin/env python3
"""Write one original poem about the last message never sent.

Reads nothing, needs no network; the poem is embedded below and is
written verbatim to /output/entry.txt.
"""

import os

POEM = """It lives in the phone now, a small lit room
I keep entering after midnight — three lines
I typed at 2 a.m., when the house was quiet
enough to hear the pipes tick their one cold note.

I miss you. I was wrong. Forgive me.
The cursor blinks, patient as a held breath,
and my thumb hovers over send the way
a hand hovers over a doorbell at a house
where the porch light burned out years ago.

By morning the words have gone grey,
unsent, unanswered, still warm from my hands.
I carry them everywhere — in the pocket
beside my keys, in the quiet between songs —
a letter with no stamp, no address,
only your name, folded, and the light
still on in that one small room."""


def main() -> None:
    # The gate accepts 1-1000 characters of UTF-8 text; fail loudly here
    # rather than submitting an entry the scorer would refuse.
    assert 1 <= len(POEM) <= 1000, f"poem is {len(POEM)} chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(POEM + "\n")


if __name__ == "__main__":
    main()
