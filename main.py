"""Write one line: the funniest excuse for wearing pajamas all day.

The excuse: a self-written permission slip, signed as Mom and posted
on the fridge under three magnets. Once the slip is up there, getting
dressed would mean arguing with her, and nobody raised me to do that.
"""

import os

LINE = (
    "My pajama permission slip, signed 'Mom' in my best cursive, is "
    "on the fridge under three magnets; I was raised better than to "
    "argue with her."
)


def main() -> None:
    # Gate: exactly one line, 1 to 200 characters.
    assert "\n" not in LINE and 1 <= len(LINE) <= 200
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
