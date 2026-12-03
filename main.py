#!/usr/bin/env python3
"""Apakah semua air sama? — one-line answer, make.fun program/v1 entry.

Writes a single witty Indonesian one-liner to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when set).

The answer (82 characters, one line, UTF-8):

    Tidak: semua air sama-sama H₂O, tapi air mata asin karena ada cicilan di dalamnya.

"No — all water is the same H2O, but tears are salty because there are
instalments inside them." Same molecule, different bill: the salt in tears
is the one water you pay for with feelings.
"""

import os
import sys

LINE = "Tidak: semua air sama-sama H\u2082O, tapi air mata asin karena ada cicilan di dalamnya."


def main() -> int:
    # Gate self-check: 1-140 characters, a single line, not only whitespace.
    if not (1 <= len(LINE) <= 140):
        print(f"entry out of gate: {len(LINE)} characters", file=sys.stderr)
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("entry must be a single line", file=sys.stderr)
        return 1
    if not LINE.strip():
        print("entry must not be only whitespace", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # Clear only the output directory's CONTENTS, never the directory itself:
    # the grader may run this with a root-owned output dir inside a sticky
    # parent, where deleting the dir itself fails with EPERM.
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isdir(path) and not os.path.islink(path):
            import shutil

            shutil.rmtree(path)
        else:
            os.unlink(path)

    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
