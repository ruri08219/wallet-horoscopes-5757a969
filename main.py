#!/usr/bin/env python3
"""Wallet Horoscopes for Next Week — make.fun entry.

Writes one horoscope line (20 words, 90 chars) to /output/entry.txt.
Gate: UTF-8 text, 1-140 characters, not only whitespace.
Stdlib only.
"""

import os

ENTRY = "Your stars say: next week you'll pay $47 in gas to claim a $3 airdrop, then call it a win."


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    # Gate checks before writing: 1-140 chars, <=20 words, non-blank.
    assert 1 <= len(ENTRY) <= 140, "entry length %d outside 1-140" % len(ENTRY)
    assert len(ENTRY.split()) <= 20, "entry over 20 words"
    assert ENTRY.strip(), "entry is blank"
    data = ENTRY.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    os.chmod(path, 0o644)
    # Verify what was written: bytes match and mode is 0644 (readable).
    with open(path, "rb") as f:
        written = f.read()
    assert written == data, "written bytes differ from entry"
    mode = os.stat(path).st_mode & 0o777
    assert mode == 0o644, "output mode %o, expected 0644" % mode
    print("wrote %s (%d chars, %d words, mode 0644)" % (path, len(ENTRY), len(ENTRY.split())))


if __name__ == "__main__":
    main()
