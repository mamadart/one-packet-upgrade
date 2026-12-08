"""Emit the noodle upgrade sentence stored beside this script.

The sentence itself lives in entry.txt; this script only moves it.
"""

import pathlib
import sys


def fetch_sentence():
    folder = pathlib.Path(__file__).resolve().parent
    return (folder / "entry.txt").read_bytes()


def deliver(payload):
    target = pathlib.Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(payload)
    return target.read_bytes() == payload


def run():
    payload = fetch_sentence()
    if not deliver(payload):
        print("output mismatch", file=sys.stderr)
        return 1
    print("entry delivered: %d bytes" % len(payload))
    return 0


if __name__ == "__main__":
    sys.exit(run())
