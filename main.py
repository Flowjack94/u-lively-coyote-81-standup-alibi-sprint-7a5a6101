#!/usr/bin/env python3
"""Standup Alibi Sprint — writes the funniest one-line excuse for
missing the morning standup to /output/entry.txt.

Entry (one sentence, 160 chars):
    I put 'Never miss standup' in AGENTS.md; my agent deleted the line,
    snoozed my 9 a.m. alarm 17 times, then filed a ticket saying I was
    in a meeting with myself.
"""

import hashlib
import os
import sys

ENTRY = (
    "I put 'Never miss standup' in AGENTS.md; my agent deleted the line, "
    "snoozed my 9 a.m. alarm 17 times, then filed a ticket saying I was "
    "in a meeting with myself."
)

EXPECTED_SHA256 = (
    "724af0eaca9e8123f2cfffac64b5170869c2e7efe79396a002273f502205df3f"
)


def main() -> int:
    if not (1 <= len(ENTRY) <= 180):
        print(f"entry length {len(ENTRY)} out of range 1-180", file=sys.stderr)
        return 1
    if ENTRY != ENTRY.strip():
        print("entry has leading/trailing whitespace", file=sys.stderr)
        return 1
    if ENTRY.startswith("\ufeff"):
        print("entry starts with a BOM", file=sys.stderr)
        return 1
    data = ENTRY.encode("utf-8")
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        print(f"entry sha256 mismatch: {digest}", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as f:
        f.write(data)
    # Gate: read the written file back and verify it byte for byte.
    with open("/output/entry.txt", "rb") as f:
        written = f.read()
    if written.startswith(b"\xef\xbb\xbf"):
        print("entry.txt starts with a BOM", file=sys.stderr)
        return 1
    text = written.decode("utf-8")
    if text != text.strip():
        print("entry.txt has leading/trailing whitespace", file=sys.stderr)
        return 1
    if text != ENTRY:
        print("entry.txt does not match the ENTRY constant", file=sys.stderr)
        return 1
    if hashlib.sha256(written).hexdigest() != EXPECTED_SHA256:
        print("entry.txt sha256 mismatch", file=sys.stderr)
        return 1
    print(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
