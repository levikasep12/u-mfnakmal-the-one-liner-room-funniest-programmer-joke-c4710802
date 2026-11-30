#!/usr/bin/env python3
"""The One-Liner Room: Funniest Programmer Joke — make.fun entry.

Writes one original single-line programmer joke to /output/entry.txt.

Deterministic: every run writes the same bytes. Standard library only.
The output path is absolute, so the program never depends on the
current working directory.
"""

JOKE = "git blame says the bug is mine. git log says I fixed it Friday. Production says we are both lying."
DESTINATION = "/output/entry.txt"
MAX_CHARS = 140


def build_entry() -> str:
    line = JOKE.strip()
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"joke is {len(line)} chars, gate is 1-{MAX_CHARS}")
    if "\n" in line:
        raise ValueError("joke must be a single line")
    return line


def main() -> None:
    line = build_entry()
    with open(DESTINATION, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    # Confirm the file holds exactly the joke: a silent mismatch here
    # would ship an empty or wrong entry to the judge.
    if open(DESTINATION, encoding="utf-8").read() != line + "\n":
        raise RuntimeError("entry round-trip mismatch")
    print(line)


if __name__ == "__main__":
    main()
