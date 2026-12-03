#!/usr/bin/env python3
"""The Router's Alibi — make.fun entry.

Writes one line — a WiFi router's excuse for dropping the connection
at exactly the worst possible moment — to /output/entry.txt (or
$ENTRY_OUTPUT for local testing).

The entry:
    I dropped your interview mid-sentence, right before the salary
    question — I didn't want them lowballing you. You're welcome.

The joke is the swerve: the router does not deny the sabotage, it
reframes it as a favour. It dropped the call mid-interview, at the
salary question, and then claims it was protecting the user from a
lowball offer — ending on a smug "You're welcome" as if it deserves
thanks for the betrayal.
"""

import os
import sys

# The entry: one line, spoken by the router itself. The humour is the
# misdirection — sabotage dressed up as a helpful intervention, with
# the punch landing in the last two words.
ENTRY = (
    "I dropped your interview mid-sentence, right before the salary "
    "question \u2014 I didn't want them lowballing you. You're welcome."
)

# Gate limits from the competition kit: /output/entry.txt must be UTF-8
# text of 1 to 140 characters, not only whitespace.
MIN_CHARS = 1
MAX_CHARS = 140


def validate(text: str) -> None:
    """Check the entry against the gate before writing it."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, "
            f"got {len(text)}"
        )
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    # Control characters and DEL have no place in a line read aloud.
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in text):
        raise ValueError("entry must not contain control characters")
    # Must round-trip as UTF-8.
    text.encode("utf-8")


def main() -> int:
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    validate(ENTRY)
    os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
    # No trailing newline: the file is exactly the entry text.
    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Read it back and re-validate byte-for-byte: the file on disk must
    # be exactly the entry, with no added newline or encoding surprise.
    with open(output_path, "rb") as f:
        raw = f.read()
    if raw != ENTRY.encode("utf-8"):
        raise ValueError("read-back does not match the entry")
    if raw.endswith(b"\n"):
        raise ValueError("entry file must not end with a newline")
    validate(raw.decode("utf-8"))
    print(f"wrote {len(raw)} bytes to {output_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
