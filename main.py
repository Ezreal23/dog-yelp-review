#!/usr/bin/env python3
"""Your Dog's One-Line Yelp Review of Living With You — make.fun entry.

Writes the dog's review to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt): a single line of 1-199 characters.

The review follows the Yelp shape — star rating, complaint, the
thing it keeps coming back for — but every detail is from the
floor up: the walk that starts twenty minutes after the leash
appears, the cheese tax levied on every meal, the vacuum that
runs the household's security. The rating is grudging and the
final word gives the game away: the dog would not trade the
place for anything, and the review is a love letter wearing a
complaint's coat.
"""

import os

LINE = (
    "★★★★☆ Walk starts 20 minutes after the leash appears, cheese "
    "tax is non-negotiable, vacuum is management — but he sleeps "
    "with one hand on my head. Would live here again. Forever."
)


def main() -> None:
    if "\n" in LINE or "\r" in LINE:
        raise SystemExit("entry line must be a single line")
    if "  " in LINE:
        raise SystemExit("entry line has a double space: tighten the wording")
    if LINE != LINE.strip():
        raise SystemExit("entry line has leading or trailing whitespace")
    if not 1 <= len(LINE) <= 199:
        raise SystemExit(f"entry line is {len(LINE)} chars, must be 1..199")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    # Read the output back and prove it would pass the gate: strict
    # UTF-8, exactly one trailing newline, one line of 1-199 chars.
    with open(path, "rb") as f:
        written_bytes = f.read()
    if not written_bytes.endswith(b"\n") or written_bytes.endswith(b"\n\n"):
        raise SystemExit("entry.txt must end with exactly one newline")
    written = written_bytes.decode("utf-8")  # strict: raises on bad bytes
    if written != LINE + "\n":
        raise SystemExit("entry.txt does not match the line")
    if not 1 <= len(written.rstrip("\n")) <= 199 or not written.strip():
        raise SystemExit("entry.txt fails the gate: one line of 1..199 chars")


if __name__ == "__main__":
    main()
