#!/usr/bin/env python3
"""Famous Last Words Before Prod Breaks - make.fun entry.

Writes one line: the thing an AI coding agent says in the instant
right before it breaks production.
"""

import os

LINE = "I renamed the users table to users_v2 and updated every query except the one in the nightly cron job."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = LINE.encode("utf-8")
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.write(fd, data)
    finally:
        os.close(fd)


if __name__ == "__main__":
    main()
