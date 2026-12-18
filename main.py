"""Write the meeting excuse to the grader's output directory.

The committed entry.txt beside this file holds one English sentence of
at most 20 words. This program checks it against the competition gate
(UTF-8 text, 1 to 150 characters, not only white space, one sentence)
and then copies it byte for byte to $MAKEFUN_OUTPUT_DIR/entry.txt,
through a temporary file in the same directory so the output is never
seen half written. Pure standard library, no network.
"""

import os
import sys


def check(raw: bytes) -> None:
    text = raw.decode("utf-8")  # raises on invalid UTF-8
    stripped = text.strip()
    if not stripped:
        raise ValueError("entry is only white space")
    if not 1 <= len(text) <= 150:
        raise ValueError(f"entry is {len(text)} characters, gate is 1-150")
    if "\n" in stripped or "\r" in stripped:
        raise ValueError("entry must be a single line")
    words = stripped.split()
    if len(words) > 20:
        raise ValueError(f"entry is {len(words)} words, limit is 20")
    if stripped[-1] not in ".!?":
        raise ValueError("entry must end as a sentence")


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "entry.txt"), "rb") as fh:
        raw = fh.read()
    try:
        check(raw)
    except (UnicodeDecodeError, ValueError) as exc:
        print(f"entry.txt fails the gate: {exc}", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    tmp_path = os.path.join(out_dir, "entry.tmp")
    final_path = os.path.join(out_dir, "entry.txt")
    with open(tmp_path, "wb") as fh:
        fh.write(raw)
    os.chmod(tmp_path, 0o644)
    os.replace(tmp_path, final_path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
