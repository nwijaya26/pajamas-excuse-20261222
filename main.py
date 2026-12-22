"""Write one line: the funniest excuse for wearing pajamas all day.

The excuse: a fridge slip reading "pajamas all day," signed "Mom" in
my best cursive, faces a six o'clock audit by the real Mom. Changing
now would confess the forgery, and I won't argue with her.
"""

import os

LINE = (
    "At six, real Mom audits my fridge slip: 'pajamas all day,' "
    "signed 'Mom' in my best cursive; changing confesses it—and "
    "I won't argue with her."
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
