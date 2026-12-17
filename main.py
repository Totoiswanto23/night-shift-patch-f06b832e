#!/usr/bin/env python3
"""Night Shift Operator — retro-futuristic mission patch (1024x1024).

The patch artwork ships beside this file as patch.png (drawn by
art.py: stitched circular patch, curved NIGHT SHIFT / OPERATOR
lettering, robot operator with a glowing teal visor). Copying the
PNG byte-for-byte keeps the lettering crisp and the file well
under the 1 MiB gate.
"""
import os
import shutil
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "patch.png")
    if not os.path.isfile(src):
        print(f"error: missing artwork {src}", file=sys.stderr)
        return 1
    size = os.path.getsize(src)
    if size > 1024 * 1024:
        print(f"error: patch.png is {size} bytes, over 1 MiB", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # entry.png is the exact filename the kit gate reads.
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    print(f"wrote {size} bytes to {dst}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
