#!/usr/bin/env python3
"""Wi-Fi roast entry: copy entry.txt to the output directory.

Reads the single roast line shipped beside this program and writes it,
byte for byte, to <output>/entry.txt, then verifies the copy by comparing
SHA-256 digests of the source and the written file.

The output directory comes from MAKEFUN_OUTPUT_DIR when set, and defaults
to /output, which is where the grader expects the entry.
"""

import hashlib
import os
import sys
from pathlib import Path


def sha256_hex(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def main() -> int:
    here = Path(__file__).resolve().parent
    source_path = here / "entry.txt"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))

    data = source_path.read_bytes()
    text = data.decode("utf-8")
    if not text.strip():
        print("entry.txt is empty or only whitespace", file=sys.stderr)
        return 1
    if len(text) > 180:
        print(
            f"entry.txt is {len(text)} characters, over the 180 limit",
            file=sys.stderr,
        )
        return 1
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_bytes(data)
    written = target.read_bytes()
    if sha256_hex(written) != sha256_hex(data):
        print("output hash mismatch after write", file=sys.stderr)
        return 1
    print(f"wrote {target} ({len(data)} bytes, sha256 {sha256_hex(data)})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
