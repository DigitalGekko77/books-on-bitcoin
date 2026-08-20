#!/usr/bin/env python3
"""Verify public content bytes against the canonical manifest."""

from __future__ import annotations

import hashlib
import json
import sys
import urllib.request
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def verify() -> int:
    manifest = json.loads((ROOT / "manifest.json").read_text(encoding="utf-8"))
    failures = 0
    for work in manifest["works"]:
        request = urllib.request.Request(
            work["content_url"], headers={"User-Agent": "books-on-bitcoin/1"}
        )
        with urllib.request.urlopen(request, timeout=30) as response:
            content = response.read()
        digest = hashlib.sha256(content).hexdigest()
        expected_length = work["content_length"]
        length_ok = expected_length is None or len(content) == expected_length
        hash_ok = digest == work["content_sha256"]
        result = "OK" if length_ok and hash_ok else "FAIL"
        print(f"{result} {work['title']}: {len(content)} bytes, sha256={digest}")
        if not length_ok:
            print(f"  expected length: {expected_length}", file=sys.stderr)
        if not hash_ok:
            print(f"  expected sha256: {work['content_sha256']}", file=sys.stderr)
        failures += not (length_ok and hash_ok)
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(verify())
