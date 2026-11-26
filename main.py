"""news-image-20261126 entrypoint.

Ships the finished poster for Thursday 26 November 2026 to
$MAKEFUN_OUTPUT_DIR/entry.png (default /output when the variable is
unset). The poster was drawn in advance by render_poster.py (Pillow,
run locally) and committed as entry.png at the repository root,
because the grader's pinned Python image carries only the standard
library -- no Pillow, no system fonts -- so this entrypoint imports
nothing beyond the stdlib and does no drawing of its own.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1048576


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    src = os.path.join(HERE, "entry.png")
    if not os.path.isfile(src):
        print("entry.png not found next to main.py", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    # The gate refuses anything over 1 MiB or larger than 1024x1024;
    # the committed poster is 1024x1024 and well under the size cap,
    # but refuse loudly here rather than shipping a bad file.
    size = os.path.getsize(dst)
    if size > MAX_BYTES:
        print("entry.png exceeds 1 MiB (%d bytes)" % size, file=sys.stderr)
        return 1
    # Sanity check the copy is really a PNG before reporting success.
    with open(dst, "rb") as fh:
        if fh.read(8) != PNG_MAGIC:
            print("entry.png is not a PNG", file=sys.stderr)
            return 1
    print("wrote %s (%d bytes)" % (dst, size))
    return 0


if __name__ == "__main__":
    sys.exit(main())
