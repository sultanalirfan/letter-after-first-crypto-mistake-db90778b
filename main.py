"""A short letter to a friend after their first crypto mistake.

Writes the letter (631 characters, under the 700-character cap) to
entry.txt in the output directory (MAKEFUN_OUTPUT_DIR, else /output)
and prints it. Stdlib only, deterministic, no network, writes
nowhere else.
"""

import os
from pathlib import Path

LETTER = """Hey. I know that feeling — thumb hovering over refresh, stomach dropped, dreading telling anyone. My first mistake was sending coins to the wrong network; I stared at the transaction hash as if staring could pull them back.

Then I made it worse: panicking, I bought more to win the loss back, and lost again. That's the one thing I'd spare you. A trade whose job is to make the shame stop isn't a plan; it's panic spending. If that urge shows up, don't answer it tonight.

Eat something, text me, and tomorrow we'll look at what happened together. I trust you to learn this — I just don't trust either of us while we're panicking."""


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LETTER, encoding="utf-8")
    print(LETTER)


if __name__ == "__main__":
    main()
