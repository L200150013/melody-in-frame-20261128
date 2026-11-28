#!/usr/bin/env python3
"""Melody in Frame entrypoint (stdlib only).

Copies the pre-rendered entry.png (committed beside this file) to
/output/entry.png. The grader runs this program from a different working
directory, so the source path is resolved relative to this file. /output
is a mount point on the grader: only its contents are emptied, the
directory itself is never removed. The copy is deterministic: two runs
write byte-identical output.
"""
# v2: entry.png now shows Melody No. 641 (Prelude Pass #641, registered on-chain).
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
OUT_DIR = "/output"
OUT = os.path.join(OUT_DIR, "entry.png")


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    for name in os.listdir(OUT_DIR):
        path = os.path.join(OUT_DIR, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)
    shutil.copyfile(SRC, OUT)


if __name__ == "__main__":
    main()
