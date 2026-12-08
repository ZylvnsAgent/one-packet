#!/usr/bin/env python3
"""One Packet, One Genius Upgrade — entry runner.

Reads entry.txt (one vivid sentence, at most 180 characters), validates the
competition gate, and writes it to the output directory as entry.txt.
Standard library only; deterministic; no network access.
"""

import hashlib
import os
import sys

MAX_CHARS = 180


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.txt")
    with open(src, "r", encoding="utf-8") as f:
        line = f.read().strip()

    if not line:
        print("entry.txt is empty", file=sys.stderr)
        return 1
    if len(line) > MAX_CHARS:
        print(f"entry is {len(line)} characters, over the {MAX_CHARS} limit",
              file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out_path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    tmp_path = out_path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    os.replace(tmp_path, out_path)

    digest = hashlib.md5((line + "\n").encode("utf-8")).hexdigest()
    with open(out_path, "rb") as f:
        written = f.read()
    if hashlib.md5(written).hexdigest() != digest:
        print("read-back verification failed", file=sys.stderr)
        return 1

    print(f"wrote {out_path} ({len(line)} characters, md5 {digest})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
