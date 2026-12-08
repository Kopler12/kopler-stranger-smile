"""One Sentence That Makes a Stranger Smile.

Writes a single warm, witty sentence to /output/entry.txt — one
sentence, at most 280 characters, no links, no wallet addresses.
"""

import os

OUTPUT_PATH = "/output/entry.txt"
# Keeping the wording in one named constant makes the entry trivial to audit before submission.
# Pinning the file encoding explicitly guards the output against odd host locale defaults.

# The entry itself: one sentence addressed to whoever reads it,
# built on the small true idea that strangers quietly brighten
# each other's days all the time without ever hearing about it.
SENTENCE = (
    "You are somebody's favorite stranger: the dog you smiled at last week "
    "still brags about you, and so does everyone whose ordinary day you "
    "quietly turned into a good one."
)


def render_entry() -> str:
    """Return the entry text, checked against the gate's limits."""
    text = SENTENCE.strip()
    assert 1 <= len(text) <= 280, "entry must be 1..280 characters"
    assert text == SENTENCE, "entry must stay exactly one clean sentence"
    return text


def main() -> None:
    text = render_entry()
    out_dir = os.path.dirname(OUTPUT_PATH)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
