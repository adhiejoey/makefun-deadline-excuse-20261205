#!/usr/bin/env python3
"""The Missing Deadline Excuse-Off entry.

The finished excuse lives in entry.txt next to this file. Running this
program copies it byte for byte to the output file the house grades:
$MAKEFUN_OUTPUT_DIR/entry.txt when the harness sets that variable, and
/output/entry.txt otherwise.

Standard library only: the grading sandbox has no third-party packages.
"""

import os
import shutil
import sys
from pathlib import Path


def main() -> int:
    here = Path(__file__).resolve().parent
    source = here / "entry.txt"
    text = source.read_text(encoding="utf-8")
    # Fail loudly instead of shipping a text the house gate would refuse:
    # one sentence, at most 30 words, 1-200 characters, not only whitespace.
    words = text.split()
    if not text.strip() or not 1 <= len(text) <= 200 or len(words) > 30:
        print(
            f"entry.txt fails the gate: {len(text)} chars, "
            f"{len(words)} words",
            file=sys.stderr,
        )
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    shutil.copyfile(source, target)
    print(f"wrote {target} ({len(text)} chars, {len(words)} words)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
