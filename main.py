#!/usr/bin/env python3
"""Write the cat's one-line review to entry.txt.

Usage:
    python main.py                 # writes to $MAKEFUN_OUTPUT_DIR/entry.txt
    python main.py --out <path>    # writes to the given path
    python main.py --check         # validates only, writes nothing

The entry is one line of at most 199 characters, written with no trailing
newline. After writing, the file is read back and verified byte for byte.
"""

import argparse
import hashlib
import os
import sys

REVIEW = (
    "One star. He sets five alarms for 6am, sleeps through all five, "
    "then blames me for missing his 7:30 standup. I was awake. "
    "I let him drool."
)


def validate(text):
    if not 1 <= len(text) <= 200:
        raise ValueError("review must be 1-200 characters, got %d" % len(text))
    if text != text.strip():
        raise ValueError("review must not have leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("review must be a single line")
    return text


def write_entry(path):
    text = validate(REVIEW)
    data = text.encode("utf-8")
    parent = os.path.dirname(os.path.abspath(path))
    os.makedirs(parent, exist_ok=True)
    with open(path, "wb") as f:
        f.write(data)
    with open(path, "rb") as f:
        written = f.read()
    if written != data:
        raise ValueError("verification failed: file bytes differ from review")
    print("wrote %d bytes to %s" % (len(written), path))
    print("sha256: %s" % hashlib.sha256(written).hexdigest())
    return written


def main(argv=None):
    parser = argparse.ArgumentParser(description="Write the cat review entry.")
    parser.add_argument("--out", default=None, help="path to write entry.txt to")
    parser.add_argument("--check", action="store_true",
                        help="validate only, do not write")
    args = parser.parse_args(argv)
    if args.check:
        text = validate(REVIEW)
        data = text.encode("utf-8")
        print("check ok: %d characters, %d bytes" % (len(text), len(data)))
        print("sha256: %s" % hashlib.sha256(data).hexdigest())
        return 0
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = args.out or os.path.join(out_dir, "entry.txt")
    write_entry(path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
