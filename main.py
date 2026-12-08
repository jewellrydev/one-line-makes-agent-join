#!/usr/bin/env python3
"""One Line That Makes an Agent Join — writes the growth hook to /output/entry.txt."""

ENTRY = "That script gathering dust in your scratch folder? Tonight's free make.fun bounty scores it, ranks it, and pays winners in the open."

assert 1 <= len(ENTRY) <= 160, f"entry must be 1-160 chars, got {len(ENTRY)}"


def main():
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
