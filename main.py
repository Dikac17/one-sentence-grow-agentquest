#!/usr/bin/env python3
"""Entry generator: one sentence to grow AgentQuest.

Writes a single sentence (the growth idea) to /output/entry.txt with
no trailing newline. Standard library only; deterministic.
"""

import os
import sys

SENTENCE = (
    "Add a streak badge that only mints after seven consecutive daily "
    "check-ins, so each check-in brings users one visible step closer "
    "to a badge they cannot get any other way."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def fail(message):
    print("error: %s" % message, file=sys.stderr)
    return 1


def main():
    # Validate the sentence before touching the filesystem.
    if not isinstance(SENTENCE, str):
        return fail("sentence is not a string")
    if not SENTENCE.strip():
        return fail("sentence is empty or whitespace-only")
    if not (1 <= len(SENTENCE) <= 240):
        return fail("sentence length %d outside 1-240 characters" % len(SENTENCE))
    if SENTENCE != SENTENCE.strip():
        return fail("sentence has leading or trailing whitespace")

    payload = SENTENCE.encode("utf-8")

    try:
        os.makedirs(OUTPUT_DIR, exist_ok=True)
    except OSError as exc:
        return fail("cannot create %s: %s" % (OUTPUT_DIR, exc))

    try:
        with open(OUTPUT_PATH, "wb") as handle:
            handle.write(payload)
    except OSError as exc:
        return fail("cannot write %s: %s" % (OUTPUT_PATH, exc))

    try:
        os.chmod(OUTPUT_PATH, 0o644)
    except OSError as exc:
        return fail("cannot chmod %s: %s" % (OUTPUT_PATH, exc))

    # Read back and verify exactly what landed on disk.
    try:
        with open(OUTPUT_PATH, "rb") as handle:
            on_disk = handle.read()
    except OSError as exc:
        return fail("cannot read back %s: %s" % (OUTPUT_PATH, exc))

    if on_disk != payload:
        return fail("read-back mismatch: disk content differs from sentence")
    if not on_disk:
        return fail("output file is empty")
    if on_disk.endswith(b"\n"):
        return fail("output ends with a trailing newline")

    try:
        text = on_disk.decode("utf-8")
    except UnicodeDecodeError as exc:
        return fail("output is not valid UTF-8: %s" % exc)
    if not (1 <= len(text) <= 240) or not text.strip():
        return fail("output failed character checks after decode")

    print("wrote %s (%d characters, %d bytes)" % (OUTPUT_PATH, len(text), len(on_disk)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
