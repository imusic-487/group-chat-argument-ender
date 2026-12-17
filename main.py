import os
import sys

MESSAGE = (
    "Official ruling: whoever replies next hosts Christmas, "
    "pays for dinner, and apologizes to Mom, in that order."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        try:
            with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
                f.write(MESSAGE + "\n")
            return 0
        except OSError:
            pass
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(MESSAGE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
