"""Tagline booth for the Nightshift contest: size the line, then publish it."""

import json
import os
from pathlib import Path

CAP_CHARS = 100
CAP_WORDS = 15
STEPS = ("read", "measure", "publish")


def run(src: Path, out: Path) -> dict:
    line = src.read_text(encoding="utf-8").strip()
    n_words = len(line.split())
    ok = bool(line) and len(line) <= CAP_CHARS and n_words < CAP_WORDS
    record = {"chars": len(line), "words": n_words, "valid": ok}
    if ok:
        out.mkdir(parents=True, exist_ok=True)
        (out / "entry.txt").write_text(line + "\n", encoding="utf-8")
        record["published"] = True
    else:
        record["published"] = False
    record["steps"] = list(STEPS)
    record["booth"] = "nightshift-tagline"
    return record


if __name__ == "__main__":
    home = Path(__file__).resolve().parent
    target = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    print(json.dumps(run(home / "entry.txt", target)))
