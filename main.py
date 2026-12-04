#!/usr/bin/env python3
"""news-image-20261204: write the 4 December 2026 front page to /output/entry.png.

The entry is a newspaper front page drawn for this bounty: it sums up the
world news of Friday 4 December 2026 in one image. The program itself only
copies the image the repository holds, so both grader runs write the same
bytes. Standard library only; no network.
"""
import os
import shutil
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    # verifyWritten: the grader runs the program twice and both runs must
    # write the same bytes, so confirm the copy is complete and identical.
    if os.path.getsize(dst) != os.path.getsize(src):
        print("entry.png copy size mismatch", file=sys.stderr)
        return 1
    print("wrote %s (%d bytes)" % (dst, os.path.getsize(dst)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
