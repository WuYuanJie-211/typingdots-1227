#!/usr/bin/env python3
"""Entry writer for the Typing Dots one-liner bounty.

Writes the single entry line to /output/entry.txt (UTF-8, no trailing
newline) and makes the file world-readable. Nothing is written anywhere
inside the repository.
"""

import os

ENTRY = (
    "The typing bubble collapsed right as the office printer jammed, "
    "so I now know what it feels like to be canceled by two machines."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    data = ENTRY.encode("utf-8")
    # Create/truncate directly with the target mode so the file is never
    # briefly unreadable, then flush to disk before closing.
    fd = os.open(OUTPUT_PATH, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        written = 0
        while written < len(data):
            written += os.write(fd, data[written:])
        os.fsync(fd)
        # If the file already existed with a stricter mode, O_CREAT's mode
        # was ignored; force 0644 on the open descriptor, fault-tolerantly.
        try:
            os.fchmod(fd, 0o644)
        except (OSError, AttributeError):
            pass
    finally:
        os.close(fd)
    # Last-resort mode fix by path; never let chmod failure fail the entry.
    try:
        if os.stat(OUTPUT_PATH).st_mode & 0o777 != 0o644:
            os.chmod(OUTPUT_PATH, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
