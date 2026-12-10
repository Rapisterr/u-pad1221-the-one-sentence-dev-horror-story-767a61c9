"""One-sentence dev horror story: writes the entry to /output/entry.txt."""

import os

STORY = "At 3 a.m. the on-call phone rang, and the voice on the other end was mine, reading our production password aloud from a public repo."


def main():
    text = STORY.strip()
    assert text, "entry must not be empty or only whitespace"
    assert 1 <= len(text) <= 200, f"entry is {len(text)} chars, must be 1-200"
    assert "\n" not in text, "entry must be a single line"
    # One sentence: exactly one sentence-ending period, ignoring the
    # abbreviation in "3 a.m." which is not a sentence boundary.
    body = text.replace("a.m.", "am").replace("p.m.", "pm")
    assert body.count(".") == 1 and body.endswith("."), \
        "entry must be exactly one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
