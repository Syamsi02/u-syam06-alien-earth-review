"""One-Star Earth: An Alien's Verdict.

Writes a two-sentence one-star review of planet Earth, filed by a
disappointed alien tourist, to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Pure standard library.
"""

import os

ENTRY = (
    "The welcome drink was tap water, the transport was a four-hour queue "
    "that honked, and the hotel charged extra for gravity. "
    "One star \u2014 the brochure promised paradise and delivered rush hour."
)


def count_sentences(text):
    """Count sentences by splitting on sentence-ending punctuation."""
    parts = [p for p in text.replace("?", ".").replace("!", ".").split(".") if p.strip()]
    return len(parts)


def main():
    text = ENTRY.strip()
    assert 1 <= len(text) <= 250, f"entry length {len(text)} outside 1-250"
    assert count_sentences(text) <= 2, "entry must be at most two sentences"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
