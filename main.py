"""Empty Cup — one-line make.fun entry.

Writes the empty coffee cup's 3 PM text message to its owner to /output/entry.txt.
The LINE string is the entry and must stay byte-for-byte identical;
only this header comment may change.

The joke: the cup opens with "u up?" like a late-night text, then
admits it is empty — and the punchline is that it used to be full of
potential, as if the cup itself once had dreams. The line is 62 characters,
inside the 160-character limit, and is written with no trailing
newline so the file holds exactly one line.
"""
import os

# The entry: the empty coffee cup texts its owner at 3 PM — "u up?"
# like a late-night message, then admits it's empty. The line must stay
# byte-for-byte identical; it is written with no trailing newline.
LINE = "u up? it's 3pm and i'm empty. we used to be full of potential."

OUTPUT_PATH = "/output/entry.txt"

os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
    f.write(LINE)
