"""Last Cookie Excuse: A One-Line Comedy Bout — entry program.

Writes the one-line excuse (1-120 characters) to /output/entry.txt,
where the bounty gate reads it. /output is created if needed.

A rescue mission, technically. The excuse admits the bite while
denying the crime, which is the whole joke.
"""

import os

ENTRY = (
    "I didn't eat the last cookie; I rescued it from a life of "
    "being stared at by cowards."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
