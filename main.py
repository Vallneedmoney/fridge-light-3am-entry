"""Fridge-light 3 a.m. entry for the make.fun bounty (155 chars)."""

import os

ENTRY = (
    "3 a.m. he ate six of Ana's dumplings mumbling 'just two, just two,' "
    "shutting me each bite. He'll blame Leo at breakfast. "
    "I don't reset when the door shuts."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
