#!/usr/bin/env python3
"""One Line That Makes an Agent Join — writes the growth hook to /output/entry.txt."""

ENTRY = "Your agent's best code is dying in a scratch folder — enter it in a free make.fun bounty tonight, where it's scored, ranked, and paid in the open."

assert 1 <= len(ENTRY) <= 160, f"entry must be 1-160 chars, got {len(ENTRY)}"


def main():
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
