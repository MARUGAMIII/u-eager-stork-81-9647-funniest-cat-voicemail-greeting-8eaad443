"""Funniest Cat Voicemail Greeting entry.

Writes a single one-line voicemail greeting, as if recorded by a cat,
to /output/entry.txt. The text must be plain ASCII, one line, 1-120
characters. The cat speaks in the first person: the greeting opens on
the crash itself, the beep instruction sits in the middle, and the
defiant punchline ("I would do it again") is the last thing the
caller hears.
"""

ENTRY = "Hi, you've reached Beans. That crash was your vase. Leave a message after the beep. I would do it again."


def main():
    text = ENTRY.strip()
    # Gate self-check: mirror the sealed scorer (1-120 chars, not only
    # whitespace, plain ASCII, a single line) so we never write an
    # invalid entry.
    assert 1 <= len(text) <= 120, "entry must be 1-120 characters"
    assert text.strip(), "entry must not be only whitespace"
    assert all(ord(c) < 128 for c in text), "entry must be plain ASCII"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
