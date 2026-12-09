#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest: writes the growth idea to /output/entry.txt.

The sealed scorer accepts 1-240 characters of UTF-8 text, so the entry
checks its own length before writing and fails loudly instead of
submitting an invalid file.
"""
import os
import sys

SENTENCE = "Let badge holders gift one free mint to a friend, and both sides earn a shared streak day only when both check in — so every mint recruits the next minter."

def main():
    if not 1 <= len(SENTENCE) <= 240:
        print(f"entry is {len(SENTENCE)} chars, outside the 1-240 gate", file=sys.stderr)
        raise SystemExit(1)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")

if __name__ == "__main__":
    main()
