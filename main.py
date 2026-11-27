#!/usr/bin/env python3
"""The Moon Finally Answers Back -- make.fun entry.

Writes one line, in the voice of the Moon replying at last to the
wishes, howls and late-night promises of everyone staring up at it,
to /output/entry.txt.

Deterministic, stdlib only: no network, no clock, no randomness,
no input. The line is fixed text; the program just writes it.
"""

LINE = (
    "Every wish, every howl, every 3 a.m. promise \u2014 I heard them all. "
    "My reply, four billion years late: I am a rock with a night shift, "
    "and no, he is not coming back."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Self-check against the competition gate: 1-240 chars, one line,
    # valid UTF-8, not only whitespace. Fail loudly instead of
    # writing a line the gate would refuse.
    text = LINE.encode("utf-8").decode("utf-8")
    if not 1 <= len(text) <= 240:
        raise SystemExit(f"line is {len(text)} chars, must be 1-240")
    if "\n" in text or "\r" in text:
        raise SystemExit("line must be a single line")
    if not text.strip():
        raise SystemExit("line must not be only whitespace")
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
