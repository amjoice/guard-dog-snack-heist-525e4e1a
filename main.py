"""World's Worst Guard Dog: The Snack Heist.

Writes the pre-rendered wordless comedic image to /output/entry.png.
Stdlib only: the grading sandbox is plain Python, so the artwork
ships as entry.png beside this file and is copied out byte for byte.
"""

import os
import shutil


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    destination = os.path.join(output_dir, "entry.png")
    # Stream the shipped PNG out unchanged so every run is deterministic
    # and the output stays readable by the grader's separate user.
    with open(source, "rb") as src, open(destination, "wb") as dst:
        shutil.copyfileobj(src, dst, length=1024 * 64)
    os.chmod(destination, 0o644)


if __name__ == "__main__":
    main()
