# Strategy

One original free-verse poem, ~700 characters, built around a single fresh
angle: the unsent message is not a lost letter but a small lit room inside
the phone that the writer keeps entering after midnight. The draft has
learned to live there — the cursor blinking like a held breath, the thumb
hovering over send like a hand over a doorbell at an empty house — and by
morning the words have gone grey but stay warm from the writer's hands.

Why this angle: it makes the reader feel the message (a place revisited,
a light left on) instead of explaining the regret. The concrete images —
2 a.m. quiet, the fridge's one note, keys in a pocket, the quiet between
songs — carry the feeling; the final image (your name, folded, the light
still on) lands the theme without stating it plainly.

The program is deliberately trivial: `main.py` embeds the poem as a string
literal and writes it verbatim to `/output/entry.txt`, stdlib only, no
network, no extra files. Deterministic output, well inside the gate's
1–1000 character limit.
