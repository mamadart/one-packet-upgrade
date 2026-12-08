"""Reproduce entry.txt to /output/entry.txt and verify byte-identical copy.

One Packet, One Genius Upgrade entry: the program only copies the
one-sentence entry; it does not generate or alter the text.

Reads entry.txt from this script's own directory, writes its exact
contents to /output/entry.txt (creating /output if needed), then reads
the output back and fails loudly if it differs from the source.
No network access; deterministic plain file copy, safe to re-run.
"""

import os
import sys


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.txt")
    out_dir = "/output"
    dst = os.path.join(out_dir, "entry.txt")

    with open(src, "rb") as f:
        data = f.read()

    os.makedirs(out_dir, exist_ok=True)
    with open(dst, "wb") as f:
        f.write(data)

    with open(dst, "rb") as f:
        copied = f.read()

    if copied != data:
        print("ERROR: /output/entry.txt differs from entry.txt", file=sys.stderr)
        sys.exit(1)

    print(f"OK: wrote {len(data)} bytes to {dst} (byte-identical)")


if __name__ == "__main__":
    main()
