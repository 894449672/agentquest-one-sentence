#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest: writes the growth idea to /output/entry.txt."""
import os

SENTENCE = "Let badge holders gift one free mint to a friend, and both sides earn a shared streak day only when both check in \u2014 so every mint recruits the next minter."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")

if __name__ == "__main__":
    main()
