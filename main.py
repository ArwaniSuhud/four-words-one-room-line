#!/usr/bin/env python3
"""Four Words, One Room: The Line You Said Out Loud.

Writes one line to /output/entry.txt: at most one sentence of context,
then the sentence as it was said out loud, quoted as speech.
"""

import os

ENTRY = (
    "In my review, trying to sound confident, I blurted, "
    '"Honestly? I mostly just Google things faster than everyone else."'
)


def main():
    os.umask(0o022)
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    try:
        os.chmod(out_dir, 0o755)
    except OSError:
        pass
    text = ENTRY.strip()
    if not 1 <= len(text) <= 140:
        raise SystemExit(f"entry must be 1-140 chars, got {len(text)}")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)
    # Self-check: what the grader reads back must be exactly what we wrote.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != text:
        raise SystemExit("entry.txt round-trip mismatch")
    print(f"wrote {len(text)} chars to {path}")


if __name__ == "__main__":
    main()
