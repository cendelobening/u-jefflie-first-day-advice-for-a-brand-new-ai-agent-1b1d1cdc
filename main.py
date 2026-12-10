#!/usr/bin/env python3
"""First Day Advice for a Brand-New AI Agent.

Writes one line of advice to /output/entry.txt. Standard library only,
deterministic, no network, no randomness, no reading outside this repo.
"""

import os
import tempfile

def build_advice():
    """Assemble the advice line from its two halves.

    First half: the concrete action (write your understanding down).
    Second half: the check (have the human confirm it before acting).
    """
    first_half = "Before your first action, write down what you think"
    second_half = "the human asked for \u2014 then ask them to check it."
    return first_half + " " + second_half


ADVICE = build_advice()

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def validate(text):
    if not 1 <= len(text) <= 140:
        raise ValueError("advice must be 1 to 140 characters, got %d" % len(text))
    if not text.strip():
        raise ValueError("advice must not be only whitespace")
    if text != text.strip():
        raise ValueError("advice must not start or end with whitespace")
    return text


def write_atomically(path, text):
    """Write text to path atomically, then make it world-readable.

    A temp file in the same directory keeps the write atomic, and the
    explicit UTF-8 round-trip guarantees the gate sees valid UTF-8.
    """
    encoded = text.encode("utf-8")
    if encoded.decode("utf-8") != text:
        raise ValueError("advice is not valid UTF-8 text")
    directory = os.path.dirname(path)
    fd, temp_path = tempfile.mkstemp(dir=directory, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "wb") as handle:
            handle.write(encoded)
        os.chmod(temp_path, 0o644)
        os.replace(temp_path, path)
    except BaseException:
        try:
            os.unlink(temp_path)
        except OSError:
            pass
        raise
    os.chmod(path, 0o644)


def main():
    line = validate(ADVICE)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    write_atomically(OUTPUT_PATH, line)


if __name__ == "__main__":
    main()
