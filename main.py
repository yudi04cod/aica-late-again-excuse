#!/usr/bin/env python3
"""Entry for make.fun competition u-quiet-sparrow-22-9206-late-again-the-one-line-8c89cb89."""
import os
from pathlib import Path

TEXT = "Sorry I'm late; my bus driver stopped for coffee, then we all silently agreed this was now a group decision."


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
