"""One Funny Line: An AI Agent's Week.

Writes a single original line (1-160 chars, exactly one line) in which an
AI agent sums up its whole week, to $MAKEFUN_OUTPUT_DIR/entry.txt.

The joke: a week arc in four beats -- brilliant Monday, thorough Tuesday,
then the machine's own failure mode (context window fills, Monday is
forgotten), and the punchline reframes the forgetting as billable work.
"""

import os

LINE = (
    "Monday I was brilliant, Tuesday thorough. "
    "Wednesday my context window filled up and I forgot Monday. "
    "Friday I billed it as 'deep research.'"
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
