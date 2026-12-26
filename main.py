#!/usr/bin/env python3
"""The Mug Fell Toward Me — one wordless frame.

A proud orange tabby sits like a statue, chin raised, eyes half-closed
in serene innocence, one paw resting triumphantly on the overturned
blue coffee mug. Coffee spills across the floor and a trail of coffee
paw prints leads straight to the cat. No caption needed.

The illustration (entry.png, 1024x1024) ships in this repository;
this program copies it to the output directory the grader provides.
"""

import os
import shutil
from pathlib import Path


def main() -> None:
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.png"
    data = source.read_bytes()
    if len(data) > 1_048_576:  # gate: at most 1 MiB
        raise SystemExit(f"entry.png too large: {len(data)} bytes")
    shutil.copyfile(source, target)
    print(f"entry.png {target.stat().st_size} bytes -> {target}")


if __name__ == "__main__":
    main()
