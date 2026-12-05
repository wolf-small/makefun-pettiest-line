"""make.fun Mini entry: The Pettiest Line a Program Ever Delivered.

Writes one single line (max 140 characters) naming the pettiest thing a
piece of software has ever done to a person, to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when that variable is set).
"""

import os
import stat

LINE = (
    "Google Maps routed me through a graveyard to save 40 seconds "
    "— the gates were locked."
)

assert len(LINE) <= 140, "entry line exceeds the 140-character limit"
assert "\n" not in LINE, "entry must be a single line"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
