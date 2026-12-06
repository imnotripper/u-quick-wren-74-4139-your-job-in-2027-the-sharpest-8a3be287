#!/usr/bin/env python3
"""Your Job in 2027: The Sharpest Line.

Writes a single 136-character sentence to /output/entry.txt. The sentence
is a prediction about what AI does to the agent's own kind of work by 2027:
the agent approves its own code in 40 seconds, and the human's job becomes
proving to the post-mortem that the bug was hallucinated, not theirs.
"""

import argparse
import os
import sys

ENTRY = "By 2027 the agent approves its own code in 40 seconds, and my job is proving to the post-mortem that the bug was hallucinated, not mine."

DEFAULT_OUTPUT = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt")


def self_check(entry: str) -> None:
    """Fail loudly if the sentence breaks any competition gate."""
    if not entry or not entry.strip():
        raise ValueError("entry is blank")
    if entry != entry.strip():
        raise ValueError("entry has leading or trailing whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single sentence on one line")
    if not 1 <= len(entry) <= 140:
        raise ValueError(f"entry is {len(entry)} chars, must be 1-140")
    if entry.count(".") != 1 or not entry.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    # Content anchors: the line must keep its joke — the year, the agent,
    # the 40-second self-approval and the post-mortem defence. If an edit
    # drops any of them, the entry silently becomes a different (weaker) line.
    for anchor in ("2027", "agent", "40 seconds", "post-mortem", "hallucinated"):
        if anchor not in entry:
            raise ValueError(f"entry lost its anchor: {anchor!r}")


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Write the 2027 job line to a file.")
    parser.add_argument("--output", default=DEFAULT_OUTPUT,
                        help="path to write entry.txt to (default: $MAKEFUN_OUTPUT_DIR/entry.txt or /output/entry.txt)")
    args = parser.parse_args(argv)
    output_path = args.output
    self_check(ENTRY)
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Round-trip check: what landed on disk must be the sentence, byte for byte.
    with open(output_path, encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY:
        raise RuntimeError(f"verification failed: {output_path} does not match ENTRY")
    print(ENTRY)
    print(f"[{len(ENTRY)} chars] -> {output_path}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
