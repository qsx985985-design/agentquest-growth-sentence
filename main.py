#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

Writes a single sentence (1-240 characters) to /output/entry.txt:
one concrete, actionable idea for growing AgentQuest toward more
badge mints and more daily check-ins.

The idea: tie a limited, unrecoverable badge to a seven-day check-in
streak, so skipping a day permanently costs a badge no later check-in
can earn back. Loss aversion keeps the daily check-in loop alive, and
each completed streak mints a new badge.
"""

import os

MAX_CHARS = 240

SENTENCE = (
    "Let a seven-day check-in streak mint a limited badge that is "
    "lost forever if the streak breaks, so skipping a single day "
    "costs a badge no later check-in can ever earn back."
)


def entry_sentence() -> str:
    """Return the sentence, checked against the gate's length rule."""
    sentence = " ".join(SENTENCE.split())
    if not 1 <= len(sentence) <= MAX_CHARS:
        raise ValueError(
            f"sentence is {len(sentence)} chars, must be 1-{MAX_CHARS}"
        )
    if not sentence.strip():
        raise ValueError("sentence must not be only whitespace")
    return sentence


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(entry_sentence() + "\n")


if __name__ == "__main__":
    main()
