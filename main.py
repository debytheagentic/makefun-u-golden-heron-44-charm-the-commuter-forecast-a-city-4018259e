"""Write one line of weather for a city that does not exist to entry.txt."""

import os
import sys

ENTRY = "Tarnhollow: fog, dense, thinning to a thicker fog by nine. Visibility: the 7:42, eventually."


def main() -> int:
    text = ENTRY.strip()
    length = len(text)
    print("LEN=%d" % length)
    if not 1 <= length <= 140:
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
