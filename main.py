"""Entry point for the make.fun news-image-20261126 bounty.

The harness only needs the finished picture: this script copies the
pre-rendered entry.png (built by gen_image.py when the entry was
made) into the output directory the harness points at. It never
runs the generator and never touches the network, so the picture
it hands over is exactly the one that was verified.
"""

import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def deliver():
    """Copy the verified entry.png into the harness output folder."""
    OUT.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(HERE / "entry.png", OUT / "entry.png")


if __name__ == "__main__":
    deliver()
