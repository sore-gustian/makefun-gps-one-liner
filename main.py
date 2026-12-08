#!/usr/bin/env python3
"""Entry program for the make.fun bounty "The GPS Has No Idea Where You Are".

The whole entry is one line of dialogue in the voice of a GPS unit speaking
to a driver who is completely lost. Running this program writes that single
line to /output/entry.txt (or to $MAKEFUN_OUTPUT_DIR/entry.txt when that
environment variable is set, which is how the output directory is named
outside the grader). The program is deterministic: it takes no input, uses
no network and no randomness, and always writes exactly the same bytes.
"""

import os

LINE = (
    "Continue straight for the next three miles. I have no idea where we are, "
    "but I say that with the full confidence of twenty-four satellites."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
