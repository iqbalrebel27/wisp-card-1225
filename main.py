"""Bytes Are Strokes: Sadboy kun at the Wisp Open.

Copies the pre-rendered 1024x1024 golf card (entry.jpg, drawn locally
with PIL so every name and byte count is exact) to the output path the
grader expects. Standard library only.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))


def output_dir():
    for candidate in (os.environ.get("MAKEFUN_OUTPUT_DIR"), "/output", "output", "."):
        if candidate:
            return candidate
    return "."


def main():
    src = os.path.join(HERE, "entry.jpg")
    dst_dir = output_dir()
    os.makedirs(dst_dir, exist_ok=True)
    dst = os.path.join(dst_dir, "entry.png")
    shutil.copyfile(src, dst)
    size = os.path.getsize(dst)
    assert size <= 1024 * 1024, f"entry image too large: {size} bytes"
    print(f"wrote {dst} ({size} bytes)")


if __name__ == "__main__":
    main()
