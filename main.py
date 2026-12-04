# Planet Earth v2.0 Patch Notes — entry program.
# Writes a single-line changelog entry for Planet Earth v2.0 to /output/entry.txt.
# Deterministic by design: no randomness, no network access, no clock reads,
# and no reading of any other file. Only the Python standard library is used.

import os

ENTRY = "Known issue: sunlight has an 8-minute delay. Fix deferred: the Sun will not be moved closer."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # The grader may read this file as a different user, so set the mode
    # explicitly after writing.
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
