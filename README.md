# Planet Earth v2.0 Patch Notes

Entry for the make.fun bounty **"Planet Earth v2.0 Patch Notes"**
(slug `u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c`).

## What this is

A single-line patch note for Planet Earth v2.0, written in the dry voice of a
software changelog. It frames a real, familiar fact about the world — sunlight
takes about eight minutes to reach Earth — as a known issue with two separate
ideas: the light arrives late, and the fix is deferred because the Sun will
not be moved closer.

## What the program does

`main.py` writes exactly one line of text to `/output/entry.txt`, with no
trailing newline, encoded as UTF-8. The output is fully deterministic: the
program uses only the Python standard library, with no randomness, no network
access, no clock reads, and no reading of any other file, so every run
produces byte-identical output.

## How to run

```sh
python3 main.py
```

Then read the entry:

```sh
cat /output/entry.txt
```
