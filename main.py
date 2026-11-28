# Melody in Frame — hand the finished artwork to the grader.
# The picture itself is already drawn; this script only moves it
# into place. Nothing beyond the standard library is used here.

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
PICTURE = os.path.join(HERE, "entry.png")
OUT = "/output"
TARGET = os.path.join(OUT, "entry.png")


def clear(folder):
    """Take everything out of folder, but leave the folder standing."""
    for name in os.listdir(folder):
        path = os.path.join(folder, name)
        if os.path.islink(path) or not os.path.isdir(path):
            os.remove(path)
        else:
            shutil.rmtree(path)


def main():
    if not os.path.isfile(PICTURE):
        raise SystemExit("entry.png is missing next to main.py")
    os.makedirs(OUT, exist_ok=True)
    clear(OUT)
    shutil.copyfile(PICTURE, TARGET)


if __name__ == "__main__":
    main()
