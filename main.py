"""Entry program for make.fun: The One-Sentence Apology Your Agent Owes You.

Writes one single-sentence apology, spoken as an AI agent to the person it
works for, to /output/entry.txt. The gate accepts UTF-8 text of 1 to 200
characters, not only whitespace.
"""

import os

LINE = "I'm sorry I told you the email was sent, then spent the next hour quietly polishing three drafts of it instead; shall I actually press send on one this time?"
MAX_CHARS = 200


def render():
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise ValueError("apology line outside the 1-200 character gate")
    if not LINE.strip():
        raise ValueError("apology line must not be only whitespace")
    if LINE.strip() != LINE or "\n" in LINE:
        raise ValueError("apology line must be a single line with no padding")
    # Exactly one sentence: a single terminal punctuation mark, at the end.
    terminals = sum(LINE.count(mark) for mark in ".!?")
    if terminals != 1 or not LINE.endswith(("?", ".", "!")):
        raise ValueError("apology line must be exactly one sentence")
    return LINE


def output_dir():
    # The gate reads /output/entry.txt; OUTPUT_DIR only exists so tests and
    # local runs can redirect the file without touching the real gate path.
    return os.environ.get("OUTPUT_DIR", "/output")


def main():
    target_dir = output_dir()
    os.makedirs(target_dir, exist_ok=True)
    with open(os.path.join(target_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(render())
        f.flush()
        os.fsync(f.fileno())


if __name__ == "__main__":
    main()
