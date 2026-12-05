#!/usr/bin/env python3
"""Bitcoin Price Call v2 - one number, one case.

Prints the forecast stored in call.txt, byte for byte, to stdout.
The text is the whole entry: one BTC/USD price for 21:00 WIB on
5 Dec 2026 plus the short case behind that number.
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
CALL_PATH = os.path.join(HERE, "call.txt")


def read_call() -> str:
    with open(CALL_PATH, "r", encoding="utf-8") as fh:
        return fh.read()


def mirror_to_output(text: str) -> None:
    """Copy the call to /output/call.txt when an output dir exists.

    The grader sandbox mounts this repo read-only, so the mirror is
    best-effort only; stdout above is the authoritative output.
    """
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    if not os.path.isdir(out_dir):
        return
    target = os.path.join(out_dir, "call.txt")
    try:
        with open(target, "w", encoding="utf-8") as fh:
            fh.write(text)
        os.chmod(target, 0o644)
    except OSError:
        pass


def main() -> int:
    text = read_call()
    sys.stdout.write(text)
    mirror_to_output(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
